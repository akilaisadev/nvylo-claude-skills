---
name: nvylo-database
description: >-
  Database architecture, PostgreSQL/Supabase/Neon best practices, Prisma/ORM
  modeling, zero-downtime lock-safe migrations, EXPLAIN query tuning, ClickHouse
  analytics, and data quality auditing. Use for schema design or DB optimization.
---

# NVYLO Database & Data Engineering

Treat schemas and production migrations with extreme care: data outlives application code.

## Schema & Security Design

1. **Normalize First, Denormalize Measuredly**:
   - Use explicit foreign keys, `NOT NULL` constraints, `CHECK` invariants, and `timestamptz` (UTC) for all timestamps.
   - Use `numeric` (never `float`) for money and financial quantities.
2. **Row-Level Security (RLS) & Multi-Tenancy**:
   - Enable RLS on tenant tables in Postgres/Supabase; index columns referenced in RLS predicates (`tenant_id`, `user_id`) so policies do not trigger sequential scans.
   - Enforce least-privilege DB roles (`app_readwrite`, `migrations_admin`) rather than running app traffic as superuser.

## Zero-Downtime Migrations

- **Never take long `ACCESS EXCLUSIVE` locks blindly**:
  - Create indexes with `CREATE INDEX CONCURRENTLY` (outside a transaction block).
  - Add nullable columns first, backfill in bounded batches, add `NOT NULL` via `CHECK (...) NOT VALID` + `VALIDATE CONSTRAINT`.
  - Deploy expand-and-contract across releases when renaming or dropping columns so old app instances do not crash mid-rollout.
- Always write and test a concrete **rollback / recovery plan** before applying destructive DDL.

## Query Tuning & Data Quality

- Run `EXPLAIN (ANALYZE, BUFFERS)` on non-trivial queries; eliminate N+1 loops, unindexed foreign keys, and `SELECT *` over wide tables.
- For OLAP/ClickHouse workloads, design `ORDER BY` sorting keys around primary filter cardinality and avoid high-frequency small single-row inserts (batch writes).
- Audit critical pipelines for schema drift, orphaned foreign keys, duplicate natural keys, and stale partition windows.
