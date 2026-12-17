---
name: nvylo-review-git
description: >-
  Two-stage code review, blast-radius PR analysis, git worktree isolation, merge
  conflict resolution, and atomic secret-safe commits. Use when reviewing code,
  managing parallel branches, resolving conflicts, or preparing to commit/merge.
---

# NVYLO Review & Git Craft

## Two-Stage Code Review Protocol

Always separate **Spec Compliance** from **Code Quality**—never approve pretty code that misses a requirement.

1. **Stage 1 — Spec & Blast-Radius Check**:
   - Does the diff satisfy every acceptance criterion with zero unrequested scope creep?
   - Inspect callers, shared types, migrations, and public APIs for unintended side effects.
   - Verify no secrets, `.env` values, tokens, or debug artifacts (`console.log`, `pdb`) are staged.
2. **Stage 2 — Code Quality & Maintainability**:
   - **Correctness & Edge Cases**: null/empty inputs, concurrency races, error handling, boundary checks.
   - **DRY & Modularity**: extract duplicated logic; keep functions focused and nesting shallow.
   - **Uniform Variant Handling**: prefer lookup tables/mappings over sprawling `if/elif` chains.
   - **Tests**: verify tests actually assert behavior (not mocked tautologies).
3. **Severity Labels**: Classify findings as **Blocker (Must Fix)**, **Major**, **Minor**, or **Nit** with exact `file:line` pointers.

## Git Craft & Worktrees

- **Worktree Isolation**: For parallel tasks or risky refactors, isolate in a dedicated worktree (`git worktree add ../wt-<branch> -b <branch>`).
- **Atomic Commits**: Split tangled working trees into logical, buildable commits. Lint messages for the *why*, not just the *what* (Conventional Commits: `feat:`, `fix:`, `refactor:`, `test:`, `chore:`).
- **Merge Conflicts**: Never blindly accept `ours` or `theirs`. Read both sides' intent, merge behavior carefully, and re-run tests immediately after resolving.
- **Branch Finish Gate**: Before merging or opening a PR, run the full test/lint/build suite and confirm a clean `git status`.
