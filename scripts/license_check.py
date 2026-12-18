#!/usr/bin/env python3
"""License-compliance gate for the AgentOS Cargo dependency tree.

Runs `cargo metadata --locked` and verifies that every external crate in
Cargo.lock declares a license from the permissive allowlist below.
Fails (exit 1) when a crate declares no machine-readable license, uses a
license file instead of an SPDX expression, or declares a license outside
the allowlist. This keeps the dual MIT OR Apache-2.0 policy of the project
enforceable in CI without third-party actions.

Usage: python3 scripts/license_check.py [--manifest-path Cargo.toml]
"""

import argparse
import json
import re
import subprocess
import sys

# SPDX identifiers AgentOS accepts for Rust dependencies. Anything else
# (copyleft, unlicensed, "license to be determined", ...) needs a manual
# maintainer review before the dependency may be added.
ALLOWLIST = {
    "MIT",
    "Apache-2.0",
    "BSD-2-Clause",
    "BSD-3-Clause",
    "ISC",
    "Zlib",
    "Unlicense",
    "CC0-1.0",
    "Unicode-DFS-2016",
    "Unicode-3.0",
    "0BSD",
}


def _split_top_level(expr, keyword):
    """Split `expr` on a top-level (paren-depth 0) AND/OR keyword."""
    parts = []
    depth = 0
    current = []
    tokens = re.findall(r"\(|\)|[^\s()]+", expr)
    for tok in tokens:
        if tok == "(":
            depth += 1
            current.append(tok)
        elif tok == ")":
            depth -= 1
            current.append(tok)
        elif tok == keyword and depth == 0:
            parts.append(" ".join(current))
            current = []
        else:
            current.append(tok)
    parts.append(" ".join(current))
    return parts


def _strip_outer_parens(expr):
    expr = expr.strip()
    while expr.startswith("(") and expr.endswith(")"):
        depth = 0
        wraps = True
        for i, ch in enumerate(expr):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0 and i != len(expr) - 1:
                    wraps = False
                    break
        if not wraps or depth != 0:
            break
        expr = expr[1:-1].strip()
    return expr


def spdx_allowed(expr):
    """Evaluate a simple SPDX expression against the allowlist.

    Handles parentheses, AND, OR, and `WITH <exception>` suffixes, which is
    all the shapes present in permissively-licensed Rust crates. Legacy
    crates.io metadata used `MIT/Apache-2.0` (slash = OR); no valid SPDX
    identifier contains `/`, so normalize it before splitting.
    """
    expr = expr.replace("/", " OR ")
    expr = _strip_outer_parens(expr)
    or_parts = _split_top_level(expr, "OR")
    if len(or_parts) > 1:
        return any(spdx_allowed(p) for p in or_parts)
    and_parts = _split_top_level(expr, "AND")
    if len(and_parts) > 1:
        return all(spdx_allowed(p) for p in and_parts)
    # Atom: "Apache-2.0", "MIT+", or "Apache-2.0 WITH LLVM-exception".
    atom = expr.strip().strip("()")
    if " WITH " in atom:
        atom = atom.split(" WITH ", 1)[0].strip()
    atom = atom.rstrip("+")
    return atom in ALLOWLIST


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest-path", default="Cargo.toml")
    args = parser.parse_args()

    proc = subprocess.run(
        ["cargo", "metadata", "--locked", "--format-version", "1",
         "--manifest-path", args.manifest_path],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        print("license-check: `cargo metadata` failed:", file=sys.stderr)
        print(proc.stderr, file=sys.stderr)
        return 2

    meta = json.loads(proc.stdout)
    workspace_members = set(meta.get("workspace_members", []))
    failures = []
    checked = 0
    for pkg in meta["packages"]:
        name = pkg["name"]
        version = pkg["version"]
        license_expr = (pkg.get("license") or "").strip()
        license_file = pkg.get("license_file")
        label = f"{name} {version}"
        if pkg["id"] in workspace_members:
            # Our own crates must remain MIT OR Apache-2.0 (either order).
            normalized = " ".join(license_expr.split())
            if normalized not in ("MIT OR Apache-2.0", "Apache-2.0 OR MIT"):
                failures.append(
                    f"{label}: workspace crate license is {license_expr!r}, "
                    "expected MIT OR Apache-2.0"
                )
            continue
        checked += 1
        if license_file:
            failures.append(
                f"{label}: declares license_file={license_file!r} instead of an "
                "SPDX expression; needs manual review"
            )
        elif not license_expr:
            failures.append(f"{label}: declares no license metadata")
        elif not spdx_allowed(license_expr):
            failures.append(
                f"{label}: license {license_expr!r} is outside the allowlist "
                f"{sorted(ALLOWLIST)}"
            )

    print(f"license-check: checked {checked} external crates")
    if failures:
        print("license-check: FAILED", file=sys.stderr)
        for failure in failures:
            print(f"  - {failure}", file=sys.stderr)
        print("See THIRD-PARTY-NOTICES.md; adding a non-allowlisted license "
              "requires maintainer approval.", file=sys.stderr)
        return 1
    print("license-check: all crates use allowlisted permissive licenses")
    return 0


if __name__ == "__main__":
    sys.exit(main())
