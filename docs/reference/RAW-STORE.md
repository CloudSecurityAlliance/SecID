# SecID raw store

What SecID's processing fetches, kept so it can be reprocessed, and the rules for deciding when something actually changed. Infrastructure: [`infrastructure/terraform/s3-raw-store/`](../../infrastructure/terraform/s3-raw-store/). Decision: [DECISIONS.md](../../DECISIONS.md), 2026-12-14.

## Why keep originals at all

SecID publishes structured, extracted content (Markdown, JSON), never raw downloads ([DATA-HOSTING-RULES.md](DATA-HOSTING-RULES.md), Purpose). Extraction improves over time: a better PDF converter, a parser that captures one more field. Keeping what we fetched lets us rerun extraction without fetching everything again from publishers who are often slow or rate-limited.

Kurt, 2026-12-14: *"I;m not sure we want to be so paranoid about keeping the originals, but lets go with it for now."* So the store is simple: content-addressed, private, versioned as a safety net, and without write-once locking.

## Two buckets

| | Raw store (private) | Public mirror (ADR-017) |
|---|---|---|
| Holds | Everything fetched, including pages with personal contact details, vendor material and anything we may not redistribute | Only binaries the copy policy lets out |
| Layout | Content-addressed, plus indexes | SecID layout, the same paths as the `SecID-Data-*` repositories (ADR-014) |
| Read by | SecID's own tooling | Anyone (Requester Pays) |

The SecID layout is part of the value where people look things up: the public mirror and the repositories. The raw store files objects by content, because a fetched file often has no SecID yet, one file can serve several SecIDs, and mappings change; the `by-secid/` index gives the SecID view without moving objects.

## Layout

```
sha256/ab/cd/<sha256>               the bytes, as fetched
sha256/ab/cd/<sha256>.meta.json     facts known when the object was stored; written once
sha256/ab/cd/<sha256>.status.json   what has been learned since; rewritten on each check
urls/<reverse-dns host>/<sha256 of URL>.json   each URL's history: its distinct contents over time
fetches/<reverse-dns host>/YYYY/MM/DD.jsonl    every fetch: URL, time, status, headers, sha256, outcome
by-secid/<type>/<reverse-dns>/<name>/<item>.json   SecID → the objects that hold it
```

The working records live in the processing host's database; `urls/`, `fetches/` and `by-secid/` are exported to the bucket so it is understandable on its own.

## Metadata

**`.meta.json`** (written once):

```json
{
  "sha256": "cd34…",
  "size": 1602358,
  "type": "application/pdf",
  "first_seen": {"url": "https://csrc.nist.gov/…/140sp4943.pdf", "at": "2025-11-14T…Z", "headers": {"etag": "…", "last-modified": "…"}},
  "previous": [{"url": "https://csrc.nist.gov/…/140sp4943.pdf", "sha256": "ab12…"}],
  "derived": [
    {"level": "text", "extractor": "trafilatura", "version": "2.0.0", "sha256": "…"},
    {"level": "meaning", "extractor": "cmvp-certificate", "version": "1.3.0",
     "source": "<repository URL of the extractor, at a commit>", "sha256": "…"}
  ],
  "fetched_by": "<tool and version>"
}
```

**`.status.json`** (rewritten on each check):

```json
{
  "sha256": "cd34…",
  "urls": [{
    "url": "https://csrc.nist.gov/…/140sp4943.pdf",
    "first_checked": "2025-11-14", "last_checked": "2026-12-14", "checks": 13,
    "still_current": true,
    "next": null,
    "ignored_changes": [
      {"at": "2026-03-14", "rules": ["csrc.nist.gov/footer-year"], "diff": "…"}
    ]
  }]
}
```

- **Lineage is per URL.** The same bytes can sit at two URLs, and each can move on to different content at different times. `previous` (known when the object is stored) and `next` (known later) always name their URL.
- **Check history is information.** "Checked monthly for five years, never changed" is a stability signal for readers and sets the refresh interval: it becomes the measured `change_rate` in [`SecID-Data/index.csv`](https://github.com/CloudSecurityAlliance-DataSets/SecID-Data/blob/main/index.csv).

## Has it changed? Three levels

| Level | Hashed | Ignores | Use |
|---|---|---|---|
| **raw** | The bytes as fetched | nothing | Storage identity |
| **text** | Main content after generic boilerplate removal | navigation, footers, scripts | Default signal for ordinary web pages |
| **meaning** | Canonical JSON (sorted keys) from a source-specific parser | everything but the fields that matter | The strongest signal; preferred wherever a parser exists |

A change is **real** when the highest level available for the source changes. Only real changes trigger reprocessing and a new published version.

**A derived hash is only meaningful relative to the tool that made it.** Each records its extractor, version and source (code at a commit), so anyone can rerun it on the raw bytes and get the same hash. That is what makes extraction verifiable (GOALS.md). Compare hashes only from the same extractor version. When an extractor is upgraded, recompute its hashes over the stored objects and record the upgrade as an extractor event, not as changed content.

## The fetch flow

1. **Conditional fetch** with the stored `ETag` / `Last-Modified`. On `304 Not Modified`, update `last_checked` and stop.
2. **Same bytes:** update `last_checked` and stop.
3. **Different bytes, but the source's normalizer explains the difference** (for example the copyright year or the navigation changed): **do not store a new object.** Update `last_checked` and append an `ignored_changes` note naming the rules that matched, with a short diff so a wrong rule can be found and corrected later.
4. **Different, and no rule explains it:** store the new object, link `previous` and `next`, and classify the difference:
   - a local model labels it trivial or substantive and, if trivial, proposes a rule;
   - the frontier model reviews proposals and turns confirmed ones into normalizer code, with the real diff as the rule's test case;
   - a person sees only genuinely new categories.

Kurt, 2026-12-14: *"this is a perfect use case for AI that then generates software that makes this efficient at scale as we learn what changes to ignore"*. Over time step 4 becomes rare and step 3 does the work, cheaply and deterministically.

**What not to ignore.** A "Withdrawn" banner, a "superseded by" notice in a sidebar or a status line in a footer is content, even where it sits in what looks like boilerplate. Source parsers treat these as fields, and normalizer rules must not remove them.

## Access

- The raw store is private: public access fully blocked, SSE-S3 encryption, TLS only.
- The processing host writes with one IAM user that may read and list both buckets, and may not delete objects or change either bucket's configuration. Its access key is created by hand, outside Terraform state.
- **Create-only writes.** Raw objects, their `.meta.json`, and everything in the public mirror can only be created, never overwritten (S3 conditional writes, enforced in IAM). Otherwise an overwrite followed by the 90-day expiry of old versions would amount to a delete, and a leaked key could replace public documents. Only `.status.json` and the `urls/`, `fetches/` and `by-secid/` indexes are rewritable. Replacing a published mirror document is a maintainer action.
