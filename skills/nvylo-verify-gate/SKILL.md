---
name: nvylo-verify-gate
description: >-
  Mandatory pre-completion evidence verification gate and NVYLO skill factory.
  Use before claiming ANY task, fix, test, or build is complete, and when creating
  or upgrading NVYLO skills.
---

# NVYLO Verification Gate & Skill Factory

**Iron Law:**
```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

## Pre-Completion Verification Checklist

Before telling the user anything is fixed, passing, or complete:

1. **Identify Exact Proof Command**: Which test suite, linter, build, typecheck, or script proves the claim?
2. **Run It Fresh After Your Final Edit**: Never rely on memory, stale runs from 5 edits ago, or "should pass".
3. **Inspect Full Output & Exit Code**:
   - Confirm `exit code 0`.
   - Check counts: were tests actually executed (not 0 collected / skipped / mocked out)?
4. **Report Truthfully**:
   - State exact scope, commands run, and observed counts/results.
   - If anything failed, timed out, or was mocked/filtered, state that explicitly.

## NVYLO Skill Authoring & Validation

When adding a new skill to `skills/<name>/`:

1. **Structure**:
   - Required `SKILL.md` with YAML frontmatter (`name` lowercase-hyphenated matching folder name, concise third-person `description` explaining what + when to trigger).
   - Optional `references/` (heavy docs) and `scripts/` (deterministic checks).
2. **Progressive Disclosure**: Keep `SKILL.md` focused (< 200 lines) with iron laws, checklists, and clear commands.
3. **Validate & Security Scan**:

```bash
python3 ../../scripts/validate_skills.py
python3 ../../scripts/skill_security_scan.py ../../skills/<name>/SKILL.md
```
