# AGENTS.md

Vendor-neutral guidance for AI agents (Gemini, Claude Code, Codex, Copilot, Antigravity) and contributors working in this repository. `CLAUDE.md` and `GEMINI.md` are pointer shims that load this file. For program-wide authority and review rules, see [`GOVERNANCE.md`](GOVERNANCE.md) and [`CSA-Internal-Governance/SecID`](https://github.com/CSA-Internal-Governance/SecID); repository membership is decided in [`CSA-Internal-Governance/Charter/PROGRAMS.md`](https://github.com/CSA-Internal-Governance/Charter/blob/main/PROGRAMS.md) and described in [`CSA-Internal-Governance/SecID/README.md`](https://github.com/CSA-Internal-Governance/SecID/blob/main/README.md).

## Project Overview

**SecID is about labeling and finding security knowledge. That's it.**

SecID provides a grammar and registry for referencing security knowledge. SecID does not assign identifiers—those come from their respective authorities (MITRE, NIST, etc.).

**Scope is deliberately broad.** The test is *would a security practitioner, or a practitioner in a security-adjacent field, get value from being able to find this easily?* — if yes, it is in scope. The security-adjacent fields (privacy, AI risk and governance, compliance and assurance, and others) are listed in [CLASSIFY.md Step 0](docs/guides/CLASSIFY.md#the-fields-in-scope). That includes the risk and assurance frameworks of safety-critical industries (ISO 26262/ASIL, IEC 61508/SIL, ISO 14971, DO-178C); being a safety rather than a security standard is not grounds for exclusion. Scope is a separate question from **registrability** — whether an issuing authority and an enumerable identifier space exist. See [CLASSIFY.md Step 0](docs/guides/CLASSIFY.md#step-0-is-it-in-scope).

Format: `secid:type/namespace/name[@version][?qualifiers][#subpath[@item_version][?qualifiers]]`

Examples:
- `secid:advisory/mitre.org/cve#CVE-2024-1234` - CVE record
- `secid:weakness/mitre.org/cwe#CWE-79` - CWE weakness
- `secid:ttp/mitre.org/attack#T1059.003` - ATT&CK technique
- `secid:control/nist.gov/csf@2.0#PR.AA-01` - NIST CSF control
- `secid:reference/arxiv.org/2303.08774` - arXiv paper

## Current Status: v1.0 (Live)

The resolver is live at secid.cloudsecurityalliance.org with 2,342 namespaces across 10 types. The grammar, type list, and registry format are frozen for v1.0. Post-1.0 work continues on the Relationship Data Layer and Data Enrichment Layer (parallel research tracks).

**SecID's goal** (GOALS.md) is to list and link everything security-related and make it easy for AI to use, in four levels: link everything; rules and guidance for getting a copy; rules and guidance for processing it; processed copies of everything, as far as possible. **SecID 2.0 is in design.** v1.0 answers *where is it*. v2.0 answers *what is it* — the content itself, gathered and structured (available only internally for now), plus the toolchain that produces and verifies it. Every identifier is public in SecID-Links. Running SecID yourself (formerly v3.0) is a possible product, not a goal. Crucially for registry work: **2.0 adds nothing to the registry format.** The registry keeps holding identity, resolution, and disambiguation, and refers out to separate `SecID-Data-*` repositories (ADR-010).

See GOALS.md for the goals, ROADMAP.md ("SecID 2.0 and 3.0") for the order of work, and DECISIONS.md ADR-010/011/012 for the decisions and their rejected alternatives.

## Three Layers

SecID separates concerns:

| Layer | Contains | Example |
|-------|----------|---------|
| **Registry** | Identity, resolution, disambiguation | "CVE IDs look like CVE-YYYY-NNNNN, resolve at cve.org" |
| **Relationship** | Equivalence, succession | "This DOI = this arXiv paper" |
| **Data** | Enrichment, metadata | "This CVE affects Linux, severity high" |

The registry (this repo) only handles identity, resolution, and disambiguation.

## Document Map

With 20+ markdown files, know which document answers which question:

| Question | Read This |
|----------|-----------|
| What are the design principles? | [PRINCIPLES.md](PRINCIPLES.md) - AI-first, helpful over correct, four response outcomes |
| How do SecID strings work? | [SPEC.md](SPEC.md) - grammar, types, parsing, encoding |
| Why does SecID exist? | [RATIONALE.md](docs/explanation/RATIONALE.md) |
| Why was X designed this way? | [DESIGN-DECISIONS.md](docs/explanation/DESIGN-DECISIONS.md) - longer-form explanations |
| When was X decided, what were the alternatives? | [DECISIONS.md](DECISIONS.md) - chronological ADR log with rejected alternatives |
| **Is this in scope, and what type is it?** | **[CLASSIFY.md](docs/guides/CLASSIFY.md)** - Step 0 scope test (would a security or security-adjacent practitioner get value from finding it?) and the fields in scope, then the classification procedure: type, subtype, namespace, name; boundary tests; worked examples; how to spot gaps |
| How do I add a namespace? | [REGISTRY-GUIDE.md](docs/guides/REGISTRY-GUIDE.md) - principles, patterns, process |
| How do I add a namespace (step-by-step)? | [ADD-NAMESPACE.md](docs/guides/ADD-NAMESPACE.md) - task-oriented walkthrough |
| How do I update an existing namespace? | [UPDATE-NAMESPACE.md](docs/guides/UPDATE-NAMESPACE.md) |
| How do I convert YAML to JSON? | [YAML-TO-JSON.md](docs/guides/YAML-TO-JSON.md) |
| How do I write and test regex patterns? | [REGEX-WORKFLOW.md](docs/guides/REGEX-WORKFLOW.md) |
| What's the JSON schema? | [REGISTRY-JSON-FORMAT.md](docs/reference/REGISTRY-JSON-FORMAT.md) - the authoritative registry format (what the resolver serves) |
| What's the legacy `.md` format? | [REGISTRY-FORMAT.md](docs/reference/REGISTRY-FORMAT.md) - YAML+Markdown (legacy; 122 namespaces still carry one) |
| What's being built and when? | [ROADMAP.md](ROADMAP.md) |
| How does versioning work? | [VERSIONING.md](docs/reference/VERSIONING.md) - analysis, API behavior, response outcomes |
| Edge cases with domains? | [EDGE-CASES.md](docs/reference/EDGE-CASES.md) |
| When do we host data ourselves? | [DATA-HOSTING-RULES.md](docs/reference/DATA-HOSTING-RULES.md) - the 3 rules, licensing, data repo structure |
| Where do fetched originals go, and when has a source changed? | [RAW-STORE.md](docs/reference/RAW-STORE.md) - private raw store, metadata, change detection |
| **What's the plan for v2/v3?** | **[V2-V3-PROGRAM.md](docs/project/V2-V3-PROGRAM.md)** - the index of every workstream, what's decided, what's open, and the order things depend on |
| What's deferred? | [TODO.md](docs/project/TODO.md), [registry/_deferred/](registry/_deferred/) |
| What's proposed? | [docs/proposals/](docs/proposals/) - proposals for registry schema changes |
| Multi-repo architecture? | [INFRASTRUCTURE.md](docs/reference/INFRASTRUCTURE.md) |
| What does the API return? | [API-RESPONSE-FORMAT.md](docs/reference/API-RESPONSE-FORMAT.md) - envelope, progressive resolution, cross-source search |
| AI agent instructions? | [AGENTS.md](AGENTS.md) |
| How are PRs reviewed (Claude Code Review / Codex / Copilot)? | [REVIEW.md](REVIEW.md) and [Code Review Rules](#code-review-rules) |
| How is SecID deployed? | [docs/operations/](docs/operations/) - DNS, deployment, CI/CD, bootstrap |
| How do I research a new namespace? | [skills/registry-research/](skills/registry-research/) - research workflow skill |
| How do I convert .md to .json? | [skills/registry-formalization/](skills/registry-formalization/) - formalization skill |
| How do I validate a registry entry? | [skills/registry-validation/](skills/registry-validation/) - validation skill |
| How do I test a resolver? | [skills/compliance-testing/](skills/compliance-testing/) - compliance testing skill |
| How do I use SecID as an end user? | [skills/secid-user/](skills/secid-user/) - end-user usage skill |
| How do I add a methodology? | [METHODOLOGY-PROCESS.md](docs/proposals/METHODOLOGY-PROCESS.md) |
| What format/schema does a URL return? | [REGISTRY-JSON-FORMAT.md](docs/reference/REGISTRY-JSON-FORMAT.md) "Format Metadata" section |
| How do I parse a specific data format? | [docs/parsers/](docs/parsers/) - parsing instruction documents (e.g., cve-json-5.md) |
| Is this acronym/short-name already used? | [NAMING-COLLISIONS.md](docs/NAMING-COLLISIONS.md) - consolidated acronym collisions; resolution is always by canonical DNS namespace |
| What subtypes (kinds) exist within a type? | [TYPES-AND-SUBTYPES.md](docs/reference/TYPES-AND-SUBTYPES.md) - 10 types + named subtypes (e.g., `subtype: ["glossary"]`) + when to subtype vs. split |
| What's the JSON Schema for registry files? | [schemas/registry-namespace.schema.json](schemas/registry-namespace.schema.json) (Draft 2020-12); REST API in [schemas/openapi.yaml](schemas/openapi.yaml) |

Documents in [docs/future/](docs/future/) (RELATIONSHIPS.md, OVERLAYS.md, FUTURE-VISION.md, STRATEGY.md, USE-CASES.md) are exploratory/aspirational — not needed for day-to-day registry work.

## Multi-Repo Architecture

See [INFRASTRUCTURE.md](docs/reference/INFRASTRUCTURE.md) for details; repository membership is decided in [`CSA-Internal-Governance/Charter/PROGRAMS.md`](https://github.com/CSA-Internal-Governance/Charter/blob/main/PROGRAMS.md) and described in [`CSA-Internal-Governance/SecID/README.md`](https://github.com/CSA-Internal-Governance/SecID/blob/main/README.md). This repo is the spec + registry only:

| Repo | Purpose |
|------|---------|
| **[SecID](https://github.com/CloudSecurityAlliance/SecID)** (this repo) | Specification, registry data, design documents, operations docs |
| **[SecID-Service](https://github.com/CloudSecurityAlliance/SecID-Service)** | Cloudflare Worker REST API + MCP server, plus the public website (an Astro static site in its `website/` directory, served by the same Worker) — live at [secid.cloudsecurityalliance.org](https://secid.cloudsecurityalliance.org/) |
| **[SecID-Server-API](https://github.com/CloudSecurityAlliance/SecID-Server-API)** | Self-hosted resolver — Python reference implementation (REST API + optional MCP); TypeScript and Go implementations are planned. Run your own SecID server. |
| **[SecID-Client-SDK](https://github.com/CloudSecurityAlliance/SecID-Client-SDK)** | Client libraries + AI instructions (Python, TypeScript, Go) |
| **[SecID-Links](https://github.com/CloudSecurityAlliance/SecID-Links)** | **Public.** Created 2026-12-17. SecID's public index: every identifier each provider has issued (CSV, `id,link`), and rules for sources too large or fast-changing to list (CVE, GHSA, OSV). Pointers only, no content: the content stays in the private `SecID-Data-*` repositories. Layout mirrors the registry. Design: #584. |
| **[SecID-Data-disa.mil](https://github.com/CloudSecurityAlliance-DataSets/SecID-Data-disa.mil)** | **Private** (since 2026-12-17; moved to `CloudSecurityAlliance-DataSets`). DISA STIG/SRG content — 511 document-releases, 53,674 rules, quarterly ingests tagged `vYYYY.MM`. First data repo; sets the standard layout (ADR-014) and the promote-out-of-region rule (ADR-013). |
| **[SecID-Data-nist.gov](https://github.com/CloudSecurityAlliance-DataSets/SecID-Data-nist.gov)** | **Private.** Created 2026-12-13 in `CloudSecurityAlliance-DataSets`. AI-ready forms (Markdown, structured JSON) of NIST's publications; PDFs go to the ADR-017 S3 mirror. **`nvd.nist.gov` is placed here, but NVD data is not copied**: SecID points at NVD's API and feeds and provides tools instead (#549). |
| **SecID-Data-\*** | Extracted content, **all private** (2026-12-17); access will be granted later through a separate system. Sharded into dedicated repositories for anchor authorities (`nist.gov`, `cisa.gov`, `fedramp.gov`, `cloudsecurityalliance.org`, `mitre.org`+`cve.org`, `owasp.org`+`cyclonedx.org`), major jurisdictions (`europa.eu`, `gov`, `ca`, `jp`, `uk`, `de`, `au`, `sg`, `in`, `cn`), and the shared `SecID-Data` repo (`<50 MB` domains, plus `index.csv`, the master list of every host and the repository holding it). New data repositories live in `CloudSecurityAlliance-DataSets`, and defensive upstream mirror forks are dropped (DECISIONS.md, 2026-12-11) — see [DATA-HOSTING-RULES.md §3](docs/reference/DATA-HOSTING-RULES.md#3-canonical-list-of-separate-secid-data--repositories) (`#238`–`#272`). |

## Repository Structure

```
secid/
├── SPEC.md, PRINCIPLES.md, ROADMAP.md, DECISIONS.md, GOVERNANCE.md, AGENTS.md, REVIEW.md   # Top-level specs, governance, review rules + ADR log
├── docs/                    # reference/, explanation/, guides/, proposals/, research/, future/, project/, operations/, parsers/ — see Document Map above
├── registry/                # Namespace definitions (one file per namespace)
│   ├── <type>.md            # Type description (e.g., advisory.md)
│   ├── <type>.json          # Type description in JSON (10 files, the .json counterpart of <type>.md)
│   ├── <type>/_template.md  # Legacy YAML+Markdown template (there is no JSON template yet)
│   ├── <type>/<tld>/<domain>.json  # Namespace file, reverse-DNS (e.g., org/mitre.json) — authoritative, every namespace
│   ├── <type>/<tld>/<domain>.md    # Optional legacy YAML+Markdown companion (122 namespaces)
│   └── _deferred/           # Partially researched entries not ready for main registry (e.g., cti/)
├── schemas/                 # OpenAPI spec + registry-namespace JSON Schema (JSON validation source of truth)
├── scripts/                 # Maintenance/research tooling (CNA pipeline, counts, scanners, stub generators)
├── seed/                    # Research scratchpad CSVs — pre-registry; promote into registry/ with provenance
├── plugins/secid/           # Local Claude Code plugin: MCP server.py + /resolve /lookup /describe commands
├── working-data/            # Out-of-band staging (CNA pages, known-broken overlay, audit artifacts)
├── slides/                  # Presentation assets (overview deck)
└── skills/                  # Top-level workflow skills (registry-research, -formalization, -validation, compliance-testing, secid-user)
```

## Code Review Rules

For automated and agent code reviews (`codex review`, Claude Code Review via [`REVIEW.md`](REVIEW.md), and GitHub Copilot Code Review), enforce these checks on every pull request:

1. **Authority, Provenance, and CI Gate Guardrails:** Agent-authored commits must end with `AI-Agent: <Name>`, and agent PR bodies/comments must start with `*Agent: <Name> (SecID governing agent)*`. Every change to CI gates (`.github/workflows/registry-ci.yml`), required checks (`ci-passed`), branch protection, validator/test scripts (`scripts/validate-*.py`, `scripts/check-*.py`, `scripts/test-*.py`, `scripts/test-*.sh`, `scripts/*-todo.json`), `GOVERNANCE.md`, `AGENTS.md`, or `REVIEW.md` unconditionally requires a different-vendor review and a decision record, and never merges on the authoring agent's review alone; widening agent authority requires Kurt's approval first. Preserve all four blocking jobs (`validate-schema`, `validate-subtypes`, `validate-pattern-breadth`, and `tooling-tests` covering `test-update-counts.sh`, `test-validate-type-list.sh`, `test-encoding.py`, `test-secid-complete-sync.sh`), the validator self-tests (`test-validate-schema.py`, `test-validate-subtypes.py`, `test-validate-pattern-breadth.py`), and the fail-closed `ci-passed` gate that `notify-service` depends on. Never allow licensed content from `dataset-private-laws-regulations-standards` in this public repository.
2. **JSON Authoritativeness and Schema Compliance:** `registry/<type>/<tld>/<domain>.json` is authoritative (`.md` alone is never served). Verify reverse-DNS path mapping, JSON Schema compliance (`python3 scripts/validate-registry-schema.py`), and `null` (researched, confirmed empty) vs. absent (not yet researched) semantics.
3. **Pattern Breadth, Canonical Names, and Regex Safety:** Every `match_nodes[].patterns` entry must be anchored (`^...$`), ECMAScript-compatible, and free of catastrophic backtracking. Enforce `scripts/check-pattern-breadth.py` (no catch-alls; sets ≤ 50 values enumerated directly; `"open_pattern": true` only for genuinely unbounded identifier spaces) and `scripts/check-canonical-names.py` (top-level `patterns[0]` must strip to `[A-Za-z0-9_-]`, no dots or slashes).
4. **Subpath URL Templates and URL Policy:** Below the top-level source node, URL templates (`{id}`, `{var}`) must live in `data.url`, never only in `data.urls[]` (`scripts/check-url-templates.py`). All URLs must use `https://` unless listed in `scripts/http-exception-allowlist.txt` (`scripts/validate-urls.py`). Preserve exact source identifier formats with no lossy normalization.
5. **Version Resolution, Examples, and Cross-Repo Lockstep:** Verify `version_required`, `versions_available`, `version_disambiguation`, version-node patterns, and `data.versions_available[].aliases` (`label` and `on_match` in `substitute | reject | resolve`, never shadowing a real `version`, validated by `scripts/validate-version-aliases.py`). Child-level `data.examples` must use structured `ExampleObject` entries (`{input, url, variables?}`) that pass `SecID-Service`'s auto-generated `test/resolver.test.ts`. If a PR removes/renames a source or version, or changes `version_required` or version ordering asserted in `SecID-Service` tests (`test/resolver.test.ts`, `test/parser.test.ts`, `test/website.spec.ts`) or `SecID-Client-SDK` conformance fixtures (`tests/conformance/fixtures.json`), require compatible updates in each affected repository (`SecID-Service` **first** before merging here). Run `./scripts/update-counts.sh` whenever namespace files are added or removed. Changes to `type` or `subtype` values must match `SecID-Service/src/type-registry.ts` (`scripts/validate-type-list.py` and `scripts/validate-subtypes.py`, updating their pinned `SecID-Service` SHA together).

## Registry File Format

**JSON (`.json`) is authoritative. YAML+Markdown (`.md`) is legacy and optional.** The resolver (SecID-Service, via the KV upload), the JSON Schema, and every CI gate read only `.json`; nothing reads `.md`. Every namespace has a `.json` file (all 2,342 namespaces). Only 122 legacy entries also have a `.md` companion — the rest are JSON-only, including everything bulk-generated (CNA disclosure entries, entity stubs). When a namespace has both and they disagree, the `.json` is what users get. See [REGISTRY-JSON-FORMAT.md](docs/reference/REGISTRY-JSON-FORMAT.md) for the format and [schemas/registry-namespace.schema.json](schemas/registry-namespace.schema.json) for validation.

One file per namespace containing all sources from that organization. There is no JSON template yet; the per-type `registry/<type>/_template.md` files describe the legacy YAML format. The practical starting point for a new `.json` file is an existing file of the same type (see "Key reference files" below).

### Status Values

**JSON files** use: `proposed`, `draft`, `pending`, `published` (schema enum). Today every namespace is `draft`.

**Legacy YAML files** use: `active`, `draft`, `superseded`, `historical`

`published` means "reviewed", not "complete". Empty arrays and `null` values are valid—they show we looked and found nothing.

### Null vs Absent Convention

In registry data, `null` and absent mean different things:
- **`null`** = "we looked and found nothing" (researched, confirmed empty)
- **absent field** = "not yet researched" (unknown state)

Optional per-field metadata (`_checked`, `_updated`, `_note` suffixes) record *when* data was verified. A `null` with `_checked` tells you when the absence was confirmed. See [REGISTRY-JSON-FORMAT.md](docs/reference/REGISTRY-JSON-FORMAT.md) "Per-Field Metadata" for naming conventions and examples.

### Format Metadata

URL objects (both source-level `urls[]` and per-item match_node children) carry optional format metadata:

- **`parsability`**: `"structured"` (machine-readable) or `"scraped"` (HTML/unstructured)
- **`schema`**: SecID reference to the data schema (e.g., `secid:reference/cve.org/cve-schema@5.2.0`). Schemas are `reference` registry entries.
- **`parsing_instructions`**: SecID reference to a parsing instruction document (e.g., `secid:reference/cloudsecurityalliance.org/secid-parsers#cve-json-5`). Documents live in `docs/parsers/`.
- **`auth`**: Free text describing authentication requirements.

All four are optional. Absent means "not yet documented." See [REGISTRY-JSON-FORMAT.md](docs/reference/REGISTRY-JSON-FORMAT.md) "Format Metadata" for full details.

## Key Design Principles

See [PRINCIPLES.md](PRINCIPLES.md) for the full treatment. The short version:

1. **Labeling and finding** - Identity, resolution, disambiguation only. Enrichment and relationships are separate layers.
2. **AI-first, human-legible** - Primary consumer is AI agents, but humans must be able to read and write everything.
3. **Helpful over correct** - Always return something useful. Never a bare error.
4. **Four response outcomes** - Every query returns one of: exact match, corrected match, related data, not found (with guidance).
5. **Honest uncertainty** - Say what you know, what you don't, and what the risks are.
6. **Follow the source** - Use names and ID structures the source uses. Preserve identifiers exactly.
7. **Never normalize lossily** - No lowercasing, no character stripping, no format mangling. Canonical form is the source's form.
8. **PURL compatibility** - Same grammar as Package URL, different scheme.
9. **Progressive resolution** - Try most specific match first, loosen progressively.
10. **Wildcard convention** - `/*` at any level for exploration and discovery.

## SecID Types

| Type | Identifies | Notable subtypes / overloads |
|------|------------|------------------------------|
| `advisory` | Publications about vulnerabilities (CVE, GHSA, vendor advisories) | `subtype: ["incident"]` for incident reports (AIID, NHTSA SGO, AIAAIC, CA DMV autonomous-vehicle reports) |
| `weakness` | Abstract flaw patterns (CWE, OWASP Top 10) | — |
| `ttp` | Adversary techniques (ATT&CK, ATLAS, CAPEC) | — |
| `control` | Security requirements (NIST CSF, ISO 27001, benchmarks) | Prescriptive benchmarks (HarmBench, WMDP), documentation standards (Model Cards) — implicit, untagged today |
| `capability` | Product security features with configuration, audit, and remediation (AWS S3 encryption, CloudTrail) | — |
| `methodology` | Formal processes for producing security analysis, scores, mappings, decisions (CVSS, SSVC, IR 8477, STRIDE) | — |
| `disclosure` | Vulnerability disclosure programs, policies, reporting channels | — |
| `regulation` | Laws and legal requirements (GDPR, HIPAA) | — |
| `entity` | Organizations, products, services | — |
| `reference` | Documents, research, identifier systems (arXiv, DOI, ISBN, RFCs) | `subtype: ["glossary"]` for glossary-shaped references with term-level subpaths (NIST CSRC, CSA, OWASP, ENISA) |

Types are intentionally overloaded — use the existing type plus a `subtype:` tag rather than splitting unless the four "When to Split" criteria are met. See [TYPES-AND-SUBTYPES.md](docs/reference/TYPES-AND-SUBTYPES.md) for the full subtype catalog, naming convention, and split-vs-subtype decision gate.

**WARNING: Adding a new type requires coordinated changes across multiple repos.** The type list is hardcoded in:
1. **This repo** — SPEC.md, AGENTS.md, registry directory structure, `schemas/registry-namespace.schema.json` (the `type` field's `enum`)
2. **SecID-Service** — `src/type-registry.ts` (the canonical `TYPE_REGISTRY` constant). Per PR #8, this is the single source of truth within SecID-Service: `mcp.ts`, `api.ts`, the homepage, and the Resolver component all import from it; no other files hardcode the list.
3. **SecID-Server-API** — `python/registry_loader.py` defines `SECID_TYPES`; `python/resolver.py` and `python/secid_server.py` import it.
4. **SecID-Client-SDK** — type names appear in **docstrings only** (Python, TypeScript, Go); the clients do NOT validate types and pass values through. Docstrings should be updated for accuracy but won't cause functional breakage if missed.

The parser will **reject** queries for types not in the hardcoded list. The website will **not display** types it doesn't know about. CI/CD does **not** auto-detect new types from registry data. A new type is a spec-level change, not just a registry addition.

## Granularity

Use the hierarchy levels the source provides:

```
secid:control/cloudsecurityalliance.org/ccm@4.0           → Whole framework
secid:control/cloudsecurityalliance.org/ccm@4.0#IAM       → Domain (group of controls)
secid:control/cloudsecurityalliance.org/ccm@4.0#IAM-12    → Specific control
```

Document each level with its own pattern node and description.

## Namespace-to-Filesystem Algorithm

Given a namespace like `github.com/advisories` and type `advisory`:

1. Split namespace at first `/` → domain `github.com`, path `advisories`
2. Split domain on `.` → `github`, `com`
3. Reverse → `com/github`
4. Append path portion → `com/github/advisories`
5. Append `.json` → `com/github/advisories.json`
6. Prepend `registry/<type>/` → `registry/advisory/com/github/advisories.json`

Simple cases: `mitre.org` → `registry/<type>/org/mitre.json`, `nist.gov` → `registry/<type>/gov/nist.json`. A legacy `.md` companion, if one exists, sits at the same path with `.md`.

## Adding New Namespaces

1. Determine type (advisory, weakness, ttp, control, capability, methodology, disclosure, regulation, entity, reference)
2. Compute the filesystem path using the algorithm above
3. Check if the `.json` file already exists — if so, add a match_node to it
4. If new, create the `.json` file, modelled on an existing file of the same type, and validate it with `python3 scripts/validate-registry-schema.py`
5. Include: urls, pattern tree nodes (match_nodes with descriptions), examples
6. Use `registry/_deferred/` for incomplete research

See [REGISTRY-GUIDE.md](docs/guides/REGISTRY-GUIDE.md) for detailed patterns. Note that [ADD-NAMESPACE.md](docs/guides/ADD-NAMESPACE.md) still walks through the older `.md`-first workflow; a `.md` file alone is never served.

## Pattern Tree (match_nodes)

The JSON format uses a nested `match_nodes` array (not flat `id_pattern` lists) to match subpath identifiers. Each node can have children for hierarchical ID systems:

```json
{
  "match_nodes": [
    {
      "patterns": ["(?i)^cve$"],
      "description": "Common Vulnerabilities and Exposures",
      "weight": 100,
      "data": {
        "examples": ["CVE-2024-1234", "CVE-2021-44228"]
      },
      "children": [
        {
          "patterns": ["^CVE-\\d{4}-\\d{4,}$"],
          "description": "Standard CVE ID format",
          "weight": 100,
          "data": {
            "url": "https://www.cve.org/CVERecord?id={id}",
            "examples": [
              {"input": "CVE-2021-44228", "url": "https://www.cve.org/CVERecord?id=CVE-2021-44228"}
            ]
          }
        }
      ]
    }
  ]
}
```

Source-level `data.examples` uses bare strings (representative samples). Child-level `data.examples` uses structured ExampleObject entries (`{input, variables, url, note}`) that serve as test fixtures. See [REGISTRY-JSON-FORMAT.md](docs/reference/REGISTRY-JSON-FORMAT.md) for full schema.

Two rules the resolver depends on, each enforced by a CI gate:

- **A subpath URL template goes in `data.url`, never only in `data.urls[]`.** Resolvers substitute `{id}` into `data.url` alone; below the top level, `urls[]` is passed over. All 14,150 STIG rule nodes once carried their template only in `urls[]` and resolved as `found` with no URL (fixed in #196). `check-url-templates.py` rejects the shape.
- **A top-level node's `patterns[0]` must be a clean literal** — after stripping `(?i)`, `^`, `$` and unescaping, only `[A-Za-z0-9_-]` (no dots). The resolver uses it as the canonical name; when it is not a literal, the resolver slugifies the description instead, producing names like `iso/iec-27006-—-requirements-…` whose `/` breaks parsing. `check-canonical-names.py` enforces it; nodes that cannot honestly have one name (numbered families, name-is-the-ID references like arXiv, dotted names like `X.805`) are tracked in `scripts/canonical-names-todo.json` pending a SecID-Service change.

See `registry/advisory/com/redhat.json` for a complex example with nested children (RHSA/RHBA/RHEA under errata), and `registry/advisory/org/debian.json` for range-table variable extraction.

## JSON Registry Files

Every registry namespace has a `.json` file; it is the only format the resolver serves. 122 of them also have a legacy `.md` companion.

<!-- REGISTRY-COUNTS-START -->

| Type | Count |
|------|-------|
| Advisory | 56 |
| Weakness | 13 |
| Ttp | 4 |
| Control | 247 |
| Capability | 54 |
| Methodology | 25 |
| Disclosure | 501 |
| Regulation | 94 |
| Entity | 1061 |
| Reference | 287 |
| **Total** | **2342** |

<!-- REGISTRY-COUNTS-END -->

Run `./scripts/update-counts.sh` to refresh these counts after adding namespaces.

**Key reference files for complex patterns:**
- `registry/advisory/org/mitre.json` — CVE (with cvelistV5 variable extraction)
- `registry/advisory/org/debian.json` — DSA/DLA (range-table year lookup)
- `registry/advisory/com/redhat.json` — Errata (RHSA/RHBA/RHEA), CVE, Bugzilla
- `registry/advisory/com/google.json` — OSV, Chrome, Android, GCP, Project Zero
- `registry/advisory/com/suse.json` — SUSE-SU (colon-in-ID variable extraction)
- `registry/weakness/org/owasp.json` — `version_required`, `version_disambiguation`, structured ExampleObject fixtures
- `registry/control/org/cloudsecurityalliance.json` — CCM, AICM (versioned controls), CCM-CAIQ, AICM-CAIQ (assessment questions, sub-numbered `XXX-NN.M` IDs), STAR (`type: registry` flag)
- `registry/reference/org/cloudsecurityalliance.json` — CSA website artifacts (1,131 publications with known_values lookup)
- `registry/control/org/iso.json` — 6 ISO standards
- `registry/ttp/org/mitre.json` — ATT&CK, ATLAS, CAPEC
- `registry/disclosure/org/cloudsecurityalliance.json` — Product security program (first disclosure entry)

Use `registry/CONVERSION-REVIEW-PROMPT.md` for AI-assisted review of YAML→JSON conversions.

## Entity Type

Entity files describe organizations and their products/services. **YAML `.md` files** use a `names` block; **JSON `.json` files** use `match_nodes` — the same tree structure as all other types. This means the resolver walks the same tree for entities as for advisories.

Entity match_nodes use literal patterns (`(?i)^openshift$`) since entity names are fixed strings. Products with variants become parent → children relationships (e.g., OpenShift → ROSA, ARO). Entity-specific `data` fields include `issues_type` and `issues_namespace` for cross-referencing.

See [REGISTRY-JSON-FORMAT.md](docs/reference/REGISTRY-JSON-FORMAT.md) "Entity Type" section for the full schema and example.

**Many entity files are auto-generated stubs.** `scripts/generate-entity-stubs-from-disclosure.py` mines disclosure CNA data to bulk-create thin entity records as resolution anchors — they exist so cross-references (e.g., `issues_namespace` pointers from disclosure entries) resolve. PR #83 created 475 such stubs in one pass. Hand-curated entries can replace stubs and add detail; treat a thin entity file as "stub, expand when needed," not "complete."

## Cross-Type Documentation

Some sources appear in multiple types. For example, a security tool might be both an `entity` (the product) and a `control` (its capabilities). A weakness taxonomy like OWASP AI Exchange defines both `weakness` entries and `control` entries. Each type gets its own registry file — see `registry/README.md` for the dual-documentation pattern.

### Common pattern: standards-publishing organizations

An organization that publishes controls almost always belongs in `entity/` *and* `control/` simultaneously. They have separate roles:

| Type file | Represents | Used for |
|---|---|---|
| `registry/entity/<path>.json` | The organization itself (identity, website, brief description) | Citing the org as a stable anchor; "what is UIDAI?", "who publishes ISO 27001?" |
| `registry/control/<path>.json` | The controls/standards/programs they publish | Citing specific standards; `secid:control/iso.org/27001@2022#A.5.1` |
| `registry/regulation/<publisher-path>.json` | Laws authorizing or shaping their work | Citing specific laws; `secid:regulation/in/gov/meity#aadhaar-act-2016` |

The regulation file lives under the **actual legal publisher's** namespace (Parliament of India for Aadhaar Act, European Commission for PSD2, US Congress for HIPAA) — not under the operating-org's namespace. Cross-references between the three layers will be expressed via the future Relationships layer (SPEC §6); today they're documented in `notes:` field text.

### Worked example: Aadhaar / India Stack

| SecID | File | Description |
|---|---|---|
| `secid:regulation/in/gov/meity#aadhaar-act-2016` | `registry/regulation/in/gov/meity.json` | Aadhaar Act 2016 — the enabling legislation |
| `secid:entity/in/gov/uidai` | `registry/entity/in/gov/uidai.json` | UIDAI — the statutory authority |
| `secid:control/in/gov/uidai/auth-api` | `registry/control/in/gov/uidai.json` | Aadhaar Authentication API spec |

Same `uidai.gov.in` namespace; two type-specific files (entity + control). Plus the regulation under the Indian government's `meity.gov.in` legal-publisher namespace.

### EU directive transposition

EU directives (PSD2, NIS2, eIDAS amendments) get a record under `regulation/eu/europa.json` *and* a per-member-state record under that country's legal publisher (`regulation/de/gesetze-im-internet.json`, `regulation/fr/gov/legifrance.json`, etc.). Each national transposition record notes the parent EU directive's SecID in its `notes:` field. Cross-references will move to structured fields once the Relationships layer ships.

## Claude Code Skills

The `skills/` directory contains workflow skills for common registry tasks. Use the appropriate skill for the task at hand:

| Skill | Status | When to Use |
|-------|--------|-------------|
| `registry-research` | Stub | Researching a new source and creating a `.md` registry entry |
| `registry-formalization` | Stub | Converting `.md` to production `.json` format |
| `registry-validation` | **Active (v0.1)** | Validating `.json` and `.md` files for structural/safety/consistency errors |
| `compliance-testing` | Stub | Testing a resolver implementation against the canonical test suite |
| `secid-user` | Stub | End-user SecID lookups and referencing |

**Typical new-namespace workflow:** research → formalize → validate. Only `registry-validation` is currently built; the others have documentation but no implementation yet.

## Local Claude Code Plugin (`plugins/secid/`)

This repo ships its own Claude Code plugin alongside the spec. Installing it gives Claude direct access to the live resolver without leaving the repo:

- **`server.py`** — local MCP server bridging to the live resolver at secid.cloudsecurityalliance.org
- **`commands/`** — `/resolve`, `/lookup`, `/describe` slash commands (each maps to one resolver tool)
- **`agents/`**, **`skills/`** — plugin-scoped agents and skills (separate from the top-level `skills/` workflow toolkit)
- **`plugin.json`** — manifest

When working in this repo, prefer the MCP resolver tools (`mcp__plugin_secid_secid__resolve`, `__lookup`, `__describe` — or the `mcp__claude_ai_SecID__*` equivalents when connected via the hosted server) over manually grepping `registry/**/*.json`. They return canonical resolution output and are the same answer a user-facing client would see. Fall back to filesystem reads only when (a) the resolver is unreachable, (b) you need to inspect or modify registry data, or (c) you're debugging a deploy-chain issue where live and local may legitimately disagree.

## Development Commands

```bash
# Check registry files have required metadata
rg -n '^type:' registry/**/*.md

# List all namespaces and their types
rg -n '^namespace:' registry/**/*.md

# Find all files for a specific namespace (e.g., mitre.org appears in multiple types)
rg -l 'namespace: mitre.org' registry/

# Count registry namespaces per type (JSON is authoritative)
for type in advisory weakness ttp control capability methodology disclosure regulation entity reference; do echo "$type: $(find registry/$type -name '*.json' -not -name '_*' 2>/dev/null | wc -l)"; done

# Validate all JSON registry files parse correctly
for f in registry/**/*.json; do python3 -c "import json; json.load(open('$f'))" && echo "OK: $f" || echo "FAIL: $f"; done

# List JSON files with structured examples
python3 -c "import json,glob; [print(f) for f in sorted(glob.glob('registry/**/*.json',recursive=True)) if any(isinstance(e,dict) for n in json.load(open(f)).get('match_nodes',[]) for c in n.get('children',[]) for e in c.get('data',{}).get('examples',[]))]"

# Update namespace counts in AGENTS.md and README.md
./scripts/update-counts.sh

# Lint markdown (if markdownlint is installed)
markdownlint **/*.md
```

### Scripts

```bash
# Update namespace counts in AGENTS.md and README.md (run after adding namespaces)
./scripts/update-counts.sh

# CNA disclosure pipeline (generates disclosure registry entries from CVE CNA partner data)
./scripts/fetch-cna-pages.sh              # Download CNA partner HTML pages
node scripts/fetch-cna-details.js         # Extract structured details (or use .py variant)
python3 scripts/generate-cna-disclosure.py # Generate disclosure/*.json files
python3 scripts/enrich-cna-from-cnalist.py # Add cna_id and disclosure_policy from CNAsList.json
python3 scripts/apply-known-broken.py     # Apply known-broken validation overlay (URLs/emails verified broken)
python3 scripts/audit-known-broken.py     # Audit overlay against fresh CNAsList.json (report-only; classifies entries into 4 buckets)

# Entity stub generation (mines disclosure CNA data to bulk-create thin entity records)
python3 scripts/generate-entity-stubs-from-disclosure.py

# Domain-scanning / annotation utilities
python3 scripts/check-security-txt.py     # Fetch security.txt across disclosure namespace domains; annotate registry
python3 scripts/scan-well-known.py        # Scan entity domains for well-known files (llms.txt, robots.txt, security.txt)
python3 scripts/scan-well-known.py --domains cisco.com,github.com  # Scoped scan for selected domains
python3 scripts/scan-mcp-endpoints.py     # Detect MCP endpoints + API/MCP mentions in entity domains' llms.txt
python3 scripts/scan-mcp-endpoints.py --domains cisco.com,github.com  # Scoped probe for selected domains

# Registry validation (CI checks — see .github/workflows/)
python3 scripts/validate-registry-schema.py  # Every registry JSON file against schemas/registry-namespace.schema.json (needs `pip install jsonschema`)
python3 scripts/validate-urls.py             # URL scheme policy: https only (http only for hosts in scripts/http-exception-allowlist.txt); javascript:/data:/file: etc. always rejected
python3 scripts/validate-type-list.py        # Schema `type` enum matches SecID-Service's TYPE_REGISTRY (fetches type-registry.ts at a pinned commit)
python3 scripts/validate-subtypes.py         # Every `subtype:` value is declared in SecID-Service's type-registry.ts (pinned commit)

# Unit tests for the tooling (offline; plain python or pytest)
python3 scripts/test_validate_urls.py        # Asserts validate-urls.py rejects bad schemes/hosts
python3 scripts/test_net_guard.py            # Asserts the SSRF guard (_net_guard.py) used by the scan scripts blocks internal addresses

# DISA STIG/SRG sync (reads the quarterly compilation's ZIP directory via HTTP range requests)
python3 scripts/sync-disa-stigs.py --dry-run # Report changes to registry/control/mil/disa.json
python3 scripts/sync-disa-stigs.py           # Apply them

# Derive tags.country from ccTLDs (never overwrites a curated value; skips vanity TLDs like .io/.ai)
python3 scripts/backfill-country-tags.py --dry-run   # Report
python3 scripts/backfill-country-tags.py --check     # Exit 1 if any derivable tag is missing

# Pattern breadth gate (CI check) — fails on overly broad match_node regexes
python3 scripts/check-pattern-breadth.py             # check the working tree
python3 scripts/check-pattern-breadth.py --self-test # verify the detector itself
python3 scripts/check-pattern-breadth.py --ref REV   # check a past revision
python3 scripts/audit-pattern-breadth.py --top 40    # advisory breadth ranking (never fails)
# Tracked debt lives in scripts/pattern-breadth-todo.json (stale entries fail the gate)

# Canonical-name gate (CI check) — top-level patterns[0] must be a clean literal
python3 scripts/check-canonical-names.py             # check the working tree
python3 scripts/check-canonical-names.py --self-test # verify the detector itself
python3 scripts/check-canonical-names.py --list      # list every offending node
# Tracked debt lives in scripts/canonical-names-todo.json (stale entries fail the gate)

# Entity identifier gate (CI check) — entity purl/cpe fields well-formed, unversioned (ADR-025)
python3 scripts/check-entity-identifiers.py            # check the working tree
python3 scripts/check-entity-identifiers.py --self-test # verify the detector itself

# URL-template gate (CI check) — subpath URL templates must live in data.url
python3 scripts/check-url-templates.py               # check the working tree
python3 scripts/check-url-templates.py --self-test   # verify the detector itself
```

### Pattern breadth: the one rule that protects every query

A pattern is the registry's **only** mechanism for saying "no". A permissive
regex does not defer the claim that an identifier is valid — it asserts the
opposite, which removes the resolver's ability to answer `not_found`. Because
cross-source search walks every namespace, a single catch-all degrades every
query in the system, not just its own namespace. Searching `ismap` once returned
19 results, all fabricated by patterns like `^.+$` and `^[a-z]+(-[a-z]+)*$`,
while the real `ismap.go.jp` namespace appeared nowhere.

`scripts/check-pattern-breadth.py` enforces two rules against the probe corpus
in `scripts/pattern-probes.json`:

1. **Nonsense** — no pattern may match a token no scheme would ever issue.
2. **Cross-class** — no pattern may match identifiers from more than
   `max_groups` unrelated *shape* classes. Probe groups are shape-based, not
   owner-based: `2303.08774` (arXiv) and `9.2.3.11` (ISMAP) are the same group,
   because no regex can tell them apart by form.

Legitimate cross-source overlap is unaffected — every CVE-shaped probe sits in
one group, so a CVE pattern scores 1 no matter how many namespaces publish CVE
data. That overlap is the feature SecID exists to provide.

**Three ways to satisfy the gate**, in order of preference:

| Approach | When | Effect |
|---|---|---|
| Tighten the regex | The identifier set has structure you can express | Best — restores discrimination |
| `data.known_values` | The values are enumerable | Closes the set; resolvers treat an open pattern as closed |
| `"open_pattern": true` | The space is genuinely unbounded (GitHub usernames, Jira project keys, paper slugs) | Declares it reviewed; resolvers exclude the node from **unscoped** search while namespace-scoped resolution still works |
| Entry in `scripts/pattern-breadth-todo.json` | Last resort: the set is finite but you could not enumerate it from a trustworthy source | Records debt with a tracking issue. Printed on every run; does not fail CI. A **stale** entry fails, so fixes must delete their entry |

An enumeration of 50 values or fewer earns no exemption at all — if the values
can be listed, the pattern must be that list. An enumerated pattern discriminates
on its own instead of depending on a resolver honouring `known_values`. Only
larger sets (CSA's 1131 artifact slugs) may lean on `known_values` plus an open
pattern.

Never reach for `open_pattern` to silence the gate on a set you simply have not
researched yet. Removing the item-level node is the honest state — absent means
"not yet researched", a permissive pattern means "everything is valid".

The `apply-known-broken.py` step reads [`working-data/cna/known-broken.json`](working-data/cna/known-broken.json) — a v2.0 schema, AI-consumable, JSON-Patch-like validation overlay. Each entry asserts "at this JMESPath `field_path` in upstream `CNAsList.json`, the `current_value` is broken — here is the `failure`, the `evidence`, and the `upstream_issue` tracking the fix." Matching URL/email values in the disclosure entries are annotated with `_broken: true` plus per-entry metadata (`_broken_verified`, `_broken_failure`, `_broken_note`, `_broken_source`). URL entries carry `_broken_source: CVEProject/cve-website#3937`; email entries carry `_broken_source: CVEProject/cve-website#3938`. Idempotent: removing an entry from the overlay and re-running the script strips the corresponding `_broken_*` fields automatically.

The companion `scripts/audit-known-broken.py` fetches the current upstream `CNAsList.json` (or uses `--cnas-list PATH` for offline runs) and classifies each overlay entry into four buckets: **still_present** (upstream still holds the broken value at the named `field_path`), **replaced** (`field_path` now resolves to a different value — manual re-validation needed), **disappeared** (`field_path` no longer resolves — orphan, candidate for removal), and **partial** (entry has multiple `field_paths` with mixed buckets). Entries whose `evidence.last_verified` is older than `--stale-days` (default 90) get a stale flag orthogonally. The audit reports only — it does not auto-reprobe URLs/emails. Exit code: 0 if every entry is still_present-and-not-stale; 1 otherwise. Supports `--json` for machine-readable output.

This is a **specification and data repository** — no build system and no compiled code. Validation is the Python scripts above: the CI gates (`validate-registry-schema.py`, `validate-urls.py`, `validate-type-list.py`, `validate-subtypes.py`, `check-pattern-breadth.py`, `check-canonical-names.py`, `check-url-templates.py`) plus offline unit tests for the tooling itself (`scripts/test_*.py`). Anything the scripts do not cover is manual review.

## CI/CD

**JSON registry changes merged to main are automatically deployed to the live resolver at secid.cloudsecurityalliance.org — but only after every validation gate passes.** Broken patterns or invalid JSON would break live resolution, so the deploy trigger depends on the gates.

**One workflow, `.github/workflows/registry-ci.yml` ("Registry CI"),** holds every gate and the deploy trigger:

| Job | Checks |
|---|---|
| `validate-schema` | `validate-registry-schema.py`, `validate-urls.py`, `validate-type-list.py`, `check-url-templates.py` (+ `--self-test`), `validate-version-aliases.py`, `check-examples.py` (+ `--self-test`), `check-regulation-status.py` (+ `--self-test`), `check-entity-identifiers.py` (+ `--self-test`) |
| `validate-subtypes` | `validate-subtypes.py` |
| `validate-pattern-breadth` | `check-pattern-breadth.py` and `check-canonical-names.py`, each after its `--self-test` |
| `tooling-tests` | `scripts/test_*.py` |
| `ci-passed` | Aggregate: succeeds only if every job above succeeded (the branch-protection check) |
| `notify-service` | `needs: ci-passed`; main pushes and manual runs on main only |

Gates run on every PR, regardless of paths, so required checks always report. To add a gate, add a job and list it in `ci-passed`'s `needs:`.

**Deploy chain:**

1. A push to `main` (touching registry JSON, the schema, or the validators), or a manual `workflow_dispatch` on main, runs Registry CI
2. If `ci-passed` succeeds and the push changed `registry/**/*.json`, `notify-service` uses the `SECID_TO_SERVICE_DISPATCH` PAT (fine-grained, scoped to SecID-Service only) to send a `repository_dispatch` event. A failing gate means no dispatch.
3. SecID-Service receives the dispatch and runs its "Upload registry to KV" workflow, which:
   - Builds and tests
   - Runs `scripts/upload-registry-kv.ts --sync` using the `SECID_SERVICE_DEPLOY` Cloudflare token
   - Uploads all expected keys (overwrites) AND deletes orphans (KV keys no longer produced by registry)
   - Deploys the Worker
4. Live resolver serves from `secid_REGISTRY` KV; chain completes in ~1m20s

**Sync semantics:** `--sync` mode means KV exactly matches what the registry produces. Modifying a namespace overwrites its value; deleting a namespace deletes its key; renaming creates new + orphans old (both handled). Source-level changes within a namespace are content-only updates (the namespace key still exists, value gets the new sources array). A 50-key safety threshold blocks accidental mass-delete.

**For manual operations:**

- Test the auto-trigger chain (runs every gate, then dispatches): `gh workflow run "Registry CI" --ref main -R CloudSecurityAlliance/SecID`
- Force a fresh KV sync: `gh workflow run "Upload registry to KV" -R CloudSecurityAlliance/SecID-Service`
- Local audit (no mutations): `npx tsx scripts/upload-registry-kv.ts --sync --dry-run /path/to/SecID` from the SecID-Service repo with `CLOUDFLARE_API_TOKEN` env var set

**Checking deploy-chain health** (do this when a registry change doesn't seem to be reaching the live resolver):

```bash
# Should show recent successful runs of "Registry CI" with notify-service succeeded (not skipped)
gh run list -R CloudSecurityAlliance/SecID --workflow "Registry CI" -L 5

# Should show recent successful runs of "Upload registry to KV" triggered as "registry-updated"
gh run list -R CloudSecurityAlliance/SecID-Service -L 5

# End-to-end check via live resolver (replace with any recently-merged namespace).
# The SecID is passed as the ?secid= query parameter — NOT a path segment.
# (Path-style /resolve/secid:... returns 404 {"error":"Not found"} for every namespace.)
# URL-encode a #subpath as %23, e.g. ...?secid=secid:control/github.com/stuwrtlttle/cme%23CME-601
curl -s 'https://secid.cloudsecurityalliance.org/api/v1/resolve?secid=secid:control/iso.org/27017' | head
```

Failure modes seen historically (none active as of the last verification):
- `SECID_TO_SERVICE_DISPATCH` PAT unauthorized — Registry CI's `notify-service` job fails on the dispatch step
- A registry gate fails on main — `ci-passed` fails and `notify-service` is skipped, so nothing deploys until a fix lands
- `cve-schema` test failures in SecID-Service — manual `Upload registry to KV` runs fail in the test stage
- `CLOUDFLARE_API_TOKEN` expired/scoped wrong — upload step fails

If health-check commands show failures, inspect the failing run's logs and check token validity first.

## Feedback (MCP-only)

- Feedback intake is **MCP-only by design** — no web forms. AI/MCP clients call the **`submit_feedback`** tool on the live MCP server (`secid.cloudsecurityalliance.org`) with `category` (`missing-namespace` | `correction` | `suggestion`) + `secid` + `message`.
- Agents that discover a security source with no registry coverage should call `submit_feedback` (category `missing-namespace`) rather than inventing an entry or telling the user to file an issue.
- Submissions land in the `secid_FEEDBACK` KV store (`feedback:<uuid>`, caller text inside an `untrusted` envelope) for AI-assisted triage. Passive namespace misses — queries naming a valid domain SecID doesn't have — are recorded separately as fixed-shape events in Workers Analytics Engine, with no caller free text, and exported in batches (see SecID-Service `docs/DEMAND-SIGNAL.md`).

## Coding Style & Naming Conventions

- Use 2-space indentation and double-quoted keys/strings in JSON.
- Keep `match_nodes[].patterns` ECMAScript-compatible and anchored (`^...$`).
- Preserve source identifier formats in subpaths (for example, `RHSA-2026:0932`, `T1059.003`) without normalization.
- Follow reverse-DNS path conventions when adding namespace files.

## Testing Guidelines

- No standalone unit-test suite is required for routine registry edits; validate modified files directly (`python3 -m json.tool registry/<type>/<tld>/<namespace>.json > /dev/null` and the CI validators above).
- For pattern changes, include safety checks and example coverage per [`docs/guides/REGEX-WORKFLOW.md`](docs/guides/REGEX-WORKFLOW.md).
- Verify URL template variable extraction against at least one real identifier example before PR.

## Agent Contributions, Hand-Off Labels, and Merge = Deploy

- **Merge = Deploy.** Merging changes under `registry/**/*.json` to `main` automatically deploys to the live resolver (`secid.cloudsecurityalliance.org`) once `Registry CI` passes. Any authority to merge is authority over production (see [`GOVERNANCE.md`](GOVERNANCE.md)).
- **Hand-off labels** track work state alongside topic labels (`registry`, `entity`, `correction`, `bug`, `documentation`, `enhancement`):
  - `ready-for-agent`: context, expected outcome, and acceptance checks are defined; ready for autonomous execution.
  - `in-progress`: actively being worked on by an agent or contributor.
  - `blocked`: waiting on an external dependency, upstream change, or another issue.
  - `needs-human-decision`: requires human governance or policy decision before proceeding.
- **Definition of Ready:** An issue is ready when it states its context, what good looks like (target SecIDs, files, or behavior), and its acceptance checks (validators, tests, or live resolver queries).
- **Definition of Done:** An issue is done when the PR has passed CI (`Registry CI`), received two reviews (primary agent + independent fresh-context review; cross-vendor for substantial changes), merged to `main`, been verified on the live resolver after deploy (when `registry/**/*.json` changed), updated counts/docs (`./scripts/update-counts.sh`), and been closed with a note of what was done.
- **Commit and PR Style:** Use short, imperative commit subjects (`Add ...`, `Fix ...`, `Update ...`, `Document ...`). Keep one logical change per PR and list impacted paths/types. Link issues and include sample SecIDs in PR notes. For PRs that modify regex patterns, include a note about regex safety (anchored, no catastrophic backtracking). Mark agent-authored commits with the trailer `AI-Agent: <name>` and start agent PR bodies/comments with `*Agent: <name> (SecID governing agent)*`.

## Security & Configuration Tips

- Never commit secrets from local `.env` files.
- Keep GitHub Actions credentials in repository secrets only (for example, `SECID_TO_SERVICE_DISPATCH`).

## Parsing, Encoding, Preservation (load-bearing rules)

See [SPEC.md](SPEC.md) §4 (grammar), §7 (parsing), §8 (encoding) for the authoritative treatment. The rules below are the ones future agent instances most commonly get wrong:

- **Parsing requires registry access.** `name` and `subpath` can contain `#`, `@`, `?`, `:` — the registry lookup determines where each component ends. Don't pre-tokenize on punctuation.
- **Namespace matching is shortest-to-longest.** For `github.com/advisories/ghsa`, the parser tries `github.com` first, then `github.com/advisories`. Longest match wins.
- **Subpaths preserve the source's exact format.** Keep colons, dots, dashes as the source writes them: `RHSA-2026:0932` (not `RHSA-2026-0932`), `T1059.003` (not `T1059-003`), `PR.AC-1` unchanged. Never lossy-normalize — that's principle #7 in [PRINCIPLES.md](PRINCIPLES.md).
- **No encoding inside the SecID string itself.** Write `A&A-01` naturally. Percent-encoding (`&`→`%26`, space→`%20`, `:`→`%3A`, `/`→`%2F`, `#`→`%23`) only applies when SecIDs are stored as filenames or carried in URL paths. Resolvers try the input as-is first, then percent-decoded.
- **Version resolution behaves differently when `version_required: true`.** Omitting `@version` against a version-required source returns all matching versions with disambiguation guidance, not a single result. See [REGISTRY-JSON-FORMAT.md](docs/reference/REGISTRY-JSON-FORMAT.md) "Version Resolution Fields".

## Writing Principle

Explain **why**, not just what. "SecID uses `#subpath` because security knowledge is databases of identifiers, not packages with files" is better than just "SecID uses `#subpath` for specific items."
