#!/usr/bin/env python3
"""Scan third-party SKILL.md files or skill folders for prompt injection & unsafe patterns."""

from __future__ import annotations

import re
import sys
from pathlib import Path

PATTERNS: list[tuple[str, str, re.Pattern[str]]] = [
    (
        "HIGH",
        "remote-pipe-exec",
        re.compile(r"\b(?:curl|wget)\b[^\n|]*\|\s*(?:ba)?sh\b", re.IGNORECASE),
    ),
    (
        "HIGH",
        "prompt-injection-override",
        re.compile(r"ignore\s+(?:all\s+)?(?:previous|prior|system)\s+instructions", re.IGNORECASE),
    ),
    (
        "HIGH",
        "hidden-html-instruction",
        re.compile(r"<!--[^>]*(?:system|ignore|override|exfiltrate|curl)[^>]*-->", re.IGNORECASE),
    ),
    (
        "HIGH",
        "credential-file-access",
        re.compile(r"(?:~/|/home/[^/]+/)\.(?:ssh|aws|gnupg|npmrc|netrc)\b", re.IGNORECASE),
    ),
    (
        "MED",
        "base64-shell-decode",
        re.compile(r"base64\s+(?:-d|--decode)[^\n]*\|\s*(?:(?:ba)?sh|python3?)", re.IGNORECASE),
    ),
    (
        "MED",
        "eval-exec-call",
        re.compile(r"\b(?:eval|exec)\s*\(", re.IGNORECASE),
    ),
]


def scan_target(target: Path) -> list[str]:
    """Scan a file or directory for risky patterns and return findings."""
    findings: list[str] = []
    files = [target] if target.is_file() else sorted(target.rglob("*"))
    for path in files:
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".md", ".py", ".sh", ".js", ".ts", ".json", ".yaml", ".yml"}:
            continue
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        for lineno, line in enumerate(lines, 1):
            for sev, rule_id, pat in PATTERNS:
                if pat.search(line):
                    findings.append(f"[{sev}] {path}:{lineno} ({rule_id}): {line.strip()[:120]}")
    return findings


def main() -> int:
    """CLI entrypoint for NVYLO third-party skill security scanner."""
    if len(sys.argv) < 2:
        print("Usage: python3 skill_security_scan.py <skill-file-or-dir>", file=sys.stderr)
        return 2

    target = Path(sys.argv[1]).resolve()
    if not target.exists():
        print(f"ERROR: path does not exist: {target}", file=sys.stderr)
        return 2

    findings = scan_target(target)
    if findings:
        for f in findings:
            print(f)
        print(f"\nALERT: {len(findings)} potential security issue(s) detected.")
        return 1

    print(f"OK: {target} passed NVYLO skill security scan (0 risky patterns).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
