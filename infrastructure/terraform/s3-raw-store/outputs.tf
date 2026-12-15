output "bucket_name" {
  description = "Name of the raw-store bucket"
  value       = aws_s3_bucket.raw.id
}

output "bucket_arn" {
  description = "ARN of the raw-store bucket"
  value       = aws_s3_bucket.raw.arn
}

output "writer_user" {
  description = "IAM user for the processing host (create its access key by hand)"
  value       = aws_iam_user.writer.name
}
