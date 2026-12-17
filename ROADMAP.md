# SecID Implementation Roadmap

**Current Version: 1.0**

This document describes what we're building, in what order, and why.

## Version 1.0 Goal: URL Resolution

**Given a SecID string, return the URL(s) where that resource can be found.**

This is the simplest useful thing SecID can do, and it's the foundation everything else builds on.

```
secid:advisory/mitre.org/cve#CVE-2024-1234
  → https://www.cve.org/CVERecord?id=CVE-2024-1234

secid:weakness/mitre.org/cwe#CWE-79
  → https://cwe.mitre.org/data/definitions/79.html

secid:control/nist.gov/800-53@r5#AC-1
  → https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/version/SP_800_53_5_1_1/home?element=AC-1
```

### Why Start Here?

URL resolution delivers immediate value with minimal complexity:

1. **Useful on day one** - People can start using SecIDs to link to security resources
2. **Tests the registry** - Every namespace must define resolution rules, validating the data model
3. **Foundation for everything else** - Relationships, overlays, and applications all need resolution
4. **Clear success criteria** - Either the URL works or it doesn't

### How Resolution Works

**Simple case (most namespaces):** String substitution. The registry file contains a URL template:

```yaml
# registry/advisory/org/mitre.md (cve source)
urls:
  lookup: "https://www.cve.org/CVERecord?id={id}"
```

Resolution: extract `CVE-2024-1234` from the subpath, substitute into template.

**Complex case (no direct URL):** Some resources don't have predictable URLs. For these, we provide search instructions that humans and AI agents can follow:

```yaml
# Example: a resource without direct linking
resolution:
  type: search
  instructions: "Search the vendor's security portal for the advisory ID"
  search_url: "https://example.com/security/search?q={id}"
```

## Version 1.0 Deliverables (In Priority Order)

| Priority | Deliverable | Why This Order |
|----------|-------------|----------------|
| **1** | **Registry data** | Foundation - libraries need data to resolve against |
| **2** | **Python library** | Security community standard; threat intel, SIEM, AI/ML pipelines |
| **3** | **npm/TypeScript library** | Web applications, CI/CD integrations, broad developer reach |
| **4** | **REST API** | Unlocks every other language without waiting for native libraries |
| **5** | **Go library** | Cloud-native security tools (Trivy, Grype, Falco), Kubernetes ecosystem |
| **6** | **Rust library** | Memory-safe systems tools, growing security tooling adoption |
| **7** | **Java library** | Enterprise SAST/DAST tools, legacy integration |
| **8** | **C#/.NET library** | Windows/enterprise ecosystem |

### Why This Order?

**Registry first** because everything depends on it. A library without data is useless.

**Python second** because the security community runs on Python. Threat intelligence platforms, SIEM integrations, vulnerability scanners, AI/ML pipelines - Python is the lingua franca.

**npm/TypeScript third** because it covers web applications and has the broadest developer reach. Security dashboards, CI/CD integrations, and developer tools often use JavaScript/TypeScript.

**REST API fourth** because it's a force multiplier. Once the API exists, any language can consume SecID - Ruby, PHP, shell scripts, anything that can make HTTP requests. This reduces pressure to ship every native library immediately.

**Go fifth** because cloud-native security infrastructure runs on Go. Tools like Trivy, Grype, and Falco would benefit from native SecID support, and Go is common for CLI tools and microservices.

**Rust, Java, C#/.NET later** because their communities can use the REST API until native libraries ship. These are important for completeness but not blockers for adoption.

## Vision

**A SecID isn't just an identifier - it's a handle that gives you everything you need to understand and work with security knowledge.**

Today, security data is fragmented. CVEs live in one place, CWEs in another, controls in spreadsheets, regulations in PDFs. Finding information requires knowing where to look. Understanding it requires domain expertise. Connecting it requires manual effort.

SecID changes this. When you have a SecID, you can:

1. **Find it** - Get the URL or search instructions
2. **Understand it** - Read a description of what it is
3. **Read it** - Get the actual content (gathered by SecID; internal only for now)
4. **Interpret it** - Understand what the fields mean
5. **Use it** - Know what to do with this data
6. **Connect it** - See related concepts, mitigations, and examples

**This is AI-first infrastructure** - but not AI-only. The primary consumer is AI agents that need to navigate security knowledge autonomously. When an agent receives a SecID response, it should be self-describing - the agent knows what it has, how to interpret it, and what to do with it.

**Traditional tools are first-class consumers too.** SecID identifiers work in:
- **SIEMs and SOC platforms** - Correlate alerts across vulnerability, weakness, and technique taxonomies
- **GRC tools** - Map controls to regulations to compliance evidence
- **Vulnerability scanners** - Link findings to weaknesses, techniques, and remediations
- **SBOMs and VEX documents** - Reference advisories with consistent identifiers
- **Asset inventories** - Tag systems with applicable controls and regulations
- **Policy automation** - Define rules that reference specific controls or requirements

AI agents accelerate adoption because they can consume SecID immediately without organizational buy-in. But the long-term value is infrastructure that humans, traditional tools, and AI all use together.

We're building this in layers:
- **v1.0**: URL resolution + descriptions (where to find it, what it is) — **shipped**
- **v2.0**: The content itself — gathered, structured and verified — plus the tooling that produces it. Every identifier is public in SecID-Links; the content is available only internally for now
- **Run it yourself** (sync, caching, local search, private deployment; formerly v3.0): no longer a goal, a possible product ([below](#possible-product-run-it-yourself-formerly-secid-30))
- **Future**: Relationships and overlays (connections and enrichment)

## SecID 2.0 and 3.0

Three versions, three questions:

| Version | Question it answers | Status |
|---|---|---|
| **1.0** | *Where is it?* — grammar, registry, URL resolution | **Shipped** |
| **2.0** | *What is it?* — the content itself, and the tooling that produces it | In design |
| **3.0** | *Can I run it myself?* — sync, cache, comprehensive local search, private deployment | **Not a goal** (2026-12-17): a possible product |

[GOALS.md](GOALS.md) states SecID's goal as four levels: link everything; rules and guidance for getting a copy; rules and guidance for processing it; processed copies of everything, as far as possible. Version numbers are release labels: 1.0 delivered level 1, and 2.0 covers levels 2 to 4. Running SecID
yourself is a possible product built on those levels, not a goal of its own (2026-12-17, #588).

Both documents below state **what** we want to accomplish. Neither states how to build it — the lifecycle and
publishing model are open questions to be answered empirically (see [docs/project/TODO.md](docs/project/TODO.md)).

## SecID 2.0: Content and the Tools That Produce It

**v1.0 hands you an address. v2.0 hands you the thing.**

SecID gathers the actual text — structured, attributed, citable at the item level — and records, for material it
cannot obtain, an honest account of how to obtain it and what that will take. SecID also gathers and structures the content behind the identifiers. That content is available only internally for now; we are looking at how to provide it more publicly. And for a source the publisher already hosts well — CVE, ATT&CK STIX — the complete and correct answer stays
"here is where it lives," with SecID shipping no copy at all.

Getting there means three things: somewhere to put the content, tooling to produce it, and the content itself.

### What we want to accomplish

| Goal | Meaning |
|---|---|
| **Gather content, not just links** | The real text behind each SecID is gathered and structured, attributed and addressable at the subpath level. It is available only internally for now; we are looking at how to provide it more publicly |
| **Say honestly what we cannot serve** | Licensed and restricted material carries metadata, acquisition instructions, and an access or purchase route — never silence |
| **Make acquisition legible** | Access constraints, volatility, and redistribution status become recorded facts rather than tribal knowledge |
| **Build tools that build extractors** | The deliverable is the toolchain, not a pile of one-off scripts. Most sources are extracted once and never again; the tooling is what makes the next one cheap |
| **Make extraction verifiable** | A third party can re-derive our structured output from the same source, or see clearly why they cannot |
| **Consolidate CSA's scattered data** | One way to find CSA security data, instead of a dozen one-off dataset repositories |
| **Cover the world, not just the anglosphere** | Coverage is measured per jurisdiction, and its gaps are visible rather than implicit |

### The data repositories

Registry and data separate cleanly. **The SecID registry keeps holding exactly what it holds today** — identity,
resolution, disambiguation — and refers out. All content, and all metadata about acquiring that content, lives in the
data repositories.

> **Update (2026-12-17):** every `SecID-Data-*` repository is now private; access will be granted later through a separate system, so the public `raw.githubusercontent.com` serving described here is not in effect. What is public is the index of identifiers and their links, in [SecID-Links](https://github.com/CloudSecurityAlliance/SecID-Links) (#584).

Per the 2026-11-06 architecture decision ([DECISIONS.md](DECISIONS.md), amending `ADR-010`, `ADR-011`, and `ADR-013`), public structured data is served at zero egress via `raw.githubusercontent.com` from **28 `SecID-Data-*` repositories** across four groups (canonical table and per-repo tracking issues `#238`–`#272` in [DATA-HOSTING-RULES.md §3](docs/reference/DATA-HOSTING-RULES.md#3-canonical-list-of-separate-secid-data--repositories)):

| Repository Group | Repositories (`CloudSecurityAlliance/*`) | Holds |
|---|---|---|
| **1. US Gov & Global Anchor Authorities** | `SecID-Data-disa.mil` (**live**), `SecID-Data-cloudsecurityalliance.org` (`#238`), `SecID-Data-nist.gov` (`#239`), `SecID-Data-fedramp.gov` (`#240`), `SecID-Data-cisa.gov` (`#241`), `SecID-Data-mitre.org` (`#245`, incl. `cve.org`), `SecID-Data-owasp.org` (`#262`, incl. `cyclonedx.org` & `owaspai.org`) | Major standards and US federal operational authorities (`>50–100 MB` or high-demand anchors) |
| **2. Major National & Supranational Jurisdictions** | `SecID-Data-europa.eu` (`#242`), `SecID-Data-gov` (`#247`, US non-anchor federal & 50 states + `uscode.house.gov`), `SecID-Data-ca` (`#248`), `SecID-Data-jp` (`#249`), `SecID-Data-uk` (`#250`, incl. `ico.org.uk` & `fca.org.uk`), `SecID-Data-de` (`#251`, incl. `gesetze-im-internet.de` & `bafin.de`), `SecID-Data-au` (`#258`), `SecID-Data-sg` (`#259`), `SecID-Data-in` (`#260`, incl. `cert-in.org.in` & `rbi.org.in`), `SecID-Data-cn` (`#261`, incl. `tc260.org.cn`) | All statutes, codified regulations, national cyber controls, sector regulator guidelines (`tags.sector`), and national strategies for each major jurisdiction |
| **3. Shared General Repository** | `SecID-Data` (`#243`, `#254`, `#203`, `#62`) | `<50 MB` open global standards (OpenSSF/SPDX/OpenVEX/SLSA/CNCF, IETF/RFCs, FIRST, OASIS), format schemas (`#203`), cross-domain glossaries (`#62`), vendor capability baselines, and smaller country jurisdictions until promoted at the ~50–100 MB threshold |
| **4. Defensive Upstream Dataset Mirror Forks** | `SecID-Data-cvelistV5` (`#263`), `SecID-Data-advisory-database` (`#264`), `SecID-Data-vulnrichment` (`#265`), `SecID-Data-attack-stix-data` (`#266`), `SecID-Data-cve-schema` (`#267`), `SecID-Data-osv-schema` (`#268`), `SecID-Data-CSAF` (`#269`), `SecID-Data-vulndb` (`#270`), `SecID-Data-rustsec-advisory-db` (`#271`), `SecID-Data-pypa-advisory-database` (`#272`) | Gated-sync public GitHub forks (`$0` GitHub storage quota) providing one-line failover insurance if an upstream repository breaks layout or corrupts records |

**Why jurisdiction-first and authority-first sharding.** A practitioner in Japan, Canada, the EU, or Germany wants to clone one repository containing 100% of their jurisdiction's laws, national controls, and banking/healthcare sector guidelines (`tags.sector`). Rolling sibling domains (such as `cve.org` into `SecID-Data-mitre.org`, or `ico.org.uk` into `SecID-Data-uk`) into their parent authority or jurisdiction repository avoids repository sprawl while preserving the exact `data/<type>/<tld>/<domain>/<name>/<version>/...` `ADR-014` path inside the repository.

**Why exhaustive local extraction before committing to Git.** Removing files from Git (`git rm`) does not reclaim space in `.git/objects/pack` without rewriting history. Every domain or jurisdiction is inventoried and extracted locally first (`#244`), stripped of binary bloat (`.pdf`, `.xlsx`, `.jpeg`, `.png`), and sized before committing to its permanent `SecID-Data-*` repository.

**Where the bytes go.** Structured, human-legible output — JSON, Markdown, CSV, YAML — lives in Git and is served directly via `raw.githubusercontent.com` at `$0` egress cost (shelving Cloudflare R2 direct serving).

**Update (2026-12-17):** every `SecID-Data-*` repository is now private; access will be granted later through a separate system, so the public `raw.githubusercontent.com` serving described here is not in effect. What is public is the index of identifiers and their links, in [SecID-Links](https://github.com/CloudSecurityAlliance/SecID-Links) (#584).

### Consolidating the existing datasets

CSA's security data currently lives across many one-off dataset repositories. v2.0 brings the SecID-shaped material
into the structure above and states a disposition for everything else:

| Material | Disposition |
|---|---|
| `dataset-public-laws-regulations-standards` | Phases out into `SecID-Data-*` (`#238`–`#262`); registry `raw.githubusercontent.com` links are added only once a corpus lands in its permanent `SecID-Data-*` repo (Point Once rule) |
| `dataset-private-laws-regulations-standards` | Holds licensed/paywalled texts (ISO/IEC, PCI DSS, HITRUST) for internal use; complete control/clause ID catalogs are registered in `SecID/registry/` (`Rule 0`, `#255`). Migrates to private `CloudSecurityAlliance-Internal/SecID-Data-*` repos in 3.0 |
| `cvelistV5`, `github/advisory-database`, `vulnrichment`, `attack-stix-data` | **Upstream primary + defensive fork insurance (`#246`, `#263`–`#272`).** The registry resolves directly to the publisher's upstream repository in normal operation, backed by gated-sync public GitHub forks (`SecID-Data-cvelistV5`, etc.) for instant failover |
| Papers and preprints | In scope, later phase — already SecID-shaped as `reference` entries |
| Entity crawl products | Stay whole. Keyed by domain but produced by a single pipeline, so the pipeline is the unit |
| CSA internal content, website archives, video extractions | Not SecID data |

### Tools that build extractors

The point is not to extract a thousand documents. It is to build the tooling that makes extracting the thousand-and-first
cheap, and to make every extraction re-derivable by someone who was not there.

Most of this corpus is extracted once and never again — a published regulation does not change — so the recurring
cost sits in the tooling and the few sources that genuinely churn. AI belongs in *building* the extractor, not in being
it: pay the expensive step of understanding a document's structure once, then ship a deterministic extractor that
anyone can re-run.

### Verifiable extraction

Contributors will submit extractors alongside extracted data. We must be able to re-run the extractor and confirm the
data is what that source, processed that way, actually yields.

Equivalence is **tiered, not byte-exact**. Identifiers, structure, and normative text must match exactly — a missing
article number or a mangled control ID is a wrong answer delivered silently. Formatting, line wrapping, and extraction
incidentals need not match at all.

Where the pipeline is deterministic, an extraction is **reproduced** — machine-verified, no human required. Where AI is
in the extraction path, byte-reproduction is impossible and the extraction is **attested** instead: invariants checked,
provenance signed. Both are honest; consumers are told which they hold.

Reproducibility here is a **continuity** requirement more than a verification one. Something intended to run for
decades must be re-derivable by people who were not there when it was built.

### What we want to capture

Everything a security practitioner or researcher reaches for. Beyond the standards, regulations, and taxonomies
already covered:

- Academic papers and preprints; vendor and researcher blogs; threat and industry reports
- Conference presentations; evaluation datasets and benchmarks; vendor product and API documentation
- Corporate and consortium standards — the requirements that bind you only if you do business with someone
- Regulatory enforcement actions, which say what the law has actually *meant* in practice
- Threat intelligence — adversary groups, malware families, campaigns (the deferred `cti` type)

The type list stays frozen at ten. Nearly all of this is expressed as `subtype:` refinement of existing types, which is
cheap; adding a type is not.

### How we find what nobody asked for

Demand alone is not enough — people cannot request what they do not know exists. Discovery runs four ways, in rough
order of yield:

1. **The institutional grid.** Artifacts are unbounded; authorities are not. Roughly 200 jurisdictions times a handful
   of authority kinds — national cyber agency, data protection authority, financial regulator, national CERT, standards
   body — is a finite, fillable matrix, and its empty cells name whole countries we are missing.
2. **Publisher watch.** Feeds, release channels, official gazettes, sitemap deltas. New publications arrive rather than
   being hunted.
3. **Citation following.** Standards cite standards and papers cite papers; the graph surfaces material no query would
   reach.
4. **Demand signal.** Recorded misses — someone looked for this and found nothing. Lowest volume, highest precision.

## Possible product: run it yourself (formerly SecID 3.0)

**Status (2026-12-17, #588): no longer a goal.** Running SecID yourself is a possible product built on the goals in
[GOALS.md](GOALS.md), not a commitment. The design notes below are kept for when it is considered.

**Everything in 2.0 assumes a hosted resolver. A self-hosted product would remove that assumption.**

The hosted service stays what it is: cheap, fast, free, and deliberately basic — exact resolution, namespace and prefix
listing, wildcard exploration, metadata filters. All key lookups, all things KV is good at.

Comprehensive search is what you get by running your own. This is a deliberate boundary rather than a limitation to
apologise for: it bounds hosted cost, and it means an organization's queries never leave its network — which for many
adopters is the reason to use SecID at all.

### What we want to accomplish

| Goal | Meaning |
|---|---|
| **Sync what you need, not everything** | Clone the regions you care about plus the global bodies. Nobody should sync the world to use their own jurisdiction |
| **Stay current without effort** | An update mechanism that is incremental, integrity-checked, and version-pinnable |
| **Comprehensive local search** | Full text over content, semantic and vector search, cross-document ranking — over the corpus you hold |
| **Survive outages and latency** | A caching layer so a local resolver is fast and keeps working when upstream does not |
| **Layer your own data on top** | Private, internal, or purchased content resolving alongside public content in one namespace |
| **Serve what we cannot publish** | CSA's own restricted material — ISO standards and similar — served internally by the same software pointed at private repositories |

### Private and internal SecID

Content CSA holds under agreement but may not redistribute lives in identically-named private repositories under
`CloudSecurityAlliance-Internal`, served by an internal resolver. Visibility is an **organization** property, not a
naming convention, so the same shard rule and the same tooling apply to public and private alike.

That is what makes the internal tier cheap: it is not a second system. It is the local resolver, pointed at
different repositories. Build the local resolver well and the private tier follows.

### Keeping the demand signal

Local-first costs us visibility into what people look for. The fix is to report **misses only** — "I searched for this
and found nothing" — optionally and anonymously. That is the signal that drives registry growth, and it reveals nothing
about what an organization holds, which is the part adopters care about.

## An institution, not a project

There is no completion criterion, and there should not be one. The model is Wikipedia: permanently unfinished, and
useful at every stage.

That makes per-item maintenance cost the thing to optimise, not ingest throughput. Most of this corpus is frozen — a
published regulation does not change — so once captured it costs nothing to keep. The recurring cost concentrates in
the few sources that genuinely churn, which is why recording *how* something changes (additions, updates, removals,
identifier stability) matters as much as recording what it says.

Progress is therefore measured as **coverage**, not completion: which jurisdictions have their authorities registered,
which authorities have their publications captured, which captures are verified. A visible gap is a working result.

## What We're Building (Full Stack)

SecID isn't just a spec - it's a complete system for working with security knowledge. We're building in **two parallel tracks**:

```
                    CONTENT TRACK                         DATA LAYERS
                    (what you get back)                   (connections & context)

┌─────────────────────────────────────┐     ┌─────────────────────────────────┐
│  Normalized Content (future)        │     │  Overlays (future)              │
│  - JSON container with schema       │     │  - Quality flags                │
│  - Interpretation guidance          │     │  - Cross-references             │
│  - Usage instructions for AI        │     │  - Organizational context       │
├─────────────────────────────────────┤     ├─────────────────────────────────┤
│  Raw Content (future)               │     │  Relationships (future)         │
│  - Actual control/weakness text     │     │  - CVE ↔ CWE ↔ ATT&CK           │
│  - License information              │     │  - Control → Weakness           │
│  - Source attribution               │     │  - Technique → Mitigation       │
├─────────────────────────────────────┤     └─────────────────────────────────┘
│  Description (v1.0)                 │               ↑
│  - What this thing is               │               │ Independent tracks
│  - Human/AI readable summary        │               │ (can develop in parallel)
├─────────────────────────────────────┤               │
│  URL Resolution (v1.0)              │  ← WE ARE HERE
│  - Where to find it                 │
│  - Search instructions if no URL    │
├─────────────────────────────────────┤
│  Registry (v1.0)                    │  ← WE ARE HERE
│  - Namespace definitions            │
│  - Resolution rules                 │
│  - ID patterns and examples         │
├─────────────────────────────────────┤
│  Specification (complete)           │
│  - Identifier format                │
│  - Type definitions                 │
│  - Naming conventions               │
└─────────────────────────────────────┘
```

### The Vision: AI-First Responses

A SecID isn't just an identifier - it's a handle that gives you everything you need to understand and work with that security concept. When an AI agent receives a SecID response, it should be able to:

1. **Find it** - URL or search instructions
2. **Understand it** - Description of what it is
3. **Read it** - Actual content (gathered by SecID; internal only for now)
4. **Interpret it** - Schema, guidance on what fields mean
5. **Use it** - Instructions on what to do with this data
6. **Connect it** - Related concepts, mitigations, examples

**Example future response:**

```json
{
  "secid": "secid:control/cloudsecurityalliance.org/ccm@4.0#IAM-12",
  "urls": {
    "lookup": "https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4",
    "api": "https://api.secid.dev/v1/control/cloudsecurityalliance.org/ccm/IAM-12"
  },
  "description": "Identity & Access Management control requiring multi-factor authentication for all interactive access to cloud services.",
  "content": {
    "raw": {
      "title": "IAM-12: Multi-Factor Authentication",
      "control_text": "Multi-factor authentication shall be implemented for all interactive access...",
      "implementation_guidance": "...",
      "audit_guidance": "..."
    },
    "license": "CC BY-NC-SA 4.0",
    "attribution": "Cloud Security Alliance",
    "retrieved": "2024-01-15"
  },
  "relationships": {
    "mitigates": ["secid:weakness/mitre.org/cwe#CWE-308", "secid:weakness/mitre.org/cwe#CWE-287"],
    "related_controls": ["secid:control/nist.gov/800-53@r5#IA-2"],
    "attacked_by": ["secid:ttp/mitre.org/attack#T1078"]
  },
  "meta": {
    "schema": "https://secid.dev/schemas/control/v1",
    "interpretation": "This is a technical control requiring MFA. The 'control_text' field contains the normative requirement. Check 'implementation_guidance' for how to implement, 'audit_guidance' for how to verify compliance.",
    "usage": "Use this to verify MFA requirements in cloud environments. Compare against your current authentication configuration.",
    "spec": "https://secid.dev/spec",
    "api_docs": "https://secid.dev/api"
  }
}
```

This response is **self-describing** - an AI receiving it knows what it has, how to interpret it, and what to do with it. The raw content stays raw; we add context through metadata, not transformation.

## Upstream Tracking (Cross-Cutting Goal)

**Track upstream sources closely enough that the registry holds the real
identifiers, not an approximation of their shape.**

`secid:control/cloudsecurityalliance.org/aicm#IAM-12` should resolve because we
know AICM contains IAM-12 — not because `IAM-12` happens to look like
`^[A-Z&]{2,3}-\d{2}$`. A pattern that merely describes the *shape* of an
identifier cannot tell a real one from a plausible one, and shape-matching
fails in both directions at once.

### Why this is a registry concern, not only a content concern

The Content Track below is about returning control *text*. This is different and
comes first: it is about knowing which identifiers **exist**. That is Layer 1
work — identity, resolution, disambiguation — and getting it wrong breaks
resolution itself, whatever content sits behind it.

The evidence is concrete. Shape patterns produced these:

- `^[A-Z&]{2,3}-\d{2}$` for CCM/AICM controls also matched `CWE-79`, so
  searching for a weakness returned a fabricated CSA control.
- `^[A-Z&]{2,3}$` for CCM/AICM domains matched `FOO`, `QZX`, and every other
  short uppercase token.
- `^.+$` for the IBM AI Controls Framework matched literally anything, including
  `CVE-2021-44228`.

And in the other direction, an enumeration nobody maintained went stale
silently: AICM's `known_values` listed **1 of its 18 domains** until the real
list was pulled from `csa-mcp`, at which point it also emerged that AICM does
not simply reuse CCM's domains — it renames `IVS` to `I&S` and adds `MDS`. The
registry's own prose said otherwise.

**A stale enumeration is worse than an honest wildcard**, because it answers
`not_found` with confidence. That is the failure mode a pipeline exists to
prevent.

### Why a pipeline rather than one-off extraction

Upstream identifier sets move, and they move quietly:

| Source | Movement observed |
|---|---|
| CSA AICM | v1.0 → v1.0.3; 243 controls across 18 domains |
| BSI C5 | C5:2020 → C5:2026 renamed `IDM` to `IAM` and added a `GC` domain |
| CSA artifacts | 1,131 publication slugs, growing continuously |

A hand-extraction is correct on the day it is done and decays from then on.
[Issues #158 and #159](https://github.com/CloudSecurityAlliance/SecID/issues)
exist precisely because BSI C5 and the OWASP AI Exchange controls could not be
enumerated from a source worth trusting, and they are tracked as debt in
[`scripts/pattern-breadth-todo.json`](scripts/pattern-breadth-todo.json) rather
than guessed at.

### The pattern is already proven here

The CNA disclosure pipeline is this shape and works today:

```
fetch-cna-pages.sh  →  generate-cna-disclosure.py  →  enrich-cna-from-cnalist.py
                    →  apply-known-broken.py       →  audit-known-broken.py
```

It fetches upstream, generates registry entries, enriches from a second source,
applies a reviewed overlay of known-bad upstream values, and audits that overlay
against fresh upstream data — classifying every entry as still-present,
replaced, disappeared, or stale. Generalising that shape is the work; inventing
it is not.

### What any such pipeline must do

1. **Idempotent** — re-running with unchanged upstream produces no diff.
2. **Provenance-stamped** — every derived value records method, date and source,
   so a later reader can tell derived from verified. See
   `_country_provenance` and `_known_values_provenance` for the existing shape.
3. **Diff-reporting** — say what appeared, disappeared and changed. A silent
   pipeline is how a renamed domain code goes unnoticed.
4. **Staleness-aware** — flag entries not re-verified within some window, the
   way `audit-known-broken.py` already does.
5. **Non-destructive** — never overwrite a curated value with a derived one.
6. **Licence-aware** — record what may be redistributed. Identifiers are facts;
   control text often is not.

### Relationship to the Content Track

Same machinery, two consumers. Fetching AICM to learn that `IAM-12` exists is
the same request that yields IAM-12's control text — identifiers are simply the
slice that can be published without a licensing conversation, which is why they
come first. Building ingestion for identifiers is not a detour on the way to
content; it is the first half of it.

### Success criteria

- No registry pattern stands in for an enumerable identifier set (the
  `check-pattern-breadth.py` gate already enforces this for sets of ≤50).
- Every large enumeration carries provenance and a last-verified date.
- Upstream drift is detected by a scheduled audit rather than by a user
  reporting a bad answer.
- `scripts/pattern-breadth-todo.json` is empty.

## Content Track (Parallel Development)

### Phase 1: URL + Description (v1.0)

Return where to find it and what it is:

```json
{
  "secid": "secid:control/cloudsecurityalliance.org/ccm@4.0#IAM-12",
  "urls": { "lookup": "..." },
  "description": "Identity & Access Management control requiring multi-factor authentication..."
}
```

### Phase 2: Raw Content (v1.x)

Add actual content (gathered by SecID; available only internally for now):

```json
{
  "content": {
    "raw": { "title": "...", "control_text": "...", "guidance": "..." },
    "license": "CC BY-NC-SA 4.0",
    "attribution": "Cloud Security Alliance"
  }
}
```

**Why this matters:** Some sources are hard to access programmatically:
- CSA CCM/AICM are in spreadsheets
- ISO standards are behind paywalls
- Vendor advisories require authentication
- Data is buried in HTML tables or nested pages

We respect licensing - include license info, proper attribution, and only redistribute what's permitted.

### Phase 3: Content Metadata (v2.x)

Wrap raw content in a JSON container with interpretation and usage guidance:

```json
{
  "content": {
    "raw": { "title": "...", "control_text": "...", "guidance": "..." },
    "license": "CC BY-NC-SA 4.0",
    "attribution": "Cloud Security Alliance"
  },
  "meta": {
    "schema": "https://secid.dev/schemas/control/v1",
    "interpretation": "This is a technical control requiring MFA. The 'control_text' field contains the normative requirement, 'guidance' contains implementation suggestions.",
    "usage": "Use this to verify MFA requirements in cloud environments. Compare against your current authentication configuration.",
    "spec": "https://secid.dev/spec",
    "api_docs": "https://secid.dev/api"
  }
}
```

**Why this matters:** Raw data alone isn't enough for AI agents. They need:
- Schema link to understand structure
- Interpretation guidance for what fields mean
- Usage instructions for what to do with the data
- The content stays raw - we're adding context, not transforming it

## Data Layers (Independent Track)

### Relationships (Future)

Connect SecIDs to each other: CVE → CWE weakness, weakness → control mitigation, technique → weakness exploit.

**Why independent?** Relationship design benefits from real-world usage. We can ship content before relationships are fully designed.

See [RELATIONSHIPS.md](docs/future/RELATIONSHIPS.md) for exploratory thinking.

### Overlays (Future)

Add metadata without modifying sources: cross-references, quality flags, severity adjustments, organizational context.

**Why independent?** Same reason - usage will inform design. Overlays can be added to any response once the infrastructure exists.

See [OVERLAYS.md](docs/future/OVERLAYS.md) for exploratory thinking.

## Registry Seeding Strategy

### Why Start with Hundreds/Thousands of Entities?

The initial seeding serves multiple purposes:

1. **Stress test the spec**: Do our naming conventions hold up? Are there edge cases we missed?

2. **Learn the landscape**: What databases exist? How do they relate? What's the coverage?

3. **Build the graph**: Relationships need entities on both ends. More entities = richer graph.

4. **Demonstrate value**: A spec with 10 examples is theoretical. A spec with 1000 entities is useful.

5. **Attract contributors**: People contribute to living projects, not empty frameworks.

### Seeding Phases

**Phase 1: Core Security Infrastructure (50-100 entities)**

The foundations everything else references:

| Category | Examples | Why First |
|----------|----------|-----------|
| Vuln databases | CVE, NVD, GHSA, OSV, CNVD, EUVD | Core references |
| Weakness taxonomies | CWE, OWASP Top 10 | Vulnerability classification |
| Attack frameworks | ATT&CK, ATLAS, CAPEC | Threat modeling |
| Scoring systems | CVSS, EPSS | Severity/priority |
| Organizations | MITRE, NIST, FIRST, OWASP | Governance/authority |

*Status: Largely complete in current files*

**Phase 2: AI/ML Security Ecosystem (100-200 entities)**

Deep coverage of AI security landscape:

| Category | Examples | Why |
|----------|----------|-----|
| AI vendors | OpenAI, Anthropic, Google, Meta | Products to track |
| AI products | GPT-4, Claude, Gemini, Llama | Vulnerability targets |
| AI frameworks | LangChain, LlamaIndex, AutoGPT | Supply chain |
| AI security tools | Garak, PyRIT, Promptfoo | Testing ecosystem |
| AI standards | NIST AI RMF, ISO 42001 | Compliance landscape |
| AI research | Adversarial ML papers, jailbreak repos | Knowledge sources |

*Why prioritize AI?* This is our eventual differentiator. Deep AI coverage establishes expertise.

**Phase 3: Vendor Security Programs (200-500 entities)**

Major vendors and their security infrastructure:

| Category | Examples | Why |
|----------|----------|-----|
| Vendor PSIRTs | Microsoft, Google, Red Hat, Cisco | Advisory sources |
| Bug bounty programs | HackerOne, Bugcrowd hosted programs | Disclosure channels |
| Vendor advisories | MSRC, RHSA, DSA | Enrichment sources |
| Cloud security | AWS Security Hub, Azure Defender | Platform-specific |

*Why vendors?* Vendor advisories are a massive source of vulnerability data that often has richer context than NVD.

**Phase 4: Broader Security Ecosystem (500-1000+ entities)**

Long tail of security knowledge:

| Category | Examples | Why |
|----------|----------|-----|
| Security tools | Nmap, Metasploit, Burp Suite | Referenced in vulns |
| Security standards | PCI-DSS, HIPAA, SOC 2 | Compliance mapping |
| Threat intel | MISP, OpenCTI, threat feeds | Future: threat intelligence |
| Research groups | Google P0, Microsoft MSTIC | Attribution |
| Conferences | DEF CON, Black Hat, RSA | Community nodes |

### What We Learn From Seeding

The act of adding entities teaches us:

**Naming edge cases:**
- What about `AT&T`? → `att` (remove special chars)
- What about `CERT/CC` vs `US-CERT`? → Need aliasing strategy
- What about acquired companies? → Historical entities need tracking

**Relationship patterns:**
- Most vulns have CWE mappings... AI vulns are newer and still being classified
- GHSA cross-references CVE... except for ecosystem-specific issues
- Multiple sources may provide different severity assessments... need reconciliation tracking

**Coverage status:**
- CWE has 4 AI-specific entries (e.g., CWE-1427 for prompt injection), gaps remain
- ATT&CK and ATLAS continue expanding
- AI security taxonomies are still maturing

**Data quality observations:**
- Processing backlogs can delay enrichment data
- Cross-references between databases occasionally need correction
- Different sources may assess severity differently

This learning feeds back into spec refinement and overlay priorities.

## Concrete Deliverables

### Version 0.9: Public Draft (Complete)

| Deliverable | Status | Notes |
|-------------|--------|-------|
| Specification (SPEC.md) | Complete | Open for public comment |
| Registry structure | Complete | 700+ namespace definitions (YAML + JSON) |
| Type documentation | Complete | All 10 types documented |
| Design documentation | Complete | RATIONALE, DESIGN-DECISIONS, STRATEGY |
| Namespace documentation | Complete | _index.md files for advisory namespaces |

### Version 1.0: URL Resolution (Current)

| Deliverable | Status | Success Criteria |
|-------------|--------|------------------|
| Registry data (500+ namespaces) | Done (700+ namespaces) | Every namespace has URL resolution rules + description |
| Format metadata | **Done** | `parsability`, `schema`, `parsing_instructions`, `auth` on URL objects. Schemas as `reference` entries. Parsing instruction docs in `docs/parsers/`. API supports `?parsability=structured` filtering. |
| REST API + MCP server | **Live** | [secid.cloudsecurityalliance.org](https://secid.cloudsecurityalliance.org/) — MCP server shipped first, REST API followed |
| Compliance test suite | Not started | Canonical test cases built during API development; doubles as conformance spec for third-party implementations |
| Python library (`secid`) | Not started | `pip install secid` enables parsing and resolution |
| npm/TypeScript library (`secid`) | Not started | `npm install secid` enables parsing and resolution |
| Go library | Not started | Native Go support for cloud-native tools |
| Rust library | Not started | Native Rust support for systems tools |
| Java library | Not started | Native Java support for enterprise tools |
| C#/.NET library | Not started | Native .NET support for Windows ecosystem |

### Skills

Claude Code skills support the registry workflow. Skills are built **incrementally during API development**, not as standalone deliverables — each new namespace, conversion, or test case teaches the skills what they need to cover.

| Skill | Purpose | Status |
|-------|---------|--------|
| [Registry Research](skills/registry-research/) | Research sources, create/update .md registry files, determine resolution strategy | Active |
| [Registry Formalization](skills/registry-formalization/) | Convert .md to .json, validate against JSON Schema, ensure cross-format consistency | Active |
| [Registry Validation](skills/registry-validation/) | Validate registry entries against the JSON schema and naming conventions | **Active** — first non-stub skill |
| [Compliance Testing](skills/compliance-testing/) | Run canonical test suite against resolver implementations, diagnose failures | Stub (accumulates test cases as edge cases are discovered) |
| [SecID User](skills/secid-user/) | Consuming SecID as an end user via the live service | Active (SecID-Service is live) |

### Validation Strategy: AI-Assisted

Registry quality depends on validation. Our approach uses AI as a first-class participant in the validation process.

**The workflow:**

1. **Goal discovery** - Given a SecID like `secid:advisory/redhat.com/errata#RHSA-2024:1234`, ask AI: "What would you typically want to do with this?" The most likely answer: "Find the URL for this RHSA."

2. **Codify the goal** - That answer becomes the success criterion: resolution must produce a working URL.

3. **Add resolution rules** - Create/update the registry entry with URL templates and patterns.

4. **Verify it works** - AI tests the resolution against real identifiers, confirms URLs resolve.

5. **Iterate** - If edge cases fail, refine the rules.

**Why AI-assisted?**

- **Scale**: 500+ namespaces can't be manually validated continuously
- **Consistency**: AI applies the same verification logic everywhere
- **Discovery**: AI can identify what users would expect before we build it
- **Maintenance**: AI can detect URL rot and resolution failures over time

This isn't "AI does everything" - it's AI as a team member that handles the tedious verification work that humans would skip or do inconsistently.

### Version 1.x: Upstream Identifier Tracking

Identifiers before content — see [Upstream Tracking](#upstream-tracking-cross-cutting-goal).
These are Layer 1 (identity and resolution), so they gate everything below.

| Deliverable | Status | Success Criteria |
|-------------|--------|------------------|
| Ingest framework | Planned | Idempotent, provenance-stamped, diff-reporting; generalises the CNA pipeline |
| Identifier ingest (CSA CCM/AICM) | Planned | All 243 AICM and 207 CCM control IDs enumerated, not shape-matched |
| Identifier ingest (BSI C5) | Planned | Per-edition domain codes resolve [#158](https://github.com/CloudSecurityAlliance/SecID/issues/158) |
| Identifier ingest (OWASP AI Exchange) | Planned | Control IDs enumerated from source repo, resolves [#159](https://github.com/CloudSecurityAlliance/SecID/issues/159) |
| Drift audit | Planned | Scheduled re-check reports appeared/disappeared/changed IDs |
| `pattern-breadth-todo.json` empty | Planned | No pattern stands in for an enumerable set |

### Version 1.x: Raw Content

| Deliverable | Status | Success Criteria |
|-------------|--------|------------------|
| Content ingestion (CSA CCM/AICM) | Planned | Spreadsheet data extracted, licensed properly |
| Content ingestion (NIST 800-53) | Planned | Control text available via API |
| Content ingestion (CWE/ATT&CK) | Planned | Weakness/technique descriptions included |
| License tracking | Planned | Every content response includes license + attribution |
| API content endpoints | Planned | `?include=content` returns raw text |

### Version 2.x: Content Metadata + Data Layers

| Deliverable | Status | Success Criteria |
|-------------|--------|------------------|
| JSON schemas for each type | Planned | Documented, versioned schemas for controls, weaknesses, etc. |
| Metadata wrapper | Planned | Raw content wrapped with interpretation + usage guidance |
| Relationship layer | Planned | Connect CVE↔CWE↔ATT&CK, enable graph queries |
| Overlay layer | Planned | Quality flags, cross-references, organizational context |

### Future Applications

| Deliverable | Depends On | Value |
|-------------|------------|-------|
| Web interface | REST API | Browse and search security knowledge visually |
| AI-powered assistant | All of the above | Natural language queries over security knowledge |
| Knowledge graph UI | Relationships | Visualize connections between security concepts |

## Ecosystem Architecture

SecID is designed as a federated ecosystem with multiple independent components:

| Component | What It Is | Can Be Multiple? |
|-----------|------------|------------------|
| **SecID Standard** | The identifier specification (`secid:type/namespace/name#subpath`) | One canonical spec, versioned |
| **SecID Registries** | Namespace definitions, resolution rules | Yes - private registries, organizational overlays |
| **Relationship Databases** | Connections between identifiers | Yes - different sources, perspectives |
| **Enrichment Databases** | Metadata, annotations, context | Yes - organizational data, private enrichments |
| **SecID APIs** | Services that resolve and query | Yes - different providers, implementations |

**Federation means:** Organizations can run their own registries, databases, and APIs that overlay or extend the canonical data. A company might maintain private namespace definitions, internal relationship mappings, or proprietary enrichments - all compatible with the public ecosystem.

### Arbitrary URL Support

SecID identifiers are for **structured security knowledge with defined namespaces**. Arbitrary URLs are explicitly NOT part of the identifier specification (no `secid:url/...` type). However, APIs and databases can support URL queries:

| Component | SecID Identifiers | Arbitrary URLs |
|-----------|-------------------|----------------|
| **SecID Standard** | ✅ Defines these | ❌ Explicitly excluded |
| **SecID Registry** | ✅ Contains these | ❌ Not applicable |
| **Our API** | ✅ Must support | ✅ Probably will support |
| **Our Relationship DB** | ✅ Must include | ✅ Probably will include |
| **Our Enrichment DB** | ✅ Must include | ✅ Probably will include |

**Why this separation?** URLs are already globally unique identifiers - wrapping them in `secid:url/...` adds complexity without value. But APIs and databases can accept URLs as query inputs and store relationships/enrichments for arbitrary web content. This keeps the spec clean while enabling practical use cases like "what do we know about this Stack Overflow answer?"

See [SPEC.md Section 1.3](SPEC.md#13-scope-what-secid-identifies-and-what-it-doesnt) for the full rationale.

## Making SecID Easy to Consume

Our goal is to make SecID as easy to consume as possible. We're building:

| Repository | Purpose | Status |
|------------|---------|--------|
| **SecID** (this repo) | Spec, registry, operations docs | Active |
| **[SecID-Service](https://github.com/CloudSecurityAlliance/SecID-Service)** | Hosted API + MCP server | **Live** |
| **[SecID-Server-API](https://github.com/CloudSecurityAlliance/SecID-Server-API)** | Self-hosted resolver (Python reference implementation) | Active |
| **[SecID-Client-SDK](https://github.com/CloudSecurityAlliance/SecID-Client-SDK)** | Client libraries (Python, TypeScript, Go) + AI instructions | Active |

The public website is not a separate repository: it is an Astro static site in SecID-Service's `website/` directory, served by the same Worker as the API.

### SecID-Client-SDK

Reference client libraries and AI-consumable instructions:
- Python (`pip install secid`) and npm/TypeScript (`npm install secid`) for SEO and discoverability
- AI instructions for generating clients in any language
- Test fixtures extracted from the registry

### LLM-Friendly

We support the [llms.txt standard](https://llmstxt.org/) for AI-friendly content discovery. The website provides `/llms.txt` with structured links to key resources, enabling AI agents to efficiently understand SecID.

See [INFRASTRUCTURE.md](docs/reference/INFRASTRUCTURE.md) for technical details on hosting and architecture.

## Success Indicators

### v1.0 Success Criteria

| Indicator | How We'll Know |
|-----------|----------------|
| Resolution works | Given any registered SecID, we return a working URL |
| Libraries are usable | `pip install secid` and `npm install secid` work out of the box |
| Coverage is comprehensive | Major advisory sources, weakness taxonomies, and control frameworks covered |
| Community adoption | External projects start using SecID identifiers |

### Registry Quality Indicators

| Indicator | Meaning |
|-----------|---------|
| Naming conventions stable | No major spec changes needed after seeding |
| Edge cases documented | Spec handles exceptions gracefully |
| Resolution rules tested | URL templates produce valid, working links |

## Open Questions

Things we'll learn as we build v1.0:

1. **Resolution edge cases**: What happens when a vendor changes their URL structure?
2. **Deprecation**: How do we handle databases that shut down or get acquired?
3. **Search fallback**: When direct URLs aren't possible, what search instructions work best for AI agents?
4. **Update frequency**: How often do registry files need refresh?
5. **Library scope**: Should libraries include validation, or just parsing and resolution?

These will be answered empirically, not theoretically.

