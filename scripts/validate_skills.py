#!/usr/bin/env python3
"""Validate all NVYLO skills, frontmatter, relative links, and manifests."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}$")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Extract simple YAML frontmatter key/value pairs and body."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end].splitlines()
    data: dict[str, str] = {}
    current_key: str | None = None
    for line in raw:
        if re.match(r"^[a-zA-Z0-9_-]+:\s*", line):
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            current_key = key
            data[key] = "" if val in (">-", "|", ">", "|-") else val.strip("\"'")
        elif current_key and (line.startswith("  ") or line.startswith("\t")):
            data[current_key] = (data[current_key] + " " + line.strip()).strip()
    return data, text[end + 5 :]


def validate_skill_dir(skill_dir: Path) -> list[str]:
    """Validate one skill directory and return a list of error strings."""
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir.name}: missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)
    name = fm.get("name", "")
    desc = fm.get("description", "")

    if not name:
        errors.append(f"{skill_dir.name}: missing frontmatter 'name'")
    elif name != skill_dir.name:
        errors.append(f"{skill_dir.name}: frontmatter name '{name}' != folder name")
    elif not NAME_RE.match(name):
        errors.append(f"{skill_dir.name}: invalid skill name format '{name}'")

    if len(desc) < 25:
        errors.append(f"{skill_dir.name}: description is missing or too short")

    if len(text.splitlines()) > 220:
        errors.append(f"{skill_dir.name}: SKILL.md exceeds 220 lines; move detail to references/")

    for target in LINK_RE.findall(body):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        clean_target = target.split("#", 1)[0]
        if clean_target and not (skill_dir / clean_target).exists():
            errors.append(f"{skill_dir.name}: broken relative link '{target}'")

    return errors


def validate_manifests(skill_names: set[str]) -> list[str]:
    """Verify skills.json and .claude-plugin/marketplace.json align with skills/."""
    errors: list[str] = []

    skills_json_path = ROOT / "skills.json"
    if not skills_json_path.is_file():
        errors.append("Missing skills.json")
    else:
        sj = json.loads(skills_json_path.read_text(encoding="utf-8"))
        declared = {item["name"] for item in sj.get("skills", [])}
        if declared != skill_names:
            errors.append(f"skills.json mismatch: missing={skill_names - declared}, extra={declared - skill_names}")

    mkt_path = ROOT / ".claude-plugin" / "marketplace.json"
    if not mkt_path.is_file():
        errors.append("Missing .claude-plugin/marketplace.json")
    else:
        mkt = json.loads(mkt_path.read_text(encoding="utf-8"))
        for plugin in mkt.get("plugins", []):
            for rel in plugin.get("skills", []):
                if not (ROOT / rel / "SKILL.md").is_file():
                    errors.append(f"marketplace.json ({plugin['name']}): missing {rel}/SKILL.md")

    return errors


def main() -> int:
    """Run all NVYLO skill validations."""
    if not SKILLS_DIR.is_dir():
        print(f"ERROR: skills directory not found at {SKILLS_DIR}", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    all_errors: list[str] = []
    for sd in skill_dirs:
        all_errors.extend(validate_skill_dir(sd))

    all_errors.extend(validate_manifests({p.name for p in skill_dirs}))

    if all_errors:
        for err in all_errors:
            print(f"FAIL: {err}", file=sys.stderr)
        print(f"\nValidation failed with {len(all_errors)} error(s) across {len(skill_dirs)} skills.", file=sys.stderr)
        return 1

    print(f"OK: {len(skill_dirs)} NVYLO skills and manifests validated with 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
