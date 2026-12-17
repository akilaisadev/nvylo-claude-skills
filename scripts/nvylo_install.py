#!/usr/bin/env python3
"""Install NVYLO skills into Claude Code, Antigravity, Codex, or a project repo."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def resolve_dest(target: str, project_dir: str | None) -> Path:
    """Resolve destination skills directory for the chosen agent runtime."""
    home = Path.home()
    if target == "claude":
        return home / ".claude" / "skills"
    if target == "antigravity":
        return home / ".gemini" / "config" / "skills"
    if target == "codex":
        return home / ".codex" / "skills"
    if target == "project":
        if not project_dir:
            raise ValueError("--project-dir is required when --target project")
        return Path(project_dir).resolve() / ".claude" / "skills"
    raise ValueError(f"Unsupported target: {target}")


def install_skill(src: Path, dst: Path, mode: str, force: bool, dry_run: bool) -> str:
    """Install one skill directory via symlink or copy."""
    if dst.exists() or dst.is_symlink():
        if not force:
            return f"SKIP (exists): {dst}"
        if not dry_run:
            if dst.is_symlink() or dst.is_file():
                dst.unlink()
            else:
                shutil.rmtree(dst)

    if dry_run:
        return f"DRY-RUN ({mode}): {src} -> {dst}"

    dst.parent.mkdir(parents=True, exist_ok=True)
    if mode == "symlink":
        os.symlink(src, dst)
    else:
        shutil.copytree(src, dst)
    return f"INSTALLED ({mode}): {src.name} -> {dst}"


def main() -> int:
    """CLI entrypoint for NVYLO skill installer."""
    parser = argparse.ArgumentParser(description="Install NVYLO centralized skills.")
    parser.add_argument("--target", required=True, choices=["claude", "antigravity", "codex", "project"])
    parser.add_argument("--project-dir", help="Target project root when --target project")
    parser.add_argument("--mode", default="symlink", choices=["symlink", "copy"])
    parser.add_argument("--skill", action="append", help="Install only named skill(s)")
    parser.add_argument("--force", action="store_true", help="Overwrite existing skills at destination")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without modifying disk")
    args = parser.parse_args()

    try:
        dest_root = resolve_dest(args.target, args.project_dir)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    all_skills = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    if args.skill:
        wanted = set(args.skill)
        selected = [p for p in all_skills if p.name in wanted]
        missing = wanted - {p.name for p in selected}
        if missing:
            print(f"ERROR: unknown skill(s): {', '.join(sorted(missing))}", file=sys.stderr)
            return 2
    else:
        selected = all_skills

    for src in selected:
        print(install_skill(src, dest_root / src.name, args.mode, args.force, args.dry_run))

    print(f"\nDone: {len(selected)} NVYLO skill(s) processed for target '{args.target}' ({dest_root}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
