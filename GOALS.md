# Goals

What SecID is trying to achieve and how we'll know if it worked.

## Vision / North Star

SecID is the universal address book for security knowledge. Every meaningful artifact in the security ecosystem — a CVE, a CWE weakness, an ATT&CK technique, a NIST control, a regulation, a vendor advisory — has a single canonical reference that humans can read, AI agents can parse, and resolvers can convert to authoritative URLs. The fragmentation of security knowledge across dozens of databases, identifier formats, and APIs becomes navigable rather than blocking. The grammar is stable, the registry aims to cover everything (see [Scope](#scope-everything)), and federation lets organizations contribute their own data without a central gatekeeper.

Every identifier is public. The registry says what each source is and how its identifiers are shaped, and [SecID-Links](https://github.com/CloudSecurityAlliance/SecID-Links) lists every identifier each provider has issued, with its link or the rule that builds it (its format is set; the first lists are being prepared). SecID also gathers and structures the content behind the identifiers. That content is available only internally for now; we are looking at how to provide it more publicly. With SecID 3.0, what is public (the registry and SecID-Links) becomes something anyone can sync and run themselves — for privacy, for speed, or to layer their own private data alongside the public record.

## Scope: everything

**SecID's goal is to label and point to all security knowledge, and all knowledge in the security-adjacent fields:
every publisher, worldwide, in any language, current and historical.** An expired certificate, a withdrawn standard
or an abandoned catalogue is still worth finding, so nothing leaves scope by ageing.

The fields — security, privacy, AI risk and governance, and the adjacent fields from compliance and assurance to
post-quantum migration — and the test for any single case are in
[CLASSIFY.md, Step 0](docs/guides/CLASSIFY.md#step-0-is-it-in-scope). The kinds of artifact SecID sets out to cover:

| Family | Kinds |
|---|---|
| Law and policy | Laws, regulations, directives, executive orders, government policy and guidance, regulator decisions |
| Standards and controls | International and national standards, frameworks, benchmarks and baselines, every vendor's set of controls, cloud provider policies and rules, assessment questionnaires |
| Threats | Tactics, techniques and procedures, threat actors, malware families, campaigns, detection-rule sets |
| Vulnerabilities | CVE and other advisories, weaknesses, exploited-vulnerability lists, disclosure programs |
| Products and assurance | Security certifications of products and services (cryptographic modules, Common Criteria, cloud authorizations, attestations), product security features, vendors and products |
| People and skills | Training courses, professional certifications, skills frameworks, curricula |
| Methods | Scoring, risk and threat-modelling methods, AI evaluations and benchmarks |
| Incidents | Incident reports, breach notifications, AI incidents |
| Research and reference | Papers, books, specifications, RFCs, glossaries, datasets |

Three questions stay separate, so that none of them narrows the others:

- **In scope?** Would a security or security-adjacent practitioner get value from finding it? Default to yes.
- **Registerable?** Is there an issuer, and can its identifiers be listed or matched by a discriminating pattern?
  Something can be in scope and not yet registerable; it waits for its identifier space, not for a scope decision.
- **Held?** Whether SecID gathers the content is decided per source, and never limits what SecID points to.

## Near-term goals (now → 2026-Q3)

- **~~Repair the live deploy chain.~~ Done.** Registry contributions reach production again: a push to `main` touching `registry/**/*.json` dispatches to SecID-Service and syncs KV in ~1m20s. Verified end-to-end 2026-08-21. Historical context in [FRICTION-001](../SecID-Service/FRICTION/FRICTION-001.md) and [WAITING-FOR-001](../SecID-Service/WAITING-FOR/WAITING-FOR-001.md).
- **Land the 14 new CSAF advisory entries + format metadata fields** to the live resolver — unblocked now the deploy chain is repaired.
- **Complete client SDK reference implementations** in the priority languages (Python, npm/TypeScript, Go) and verify the AI-generation instructions produce working clients in Rust, Java, C#.
- **Verify type-list consistency** across all four repos (SecID, SecID-Service, SecID-Server-API, SecID-Client-SDK) on every type addition. `scripts/validate-type-list.py` enforces in-repo consistency in `Registry CI`; cross-repo coordination is documented in [AGENTS.md](AGENTS.md).
- **Ship Course 1 (Introduction)** training materials in a deliverable form (self-paced or instructor-led pilot).

## Medium-term goals (2026-Q4 → 2027-Q1)

- **First production users beyond CSA.** Identify two or three external organizations actively using SecID in their tooling (vendor advisories, internal mappings, AI agents) and capture their feedback in concrete registry/spec issues.
- **Federation ready in practice.** At least one external organization runs a public SecID resolver registered in our namespace entries. The protocol works end-to-end, not just in design docs.
- **Self-service namespace contribution model live.** Organizations prove ownership of their namespace and gain CODEOWNERS-scoped write access — see [PARTICIPATION-MODEL.md](docs/proposals/PARTICIPATION-MODEL.md).
- **Compliance test suite operational.** A canonical test suite that any resolver implementation can run to claim conformance. Catches drift between SecID-Service (Cloudflare) and SecID-Server-API (Python/TypeScript) before it ships.
- **Relationship Data Layer V1 design locked.** Format, query API, federation model, vocabulary scope — published as a proposal with at least one prototype demonstrating CCM↔NIST 800-53 mappings.
- **Enrichment Data Layer V1 design locked.** Hyperscaler remediation mapping (AWS/Azure/GCP fix actions) is the first concrete enrichment shipped.

## SecID 2.0 goals — content and the tools that produce it

Three versions, three questions: **1.0** asks *where is it* (shipped), **2.0** asks *what is it*, **3.0** asks
*can I run it myself*. Outcomes only below; the lifecycle and publishing model are deliberately unsettled
(see [docs/project/TODO.md](docs/project/TODO.md)) and will be answered by building.

- **Every source is easy for an AI to find and consume, reliable, and kept in every version.** Where an upstream
  already provides that (clean data on GitHub, whose history keeps every version), SecID points at it. Where it
  doesn't, SecID hosts structured Markdown or JSON, never raw downloads (DATA-HOSTING-RULES.md, Purpose; Kurt,
  2026-12-13).
- **Every identifier is public.** [SecID-Links](https://github.com/CloudSecurityAlliance/SecID-Links) lists every
  identifier each provider has issued, each with its link or the rule that builds it; sources too large or fast-changing
  to list (CVE, GHSA, OSV) are covered by rules. An identifier stays listed after its provider withdraws it.
- **The content behind each identifier is gathered and structured,** addressable at the subpath level — an article, a
  control, a term — rather than a URL to a PDF. That content is available only internally for now; we are looking at
  how to provide it more publicly.
- **What we cannot serve, we explain.** Licensed and restricted material carries metadata, acquisition instructions,
  and an access or purchase route. A source we may not redistribute is a documented state, never a silent gap.
- **Acquisition is recorded knowledge.** Whether a source needs a browser, an account, or in-country access; how fast
  it changes and in what way; whether its identifiers are stable across versions. Today this lives in people's heads.
- **We build tools that build extractors.** The deliverable is a toolchain, not a pile of one-off scripts. Most sources
  are extracted once and never again, so what compounds is the tooling that makes the next source cheap.
- **Extraction is verifiable.** A contributor submits an extractor with their data and we can confirm the two agree.
  Identifiers, structure, and normative text must match exactly; formatting need not. Where AI is in the path,
  extractions are attested against invariants rather than reproduced, and labelled as such.
- **CSA's own data consolidates.** The one-off dataset repositories migrate into the SecID data repositories or get an
  explicit disposition, so there is one way to find CSA security data rather than a dozen.
- **Coverage is global and its gaps are visible.** Measured per jurisdiction — which countries have their cyber
  authority, data protection authority, financial regulator, and CERT registered — so absence is a stated result.

### What 2.0 creates

See [DATA-HOSTING-RULES.md §3](docs/reference/DATA-HOSTING-RULES.md#3-canonical-list-of-separate-secid-data--repositories) for the complete inventory of all 28 `SecID-Data-*` repositories and their tracking issues (`#238`–`#272`):

| Repository Group | Purpose |
|---|---|
| **Anchor Authorities (`SecID-Data-disa.mil` [live], `SecID-Data-cloudsecurityalliance.org`, `SecID-Data-nist.gov`, `SecID-Data-fedramp.gov`, `SecID-Data-cisa.gov`, `SecID-Data-mitre.org`, `SecID-Data-owasp.org`)** | Dedicated repositories for major standards and US federal operational authorities (`>50–100 MB` or high-demand anchors), including rolled-in sibling domains (`cve.org` → `mitre.org`, `cyclonedx.org`+`owaspai.org` → `owasp.org`). |
| **Major Jurisdictions (`SecID-Data-europa.eu`, `SecID-Data-gov`, `SecID-Data-ca`, `SecID-Data-jp`, `SecID-Data-uk`, `SecID-Data-de`, `SecID-Data-au`, `SecID-Data-sg`, `SecID-Data-in`, `SecID-Data-cn`)** | One repository per major national/supranational jurisdiction containing all of its statutes, regulations, national cyber controls, and sector guidelines (`tags.sector`), so practitioners can clone 100% of their jurisdiction. |
| **Shared Repository (`SecID-Data`)** | General shared repository for `<50 MB` open global standards (OpenSSF/SPDX/OpenVEX/SLSA/CNCF, IETF/RFCs, FIRST, OASIS), format schemas (`#203`), cross-domain glossaries (`#62`), vendor capability baselines, and smaller country jurisdictions until they cross the ~50–100 MB promotion threshold. |
| **Defensive Upstream Mirror Forks (`SecID-Data-cvelistV5`, `SecID-Data-advisory-database`, `SecID-Data-vulnrichment`, `SecID-Data-attack-stix-data`, `SecID-Data-cve-schema`, `SecID-Data-osv-schema`, `SecID-Data-CSAF`, `SecID-Data-vulndb`, `SecID-Data-rustsec-advisory-db`, `SecID-Data-pypa-advisory-database`)** | **Dropped (DECISIONS.md, 2026-12-11 decision 3).** Upstreams reliably on GitHub are pointed at, not forked. |

Public structured text (`.json`, `.md`, `.csv`, `.yaml`) is served directly from GitHub via `raw.githubusercontent.com` at zero egress cost (Cloudflare R2 serving is shelved per the 2026-11-06 decision in [DECISIONS.md](DECISIONS.md)).

**Update (2026-12-17):** every `SecID-Data-*` repository is now private; access will be granted later through a separate system, so the public `raw.githubusercontent.com` serving described here is not in effect. What is public is the index of identifiers and their links, in [SecID-Links](https://github.com/CloudSecurityAlliance/SecID-Links) (#584).

## SecID 3.0 goals — run it yourself

Everything in 2.0 assumes a hosted resolver. 3.0 removes that assumption. What anyone can sync today is what is public: the registry and SecID-Links.

- **Sync what you need, not everything.** Clone the regions you care about plus the global bodies. Nobody should have
  to sync the world to work in their own jurisdiction.
- **Stay current without effort.** An update mechanism that is incremental, integrity-checked, and version-pinnable.
- **Comprehensive local search.** Full text over content, semantic and vector search, cross-document ranking — over the
  corpus you hold. The hosted service stays deliberately basic; this is what running your own buys you.
- **Survive outages and latency.** A caching layer, so a local resolver is fast and keeps working when upstream does not.
- **Layer your own data on top.** Private, internal, or purchased content resolving alongside public content.
- **Serve what CSA cannot publish.** Restricted material — ISO standards and similar — in identically-named private
  repositories under `CloudSecurityAlliance-Internal`, served by an internal resolver that is the same software pointed
  at different repositories, not a second system.
- **Keep the demand signal without the surveillance.** Local resolvers optionally report *misses only* — searched for,
  not found — which is what drives registry growth and reveals nothing about what an organization holds.

## Long-term goals (2027+)

- **SecID is the default cross-reference format** in security tooling, the same way PURL became default for software identification. New databases launch with SecID-compatible identifiers from day one.
- **Relationship + Enrichment layers in production** with real consumers — the CNA initiative is filing CSA-issued CVEs that reference SecIDs in their advisories; CSA mapping work is published as relationship data rather than spreadsheets; Risk Rubric labels its findings with SecIDs.
- **Multi-organization federation at scale** — MITRE, NIST, hyperscalers, and security vendors run their own resolvers; SecID becomes a coordinated identifier layer rather than a CSA-hosted service.
- **Tooling ecosystem** — IDE plugins, CLI tools, AI agents, security analytics platforms all natively understand SecID syntax.

## Success criteria

Concrete, observable signals that the project worked:

| Signal | Measure |
|---|---|
| Live resolver uptime | ≥99.5% over rolling 90 days |
| Registry coverage | 1,000+ by 2027-Q2 — met well ahead of schedule; current totals live in the [AGENTS.md](AGENTS.md) counts table, not here. The measure that still bites is the second half: <5% of common security identifiers in active use with no SecID resolver |
| External adoption | 5+ external organizations actively using SecID in production tooling, identifiable in commits, issues, or public forums |
| AI-agent integration | SecID MCP server is one of the top 50 most-used remote MCP servers (per Anthropic / Cloudflare directories) |
| Federation | 3+ organizations run public SecID resolvers registered in CSA's namespace entries |
| Compliance test suite | Used by at least one non-CSA resolver implementation |
| Stable spec | Zero breaking changes to the v1.0 grammar after 2027-Q1 |
| Relationship + Enrichment layers | First production consumer outside CSA itself |
| Identifiers public | Every source that can be listed has its identifiers in SecID-Links; every other source has a rule |
| Content gathered, not just linked | Every document-bearing source has its content gathered and structured, or a stated reason why not |
| Jurisdictional coverage | Every country with a national cyber authority has it registered; Africa, Latin America, and the Middle East no longer under-represented |
| Verified extraction | Contributed extractions pass conformance automatically; every stored extraction is labelled `reproduced` or `attested` |
| Dataset consolidation | The one-off dataset repositories are retired or have a documented disposition |
| Extractor toolchain | A new source can be taken from discovery to verified structured content without writing bespoke tooling |
| Local resolvers in use (3.0) | Organizations run their own synced resolver in production, including at least one that never queries the hosted service |
| Private tier live (3.0) | CSA serves its restricted corpus internally using the same software as the public resolver |

Goals expressed as outcomes, not procedures. An AI agent or contributor with the *intent* can adapt to changing conditions; one with only a checklist cannot.

## Stakeholder mapping

Following the CINO project goals template, organized by who benefits and what they care about.

### CSA goals

- **Foundational infrastructure for the CNA initiative.** SecID is the meta-identifier layer that makes the CSA CNA's work composable with the rest of the ecosystem (CWE, ATT&CK, vendor advisories).
- **Brand and market position.** Owning the universal-resolver layer for security knowledge is a durable position no other organization is competing for. Mirrors PURL's role for software but for security.
- **Synergy across CSA programs.** CCM/AICM, AICM-CAIQ, STAR, the CNA, Risk Rubric, training content — all benefit from referenceable, machine-readable identifiers.

### Community goals

- **Lower the cost of cross-referencing.** Researchers, vendors, and analysts spend less time writing prose to describe "this CVE in Red Hat's tracker as fixed by RHSA-XXXX" and more time doing analysis.
- **AI tooling that actually works.** Agents can navigate security knowledge with precise handles instead of guessing from natural language descriptions.
- **No new authority.** SecID doesn't try to replace MITRE, NIST, or anyone else. The community keeps its existing authorities; SecID just makes them interoperable.

### Partner goals

- **MITRE.** SecID gives a clean way to reference MITRE programs (CVE, CWE, ATT&CK, CAPEC) alongside other authorities without redefining MITRE's identifiers.
- **NIST.** Same — SecID references NIST CSF, 800-53, AI RMF using NIST's own naming.
- **Hyperscalers (AWS/Azure/GCP).** The Enrichment Layer's hyperscaler remediation mapping turns vendor-specific fix actions into machine-readable resolutions of generic SecIDs.
- **Vendors with security advisories.** Self-service namespace contribution lets vendors maintain their own SecID entries.

### Shared goals

- **Stability of v1.0.** Anyone investing in SecID tooling needs confidence the grammar won't change. The spec is frozen for v1.0.
- **Federation-ready protocol.** No single organization, including CSA, has to be the single source of truth at scale.
- **Open licensing.** CC0 on the spec, registry, SecID-Links, and reference implementations means no licensing friction for any consumer.
