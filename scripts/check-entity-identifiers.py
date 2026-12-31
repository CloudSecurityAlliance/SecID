#!/usr/bin/env python3
"""Check the PURLs and CPEs that entity records carry for their products.

An entity product node may list the standard identifiers that name the same
software or service (#650):

    "data": {
      "purl": ["pkg:github/openssl/openssl", "pkg:deb/debian/openssl"],
      "cpe":  ["cpe:2.3:a:openssl:openssl:*:*:*:*:*:*:*:*"]
    }

They let a user who arrives with a PURL from an SBOM, or a CPE from a scanner,
find the SecID entity. They name the product, not a release: version ranges
belong in the data repositories, next to the claims they qualify. So:

- ``purl`` and ``cpe`` are arrays of unique, non-empty strings.
- A PURL starts ``pkg:<type>/``, has a lower-case type and a name, and carries
  no ``@version``. A literal ``@`` in a PURL is always a version separator;
  an npm scope is percent-encoded (``pkg:npm/%40scope/name``).
- A CPE is a CPE 2.3 formatted string: ``cpe:2.3:`` then a part (``a``, ``o``,
  ``h``) and ten more colon-separated components, 13 in all, with the version
  component ``*`` (any) or ``-`` (not applicable).

Only entity files are checked; the fields mean nothing on other types, and a
non-entity file that carries them fails, so they cannot drift there unnoticed.

Usage:
    python3 scripts/check-entity-identifiers.py            # check registry/
    python3 scripts/check-entity-identifiers.py PATH ...   # check specific files
    python3 scripts/check-entity-identifiers.py --self-test

Exit status: 0 clean, 1 violations found.
"""
import json
import re
import sys
from pathlib import Path

REGISTRY = Path(__file__).resolve().parent.parent / "registry"
FIELDS = ("purl", "cpe")

PURL_HEAD = re.compile(r"^pkg:([a-z][a-z0-9.+-]*)/(.+)$")
# Split a CPE 2.3 formatted string on colons not escaped by a backslash.
# An escaped backslash before a colon (\\:) is a literal backslash then a separator.
CPE_SPLIT = re.compile(r"(?<!\\)(?:\\\\)*:")


def split_cpe(s):
    parts, start = [], 0
    for m in CPE_SPLIT.finditer(s):
        end = m.end() - 1          # position of the separating colon
        parts.append(s[start:end])
        start = m.end()
    parts.append(s[start:])
    return parts


def purl_problem(p):
    m = PURL_HEAD.match(p)
    if not m:
        return "not a PURL (expected pkg:<lower-case type>/<name>)"
    rest = m.group(2).split("#", 1)[0].split("?", 1)[0]
    if "@" in rest:
        return "carries a version (drop @...; versions belong in the data rows)"
    if not rest.strip("/") or rest.endswith("/"):
        return "has no name"
    if any(c.isspace() for c in p):
        return "contains whitespace"
    return None


def cpe_problem(c):
    if not c.startswith("cpe:2.3:"):
        return "not a CPE 2.3 formatted string (expected cpe:2.3:...)"
    if any(ch.isspace() for ch in c):
        return "contains whitespace"
    parts = split_cpe(c)
    if len(parts) != 13:
        return f"has {len(parts)} components, CPE 2.3 needs 13"
    if parts[2] not in ("a", "o", "h"):
        return f"part {parts[2]!r} is not a, o or h"
    if not parts[3] or not parts[4] or parts[4] in ("*", "-"):
        return "needs a vendor and a product"
    if parts[5] not in ("*", "-"):
        return "carries a version (use * ; versions belong in the data rows)"
    return None


CHECKS = {"purl": purl_problem, "cpe": cpe_problem}


def violations(doc):
    """Yield (node_path, message) for every bad purl/cpe field in a registry doc."""
    is_entity = doc.get("type") == "entity"

    def walk(nodes, trail):
        for i, node in enumerate(nodes or []):
            pats = node.get("patterns") or ["?"]
            here = trail + [f"{i}:{pats[0]}"]
            data = node.get("data") or {}
            where = " > ".join(here)
            for field in FIELDS:
                if field not in data:
                    continue
                if not is_entity:
                    yield where, f"data.{field} is only defined on entity records"
                    continue
                vals = data[field]
                if not isinstance(vals, list) or not vals:
                    yield where, f"data.{field} must be a non-empty array of strings"
                    continue
                seen = set()
                for v in vals:
                    if not isinstance(v, str) or not v:
                        yield where, f"data.{field} holds a non-string or empty value: {v!r}"
                        continue
                    if v in seen:
                        yield where, f"data.{field} lists {v} twice"
                    seen.add(v)
                    problem = CHECKS[field](v)
                    if problem:
                        yield where, f"data.{field} {v}: {problem}"
            yield from walk(node.get("children"), here)
    yield from walk(doc.get("match_nodes"), [])


def carries_fields(doc):
    def walk(nodes):
        return any(any(k in (n.get("data") or {}) for k in FIELDS) or walk(n.get("children"))
                   for n in nodes or [])
    return walk(doc.get("match_nodes"))


def registry_files():
    # Namespace files only: skip registry/<type>.json descriptions and _deferred/_template.
    return sorted(p for p in REGISTRY.rglob("*.json")
                  if p.parent != REGISTRY
                  and not any(part.startswith("_") for part in p.relative_to(REGISTRY).parts))


def _doc(data, type_="entity"):
    return {"type": type_, "match_nodes": [{"patterns": ["(?i)^x$"], "data": data}]}


def self_test():
    good = [
        {"purl": ["pkg:github/openssl/openssl", "pkg:deb/debian/openssl?arch=source"]},
        {"purl": ["pkg:npm/%40scope/name", "pkg:generic/libssh?vcs_url=git%2Bhttps://git.libssh.org/projects/libssh.git"]},
        {"cpe": ["cpe:2.3:a:openssl:openssl:*:*:*:*:*:*:*:*"]},
        {"cpe": ["cpe:2.3:o:microsoft:windows_11:-:*:*:*:*:*:*:*"]},
        {"cpe": ["cpe:2.3:a:acme:foo\\:bar:*:*:*:*:*:*:*:*"]},   # escaped colon in product
        {},
    ]
    bad = [
        {"purl": "pkg:github/openssl/openssl"},                 # not an array
        {"purl": []},                                           # empty array
        {"purl": ["https://github.com/openssl/openssl"]},       # a URL, not a PURL
        {"purl": ["pkg:GitHub/openssl/openssl"]},               # upper-case type
        {"purl": ["pkg:github/openssl/openssl@3.5.0"]},         # versioned
        {"purl": ["pkg:github/"]},                              # no name
        {"purl": ["pkg:github/a/b", "pkg:github/a/b"]},         # duplicate
        {"cpe": ["cpe:/a:openssl:openssl"]},                    # CPE 2.2 URI form
        {"cpe": ["cpe:2.3:a:openssl:openssl:3.5.0:*:*:*:*:*:*:*"]},  # versioned
        {"cpe": ["cpe:2.3:x:openssl:openssl:*:*:*:*:*:*:*:*"]}, # bad part
        {"cpe": ["cpe:2.3:a:openssl:openssl:*:*:*:*"]},         # too few components
        {"cpe": ["cpe:2.3:a:openssl:*:*:*:*:*:*:*:*:*"]},       # no product
    ]
    ok = all(not list(violations(_doc(d))) for d in good)
    ok = ok and all(len(list(violations(_doc(d)))) >= 1 for d in bad)
    # The fields are refused outside entity files.
    ok = ok and len(list(violations(_doc({"purl": ["pkg:github/a/b"]}, "reference")))) == 1
    # Nested product nodes are checked too.
    nested = {"type": "entity", "match_nodes": [{"patterns": ["(?i)^x$"], "data": {}, "children": [
        {"patterns": ["(?i)^y$"], "data": {"purl": ["pkg:github/a/b@1"]}}]}]}
    ok = ok and len(list(violations(nested))) == 1
    print("self-test:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main(argv):
    if "--self-test" in argv:
        return self_test()
    files = [Path(a) for a in argv] or registry_files()
    total = carriers = 0
    for f in files:
        try:
            doc = json.loads(f.read_text())
        except Exception as e:  # malformed JSON is the schema validator's job
            print(f"SKIP {f}: {e}")
            continue
        found = list(violations(doc))
        for where, msg in found:
            total += 1
            print(f"FAIL {f}: {where}\n     {msg}")
        if carries_fields(doc):
            carriers += 1
    if total:
        print(f"\n{total} problem(s) in entity purl/cpe fields.")
        return 1
    print(f"OK: {len(files)} file(s); {carriers} carry purl/cpe fields, all well-formed.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
