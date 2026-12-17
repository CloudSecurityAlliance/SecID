# Goals

What SecID is trying to achieve and how we'll know if it worked. These are outcomes, not procedures: an AI agent or
contributor with the *intent* can adapt to changing conditions; one with only a checklist cannot. What happens in
what order is in [ROADMAP.md](ROADMAP.md); when and why each goal was set is in [DECISIONS.md](DECISIONS.md).

## The goal

**List and link everything security-related, and make it easy for AI to use.**

Every meaningful artifact in security — a CVE, a CWE weakness, an ATT&CK technique, a NIST control, a regulation, a
vendor's controls, a product certification, a training course — gets a single reference that humans can read, AI
agents can parse, and resolvers can turn into the place it lives. The fragmentation of security knowledge across
thousands of publishers, identifier formats and websites becomes navigable rather than blocking.

SecID works toward that in four levels. Each builds on the one before, and each is worth having on its own.

| Level | Goal | Public or internal |
|---|---|---|
| **1** | **Link everything** | Public |
| **2** | **Rules and guidance for getting a copy** | Public |
| **3** | **Rules and guidance for processing it** | Public |
| **4** | **Processed copies of everything, as far as possible** | Internal for now |

Alongside all four, SecID keeps **expanding what it knows about scope**.

## Level 1: Link everything

Every source and every identifier, listed and linked.

- **Every source is registered.** The [registry](registry/) says what each source is, who issues it, how its
  identifiers are shaped, and how to resolve them.
- **Every identifier is listed.** [SecID-Links](https://github.com/CloudSecurityAlliance/SecID-Links) lists every
  identifier each provider has issued, each with its link or the rule that builds it. Sources too large or
  fast-changing to list (CVE, GHSA, OSV) are covered by rules. An identifier stays listed after its provider withdraws
  it.
- **Easy for AI to use.** One grammar for everything, resolvable through the MCP server and the REST API, with an
  honest answer when something is not found: a corrected match, related results, or guidance, never a bare error.
- **Coverage is global and its gaps are visible.** Measured per jurisdiction — which countries have their cyber
  authority, data protection authority, financial regulator and CERT registered — so absence is a stated result.

## Level 2: Rules and guidance for getting a copy

For each source, the knowledge needed to download it: where it is published, in which formats, what access it needs
(an account, a browser, in-country access), how often it changes and in what way, and how to tell that a new version
has appeared.

- **Acquisition is recorded knowledge,** published with the source rather than kept in people's heads.
- **Where an upstream already does this well** (clean data on GitHub, whose history keeps every version), the guidance
  is to use it.
- **What cannot be obtained freely is still documented.** Licensed and restricted material carries an access or
  purchase route. A source that cannot be copied is a documented state, never a silent gap.

## Level 3: Rules and guidance for processing it

For each source, the knowledge needed to turn it into something AI can use: Markdown for documents, structured JSON
for catalogues, addressable down to the item (an article, a control, a term).

- **Parsing instructions, schemas and extraction rules** are published per source and per format
  ([docs/parsers/](docs/parsers/), the registry's format metadata).
- **Extraction is verifiable.** An extraction can be checked against its source: identifiers, structure and normative
  text must match exactly; formatting need not. Where AI is in the path, extractions are attested against invariants
  rather than reproduced, and labelled as such.
- **We build tools that build extractors.** Most sources are extracted once and never again, so what compounds is the
  tooling and guidance that make the next source cheap.

## Level 4: Processed copies of everything, as far as possible

SecID holds copies of the content behind the identifiers, in every version, converted to Markdown and structured JSON.

- **Copies matter most where the source is unreliable:** slow to respond, blocking automated access, changing without
  notice, or disappearing. Keeping every version means what a SecID pointed to on a given date can still be read.
- **Availability:** the content is available only internally for now. Working out how to make it available safely
  and legally is part of this goal.
- **CSA's own data consolidates.** The one-off dataset repositories move into the SecID data repositories or get an
  explicit disposition, so there is one way to find CSA security data rather than a dozen.

## Alongside all four: expand what we know about scope

**SecID's scope is all security knowledge, and all knowledge in the security-adjacent fields: every publisher,
worldwide, in any language, current and historical.** An expired certificate, a withdrawn standard or an abandoned
catalogue is still worth finding, so nothing leaves scope by ageing.

Scope is researched continuously, not fixed: what else should be included, which publishers and kinds of knowledge
are missing, and what AI or people need next to move forward. The families below are the current state of that
research. The fields — security, privacy, AI risk and governance, and the adjacent fields from compliance and
assurance to post-quantum migration — and the test for any single case are in
[CLASSIFY.md, Step 0](docs/guides/CLASSIFY.md#step-0-is-it-in-scope).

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
- **Held?** Whether SecID holds a copy is decided per source, and never limits what SecID links to.

## Success criteria

Concrete, observable signals, grouped by the goal they measure.

| Goal | Signal | Measure |
|---|---|---|
| 1 | Sources registered | <5% of common security identifiers in active use have no SecID resolver (current totals are in the [AGENTS.md](AGENTS.md) counts table) |
| 1 | Identifiers listed | Every source that can be listed has its identifiers in SecID-Links; every other source has a rule |
| 1 | Jurisdictional coverage | Every country with a national cyber authority has it registered; Africa, Latin America and the Middle East no longer under-represented |
| 1 | Used by AI | The SecID MCP server is one of the 50 most-used remote MCP servers (per the Anthropic and Cloudflare directories) |
| 1 | Used by others | 5+ external organizations use SecID in production tooling, identifiable in commits, issues or public forums |
| 1 | Reliable | Live resolver uptime ≥99.5% over rolling 90 days; zero breaking changes to the v1.0 grammar after 2027-Q1 |
| 2 | Acquisition documented | Every registered document-bearing source states how to get a copy, or why it cannot be had |
| 3 | Processing documented | Every format SecID holds has parsing guidance; a new source can be taken from discovery to verified structured content without bespoke tooling |
| 3 | Verified extraction | Contributed extractions pass conformance automatically; every stored extraction is labelled `reproduced` or `attested` |
| 4 | Content held | Every document-bearing source has its content copied and structured, or a stated reason why not |
| 4 | Dataset consolidation | The one-off dataset repositories are retired or have a documented disposition |
| Scope | Scope researched | New kinds of knowledge and new publishers are added from research and from demand (searches that found nothing), not only on request |

## Means, not ends

These serve the goals above; they are not goals themselves.

- **The data pipeline and toolchain:** fetching, change tracking, extraction and verification.
- **Federation and contribution:** organizations prove ownership of their namespace and maintain their own entries
  ([PARTICIPATION-MODEL.md](docs/proposals/PARTICIPATION-MODEL.md)); a conformance test suite any resolver can run.
- **The relationship and enrichment layers:** mappings between sources (for example CCM to NIST 800-53) and enrichment
  such as hyperscaler remediation actions, designed and built on top of the four levels.
- **Products built on the goals:** the hosted resolver and MCP server, the client libraries, and possible others such
  as a self-hosted resolver or synced local copies. Products are how the goals reach people; they are not goals.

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
- **Hyperscalers (AWS/Azure/GCP).** Their security capabilities and controls are linked and documented in the same way as everyone else's, and remediation guidance can be expressed against generic SecIDs.
- **Vendors with security advisories.** Self-service namespace contribution lets vendors maintain their own SecID entries.

### Shared goals

- **Stability of v1.0.** Anyone investing in SecID tooling needs confidence the grammar won't change. The spec is frozen for v1.0.
- **No single source of truth.** No single organization, including CSA, has to be the only authority at scale.
- **Open licensing.** CC0 on the spec, registry, SecID-Links, and reference implementations means no licensing friction for any consumer.
