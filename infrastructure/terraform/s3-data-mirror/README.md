# SecID S3 Binary Mirror (Terraform)

Terraform for the S3 bucket that mirrors publisher binaries (`.pdf`, `.xlsx`, `.docx`, `.zip`) behind SecID. Decision record: [ADR-017](../../../DECISIONS.md#adr-017-public-s3-binary-mirror-with-account-regional-namespaces-and-requester-pays-for-public-government-and-open-legal-standards).

Bucket: **`secid-data-502869771730-us-west-2-an`** (`cino-prod` account, `us-west-2`). **Private since 2026-12-17** ([#580](https://github.com/CloudSecurityAlliance/SecID/issues/580)), with Requester Pays kept on. It is permanent: `prevent_destroy` makes Terraform refuse to delete or replace it.

## What may go in it

Only documents that would be safe to mirror publicly: public government publications and open standards (US public laws, NIST SPs, White House EOs, EUR-Lex texts, Canadian bills). Kurt, 2026-11-12: *"we mirror 'Safe' stuff like gov docs, public docs, not corp stuff, e.g. no csa"*.

This is narrower than the dataset's rule ([DATA-HOSTING-RULES.md Rule 0](../../../docs/reference/DATA-HOSTING-RULES.md)). Tier 2 (open web, no login) lets vendor material such as glossaries into the *text* repositories, but not into this bucket.

Never: CSA documents, corporate or vendor material even when it is on the open web, Tier 3 (free login), or Tier 4 paid standards (ISO/IEC and the like).

## Who can read it, and who pays

- **The bucket is private.** All four Block Public Access settings are on, and the bucket policy grants no read access to anyone outside CSA's account. It was public (any AWS account, paying its own way) from 2026-11-12 to 2026-12-17; access will be granted later through a separate system, in line with the `SecID-Data-*` repositories ([DECISIONS.md, 2026-12-17](../../../DECISIONS.md)).
- **Requester Pays stays on.** S3 rejects anonymous requests to a Requester Pays bucket, so every request must be signed, and every reader outside CSA's account must send `x-amz-request-payer: requester` (the bucket owner's own requests don't need it). If another account is granted read access later, it pays for its own requests and data transfer.
- **What CSA pays for:** storage (including retained versions), its own uploads, listings and downloads, and the requests [AWS bills to the bucket owner](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html) (for example, denied requests from within CSA's own account or organization).
- **HTTPS only.** The policy denies every request that doesn't use TLS.
- **Versioning is on,** so an overwritten or deleted file keeps its earlier copy. Versioning is not immutability; there is no Object Lock, so maintainers can purge a version that should never have been there.
- ACLs are disabled (bucket owner enforced). Unfinished multipart uploads are aborted after 7 days, so abandoned uploads don't accrue storage charges.

Reading from within CSA's account (`cino-prod`):

```bash
aws s3 cp --profile cino-prod \
  s3://secid-data-502869771730-us-west-2-an/data/control/gov/nist/800-53/rev5/NIST.SP.800-53r5.pdf .
```

## Object layout (ADR-014)

Keys follow the same mechanical derivation as the `SecID-Data-*` repositories ([DATA-HOSTING-RULES.md §4](../../../docs/reference/DATA-HOSTING-RULES.md)): SecID type, then the publisher domain in reverse-DNS, then the source name, then the version.

```
data/<type>/<tld>/<domain>/<name>[/<version>]/<publisher-filename>
```

- The `<version>` level appears **only when the SecID has a version**. For a source the registry does not version (most statutes), files sit directly under `<name>/`, and S3 object versioning keeps earlier fetches for maintainers.
- `<publisher-filename>` is the file name as the publisher served it, unchanged, for provenance.

| SecID | Object key |
|---|---|
| `secid:control/nist.gov/800-53@rev5` | `data/control/gov/nist/800-53/rev5/NIST.SP.800-53r5.pdf` |
| `secid:reference/whitehouse.gov/national-cybersecurity-strategy@2023` | `data/reference/gov/whitehouse/national-cybersecurity-strategy/2023/<publisher-filename>.pdf` |
| `secid:regulation/govinfo.gov/hipaa` | `data/regulation/gov/govinfo/hipaa/<publisher-filename>.pdf` |
| `secid:regulation/parl.ca/bill-c-34` | `data/regulation/ca/parl/bill-c-34/<publisher-filename>.pdf` |

## Running Terraform

Needs the `cino-prod` AWS profile (`aws sso login --profile cino-prod`).

```bash
terraform init      # uses the committed .terraform.lock.hcl (aws provider 6.73.0)
terraform plan      # expected: "No changes" once the committed config has been applied
terraform apply
```

**Rebuilding from scratch** (only if the bucket ever had to be re-created): a plain `terraform apply` is enough. The bucket policy grants nothing public, and Block Public Access is on, so there is no window in which the bucket could be open.

**Checking access after any apply.**

```bash
B=secid-data-502869771730-us-west-2-an; A=502869771730
# 1. Policy status: must show "IsPublic": false.
aws s3api get-bucket-policy-status --bucket $B --expected-bucket-owner $A --profile cino-prod
# 2. Requester Pays: must still show "Requester".
aws s3api get-bucket-request-payment --bucket $B --expected-bucket-owner $A --profile cino-prod
# 3. Unsigned request: must be refused (403).
curl -s -o /dev/null -w '%{http_code}\n' "https://$B.s3.us-west-2.amazonaws.com/"
# 4. Signed, from ANOTHER AWS account, with the payer header: must be refused (AccessDenied).
aws s3api list-objects-v2 --bucket $B --max-keys 1 --request-payer requester --profile <other-account>
```

**State is local, on purpose.** `terraform.tfstate` lives in this directory on the maintainer's machine and is gitignored. Kurt, 2026-11-13: *"the terraform state is ok, because this is a permanent s3 bucket"*. The bucket is created once and rarely changed, so a remote backend isn't worth having. If the state file is ever lost, rebuild it from the live bucket instead of re-applying:

```bash
B=secid-data-502869771730-us-west-2-an; A=502869771730
terraform import aws_s3_bucket.secid_data "$B"
terraform import aws_s3_bucket_public_access_block.secid_data "$B"
terraform import aws_s3_bucket_ownership_controls.secid_data "$B"
terraform import aws_s3_bucket_policy.secid_data "$B"
# Owner-pinned resources: the import ID must carry the account. Without it,
# Requester Pays and lifecycle plan a replacement (replacing Requester Pays would
# briefly open the bucket), and versioning never persists its owner pin.
terraform import aws_s3_bucket_request_payment_configuration.secid_data "$B,$A"
terraform import aws_s3_bucket_versioning.secid_data "$B,$A"
terraform import aws_s3_bucket_lifecycle_configuration.secid_data "$B,$A"
terraform plan      # should again show "No changes"
```

## CINO bucket rules (DEC-035, rule B14)

This module follows CINO-Engineering [DEC-035](https://github.com/CloudSecurityAlliance-Internal/CINO-Engineering/blob/main/DECISIONS.md) for S3:

- **Account regional namespace.** The name ends `-<account>-<region>-an` and is created with `bucket_namespace = "account-regional"`. No other account can ever hold this name.
- **Owner pinned.** `allowed_account_ids` stops Terraform running in any other account, and `expected_bucket_owner` makes S3 refuse calls if the bucket isn't owned by `502869771730`. Pass `--expected-bucket-owner 502869771730` on CLI calls too.
- **IAM grants by name carry the account.** This module has none. Any future IAM policy that grants access to this bucket by name, such as an upload role for CI, must include the condition `"StringEquals": {"s3:ResourceAccount": "502869771730"}`. The bucket's own policy doesn't need it, because it is attached to this bucket and cannot reach another.
- **Never deleted.** `prevent_destroy` on the bucket. If the mirror is ever retired, empty it and keep it as a tombstone; don't delete it.
