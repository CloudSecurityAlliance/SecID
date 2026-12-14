# Where SecID's data repositories should live: options analysis

**Date:** 2026-12-11
**Question:** Should the `SecID-Data-*` repositories live in `CloudSecurityAlliance-DataSets` rather than `CloudSecurityAlliance`? If so, how should the existing one move? This report tests the choice recorded in [`DECISIONS.md`](../../DECISIONS.md) (2026-12-11, decision 1) against the alternatives before anything moves.
**Answer:** Yes, on four conditions: move by GitHub transfer, adopt stable SecID-hosted URLs, tighten one DataSets org setting, and verify a short list of facts before the transfer.

## 1. Why the question matters

- The 2026-11-06 entry places every data repository in `CloudSecurityAlliance`. Issues #238–#272 plan about 35 of them.
- The 2026-12-11 decisions change that plan. The mirror forks are dropped; each country gets a repository by default; anchor authorities get their own. The likely count is about 12 public repositories now and several dozen once the major jurisdictions are crawled.
- Wherever they live, registry URLs point at them. Under Point Once those URLs are written once, so the location is cheapest to choose **before** more domains are wired in.

## 2. Facts (checked 2026-12-11)

| Fact | `CloudSecurityAlliance` | `CloudSecurityAlliance-DataSets` |
|---|---|---|
| GitHub plan | Free | Free |
| Repositories (public / private) | 60 / 22 | 3 / 17 (`SecID-Data` created 2026-12-11) |
| Members | 36 | 35 |
| Members in both orgs | 33 | 33 |
| Default member permission | read | read |
| Members may create public repositories | yes | yes |
| 2FA required | yes | yes |
| Installed GitHub Apps | Cloudflare Workers and Pages, DigitalOcean, Codex connector, Work360 reader | Codex connector, Work360 reader |
| SecID data already there | `SecID-Data-disa.mil` | `SecID-Data`, `SecID-Entity-Data`, `dataset-public-laws-regulations-standards` (and its private counterpart) |

**What the registry depends on today:**
- 696 links into `CloudSecurityAlliance/SecID-Data-disa.mil`, all in one generated file (`registry/control/mil/disa.json`).
- 1,020 interim links into `CloudSecurityAlliance-DataSets/dataset-public-laws-regulations-standards`.
- No data-repository names in SecID-Service, SecID-Server-API or SecID-Client-SDK.

**`SecID-Data-disa.mil` itself:** 0 stars, 0 forks, 2 open issues, 0 repository secrets, 0 rulesets, Pages off.

## 3. Criteria

1. **Clutter and findability:** can people find the program's code and specification among the data repositories?
2. **Access separation:** what a compromised token, app or careless change could reach.
3. **Automation:** how hard cross-repository workflows are, since an app installation and a fine-grained token each cover only one owner.
4. **Licensing safety:** the risk of licensed content becoming public.
5. **URL stability:** cost of the choice under Point Once, and whether it can be reversed.
6. **Governance:** program membership in `CSA-Internal-Governance/Charter/PROGRAMS.md` and ownership of the org.
7. **Cost and quotas.**

## 4. Options

### A. Stay in `CloudSecurityAlliance` (the 2026-11-06 plan)
- **For:**
  - No move is needed.
  - Everything sits in one place under the main brand.
  - Cross-repository automation stays within one org.
- **Against:**
  - Several dozen to 100 data repositories would outnumber the 82 code and specification repositories.
  - The program's code becomes hard to browse.
  - Every data-ingest app or token lives in the org whose merges deploy production.

### B. `CloudSecurityAlliance-DataSets` (recorded choice)
- **For:**
  - DataSets is already where CSA's datasets live, including the SecID data now being phased into `SecID-Data-*`.
  - Data repositories don't crowd out code.
  - Ingest apps and tokens can be granted to DataSets only, without access to SecID or SecID-Service.
  - Both orgs are on the same plan, and the Codex connector is installed in both.
- **Against:**
  - **People are barely separated.** 33 of about 36 members belong to both orgs, so the separation is real for apps and tokens but small for people.
  - **Automation will cross orgs.** A data repository opening registry PRs in SecID needs a GitHub App installed in both orgs, not a single fine-grained token.
  - **Licensed and public content share an org.** DataSets holds licensed private repositories next to public data, and members may create public repositories.
  - **The program spans two orgs**, which has to be recorded in governance.

### C. A new org dedicated to SecID data
- **For:**
  - The cleanest separation: no licensed private repositories alongside.
  - Settings can be tuned to public data only.
- **Against:**
  - Another org to administer, secure and staff.
  - It fragments CSA's data again; the existing public data in DataSets would have to follow or stay split.
  - Nothing it offers is unavailable in DataSets once DataSets' settings are tightened (condition 3 below).

### D. One large `SecID-Data` repository instead of many
- **For:**
  - One place.
  - Partial clone and sparse checkout let users fetch only what they need.
- **Against:**
  - The 2026-11-06 entry rejected this. History grows forever, and `git rm` does not reclaim space when a domain later needs to move out.
  - GitHub's repository-size guidance (keep repositories well under ~5 GB) would be reached.
  - It conflicts with the measure-then-place rule and with per-country cloning.
  - It doesn't answer the org question, only reduces the count.

### E. Somewhere other than GitHub (Hugging Face Datasets, GitLab, Codeberg, object storage)
- **For:**
  - Hugging Face is git-based, free for public data, served from a CDN and visible to AI developers.
  - Object storage has no repository-size limits.
- **Against:**
  - Decision 2 (2026-12-11) keeps GitHub as the storage and distribution layer.
  - It would split the program across platforms, and the review and CI tooling (Registry CI, Codex connector, branch rules) lives on GitHub.
  - Object storage loses git's proof of completeness and incremental refresh.
- Remains an option **later** for bulk snapshots, not as the primary store.

### F. Stable SecID-hosted URLs (complements any of A–E)
The registry would store `https://secid.cloudsecurityalliance.org/data/<path>`, and the SecID-Service Worker would redirect each request to the current `raw.githubusercontent.com/<org>/<repo>/<path>`, looked up from `index.csv`'s `host → data_repo`.
- **For:**
  - The org and repository choice becomes reversible.
  - A future move changes one mapping, not the registry.
- **Not a benefit: rate limits.** A redirect still sends each client to `raw.githubusercontent.com`, so per-item traffic stays subject to its rate limits. Keeping that traffic off GitHub would need a proxy-and-cache design: the Worker fetches the item, and Cloudflare's cache serves repeat requests. That is a different change with its own costs, and it is not assessed here. (Corrected after Codex review on #538.)
- **Against:**
  - Work in SecID-Service, a production repository.
  - Every per-item fetch gains a redirect.
  - A Worker outage affects the data links as well as resolution.

## 5. Assessment

| Criterion | A | **B** | C | D | E |
|---|---|---|---|---|---|
| Clutter and findability | ✗ | ✓ | ✓ | ✓ | ✓ |
| Access separation (apps and tokens) | ✗ | ✓ | ✓ | ✗ | ✓ |
| Access separation (people) | — | ~ (33 shared) | ✓ | — | ✓ |
| Automation | ✓ | ~ (App across orgs) | ~ | ✓ | ✗ |
| Licensing safety | ✓ | ~ (until settings tightened) | ✓ | ✓ | ✓ |
| URL stability | ✓ (no move) | ✓ if moved now | ✓ if moved now | ✗ (later splits) | ✗ |
| Governance overhead | ✓ | ~ | ✗ (new org) | ✓ | ✗ |
| Cost and quotas | ✓ | ✓ | ✓ | ~ (size) | ~ |

B gives the clutter and token-separation benefits at low cost, and it keeps all of CSA's datasets together. C improves on it only in people separation and licensing isolation. The first is marginal while the member lists overlap this much, and the second is achievable in DataSets with one setting. D and E fail the decisions already made. F is not an alternative to B but makes B (or any later move) reversible.

## 6. Recommendation: B, on four conditions

1. **Move by GitHub repository transfer,** not by re-creating the repository. Re-creating loses the issues and every redirect, and leaving the old repository in place splits SecID data across two orgs. A transfer keeps the name, history, tags (`v2026.01`, `v2026.04`, `v2026.07`), issues and stars, and GitHub redirects the old web and git URLs.
2. **Rewrite the links in the same change; don't rely on redirects.** Re-run `sync-disa-stigs.py` with the new base URL. Update its default `--data-repo` path and the documents that name the old location, including `SecID-Data-disa.mil`'s own README, `AGENTS.md` and `NOTICE`. Then check the live resolver.
3. **Tighten DataSets before it holds public SecID repositories next to licensed private ones:** restrict public-repository creation to org owners (`members_can_create_public_repositories: false`). The CI tier gate in the public laws repository stays the content-level control.
4. **Adopt option F.** It's a SecID-Service change, so it's a separate decision, but it's the reason this move should be the last one that rewrites registry URLs.

## 7. Verify before the transfer

- **Does `raw.githubusercontent.com` redirect after a transfer?** This only affects outside copies of old links, because the registry's links are rewritten. Check with `curl -I` on an old raw URL straight after the transfer.
- **What carries over:** repository secrets, Actions variables, webhooks and branch rules. `SecID-Data-disa.mil` has no secrets or rulesets today. Confirm its workflows (`Validate records`, CodeQL) run in the new org.
- **Org-level Actions policy in DataSets** allows the actions the repository uses.
- **No other repository** with the old name will be created in `CloudSecurityAlliance`; that would break GitHub's redirect.

## 8. Not verified, and limits

- GitHub's transfer behaviour for raw URLs, secrets and rulesets is from general knowledge and must be checked (§7).
- The membership figures are a point-in-time count of org members. Outside collaborators and team permissions were not examined.
- Repository counts for the long term are estimates; the index's measurement columns will replace them.
