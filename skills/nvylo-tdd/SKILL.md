---
name: nvylo-tdd
description: >-
  Iron-law Test-Driven Development (Red-Green-Refactor), Vitest/Jest/Pytest
  strategies, pairwise combinatorial testing (PICT), property-based testing, and
  mutation checks. Use when implementing any feature, bugfix, or refactor.
---

# NVYLO Test-Driven Development (TDD)

**The Iron Law:**
```
NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
```
If you wrote production code before watching a failing test, delete the production code and start from the test.

## Red-Green-Refactor Loop

1. **RED — Write One Failing Test**:
   - Test **observable behavior** at a clean module seam (public API, domain function, route handler), not internal private helpers.
   - Use real collaborators or lightweight fakes; never mock the very unit under test.
2. **VERIFY RED — Watch It Fail**:
   - Run the test runner and confirm it fails **for the expected reason** (missing behavior/assertion failure, not a syntax or import typo).
3. **GREEN — Minimal Implementation**:
   - Write the simplest production code that makes the failing test pass. No speculative generalization yet.
4. **VERIFY GREEN — Watch All Pass**:
   - Re-run the test suite and confirm zero warnings and zero regressions.
5. **REFACTOR — Clean Up While Green**:
   - Remove duplication, extract clear helpers, keep tests green after every edit.

## High-Signal Testing Techniques

- **Pairwise Combinatorial Testing (PICT)**: When testing features with many interacting options (OS x Browser x AuthMode x Plan), build a pairwise parameter matrix rather than ad-hoc random cases or exponential brute force.
- **Property-Based Testing**: For parsers, serializers, financial math, state machines, and invariants (`roundtrip(x) == x`, `balance >= 0`), add property tests (e.g., `fast-check`, `hypothesis`, `proptest`).
- **Anti-Patterns to Reject**:
  - Never relax or skip assertions to turn a suite green.
  - Never assert `mock.toHaveBeenCalled()` as proof that real integration works.
  - Never share mutable state across tests (ensure isolation and parallel safety).
