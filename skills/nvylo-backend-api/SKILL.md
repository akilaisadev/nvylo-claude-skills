---
name: nvylo-backend-api
description: >-
  Backend and API engineering covering REST/OpenAPI, GraphQL, FastAPI, NestJS,
  edge Workers, Better Auth / OAuth / RBAC, and Stripe webhook-safe billing.
  Use when designing, implementing, or reviewing server endpoints and integrations.
---

# NVYLO Backend & API Engineering

Design predictable, resilient APIs with strict input boundaries, idempotent mutations, and zero auth bypasses.

## API Contract & Design Rules

1. **Consistent Resource & Error Contracts**:
   - Define OpenAPI / GraphQL schemas as living contracts.
   - Use standard HTTP semantics (`200`, `201`, `204`, `400`, `401`, `403`, `404`, `409`, `422`, `429`) and a uniform structured error body (`code`, `message`, `details`, `requestId`).
   - Enforce cursor or bounded pagination on every collection endpoint—never return unbounded arrays.
2. **Boundary Validation & Reliability**:
   - Validate headers, params, query, and body at the edge using typed schemas (Pydantic, Zod, class-validator) before business logic runs.
   - Require **idempotency keys** on payment, provisioning, and webhook-triggered mutations.
   - Set explicit timeouts, bounded retries with jitter, and circuit breakers on all outbound HTTP/SDK calls.
3. **Breaking-Change Prevention**:
   - Never rename/remove response fields or tighten request validation in place without API versioning or deprecation windows.

## Authentication, Authorization & Billing

- **Fail-Closed Auth**: Verify session/JWT signature, expiration, issuer, and audience on every protected route; check resource **ownership / tenant ID** (`IDOR` protection) at the data-access layer, not just "is logged in".
- **Secrets & Tokens**: Hash passwords with Argon2id/bcrypt, store tokens securely (`HttpOnly`, `Secure`, `SameSite`), enforce MFA/2FA verification where sensitive actions occur.
- **Stripe & Payment Webhooks**: Always verify raw-body webhook signatures (`stripe.webhooks.constructEvent`), store processed `event.id` for idempotency, and treat webhooks—not client redirect URLs—as the source of truth for entitlement state.

## Edge & Serverless (`Workers` / `Durable Objects`)

- Keep cold-start bundles tiny, respect CPU/subrequest budgets, and use Durable Objects / distributed locks when strong single-writer coordination is required.
