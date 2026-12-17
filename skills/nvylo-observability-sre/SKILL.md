---
name: nvylo-observability-sre
description: >-
  Site Reliability Engineering, OpenTelemetry instrumentation, Sentry error triage,
  SLI/SLO design, chaos engineering, incident command, performance profiling, and
  Cloud FinOps. Use when instrumenting systems, triaging production issues, or
  hardening reliability and cost.
---

# NVYLO Observability & SRE

Make systems debuggable in production before an outage forces you to guess in the dark.

## Telemetry & OpenTelemetry

- Emit structured JSON logs with correlation IDs (`trace_id`, `span_id`, `request_id`)—never log PII, passwords, tokens, or raw payment data.
- Instrument critical paths with OpenTelemetry traces, RED metrics (**R**ate, **E**rrors, **D**uration histograms), and bounded-cardinality labels (never put `user_id` or unbounded URLs into metric labels).
- Configure Sentry / error tracking with source maps, release tags, environment separation, and actionable breadcrumbs.

## SLOs, Alerting & Incident Response

- **SLI / SLO Design**: Define user-centric SLIs (availability, p95/p99 latency, freshness) and error budgets rather than noisy CPU alerts.
- **Multi-Window Burn-Rate Alerts**: Page humans only on fast error-budget burn that threatens the SLO; route slow drift to tickets.
- **Incident Command**:
  1. Mitigate user impact first (rollback, feature flag kill-switch, traffic shift) before deep forensics.
  2. Maintain a timestamped incident log.
  3. Write blameless Post-Incident Reviews (PIRs) with concrete, tracked corrective actions.

## Profiling & Cloud FinOps

- Profile CPU/memory flamegraphs under realistic load before micro-optimizing; verify latency/memory deltas with before/after benchmarks.
- Tag cloud resources by service/environment/owner, detect idle NATs/unattached volumes/over-provisioned clusters, and track unit economics (cost per 1k requests).
