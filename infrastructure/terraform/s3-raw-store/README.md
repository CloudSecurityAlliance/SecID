# SecID raw store (Terraform)

Terraform for SecID's **private** raw store: everything SecID's processing fetches, kept as fetched so it can be reprocessed when extraction improves. Design: [RAW-STORE.md](../../../docs/reference/RAW-STORE.md). Decision: [DECISIONS.md](../../../DECISIONS.md), 2026-12-14.

Bucket: **`secid-raw-502869771730-us-west-2-an`** (`cino-prod`, `us-west-2`), permanent (`prevent_destroy`).

## How it differs from the public mirror

| | Raw store (this module) | Public mirror ([s3-data-mirror](../s3-data-mirror/)) |
|---|---|---|
| Holds | Everything fetched, including pages with personal contact details and content we may not redistribute | Only binaries the copy policy lets out |
| Access | Private; public access fully blocked | Public, Requester Pays |
| Layout | Content-addressed (`sha256/…`) plus indexes | SecID layout (ADR-014 paths) |

## What it creates

- The bucket: ACLs off, public access blocked, SSE-S3 encryption, TLS-only policy.
- Versioning, with old versions expiring after 90 days: a safety net for the `*.status.json` files, which are rewritten on every check.
- Lifecycle: raw objects under `sha256/` go to Intelligent-Tiering; incomplete multipart uploads are aborted after 7 days.
- IAM user `secid-raw-store-writer` for the processing host: read and list on both buckets. **No delete, and no bucket configuration rights.** Writes are create-only (S3 conditional writes, `If-None-Match: *`) for raw objects, their `.meta.json`, and everything in the public mirror. Only `.status.json` and the `urls/`, `fetches/` and `by-secid/` indexes may be overwritten. The writing code must send `If-None-Match: *` on create-only puts (boto3: `IfNoneMatch="*"`); a `412 Precondition Failed` means the object already exists, which for content-addressed keys is success.

## After `terraform apply`

Create the writer's access key by hand, so it never lands in Terraform state, and install it on the processing host only:

```sh
aws iam create-access-key --user-name secid-raw-store-writer --profile cino-prod
```

Rotate it at least every 90 days. A later improvement is IAM Roles Anywhere (certificate-based, no long-lived key).

## Apply

```sh
terraform init
terraform plan   # check: one bucket, its settings, one IAM user and inline policy
terraform apply
```
