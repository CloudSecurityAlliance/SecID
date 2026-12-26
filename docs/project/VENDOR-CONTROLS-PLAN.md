# Plan: vendor security controls, Cloudflare first, then 100+ vendors

**Status:** plan; not started. Crypto comes first, and this is the next workstream after it ([#639](https://github.com/CloudSecurityAlliance/SecID/issues/639)).
**Owner:** SecID governing agent.
**Date:** 2026-12-26.

## The question we answer

For any major product, a responsible person (or their AI) should be able to ask three questions and get a sourced answer:

- What security settings and capabilities does this product offer?
- Which can I use on my plan?
- How do I read or change each one: dashboard, API, CLI, Terraform, SDK or MCP?

Vendor facts only; never how any organisation has configured a product. The need, its requirements and its acceptance checks are in #639. This document is the how.

## Two kinds of source, and why this one needs every surface

SecID collects two kinds of data, and they are gathered differently:

- **A single primary source.** One authority publishes the complete, authoritative set, for example CVE or CWE. We retrieve that source. Other copies may help with history or provenance, but they add no coverage.
- **Assembled knowledge.** No single source is known to be complete. "Every security feature AWS offers" is an example. The API documentation may well list everything, but that is unverified. So we collect from **every** surface (docs, announcements, API description, SDKs, CLIs, MCP servers, infrastructure-as-code) and compare them.

For assembled knowledge, the comparison is a result in its own right, not just a check. The exposure matrix shows what is and is not covered on each surface, for example:
- a setting documented but missing from the API;
- an API option no MCP tool offers;
- a dashboard-only feature with no supported way to automate it that we could find.

That tells a practitioner what they can automate and audit, and it tells us where our coverage is thin.

**Gap reports are a deliverable.** We maintain a coverage report for each vendor, kept over time:
- for each pair of surfaces, what one supports and the other lacks. For example, settings in the API that the Terraform provider does not manage (a kind of gap seen in practice), MCP tools that reach only part of the API, and SDK methods missing for newer operations;
- what the web dashboard offers, as far as the documentation describes it (we do not sign in), against what can be automated;
- coverage percentages per surface and per product family, and how they change from release to release.

Comparing sources also flags possible discrepancies in the sources themselves, for verification: a setting the docs never mention, a plan table that disagrees with the API's annotation, a deprecated option still in an SDK. Some of these are intentional, such as an option kept for compatibility. Each finding is recorded with evidence from both sides, separating a confirmed absence from coverage we could not determine. Telling a vendor about one of these is a separate decision, made case by case, never automatic.

The collection will run as a set of **reusable internal workflows**, one per surface type, built once and reused for every vendor that has that surface (see "Generic adapters" below). They will live in SecID-Data-Tools.

## Where it fits

- **Existing repositories:** the cloud-provider data repositories already exist, one per provider, generated from one template ([DATA-HOSTING-RULES.md §3E](../reference/DATA-HOSTING-RULES.md), #573). 63 providers are listed, Cloudflare among them. This work fills them, inside their existing groups (API definitions, configuration rules, authorization model, and so on). Vendors outside that list get a repository from the same generator.
- **Three layers (ADR-010):**
  - **Registry:** only identity, resolution and disambiguation, meaning the names and links for a product's capabilities. The existing capability entries (for example `registry/capability/com/amazon/aws/iam.json`) are a model for *naming*, not for how much detail to put in the registry.
  - **Data:** descriptions, defaults, plans and the exposure matrix go in the private data repositories.
  - **Relationships:** equivalences across vendors belong to the relationship layer.
- **Identifiers:** a setting is registered only where the vendor gives it an enumerable identifier, such as an API setting ID or a documented setting name. Anything else stays in the data layer until it has a stable name.

## Sources for each vendor

Every surface is a source of settings in its own right. Each one is inventoried independently (see step 2).

| Surface | What it gives | Cloudflare (checked 2026-12-26) |
|---|---|---|
| **API description** (OpenAPI) | Operations and parameters; sometimes plan availability | [`cloudflare/api-schemas`](https://github.com/cloudflare/api-schemas), BSD-3-Clause. At revision `194ec6f` (2026-12-23): 4,159 operations, 1,558 of them with `x-cfPlanAvailability` |
| **Infrastructure as code** | Settings, valid values, resource and attribute names | [`terraform-provider-cloudflare`](https://github.com/cloudflare/terraform-provider-cloudflare), Apache-2.0. `terraform providers schema -json` dumps it, with no account needed |
| **MCP servers** | The tools an AI agent can call, with their input schemas | [`cloudflare/mcp-server-cloudflare`](https://github.com/cloudflare/mcp-server-cloudflare), Apache-2.0 |
| **Command-line tools** | Commands, subcommands and flags | `wrangler` in [`cloudflare/workers-sdk`](https://github.com/cloudflare/workers-sdk), and the [`cf` CLI](https://github.com/cloudflare/cf). Both are MIT OR Apache-2.0 |
| **SDKs** | Methods per operation | `cloudflare-python`, `-go` and `-typescript`, Apache-2.0. They are generated from the API description, so they are **not independent confirmation** of it |
| **Documentation** | What each setting does, defaults, recommendations, plan tables, dashboard paths, and settings that exist **only** in the dashboard | [`cloudflare/cloudflare-docs`](https://github.com/cloudflare/cloudflare-docs), CC-BY-4.0, about 1.5 GB of git. Also `developers.cloudflare.com/llms.txt` and `llms-full.txt` |
| **Announcements** | New and changed settings, and when | The changelog RSS and the blog RSS. The blog archive needs a slow crawl |
| **Independent views** | Which settings matter for security | Cloudflare's [Security Insights](https://developers.cloudflare.com/security/security-insights/), open-source scanners (Prowler). Licensed benchmarks such as CIS are linked to, never copied |

For Cloudflare, everything except the blog archive comes from git or a single file.

## The record for each setting

All of this goes in the data layer:

- **Native identifiers:** every name the setting carries on every surface (API setting ID, Terraform resource and attribute, CLI command, MCP tool, docs anchor), kept as each source writes it.
- **What it is:** description, options, default, the vendor's recommendation, and limits.
- **Availability:** the plans or add-ons that offer it, with the source of the claim.
- **Exposure matrix:** for each of dashboard, API, Terraform, CLI, MCP and SDK, one of:
  - *yes*, with the exact item;
  - *no*, meaning we checked and it is absent;
  - *unknown*.
- **How to check and change it**, on each surface that has it.
- **Sources:** a link to the vendor's own page for every claim. Docs take precedence over a derived source.
- **History:** first seen, last changed, and the changelog or blog entry that announced it.

## Steps (Cloudflare pilot)

0. **Surface card and permissions.** In the vendor's `SCOPE.md` / `index.csv`, record:
   - each surface's location, licence, size, update channel and revision;
   - **a permission decision for each source**, covering automated access, storage, transformation (including AI processing) and redistribution.

   A source with no decision is held as links only. Licensed benchmarks are links only.
1. **Collect.**
   - Clone or download each permitted repository and file, pinning the revision.
   - Fetch the RSS feeds.
   - Crawl the blog archive slowly, within the site's own limits.
   - A rendering service is used only for technical failures, such as a page that needs JavaScript or a generic tool block on a public page. It is never used for an explicit refusal, a CAPTCHA or a paywall.
2. **Inventory, from every surface independently.**
   - Extract candidate settings separately from each surface: the API description, Terraform, the CLIs, the MCP servers, the SDKs, the docs (setting names in headings, settings tables and dashboard instructions), the announcements and the independent views.
   - Reconcile them into one list with **explicit many-to-many mappings**. Never join on a shared ID alone, because names, nesting and scope differ between surfaces.
   - Keep every unmatched candidate. A docs-only setting is a finding, not noise.
3. **Enrich, then classify.**
   - Join each candidate to its documentation first.
   - Then decide security relevance under CLASSIFY.md's broad scope test. Settings for retention, sharing, inheritance, logging and defaults count.
   - Start with rules, then a model checked on a sample by a frontier model.
   - Excluded candidates are kept, each with a reason, and a sample of the exclusions is audited for false negatives.
4. **Extract details.** For each setting, pull its description, options, default, recommendation, plan table and dashboard path from its docs pages.
5. **Exposure matrix.** Fill the matrix from the reconciled mappings. Unclear matches are *unknown*, never guesses.
6. **Measure, then publish.**
   - **Recall:** build an **independent answer key**, stratified by product family and by surface. It comes from the vendor's documentation **plus** an independent sample of candidates found only on one surface (API, Terraform, CLI or MCP), so settings that are not documented are measured too. Measure recall (how many real settings we found) separately from precision and field accuracy (whether what we hold is right).
   - **Coverage:** every product family in the docs navigation must be covered or explained.
   - **#639's checks:**
     - every Security Insights setting is found, or the gap is explained;
     - a recent launch such as the OHTTP Gateway is found with its plan requirement.
   - **Publish:** registry names and links, SecID-Links lists, and the private data.
7. **Refresh.**
   - Watch every surface that was inventoried: API description, Terraform, CLIs, MCP servers, SDKs, docs, feeds and scanners.
   - Diff each change against the inventory. New and changed settings go into a "what's new" list and back through steps 2–6.
   - Removals, renames and deprecations are recorded explicitly, with the date and the source. A setting gone from every surface is marked *withdrawn*, not deleted, and a rename keeps the old name as an alias.
   - Rebuild the whole inventory periodically, so drift a watcher missed is caught.

**Success test:** an analyst or an AI asks, for example, "which Cloudflare security settings need an Enterprise plan, and can I set them with Terraform?" or "what changed this month?", and gets the answer from primary sources.

## Scaling to 100+ vendors

1. **Order (decided 2026-12-26):**
   1. **Cloudflare.** It is the easy case, it is one of the most widely used edge and security platforms, and SecID runs on it.
   2. **AWS's matching services:** CloudFront, Route 53 and the other edge, DNS and network-protection services that do the same jobs as Cloudflare. This tests the method on a second vendor in the same domain, where comparable capabilities should exist (each is still mapped independently).
   3. **The top three clouds, in full:** Amazon, Microsoft and Google.
   4. **Outward:** the other cloud providers in §3E, and especially the **identity providers** (Okta, Microsoft Entra ID, Google, Ping, Auth0 and others), alongside the major SaaS, developer-platform and security vendors, ranked by use and security relevance.

   Together these give the foundation: the edge, the clouds and identity.
2. **Surface cards first.** Do step 0 for every vendor before collecting from any of them. The cards show the cost:
   - **Git-first vendors** (docs and API description in public repositories, as with Cloudflare) are fast and put no load on the vendor's site.
   - **API-description-only vendors** need their docs collected.
   - **Docs-only vendors** are the slowest. Their inventory comes from the docs, so the independent views and the recall answer key matter most for them.
3. **Generic adapters, built once and tested on Cloudflare first:**
   - an OpenAPI reader;
   - a Terraform schema dumper (`registry.terraform.io` lists thousands of providers). Provider plugins are executables, so the dump runs sandboxed: no credentials and no network beyond the download;
   - Pulumi and CloudFormation readers;
   - a CLI help-tree walker, sandboxed, no credentials, `--help` only;
   - an MCP tool-list reader. It reads the tool definitions from source; any MCP server run locally is sandboxed with no credentials;
   - a docs collector (git, then `llms.txt`, then a slow sitemap crawl);
   - a settings extractor for docs;
   - a feed watcher.
4. **Check the method at each stage before moving on.** At each step of the order, fix the adapters and models, then move on. Reconcile the existing AWS, Azure and Google Cloud capability entries when those vendors are reached. Before the outward stage, try one docs-only vendor, so the slowest shape is tested early.
5. **Quality bar.** Recall and accuracy are both measured against the answer key per vendor. An extraction step runs unattended only after it holds the data program's 95% bar on both.

## Rules that apply

- **Vendor facts only.** No customer configurations, no logging in to vendor dashboards, no vendor tools run with credentials, no telemetry.
- **Polite collection.** Git and machine-readable files first. Crawl slowly. Never go past an explicit refusal, a CAPTCHA or a paywall.
- **Permission before ingestion.** Every source has a recorded decision covering access, storage, transformation and redistribution before it is processed. Attribution is kept for CC-BY sources.
- **Primary sources.** A Terraform provider or scanner can help find settings. A claim about what a setting does, its default or its plan must link to the vendor's own documentation.
- **Coverage gaps are stated.** A setting missing from Terraform or the API does not prove it is absent from the dashboard. The matrix says *unknown* and the gap list explains it.

## Open questions

These are decided as the work starts:
- the shape of the SecID names for products and settings;
- how to store the exposure matrix in the §3E layout;
- the extraction and classification models;
- what to do where a capability list is shown only to signed-in accounts. The default is to read the open-source definitions instead and record the gap.
