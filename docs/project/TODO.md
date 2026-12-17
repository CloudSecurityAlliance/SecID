# TODO

Tracking exploratory work and rough notes. **Committed work lives in GitHub issues**, not here — see [open issues](https://github.com/CloudSecurityAlliance/SecID/issues). Updated 2026-05-21 (second sweep).

**For the v2/v3 work specifically, start at [V2-V3-PROGRAM.md](V2-V3-PROGRAM.md)** — it indexes every workstream, what is already decided, what is still open, and the order things depend on. The entries below hold the research detail it points at.

This file is for:
- Research/exploration not yet ready for an issue
- Items intentionally deferred until evidence appears
- Notes captured in passing during sessions

Anything with a clear definition-of-done belongs in an issue.

## Identifier indexes: waiting for examples (December 2026)

- [#584](https://github.com/CloudSecurityAlliance/SecID/issues/584): every provider's identifiers in the public [SecID-Links](https://github.com/CloudSecurityAlliance/SecID-Links) repository. The format is settled (README there); the first lists, the CI collision check and the resolver change wait until there is a larger pile of examples to design against.
- [#582](https://github.com/CloudSecurityAlliance/SecID/issues/582): what changed after the data repositories went private. The DISA links are fixed; serving private content is a design question in [SecID-Service#83](https://github.com/CloudSecurityAlliance/SecID-Service/issues/83).

## Moved from GOALS.md (2026-12-17, #588)

GOALS.md now states outcomes only. These dated items were listed there as near-term (to 2026-Q3) and medium-term
(2026-Q4 to 2027-Q1) goals; they are work, so they live here.

- Complete the client SDK reference implementations (Python, TypeScript, Go) and verify the AI-generation
  instructions produce working clients in Rust, Java and C#.
- Keep the type list consistent across SecID, SecID-Service, SecID-Server-API and SecID-Client-SDK on every type
  addition (`scripts/validate-type-list.py` enforces it within this repository).
- Ship Course 1 (Introduction) training materials in a deliverable form.
- First production users beyond CSA: two or three external organizations, with their feedback captured as issues.
- Federation in practice: at least one external organization runs a public SecID resolver registered in our entries.
- Self-service namespace contribution ([PARTICIPATION-MODEL.md](../proposals/PARTICIPATION-MODEL.md)).
- A conformance test suite any resolver implementation can run.
- Relationship Data Layer V1 design (with a CCM to NIST 800-53 prototype) and Enrichment Data Layer V1 design
  (hyperscaler remediation mapping first).
- Land the 14 CSAF advisory entries and the format metadata fields on the live resolver (status to be checked).
  The live deploy chain they waited on was repaired and verified on 2026-08-21.

## Current registry work (December 2026)

Open issues for registry content the maintainers will add. Each has its scope and sources in the issue.

- **Post-quantum cryptography:**
  - [#529](https://github.com/CloudSecurityAlliance/SecID/issues/529) US documents: FIPS 203–205, SP 800-227, IR 8547, CNSA 2.0, the Quantum Computing Cybersecurity Preparedness Act (PL 117-260), OMB M-23-02, NSM-10.
  - [#530](https://github.com/CloudSecurityAlliance/SecID/issues/530) ANSSI publications.
  - [#531](https://github.com/CloudSecurityAlliance/SecID/issues/531) EU instruments: Recommendation 2024/1101, the NIS Cooperation Group roadmap.
  - [#532](https://github.com/CloudSecurityAlliance/SecID/issues/532) migration guidance from the UK NCSC, Canada's Cyber Centre, BSI (TR-02102), Australia, Korea, Japan and Singapore.
  - [#533](https://github.com/CloudSecurityAlliance/SecID/issues/533) further national agencies and financial regulators, including OSFI, MAS and Singapore's CSA.
- **AI regulation:** [#534](https://github.com/CloudSecurityAlliance/SecID/issues/534) the New York RAISE Act, the EU Digital Omnibus, the GPAI Code of Practice, EO 14365 and Colorado SB26-189, and corrections to the Colorado AI Act, EU AI Act and California SB 53 entries.
- **Corrections and tooling:**
  - [#528](https://github.com/CloudSecurityAlliance/SecID/issues/528) the NIST SP 800-53 control pattern falsely matches BSI TR-02102.
  - [#535](https://github.com/CloudSecurityAlliance/SecID/issues/535) the local MCP plugin fails to start with mcp 2.x.

## Recently shipped (May 2026)

This block is a quick read-out of what landed in the most recent burst of work. For the canonical history, see git log + the GitHub issues/PRs.

- **Subtype framework** — [#46](https://github.com/CloudSecurityAlliance/SecID/pull/46) (TYPES-AND-SUBTYPES.md, 43 methodology entries tagged), [#47](https://github.com/CloudSecurityAlliance/SecID/pull/47) (README), [#49](https://github.com/CloudSecurityAlliance/SecID/pull/49) (CI validator)
- **GLOSSARY proposal accepted** — [#46](https://github.com/CloudSecurityAlliance/SecID/pull/46) — `subtype: ["glossary"]` + dataset-repo pointer (Phase 1). Phase 2 content population is open as [#62](https://github.com/CloudSecurityAlliance/SecID/issues/62)
- **CLAUDE.md visibility improvements** — [#44](https://github.com/CloudSecurityAlliance/SecID/pull/44) (plugins/, working-data/, schemas/ surfaced)
- **Cross-source bare-name search fix** — [SecID-Service #9](https://github.com/CloudSecurityAlliance/SecID-Service/pull/9) — `?secid=cwe`/`capec` now finds source-level matches
- **Subtype filter UI** — [SecID-Service #9](https://github.com/CloudSecurityAlliance/SecID-Service/pull/9) — `?subtype=X` filter + clickable homepage chips
- **Auto-deploy on push to main** — [SecID-Service #9](https://github.com/CloudSecurityAlliance/SecID-Service/pull/9) — no more manual `gh workflow run` needed
- **type-registry single source of truth** — [SecID-Service #8](https://github.com/CloudSecurityAlliance/SecID-Service/pull/8) — `/api/v1/types` endpoint, MCP describe + homepage + Resolver all import from one constant
- **DECISIONS.md ADR log** — [#69](https://github.com/CloudSecurityAlliance/SecID/pull/69) — 8 seed ADRs mirroring SecID-Service convention
- **CVSS reference versioned children** — [#77](https://github.com/CloudSecurityAlliance/SecID/pull/77) — `secid:reference/first.org/cvss@4.0` etc. now resolve to per-version spec docs
- **7 standards added as reference entries** — [#78](https://github.com/CloudSecurityAlliance/SecID/pull/78) — SARIF, CycloneDX, SPDX, VEX, OpenVEX, OSCAL, ROLIE (closed [#72](https://github.com/CloudSecurityAlliance/SecID/issues/72))

## Open follow-ups discovered during recent work

These have GitHub issues — see those for full context.

- **Overly-broad child patterns pollute search results** — [#52](https://github.com/CloudSecurityAlliance/SecID/issues/52). Patterns like `^.+$` in `control/ibm.com` create ~15 false-positives per common short query. Two strands: tighten the patterns (here) or de-weight at search time (SecID-Service).
- **Subtype tagging coverage audit** — [#53](https://github.com/CloudSecurityAlliance/SecID/issues/53). New methodology entries landed without tags ([#50](https://github.com/CloudSecurityAlliance/SecID/pull/50)); CI catches wrong values but not missing ones. Inventory pass needed.
- **Branch protection + CI/CD-automated registry merges** — *deferred from the 2026-06 security audit.* The audit added blocking CI gates on the registry contribution path (URL scheme/host gate `validate-urls.py`, and the ReDoS lint + publish-gate landing next), but **gates only matter once they're required**. To do, in order: (1) enable branch protection on `main` with the `validate` job (schema + URL gate + ReDoS lint) and the publish-gate as **required status checks**, and require a reviewer on `registry/**`, `schemas/**`, `scripts/`, `.github/workflows/`; (2) *only then* move to CI/CD-automated PR merges — the automated gates must be enforced **before** the human merge gate is removed (see THREAT_MODEL-SYSTEM T2 in the audit). Also: verify `https://www.planalto.gov.br` in a browser and drop it from `scripts/http-exception-allowlist.txt` if https works.

## Migrated to issues

Items previously tracked here that now have their own issues:

| Item | Issue |
|---|---|
| Entity-vs-Publication Cleanup | [#54](https://github.com/CloudSecurityAlliance/SecID/issues/54) |
| ISF SOGP / ENX ISA control gaps | [#55](https://github.com/CloudSecurityAlliance/SecID/issues/55) |
| Disclosure safe_harbor research | [#56](https://github.com/CloudSecurityAlliance/SecID/issues/56) |
| Disclosure bug_bounty research | [#57](https://github.com/CloudSecurityAlliance/SecID/issues/57) |
| Prowler checks as control entries | [#58](https://github.com/CloudSecurityAlliance/SecID/issues/58) |
| DISA STIGs as control entries | [#59](https://github.com/CloudSecurityAlliance/SecID/issues/59) |
| TIMESTAMP-FIELDS proposal triage | [#60](https://github.com/CloudSecurityAlliance/SecID/issues/60) |
| ASSERTION-CONTENT-TYPES revision | [#61](https://github.com/CloudSecurityAlliance/SecID/issues/61) |
| GLOSSARY Phase 2 dataset entries | [#62](https://github.com/CloudSecurityAlliance/SecID/issues/62) |
| CIS Benchmarks license check | [#63](https://github.com/CloudSecurityAlliance/SecID/issues/63) |
| V2 Data Repositories | [#64](https://github.com/CloudSecurityAlliance/SecID/issues/64) |
| Training course content | [#65](https://github.com/CloudSecurityAlliance/SecID/issues/65) |
| SecID-Service format metadata | [SecID-Service #10](https://github.com/CloudSecurityAlliance/SecID-Service/issues/10) |
| SecID-Server-API format metadata | [SecID-Server-API #3](https://github.com/CloudSecurityAlliance/SecID-Server-API/issues/3) |
| Sharper methodology-vs-reference test (ADR-009) | [#73](https://github.com/CloudSecurityAlliance/SecID/issues/73) |
| CCM/AICM multi-type modeling | [#71](https://github.com/CloudSecurityAlliance/SecID/issues/71) |
| Relationship Layer Design | [#75](https://github.com/CloudSecurityAlliance/SecID/issues/75) |
| Automate CNA listing refresh | [#76](https://github.com/CloudSecurityAlliance/SecID/issues/76) |

## Active — research and exploration

A handful of standards-coverage candidates remain where placement decisions haven't been made. Each is a small research task before promotion to an issue.

### Standards Registry Coverage — remaining candidates

The 9 standards from the prior list landed: 3 already existed (CSAF, STIX, TAXII), 1 had ambiguous placement and gained both a reference and methodology entry (CVSS, [#77](https://github.com/CloudSecurityAlliance/SecID/pull/77)), and 7 shipped as reference-only ([#78](https://github.com/CloudSecurityAlliance/SecID/pull/78)). One more standard remains in the original list as a research item:

- **OpenDXL** → likely `reference` (data-exchange spec from McAfee/Trellix). Confirm whether the project is still maintained and whether it has any methodology-shaped content beyond the format.

Other standards worth eventual placement decisions (no committed work; promote to issue when someone wants to land them):

- ASVS (OWASP Application Security Verification Standard) → likely `control`
- MASVS (Mobile Application Security Verification Standard) → likely `control`
- WSTG (Web Security Testing Guide) → likely `methodology` (security-testing subtype)
- SSDF (NIST 800-218) — already in `methodology/gov/nist.json` as 800-218? worth confirming
- VERIS already covered as `methodology` (incident-management subtype)

**Working rule** (now codified as ADR-009 candidate in [#73](https://github.com/CloudSecurityAlliance/SecID/issues/73)): a methodology provides standalone judgement guidance citable independent of any output format. A reference specifies how data should be formatted, with judgement-involved-incidental.

### AI-reported link rot and dead namespaces

A namespace that resolves to a dead URL is worse than one that does not exist: it returns an authoritative-looking
answer that is wrong. There are 2,130 namespaces of URLs, and programs end, organisations get acquired, and portals
move. Today the only systematic coverage is `working-data/cna/known-broken.json`, which handles CNA disclosure data
only — roughly a quarter of the registry, and nothing else is monitored.

Two halves:

1. **Track and test.** Periodic reachability checks across registry URLs, with results recorded rather than
   auto-applied — the same posture `audit-known-broken.py` already takes (report, do not reprobe-and-rewrite).
   Generalise the known-broken overlay beyond CNA data.
2. **Let AI report it.** An agent that resolves a SecID and finds a dead link, a moved portal, or a program that has
   plainly ended should be able to say so — filing an issue, or submitting through the existing `submit_feedback`
   MCP tool (which already carries a `correction` category and lands in `secid_FEEDBACK`).

The second half is the higher-yield one. Agents resolve SecIDs constantly and hit link rot in the course of real
work; they are a far denser sampling of the registry than any crawler we would run, and the report arrives with the
context of what the agent was actually trying to do. Feedback intake is MCP-only by design, so this fits the existing
AI-to-AI loop rather than needing a new channel.

Open: whether dead-link reports become issues, feedback entries, or both; what evidence an agent must supply for a
report to be actionable; and how a confirmed-dead namespace is represented — the `_broken: true` annotation pattern
from the CNA overlay is the obvious candidate.

### Search tiering — anonymous, gated, and local

Direction: search becomes **tiered** rather than removed.

| Tier | Gets |
|---|---|
| **Anonymous / hosted** | Direct resolution only, plus a downloadable master index (`type/namespace-domain/`) |
| **Authenticated / gated** | Better hosted search — likely CSA membership or token-scoped |
| **Local** | Whatever you want: SQLite FTS, vector search, custom enrichment, over your own synced copy |

This bounds hosted cost, gives membership a concrete benefit, and keeps the best experience available to anyone
willing to run their own resolver.

**Reuse CSA's existing audience model.** The CSA MCP server already implements exactly this shape: `anonymous` as a
recognised tier alongside authenticated tiers 1–4 and revoked tier 5, with capability gating by working-group /
chapter / staff membership, and a documented convention (ADR-027 §9) for how a gated capability announces itself —
structured errors carrying required-credential and how-to-resolve fields. SecID should adopt the same tiers and the
same error convention rather than inventing a parallel scheme, so a client that understands one CSA service
understands the other.

**The gate is on convenience, not access.** Because the registry and data are CC0 and syncable, anyone can obtain the
full corpus and run better search than the hosted service offers. Gating hosted search therefore cannot function as
lock-in even in principle — it is cost management plus a membership benefit. Worth stating openly, because it is what
keeps the tiering compatible with SecID's neutrality and openness claims.

**Consistent with principle 3, not a stretch of it.** *Helpful over correct* requires that a caller is never left
stuck — not that every query is served from CSA's infrastructure. A gated response that names the credential needed
and how to obtain it (ADR-027 §9) leaves the caller with a path, and so does "download the index and run it
yourself," because the corpus is CC0 and syncable. The capability is relocated, not withheld.

**An agent with sufficient privilege can stand up its own instance**, so the local fallback is immediate for agents
too, not only for humans — provided we make it trivial. That is a packaging problem, not a principles problem: see
*Distribution formats for the resolver* below. The gated response should carry the runnable instruction, not just
the suggestion.

**Precomputed facets remain worth doing** — common search dimensions like country, type, subtype and jurisdiction
served free means the queries agents make most often never reach the gate at all. Choose them from observed
behaviour; the demand-miss digest (SecID-Service `scripts/export-misses.ts`) is the obvious input.

Two documented pieces of reasoning still need rewriting, because they assume unscoped cross-source search is
universally available:

- **The pattern-breadth gate's justification.** CLAUDE.md argues a catch-all is dangerous because *"cross-source search
  walks every namespace, so a single catch-all degrades every query in the system."* Once search is tiered, that
  argument holds only for callers who have search — but **the gate is still needed**, for a narrower reason: a
  namespace patterned `^.+$` will affirm *any* identifier presented to it directly, so
  `secid:control/ibm.com/anything` resolves to a fabricated answer. Blast radius shrinks; the defect does not.
- **`open_pattern`.** The JSON Schema defines it as "resolvers exclude such nodes from unscoped cross-source search."
  Its natural extended meaning is **exclusion from the master index** as well — an unbounded space cannot be
  enumerated, so it cannot be indexed.

**Open questions for the local tier.** Vector search needs embeddings, and embeddings are model-dependent derived
data. Does CSA generate and ship them (large, and pinned to whatever model produced them — the reproducibility
question from ADR-012 again), or does each local resolver generate its own (compute at the consumer's end, but no
model lock-in)? And is the shipped master index simply a SQLite file, which would make it a single artifact servable
from R2 and searchable with FTS5 out of the box?

Also revisit: [API-RESPONSE-FORMAT.md](../reference/API-RESPONSE-FORMAT.md) documents cross-source search as a
response mode available to all callers.

### Distribution formats for the resolver

Local-first only works if standing up a local instance is trivial. Every tier of the search design assumes a consumer
— human or agent — can go from "I need better search" to a running resolver without a project. That makes packaging
load-bearing rather than a convenience, and it means a gated response should carry a **runnable instruction**, not a
suggestion.

Formats to provide, roughly by who needs them:

| Format | For |
|---|---|
| **Docker image**, multi-arch (amd64 + arm64) | The universal "just run it" answer; what an agent reaches for first |
| **Local MCP server** — stdio, plus an MCPB bundle | The AI-first case. If the primary consumer is agents, a locally runnable MCP server *is* the distribution format |
| **Terraform module for Cloudflare** | Replicates CSA's own production topology; the reference deployment |
| **Single static binary** | No runtime dependencies; simplest thing to fetch and execute in a constrained environment |
| **Helm chart** | Enterprises already running Kubernetes |
| **docker-compose** | Resolver plus data volume plus index, as one unit |
| Terraform / Pulumi for AWS, Azure, GCP | Organizations standardised elsewhere |
| Homebrew, and OS packages | A CLI, for humans |

**Ship the supply-chain metadata we catalogue.** SecID registers Sigstore, SLSA, in-toto, CycloneDX and SPDX in its
own corpus. Distributing unsigned containers with no SBOM would be a poor look, and fixing it is cheap: sign images
with cosign, publish an SBOM per artifact, and reference our own releases by SecID. Dogfooding here is both
credibility and a working example of the corpus in use.

**Air-gapped installation deserves first-class treatment.** SecID's regulation and control coverage implies a
government, defence and critical-infrastructure audience, and those consumers frequently cannot reach the internet
from the environment where they need answers. A single tarball — image, data, index, checksums — that installs with
no network turns local-first from a cost measure into a genuine capability nobody else offers. It is also the extreme
case that validates the whole design: if the corpus cannot be handed over on a disk, it is not really portable.

**Open questions.** Which artifacts carry the data versus fetch it on first run (an image with the corpus baked in is
large but works offline immediately). Whether the master index ships as SQLite inside the image or alongside it.
Whether image builds should be reproducible in the ADR-012 sense — likely yes, for the same continuity reason. And
what the smallest useful deployment is, since "run the whole thing" and "run enough to resolve my jurisdiction"
are different products.

### Private types and subtypes in self-hosted data

Once organisations run their own resolvers over their own private corpora (3.0), they will need vocabulary SecID does
not have — a bank with internal policy classes, a vendor with product-line categories, a research group with
experiment kinds. The central vocabulary is deliberately closed; a private deployment is deliberately not. Both are
right, and nothing today reconciles them.

**What actually blocks it, precisely:**

| Layer | State |
|---|---|
| Client SDKs | **No blocker.** They do not validate types and pass values through |
| Registry JSON Schema | `type` is a hard `enum` of the ten |
| `scripts/validate-subtypes.py` | Fails any subtype not declared in SecID-Service's `type-registry.ts` |
| Parser / resolver | Rejects unknown types outright |

So the SDKs are already permissive and the gates are all on the authoring and resolving side — which is the easier
problem, since a private deployment controls both.

**Naming is the part to get right, and there is a clear precedent to avoid.** A flat private prefix (`x-`) is the
obvious move and it is the one the industry regretted: RFC 6648 deprecated `X-` precisely because private extensions
escape their origin, get adopted publicly, and then the ugly provisional name is permanent. IANA's media-type tree
solved it better with owner-qualified subtrees (`vnd.`, `prs.`).

SecID already has the right mechanism and uses it everywhere else: **DNS qualification.** Namespaces are domains
because ownership is verifiable and collisions are impossible. Extending that to vocabulary is consistent and
self-documenting — a private subtype named `bank.example.com/internal-policy` can never collide with an official
value, and its origin is legible to anyone who encounters it after it leaks. Because it will leak; the design should
assume a privately-minted SecID gets pasted into an email, a ticket, or a model prompt and read somewhere else
entirely.

**Likely asymmetry: subtypes yes, types no.** A subtype is a data field, so a private one costs a validation hook. A
type is in the grammar and hardcoded across five repositories, and the parser rejects unknown values — so private
types are a much larger change for a much rarer need. Worth testing whether owner-qualified subtypes plus the
`reference` catch-all covers the real use cases before contemplating private types at all.

**Open questions.** Whether `validate-subtypes.py` grows a config hook for locally-declared vocabulary, or private
deployments simply skip it. How a private value behaves when a public resolver encounters it — resolve as unknown
with guidance, or refuse, and what principle 3 requires there. Whether a private vocabulary can be *published*, so a
consortium can share one without it becoming global. And what the promotion path looks like when a private value
proves broadly useful: the four-criteria gate should apply, with real-world usage as the evidence for criterion 4 —
which would make private extension a **feeder** for the official vocabulary rather than a fork of it.

### Vocabulary survey — what do the schemas and ontologies actually enumerate?

STIX defines 18 domain objects and 2 relationship objects. Mapping them against SecID's types was
unexpectedly productive: it confirmed that ATT&CK groups/software/mitigations are already reachable
(`ttp/mitre.org/attack#G0007`, `#S0154`, `#M1036`), showed that STIX's two *relationship* objects land
exactly on SecID's Relationship and Data layers, and left only three objects with no home —
**Indicator** (a detection pattern), **Malware Analysis**, and **Opinion** (both recorded findings).

Do that survey properly, across every vocabulary of comparable weight. Two reasons it is worth the effort:

1. **It is the empirical basis for the v2 type decisions.** The "when to split" gate's fourth criterion is
   *volume justifies it*. Counting how many independent vocabularies define an object kind SecID cannot
   reach is far better evidence than intuition — and STIX already found the executable and evidential gaps
   from a direction we had reached independently.
2. **These vocabularies should themselves be in SecID.** Each object-type name is an enumerable, closed,
   citable set: `secid:reference/oasis-open.org/stix@2.1#attack-pattern`. `oasis-open.org` registers `stix`
   today with no children. Adding them is purely additive and needs no new vocabulary.

**Candidates**, grouped roughly. Not exhaustive — extending the list is part of the task:

| Domain | Vocabularies |
|---|---|
| Threat intel | STIX 2.1 (SDO/SRO/SCO), MISP object templates + taxonomies + galaxies, MAEC, OpenCTI data model, UCO/CASE, IODEF (RFC 7970), VERIS, CACAO, OpenC2 |
| Detection & telemetry | OCSF event classes, Elastic Common Schema, OSSEM, Sigma logsource taxonomy, MITRE CAR, D3FEND |
| Vulnerability | CVE JSON 5.x, OSV schema, CSAF + VEX profiles, OpenVEX, SARIF, CVSS/EPSS/SSVC, KEV schema, CWE view & category structure |
| Controls & assessment | OSCAL model set (catalog, profile, SSP, assessment-plan, assessment-results, POA&M), SCAP suite (XCCDF, OVAL, CCE, OCIL, ARF), CCM/AICM structure |
| Supply chain | SPDX elements, CycloneDX component types, in-toto attestation predicates, SLSA, OmniBOR/gitoid |
| Identity & crypto | PKIX/X.509 OID arcs, WebAuthn, SCIM, OpenID/OAuth registries, IANA protocol registries |
| AI | ATLAS, NIST AI RMF, Model Card / System Card schemas, MLCommons taxonomy, OWASP LLM Top 10 |

**Per vocabulary, capture:**

- The object/class/element types it defines, and whether that set is closed and enumerable
- What identifier each carries (UUID, numeric, structured string, name) and whether it is stable across producers
- Which SecID type each maps to — and where the publisher's *packaging* overrides the object's ontology
  (ATT&CK is the precedent: a group is really an organization, but it lives under `ttp` because ATT&CK
  ships it inside a TTP framework)
- What has no home, which is the actual finding

**Output:** a coverage map plus registry entries adding object-type subpaths to each vocabulary already
registered. Expect the map to settle the open type questions — the executable type (Sigma/Semgrep/Nuclei
/Atomic Red Team, and STIX Indicator) and the evidential one (certifications, malware analyses, opinions).

**Watch for:** vocabularies whose object types are deliberately *not* SecID material — STIX Observed Data,
Note, and Grouping are telemetry, annotation, and data-structuring rather than knowledge. Cataloguing what
is out of scope is as useful as cataloguing what is in.

### v2 — data lifecycle and publishing (open question)

v2 adds the data itself, not just pointers to it. The repo split is settled:
**the data repo holds all the data, including its acquisition metadata; the SecID
registry keeps holding exactly what it holds today** and refers out to the data
repo. Nothing new goes into a registry entry to support this.

What is deliberately *not* settled is the lifecycle: how data is versioned,
refreshed, superseded, archived, and published once it lives in the data repo.
Related threads, all unresolved:

- **Volatility is multi-dimensional.** Additions, updates, and removals happen at
  different rates for the same source. GDPR is near-frozen; CVE grows constantly.
  AICM 1.1.0 is the cautionary case — moderate *content* churn but high
  *identifier* churn (54 IDs designate a different control than in 1.0.3), so
  ID stability and content stability are separate axes.
- **Not every source needs stored data.** Where the publisher already hosts
  version-tagged authoritative data (CVE, ATT&CK STIX), pointing upstream is a
  complete answer, not a gap. The dataset repo already models this as
  `desired_end_state.reason: upstream-only`.
- **Reproducibility vs. AI extraction.** The goal is that a third party can run
  our extractor and get the same structured output. Deterministic pipelines can
  promise that; LLM extractors cannot. Unresolved whether AI is used to *build*
  deterministic extractors (reproducible) or to *do* the extraction (attestable
  but not reproducible).
- **Notes beyond SecID's scope.** Access constraints (geo-restricted sites needing
  an in-country VPN, SPAs needing a real browser) and semantic warnings (the AICM
  ID-reuse trap) are useful but sit outside "labeling and finding." Where they
  live and how they surface is open.
- **Caching for self-hosted resolvers.** Local servers need a cache layer for
  outage tolerance and speed; TTL policy likely derives from the volatility
  profile above.

Answer empirically — build v2 and see what the data demands, rather than
specifying the lifecycle up front.

## Deferred

Items intentionally not scheduled. Promote to an issue if/when a forcing function appears.

- **Resolver and Regex Test Fixture Strategy** — fixture extraction script, negative test fixtures, regex compile checks, overlap detection, deterministic ordering tests. Deferred until CI gates need this level of rigor.
- **Resolution Instructions for Non-Deterministic Systems** — search-based resolution for systems without stable URLs.
- **MCP Interaction Logging** — log every MCP interaction to KV with TTL for usage analytics.
- **Capability Freshness Monitoring** — monitor cloud provider release notes for new security features.
- **llms.txt for AI Discoverability** — implement llms.txt standard on the website.
- **Automated processing of the feedback backlog** — two inputs. (1) Passive demand: queries naming a valid but unregistered domain are written to Workers Analytics Engine as fixed-shape events (type, namespace, channel, status; no caller free text). `scripts/export-misses.ts` in SecID-Service turns a window into a digest of gaps; retention is 3 months, so the export must run regularly (weekly suggested). Typos/invalid domains are deliberately not recorded. (2) AI-submitted feedback via `submit_feedback`, stored in `secid_FEEDBACK` KV with caller text in an `untrusted` envelope. Legacy `miss:*` KV keys from before the switch remain and can be exported then deleted. Longer term: scheduled jobs read the backlog and process it with AI — rank demand, auto-research the most-requested missing sources, and draft registry entries / PRs for human review. Feedback intake is **MCP-only by design** (AI/MCP clients, not web forms), so the backlog is an AI-to-AI loop end to end.

## Version aliases (from ADR-015, 2026-07-31)

See [DECISIONS.md ADR-015](../../DECISIONS.md) for the decision and its rejected alternatives.
None of these has a current requirement; none should be built speculatively.

- [ ] **Alias chains.** One hop only. Revisit only on a concrete need.
- [ ] **One label on multiple versions.** Currently a hard validation error. If a need appears, the natural shape is resolving to all matching versions with disambiguation — which `unversioned_behavior: "all_with_guidance"` already does.
- [ ] **Tracking aliases** (`v1` → latest `1.y.z`). A source-level `version_tracks` field, *not* an `aliases[]` entry — nesting fixes the target, so a moving pointer cannot live there. A track collapses into a fixed alias once its major line closes (`CCM v3` → `3.0.1`). Deliberately unbuilt: moving pointers are the hazard ADR-015 addresses; Maven removed `LATEST` and Debian warns against `stable` for the same reason. **Two manual exceptions exist:** AICM `1.1` / `v1.1` point at `1.1.1`, the newest 1.1.x, because CSA's own csa-mcp server resolves the series label that way (ADR-015 amendment, 2026-09-25); CCM `4.1` / `v4.1` point at `4.1.1` (ADR-015 second amendment, 2026-10-22), repeating the exception by Kurt's decision even though csa-mcp still labels its 4.1.0 data "4.1". Both are ordinary `aliases[]` entries that have to be moved by hand when CSA ships a newer patch. The first amendment said a second case should build `version_tracks` instead; that is still the intended fix.
- [x] **CCM version tree nodes** (ADR-015 second amendment, 2026-10-22). Added without waiting for R1, by Kurt's decision once CCM 4.1.1 made `4.1` name two releases: CCM now accepts the same interim behaviour as AICM, so `ccm#IAM-12` (no version, with a subpath) returns source-level data demanding a version instead of a control. R1 — answering an unversioned subpath query with every version plus guidance — is still open and now covers CCM too. So does bare-ID cross-source search: `secid:control/cloudsecurityalliance.org/IAM-01` no longer finds `ccm` (or `aicm`), because the search does not descend into version nodes. `4.1.0` and `4.1.1` are both versions (not `4.1.0` as an alias of `4.1`, as first planned), with `4.1` / `v4.1` aliasing `4.1.1`. CCM `4.0.13` is still not a version: it is the internal patch stamp on the artifact CSA publishes as v4.0, registered as a fixed alias of `4.0`.
- [ ] **Decide the CCM v3 alias.** The v3 line is closed, so `3` or `v3` could safely alias `3.0.1` — but `3.0` was itself a real release that `3.0.1` supersedes, so which string may alias needs a judgment call.
- [ ] **`@*` version wildcard.** Unnecessary for now: omitting the version returns all versions, and `describe` returns the list. Extending frozen grammar needs its own ADR.
- [ ] **`missing-version` feedback category** in `submit_feedback` (its enum is `missing-namespace | correction | suggestion`; a missing version is none of those).
- [ ] **A human feedback channel** distinct from URLs embedded in machine responses.
- [ ] **Per-item "this ID changed meaning" metadata**, for when SecID hosts AICM content rather than only describing how to fetch it. Precision matters: 188 of the 242 shared IDs did *not* change meaning, so a blanket per-ID warning would be crying wolf. Gated on CSA legal confirmation (`DATA-HOSTING-RULES.md` line 79) and on Rule 0's license matrix gaining a row for the CC BY-**NC** non-commercial clause, which it currently lacks.
- [ ] **AICM 1.0.3 has no dedicated version-specific artifact page** (`.../artifacts/ai-controls-matrix-v1-0-3` 404s). CSA does maintain a separate v1 artifact record (`.../artifacts/ai-controls-matrix`, "AI Controls Matrix v1", covering the 1.0.x line) distinct from the v1.1 record, plus version-specific companion artifacts under the `aicmv1-0-3-*` slug convention — see the registry note. The persistence risk in DATA-HOSTING-RULES Rule 1 is reduced but not eliminated: the 1.0.3 workbook itself has no confirmed version-specific page of its own.
- [ ] **Resolve the 208 `versions_available: []` entries** to `null` or real data. An empty array is neither "researched, found nothing" (`null`) nor "not researched" (absent) — most likely a YAML→JSON conversion artifact.
- [ ] **Audit the 139 single-version sources** before giving any of them version tree nodes. Where the single entry means "current only, history not enumerated", the history is incomplete.
- [ ] **Stale-format doc cleanup** (separate PR): `REGISTRY-FORMAT.md` still says "Current Format: YAML + Markdown", "will migrate to JSON", and "Seven pilot `.json` files already exist"; `REGISTRY-JSON-FORMAT.md` calls JSON the "target" format; `CLAUDE.md` calls `.md` authoritative. Reality: 2,130 JSON files at 100% coverage, deployed to KV.
- [ ] **Status vocabulary drift** (separate PR): `PRINCIPLES.md` and `VERSIONING.md` use `exact_match`/`corrected_match`/`no_match_but_related`; `API-RESPONSE-FORMAT.md` and the live API use `found`/`corrected`/`related`/`not_found`.
- [ ] **CVSS alias `note` calls `"2"` a legacy-data form.** FIRST does not publish `"2"` as an official label — it comes from NVD-style `cvssMetricV2` data. Editorial, schema-permitted, but unsourced.
- [ ] **CCM `4.1` (`2024-01-01`) and `4.0` (`2021-06-01`) release dates look approximated** — both first-of-month, and upstream records no `published` date for either. Nothing contradicts them, so they were left rather than guessed at. Worth establishing properly.
- [ ] **`registry/control.md` and `registry/regulation.md` use example control IDs `INP-01` and `GOV-01`**, which are not valid AICM domain codes (17 CCM domains plus MDS; the nearest real code is `GRC`). Pre-existing.
- [ ] **AICM `1.1.1` has no asserted release date and no distinct artifact URL.** CSA's v1.1 artifact page still reads "Released: 06/22/2026" (1.1.0's date) without naming a patch level, and the anonymous download URL now redirects to that page rather than serving the ZIP, so the patch level in the current bundle could not be confirmed directly. The 1.1.1 record rests on CSA's csa-mcp dataset. Revisit when CSA publishes a changelog or a 1.1.1-specific page.
- [ ] **AICM `1.0.3` and AI-CAIQ `1.0.2` release dates are unasserted** because upstream sources conflict; CCM `3.0.1`'s likewise (upstream encodes 2014-09-16, CSA's announcement says July 2014).

## Done (v1.0)

See git history and merged PRs for the full list. Selected highlights:

- SecID-Server-API repo scaffolded (self-hosted Python/TypeScript resolver)
- Participation Model proposal ([docs/proposals/PARTICIPATION-MODEL.md](../proposals/PARTICIPATION-MODEL.md))
- Disclosure structured CNA fields populated across 486 entries ([docs/proposals/DISCLOSURE-TYPE-FIELDS.md](../proposals/DISCLOSURE-TYPE-FIELDS.md))
- JSON Schema for registry validation (`schemas/registry-namespace.schema.json`)
- OpenAPI spec for REST API (`schemas/openapi.yaml`)
- Capability type (9th → 10th type), 54 namespaces, 428 capabilities
- Disclosure type with 486 namespaces / 502 CVE Program partners
- URL normalization (data.source → urls[] arrays)
- Four slide decks published to `slides/` with CSA Marp theme
- MCP server enhancements (CNA workflow, feedback resource, capability descriptions)
- Standalone SecID Claude Code plugin (`/plugin install secid@csa-plugins-official`)
- CI/CD for slide generation (pre-commit hook auto-rebuilds HTML)
