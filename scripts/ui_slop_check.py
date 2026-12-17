#!/usr/bin/env python3
"""Deterministic static UI slop and accessibility scanner for frontend sources."""

from __future__ import annotations

import re
import sys
from pathlib import Path

TARGET_EXTS = {".html", ".htm", ".jsx", ".tsx", ".astro", ".vue", ".svelte", ".css"}

RULES: list[tuple[str, re.Pattern[str], str]] = [
    (
        "a11y-outline-none",
        re.compile(r"outline-none(?!.*focus-visible:)"),
        "outline-none used without an adjacent focus-visible ring on the same line",
    ),
    (
        "a11y-img-no-alt",
        re.compile(r"<img\b(?![^>]*\balt=)[^>]*>", re.IGNORECASE),
        "<img> tag missing alt attribute",
    ),
    (
        "a11y-clickable-div",
        re.compile(r"<(?:div|span)\b[^>]*onClick=(?![^>]*\brole=)", re.IGNORECASE),
        "Clickable <div>/<span> without semantic <button> or role attribute",
    ),
    (
        "slop-lorem-ipsum",
        re.compile(r"\blorem\s+ipsum\b", re.IGNORECASE),
        "Placeholder Lorem Ipsum copy found",
    ),
    (
        "slop-vague-submit",
        re.compile(r"<button[^>]*>\s*Submit\s*</button>", re.IGNORECASE),
        "Generic 'Submit' CTA; use an outcome-specific verb (e.g. 'Save changes')",
    ),
    (
        "slop-arrow-cta",
        re.compile(r">(?:Learn more|Get started|Read more)\s*→<", re.IGNORECASE),
        "Template '→' CTA cliché detected",
    ),
]


def scan_path(root: Path) -> list[str]:
    """Scan all matching frontend files under root and return formatted findings."""
    findings: list[str] = []
    files = [root] if root.is_file() else sorted(root.rglob("*"))
    for path in files:
        if not path.is_file() or path.suffix.lower() not in TARGET_EXTS:
            continue
        if any(part in ("node_modules", ".git", "dist", ".next", "build") for part in path.parts):
            continue
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        for lineno, line in enumerate(lines, 1):
            for rule_id, pattern, msg in RULES:
                if pattern.search(line):
                    findings.append(f"{path}:{lineno}: [{rule_id}] {msg}")
    return findings


def main() -> int:
    """CLI entrypoint for NVYLO UI slop check."""
    if len(sys.argv) < 2:
        print("Usage: python3 ui_slop_check.py <frontend-file-or-dir>", file=sys.stderr)
        return 2

    target = Path(sys.argv[1]).resolve()
    if not target.exists():
        print(f"ERROR: path does not exist: {target}", file=sys.stderr)
        return 2

    findings = scan_path(target)
    if findings:
        for f in findings:
            print(f)
        print(f"\nFound {len(findings)} UI/a11y issue(s).")
        return 1

    print(f"OK: 0 UI slop / accessibility rule violations in {target}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
