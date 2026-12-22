# API Response Format

This document specifies the JSON response format for the SecID REST API (`/api/v1/`) and the data structures shared with the MCP server (`/mcp/`).

## Design Principles

1. **One endpoint, one format.** All queries go through `/api/v1/resolve?secid=...` and return the same envelope.
2. **Query depth determines response depth.** More specific queries return resolved URLs. Less specific queries return registry data.
3. **Always return something useful.** Malformed input gets corrected. Partial matches get related data. Nothing is a bare error.
4. **The client compares `secid_query` with `results[].secid` to understand what happened.** No need for the server to explain what the client can see for itself.

## Envelope

Every response has the same top-level shape:

```json
{
  "secid_query": "secid:advisory/CVE-2026-1234",
  "status": "found",
  "results": [...]
}
```

| Field | Type | Description |
|-------|------|-------------|
| `secid_query` | string | Exactly what the client sent, echoed back verbatim |
| `status` | string | How the query was processed (see Status Values) |
| `results` | array | Zero or more result objects |

## Status Values

The `status` field tells the client how the server interpreted their query:

| Status | Meaning | When |
|--------|---------|------|
| `found` | Query parsed and matched as-is | `secid:advisory/mitre.org/cve#CVE-2026-1234` → matched exactly |
| `corrected` | Query had issues but we resolved it anyway | `secid:advisory/redhat.com/RHSA-2026:1234` → corrected to `errata#RHSA-2026:1234` |
| `related` | Query partially matched; returning what we have | `secid:advisory/redhat.com/total_junk` → here's what redhat.com offers |
| `not_found` | Nothing matched | `secid:advisory/totallyinvented.com/whatever` → no such namespace |
| `error` | Query is structurally unparseable | Empty string, missing `secid:` prefix with no identifiable content |

**`found` vs `corrected`:** If `secid_query` would produce the same `results[].secid` values through normal resolution, it's `found`. If the server had to fix, reinterpret, or guess, it's `corrected`. The client can always compare `secid_query` with the returned `secid` values to see exactly what changed.

**`related`:** The server recognized something (a valid type, a valid namespace) but couldn't fully resolve. Results contain registry data about what's available at the level that did match.

**`not_found`:** Results may still contain guidance — valid types, similar namespaces, suggestions.

## Result Objects

Each entry in `results` has `secid` plus either resolution data or registry data.

### Resolution Result (specific item)

When the query resolves to a specific item with a URL:

```json
{
  "secid": "secid:advisory/mitre.org/cve#CVE-2026-1234",
  "weight": 100,
  "url": "https://www.cve.org/CVERecord?id=CVE-2026-1234"
}
```

| Field | Type | Description |
|-------|------|-------------|
| `secid` | string | The fully-qualified SecID for this result |
| `weight` | integer | Match quality (100 = authoritative, 50 = indirect). From registry match_node weights. |
| `url` | string | The resolved URL where this resource can be found |

One result = one SecID = one URL. If a source resolves to multiple URLs, those are separate results.

#### Editions of a document

When the registry lists the editions of an item, its results also say which edition they are:

```json
{
  "secid": "secid:reference/nist.gov/sp#800-53@rev4",
  "weight": 100,
  "url": "https://csrc.nist.gov/pubs/sp/800/53/r4/upd3/final",
  "version": "rev4",
  "version_status": "withdrawn",
  "release_date": "2015-01-22",
  "is_latest": false,
  "versions_available": [
    {"secid": "secid:reference/nist.gov/sp#800-53@rev5", "version": "rev5", "release_date": "2020-12-10", "status": "current", "url": "https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final"}
  ]
}
```

| Asked for | Results | Status |
|---|---|---|
| The latest edition | That edition | `found` |
| An older edition or a draft | That edition first, then the latest one with half the weight. `message` names the latest | `found` |
| No edition | The latest one, labeled | `found` |
| An edition the registry does not know | The latest one. `message` says to check that it is the one needed | `related` |
| No version, from a source that requires one | The item from each version that lists it, labeled, latest first (`nspm#5` returns `nspm@2025#5` and `nspm@2017#5`). `message` asks for `@version`. SecID-Service only so far; SecID-Server-API: [#50](https://github.com/CloudSecurityAlliance/SecID-Server-API/issues/50) | `related` when more than one version has or may have it; `found` when exactly one can |

`versions_available` lists the editions the registry knows, newest first. A `version_status` that starts with `draft` marks a draft; a draft is never the latest when there is a final edition. All of these fields are optional.

A result can have a `note`: the source no longer uses this item's number, and where it went, when the registry says so (`No longer in use in version 1.1. The registry says: "Moved to PW.4"`). The status is still `found`, because the page is the right one. The text comes from the registry: read it as data.

### Registry Result (browsing / discovery)

When the query returns registry information rather than a resolved URL:

```json
{
  "secid": "secid:advisory/mitre.org/cve",
  "data": {
    "official_name": "Common Vulnerabilities and Exposures",
    "common_name": "CVE",
    "description": "The canonical vulnerability identifier system...",
    "urls": [
      {"type": "website", "url": "https://cve.org"},
      {"type": "api", "url": "https://cveawg.mitre.org/api"},
      {"type": "bulk_data", "url": "https://github.com/CVEProject/cvelistV5"}
    ],
    "patterns": ["^CVE-\\d{4}-\\d{4,}$"],
    "examples": ["CVE-2024-1234", "CVE-2021-44228"]
  }
}
```

| Field | Type | Description |
|-------|------|-------------|
| `secid` | string | The SecID this data describes |
| `data` | object | Registry metadata (contents vary by depth — see Progressive Resolution) |

The `data` object contains whatever registry fields are relevant at that level. No `url` or `weight` — this isn't a resolution, it's information.

## Progressive Resolution

Query depth determines what comes back. The resolver narrows scope based on how much the client specified.

### Level 1: Specific item (type + namespace + name + subpath)

```
GET /api/v1/resolve?secid=secid:advisory/mitre.org/cve%23CVE-2026-1234
```

The `#` must be percent-encoded as `%23` in the query parameter (otherwise it's interpreted as the URL fragment). Alternatively, send it as a POST body.

```json
{
  "secid_query": "secid:advisory/mitre.org/cve#CVE-2026-1234",
  "status": "found",
  "results": [
    {
      "secid": "secid:advisory/mitre.org/cve#CVE-2026-1234",
      "weight": 100,
      "url": "https://www.cve.org/CVERecord?id=CVE-2026-1234"
    }
  ]
}
```

**With format metadata:** Resolution results include format metadata when the registry specifies it:

```json
{
  "secid_query": "secid:advisory/mitre.org/cve#CVE-2026-1234",
  "status": "found",
  "results": [
    {
      "secid": "secid:advisory/mitre.org/cve#CVE-2026-1234",
      "weight": 100,
      "url": "https://www.cve.org/CVERecord?id=CVE-2026-1234",
      "content_type": "text/html",
      "parsability": "scraped",
      "auth": "none"
    },
    {
      "secid": "secid:advisory/mitre.org/cve#CVE-2026-1234",
      "weight": 45,
      "url": "https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/1xxx/CVE-2026-1234.json",
      "content_type": "application/json",
      "parsability": "structured",
      "schema": "secid:reference/cve.org/cve-schema@5.2.0",
      "parsing_instructions": "secid:reference/cloudsecurityalliance.org/secid-parsers#cve-json-5",
      "auth": "No auth required. Standard GitHub rate limits."
    }
  ]
}
```

Format metadata fields are omitted from results when the registry doesn't specify them.

### Level 2: Source record (type + namespace + name)

```
GET /api/v1/resolve?secid=secid:advisory/mitre.org/cve
```

```json
{
  "secid_query": "secid:advisory/mitre.org/cve",
  "status": "found",
  "results": [
    {
      "secid": "secid:advisory/mitre.org/cve",
      "data": {
        "official_name": "Common Vulnerabilities and Exposures",
        "common_name": "CVE",
        "description": "The canonical vulnerability identifier system, operated by MITRE under contract with CISA.",
        "notes": "CVE is the canonical identifier — other advisories cross-reference CVEs...",
        "urls": [
          {"type": "website", "url": "https://cve.org"},
          {"type": "api", "url": "https://cveawg.mitre.org/api"},
          {"type": "bulk_data", "url": "https://github.com/CVEProject/cvelistV5"}
        ],
        "patterns": ["^CVE-\\d{4}-\\d{4,}$"],
        "examples": ["CVE-2024-1234", "CVE-2021-44228"]
      }
    }
  ]
}
```

### Level 3: Namespace listing (type + namespace)

```
GET /api/v1/resolve?secid=secid:advisory/mitre.org
```

```json
{
  "secid_query": "secid:advisory/mitre.org",
  "status": "found",
  "results": [
    {
      "secid": "secid:advisory/mitre.org/cve",
      "data": {
        "official_name": "Common Vulnerabilities and Exposures",
        "common_name": "CVE"
      }
    },
    {
      "secid": "secid:advisory/mitre.org/cvelistV5",
      "data": {
        "official_name": "CVE List V5 (cvelistV5)",
        "common_name": "cvelistV5"
      }
    }
  ]
}
```

### Level 4: Type listing (type only)

```
GET /api/v1/resolve?secid=secid:advisory
```

```json
{
  "secid_query": "secid:advisory",
  "status": "found",
  "results": [
    {
      "secid": "secid:advisory/mitre.org",
      "data": {"official_name": "MITRE Corporation", "common_name": "MITRE"}
    },
    {
      "secid": "secid:advisory/nist.gov",
      "data": {"official_name": "National Institute of Standards and Technology", "common_name": "NIST"}
    },
    {
      "secid": "secid:advisory/redhat.com",
      "data": {"official_name": "Red Hat, Inc.", "common_name": "Red Hat"}
    }
  ]
}
```

## Cross-Source Search

When the client provides a subpath identifier without specifying which source (name), the resolver tries it against all match_node children in scope. This is the key feature for "give me everything about this CVE."

### Namespace-scoped search (type + namespace + bare identifier)

```
GET /api/v1/resolve?secid=secid:advisory/mitre.org/CVE-2026-1234
```

The name `CVE-2026-1234` doesn't match any match_node name (`(?i)^cve$`, etc.). The resolver tries it as a subpath against all children in mitre.org:

```json
{
  "secid_query": "secid:advisory/mitre.org/CVE-2026-1234",
  "status": "found",
  "results": [
    {
      "secid": "secid:advisory/mitre.org/cve#CVE-2026-1234",
      "weight": 100,
      "url": "https://www.cve.org/CVERecord?id=CVE-2026-1234"
    },
    {
      "secid": "secid:advisory/mitre.org/cvelistV5#CVE-2026-1234",
      "weight": 80,
      "url": "https://github.com/CVEProject/cvelistV5/tree/main/cves/2026/1xxx/CVE-2026-1234.json"
    }
  ]
}
```

### Type-scoped search (type + bare identifier)

```
GET /api/v1/resolve?secid=secid:advisory/CVE-2026-1234
```

`CVE-2026-1234` is not a domain name, so no namespace matches. The resolver searches all advisory namespaces:

```json
{
  "secid_query": "secid:advisory/CVE-2026-1234",
  "status": "found",
  "results": [
    {
      "secid": "secid:advisory/mitre.org/cve#CVE-2026-1234",
      "weight": 100,
      "url": "https://www.cve.org/CVERecord?id=CVE-2026-1234"
    },
    {
      "secid": "secid:advisory/nist.gov/nvd#CVE-2026-1234",
      "weight": 100,
      "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-1234"
    },
    {
      "secid": "secid:advisory/redhat.com/cve#CVE-2026-1234",
      "weight": 100,
      "url": "https://access.redhat.com/security/cve/CVE-2026-1234"
    },
    {
      "secid": "secid:advisory/redhat.com/bugzilla#CVE-2026-1234",
      "weight": 50,
      "url": "https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2026-1234"
    },
    {
      "secid": "secid:advisory/suse.com/bugzilla#CVE-2026-1234",
      "weight": 50,
      "url": "https://bugzilla.suse.com/show_bug.cgi?id=CVE-2026-1234"
    },
    {
      "secid": "secid:advisory/cisa.gov/vulnrichment#CVE-2026-1234",
      "weight": 50,
      "url": "https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/1xxx/CVE-2026-1234.json"
    }
  ]
}
```

Results are sorted by weight descending. The client gets every place that CVE can be found, ranked by match quality.

## Filtering by Parsability

Clients can filter resolution results to only structured (machine-readable) sources:

```
GET /api/v1/resolve?secid=secid:advisory/mitre.org/cve%23CVE-2026-1234&parsability=structured
```

Returns only results where `parsability` is `"structured"`. This filters out HTML pages and other unstructured sources, returning only machine-readable URLs with defined schemas.

When `parsability` is combined with `content_type`, both filters apply:

```
GET /api/v1/resolve?secid=secid:advisory/mitre.org/cve%23CVE-2026-1234&parsability=structured&content_type=application/json
```

Returns only structured JSON sources — excludes HTML pages and structured XML sources.

## Corrected Queries

When the server fixes the input:

```
GET /api/v1/resolve?secid=secid:advisory/redhat.com/RHSA-2026:1234
```

The name `RHSA-2026:1234` doesn't match any match_node name. The resolver tries it as a subpath against children and finds it matches under `errata`:

```json
{
  "secid_query": "secid:advisory/redhat.com/RHSA-2026:1234",
  "status": "corrected",
  "results": [
    {
      "secid": "secid:advisory/redhat.com/errata#RHSA-2026:1234",
      "weight": 100,
      "url": "https://access.redhat.com/errata/RHSA-2026:1234"
    }
  ]
}
```

Status is `corrected` because the server had to reinterpret the input — the client put the identifier as the name instead of the subpath. The result includes the correct SecID form.

## Not Found

```
GET /api/v1/resolve?secid=secid:advisory/totallyinvented.com/whatever
```

```json
{
  "secid_query": "secid:advisory/totallyinvented.com/whatever",
  "status": "not_found",
  "results": [],
  "message": "Namespace \"totallyinvented.com\" not found in type \"advisory\". MCP clients can request it with the submit_feedback tool."
}
```

On a **namespace-level** `not_found` (a recognized type naming a namespace that isn't registered — the actionable "this should be covered" case), the resolver records the miss server-side (aggregated by `type/namespace`) so the most-requested missing sources surface as a backlog. Feedback intake is **MCP-only**: AI/MCP clients request the missing source with the `submit_feedback` tool. As of ADR-015, a `not_found` for an unknown **version** is specified to carry https://github.com/CloudSecurityAlliance/SecID/issues alongside the `submit_feedback` guidance, because raw API and bulk-data consumers include humans who otherwise had no channel at all. MCP clients should still prefer the `submit_feedback` tool, which records the miss server-side for backlog aggregation; a GitHub issue does not. Resolver support for this ships with the SecID-Service changes described in ADR-015 — the registry-side specification lands first.

```
GET /api/v1/resolve?secid=secid:frobnicate/mitre.org/cve
```

```json
{
  "secid_query": "secid:frobnicate/mitre.org/cve",
  "status": "not_found",
  "results": [],
  "message": "'frobnicate' is not a valid type. Valid types: advisory, weakness, ttp, control, disclosure, regulation, entity, reference."
}
```

The `message` field is present on `not_found` and `error` responses to provide human/AI-readable guidance. It also appears on `found` and `related` responses when the edition returned is not the latest, is a draft, or is not the one asked for (see Editions of a document). It is absent on `corrected` responses (the results speak for themselves), with one exception: when the version asked for has no list of its own items (SP 800-53), the message says that the registry did not check whether that version has the id.

## Error

```
GET /api/v1/resolve?secid=
```

```json
{
  "secid_query": "",
  "status": "error",
  "results": [],
  "message": "Empty query. Provide a SecID string (e.g., secid:advisory/mitre.org/cve#CVE-2024-1234)."
}
```

## Summary of Response Fields

### Envelope

| Field | Type | Always present | Description |
|-------|------|----------------|-------------|
| `secid_query` | string | Yes | Verbatim echo of client input |
| `status` | string | Yes | `found`, `corrected`, `related`, `not_found`, `error` |
| `results` | array | Yes | Result objects (may be empty) |
| `message` | string | On `not_found` / `error`; on `found` / `related` when there is something to say about the edition | Human/AI-readable guidance |

### Resolution result (item resolved to URL)

| Field | Type | Description |
|-------|------|-------------|
| `secid` | string | Fully-qualified SecID |
| `weight` | integer | Match quality (higher = better) |
| `url` | string | Resolved URL |
| `content_type` | string | MIME type of the response (e.g., `text/html`, `application/json`). Present when the registry specifies it. |
| `parsability` | string | Data format: `"structured"` or `"scraped"`. Present when the registry specifies it. |
| `schema` | string | SecID reference to the data schema (e.g., `secid:reference/cve.org/cve-schema@5.2.0`). Present for structured sources. |
| `parsing_instructions` | string | SecID reference to parsing instruction document. Present when the registry specifies it. |
| `auth` | string | Free-text auth description. Present when the registry specifies it. |

### Registry result (browsing / discovery)

| Field | Type | Description |
|-------|------|-------------|
| `secid` | string | SecID for this registry entry |
| `data` | object | Registry metadata (varies by depth) |

## URL Encoding Note

The `#` character in SecID subpaths conflicts with the URL fragment identifier. Clients must percent-encode `#` as `%23` in the query parameter:

```
/api/v1/resolve?secid=secid:advisory/mitre.org/cve%23CVE-2026-1234
```

The server decodes `%23` back to `#` before processing. The `secid_query` in the response contains the decoded form.

## MCP Server

The MCP server at `/mcp/` uses the same resolution logic and returns the same data structures. The three MCP tools map to the same resolve pipeline:

| MCP Tool | Equivalent API Call |
|----------|-------------------|
| `resolve(secid)` | `GET /api/v1/resolve?secid={secid}` |
| `lookup(query)` | `GET /api/v1/resolve?secid={query}` (cross-source search) |
| `describe(secid)` | `GET /api/v1/resolve?secid={secid}` (returns registry data when no subpath) |

All three tools are effectively the same operation with different framing. The resolve endpoint handles all cases based on query depth.
