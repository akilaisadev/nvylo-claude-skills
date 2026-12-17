---
name: nvylo-architect
description: >-
  System architecture, domain modeling, boundary design, and implementation planning.
  Use after requirements are clear to design module seams, write ADRs, plan legacy
  modernization, or decompose specs into executable test-first tasks.
---

# NVYLO Architect

Turn approved specs into resilient, modular architectures and ordered, verifiable execution plans.

## Core Principles

- **Design at the Seams**: Prefer clean module boundaries, explicit dependency injection, and shallow nesting over clever abstractions.
- **No Premature Microservices**: Default to a well-structured modular monolith unless scaling, compliance, or team boundaries require separate deployables.
- **Document the Why**: Record significant trade-offs in Architecture Decision Records (`docs/adr/NNNN-title.md`) with Context, Options Considered, Decision, and Consequences.

## Workflow

1. **Map Existing System**:
   - Trace entry points, data stores, external integrations, and blast radius.
   - Identify tightly coupled hotspots before proposing new modules.
2. **Define Domain Model & Contracts**:
   - Specify schemas, invariants, ownership boundaries, and error semantics.
   - Keep external boundary validation strict (parse, don't validate).
3. **Decompose Into Vertical Slices**:
   - Order tasks so each slice delivers a testable, end-to-end invariant (DB/domain -> API/logic -> UI/CLI) rather than giant horizontal layers.
   - For each task, name:
     - Exact files to create/modify
     - Failing test to write first (`nvylo-tdd`)
     - Verification command to prove completion
4. **Legacy Modernization Strategy** (when touching legacy code):
   - Never rewrite blind. First write characterization tests pinning current behavior.
   - Use Strangler Fig routing to migrate slice by slice with reversible feature flags.

## Output Template for Implementation Plans

- **Architecture Summary** (components, data flow, invariants)
- **ADR / Trade-offs** (key choices & why)
- **Ordered Tasks** (Task ID, owned files, RED test spec, implementation target, verify command)
