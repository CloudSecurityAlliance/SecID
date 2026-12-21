# SecID Data Hosting Rules

How we decide what data to host, where it goes, and how to handle licensing.

> **Status (2026-12-17): every `SecID-Data-*` repository is private.** Access will be granted later through a separate system. Until then:
> - Where this document says *publish*, *host publicly* or *serve*, read it as **eligible for release** through that system.
> - Where it says *public repository*, read it as the private data repository.
>
> The access tiers (Rule 0) still decide what is eligible. See [DECISIONS.md, 2026-12-17](../../DECISIONS.md).
>
> **The pointers are public:** every identifier each provider has issued, with its link, is published in [SecID-Links](https://github.com/CloudSecurityAlliance/SecID-Links) (#584). The content behind them stays private.

## Purpose: easy to find, easy to consume, reliable, every version kept (2026-12-13)

SecID's data work exists to make security knowledge **easy for an AI to find and consume**, in Markdown, structured JSON, or both. Holding a copy is a means, not the goal. Kurt, 2026-12-13:

> *"one of the major goals is to make this information easy for the AI to find and consume so that means also reliable so for example the GDPR is relatively easy to find and relatively easy to consume, but the machine readable version I have is much much easier and more reliable and things like the GDP are change very rarely and we also wanna make sure we keep the various versions of. So especially something like CVE which is hosted in GitHub, you have not only all the data in a structured format, but you have all the past versions. Essentially, if something is hosted in GitHub, unless it's a complete mess like CWE with their XML format, Chances are we are not going to need to mirror or copy and distribute it because we can just point out the files and GitHub, and also that means deleted files will be recoverable in the get of history and any changes will be recoverable."*

Every source should have four properties: **easy to find, easy to consume, reliable, and every version kept.** Rules 1–3 below say when hosting supplies a missing property. In short:

| Upstream | Decision | Example |
|---|---|---|
| On GitHub, clean structured format | **Point at the files.** Git history already keeps every version and recovers deletions | cvelistV5, GHSA, OSCAL |
| Messy format (XML dump, PDF, HTML), small, changes slowly | **Host an AI-ready form** (Rule 2) | CWE (~1,000 entries in XML) |
| Not on GitHub, rarely changes, versions matter | **Host the machine-readable form and keep every version** | GDPR and most law |
| Clean structured format with a reliable API, large, changes fast | **Point, and provide tools** (schema, parsing instructions, converters such as JSON to Markdown) | NVD ([#549](https://github.com/CloudSecurityAlliance/SecID/issues/549)) |

**What we publish is the structured, extracted content, never raw downloads** (*"our copy/distrbution of the data is also not the raw data, but the structured, extracted, good stuff"*, Kurt, 2026-12-13). Markdown and JSON go to the `SecID-Data-*` repositories on GitHub. Original binaries such as PDFs go to the public S3 mirror (ADR-017), where Rule 0 allows.

## The Three Rules (plus Rule 0)

### Rule 0: The Four-Tier Access & License Rule (2026-11-09)

**This gates everything else.** On 2026-11-09, Kurt established the general 4-tier rule governing what goes into the public dataset repositories (`SecID-Data*` and `dataset-public-laws-regulations-standards`) versus `dataset-private-laws-regulations-standards`:

> *"so in general anything we get from a public gov website, goes into the public dataset repo regardless of license. in general if it's on the web, and there's no login, we treat it as if we can mirror it. if there is a free login, ask me, and if it' a paid login, or paid access like iso.org, we do NOT mirror it publicly ever unless there is a specific exception granted, and it would have to be explicit and well documented and have solid reasons for it."* — Kurt Seifried, 2026-11-09

| Tier | Access / Source Category | Public Hosting Action | Examples |
|---|---|---|---|
| **Tier 1: Public government website** | Any document, statute, regulation, control catalog, glossary, or strategy fetched from a public government or intergovernmental website | **Host publicly** in `SecID-Data*` (and `dataset-public-laws-regulations-standards`) **regardless of license**. Preserve attribution and upstream license fields in `-metadata.json` (`publicly_redistributable: true`). | National security, defense, cybersecurity & AI strategies (`404` editions), government glossaries (`bsi.bund.de/glossary`), national eID / payment / cyber frameworks |
| **Tier 2: Public web, no login required** | Any document, specification, control framework, or glossary publicly accessible on the web without a login | **Host publicly** in `SecID-Data*` (and `dataset-public-laws-regulations-standards`). Treat open-web no-login material as publicly mirrorable with attribution and source terms preserved in `-metadata.json`. | Open standards (`owasp.org`, `mitre.org`, `etsi.org`; `aicpa.org/tsc` was listed here until 2026-11-14, but its download needs a free account, so it is Tier 3: [correction](../../DECISIONS.md#2026-11-14-corrections-point-once-a-misdated-quote-and-the-hosting-rules)), public vendor security glossaries (`cloudflare.com`, `microsoft.com`, `cisco.com`, `apple.com`, `paloaltonetworks.com`) |
| **Tier 3: Free login required** | Content behind a free account registration or click-through login wall | **Ask Kurt first** (open a `needs-kurt` issue in `CSA-Internal-Governance/SecID` before mirroring publicly). Until approved, register IDs/metadata in `SecID/registry/` and keep any local/private copy out of public repos. | CIS Benchmarks (`cisecurity.org`), Open Group (`opengroup.org/togaf`, `open-fair`), NFPA (`nfpa.org/1600`) |
| **Tier 4: Paid login / paid access / members-only** | Paywalled standards, commercial subscriptions, or member-restricted portals | **DO NOT mirror publicly ever** unless a specific, explicit, well-documented exception with solid reasons is granted. Keep extracted reference copies strictly in `dataset-private-laws-regulations-standards`, and register only uncopyrighted identifiers, titles, and URLs in `SecID/registry/`. | `iso.org`, `iec.ch`, `bsigroup.com`, `cen.eu`, `isaca.org`, `hitrustalliance.net`, `securityforum.org`, `sharedassessments.org`, `swift.com` |

| License / Access Status | Action |
|---|---|
| **Public domain / CC0 / US government work / EU legislation** | Host freely (Tier 1). Include attribution. |
| **Public government or IGO website (any stated portal license)** | **Host publicly (Tier 1)** with attribution and source license caveats preserved in `-metadata.json`. |
| **Permissive open license (Apache 2.0, CC BY, MIT) or Share-alike (CC BY-SA)** | Host publicly (Tier 2) with attribution and license preserved. |
| **Public web with no login (custom website terms / vendor copyright footer)** | **Host publicly (Tier 2)** with attribution and source terms preserved in `-metadata.json`. |
| **Free login / registration wall** | **Ask Kurt first (Tier 3)** before mirroring publicly. |
| **Paid login / paid access / members-only (`iso.org`, etc.)** | **DO NOT HOST PUBLICLY (Tier 4)** unless an explicit, well-documented exception with solid reasons is granted. Registry entry with description + purchase/access URL only (full text stays in `dataset-private-laws-regulations-standards`). |
| **User-generated content** (social media, forums) | Archive for preservation (Rule 1) with clear provenance. Don't claim ownership. Link to original. |

**Restated by Kurt on 2026-12-13** ([#547](https://github.com/CloudSecurityAlliance/SecID/issues/547)), with two refinements to the tiers above:

> *"we *try* to respect the license, but for things released by governments, on public websites that don't require a login, we're going to treat that as being public, and we can make a copy and distribute it. for stuff that requires a login, depending on how the login works, we may also copy it and distribute it. for stuff that is NOT a government, we're going to be more careful, but again if it's public without a login, we will review and probably copy/distribute it. if it requires a login, and especially if it requires payment, we will likely NOT copy/distribute it. and if it's special stuff like ISO, we definitely do not copy/distribute it."*

- **Government content behind a login** is decided case by case by how the login works, rather than always going to Tier 3.
- **Non-government public content** (Tier 2) is reviewed before it is published, and is usually published.

Tier 1 and Tier 4 are unchanged.

### Rule 1: Persistence Risk

Host the data when the source might disappear.

Examples:
- Tweets/Bluesky posts about vulnerabilities (deletion risk)
- Paste site disclosures (expiration by design)
- Blog posts on ephemeral platforms (site shutdown risk)
- Reddit threads (moderation/deletion risk)

### Rule 2: AI-Unfriendly Format

Host the data when it exists in a reliable place but isn't consumable per-item by AI agents.

Examples:
- CWE — reliable at mitre.org but distributed as a monolithic XML dump, not per-weakness JSON
- GDPR — reliable at EUR-Lex but it's HTML, not per-article structured JSON
- CCM/AICM — reliable at cloudsecurityalliance.org but it's Excel spreadsheets in ZIP bundles
- NIST 800-53 — reliable at csrc.nist.gov but scattered across nested web pages
- OWASP Top 10 — reliable at owasp.org but it's web pages, not per-item data

### Rule 3: Synthesis Needed

Host the data when the raw source is reliable and accessible, but the useful knowledge needs to be extracted or condensed from noisy/scattered content.

Examples:
- Reddit vulnerability discussion (50 replies → key facts, timeline, vendor response)
- Twitter disclosure thread (8 tweets → structured disclosure with affected product, PoC, vendor status)
- Mailing list thread on oss-security (20 emails → structured vulnerability report)
- Conference talk (45-min video → technique description, affected systems, detection methods)
- Blog post series (3 posts → consolidated timeline and root cause analysis)

## What We Don't Host

Data that already has good machine-readable, per-item, reliable sources:

| Source | Why Not | Use Instead |
|--------|---------|-------------|
| CVE records | cvelistV5 is per-record JSON in GitHub | `github.com/CVEProject/cvelistV5` |
| NVD data | NIST provides a structured API and bulk feeds; measured 2026-12-13 at 444,338 CVE records (3.0 GB raw JSON) changing ~1,500 a day | `services.nvd.nist.gov/rest/json/cves/2.0`; SecID provides the schema reference, parsing instructions and a JSON-to-Markdown converter instead of data ([#549](https://github.com/CloudSecurityAlliance/SecID/issues/549)) |
| GHSA | GitHub advisory database is per-advisory JSON | `github.com/github/advisory-database` |
| ATT&CK | MITRE publishes STIX JSON (Apache 2.0) | `github.com/mitre-attack/attack-stix-data` |
| ATLAS | MITRE publishes YAML | `github.com/mitre-atlas/atlas-data` |
| Vendor advisories | Red Hat, Debian, etc. have reliable APIs/feeds | Registry points to their sources |
| ISO standards | Paywalled — we can't host the content | Registry entry with description + purchase URL |

## License Assessment for Known Sources

| Source | License | Can Host? | Notes |
|--------|---------|-----------|-------|
| CWE (MITRE) | MITRE CWE Terms of Use | **Yes** | Include full ToU + attribution |
| OWASP Top 10 / LLM Top 10 | CC BY-SA 4.0 | **Yes** | Attribute OWASP, share-alike applies |
| NIST 800-53 / CSF / AI RMF | US government work (public domain) | **Yes** | Attribution appreciated but not required |
| GDPR / AI Act / NIS2 / DORA | EU legislation (EUR-Lex reuse policy) | **Yes** | Attribution to EUR-Lex |
| National security, defense, cybersecurity & AI strategies (government & IGO) | Public-release government / intergovernmental publications (Tier 1) | **Yes** | Per 2026-11-09 directive, all 404 registered strategy editions (`reference/`, `subtype: ["strategy"]`) are hosted publicly with attribution and source license caveats preserved |
| Public web vendor & government glossaries (no login required) | Open-web / public government pages (Tier 1 & Tier 2) | **Yes** | Per 2026-11-09 4-tier rule, no-login public web glossaries (`bsi.bund.de`, `cloudflare.com`, `microsoft.com`, `cisco.com`, `apple.com`, `paloaltonetworks.com`, etc.) are hosted publicly with attribution |
| CSA CCM / AICM | CSA-owned (Tier 2 public download) | **Yes** | First-party CSA flagship corpus (`SecID-Data-cloudsecurityalliance.org`) |
| CIS Benchmarks / Open Group (TOGAF, Open FAIR) / NFPA | Free login / registration required (Tier 3) | **Ask Kurt first** | Register control/section IDs in `SecID/registry/`; ask Kurt (`needs-kurt`) before mirroring prose publicly |
| ATT&CK / ATLAS | Apache 2.0 | Yes but unnecessary | Excellent per-item sources exist |
| CVE data | CVE Terms of Use | Yes but unnecessary | cvelistV5 already provides this |
| ISO / IEC / BSI / CEN / ISACA / HITRUST / SWIFT standards | Paid access / members-only (Tier 4) | **NO** | Never mirror publicly without an explicit, well-documented exception; registry IDs + metadata only (`dataset-private` for internal reference) |
| IEEE standards | Paid access (Tier 4) | **NO** | Registry description + IDs only |
| Twitter/X posts | User content, platform ToS | **Carefully** | Archive for preservation, cite original |
| Reddit posts | User content, Reddit ToS | **Carefully** | Archive for preservation, cite original |

## From discovery to publication: the research loop and the pipeline (2026-12-15)

How every SecID-Data-* repository finds, sizes, fetches, examines and records content (#562). Agreed with Kurt on 2026-12-15. The design aims to spend effort where it finds in-scope material, and to leave no doubt about what was examined.

### The domain research loop

1. **Something of interest turns up:** an artifact (a paper, a control set), a set of things, or an organisation. It may come from SecID feedback, a reference in another document, or a question.
2. **Expand to the whole domain.** Who publishes it, and what else do they publish: sites and subdomains, programs, datasets, GitHub repositories, publication series, and the other things they do.
3. **Inventory and size it:** content types, volume, formats, rate of change, licence, how hard it is to retrieve, and whether a clean upstream exists.
4. **Judge scope set by set** against the scope test ([CLASSIFY.md Step 0](../guides/CLASSIFY.md#step-0-is-it-in-scope)): clearly in, clearly out, or uncertain.
5. **Decide placement:** its own SecID-Data repository, inside another (a jurisdiction's, or the shared one), or point-only (§3 and the purpose section above).
6. **Record it:** a catalogue of every source in the repository (for example `index.csv`), its `SCOPE.md`, and SecID registry entries for the identifiers.

Sense-making should settle most sources, because most are clearly security or clearly not. Sampling is for the genuinely uncertain.

### The processing pipeline

1. **Download** what the loop chose. Point-only sources (such as NVD) are not downloaded or extracted at all. They are listed with notes on how to get and parse them, and the pipeline below does not apply to them.
   - **clearly in scope:** all of it;
   - **clearly out of scope:** nothing. The source is listed once, with the reason. If its catalogue is known, each catalogued document gets a ledger row with status `excluded-set`;
   - **uncertain:** a random sample of 10–100 documents first (see *Sampling* below), then decide whether to download the rest. If the rest is not downloaded, its catalogued documents are still recorded in the ledger as `not-downloaded`, pointing to the sample.
2. **Extract every downloaded document,** whether or not it turns out to be in scope.
   - **Text and structure:** Microsoft MarkItDown first, to Markdown, plus structured JSON (headings, sections, tables, pages, metadata).
   - **AI models where software falls short:** scanned pages (OCR), complex tables, figures.
   - **Quality check per document:** a low score routes the document to the AI models instead of keeping a bad extraction.
   - **Storage:** originals and extractions go to the private raw store ([RAW-STORE.md](RAW-STORE.md)), each extraction naming the tool and model versions that made it.

   Extracting everything means screening, re-screening and better extraction never need a second download.
3. **Pass 0: concept scan over everything extracted.** Deterministic Python with no language model: matching against term lists drawn from SecID's own sources (glossaries, CWE, ATT&CK), plus key phrases. It records hits by field and page.
   - It is cheap enough to run on everything extracted, including sets excluded by sample, and to re-run whenever the term lists grow.
   - It can only scan what was downloaded. Documents left `not-downloaded` are recorded as unscanned; they are caught by re-sampling, or by downloading the set when capacity allows.
   - It is the **surprise detector:** a hit sends that document to examination.
   - It focuses the models on the pages that matter.
   - **It never excludes anything on its own.**
4. **Model examination, prioritised.** Two passes per document:
   - a one- or two-sentence **summary** written from the content;
   - a **scope scan** listing each in-scope finding with its location, field and substance (a passing mention, a section, or the main topic).

   It is spent where it pays:
   - mixed sets are **sampled**;
   - many hits mean examine the whole set;
   - no hits mean `excluded-by-sample` for now;
   - documents flagged by pass 0 are examined straight away;
   - the rest is **backfilled** as capacity allows, lowest-confidence exclusions first.
5. **Include early, exclude only on evidence.**
   - A document can be included from what it is, such as its series or an unambiguous title.
   - It is excluded only after its own examination, or as part of a set whose sample found nothing.
   - A wrong inclusion costs a reviewer a minute; a wrong exclusion silently loses the document.
6. **Two decisions per document,** each with a threshold set per publisher in its `SCOPE.md`:
   - **list it in SecID?**
   - **distribute its extraction in the public repository?** This depends on the licence.

   For example, NIST requires a section or more, or the main topic. A White House executive order counts on a passing mention of AI.
7. **Record everything in the screening ledger** (below).

**Sampling.** A sample must be **random and spread across the set**: drawn at random within each sub-series, decade or other natural grouping, in proportion to size. It is never the first or most convenient documents, so a cluster of in-scope documents in one corner of the set can't be missed by construction. The ledger records how the sample was drawn (the groups, the counts, and the random seed), so it can be checked and repeated.

**If a random sample of n finds nothing, the share in scope is probably below about 3/n.** For 100 documents that is about 3%: near enough to nothing for a typical set, but around 100 documents among NIST's 3,653 IRs. So the sample grows with the set, and large high-value sets are examined in full.

### The screening ledger

Every SecID-Data repository keeps a ledger of every document it knows of, whether downloaded or only catalogued. A missing document is then never ambiguous: not yet processed, excluded, not downloaded, or unavailable. Each row records:
- the document ID and title;
- its **status:** `pending`, `in-scope`, `out-of-scope` (examined), `excluded-by-sample` (downloaded but not examined, pointing to its sample), `not-downloaded` (catalogued only, pointing to its sample; not scanned), `excluded-set` (part of a set judged clearly out of scope, pointing to that judgement; not downloaded or scanned), `unavailable` or `unreadable`;
- the **summary,** showing the document was examined;
- the **pass 0 hits** and the **scope findings,** with pages;
- **both decisions,** with reasons;
- **who decided** (the model and its version, and whether a person or a second model checked it), and the date.

The ledger lists out-of-scope titles in the data repository, not in SecID. Originals, and extractions of out-of-scope documents, stay private.

**What the public ledger may show follows the source's access tier** ([Rule 0](#rule-0-the-four-tier-access--license-rule-2026-11-09)). Summaries and findings are drawn from the document's content, so they are published only where the content itself could be:
- **Tier 1 (public government website):** the full ledger is public.
- **Tier 2 (public web, no login):** the full ledger is public once the source has passed the same review as its content.
- **Tier 3 (free login):** the summary, findings and detailed reasons stay private unless publishing is approved. The public ledger carries the ID, title, status and a reason code (for example `outside-fields` or `passing-mention`).
- **Tier 4 (paid):** the public ledger carries only the ID, title, status and a reason code, never a reason drawn from the content. Everything else stays private.

The ledger makes three things cheap:
- **re-screening** when scope or a threshold changes;
- **scoring the models,** by spot-checking rows;
- **finding new documents,** which appear as `pending`.

### Special-case publishers

High-value, high-volume publishers whose in-scope work is spread across mixed series get more of the examination budget. NIST is the first, and MITRE the next. Each repository's `SCOPE.md` says how. NIST, for example, downloads and extracts its whole publication catalogue. It examines the security series first, then the mixed series by yield, and backfills the rest.

### Document families: taste first (2026-12-20)

A **family** is a kind of document from one source: one scheme's certification reports, one numbered series, press releases. Before a family is processed, an AI tastes a small sample (5–10 documents across size and date, plus outliers) and records what the documents are, how many, how important, and whether and how to spend effort on them. Each family gets an effort tier:

- **catalog only:** the reason is recorded once for the family, and every known document keeps its own ledger row;
- **light:** the generic card plus a model summary and scope decision per document;
- **full:** a family processor that extracts identifiers, fields and structured contents deterministically, with the model kept for what is unique to each document.

A tasting can include a family on sight, but excluding an uncertain one needs a sample sized by the rule under *Sampling* above (a family clearly out of scope is still judged on sight and recorded as `excluded-set`). Sampled documents keep their own examined status in the ledger; the rest point to the family decision. A sample that finds anything in scope rules out catalog only: the family moves to light or full, or its in-scope part becomes a family of its own. Family definitions, tasting notes and processors live in the source repository's `families/` folder; the tasted documents become the processor's test cases. A document that does not fit its family's profile is flagged. See the [2026-12-20 decision](../../DECISIONS.md).

### Test before scaling

Before any bulk run, the models are tested on an **answer key** of about 150 deliberately hard documents. They must reach the **95% accuracy bar** for extraction quality, summaries and scope decisions alike. The test is re-run for each new kind of data.

## Data Repository Structure (SecID 2.0)

> **Historical note (2026-11-06):** Earlier drafts of this document (and [`SecID#64`](https://github.com/CloudSecurityAlliance/SecID/issues/64)) proposed per-type repositories (`SecID-weakness`, `SecID-control`, …) and a `data_federation` registry field, and [`ADR-011`](../../DECISIONS.md#adr-011-data-repositories-shard-by-region-keyed-by-the-authority-behind-the-material) explored regional repositories (`SecID-Data-North-America`, …). Those were superseded by [`ADR-010`](../../DECISIONS.md#adr-010-secid-20-serves-content-the-registry-is-unchanged), [`ADR-013`](../../DECISIONS.md#adr-013-a-single-source-corpus-promotes-out-of-its-region-repository-at-a-size-threshold), [`ADR-014`](../../DECISIONS.md#adr-014-every-secid-data--repository-uses-one-layout-mirroring-the-registry), and the 2026-11-06 **Domain-First Exhaustive Extraction & Zero-Egress GitHub Serving** decision below.

### 1. Zero-Egress Serving via GitHub (`raw.githubusercontent.com`)

> **Superseded for now (2026-12-17):** the data repositories are private, so `raw.githubusercontent.com` links into them do not resolve for the public. This includes the existing links in `registry/control/mil/disa.json`. The section below describes the original design.

SecID 2.0 serves public structured content directly from GitHub repositories under `CloudSecurityAlliance` via `raw.githubusercontent.com` (shelving Cloudflare R2 / S3 serving so transfer and storage costs stay `$0` and every dataset is trivially `git clone`-able and git-tag-versioned):

- **The registry schema is unchanged (`ADR-010`):** Registry `match_nodes` point to extracted content using standard `data.url` templates (on subpath child nodes) and `data.urls[]` entries (on document-level source nodes) with `"format": "json"` (or `"markdown"`) and `"parsability": "structured"` (`content_type` is omitted on `raw.githubusercontent.com` URLs because GitHub serves raw files with HTTP `Content-Type: text/plain`). No custom `data_federation` field is used.
- **`SecID-Service` never proxies payload bytes:** The Worker resolves the SecID to its deterministic `raw.githubusercontent.com` URL (alongside the official publisher URL; not yet true for the `#section` links added in #278, which return only the dataset copy until the registry format carries both), and callers/SDKs fetch the JSON or Markdown directly from GitHub's CDN.

### 2. Upstream Catalog Discovery, Domain-First Exhaustive Local Extraction & Sizing Before Committing to Git

Because **`git rm` does not reclaim space in `.git/objects/pack`** (without history-rewriting force-pushes that break clones and tags), we **never** commit half-extracted or binary-bloated content to a `SecID-Data*` repository with the plan to delete or split it later:

1. **Upstream catalog & publishing architecture discovery first ([`#244`](https://github.com/CloudSecurityAlliance/SecID/issues/244)):**
   - Before running bulk extraction for a jurisdiction or standards authority, map its complete upstream publishing architecture and catalog:
     - **Jurisdictions** split laws across multiple official portals by lifecycle stage (e.g., US bills on `congress.gov`, enacted Public Laws on `govinfo.gov`, codified U.S. Code on `uscode.house.gov`, codified agency regulations on `ecfr.gov`, and daily rules/Executive Orders on `federalregister.gov` and `whitehouse.gov`; Canada bills on `parl.ca` and consolidated Acts/Regulations on `laws-lois.justice.gc.ca`; UK Acts/SIs on `legislation.gov.uk`; EU CELEX texts on `eur-lex.europa.eu`; Japan laws on `laws.e-gov.go.jp`; Germany federal laws on `gesetze-im-internet.de`).
     - **Standards & control authorities** (`nist.gov`, `mitre.org`+`cve.org`, `cisa.gov`, `fedramp.gov`, `cloudsecurityalliance.org`, `owasp.org`+`cyclonedx.org`, `openssf.org`+`spdx.dev`, `ietf.org`) are inventoried against their full upstream catalogs before extraction.
     - **Paywalled / membership SDOs (`Rule 0`, [`#255`](https://github.com/CloudSecurityAlliance/SecID/issues/255)):** `iso.org`+`iec.ch`, `isaca.org`, `isc2.org`, `cisecurity.org`, `pcisecuritystandards.org`, `aicpa.org`, `hitrustalliance.net`, `cen.eu`, `sans.org`+`giac.org`, and `comptia.org` *(`etsi.org` was listed here until 2026-11-14; its deliverables download without a login, so it is Tier 2, as Rule 0's examples already say: [#285](https://github.com/CloudSecurityAlliance/SecID/issues/285))* have `0 MB` of copyrighted prose in public `SecID-Data*` repositories *(correction, 2026-11-14: the interim public dataset, `dataset-public-laws-regulations-standards`, held four such documents from its first commit until 2026-11-13: HITRUST CSF v11.3.0, AICPA TSC 2017, CIS Controls v8, and PCI DSS 3.2.1, 4.0 and 4.0.1. They were moved to `dataset-private-laws-regulations-standards` and removed from the history of all 13 public branches. Old commit IDs and pull-request refs still reach them on GitHub, a residual exposure Kurt accepted on 2026-11-13; see the [correction](../../DECISIONS.md#2026-11-14-corrections-point-once-a-misdated-quote-and-the-hosting-rules))*, but their complete standard and control/clause ID catalogs (`known_values` / child `match_nodes`) are registered in `CloudSecurityAlliance/SecID/registry/` so resolution and crosswalks work 100%.
2. **Exhaustive local extraction & text-only policy (no binary bloat):**
   - Only deterministic, human-diffable text (`.json`, `.md`, `.csv`, `.yaml`) enters `SecID-Data*` git history. Binary source files (`.pdf`, `.xlsx`, `.docx`, `.zip`) and PDF-extracted page/figure images (`.jpeg`, `.png`) must never be committed to `SecID-Data*` (text-only JSON/Markdown delta-compresses ~5–10x in Git — e.g., `SecID-Data-disa.mil` holds 54,185 JSON files / 245 MB on disk in an **18 MiB** `.git` packfile).
3. **Umbrella Domain Grouping, Sector Metadata & Legal-Layer Modeling ([`#245`](https://github.com/CloudSecurityAlliance/SecID/issues/245), [`#256`](https://github.com/CloudSecurityAlliance/SecID/issues/256)):**
   - **Umbrella grouping preserves `ADR-014` paths:** Rolling a sibling domain (such as `cve.org` into `SecID-Data-mitre.org`, `cyclonedx.org` and `owaspai.org` into `SecID-Data-owasp.org`, `ico.org.uk` into `SecID-Data-uk`, `gesetze-im-internet.de` into `SecID-Data-de`, `cert-in.org.in` and `rbi.org.in` into `SecID-Data-in`, `tc260.org.cn` into `SecID-Data-cn`, or `uscode.house.gov` into `SecID-Data-gov`) never changes its SecID namespace or its internal `data/<type>/<tld>/<domain>/<name>/<version>/...` path.
   - **Sector (`financial`, `healthcare`, `transportation`, `energy`, `telecom`, `government`, `cross-sector`) is a metadata/index axis, not a repository boundary:** National banking/healthcare rules (`fsa.go.jp`, `mhlw.go.jp`, `govinfo.gov/hipaa`, `ecfr.gov`, `europa.eu/dora`) live in their jurisdiction repository and use the existing `tags.sector` / `data.tags.sector` metadata field + cross-repo `indexes/by-sector/<sector>.json` manifests.
   - **Point Once (No Registry URL Churn):** `dataset-public-laws-regulations-standards` is gradually phased out into `SecID-Data*` (with proprietary PCI DSS and HITRUST moved to `dataset-private`). New registry `raw.githubusercontent.com` links are added **only once** a corpus has landed in its permanent `SecID-Data*` repository. *(Corrected 2026-11-14: [#278](https://github.com/CloudSecurityAlliance/SecID/pull/278) added 1,020 links into `dataset-public-laws-regulations-standards` on 2026-11-11 without a recorded exception. On 2026-11-13 Kurt decided that items point at both the upstream source and our copy. Those links stay as the interim copy and will gain their upstream URLs. See the [correction](../../DECISIONS.md#2026-11-14-corrections-point-once-a-misdated-quote-and-the-hosting-rules).)*

### 3. Canonical List of Separate `SecID-Data-*` Repositories

> **Updates since this list was written.** The tables below are the 2026-11-06 plan and still name `CloudSecurityAlliance` as the owner.
> - **Every data repository is private** (2026-12-17), including `SecID-Data-disa.mil`. Access will be granted later through a separate system.
> - **Location:** data repositories live in [`CloudSecurityAlliance-DataSets`](https://github.com/CloudSecurityAlliance-DataSets) (2026-12-11 decision 1). `SecID-Data-disa.mil` moves there by transfer.
> - **3D is dropped:** no defensive mirror forks (2026-12-11 decision 3).
> - **`SecID-Data-nist.gov` exists** (2026-12-13) and covers every `nist.gov` host. **`nvd.nist.gov` is placed in `SecID-Data-nist.gov`, but no NVD data is copied**: SecID points at NVD and provides tools (see the Purpose section and [#549](https://github.com/CloudSecurityAlliance/SecID/issues/549)).
> - **Every cloud provider has its own repository, and all are treated equally** (2026-12-16, [#573](https://github.com/CloudSecurityAlliance/SecID/issues/573)): see 3E. This replaces "vendor capability baselines" in the shared repository (3C).
> - **Current placement of every host** is in [`SecID-Data/index.csv`](https://github.com/CloudSecurityAlliance-DataSets/SecID-Data/blob/main/index.csv).

Below is the canonical inventory of all **28 `SecID-Data-*` repositories** under `CloudSecurityAlliance` — grouped into (A) US Government & Global Standards Anchor Authorities, (B) Major National & Supranational Jurisdictions, (C) Shared General Repository, and (D) Defensive Upstream Dataset Mirror Forks.

#### 3A. US Government & Global Standards Anchor Authorities (7 Repositories)

| Repository (`CloudSecurityAlliance/*`) | Status / Tracking Issue | Primary & Rolled-In Umbrella Domains (`ADR-014` paths preserved) | Measured / Target Text Footprint | Rationale for Separate Repository |
|---|---|---|---|---|
| **[`SecID-Data-disa.mil`](https://github.com/CloudSecurityAlliance-DataSets/SecID-Data-disa.mil)** | **Live** ([`#64`](https://github.com/CloudSecurityAlliance/SecID/issues/64), [`PR #237`](https://github.com/CloudSecurityAlliance/SecID/pull/237)) | `disa.mil`, `cyber.mil` (`data/control/mil/disa/...`) | `245 MB` unpacked (`54,185` JSON files across `175` STIGs/SRGs, `53,674` rules) / **`18 MiB`** `.git` packfile | Exceeds the 50–100 MB threshold on its own; quarterly compilation tags (`vYYYY.MM`) delta-compress ~13:1 within a dedicated packfile. |
| **`SecID-Data-cloudsecurityalliance.org`** | Planned ([`#238`](https://github.com/CloudSecurityAlliance/SecID/issues/238)) | `cloudsecurityalliance.org` (`data/<type>/org/cloudsecurityalliance/...`) | `47.4 MB` pure text in `dataset-public` (`94.2 MB` raw across `242` files); `~50–75 MB` full corpus | First-party CSA flagship corpus (CCM, AICM, CAIQ, AI-CAIQ, SDP, Glueck, auditing/implementation guidelines, Cloud Security Glossary). |
| **[`SecID-Data-nist.gov`](https://github.com/CloudSecurityAlliance-DataSets/SecID-Data-nist.gov)** | Created 2026-12-13 in DataSets ([`#239`](https://github.com/CloudSecurityAlliance/SecID/issues/239)) | `nist.gov`, `csrc.nist.gov`, `pages.nist.gov` (`data/<type>/gov/nist/...`); **`nvd.nist.gov` placed here with no data copied** (point and tools, [`#549`](https://github.com/CloudSecurityAlliance/SecID/issues/549)) | `135.8 MB` pure text in `dataset-public` (`317.8 MB` raw across `688` files) + `usnistgov/oscal-content` (`93.8 MB`) | Largest standards corpus in `dataset-public` (SP 800/1800 series, CSF, AI RMF, FIPS, CSRC Glossary, OSCAL/CPE schemas). |
| **`SecID-Data-fedramp.gov`** | Planned ([`#240`](https://github.com/CloudSecurityAlliance/SecID/issues/240)) | `fedramp.gov` (`data/<type>/gov/fedramp/...`) | `23.7 MB` pure text in `dataset-public` (`31.9 MB` raw across `100` files) + `GSA/fedramp-automation` (`144.6 MB`) | High-demand US federal cloud authorization anchor (Rev 4/5 High/Moderate/Low/LI-SaaS baselines, 20x KSIs, playbooks, guidance). |
| **`SecID-Data-cisa.gov`** | Planned ([`#241`](https://github.com/CloudSecurityAlliance/SecID/issues/241)) | `cisa.gov`, `niccs.cisa.gov`, `us-cert.cisa.gov` (`data/<type>/gov/cisa/...`) | `10.1 MB` pure text in `dataset-public` (`14.1 MB` raw across `98` files); `~30–60 MB` full corpus | Primary US operational cyber authority (KEV catalog, SCuBA baselines, CPGs, ZTMM, BOD/ED directives, GovCAR, NICCS Glossary). |
| **`SecID-Data-mitre.org`** | Planned ([`#245`](https://github.com/CloudSecurityAlliance/SecID/issues/245)) | `mitre.org` (`attack.mitre.org`, `cwe.mitre.org`, `capec.mitre.org`, `d3fend.mitre.org`, `atlas.mitre.org`, `emb3d.mitre.org`, `saf.mitre.org`) + rolled-in **`cve.org`** (`data/<type>/org/mitre/...` and `data/<type>/org/cve/...`) | `41.5 MB` pure text in `dataset-public`; `~150–250 MB` unpacked (`~25–40 MB` `.git` packfile) across full MITRE + `cve.org` program docs | MITRE operates `cve.org` alongside CWE, CAPEC, D3FEND, EMB3D, FiGHT, MAEC, CTID mappings, and CVE program schemas/glossaries. |
| **`SecID-Data-owasp.org`** | Planned ([`#262`](https://github.com/CloudSecurityAlliance/SecID/issues/262), [`#253`](https://github.com/CloudSecurityAlliance/SecID/issues/253)) | `owasp.org` + rolled-in **`cyclonedx.org`** and **`owaspai.org`** (`data/<type>/org/owasp/...`, `data/<type>/org/cyclonedx/...`, `data/<type>/org/owaspai/...`) | `~4.15 GB` raw across 60+ upstream OWASP GitHub repos → **`~45–90 MB`** clean multi-version structured text | Strips ~4 GB of upstream images/translations/website bloat into uniform per-requirement JSON/Markdown across ASVS, MASVS, MASTG, WSTG, SAMM, ~110 Cheat Sheets, Top 10 family, CRS, CycloneDX, and OWASP AI Exchange. |

#### 3B. Major National & Supranational Jurisdictions (10 Repositories)

Each major jurisdiction gets a single dedicated repository containing all of its national/state statutes, codified regulations, national cyber controls, sector regulator mandates (`tags.sector`), and national cybersecurity strategies so practitioners in that jurisdiction can clone one repository:

| Repository (`CloudSecurityAlliance/*`) | Status / Tracking Issue | Primary & Rolled-In Jurisdiction Domains (`ADR-014` paths preserved) | Measured / Target Text Footprint | Jurisdiction Coverage |
|---|---|---|---|---|
| **`SecID-Data-europa.eu`** | Planned ([`#242`](https://github.com/CloudSecurityAlliance/SecID/issues/242)) | `europa.eu`, `eur-lex.europa.eu`, `enisa.europa.eu`, `edpb.europa.eu`, `eba.europa.eu`, `esma.europa.eu`, `eiopa.europa.eu`, `ecb.europa.eu`, `cert.europa.eu` | `14.1 MB` pure text in `dataset-public` (`20.8 MB` raw across `73` files); `~50–100 MB` full corpus | European Union regulations & directives (GDPR, AI Act, NIS2, DORA, CRA, eIDAS2, EHDS, Cyber Solidarity Act), Delegated/Implementing Acts, ENISA frameworks (EUCS), EDPB guidelines, and EBA/ESMA/EIOPA RTS. |
| **`SecID-Data-gov`** | Planned ([`#247`](https://github.com/CloudSecurityAlliance/SecID/issues/247)) | All non-anchor US Federal & 50 State `.gov`/`.mil` domains (`congress.gov`, `govinfo.gov`, `ecfr.gov`, `federalregister.gov`, `whitehouse.gov`, `acquisition.gov`, `sec.gov`, `hhs.gov`, `treasury.gov`, `ftc.gov`, `fda.gov`, `nsa.gov`, state `.gov`) + rolled-in **`uscode.house.gov`** | `19.3 MB` pure text in `dataset-public` (`45.7 MB` raw across `46` non-anchor `.gov` domains); `~60–120 MB` full corpus | US Federal statutes (Public Laws & US Code), codified regulations (`eCFR` Titles 6, 12, 15, 16, 17, 21, 32, 45, 47, 48 incl. HIPAA, GLBA, FAR/DFARS/CMMC, SEC, CIRCIA), White House EOs/OMB memos, NSA guidance, and all 50 US state privacy/breach/cyber laws (NYDFS 23 NYCRR 500, CCPA/CPRA, StateRAMP/GovRAMP). |
| **`SecID-Data-ca`** | Planned ([`#248`](https://github.com/CloudSecurityAlliance/SecID/issues/248)) | `parl.ca`, `laws-lois.justice.gc.ca`, `cyber.gc.ca`, `canada.ca`, `tbs-sct.gc.ca`, `publicsafety.gc.ca`, `priv.gc.ca`, `osfi-bsif.gc.ca`, provincial `.ca` (`ontario.ca`, `alberta.ca`, `quebec.ca`, `gov.bc.ca`) | `14.5 MB` pure text in `dataset-public` (`15.3 MB` raw across `63` files); upstream `justicecanada/laws-lois-xml` is `317.8 MB` (`~30–60 MB` security/privacy slice) | Canada Federal bills (`parl.ca` C-26, C-27, C-8) & consolidated Acts/Regulations (`justice.gc.ca` PIPEDA, Privacy Act), CCCS ITSG-33 (`ITSP.10.040`) & Cloud Baseline, TBS directives, OSFI B-13/B-10, and provincial statutes (Quebec Law 25, Ontario PHIPA, BC/Alberta PIPA). |
| **`SecID-Data-jp`** | Planned ([`#249`](https://github.com/CloudSecurityAlliance/SecID/issues/249)) | `laws.e-gov.go.jp`, `nisc.go.jp`, `cyber.go.jp`, `cas.go.jp`, `meti.go.jp`, `ipa.go.jp`, `ismap.go.jp`, `fsa.go.jp`, `mhlw.go.jp`, `mlit.go.jp`, `ppc.go.jp`, `soumu.go.jp`, `digital.go.jp`, `mod.go.jp` + rolled-in **`cryptrec.go.jp`**, **`jpcert.or.jp`**, **`jipdec.or.jp`**, **`fisc.or.jp`** | `11.6 MB` pure text in `dataset-public` (`24.8 MB` raw across `242` files in `13` Japanese authorities); `~30–60 MB` full corpus | Japan e-Gov Law XML statutes (Basic Act on Cybersecurity, APPI, Active Cyber Defense Act, Economic Security Promotion Act), NISC Unified Standards, METI/IPA CPSF, ISMAP, JC-STAR, CRYPTREC, FSA financial guidelines, MHLW medical 3-ministry guidelines, MLIT UN-R155/R156, PPC APPI guidelines, and Soumu cloud/telecom guidelines. |
| **`SecID-Data-uk`** | Planned ([`#250`](https://github.com/CloudSecurityAlliance/SecID/issues/250)) | `legislation.gov.uk`, `ncsc.gov.uk`, `gov.uk` + rolled-in non-`.gov.uk` UK regulators **`ico.org.uk`**, **`fca.org.uk`**, and **`bankofengland.co.uk`** | `6.8 MB` pure text in `dataset-public` (`10.1 MB` raw across `47` files); `~25–50 MB` full corpus | UK Primary Acts & Statutory Instruments (`legislation.gov.uk` UK GDPR, DPA 2018, NIS Regulations, PSTI Act, Online Safety Act), NCSC Cyber Assessment Framework (CAF), Cyber Essentials, 14 Cloud Security Principles, DSIT AI/App Store/Enterprise Cyber Codes, ICO Age Appropriate Design & AI guidance, and FCA/PRA/BoE CBEST & operational resilience rules. |
| **`SecID-Data-de`** | Planned ([`#251`](https://github.com/CloudSecurityAlliance/SecID/issues/251)) | `bsi.bund.de`, `bmi.bund.de`, `bundesregierung.de`, `bfdi.bund.de` + rolled-in **`gesetze-im-internet.de`** and **`bafin.de`** | `8.9 MB` pure text in `dataset-public` (`11.5 MB` raw across `22` files); upstream `bundestag/gesetze` is `440.7 MB` (`~30–60 MB` security/privacy slice) | German federal statutes (`gesetze-im-internet.de` BSIG, NIS2UmsuCG, BDSG, KRITISV, IT-SiG 2.0, TDDDG), BSI IT-Grundschutz Compendium, BSI C5 (Cloud Computing Compliance Criteria Catalogue), AIC4, Technical Guidelines (`TR-02102`, `TR-03108`), BfDI data protection guidance, and BaFin BAIT/VAIT/KAIT/ZAIT. |
| **`SecID-Data-au`** | Planned ([`#258`](https://github.com/CloudSecurityAlliance/SecID/issues/258), [`#252`](https://github.com/CloudSecurityAlliance/SecID/issues/252)) | `legislation.gov.au`, `cyber.gov.au`, `asd.gov.au`, `homeaffairs.gov.au`, `defence.gov.au`, `cisc.gov.au`, `apra.gov.au`, `oaic.gov.au`, state `.gov.au` (`nsw.gov.au`, `vic.gov.au`, `qld.gov.au`) | `4.9 MB` pure text in `dataset-public` (`41` files); `~25–50 MB` full corpus | Australia Commonwealth Acts (`legislation.gov.au` Privacy Act 1988, SOCI Act 2018, Cyber Security Act 2024), ASD/ACSC Information Security Manual (`ISM`) & Essential Eight, APRA CPS 234 & CPS 230, OAIC APP guidelines, National Defence Strategy (`2020`, `2023`, `2024`), Australian Cyber Security Strategy (`2009`, `2020`, `2023-2030`), and state cyber frameworks. |
| **`SecID-Data-sg`** | Planned ([`#259`](https://github.com/CloudSecurityAlliance/SecID/issues/259), [`#252`](https://github.com/CloudSecurityAlliance/SecID/issues/252)) | `sso.agc.gov.sg`, `csa.gov.sg`, `smartnation.gov.sg`, `mas.gov.sg`, `pdpc.gov.sg`, `imda.gov.sg`, `aiverifyfoundation.sg`, `tech.gov.sg`, `gov.sg` | `4.7 MB` pure text in `dataset-public` (`40` files); `~15–35 MB` full corpus | Singapore Statutes Online (`sso.agc.gov.sg` Cybersecurity Act, PDPA, CMA), CSA CCoP/CLS/Safe App Standard, Singapore Cybersecurity Strategy (`2016`, `2021`), OT Cybersecurity Masterplan (`2019`, `2024`), Smart Nation National AI Strategy (`2019`, `2023`), MAS Technology Risk Management (`TRM`) & Cyber Hygiene Notices, PDPC guidelines, and IMDA MTCS/IoT/AI Verify frameworks. |
| **`SecID-Data-in`** | Planned ([`#260`](https://github.com/CloudSecurityAlliance/SecID/issues/260), [`#252`](https://github.com/CloudSecurityAlliance/SecID/issues/252)) | `indiacode.nic.in`, `egazette.gov.in`, `meity.gov.in`, `nciipc.gov.in`, `sebi.gov.in`, `irdai.gov.in`, `uidai.gov.in`, `abdm.gov.in` + rolled-in **`cert-in.org.in`** and **`rbi.org.in`** | `6.1 MB` pure text in `dataset-public` (`36` files); `~20–45 MB` full corpus | India statutes (DPDP Act 2023, IT Act 2000), MeitY Rules, National Cyber Security Policy (`2013`), NITI Aayog / IndiaAI National AI Strategy (`2018`, `2024`), CERT-In 2022 Cyber Security Directions, NCIIPC guidelines, RBI Cyber Security Framework & Master Directions, SEBI CSCRF, IRDAI guidelines, and UIDAI Aadhaar regulations. |
| **`SecID-Data-cn`** | Planned ([`#261`](https://github.com/CloudSecurityAlliance/SecID/issues/261), [`#252`](https://github.com/CloudSecurityAlliance/SecID/issues/252)) | `npc.gov.cn`, `flk.npc.gov.cn`, `cac.gov.cn`, `gov.cn`, `samr.gov.cn` (`openstd.samr.gov.cn`), `miit.gov.cn`, `pbc.gov.cn`, `nfra.gov.cn` + rolled-in **`tc260.org.cn`** | `4.7 MB` pure text in `dataset-public` (`21` files); `~25–60 MB` full corpus | PRC statutes (Cybersecurity Law `CSL`, Data Security Law `DSL`, Personal Information Protection Law `PIPL`, Cryptography Law), CAC regulations & cross-border data measures, and SAC/TC260 national standards (`GB/T 22239-2019` MLPS 2.0, `GB/T 35273`, GenAI security standards). |

#### 3C. Shared General Repository (1 Repository)

| Repository (`CloudSecurityAlliance/*`) | Status / Tracking Issue | Scope & Umbrella Domains Included | Measured / Target Text Footprint | Promotion Rule |
|---|---|---|---|---|
| **`SecID-Data`** | Planned ([`#243`](https://github.com/CloudSecurityAlliance/SecID/issues/243), [`#254`](https://github.com/CloudSecurityAlliance/SecID/issues/254), [`#203`](https://github.com/CloudSecurityAlliance/SecID/issues/203), [`#62`](https://github.com/CloudSecurityAlliance/SecID/issues/62)) | All remaining `<50 MB` public open standards, Linux Foundation / OpenSSF / SPDX (`spdx.dev`) / OpenVEX (`openvex.dev`) / SLSA (`slsa.dev`) / CNCF (`cncf.io`, `kubernetes.io`) umbrella ([`#254`](https://github.com/CloudSecurityAlliance/SecID/issues/254)), IETF (`ietf.org`, `rfc-editor.org`), FIRST (`first.org` CVSS/EPSS/SSVC/TLP), OASIS (`oasis-open.org` CSAF/STIX/TAXII/CACAO/ODRL), CIS Controls metadata, SAFECode, FinOps, C2PA, format schemas ([`#203`](https://github.com/CloudSecurityAlliance/SecID/issues/203)), cross-domain glossaries ([`#62`](https://github.com/CloudSecurityAlliance/SecID/issues/62)), intergovernmental strategy bodies (`au.int`, `itu.int`, `oas.org`), and smaller national jurisdictions (`kr`, `br`, `fr`, `ch`, `nl`, `es`, `it`, `ae`, `sa`, `za`, `il`, `nz`, `mx`, `tw`, `my`, `qa`, `lu`, `cr`, `do`, `jm`, `bz`, etc.) | `~92 MB` pure text currently in `dataset-public` across `~215` smaller domains (`~19 MB` compressed) | Any domain or national jurisdiction whose full text extraction crosses **~50–100 MB** promotes out into its own `SecID-Data-<domain/cc>` repository BEFORE bulk history is committed. |

#### 3D. Defensive Upstream Dataset Forks / Mirror Insurance (10 Repositories, Umbrella [`#246`](https://github.com/CloudSecurityAlliance/SecID/issues/246))

For large, authoritative upstream GitHub vulnerability, advisory, TTP, and schema repositories, SecID points directly to the upstream repository in day-to-day resolution (`Step 1` of the Decision Flowchart) and maintains a **gated-sync public GitHub fork** under `CloudSecurityAlliance` as insurance against upstream deletion, restructuring, or corruption (sharing GitHub's parent object store at `$0` storage quota):

| Mirror Repository (`CloudSecurityAlliance/*`) | Tracking Issue | Upstream Source Repository | Measured Upstream Git Size | Primary SecID Namespace(s) Protected |
|---|---|---|---|---|
| **`SecID-Data-cvelistV5`** | [`#263`](https://github.com/CloudSecurityAlliance/SecID/issues/263) | [`CVEProject/cvelistV5`](https://github.com/CVEProject/cvelistV5) | `3,253.2 MB` (`~3.25 GB`) | `secid:advisory/mitre.org/cve` (335,000+ CVE v5 JSON records) |
| **`SecID-Data-advisory-database`** | [`#264`](https://github.com/CloudSecurityAlliance/SecID/issues/264) | [`github/advisory-database`](https://github.com/github/advisory-database) | `3,503.0 MB` (`~3.50 GB`) | `secid:advisory/github.com/ghsa`, `secid:advisory/google.com/osv` |
| **`SecID-Data-vulnrichment`** | [`#265`](https://github.com/CloudSecurityAlliance/SecID/issues/265) | [`cisagov/vulnrichment`](https://github.com/cisagov/vulnrichment) | `375.7 MB` | `secid:advisory/cisa.gov/vulnrichment` (CISA ADP SSVC/KEV/CVSS/CWE enrichment) |
| **`SecID-Data-attack-stix-data`** | [`#266`](https://github.com/CloudSecurityAlliance/SecID/issues/266) | [`mitre-attack/attack-stix-data`](https://github.com/mitre-attack/attack-stix-data) | `134.3 MB` | `secid:ttp/mitre.org/attack` (Enterprise, Mobile & ICS STIX 2.1 bundles) |
| **`SecID-Data-cve-schema`** | [`#267`](https://github.com/CloudSecurityAlliance/SecID/issues/267) | [`CVEProject/cve-schema`](https://github.com/CVEProject/cve-schema) | `482.8 MB` | `secid:reference/cve.org/cve-schema` (CVE Record Format v5.x JSON Schemas) |
| **`SecID-Data-osv-schema`** | [`#268`](https://github.com/CloudSecurityAlliance/SecID/issues/268) | [`ossf/osv-schema`](https://github.com/ossf/osv-schema) | `0.9 MB` | `secid:reference/ossf.github.io/osv-schema` (OSV JSON Schema & ecosystems) |
| **`SecID-Data-CSAF`** | [`#269`](https://github.com/CloudSecurityAlliance/SecID/issues/269) | [`cisagov/CSAF`](https://github.com/cisagov/CSAF) | `59.0 MB` | `secid:advisory/cisa.gov/csaf` (CISA ICS & Medical CSAF 2.0 advisories) |
| **`SecID-Data-vulndb`** | [`#270`](https://github.com/CloudSecurityAlliance/SecID/issues/270) | [`golang/vulndb`](https://github.com/golang/vulndb) | `53.8 MB` | `secid:advisory/go.dev/vulndb` (`GO-YYYY-NNNN` advisories) |
| **`SecID-Data-rustsec-advisory-db`** | [`#271`](https://github.com/CloudSecurityAlliance/SecID/issues/271) | [`rustsec/advisory-db`](https://github.com/rustsec/advisory-db) | `44.5 MB` | `secid:advisory/rustsec.org/advisories` (`RUSTSEC-YYYY-NNNN` advisories) |
| **`SecID-Data-pypa-advisory-database`** | [`#272`](https://github.com/CloudSecurityAlliance/SecID/issues/272) | [`pypa/advisory-database`](https://github.com/pypa/advisory-database) | `21.9 MB` | `secid:advisory/pypi.org/advisory-db` (`PYSEC-YYYY-NNN` advisories) |

#### 3E. Cloud Provider Repositories (2026-12-16, [#573](https://github.com/CloudSecurityAlliance/SecID/issues/573))

**Every cloud provider gets its own repository, whatever its size, and all are treated equally.** The reasons are neutrality and clarity: no provider's data sits inside another's, or in a shared repository where it would look secondary. The 50–100 MB promotion rule (3C) does not apply to them.

**Equal treatment is structural:**
- one shared set of rules: every `SCOPE.md` opens with the same text, identical apart from the provider's name;
- provider-specific decisions and evidence (which sources are extracted or pointed at, access limits, licence notes) go in that provider's `index.csv` and in the closing section of its `SCOPE.md`, which is generated from `index.csv`. Each decision applies the shared rules; none sets its own;
- the same eight groups, in the same order, in every `README.md` and `index.csv`: authorization model (permissions, actions, condition keys, built-in roles); API definitions; built-in policies and configuration rules; security benchmark; compliance mappings; compliance programs and services in scope; documentation; and security advisories (backfill);
- a group a provider has nothing in is still shown, marked "to research", so a difference between repositories reflects what each provider publishes, not a choice made here.

**The purpose is mapping cloud capabilities to controls.** Security advisories are collected last. They are used for analysing kinds of vulnerabilities and trends; the providers' own search serves lookups.

**The list** is the generator itself (SecID-Data-Index `cloud-providers/gen.py`), so it cannot drift from the repositories. 63 providers as of 2026-12-16:

- **The first 25 (2026-12-16):**
  - **hyperscalers:** AWS, Microsoft and Google;
  - **regional and smaller clouds:** DigitalOcean, OVHcloud, Scaleway, STACKIT, Open Telekom Cloud, 3DS Outscale, Exoscale, UpCloud, Hetzner, IONOS, Vultr, Akamai (Linode) and Naver;
  - **Chinese and Russian:** Alibaba, Tencent, Huawei, Volcengine, Baidu and Yandex;
  - **others:** IBM, Oracle and Cloudflare.
- **26 more the same day:**
  - Chinese state carriers and other Chinese clouds (China Telecom eSurfing, China Mobile, China Unicom, Kingsoft, JD);
  - AI neoclouds (CoreWeave, Nebius, Crusoe, Lambda, Together AI, Nscale);
  - edge and security providers (Fastly, Zscaler, Netskope, Thales/Imperva, F5);
  - Japanese, Korean and Russian clouds (NTT, Fujitsu, Sakura Internet, KT Cloud, NHN Cloud, Cloud.ru, VK Cloud);
  - SaaS platforms (Salesforce, SAP, ServiceNow).
- **12 AI model and inference providers the same day:** OpenAI, Anthropic, Mistral AI, Cohere, xAI, DeepSeek, Moonshot AI, Hugging Face, Groq, Fireworks AI, Replicate and Cerebras. AI services inside the hyperscalers (Bedrock, Azure AI Foundry, Vertex AI) stay in those providers' repositories.

**Priority** (CINO, 2026-12-16): only the largest providers get manual work now. These are AWS, Microsoft and Google, 61% of the market between them (Synergy Research, Q3 2026). Every other provider is **backlog**: its repository and any automated weekly pull run now, and manual work waits. Priority orders the work; it does not change the template, the rules or the groups, and every README states its repository's priority.

**Naming:** each repository is named after the domain the provider publishes its cloud documentation on, using the international English site where there are two. So `aws.amazon.com` gives `amazon.com`, `cloud.google.com` gives `google.com`, and `docs.otc.t-systems.com` gives `t-systems.com`. Anyone can check the rule for any provider, and it does not depend on how the registry happens to name a company today.

**Generated, never hand-edited:** all of them are written by one generator (SecID-Data-Index `cloud-providers/gen.py`). It also gives every group with no known source an explicit "to research" row, for every provider alike. A new provider is added there and gets the same template.

**Upstream GitHub repositories are sources** (2026-12-16), like a PDF. They are cloned to the raw store, pulled weekly, and each pull's added, changed, deleted and renamed files are processed into the provider's repository. The raw clone is never republished.

### 4. Standard Repository Layout (`ADR-014`)

Every `SecID-Data*` repository uses the identical layout established by [`SecID-Data-disa.mil`](https://github.com/CloudSecurityAlliance-DataSets/SecID-Data-disa.mil), mirroring the registry's reverse-DNS convention so one path-derivation algorithm works everywhere:

```
SecID-Data-<shard>/
├── README.md                           # Corpus overview, provenance, refresh procedure
├── SCOPE.md                            # What from this publisher is in scope, what is out, and why (#556)
├── AGENTS.md                           # Canonical agent instructions (CLAUDE.md / GEMINI.md shims)
├── LICENSE                             # Repo license + per-source attribution in provenance
├── data/                               # Extracted content, addressed mechanically by SecID
│   └── <type>/
│       └── <tld>/<domain>/             # Reverse-DNS (e.g. control/mil/disa, control/org/cloudsecurityalliance)
│           └── <name>/
│               └── <version>/
│                   ├── <doc>.json      # Document-level metadata, provenance, and item index
│                   └── rules/          # (or items/) Per-item JSON keyed by subpath ID
│                       └── <id>.json
├── schemas/                            # JSON Schemas validated in CI
├── families/                           # One entry per document family: recognition, tasting note, tier, processor, tests
├── scripts/                            # Deterministic acquisition, extraction, and validation scripts
├── indexes/                            # Generated corpus and provenance manifests
└── docs/                               # Source notes and extraction documentation
```

**Every repository states its own scope in `SCOPE.md`** (#556). Publishers differ, and so do the rules: a standards agency (nist.gov), a policy office (whitehouse.gov), a legislature (senate.gov) and a non-profit with clean upstreams (mitre.org) each need their own. `SCOPE.md` gives:
- the scope test as read for that publisher;
- what is in scope, with examples and why;
- what is out, and why;
- how in-scope sources are handled (extract, or point);
- the decisions behind it, quoted, and any open questions.

The first is [`SecID-Data-nist.gov/SCOPE.md`](https://github.com/CloudSecurityAlliance-DataSets/SecID-Data-nist.gov/blob/main/SCOPE.md).

A SecID maps to a path mechanically:

```
secid:control/disa.mil/rhel-9@V2R9#V-257505
  -> data/control/mil/disa/rhel-9/V2R9/rules/V-257505.json
```

### 5. Connecting Registry to Data

**Registry entries do not link into `SecID-Data-*` repositories** (since 2026-12-17: they are private, so such links would not resolve for anyone; #572, #582). Registry URLs point at the publisher's own pages and downloads. For example, every DISA STIG rule resolves to its document's official DISA download, because DISA publishes no per-rule page.

**The public link between an identifier and where it lives is [SecID-Links](https://github.com/CloudSecurityAlliance/SecID-Links)** (#584): one CSV per source listing every identifier the provider has issued, each with a direct link, a named rule (`rule:<name>`), or an empty link (known identifier, link not found yet). Sources too large or fast-changing to list (CVE, GHSA, OSV) get a rules file only. The content behind those identifiers (extracted text, structured records, summaries) stays in the private data repositories.

## Decision Flowchart

```
Q: Should this data be in a SecID-Data* repo?

Step 0: Is the license compatible? (See license table above)
  NO → STOP. Registry entry with description + access URL only (or private repo for internal use).
  YES → Continue.

Step 1: Does a reliable, machine-readable, per-item source already exist upstream?
  YES → Don't host. Point directly to upstream in the registry entry.
        (CVE → cvelistV5, CWE → cwe-api.mitre.org REST API, ATT&CK → attack-stix-data, GHSA/OSV → api.osv.dev)
  NO → Continue.

Step 2: Aggressively discover and extract ALL SecID-resolvable content for the domain/jurisdiction locally (Rule 1/2/3).
  → Strip binary files (.pdf, .xlsx, .jpeg, .png); keep deterministic .json / .md / .csv.
  → Measure total unpacked and git-packed size.

Step 3: Place in the permanent SecID-Data* repository and link once:
  → Anchor / >50-100 MB domain or TLD → SecID-Data-<domain/tld> (e.g. SecID-Data-nist.gov, SecID-Data-cisa.gov, SecID-Data-europa.eu)
  → Smaller domain → SecID-Data
  → Wire raw.githubusercontent.com URLs into CloudSecurityAlliance/SecID registry nodes once landed.
```
