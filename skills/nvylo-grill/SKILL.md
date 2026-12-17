---
name: nvylo-grill
description: >-
  Relentless specification interrogator and design-tree explorer. Use before writing
  code whenever a feature idea, architecture brief, or product spec has unresolved
  decisions, edge cases, or ambiguous domain terminology.
---

# NVYLO Grill — Spec & Decision Interrogator

Resolve every ambiguity **before** a single line of production code is written.

## When to Trigger

- New feature requests, greenfield projects, or major refactors
- Any prompt where data ownership, failure modes, auth rules, or UX edge states are unstated
- When asked to brainstorm, spec out, or ticket a workflow

## Interrogation Protocol

1. **Explore the Repo First**: Read existing schemas, routes, configs, and `GLOSSARY.md` / `ADR`s before asking questions the codebase already answers.
2. **Walk the Decision Tree One Branch at a Time**:
   - Ask concise, focused questions (offer a recommended default for each).
   - Never dump a 20-question wall; resolve one branch (scope -> domain model -> permissions -> failure/edge states -> rollout) then move to the next.
3. **Challenge Hidden Assumptions**:
   - What happens on duplicate submissions / retries (idempotency)?
   - What happens when the user has zero items, 10,000 items, or loses network mid-flow?
   - Who can read/mutate this resource (tenant isolation / RBAC)?
   - What is explicitly **out of scope** for this iteration?
4. **Sharpen Vocabulary**:
   - Eliminate vague prose ("that thing in the sidebar"). Establish canonical nouns/verbs and record them in `docs/GLOSSARY.md` if the repo uses one.
5. **Synthesize the Spec**:
   Once every branch is resolved, output a crisp specification containing:
   - Goal & Non-Goals
   - Domain Entities & State Transitions
   - Interface / API / UI Contract
   - Acceptance Criteria (testable assertions, not vague wishes)
   - Risk & Migration Notes

## Exit Gate

Do not proceed to implementation until the user confirms the synthesized spec or explicitly asks you to proceed with your recommended defaults.
