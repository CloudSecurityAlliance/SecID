terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source = "hashicorp/aws"
      # `bucket_namespace` arrived in provider 6.37.0. Same pin as s3-data-mirror.
      version = "~> 6.73"
    }
  }
}

provider "aws" {
  region  = var.aws_region
  profile = var.aws_profile

  # Refuse to plan or apply in any other account, whatever profile is active.
  allowed_account_ids = [var.account_id]
}

data "aws_caller_identity" "current" {}
data "aws_region" "current" {}

locals {
  # S3 Account Regional Namespace convention: {prefix}-{account-id}-{region}-an
  bucket_name = "${var.bucket_prefix}-${data.aws_caller_identity.current.account_id}-${data.aws_region.current.region}-an"
  mirror_arn  = "arn:aws:s3:::${var.mirror_bucket}"
}

# 1. Private bucket for SecID's raw store: what was fetched, exactly as fetched,
# kept so it can be reprocessed when extractors improve. Layout and metadata:
# docs/reference/RAW-STORE.md.
resource "aws_s3_bucket" "raw" {
  bucket           = local.bucket_name
  bucket_namespace = "account-regional"

  lifecycle {
    prevent_destroy = true
  }

  tags = {
    Project     = "SecID"
    ManagedBy   = "Terraform"
    Environment = "Production"
    Purpose     = "SecID raw store - private, fetched originals for reprocessing"
    Repository  = "https://github.com/CloudSecurityAlliance/SecID"
  }
}

# 2. ACLs disabled: the bucket owner owns every object (DEC-035 §2).
resource "aws_s3_bucket_ownership_controls" "raw" {
  bucket = aws_s3_bucket.raw.id

  rule {
    object_ownership = "BucketOwnerEnforced"
  }
}

# 3. Never public. Raw pages can carry personal contact details (e.g. CMVP vendor
# contacts) and content we may not redistribute; only the public mirror publishes.
resource "aws_s3_bucket_public_access_block" "raw" {
  bucket = aws_s3_bucket.raw.id

  block_public_acls       = true
  ignore_public_acls      = true
  block_public_policy     = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "raw" {
  bucket                = aws_s3_bucket.raw.id
  expected_bucket_owner = var.account_id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

# 4. TLS only.
resource "aws_s3_bucket_policy" "raw" {
  bucket     = aws_s3_bucket.raw.id
  depends_on = [aws_s3_bucket_public_access_block.raw]

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid       = "DenyInsecureTransport"
        Effect    = "Deny"
        Principal = "*"
        Action    = "s3:*"
        Resource = [
          aws_s3_bucket.raw.arn,
          "${aws_s3_bucket.raw.arn}/*"
        ]
        Condition = {
          Bool = { "aws:SecureTransport" = "false" }
        }
      }
    ]
  })
}

# 5. Versioning as a cheap safety net. Content-addressed objects never change, but
# the *.status.json files are rewritten on every check; a bad tool run must be
# recoverable. Old versions expire after 90 days (lifecycle below).
resource "aws_s3_bucket_versioning" "raw" {
  bucket                = aws_s3_bucket.raw.id
  expected_bucket_owner = var.account_id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_lifecycle_configuration" "raw" {
  bucket                = aws_s3_bucket.raw.id
  expected_bucket_owner = var.account_id
  depends_on            = [aws_s3_bucket_versioning.raw]

  rule {
    id     = "abort-incomplete-multipart-uploads"
    status = "Enabled"
    filter {}
    abort_incomplete_multipart_upload {
      days_after_initiation = 7
    }
  }

  rule {
    id     = "expire-old-versions"
    status = "Enabled"
    filter {}
    noncurrent_version_expiration {
      noncurrent_days = 90
    }
  }

  # Raw objects are read rarely (reprocessing). Intelligent-Tiering moves cold
  # objects to cheaper tiers without retrieval fees; objects under 128 KB are
  # never moved or charged monitoring, so metadata files are unaffected.
  rule {
    id     = "raw-objects-intelligent-tiering"
    status = "Enabled"
    filter {
      prefix = "sha256/"
    }
    transition {
      days          = 0
      storage_class = "INTELLIGENT_TIERING"
    }
  }
}

# 6. The identity the SecID processing host uses. Writes the raw store and the
# public mirror; may not delete objects or change either bucket's configuration.
# No access key is created here: a key in Terraform state would be a secret in
# state. Create it by hand after apply (README).
#
# Write-once where it matters: a PutObject that must create a new key is allowed
# only with an If-None-Match header (S3 conditional write), so S3 refuses it when
# the key already exists. That covers raw objects and their .meta.json files, and
# every object in the public mirror. Without it, an overwrite plus the 90-day
# version expiry would amount to a delete, and a compromised key could replace
# public documents. Only the files the design rewrites (.status.json and the
# urls/, fetches/, by-secid/ indexes) are writable unconditionally. Replacing a
# document in the public mirror is a maintainer action.
resource "aws_iam_user" "writer" {
  name = var.writer_user
  path = "/secid/"

  tags = {
    Project   = "SecID"
    ManagedBy = "Terraform"
    Purpose   = "Writes SecID raw store and public mirror from the processing host"
  }
}

resource "aws_iam_user_policy" "writer" {
  name = "secid-raw-store-writer"
  user = aws_iam_user.writer.name

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid      = "RawStoreRead"
        Effect   = "Allow"
        Action   = ["s3:GetObject"]
        Resource = "${aws_s3_bucket.raw.arn}/*"
      },
      {
        Sid      = "RawStoreList"
        Effect   = "Allow"
        Action   = ["s3:ListBucket"]
        Resource = aws_s3_bucket.raw.arn
      },
      {
        # Raw objects and .meta.json: create only, never overwrite.
        Sid      = "RawObjectsCreateOnly"
        Effect   = "Allow"
        Action   = ["s3:PutObject"]
        Resource = "${aws_s3_bucket.raw.arn}/sha256/*"
        Condition = {
          Null = { "s3:if-none-match" = "false" }
        }
      },
      {
        # Multipart staging (CreateMultipartUpload, UploadPart) needs s3:PutObject but
        # cannot carry If-None-Match. Allow it; the object only appears on
        # CompleteMultipartUpload, which the statement above still requires to be
        # conditional. AWS: s3/userguide/conditional-writes-enforce.html
        Sid      = "RawObjectsMultipartStaging"
        Effect   = "Allow"
        Action   = ["s3:PutObject"]
        Resource = "${aws_s3_bucket.raw.arn}/sha256/*"
        Condition = {
          Bool = { "s3:ObjectCreationOperation" = "false" }
        }
      },
      {
        # Files the design rewrites on every check.
        Sid    = "RawStoreRewritable"
        Effect = "Allow"
        Action = ["s3:PutObject"]
        Resource = [
          "${aws_s3_bucket.raw.arn}/sha256/*.status.json",
          "${aws_s3_bucket.raw.arn}/urls/*",
          "${aws_s3_bucket.raw.arn}/fetches/*",
          "${aws_s3_bucket.raw.arn}/by-secid/*"
        ]
      },
      {
        Sid      = "MirrorRead"
        Effect   = "Allow"
        Action   = ["s3:GetObject"]
        Resource = "${local.mirror_arn}/*"
      },
      {
        Sid      = "MirrorList"
        Effect   = "Allow"
        Action   = ["s3:ListBucket"]
        Resource = local.mirror_arn
      },
      {
        # Public mirror: add new documents only; never replace a published one.
        Sid      = "MirrorCreateOnly"
        Effect   = "Allow"
        Action   = ["s3:PutObject"]
        Resource = "${local.mirror_arn}/*"
        Condition = {
          Null = { "s3:if-none-match" = "false" }
        }
      },
      {
        # Multipart staging for the mirror; completion stays create-only (above).
        Sid      = "MirrorMultipartStaging"
        Effect   = "Allow"
        Action   = ["s3:PutObject"]
        Resource = "${local.mirror_arn}/*"
        Condition = {
          Bool = { "s3:ObjectCreationOperation" = "false" }
        }
      }
    ]
  })
}
