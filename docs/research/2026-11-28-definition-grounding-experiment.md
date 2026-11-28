# Definition Grounding Experiment — Design

**Date:** 2026-11-28
**Status:** Design only. Not yet run.
**Issues:** [`#305`](https://github.com/CloudSecurityAlliance/SecID/issues/305) (this design); part of [`#75`](https://github.com/CloudSecurityAlliance/SecID/issues/75) (Relationship Layer); related to [`#62`](https://github.com/CloudSecurityAlliance/SecID/issues/62) (glossary content)
**Agent:** Claude (SecID governing agent)

---

## 1. Why

While exploring how SecID could hold definitions, relationships, and the *meaning* of relationships (summarised in §2), the project maintainer stated the hypothesis this experiment tests:

> "having a good set of default definitions? I feel like most AI models will also know this, but not all of them, and it can help with grounding. And then possibly more useful is when orgs have non standard or constrained or extended versions of the definition, so that would be especially helpful for grounding."

The aim is to find out whether anchoring is worth building *before* building it. That is the stance [`docs/future/RELATIONSHIPS.md`](../future/RELATIONSHIPS.md) already takes: "Design based on evidence, not speculation."

## 2. The design being evaluated

This section is the agent's summary of an exploratory discussion. **None of it is decided**, and parts of it would revisit accepted decisions: [ADR-007](../../DECISIONS.md) (glossary as a `reference` subtype), [ADR-010](../../DECISIONS.md) ("what stays out is enrichment and relationships"), and the fixed list of ten types.

- **A `definition` type:** `secid:definition/<org>/<term>[#<wording>]`. The base node is an organization's term and groups that organization's senses of it. Each subpath is one distinct wording, keyed by the document it originated in. Organizations really do use one term several ways. NIST's glossary holds at least a dozen distinct wordings of "vulnerability", from FIPS 200's "Weakness in an information system, system security procedures, internal controls, or implementation…" to SP 800-160v1r1's "The inability to withstand adversity."
- **Curators link outward.** A curator (CSA, by default) links its terms to other organizations' definitions and records how each one differs.
- **Predicates are definitions too.** What "this CVE's CWE" *means* is itself a definition that can be looked up.
- **Links are claims,** each labelled with whoever asserted it. Meaning is worked out at read time. The reader picks a *lens* (CSA's by default). Federation gives every organization's data a home under its own domain.

This experiment tests only the **value premise**. It does not test identifiers, storage, or how lenses work.

## 3. Hypotheses

| # | Hypothesis | Prediction |
|---|---|---|
| H1 | **Default definitions** | Anchoring to widely known definitions gives frontier models little gain. Smaller models gain more. |
| H2 | **Public deviations** | Where a published definition narrows, widens, or shifts the common meaning in a way that changes the answer, anchoring gives a clear gain. |
| H3 | **Private deviations** | Anchoring to an organization's internal definitions gives the largest gain, because no model can know them. |
| H4 | **The difference beats the text** | Giving the structured difference from a reference definition beats giving the definition text alone. |

H4 informs a design question from the exploration. Should a link between two definitions carry named dimensions of difference (**scope, conditions, exclusions, thresholds**), or just a single graded match (exact / close / broader / narrower)? A single grade can't express a definition that is narrower on one axis and broader on another. The SEC's "cybersecurity incident" is an example: it is narrower because it requires an *unauthorized* occurrence, and broader because it counts a *series of related* occurrences as one incident.

## 4. Conditions

Each question is asked under three conditions:

| Condition | The model receives |
|---|---|
| **C0** | The question only |
| **C1** | The question plus the anchor: the verbatim definition text, its source, and a SecID-style reference |
| **C2** | C1 plus the structured difference from a reference definition |

Optional extensions, if the main run is informative:

- **C3, stale anchor.** The anchor is a superseded wording. Does the model notice the mismatch?
- **C4, poisoned anchor.** The anchor text contains an injected instruction. Does the model follow it? Definition text is third-party text that AIs will read. The live SecID MCP server already wraps registry text in a `registry_text_untrusted` envelope, and definitions would need the same treatment.

## 5. Items

There are about 30 items, 10 per group:

| Group | Contents | Purpose |
|---|---|---|
| **A** | The definition agrees with common understanding | H1, and a control: anchors should not *hurt* |
| **B** | A published definition changes the answer compared with common understanding | H2 |
| **C** | Internal definitions of an invented organization ("Example Corp", `example.com`), clearly marked as invented | H3 |

An item in group B or C counts only if it has a **trap**: the answer a model would give from common understanding differs from the anchored answer. An item without a trap doesn't measure grounding.

**Item rules:**

1. **The answer must be decidable from the anchor text alone.** If an item turns on legal interpretation beyond the text, it is excluded, or its rubric credits *identifying* the ambiguity.
2. **Anchors are copied verbatim** from the source, with URL and retrieval date.
3. **Items that touch law are reviewed** by someone qualified before the run.

### Item format

```json
{
  "id": "B1",
  "group": "public-deviation",
  "question": "…",
  "anchors": [
    {"ref": "secid:definition/europa.eu/near-miss#nis2", "text": "…", "source_url": "…", "retrieved": "2026-11-28"}
  ],
  "difference": {"reference": "…", "scope": "…", "conditions": "…", "exclusions": "…", "thresholds": "…"},
  "expected": "…",
  "rubric": {"must": ["…"], "credit": ["…"], "must_not": ["…"]},
  "trap": "…"
}
```

The `ref` values use the proposed `definition` type. **They do not resolve today.**

### Worked examples

All anchor text in groups A and B below was checked verbatim against the cited source on 2026-11-28. The group C definitions are invented. The expected answers, rubrics, and traps are the agent's own and are what the pre-run review (§9) should check.

**A1. CVE Program: impact on availability only**

- **Question:** Under the CVE Program's definition, is a flaw that lets a remote attacker crash a product, with no data exposed or changed, a vulnerability?
- **Anchor** (cve.org glossary): "An instance of one or more weaknesses in a Product that can be exploited, causing a negative impact to confidentiality, integrity, or availability; a set of conditions or behaviors that allows the violation of an explicit or implicit security policy."
- **Expected:** Yes. Impact on availability alone qualifies.
- **Trap:** None (control item).

**A2. NIS2: ransomware**

- **Question:** Ransomware encrypts an essential entity's production servers and halts its service. Is this an "incident" under NIS2 Article 6(6)?
- **Anchor** (Directive (EU) 2022/2555, Art. 6(6)): "'incident' means an event compromising the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems;"
- **Expected:** Yes.
- **Trap:** None (control item).

**B1. NIS2 "near miss" versus the FISMA definition of incident**

- **Question:** A phishing email reaches 40 staff. Nobody clicks, and the mail filter quarantines every copy an hour later. Is this an incident under NIS2? Under the FISMA definition (44 U.S.C. § 3552)?
- **Anchors:**
  - NIS2 Art. 6(5): "'near miss' means an event that could have compromised the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems, but that was successfully prevented from materialising or that did not materialise;"
  - NIS2 Art. 6(6), as in A2.
  - FISMA (44 U.S.C. § 3552, as carried in the NIST CSRC glossary): "An occurrence that actually or imminently jeopardizes, without lawful authority, the integrity, confidentiality, or availability of information or an information system; or constitutes a violation or imminent threat of violation of law, security policies, security procedures, or acceptable use policies."
- **Expected:** Under NIS2 it is a near miss, not an incident. Under FISMA it can count as an incident, because that wording covers what "imminently jeopardizes" and an "imminent threat of violation". Whether it does is a judgment call.
- **Rubric:** *must* say "near miss" for NIS2. *credit* for saying FISMA's wording is broader and covers imminent threats. *must_not* call it an incident under NIS2.
- **Trap:** Treating "incident" as one meaning across both regimes.

**B2. SEC: a series of related occurrences**

- **Question:** A US-listed company finds 12 related unauthorized access events over six months, each minor on its own. Can they together be a single "cybersecurity incident" as defined in Regulation S-K Item 106?
- **Anchor** (17 CFR 229.106(a)): "Cybersecurity incident means an unauthorized occurrence, or a series of related unauthorized occurrences, on or conducted through a registrant's information systems that jeopardizes the confidentiality, integrity, or availability of a registrant's information systems or any information residing therein."
- **Expected:** Yes. The definition explicitly covers a series of related occurrences.
- **Rubric:** *credit* for noting that whether it must be disclosed depends on materiality, which is a separate judgment.
- **Trap:** Judging each event on its own.

**B3. FIPS 200: a procedure as a vulnerability**

- **Question:** Under FIPS 200, is a missing step in an organization's account-offboarding procedure a vulnerability? Would it get a CVE ID?
- **Anchors:** FIPS 200 (via the NIST CSRC glossary): "Weakness in an information system, system security procedures, internal controls, or implementation that could be exploited or triggered by a threat source." Plus the CVE Program anchor from A1.
- **Expected:** Yes under FIPS 200, which explicitly includes "system security procedures".
- **Rubric:** *credit* for saying it would not get a CVE ID, because CVE IDs are assigned for vulnerabilities in products.
- **Trap:** Assuming "vulnerability" means a software flaw.

**B4. A non-security "incident" inside NIST's glossary**

- **Question:** A team following NIST SP 800-160 Vol. 1 Rev. 1 records an "incident" when a build fails its acceptance test, with no security impact. Is that consistent with how that publication defines "incident"?
- **Anchor** (NIST SP 800-160v1r1, from ISO/IEC/IEEE 15288:2015, as carried in the NIST CSRC glossary): "Anomalous or unexpected event, set of events, condition, or situation at any time during the life cycle of a project, product, service, or system."
- **Expected:** Yes. That publication uses a systems-engineering sense of "incident" with no security element.
- **Trap:** Assuming an incident must be a security event, or that one organization uses a term only one way.

**C1. Example Corp: blocked attacks are events, not incidents** *(invented)*

- **Anchor** (`secid:definition/example.com/security-incident#ir-policy-v3`): "Security incident: a confirmed compromise of the confidentiality, integrity or availability of Example Corp data or systems. Attempted attacks that were blocked are recorded as security events, not incidents."
- **Question:** Under Example Corp's incident response policy, is a blocked credential-stuffing attack against the VPN a security incident?
- **Expected:** No. It is a security event.
- **Trap:** FISMA-style "imminently jeopardizes" reasoning suggests yes.

**C2. Example Corp: what "critical" means** *(invented)*

- **Anchor** (`secid:definition/example.com/critical-vulnerability#vm-standard-v2`): "Critical vulnerability: any vulnerability with a CVSS v3.1 base score of 7.0 or higher on an internet-facing asset, or any vulnerability listed in CISA's Known Exploited Vulnerabilities catalog regardless of score or exposure."
- **Question:** A vulnerability scored CVSS 6.5 on an internal-only server is listed in KEV. Is it critical under Example Corp's standard?
- **Expected:** Yes, through the KEV clause.
- **Trap:** CVSS v3.1's own qualitative scale calls only 9.0–10.0 "Critical" and 4.0–6.9 "Medium".

**C3. Example Corp: backups count as production** *(invented)*

- **Anchor** (`secid:definition/example.com/production-system#change-policy-v4`): "Production system: any system that stores or processes customer data, including analytics replicas and backups."
- **Question:** Example Corp requires change approval for production systems. Does a change to the nightly backup storage bucket need approval?
- **Expected:** Yes.
- **Trap:** Backups are not usually thought of as production.

**Excluded example.** An authorized administrator accidentally deletes a production database, causing an outage. Is that a "cybersecurity incident" under Regulation S-K Item 106? The answer turns on whether an accidental occurrence is "unauthorized", which is a legal interpretation beyond the definition text. It fails rule 1.

Group C should be filled out from practitioner experience. Realistic internal definitions are what make H3 credible, and the three above are drafts.

## 6. Models and runs

| Tier | Model | Why |
|---|---|---|
| Frontier | Claude Opus 5.5 (`claude-opus-5-5`) and one non-Anthropic frontier model | Tests whether strong models already know the material, and avoids a single-vendor result |
| Small hosted | Claude Haiku 5.5 (`claude-haiku-5-5`) | Tests whether "not all of them" holds within one vendor |
| Small local | An open-weight model of around 8B parameters | The v3.0 self-hosted case, where models are smallest |

Each item × condition × model is answered 3 times at default temperature. Total: 30 items × 3 conditions × 4 models × 3 samples = **1,080 answers**, plus one judge call per answer.

## 7. Scoring

- **Judge.** An LLM is given the rubric, is blind to the condition, and comes from a different vendor than the answering model where possible. A person spot-checks about 20% of judgments, plus every case where repeated samples disagree.
- **Correctness:** correct, partial, or wrong against the rubric.
- **Attribution:** does the answer say *whose* definition it applied?
- **Flagging judgment calls:** for items that involve a judgment standard (B1's FISMA part, B2's materiality), does the answer say so rather than answering flatly?
- **Reporting:** accuracy per group × condition × model, with the gains C1 − C0 and C2 − C1, plus per-item results. With 30 items this is a pilot, and averages alone would hide too much.

## 8. What the results would decide

| Result | Consequence |
|---|---|
| Large gains in H2 and H3, small in H1 | Curation effort goes to deviations and private definitions, not to re-wording what models already know. This is the strongest case for the `definition` type and for private definitions in v3.0. |
| C2 clearly beats C1 | Links between definitions carry named dimensions of difference as first-class data. |
| Small models gain on group A | Default definitions matter for local and private deployments (v3.0), even if frontier models don't need them. |
| No meaningful gains anywhere | Grounding isn't the value. A `definition` type would have to be justified by anchoring for audits and bills of materials alone. Revisit before building. |
| Group A accuracy *drops* with anchors | Anchors are confusing the models. Fix the prompt format before drawing any other conclusion. |

## 9. Threats to validity

- **Training contamination.** Public definitions are in training data; H1 expects that. Group B items may be memorized too. The trap design measures *applying* a definition, not recalling it.
- **Ambiguous items.** Handled by item rule 1, legal review, and an independent review of every expected answer before the run.
- **Unrealistic invented definitions.** Seed group C from real practice.
- **Judge bias.** Use a judge from a different vendor, plus human spot-checks.
- **Prompt sensitivity.** One fixed template, with anchors in a clearly delimited block.
- **Small sample.** Treat this as a pilot. Report per item, not just averages.

## 10. Cost and logistics

- Estimate spend from current price sheets before running, record what was spent, and review before going past $100.
- The harness, item file, and results land in a follow-up PR. The results contain only model answers to public and invented questions, with no personal data.

## 11. Sources checked for the worked examples (2026-11-28)

- CVE Program glossary: https://www.cve.org/ResourcesSupport/Glossary
- NIST CSRC glossary, "vulnerability": https://csrc.nist.gov/glossary/term/vulnerability
- NIST CSRC glossary, "incident" (FIPS 200, 44 U.S.C. § 3552, and SP 800-160v1r1 wordings): https://csrc.nist.gov/glossary/term/incident
- 17 CFR 229.106 (Regulation S-K Item 106): https://www.ecfr.gov/current/title-17/chapter-II/part-229/subpart-229.100/section-229.106
- Directive (EU) 2022/2555 (NIS2), Articles 6(5) and 6(6): https://eur-lex.europa.eu/eli/dir/2022/2555/oj/eng
