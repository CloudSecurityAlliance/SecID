#!/usr/bin/env python3
"""Validate version metadata and version aliases across registry JSON files.

Two layers have to agree, and this script is what makes them agree.

  The TREE matches. A versioned source has version-level nodes between its
  name node and its item nodes. `patterns` is an OR-list, so a version node's
  canonical string and its aliases are alternatives on one node:
      {"patterns": ["^1\\.1\\.0$", "^1\\.1$"], "children": [...]}
  patterns[0] is canonical.

  versions_available DESCRIBES. Release dates, status, notes and per-alias
  on_match cannot be derived from a regex, so they are hand-authored.

JSON Schema cannot enforce any of this: versions_available lives inside
match_nodes[].data, and data is additionalProperties:true by design, so a
$ref there is unreachable. The schema's $defs/VersionEntry and
$defs/VersionAlias are the documented shape; this script is the constraint.
Same split the $defs/Tags docstring already describes for data.tags.

Metadata rules, per source:
  1. every versions_available entry has a non-empty string `version`
  2. version strings are unique within the source
  3. every alias has a non-empty `label` and an `on_match` of resolve|redirect
  4. alias labels are unique within the source
  5. an alias label never equals a real version string in the same source

Binding rules, per source:
  6. every declared version has a version node whose patterns[0] equals it
  7. every version node's patterns[0] is a clean literal (no optional groups —
     otherwise there is nothing to canonicalize to)
  8. every version node has a versions_available entry
  9. every declared alias label appears as a pattern on its version node
 10. a source that declares aliases must have version-level tree nodes at all,
     since an alias with no node is documentation that never resolves
 11. every secondary pattern (patterns[1:]) on a version node must be a clean
     literal and declared in that version's versions_available[].aliases (reverse
     binding of Rule 9, so tree-level aliases never drift from metadata)
 12. every node directly below a source with version_required is the node of a
     declared version: the resolver looks for items only below those, so any
     other never resolves (ISO 27001 and 27002 were like that, #609)

Rule 5 is the one that catches real mistakes: CSA's published CCM labels
are 4.0 and 4.1; the artifact served as v4.0 is internally stamped 4.0.13,
and CSA exposes no addressable 4.0.13. Aliasing 4.0 -> 4.0.13 would invert
that relationship, silently repointing the published label to an internal
patch stamp.

Absent or null versions_available is valid — per the null-vs-absent
convention, absent means "not yet researched" and null means "researched,
found nothing".

Skips (matching scripts/validate-registry-schema.py):
  - files whose name starts with `_` (templates, _deferred entries)
  - top-level registry/<type>.json files (type descriptions, not namespaces)

Usage:
    python3 scripts/validate-version-aliases.py
    python3 scripts/validate-version-aliases.py --registry-root path/to/registry
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VALID_ON_MATCH = ("resolve", "redirect")
_REGEX_META = set("[](){}*+?|.")


def pattern_literal(pattern: str) -> str | None:
    """Return the literal string a pattern matches, or None if it is a real regex.

    "^1\\.1\\.0$" -> "1.1.0";  "(?i)^aicm$" -> "aicm";  "^[A-Z]{2}$" -> None.
    Escaped characters are unescaped; any unescaped metacharacter disqualifies
    the pattern, which is what rejects CVSS-style "^2(\\.0)?$".
    """
    if not isinstance(pattern, str):
        return None
    core = pattern[4:] if pattern.startswith("(?i)") else pattern
    core = core[1:] if core.startswith("^") else core
    core = core[:-1] if core.endswith("$") else core
    out: list[str] = []
    i = 0
    while i < len(core):
        ch = core[i]
        if ch == "\\":
            if i + 1 >= len(core):
                return None
            nxt = core[i + 1]
            # \d \w \s \b and backreferences are character classes, not literals.
            if nxt.isalnum():
                return None
            out.append(nxt)
            i += 2
            continue
        if ch in _REGEX_META:
            return None
        out.append(ch)
        i += 1
    return "".join(out) or None


def node_label(node: dict) -> str:
    """Best-effort readable source name from a match_node's first pattern."""
    patterns = node.get("patterns") or []
    if not patterns or not isinstance(patterns[0], str):
        return "<unnamed>"
    return pattern_literal(patterns[0]) or patterns[0]


def check_source_versions(versions_available, source_label: str) -> list[str]:
    """Metadata-internal rules 1-5. Returns a list of error strings."""
    if versions_available is None:
        return []
    if not isinstance(versions_available, list):
        return [f"{source_label}: versions_available must be an array or null"]

    errors: list[str] = []
    seen_versions: set[str] = set()

    for i, entry in enumerate(versions_available):
        where = f"{source_label}: versions_available[{i}]"
        if not isinstance(entry, dict):
            errors.append(f"{where}: must be an object")
            continue
        version = entry.get("version")
        if not isinstance(version, str) or not version.strip():
            errors.append(f"{where}: missing required non-empty string 'version'")
            continue
        if version in seen_versions:
            errors.append(f"{where}: duplicate version {version!r}")
        seen_versions.add(version)

    # Second pass so rule 5 can see versions declared after the alias.
    seen_labels: dict[str, str] = {}
    for i, entry in enumerate(versions_available):
        if not isinstance(entry, dict):
            continue
        aliases = entry.get("aliases")
        if aliases is None:
            continue
        version = entry.get("version")
        prefix = f"{source_label}: versions_available[{i}] ({version})"
        if not isinstance(aliases, list):
            errors.append(f"{prefix}: aliases must be an array")
            continue
        for j, alias in enumerate(aliases):
            where = f"{prefix} aliases[{j}]"
            if not isinstance(alias, dict):
                errors.append(f"{where}: must be an object")
                continue
            label = alias.get("label")
            if not isinstance(label, str) or not label.strip():
                errors.append(f"{where}: missing required non-empty string 'label'")
                continue
            if alias.get("on_match") not in VALID_ON_MATCH:
                errors.append(
                    f"{where}: 'on_match' must be one of {VALID_ON_MATCH}, "
                    f"got {alias.get('on_match')!r}"
                )
            if label in seen_versions:
                errors.append(
                    f"{where}: alias label {label!r} is also a real version in this "
                    f"source — aliases must never shadow a real version"
                )
            if label in seen_labels:
                errors.append(
                    f"{where}: duplicate alias label {label!r} "
                    f"(already used by version {seen_labels[label]})"
                )
            else:
                seen_labels[label] = str(version)
    return errors


def _pattern_matches(pattern: str, value: str) -> bool:
    """Does this regex match this exact string? Invalid regexes never match."""
    if not isinstance(pattern, str):
        return False
    try:
        return re.fullmatch(pattern, value) is not None
    except re.error:
        return False


def _looks_versionish(s: str) -> bool:
    """Heuristic, used only to report an undeclared version-shaped node."""
    core = s[1:] if s[:1] in "vV" else s
    return bool(core) and all(ch.isdigit() or ch == "." for ch in core)


def check_tree_binding(source_node: dict, source_label: str) -> list[str]:
    """Binding rules 6-10: the tree and versions_available must agree.

    Version nodes are identified by LITERAL: a child is the node for version V
    only when pattern_literal(patterns[0]) == V. Binding by regex match instead
    would capture item patterns that merely look like versions -- CIS safeguard
    IDs (8.1) and PCI requirement IDs (1.2) -- producing false positives.
    """
    data = source_node.get("data")
    if not isinstance(data, dict):
        data = {}
    versions_available = data.get("versions_available")
    if not isinstance(versions_available, list) or not versions_available:
        return []

    declared: dict[str, dict] = {}
    for entry in versions_available:
        if isinstance(entry, dict) and isinstance(entry.get("version"), str):
            declared[entry["version"]] = entry

    children = [c for c in (source_node.get("children") or []) if isinstance(c, dict)]

    # A child is the node for version V only if its patterns[0] is the clean
    # literal V. Matching alone is NOT enough: CIS safeguard IDs (8.1) and PCI
    # requirement IDs (1.2) are item patterns that happen to match version
    # strings, and binding by match flags them as version nodes — 5 false
    # positives across cisecurity.org and pcisecuritystandards.org.
    version_nodes: dict[str, list[dict]] = {}
    for child in children:
        pats = [p for p in (child.get("patterns") or []) if isinstance(p, str)]
        if not pats:
            continue
        lit = pattern_literal(pats[0])
        if lit is not None and lit in declared:
            version_nodes.setdefault(lit, []).append(child)

    errors: list[str] = []
    any_aliases = any(e.get("aliases") for e in declared.values())

    if not version_nodes:
        if any_aliases:
            errors.append(
                f"{source_label}: declares version aliases but has no version-level tree "
                f"nodes — the aliases would never resolve. Add version nodes, or drop the "
                f"aliases until the tree is restructured."
            )
        # Metadata-only versions with no aliases are valid documentation.
        return errors

    for version, entry in declared.items():
        nodes = version_nodes.get(version)
        if not nodes:
            errors.append(
                f"{source_label}: version {version!r} is declared in versions_available "
                f"but has no version node in the tree"
            )
            continue

        for node in nodes:
            patterns = [p for p in (node.get("patterns") or []) if isinstance(p, str)]

            # Rule 7: patterns[0] must be the clean canonical literal.
            first = patterns[0] if patterns else None
            if first is None or pattern_literal(first) != version:
                errors.append(
                    f"{source_label}: version node for {version!r} has patterns[0] {first!r}, "
                    f"which is not the clean canonical literal — there is nothing to "
                    f"canonicalize to. Write separate OR-patterns, not an optional group."
                )

            # Rule 9: every declared alias must actually match on this node.
            declared_alias_labels: set[str] = set()
            for alias in entry.get("aliases") or []:
                if not isinstance(alias, dict):
                    continue
                label = alias.get("label")
                if not isinstance(label, str):
                    continue
                declared_alias_labels.add(label)
                if not any(_pattern_matches(p, label) for p in patterns):
                    errors.append(
                        f"{source_label}: alias {label!r} on version {version!r} is not a "
                        f"pattern on that version node — it would never match"
                    )

            # Rule 11: reverse binding — every secondary pattern (patterns[1:])
            # on a version node must be a clean literal and declared in aliases.
            for extra_pat in patterns[1:]:
                extra_lit = pattern_literal(extra_pat)
                if extra_lit is None:
                    errors.append(
                        f"{source_label}: version node for {version!r} has non-literal "
                        f"secondary pattern {extra_pat!r} — write a clean literal pattern "
                        f"and declare it in versions_available[].aliases"
                    )
                elif extra_lit not in declared_alias_labels:
                    errors.append(
                        f"{source_label}: secondary pattern {extra_pat!r} (literal "
                        f"{extra_lit!r}) on version node for {version!r} is not declared "
                        f"in versions_available[].aliases"
                    )

    # Rule 8, reverse direction: a version-shaped child bound to no declared version.
    bound = {id(n) for nodes in version_nodes.values() for n in nodes}
    for child in children:
        if id(child) in bound:
            continue
        patterns = [p for p in (child.get("patterns") or []) if isinstance(p, str)]
        if not patterns:
            continue
        lit = pattern_literal(patterns[0])
        if lit is None:
            continue  # a genuine item pattern such as ^(?:IAM|MDS)-\d{2}$
        if _looks_versionish(lit):
            errors.append(
                f"{source_label}: version node {lit!r} is not declared in versions_available"
            )
    return errors


def check_required_version(source_node: dict, source_label: str) -> list[str]:
    """Rule 12: below a source that requires a version, every node is a declared version's.

    Independent of the other rules: it also holds when versions_available is missing.
    """
    data = source_node.get("data")
    if not isinstance(data, dict) or data.get("version_required") is not True:
        return []
    declared = {e.get("version") for e in data.get("versions_available") or [] if isinstance(e, dict)}
    errors = []
    for child in source_node.get("children") or []:
        patterns = child.get("patterns") if isinstance(child, dict) else None
        first = patterns[0] if patterns else None
        if pattern_literal(first) not in declared or first is None:
            errors.append(
                f"{source_label}: requires a version, but the node {first!r} directly below it is not "
                f"a version in versions_available — items there never resolve. Put them below a node per version."
            )
    return errors


def check_source(source_node: dict) -> list[str]:
    """Run both layers for one source node."""
    label = node_label(source_node)
    data = source_node.get("data")
    if not isinstance(data, dict):
        data = {}
    errs = check_source_versions(data.get("versions_available"), label)
    errs += check_tree_binding(source_node, label)
    errs += check_required_version(source_node, label)
    return errs


def iter_namespace_files(registry_root: Path):
    for path in sorted(registry_root.rglob("*.json")):
        if path.name.startswith("_"):
            continue
        if path.parent == registry_root:
            continue
        yield path


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--registry-root", default="registry")
    args = parser.parse_args()

    root = Path(args.registry_root)
    if not root.is_dir():
        print(f"ERROR: registry root not found: {root}", file=sys.stderr)
        return 2

    files = sources = 0
    failures: list[str] = []
    for path in iter_namespace_files(root):
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            failures.append(f"{path}: invalid JSON: {exc}")
            continue
        if not isinstance(doc, dict) or "match_nodes" not in doc:
            continue
        files += 1
        for node in doc.get("match_nodes") or []:
            if not isinstance(node, dict):
                continue
            data = node.get("data") or {}
            if "versions_available" not in data and data.get("version_required") is not True:
                continue
            sources += 1
            for err in check_source(node):
                failures.append(f"{path}: {err}")

    print(f"Checked {files} namespace files, {sources} sources with versions.")
    if failures:
        print(f"\n{len(failures)} violation(s):\n")
        for f in failures[:30]:
            print(f"  {f}")
        if len(failures) > 30:
            print(f"  ... and {len(failures) - 30} more")
        return 1
    print("All version/alias entries valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
