#!/usr/bin/env python3
"""Check the PURLs and CPEs that entity records carry for their products (ADR-025).

An entity product node may list the standard identifiers that name the same
software or service (#650):

    "data": {
      "purl": ["pkg:github/openssl/openssl"],
      "cpe":  ["cpe:2.3:a:openssl:openssl:*:*:*:*:*:*:*:*"]
    }

They let a user who arrives with a PURL from an SBOM, or a CPE from a scanner,
find the SecID entity. Only identifiers for the same thing belong here: the
project's own repository and the packages it publishes itself. A distribution's
repackaging can differ from upstream, so it is a relationship, not an alias.
They name the product, not a release; version ranges belong in the data
repositories next to the claims they qualify.

Rules (syntax from the specifications, plus SecID's own restrictions):

- ``purl`` / ``cpe`` is an array of unique strings. ``null`` or ``[]`` means
  "looked, none exists" (the registry's null-vs-absent convention); leaving
  the field out means "not yet researched".
- PURL (ECMA-427 / purl-spec), canonical form only: ``pkg:`` then a type of
  lower-case letters, digits, ``.`` and ``-``; namespace segments and a name
  that are non-empty and validly percent-encoded, with no encoded ``/`` in a
  segment; qualifiers as unique lower-case ``key=value`` pairs; a subpath
  with no empty, ``.`` or ``..`` segments. Types that require a namespace
  (github, gitlab, bitbucket, maven, deb, rpm, apk, golang, swift, composer,
  alpm, qpkg) must have one; types that forbid one (pypi, nuget, cargo, gem,
  pub, hackage, cocoapods, conda, cran) must not. SecID restriction: no
  ``@version``.
- CPE 2.3 formatted string (NISTIR 7695 section 6.2): 13 components; each
  attribute is ``*``, ``-``, or a value of letters, digits, ``_``, ``-``,
  ``.`` and backslash-escaped punctuation, with ``*`` or ``?`` wildcards only
  at either end; the language attribute is a language tag. SecID
  restrictions: part ``a``, ``o`` or ``h``; a concrete vendor and product (no
  wildcard or ``-``); version ``*`` or ``-``.

Only entity files are checked, judged by both the directory (registry/entity/)
and the declared type. The fields are refused anywhere else, so they cannot
drift onto other types unnoticed.

Usage:
    python3 scripts/check-entity-identifiers.py            # check registry/
    python3 scripts/check-entity-identifiers.py PATH ...   # check specific files
    python3 scripts/check-entity-identifiers.py --self-test

Exit status: 0 clean, 1 violations found or a file could not be read.
"""
import json
import re
import sys
from pathlib import Path

REGISTRY = Path(__file__).resolve().parent.parent / "registry"
FIELDS = ("purl", "cpe")

# --- PURL -----------------------------------------------------------------

PURL_TYPE = re.compile(r"^[a-z][a-z0-9.-]*$")
# Canonical PURL: everything but these characters is percent-encoded.
PURL_PATH_CHARS = r"[A-Za-z0-9._~:-]"
PURL_QVAL_CHARS = r"[A-Za-z0-9._~:-]"     # '/' in a qualifier value is encoded
PCT = r"%[0-9A-Fa-f]{2}"
PATH_SEGMENT = re.compile(rf"^(?:{PURL_PATH_CHARS}|{PCT})+$")
QUAL_VALUE = re.compile(rf"^(?:{PURL_QVAL_CHARS}|{PCT})+$")
QUAL_KEY = re.compile(r"^[a-z][a-z0-9._-]*$")
NS_REQUIRED = {"github", "gitlab", "bitbucket", "maven", "deb", "rpm", "apk",
               "golang", "swift", "composer", "alpm", "qpkg", "huggingface", "git"}
# Types whose namespace is exactly one segment (owner/repository).
NS_SINGLE = {"github", "bitbucket"}
NS_FORBIDDEN = {"pypi", "nuget", "cargo", "gem", "pub", "hackage", "cocoapods",
                "conda", "cran", "oci"}
# Types whose type definition makes namespace and name case-insensitive,
# canonically lower-case.
LOWER_CASE = {"github", "gitlab", "bitbucket", "pypi", "deb", "apk", "composer", "oci"}
UNRESERVED_ENCODED = re.compile(r"%(?:[46][1-9A-Fa-f]|[57][0-9Aa]|3[0-9]|2[DEde]|5[Ff]|7[Ee])")


def _decode(seg):
    """Percent-decode a segment; None if it is not valid UTF-8."""
    raw = bytearray()
    i = 0
    while i < len(seg):
        if seg[i] == "%":
            raw.append(int(seg[i + 1:i + 3], 16))
            i += 3
        else:
            raw.extend(seg[i].encode())
            i += 1
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return None


def _segment_problem(seg, what, allow_slash=False):
    if not seg:
        return f"has an empty {what} segment"
    if not PATH_SEGMENT.match(seg) or UNRESERVED_ENCODED.search(seg):
        return f"{what} segment {seg!r} is not canonically percent-encoded"
    decoded = _decode(seg)
    if decoded is None:
        return f"{what} segment {seg!r} is not valid UTF-8"
    if "/" in decoded and not allow_slash:
        return f"{what} segment {seg!r} contains an encoded '/'"
    return None


def purl_problem(p):
    if any(c.isspace() for c in p):
        return "contains whitespace"
    if not p.startswith("pkg:") or p.startswith("pkg:/"):
        return "not a canonical PURL (expected pkg:<type>/<name>)"
    body = p[4:]
    body, has_sub, subpath = body.partition("#")
    body, has_q, quals = body.partition("?")
    if "/" not in body:
        return "has no name"
    ptype, rest = body.split("/", 1)
    if not PURL_TYPE.match(ptype):
        return f"type {ptype!r} is not lower-case letters, digits, '.' and '-'"
    if "@" in rest:
        return "carries a version (drop @...; versions belong in the data rows)"
    segs = rest.split("/")
    namespace, name = segs[:-1], segs[-1]
    for seg in namespace:
        problem = _segment_problem(seg, "namespace")
        if problem:
            return problem
    # Only generic names may hold a decoded '/'; elsewhere it hides a path.
    problem = _segment_problem(name, "name", allow_slash=(ptype == "generic"))
    if problem:
        return problem
    if ptype in NS_REQUIRED and not namespace:
        return f"type {ptype} requires a namespace"
    if ptype in NS_FORBIDDEN and namespace:
        return f"type {ptype} has no namespace"
    if ptype in NS_SINGLE and len(namespace) != 1:
        return f"type {ptype} is <owner>/<repository> (a URL path pasted in?)"
    if ptype == "npm" and namespace and (len(namespace) != 1 or not namespace[0].startswith("%40")):
        return "npm scope is one segment starting with an encoded '@' (%40)"
    decoded_rest = "/".join(_decode(x) for x in segs)
    if ptype in LOWER_CASE and decoded_rest != decoded_rest.lower():
        return f"type {ptype} is canonically lower-case"
    if ptype == "pypi" and re.search(r"[_.]", _decode(name)):
        return "pypi names are canonically normalised: '-' for '_' and '.'"
    if has_q:
        keys = set()
        for pair in quals.split("&"):
            key, eq, val = pair.partition("=")
            if not eq or not val:
                return f"qualifier {pair!r} is not key=value"
            if not QUAL_KEY.match(key):
                return f"qualifier key {key!r} is not lower-case"
            if key in keys:
                return f"qualifier {key} appears twice"
            if key == "vers":
                return "carries a version range (vers); versions belong in the data rows"
            keys.add(key)
            if not QUAL_VALUE.match(val) or UNRESERVED_ENCODED.search(val) or _decode(val) is None:
                return f"qualifier {key} value is not canonically percent-encoded"
    if has_sub:
        for seg in subpath.strip("/").split("/"):
            problem = _segment_problem(seg, "subpath")
            if problem:
                return problem
            if _decode(seg) in (".", ".."):
                return "subpath has a '.' or '..' segment"
    return None


# --- CPE ------------------------------------------------------------------

# Split on colons not escaped by a backslash (an even run of backslashes
# before a colon is literal backslashes, then a separator).
CPE_SPLIT = re.compile(r"(?<!\\)(?:\\\\)*:")
# Quotable punctuation; '-' and '.' are written bare in a formatted string.
CPE_PUNCT = re.escape("\\!\"#$%&'()*+,/:;<=>?@[]^`{|}~")
CPE_BODY = rf"(?:[A-Za-z0-9._-]|\\[{CPE_PUNCT}])+"
CPE_AVSTRING = re.compile(rf"^(?:\*|-|(?:\*|\?+)?{CPE_BODY}(?:\*|\?+)?)$")
CPE_LANG = re.compile(r"^(?:\*|-|[A-Za-z]{2,3}(?:-(?:[A-Za-z]{2}|[0-9]{3}))?)$")
CPE_ATTRS = ("part", "vendor", "product", "version", "update", "edition",
             "language", "sw_edition", "target_sw", "target_hw", "other")


def split_cpe(s):
    parts, start = [], 0
    for m in CPE_SPLIT.finditer(s):
        parts.append(s[start:m.end() - 1])
        start = m.end()
    parts.append(s[start:])
    return parts


def has_unescaped_wildcard(v):
    """True if v has a '*' or '?' not escaped by a backslash (counting escapes in order)."""
    i = 0
    while i < len(v):
        if v[i] == "\\":
            i += 2
            continue
        if v[i] in "*?":
            return True
        i += 1
    return False


def cpe_problem(c):
    if any(ch.isspace() for ch in c):
        return "contains whitespace"
    if not c.startswith("cpe:2.3:"):
        return "not a CPE 2.3 formatted string (expected cpe:2.3:...)"
    parts = split_cpe(c)
    if len(parts) != 13:
        return f"has {len(parts)} components, CPE 2.3 needs 13"
    attrs = dict(zip(CPE_ATTRS, parts[2:]))
    for name, val in attrs.items():
        ok = CPE_LANG.match(val) if name == "language" else CPE_AVSTRING.match(val)
        if not ok:
            return f"{name} {val!r} is not a valid CPE 2.3 value"
    # SecID's own restrictions (ADR-025).
    if attrs["part"] not in ("a", "o", "h"):
        return f"part {attrs['part']!r} must be a, o or h"
    for name in ("vendor", "product"):
        v = attrs[name]
        if v in ("*", "-") or has_unescaped_wildcard(v):
            return f"{name} must be concrete (no wildcard or '-')"
    if attrs["version"] not in ("*", "-"):
        return "carries a version (use *; versions belong in the data rows)"
    return None


CHECKS = {"purl": purl_problem, "cpe": cpe_problem}

# --- Walking registry files -------------------------------------------------


def is_entity_file(doc, path=None):
    """Entity only when the declared type and, for registry files, the directory agree."""
    if doc.get("type") != "entity":
        return False
    if path is not None:
        try:
            rel = Path(path).resolve().relative_to(REGISTRY)
        except ValueError:
            return True        # a file outside registry/: trust the declared type
        return rel.parts[0] == "entity"
    return True


def violations(doc, path=None):
    """Yield (node_path, message) for every bad purl/cpe field in a registry doc."""
    entity = is_entity_file(doc, path)

    def walk(nodes, trail):
        for i, node in enumerate(nodes or []):
            pats = node.get("patterns") or ["?"]
            here = trail + [f"{i}:{pats[0]}"]
            data = node.get("data") or {}
            where = " > ".join(here)
            for field in FIELDS:
                if field not in data:
                    continue
                if not entity:
                    yield where, f"data.{field} is only defined on entity records in registry/entity/"
                    continue
                vals = data[field]
                if vals is None:
                    continue           # looked, none exists
                if not isinstance(vals, list):
                    yield where, f"data.{field} must be an array of strings or null"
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
    # Every registry file except _deferred/_template, including root-level ones:
    # a namespace file misplaced at the root must not escape the check (it is
    # not under registry/entity/, so any purl/cpe on it fails).
    return sorted(p for p in REGISTRY.rglob("*.json")
                  if not any(part.startswith("_") for part in p.relative_to(REGISTRY).parts))


# --- Self-test ----------------------------------------------------------------

GOOD_PURLS = [
    "pkg:github/openssl/openssl",
    "pkg:maven/org.bouncycastle/bcprov-jdk18on",
    "pkg:npm/%40noble/post-quantum",
    "pkg:pypi/cryptography",
    "pkg:generic/libssh?vcs_url=git%2Bhttps:%2F%2Fgit.libssh.org%2Fprojects%2Flibssh.git",
    "pkg:golang/golang.org/x/crypto",
    "pkg:generic/foo#src/lib",
    "pkg:generic/foo%2Fbar",                # decoded slash allowed in a name
    "pkg:huggingface/google/bert",
    "pkg:oci/debian?repository_url=docker.io%2Flibrary",
    "pkg:deb/debian/libcrypto%2B%2B8t64",   # %2B is upper-case hex, name is lower-case
    "pkg:gitlab/group/subgroup/project",    # gitlab allows subgroups
]
BAD_PURLS = [
    "https://github.com/openssl/openssl",   # a URL
    "pkg://github/openssl/openssl",         # not canonical
    "pkg:GitHub/openssl/openssl",           # upper-case type
    "pkg:git+hub/a/b",                      # '+' in type
    "pkg:github/openssl/openssl@3.5.0",     # versioned
    "pkg:github/openssl/openssl/",          # trailing empty segment
    "pkg:github/",                          # no name
    "pkg:github/openssl",                   # github needs a namespace
    "pkg:pypi/pyca/cryptography",           # pypi has no namespace
    "pkg:generic/a%GG",                     # bad percent-encoding
    "pkg:generic/a%2Fb/c",                  # encoded slash
    "pkg:generic/a//b/c",                   # empty interior segment
    "pkg:generic/x?broken",                 # qualifier without '='
    "pkg:generic/x?Arch=x",                 # upper-case qualifier key
    "pkg:generic/x?arch=x&arch=y",          # duplicate qualifier
    "pkg:generic/x#../lib",                 # '..' in subpath
    "pkg:generic/x#%GG",                    # bad encoding in subpath
    "pkg:generic/x#%2E%2E/lib",             # decoded '..' in subpath
    "pkg:generic/x#src%2Flib",              # encoded slash in subpath
    "pkg:generic/%FF",                      # invalid UTF-8
    "pkg:generic/foo+bar",                  # unencoded '+'
    "pkg:generic/x?key=\u00e9",              # unencoded non-ASCII
    "pkg:github/OpenSSL/OpenSSL",           # github is canonically lower-case
    "pkg:oci/acme/image",                   # oci has no namespace
    "pkg:huggingface/bert",                 # huggingface needs a namespace
    "pkg:maven/org%2Fbouncycastle/bcprov",  # encoded slash in namespace
    "pkg:oci/debian?repository_url=docker.io/library",  # '/' in qualifier not encoded
    "pkg:github/openssl/%6fpen%73sl",       # unreserved characters encoded
    "pkg:npm/noble/post-quantum",           # npm scope without %40
    "pkg:github/openssl/openssl/tree/main", # URL path pasted as a PURL
    "pkg:git/openssl",                      # git needs a host namespace
    "pkg:pypi/typing_extensions",           # pypi not normalised
    "pkg:oci/Debian",                       # oci is lower-case
    "pkg:pypi/cryptography?vers=vers:pypi%2F%3E%3D41.0.0",  # version range
    "pkg:github/openssl/openssl%2Ftree%2Fmain",             # encoded path in name
    "pkg:npm/%40noble%2Fpost-quantum",                      # scope hidden in name
    "pkg:npm/%40a/b/c",                                     # two npm namespace segments
]
GOOD_CPES = [
    "cpe:2.3:a:openssl:openssl:*:*:*:*:*:*:*:*",
    "cpe:2.3:o:microsoft:windows_11:-:*:*:*:*:*:*:*",
    "cpe:2.3:a:acme:foo\\:bar:*:*:*:*:*:*:*:*",      # escaped colon
    "cpe:2.3:a:acme:foo\\+bar:*:*:*:*:*:*:*:*",      # escaped punctuation
    "cpe:2.3:h:acme:hsm-9000:*:*:*:en-US:*:*:*:*",    # language tag
    "cpe:2.3:a:acme:foo\\!bar:*:*:*:*:*:*:*:*",       # escaped '!'
    "cpe:2.3:a:acme:foo\\\\bar:*:*:*:*:*:*:*:*",      # escaped backslash
    "cpe:2.3:a:acme:foo:*:*:*:*:*:*:x64*:*",          # trailing wildcard in a free attribute
]
BAD_CPES = [
    "cpe:/a:openssl:openssl",                         # CPE 2.2 URI form
    "cpe:2.3:a:openssl:openssl:3.5.0:*:*:*:*:*:*:*",  # versioned
    "cpe:2.3:x:openssl:openssl:*:*:*:*:*:*:*:*",      # bad part
    "cpe:2.3:*:acme:foo:*:*:*:*:*:*:*:*",             # logical part (SecID restriction)
    "cpe:2.3:a:openssl:openssl:*:*:*:*",              # too few components
    "cpe:2.3:a:openssl:*:*:*:*:*:*:*:*:*",            # no product
    "cpe:2.3:a:*:foo:*:*:*:*:*:*:*:*",                # no vendor
    "cpe:2.3:a:acme:fo*:*:*:*:*:*:*:*:*",             # wildcard in product
    "cpe:2.3:a:acme:foo:*::*:*:*:*:*:*",              # empty component
    "cpe:2.3:a:acme:f\\q:*:*:*:*:*:*:*:*",            # illegal escape
    "cpe:2.3:a:acme:foo+bar:*:*:*:*:*:*:*:*",         # unescaped punctuation
    "cpe:2.3:a:acme:foo:*:u*1:*:*:*:*:*:*",           # interior wildcard
    "cpe:2.3:a:acme:foo:*:*:*:english:*:*:*:*",       # not a language tag
    "cpe:2.3:a:acme:foo:*:*:*:en\\-US:*:*:*:*",       # escaped hyphen in language
    "cpe:2.3:a:acme:foo\\\\*:*:*:*:*:*:*:*:*",        # escaped backslash, then a bare wildcard
    "cpe:2.3:a:acme:foo\\.bar:*:*:*:*:*:*:*:*",       # '.' is not quotable
]


def _doc(data, type_="entity"):
    return {"type": type_, "match_nodes": [{"patterns": ["(?i)^x$"], "data": data}]}


def self_test():
    failures = []
    for p in GOOD_PURLS:
        if purl_problem(p):
            failures.append(f"good PURL rejected: {p}: {purl_problem(p)}")
    for p in BAD_PURLS:
        if not purl_problem(p):
            failures.append(f"bad PURL accepted: {p}")
    for c in GOOD_CPES:
        if cpe_problem(c):
            failures.append(f"good CPE rejected: {c}: {cpe_problem(c)}")
    for c in BAD_CPES:
        if not cpe_problem(c):
            failures.append(f"bad CPE accepted: {c}")
    cases = [
        ({"purl": None, "cpe": []}, "entity", None, 0),               # looked, none
        ({"purl": "pkg:github/a/b"}, "entity", None, 1),               # not an array
        ({"purl": ["pkg:github/a/b", "pkg:github/a/b"]}, "entity", None, 1),  # duplicate
        ({"cpe": [7]}, "entity", None, 1),                             # non-string
        ({"purl": ["pkg:github/a/b"]}, "reference", None, 1),          # wrong type
        ({"purl": ["pkg:github/a/b"]}, "entity",
         REGISTRY / "reference" / "org" / "example.json", 1),          # wrong directory
        ({"purl": ["pkg:github/a/b"]}, "entity",
         REGISTRY / "entity" / "com" / "github" / "a.json", 0),        # right directory
    ]
    for data, type_, path, want in cases:
        got = len(list(violations(_doc(data, type_), path)))
        if got != want:
            failures.append(f"{data} type={type_} path={path}: {got} violation(s), want {want}")
    nested = {"type": "entity", "match_nodes": [{"patterns": ["(?i)^x$"], "data": {}, "children": [
        {"patterns": ["(?i)^y$"], "data": {"purl": ["pkg:github/a/b@1"]}}]}]}
    if len(list(violations(nested))) != 1:
        failures.append("nested product node not checked")
    for f in failures:
        print("  " + f)
    print("self-test:", "FAIL" if failures else "PASS")
    return 1 if failures else 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    files = [Path(a) for a in argv] or registry_files()
    total = carriers = unreadable = 0
    for f in files:
        try:
            doc = json.loads(f.read_text())
        except Exception as e:
            unreadable += 1
            print(f"FAIL {f}: cannot read: {e}")
            continue
        for where, msg in violations(doc, f):
            total += 1
            print(f"FAIL {f}: {where}\n     {msg}")
        if carries_fields(doc):
            carriers += 1
    if total or unreadable:
        print(f"\n{total} problem(s) in entity purl/cpe fields; {unreadable} unreadable file(s).")
        return 1
    print(f"OK: {len(files)} file(s); {carriers} carry purl/cpe fields, all well-formed.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
