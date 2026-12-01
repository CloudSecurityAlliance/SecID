# Classification Guide

**How SecID decides what type something is â€” and how you can decide the same way.**

Classification has to be *reproducible*. The same source, handed to a different person or a different AI
session two years from now, must land in the same place. Otherwise the registry drifts and nobody notices,
because a wrong classification still resolves â€” it just resolves somewhere nobody thinks to look.

This guide is the procedure. [TYPES-AND-SUBTYPES.md](../reference/TYPES-AND-SUBTYPES.md) is the catalog of
what exists; `registry/<type>.md` holds each type's definition and its boundaries against neighbours.

## TL;DR

First confirm the thing is in scope at all ([Step 0](#step-0-is-it-in-scope)). Then decide
three things:

1. **Type** â€” one of `advisory`, `weakness`, `ttp`, `control`, `capability`, `methodology`, `disclosure`,
   `regulation`, `entity`, `reference`.
2. **Namespace** â€” the publisher's DNS domain (`nist.gov`, `pcisecuritystandards.org`). Verify with
   `host <domain>` when unsure.
3. **Name** â€” what the publisher calls it (`csf`, `pci-dss`, `ccm`, `cwe`).

Then `secid:<type>/<namespace>/<name>[@version][#subpath]`.

## Step 0: Is it in scope?

**Would an infosec practitioner benefit from being able to find this easily? If yes, it is in scope.**

That is the whole test. SecID exists to label and find things, so scope is a usefulness question, not a
subject-matter one. "Security knowledge" is read **broadly and deliberately**.

In particular, the risk and assurance frameworks of safety-critical industries are in scope â€” ISO 26262
(ASIL), IEC 61508 and 61511 (SIL), ISO 14971, ISO 13485, IEC 60601, DO-178C, DO-326A. Practitioners working
on medical devices, vehicles, industrial control and avionics need to find them, and a security finding in
those industries is stated in their terms. **Being a safety standard rather than a security standard is not
a reason to exclude something.**

### Scope is not the same question as registrability

Something can be plainly in scope and still not registerable yet. Keep the two apart â€” they fail differently
and they are fixed differently:

| Question | Test | Enforced by |
|---|---|---|
| **In scope?** | Would an infosec practitioner benefit from finding it? | This step |
| **Registerable?** | Is there an issuing authority, and can its identifiers be enumerated or given a discriminating pattern? | The pattern-breadth gate â€” `scripts/check-pattern-breadth.py` |

A generic 5Ã—5 risk matrix shows why this matters. It passes the first test easily: practitioners use them
constantly. It fails the second â€” nobody issues them, and there is no identifier to resolve. That is a
**registrability** failure, not a scope failure. Out of scope means never; not registerable means not until
someone defines the identifier space.

Reaching for "out of scope" to reject something that is really an identifier problem hides the actual
blocker, and the entry never gets revisited once the space *is* definable.

### When it is genuinely unclear

Default to **yes**. A registry that is slightly too broad costs a reader one irrelevant search result; one
that is too narrow costs them the answer entirely, and they have no way to tell the difference between
"not here" and "not anywhere". [Principle 3](../../PRINCIPLES.md) â€” helpful over correct â€” points the same
way.

## Step 1 â€” Determine the type

| The thing isâ€¦ | Type |
|---|---|
| A publication about a specific vulnerability or event (CVE, GHSA, vendor advisory, incident report) | `advisory` |
| A category of mistake, described abstractly (CWE, OWASP Top 10) | `weakness` |
| A catalog of adversary behaviour (ATT&CK, ATLAS, CAPEC) | `ttp` |
| A statement of what ought to be true â€” framework, benchmark, hardening guide | `control` |
| A legal obligation â€” statute, regulation, directive, binding order | `regulation` |
| A repeatable process for producing analysis, a score, a mapping, or a decision | `methodology` |
| A security feature of a specific product, with configuration and audit surface | `capability` |
| A programme or channel for reporting vulnerabilities | `disclosure` |
| An organization, product, or service, referenced as itself | `entity` |
| **Anything else** â€” paper, blog, report, spec, glossary, model card, course | `reference` |

### `reference` is the catch-all, by design

When something does not clearly fit another type, it is `reference`. This is deliberate policy, not
failure: landing in `reference` and migrating later is cheaper and more honest than force-fitting into a
wrong type or inventing a new one.

The consequence is that `reference` is heterogeneous on purpose â€” it holds identifier systems (arXiv, DOI),
format specifications (SARIF, CycloneDX), glossaries, papers, and courses simultaneously. That is the policy
working, not the type decaying. Use `subtype:` to discriminate within it.

**The type list is fixed.** Do not invent a type. If something genuinely needs one, it goes through the
four-criteria gate in [TYPES-AND-SUBTYPES.md](../reference/TYPES-AND-SUBTYPES.md) â€” and adding a type
requires coordinated changes across five repositories, so the bar is high and the default answer is a
subtype.

### Publisher packaging beats object ontology

When a publisher ships several kinds of thing inside one framework, follow the publisher.

ATT&CK is the worked case. It contains techniques, adversary groups, software, and mitigations. A group is
really an organization and a mitigation is really a control â€” but ATT&CK ships them inside a TTP framework,
so all of them live under `ttp`:

```
secid:ttp/mitre.org/attack#T1059.003   technique
secid:ttp/mitre.org/attack#G0007       adversary group
secid:ttp/mitre.org/attack#S0154       software
secid:ttp/mitre.org/attack#M1036       mitigation
```

This follows [principle 6](../../PRINCIPLES.md#6-follow-the-source). Splitting a publisher's framework
across four SecID types to satisfy an ontology would make every reference to it harder to construct and
harder to verify.

## Step 2 â€” Check for a subtype

Subtypes refine within a type without inflating the type list. Consult
[TYPES-AND-SUBTYPES.md](../reference/TYPES-AND-SUBTYPES.md) for the current vocabulary â€” a glossary is
`reference` with `subtype: ["glossary"]`; an incident report is `advisory` with `subtype: ["incident"]`.

Subtype values are **not** freely addable: they are declared in SecID-Service's `type-registry.ts` and CI
rejects registry data using an undeclared value (ADR-008). If the right value does not exist, propose it â€”
do not invent one in a registry file.

## Step 3 â€” Determine the namespace

The namespace is the publisher's **DNS domain**, because domains are owned, verifiable, and stable in a way
that names and acronyms are not.

- Use the canonical domain the publisher uses for the thing itself
- For US states, the state portal (`ca.gov`, `ny.gov`, `mass.gov`) â€” not the expanded form
- For informal groups or individual researchers, the most stable domain available (university, GitHub org,
  project site). Record the uncertainty in notes
- Namespace matching is **shortest-to-longest**, so `github.com` and `github.com/advisories` can coexist;
  the longest match wins

## Step 4 â€” Name, version, subpath

- **Name** â€” what the publisher calls the source, in the publisher's form (`csf`, not `cswp.29`). Record a
  publication number separately if one exists
- **Version** â€” the version string the artifact states about itself, not a marketing label
- **Subpath** â€” the item identifier, preserved exactly: `RHSA-2026:0932` keeps its colon, `T1059.003` keeps
  its dot, `PR.AC-1` is unchanged. Never lossy-normalise ([principle 7](../../PRINCIPLES.md#7-never-normalize-lossily))

## Boundary tests

Each type file carries the authoritative test for its own boundaries, and several are sharper than a
one-line summary can be. Use these; do not re-derive them.

| Pair | Test | Authority |
|---|---|---|
| `control` / `methodology` / `reference` | **Duck test** â€” hand someone the document and ask "what do I DO with it?" *Implement these requirements* â†’ control. *Follow this process to produce an output* â†’ methodology. *Read or cite it* â†’ reference | [methodology.md](../../registry/methodology.md) |
| `control` / `capability` / `entity` | **Verb test** â€” control says MUST ("encrypt data at rest"), entity says IS (neutral description), capability says CAN, actionably ("S3 default encryption, audit with `get-bucket-encryption`") | [capability.md](../../registry/capability.md) |
| `disclosure` / `entity` / `advisory` | *What is this organization?* â†’ entity. *What vulnerabilities were published?* â†’ advisory. *How do I report one?* â†’ disclosure | [disclosure.md](../../registry/disclosure.md) |
| `weakness` / `advisory` | A *category* of mistake (CWE-79) vs a *specific instance* (CVE-2024-1234) | [weakness.md](../../registry/weakness.md) |
| `weakness` / `ttp` / `control` | What's wrong vs how attackers exploit it vs how to prevent it | [ttp.md](../../registry/ttp.md) |
| `regulation` / `control` | Is compliance *mandatory by law* in some jurisdiction? Regulations are mandatory; control frameworks are voluntary unless a regulation adopts one | [regulation.md](../../registry/regulation.md) |
| everything â†’ `reference` | The negative list â€” what explicitly does *not* belong in the catch-all | [reference.md](../../registry/reference.md) |

When two tests both apply, pick the **primary purpose** and note the secondary. Genuine dual membership is
allowed and sometimes correct â€” CVSS is both a `methodology` (the scoring process) and a `reference` (the
specification document), because people cite each separately.

When nothing applies, use `reference`.

## Worked examples

| Thing | SecID | Why |
|---|---|---|
| NIST CSF 2.0 control PR.AC-1 | `control/nist.gov/csf@2.0#PR.AC-1` | Voluntary framework stating what ought to be true |
| EU AI Act | `regulation/eu/europa/...` | Legally binding within its jurisdiction |
| CVE-2021-44228 | `advisory/mitre.org/cve#CVE-2021-44228` | A specific vulnerability record |
| CWE-79 | `weakness/mitre.org/cwe#CWE-79` | A category of mistake |
| CVSS v4.0 | `methodology/first.org/cvss@4.0` | A repeatable process producing a score |
| The CVSS v4.0 specification document | `reference/first.org/cvss@4.0` | The document, as distinct from the method |
| AWS S3 default encryption | `capability/amazon.com/aws/s3/...` | A feature of one product |
| A NIST mapping between CSF and 800-53 | `methodology/nist.gov/...` | Produces a mapping â€” judgment, not format |
| ISO 27001 (licensed) | `control/iso.org/27001@2022` | Type is unaffected by licensing; content is metadata-only |
| An arXiv paper | `reference/arxiv.org/2303.08774` | Catch-all: a document |

Note CVSS appearing as **both** `methodology` and `reference`. That is the cross-type pattern, not an
error: the scoring process and the document describing it are different things people cite differently.
See [registry/README.md](../../registry/README.md).

## Edge cases

1. **Spans multiple types** â€” pick the primary purpose; note the secondary. Cross-type entries are legitimate
   when both are genuinely cited (see CVSS above)
2. **Multiple versions** â€” each version is addressable via `@version`; the registry records lifecycle
3. **Publication number vs semantic name** â€” use the semantic name, record the publication number separately
4. **Already canonical elsewhere** â€” if a publisher hosts authoritative, version-tagged data (CVE, ATT&CK
   STIX), point at it. Do not duplicate
5. **Unbounded identifier space** â€” blog slugs, usernames, paper IDs. Declare `open_pattern: true` so the
   node is excluded from unscoped search while namespace-scoped resolution still works. Never use a
   permissive regex without declaring it

## When to stop and ask

- **Scope is unclear** â†’ default to **yes**; scope is deliberately broad ([Step 0](#step-0-is-it-in-scope)).
  Stop only when there is no issuing authority or no enumerable identifier space â€” that is a *registrability*
  problem, and the fix is to define the identifier space, not to register a permissive placeholder pattern
- **Type cannot be determined** after working through this guide â†’ ask, and default to `reference` meanwhile
- **Publisher naming conflicts with an existing registry entry** â†’ ask; propose a registry update
- **Licence terms unclear** â†’ do not host content; metadata-only with a link to the source
- **The identifier set cannot be enumerated and has no structure** â†’ stop. A pattern that matches everything
  asserts everything is valid and degrades every query in the system

## Spotting gaps

A catalog of what exists cannot show you what is missing. To find gaps, ask which question something
answers â€” and notice which answers have no home:

| Question | Types answering it |
|---|---|
| What exists? | `weakness`, `advisory`, `ttp`, `entity` |
| What ought to be true? | `control`, `regulation` |
| What do I run? | *(nothing today)* |
| What was found or verified? | *(nothing today)* |
| Where is it written down? | `reference` |
| *(cross-cutting)* | `methodology`, `capability`, `disclosure` |

Two columns are empty. Machine-runnable content â€” Sigma rules, Semgrep rules, Nuclei templates, exploits â€”
answers *what do I run* and has nowhere to go. Recorded findings â€” certifications, malware analyses,
assessments â€” answer *what was found* and likewise. Both gaps were confirmed independently by mapping STIX's
object model, which leaves exactly Indicator, Malware Analysis, and Opinion homeless.

Use this frame when surveying a new vocabulary or corpus: map its object types onto the questions, and
whatever falls off the table is a real gap rather than an oversight. See
[docs/project/TODO.md](../project/TODO.md) for the standing vocabulary survey.

## Where the authoritative answers live

| Question | Source |
|---|---|
| What types exist, and what do they mean? | `registry/<type>.md` |
| What subtypes exist? | [TYPES-AND-SUBTYPES.md](../reference/TYPES-AND-SUBTYPES.md) |
| Is this subtype value legal? | SecID-Service `src/type-registry.ts` (CI-enforced) |
| Why was this decided? | [DECISIONS.md](../../DECISIONS.md), [DESIGN-DECISIONS.md](../explanation/DESIGN-DECISIONS.md) |
| How do I write the entry? | [ADD-NAMESPACE.md](ADD-NAMESPACE.md), [REGISTRY-GUIDE.md](REGISTRY-GUIDE.md) |
| How do I write the pattern? | [REGEX-WORKFLOW.md](REGEX-WORKFLOW.md) |

