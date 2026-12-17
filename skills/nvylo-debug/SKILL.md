---
name: nvylo-debug
description: >-
  Systematic 4-phase root-cause debugging. Use whenever encountering ANY bug,
  failing test, production error, regression, build failure, or unexpected behavior,
  before proposing or applying any fix.
---

# NVYLO Systematic Debugging

**Iron Law:**
```
NO FIXES WITHOUT ROOT-CAUSE INVESTIGATION FIRST
```
Guessing and patching symptoms wastes time and creates cascading bugs.

## Phase 1: Reproduce & Observe

1. Read the **complete** error message, stack trace, and logs—never skim past line numbers.
2. Reproduce reliably with a minimal command or test case.
3. Check recent changes (`git diff`, `git log -n 10`, lockfile/env changes).

## Phase 2: Trace & Isolate

1. **Backward Dataflow Trace**: Start where the bad value or crash occurs and trace backward to the exact origin where valid state turned invalid.
2. **Binary Search / Minimal Repro**: Strip unrelated code or bisect commits (`git bisect`) until only the faulty boundary remains.
3. **Multi-Component Boundaries**: Log actual inputs/outputs at every boundary (client -> API -> queue -> DB) rather than assuming where the contract broke.

## Phase 3: Single-Hypothesis Test

1. State one falsifiable hypothesis: *"X happens because Y returns Z when W occurs."*
2. Run the smallest diagnostic check (log, unit test, debugger probe) to confirm or refute Y.
3. **3-Strike Escalation**: If 3 consecutive fix hypotheses fail, STOP patching. Re-evaluate your architectural assumptions with the user before making a 4th edit.

## Phase 4: Minimal Fix & Regression Lock

1. Write a **failing regression test** reproducing the exact bug (`nvylo-tdd`).
2. Apply the minimal root-cause fix (never suppress errors or weaken assertions to make tests pass).
3. Run the full relevant test suite and verify zero regressions (`nvylo-verify-gate`).
