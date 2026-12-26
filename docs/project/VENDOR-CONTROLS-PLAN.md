# Plan: vendor security controls, Cloudflare first, then 100+ vendors

**Status:** plan; not started. Crypto comes first. This is the next workstream after it ([#639](https://github.com/CloudSecurityAlliance/SecID/issues/639)).
**Owner:** SecID governing agent.
**Date:** 2026-12-26.

## The question we answer

For any major product, a responsible person (or their AI) should be able to ask these questions and get a sourced answer for each setting:

- What security settings and capabilities does this product offer?
- Which of them can I use on my plan?
- How do I read or change each one: dashboard, API, CLI, Terraform, SDK or MCP?

We publish vendor facts only, never how any organisation has configured a product.

The need, its requirements and its acceptance checks are in #639. This document is the how.

## What we collect for each vendor

Each item is collected from the surfaces where the vendor publishes it. In order of preference:

| Surface | What it gives | Cloudflare source (checked 2026-12-26) |
|---|---|---|
| **API description** (OpenAPI) | Every operation and its parameters. Often plan availability (`x-cfPlanAvailability` on 1,558 of 4,160 operations) | [`cloudflare/api-schemas`](https://github.com/cloudflare/api-schemas), BSD-3-Clause |
| **Infrastructure as code** | Machine-readable settings, valid values, resource and attribute names | [`terraform-provider-cloudflare`](https://github.com/cloudflare/terraform-provider-cloudflare), Apache-2.0. `terraform providers schema -json` dumps it, with no account needed |
| **MCP servers** | The tools an AI agent can call, with their input schemas | [`cloudflare/mcp-server-cloudflare`](https://github.com/cloudflare/mcp-server-cloudflare), Apache-2.0 |
| **Command-line tools** | Commands, subcommands and flags | `wrangler`, in [`cloudflare/workers-sdk`](https://github.com/cloudflare/workers-sdk), Apache-2.0. The newer `cf` CLI is to be located in step 0 |
| **SDKs** | Methods per operation | `cloudflare-python`, `-go` and `-typescript`, Apache-2.0. Generated from the OpenAPI description, so they are **not independent confirmation** of it |
| **Documentation** | What each setting does, defaults, recommendations, plan tables, dashboard paths | [`cloudflare/cloudflare-docs`](https://github.com/cloudflare/cloudflare-docs), **CC-BY-4.0**, about 1.5 GB of git. Also `developers.cloudflare.com/llms.txt` and `llms-full.txt` (74 MB) |
| **Announcements** | New and changed settings, and when | The changelog RSS (10.8 MB) and the blog RSS. The blog archive is the one part that needs a polite crawl |
| **Independent views** | Which settings matter for security | Cloudflare's [Security Insights](https://developers.cloudflare.com/security/security-insights/) list, open-source scanners (Prowler), CIS Benchmarks where they exist |

For Cloudflare, everything except the blog archive comes from git or a single file. **No site crawling is needed for the core data.**

## The output for each setting

One record per setting:

- **Identity:** a SecID such as `secid:capability/cloudflare.com/<product>#<setting>`, following the existing AWS, Azure and Google Cloud capability entries (for example `registry/capability/com/amazon/aws/iam.json`).
- **What it is:** the description, options, default, the vendor's recommendation, and limits.
- **Availability:** the plans or add-ons that offer it, with the source of that claim.
- **Exposure matrix:** for each of dashboard, API, Terraform, CLI, MCP and SDK, either *yes* (with the exact operation, resource, command or tool), *no* (we checked and it is absent), or *unknown*.
- **How to check and change it**, on each surface that has it.
- **Sources:** a link to the vendor's own page for every claim. Docs take precedence over a derived source.
- **History:** first seen, last changed, and the changelog or blog entry that announced it.

Where it lives:
- **Public:** the registry and SecID-Links hold the identities and links only.
- **Private:** a `SecID-Data-<vendor>` repository holds the full records, the exposure matrix and the extracted docs.
- **Tooling:** SecID-Data-Tools.

## Steps (Cloudflare pilot)

0. **Surface card.** Record which of the surfaces above exist, with their licences, sizes and update channels, in the vendor's `SOURCE.md`. Locate the `cf` CLI. Decide whether listing the remote MCP servers' tools needs an account. If it does, read the tool definitions from the source repository instead.
1. **Collect.** Clone or download each repository and file, recording the commit or version. Fetch the RSS feeds. Crawl the blog archive politely, or through Firecrawl if it is blocked (within the spending grant).
2. **Inventory.** Build the list of candidate settings from the OpenAPI description and the Terraform schema, joined on the setting ID. Each candidate records which surfaces name it.
3. **Security relevance.** Decide which candidates are security or security-adjacent settings, under CLASSIFY.md's broad scope test:
   - start with rules (names, docs sections, the Security Insights list);
   - then a model, run on a small sample checked by a frontier model;
   - keep the excluded candidates too, each with the reason for excluding it.
4. **Join the docs.** Map each setting to its documentation pages, using the docs repository's cross-references and the OpenAPI links. From those pages, extract the description, options, default, recommendation, plan table and dashboard path.
5. **Exposure matrix.** For each setting, find its API operation, Terraform resource and attribute, CLI command, MCP tool and SDK method. When a match is unclear, record *unknown*; never guess.
6. **Publish.** Add the registry capability entries, the SecID-Links lists and the private data repository. Check them against #639's acceptance checks:
   - every Security Insights setting is found, or the gap is explained;
   - a recent launch such as the OHTTP Gateway is found with its plan requirement.
7. **Refresh.** Watch for new OpenAPI commits, Terraform releases, docs commits and both RSS feeds. Diff each change against the previous inventory. New or changed settings go into a "what's new" list and are re-run through steps 3–6.

The success test comes from ADR-007. An analyst (or an AI) can ask questions such as:
- "Which Cloudflare security settings need an Enterprise plan, and can I set them with Terraform?"
- "What changed this month?"

The answers come back from primary sources.

## Scaling to 100+ vendors

1. **Vendor list.** Start from the registry's entity records (cloud and AI providers, #519) and the existing capability entries. Add the major SaaS, identity, edge, developer-platform and security vendors. Rank them by how widely they are used and by security relevance.
2. **Surface cards first.** Run step 0 for every vendor before collecting from any of them. A card is cheap to make and shows what each vendor will cost:
   - **Git-first vendors** (docs and API description in public repositories, as with Cloudflare) are fast and put no load on the vendor's site.
   - **API-description-only vendors** need their docs crawled.
   - **Docs-only vendors** are the slowest, and are where the independent views matter most.
3. **Generic adapters, built once.** Each is reused for every vendor, and each is tested on Cloudflare first:
   - an OpenAPI reader;
   - a Terraform schema dumper (`registry.terraform.io` lists thousands of providers, so this one tool covers most vendors);
   - a Pulumi and CloudFormation reader;
   - a CLI help-tree walker, run in a sandbox with no credentials, `--help` only;
   - an MCP tool-list reader;
   - a docs collector (git first, then `llms.txt`, then a polite sitemap crawl);
   - a feed watcher.
4. **Pilot breadth before rollout.** After Cloudflare, pilot about five vendors of different shapes: AWS (existing entries to reconcile), GitHub, Okta, Microsoft 365 and one docs-only vendor. Fix the adapters and the model, then roll out in ranked order.
5. **Answer key.** Hand-check about 50 settings per pilot vendor against the vendor's docs. Hold the 95% bar set for the data work before an extraction step runs unattended.

## Rules that apply

- **Vendor facts only.**
  - No customer configurations.
  - No logging in to vendor dashboards.
  - No running vendor tools with credentials.
  - No telemetry.
- **Polite fetching (B17):**
  - git and machine-readable files first;
  - then crawl slowly, and use Firecrawl for blocked public pages within the spending grant;
  - never go past a refusal, a CAPTCHA or a paywall.
- **Licences.** Record each source's licence and keep its attribution. Cloudflare's docs are CC-BY-4.0, so we attribute them. Its code repositories are Apache-2.0 or BSD.
- **Primary sources.** A Terraform provider or scanner can help find settings. A claim about what a setting does, its default or its plan must link to the vendor's own documentation.
- **Coverage gaps are stated.** A missing entry in Terraform or the API does not prove a setting is absent from the dashboard. The matrix says *unknown* and the gap list explains it.

## Open questions

- **For the agent (decided as the work starts):**
  - the shape of the SecID names for products and settings;
  - how to store the exposure matrix;
  - the security-relevance model;
  - which five vendors to pilot.
- **For Kurt, only if step 0 finds it is needed:** some vendors expose their MCP tool lists, or plan tables, only to a signed-in account. Should SecID hold a free vendor account used only to read published capability lists? The default is no: we read the open-source definitions instead, and record the gap.
