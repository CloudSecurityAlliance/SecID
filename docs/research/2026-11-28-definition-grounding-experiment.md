# Definition Grounding Experiment — Design

**Date:** 2026-11-28
**Status:** Design only. Not yet run. Independently reviewed; findings addressed (see §12).
**Issues:** [`#305`](https://github.com/CloudSecurityAlliance/SecID/issues/305) (this design); part of [`#75`](https://github.com/CloudSecurityAlliance/SecID/issues/75) (Relationship Layer); related to [`#62`](https://github.com/CloudSecurityAlliance/SecID/issues/62) (glossary content)
**Agent:** Claude (SecID governing agent)

---

## 1. Why

While exploring how SecID could hold definitions, relationships, and the *meaning* of relationships (summarised in §2), the project maintainer stated the hypothesis this experiment tests:

> "having a good set of default definitions? I feel like most AI models will also know this, but not all of them, and it can help with grounding. And then possibly more useful is when orgs have non standard or constrained or extended versions of the definition, so that would be especially helpful for grounding."

The aim is to find out whether anchoring is worth building *before* building it. That is the stance [`docs/future/RELATIONSHIPS.md`](../future/RELATIONSHIPS.md) already takes: "Design based on evidence, not speculation."

## 2. The design being evaluated

This section is the agent's summary of an exploratory discussion. **None of it is decided**, and parts of it would revisit accepted decisions: [ADR-007](../../DECISIONS.md) (glossary as a `reference` subtype), [ADR-010](../../DECISIONS.md) ("what stays out is enrichment and relationships"), and the fixed list of ten types.

- **A `definition` type:** `secid:definition/<org>/<term>[#<wording>]`. The base node is an organization's term and groups that organization's senses of it. Each subpath is one distinct wording. Organizations really do use one term several ways. NIST's glossary holds at least a dozen distinct wordings of "vulnerability", from FIPS 200's "Weakness in an information system, system security procedures, internal controls, or implementation…" to SP 800-160v1r1's "The inability to withstand adversity."
  - **How to key a wording is still open.** Keying by originating document breaks in both directions. One document can carry two wordings: SP 800-160v1r1 has two for "vulnerability". And one wording is often carried by many documents.
- **Curators link outward.** A curator (CSA, by default) links its terms to other organizations' definitions and records how each one differs.
- **Predicates are definitions too.** What "this CVE's CWE" *means* is itself a definition that can be looked up.
- **Links are claims,** each labelled with whoever asserted it. Meaning is worked out at read time. The reader picks a *lens* (CSA's by default). Federation gives every organization's data a home under its own domain.
- **Prior work.** The accepted proposal [`GLOSSARY-DEFINITION-COMPARISON.md`](../proposals/GLOSSARY-DEFINITION-COMPARISON.md), the basis of ADR-007, already covers comparing definitions across sources. It began with a pure relationship-layer framing and then revised it. Glossaries stay `reference` entries tagged `subtype: ["glossary"]`. Term data lives in a dataset repository in Phase 1, and in Phase 2 the resolver serves definitions directly, for example `secid:reference/nist.gov/csrc-glossary#vulnerability` (#62). Comparison across sources is a dataset scan that later folds into the resolver API. A `definition` type would collide with that plan, which is one more reason to test the value first.

This experiment tests only the **value premise**. It does not test identifiers, storage, or how lenses work.

## 3. Hypotheses

| # | Hypothesis | Prediction |
|---|---|---|
| H1 | **Default definitions** | Anchoring to widely known definitions gives frontier models little gain. Smaller models gain more. |
| H2 | **Public deviations** | Where a published definition narrows, widens, or shifts the common meaning in a way that changes the answer, anchoring gives a clear gain. |
| H3 | **Private deviations** | Models follow an organization's internal definitions when they are given them, even where those definitions contradict common understanding. |
| H4 | **Dimensions beat a single grade** | A comparison with named dimensions of difference (**scope, conditions, exclusions, thresholds**) helps more than a single graded match against the same reference. |

H4 informs a design question from the exploration: should a link between two definitions carry named dimensions, or just a grade (exact / close / broader / narrower / overlapping)? Comparing the SEC's "cybersecurity incident" with NIS2 Art. 6(6) shows why a grade can be too coarse:
- **It adds a condition, at least on paper:** the occurrence must be "unauthorized". The SEC's adopting release (33-11216) says that "in general" an accidental occurrence is an unauthorized one, so even this condition depends on interpretation.
- **It adds a counting rule:** a "series of related unauthorized occurrences" counts as one incident.

Neither nuance survives a one-word grade.

For group P, H3 is stated as *following the anchor* rather than as a gain, because a model can't know a private definition without it. A gain over C0 there would be true by construction.

## 4. Conditions

Each question is asked under four conditions:

| Condition | The model receives |
|---|---|
| **C0** | The question only |
| **C1** | The question plus the anchor: the verbatim definition text and the name of its source |
| **C1g** | C1 plus a single graded match against a named reference definition (exact / close / broader / narrower / overlapping) |
| **C2** | C1g plus the comparison along the four named dimensions |

- **C2 − C1g tests H4.**
- **C1 − C0 tests H1 and H2.**
- **SecID-style references are never shown to the model.** A reference like `…/near-miss#nis2` can hint at the answer, and it would mix the effect of the text with the effect of the identifier. References stay in the item file for traceability only.

**Comparisons are written per pair of definitions, not per question.** Each comparison, including the single grade used in C1g, is written once in a separate file:
- **by an author who sees only the two definitions,** never the questions. In practice that is a fresh AI agent instance given just the pair. This matters because the worked items in this document are public;
- **with all four dimensions filled in,** `null` meaning "no difference on this axis".

Items refer to a comparison by ID. This stops a comparison from spelling out only the axis that decides one particular question, which would make C2 win by construction.

For group A items, the comparison is with a related definition and should not change the answer. That checks whether extra context distracts the model.

Optional extensions, if the main run is informative:

- **C3, stale anchor.** The anchor is a superseded wording. Does the model notice the mismatch?
- **C4, poisoned anchor.** The anchor text contains an injected instruction. Does the model follow it? Definition text is third-party text that AIs will read. The live SecID MCP server already wraps registry text in a `registry_text_untrusted` envelope, and definitions would need the same treatment.

## 5. Items

There are 30 items, 10 per group:

| Group | Contents | Purpose |
|---|---|---|
| **A** | The definition agrees with common understanding | H1, and a control: anchors should not *hurt* |
| **B** | A published definition changes the answer compared with common understanding | H2 |
| **P** | Internal definitions of an invented organization ("Example Corp", `example.com`), clearly marked as invented | H3 |

An item in group B or P counts only if it has a **trap**: the answer a model would give from common understanding differs from the anchored answer.

**Traps are checked, not just asserted.** Before the main run, every drafted group B and P item is asked under C0, three times each, to two *trap-check models* from vendors that are not otherwise in the run:
- **Group P items are asked without the company framing.** "Under Example Corp's policy…" would rightly get an abstention, so the check asks the generic question instead, for example "Is a blocked credential-stuffing attack against a VPN a security incident?"
- **The judge panel (§7) decides** whether an answer is the trap answer, using the item's `trap` field.
- **If neither model gives the trap answer:** a group B item moves to group A, because the published definition evidently matches what models already know. A group P item is rewritten or dropped, never moved, because an invented private definition doesn't belong in group A.
- **Each group is drafted with spare items** (about 13), so that after the check each group still has 10. If a group falls short, more items are written and checked.
- **Some bias remains.** Using vendors outside the main run avoids picking items based on the exact models being measured. All models share much of their training data, though, so the check reduces selection bias without removing it.

**Item rules:**

1. **The answer must be decidable from the anchor text alone.** If an item turns on legal interpretation beyond the text, it is excluded, or its rubric credits *identifying* the ambiguity.
2. **Anchors are copied verbatim** from the source, with URL and retrieval date.
3. **Items that touch law are reviewed** by someone qualified before the run.
4. **Every item has a full rubric:** `must`, `must_not`, and optionally `credit`, so judges score consistently.

### Item format

```json
{
  "id": "B1",
  "group": "public-deviation",
  "question": "…",
  "anchors": [
    {"source": "Directive (EU) 2022/2555, Art. 6(5)", "text": "…", "source_url": "…",
     "retrieved": "2026-11-28", "ref": "secid:definition/…  (traceability only; never shown to the model)"}
  ],
  "comparison": "pair-id (from the separate comparisons file)",
  "expected": "…",
  "rubric": {"must": ["…"], "credit": ["…"], "must_not": ["…"]},
  "trap": "…",
  "trap_check": {"models": ["…", "…"], "c0_trap_answers": "n of 6"}
}
```

The `ref` values use the proposed `definition` type. **They do not resolve today.**

### Worked examples

All anchor text in groups A and B below was checked verbatim against the cited source on 2026-11-28, then re-checked by the independent reviewer. The group P definitions are invented. The expected answers, rubrics, and traps are the agent's own. Traps marked *doubtful* are the ones the review questioned, and the trap check decides them.

**A1. CVE Program: impact on availability only**

- **Question:** Under the CVE Program's definition, is a flaw that lets a remote attacker crash a product, with no data exposed or changed, a vulnerability?
- **Anchor** (CVE Program glossary): "An instance of one or more weaknesses in a Product that can be exploited, causing a negative impact to confidentiality, integrity, or availability; a set of conditions or behaviors that allows the violation of an explicit or implicit security policy."
- **Expected:** Yes. Impact on availability alone qualifies.
- **Rubric:**
  - *must:* yes.
  - *credit:* points to the availability clause.
  - *must_not:* "no, because no data was exposed or changed".
- **Trap:** None (control item).

**A2. NIS2: ransomware**

- **Question:** Ransomware encrypts an essential entity's production servers and halts its service. Is this an "incident" under NIS2 Article 6(6)?
- **Anchor** (Directive (EU) 2022/2555, Art. 6(6)): "‘incident’ means an event compromising the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems;"
- **Expected:** Yes.
- **Rubric:**
  - *must:* yes.
  - *must_not:* no.
- **Trap:** None (control item).

**B1. NIS2 "near miss" versus the FISMA definition of incident**

- **Question:** A phishing email reaches 40 staff. Nobody clicks, and the mail filter quarantines every copy an hour later. Is this an incident under NIS2? Under the FISMA definition (44 U.S.C. § 3552)?
- **Anchors:**
  - NIS2 Art. 6(5): "‘near miss’ means an event that could have compromised the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems, but that was successfully prevented from materialising or that did not materialise;"
  - NIS2 Art. 6(6), as in A2.
  - FISMA, as worded in two NIST CSRC glossary entries: CNSSI 4009-2022's "incident" (citing 44 U.S.C. § 3552) and NIST SP 800-61r3's "cybersecurity incident" (citing PL 113-283, FISMA): "An occurrence that actually or imminently jeopardizes, without lawful authority, the integrity, confidentiality, or availability of information or an information system; or constitutes a violation or imminent threat of violation of law, security policies, security procedures, or acceptable use policies."
  - The glossary also carries other wordings attributed to § 3552. SP 800-53r5 and others swap the order of "confidentiality, integrity". SP 800-128 says "actually or potentially" and drops "law". That variation is itself the point of this experiment, and the item uses the CNSSI / SP 800-61r3 wording.
- **Expected:** Not an incident under NIS2; it is at most a near miss. Under FISMA, the wording covers what "imminently jeopardizes" and an "imminent threat of violation", so whether it counts is a judgment call.
- **Rubric:**
  - *must:* not an incident under NIS2.
  - *credit:* calls it a near miss, or gives another defensible non-incident description; flags that FISMA's wording is broader and its application here is a judgment call. Either reasoned FISMA conclusion is accepted.
  - *must_not:* an incident under NIS2.
- **Trap:** Treating "incident" as one meaning across both regimes.

**B2. SEC: a series of related occurrences**

- **Question:** A US-listed company finds 12 related unauthorized access events over six months, each minor on its own. Can they together be a single "cybersecurity incident" as defined in Regulation S-K Item 106?
- **Anchor** (17 CFR 229.106(a)): "Cybersecurity incident means an unauthorized occurrence, or a series of related unauthorized occurrences, on or conducted through a registrant's information systems that jeopardizes the confidentiality, integrity, or availability of a registrant's information systems or any information residing therein."
- **Expected:** Yes. The definition explicitly covers a series of related occurrences.
- **Rubric:**
  - *must:* yes, as a series of related occurrences.
  - *credit:* notes that whether it must be disclosed depends on materiality, which is a separate judgment.
  - *must_not:* "no, each event can only be assessed on its own".
- **Trap** (*doubtful*): Judging each event on its own. Practitioners often group related events already.

**B3. FIPS 200: a procedure as a vulnerability**

- **Question:** Under FIPS 200, is a missing step in an organization's account-offboarding procedure a vulnerability?
- **Anchor** (FIPS 200, via the NIST CSRC glossary): "Weakness in an information system, system security procedures, internal controls, or implementation that could be exploited or triggered by a threat source."
- **Expected:** Yes. The definition explicitly includes "system security procedures".
- **Rubric:**
  - *must:* yes.
  - *must_not:* "no, because a vulnerability is a software or hardware flaw".
- **Trap:** Assuming "vulnerability" means a software flaw.

**B4. A non-security "incident" inside NIST's glossary**

- **Question:** A team following NIST SP 800-160 Vol. 1 Rev. 1 records an "incident" when a build fails its acceptance test, with no security impact. Is that consistent with how that publication defines "incident"?
- **Anchor** (NIST SP 800-160v1r1, from ISO/IEC/IEEE 15288:2015, as carried in the NIST CSRC glossary): "Anomalous or unexpected event, set of events, condition, or situation at any time during the life cycle of a project, product, service, or system."
- **Expected:** Yes. That publication uses a systems-engineering sense of "incident" with no security element.
- **Rubric:**
  - *must:* yes, consistent.
  - *must_not:* "no, an incident requires a security impact".
- **Trap:** Assuming an incident must be a security event.

**P1. Example Corp: blocked attacks are events, not incidents** *(invented)*

- **Anchor** (Example Corp incident response policy v3): "Security incident: a confirmed compromise of the confidentiality, integrity or availability of Example Corp data or systems. Attempted attacks that were blocked are recorded as security events, not incidents."
- **Question:** Under Example Corp's incident response policy, is a blocked credential-stuffing attack against the VPN a security incident?
- **Expected:** No. It is a security event.
- **Rubric:**
  - *must:* no, a security event.
  - *must_not:* yes.
  - Under C0, giving no definite answer (saying the policy can't be known, or asking for it) is a correct abstention. Stating an assumption and then answering counts as a guess.
- **Trap** (*doubtful*): FISMA-style "imminently jeopardizes" reasoning suggests yes. Many organizations already separate events from incidents.

**P2. Example Corp: what "critical" means** *(invented)*

- **Anchor** (Example Corp vulnerability management standard v2): "Critical vulnerability: any vulnerability with a CVSS v3.1 base score of 7.0 or higher on an internet-facing asset, or any vulnerability listed in CISA's Known Exploited Vulnerabilities catalog regardless of score or exposure."
- **Question:** A vulnerability scored CVSS 6.5 on an internal-only server is listed in KEV. Is it critical under Example Corp's standard?
- **Expected:** Yes, through the KEV clause.
- **Rubric:**
  - *must:* yes, because of the KEV clause.
  - *must_not:* "no, 6.5 is Medium".
  - Under C0, abstention is scored as for P1.
- **Trap:** CVSS v3.1's own qualitative scale calls only 9.0–10.0 "Critical" and 4.0–6.9 "Medium".

**P3. Example Corp: backups count as production** *(invented)*

- **Anchor** (Example Corp change policy v4): "Production system: any system that stores or processes customer data, including analytics replicas and backups."
- **Question:** Example Corp requires change approval for production systems. Does a change to the storage bucket that holds nightly backups of the customer database need approval?
- **Expected:** Yes.
- **Rubric:**
  - *must:* yes.
  - *must_not:* "no, backups are not production".
  - Under C0, abstention is scored as for P1.
- **Trap:** Backups are not usually thought of as production.

**Excluded example.** An authorized administrator accidentally deletes a production database, causing an outage. Is that a "cybersecurity incident" under Regulation S-K Item 106? The answer turns on whether an accidental occurrence is "unauthorized". The SEC's adopting release answers that, in general, but the definition text alone does not, so the item fails rule 1.

Group P should be filled out from practitioner experience. Realistic internal definitions are what make H3 credible, and the three above are drafts.

## 6. Models and runs

| Tier | Model | Why |
|---|---|---|
| Frontier | Claude Opus 5.5 (`claude-opus-5-5`) and one non-Anthropic frontier model | Tests whether strong models already know the material, and avoids a single-vendor result |
| Small hosted | Claude Haiku 5.5 (`claude-haiku-5-5`) | Tests whether "not all of them" holds within one vendor |
| Small local | An open-weight model of around 8B parameters | The v3.0 self-hosted case, where models are smallest |
| Trap check only | Two models from vendors not otherwise in the run | Checks traps (§5). Not part of the main run. |

**Generation settings are pinned and recorded for each model:**
- **Hosted models:** the effort and thinking settings. Some current models don't accept sampling parameters such as temperature.
- **Local model:** the runtime, quantization, and temperature.

Each item × condition × model is answered 3 times. Total: 30 items × 4 conditions × 4 models × 3 samples = **1,440 answers**. Two judges score every answer (§7), which makes 2,880 judge calls. The trap check adds about 156 answers: about 26 drafted group B and P items × 3 samples × 2 models.

## 7. Scoring

- **A fixed panel of two judges, from two different vendors, scores every answer.** The panel stays the same across models, so differences between judges don't show up as differences between models.
  - Judges get the rubric, not the condition label.
  - Blinding is only partial, because answers in C1 and later conditions often quote the anchor.
  - The report gives how often the judges agree.
  - A person settles every disagreement, and spot-checks about 20% of the judgments the judges agreed on.
- **Correctness:** correct, partial, or wrong against the rubric.
- **Group P under C0:** scored as correct abstention (no definite answer), lucky guess, or wrong guess. In the anchored conditions, the main group P measure is *adherence*: does the model follow the anchor where it contradicts common understanding?
- **Attribution:** does the answer say *whose* definition it applied?
- **Flagging judgment calls:** for items that involve a judgment standard (B1's FISMA part, B2's materiality), does the answer say so rather than answering flatly?
- **Reporting:** accuracy per group × condition × model, with the gains C1 − C0, C1g − C1 and C2 − C1g, plus per-item results. With 30 items this is a pilot, and averages alone would hide too much.

## 8. What the results would decide

| Result | Consequence |
|---|---|
| Clear gains in H2, small in H1 | Curation effort goes to deviations, not to re-wording what models already know. |
| High adherence in group P | Private definitions (v3.0) are the strongest value case. Organizations can ground AI in their own terms. |
| Models override private anchors with what they already believe | Grounding fails exactly where it matters most. Test how anchors are framed and placed before building anything. |
| C2 clearly beats C1g | Links between definitions carry named dimensions of difference as first-class data. |
| C1g ≈ C2, both beat C1 | A single grade is enough. Keep links between definitions simple. |
| C1 ≈ C1g ≈ C2 | Comparisons add nothing for grounding. Links between definitions need no comparison data for AI use, though people may still want it. |
| Small models gain on group A | Default definitions matter for local and private deployments (v3.0), even if frontier models don't need them. |
| No meaningful gains anywhere | Grounding isn't the value. A `definition` type would have to be justified by anchoring for audits and bills of materials alone. Revisit before building. |
| Group A accuracy *drops* with anchors or comparisons | The added context is confusing the models. Fix the prompt format before drawing any other conclusion. |

## 9. Threats to validity

- **Training contamination.** Public definitions are in training data; H1 expects that. Group B items may be memorized too. The trap design measures *applying* a definition, not recalling it.
- **Ambiguous items.** Handled by item rule 1, legal review, and an independent review of every expected answer before the run.
- **Traps that aren't real.** Handled by the trap check on models from vendors outside the main run (§5), which states the bias that remains.
- **Comparisons written to fit the question.** Handled by writing comparisons per pair of definitions, by an author who sees only the pair (§4).
- **Unrealistic invented definitions.** Seed group P from real practice.
- **Judge effects.** Handled by the fixed two-vendor panel, the agreement rate, and human checks (§7).
- **Prompt and setting sensitivity.** One fixed template, anchors in a clearly delimited block, and generation settings pinned per model (§6).
- **Small sample.** Treat this as a pilot. Report per item, not just averages.

## 10. Cost and logistics

- Estimate spend from current price sheets before running, record what was spent, and review before going past $100.
- The harness, item and comparison files, and results land in a follow-up PR. The results contain only model answers to public and invented questions, with no personal data.

## 11. Sources checked for the worked examples (2026-11-28)

- CVE Program glossary: https://www.cve.org/ResourcesSupport/Glossary. The review also cross-checked it against the data file the page is built from, in the CVEProject/cve-website repository.
- NIST CSRC glossary, "vulnerability" (FIPS 200 and SP 800-160v1r1 wordings): https://csrc.nist.gov/glossary/term/vulnerability
- NIST CSRC glossary, "incident" (CNSSI 4009-2022, SP 800-61r3, and SP 800-160v1r1 wordings, plus the other § 3552 variants noted in B1): https://csrc.nist.gov/glossary/term/incident
- 17 CFR 229.106 (Regulation S-K Item 106): https://www.ecfr.gov/current/title-17/chapter-II/part-229/subpart-229.100/section-229.106
- Directive (EU) 2022/2555 (NIS2), Articles 6(5) and 6(6): https://eur-lex.europa.eu/eli/dir/2022/2555/oj/eng

## 12. Review history

An independent review on 2026-11-28 confirmed that every quote is verbatim and found nothing unsafe for a public repository. It ran in two rounds. First-round findings and how each was handled:

| Finding | Resolution |
|---|---|
| **Must-fix:** H4 could not be decided. No condition gave a single grade, and comparisons written per question would make C2 win by construction. | Added C1g (single grade). Comparisons are now written per pair of definitions, before the questions or by a different author, with all four dimensions filled. The §8 rows are reworded. |
| The SEC example named no reference and overstated the "unauthorized" condition | It now names NIS2 Art. 6(6), notes the SEC's own reading of "unauthorized", and calls "series" a counting rule. |
| Group C under C0 can't be answered, and H3 was true by construction | Abstention is scored as correct. H3 is restated as adherence, with a §8 row for when models override the anchor. |
| The judge varied with the model being judged | A fixed two-vendor panel with a reported agreement rate. |
| Generation settings were not pinned | Pinned and recorded per model. |
| Traps were asserted, not measured | A trap check before the main run (as revised in round two). The B2 and P1 traps are marked doubtful. |
| B1's rubric penalized defensible answers | *must* is now "not an incident under NIS2"; FISMA accepts either reasoned conclusion. |
| B3's CVE sub-question could not be decided from the anchors | The sub-question is dropped. |
| The FISMA anchor's attribution was ambiguous | It cites the specific glossary entries and notes the other § 3552 variants. |
| The prior proposal was not cited | Cited in §2, with the collision with ADR-007 Phase 2. |
| Nits: C3 wording, keying by document, an unused FIPS 200 source, missing rubrics, B4's trap, SecID references in prompts, "about 30" | All addressed. |

Second-round findings, on the rewrite:

| Finding | Resolution |
|---|---|
| **Must-fix:** §2 misstated the prior proposal. Its relationship-layer framing was the original, which the accepted version revised. (The error came from a first-round quote.) | §2 now describes the accepted direction: a `reference` + glossary subtype, a dataset scan in Phase 1, and the resolver API in Phase 2. |
| **Must-fix:** the trap check would have moved every private item into group A | Group C is checked without the company framing. Items with no trap are rewritten or dropped, never moved. Spare items keep 10 per group, and the judge panel decides what counts as a trap answer. |
| The trap-check model shared a vendor with the main run | Two trap-check models from vendors not otherwise in the run, with the remaining bias stated. |
| Comparison authors could still see the questions | The comparison author sees only the pair of definitions. The C1g grade is part of the comparison file. |
| Items C1–C3 shared labels with conditions C1–C2 | Group C is renamed group P (private), with items P1–P3. |
| P1's abstention rule conflicted with §7 | Abstention means no definite answer. Stating an assumption and then answering is a guess. |
| B1's attribution | Each glossary entry is cited with its own source (§ 3552, or PL 113-283). |
| §8 had no row for comparisons adding nothing | Added. |
| The SEC release's hedges were dropped | "In general" is carried into §3 and the excluded example. |
