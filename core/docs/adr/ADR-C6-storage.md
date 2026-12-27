# ADR-C6 — Storage: SQLite (WAL) first, Postgres as the written migration path

Date: 2026-12-27 · Chantier 148 · Status: accepted

## Context

The core needs a real persistent operational record now, running in CI, on
laptops, in sandboxes — with a credible path to production shape later. The
strongest pattern for multi-tenant SaaS at maturity is Postgres with
row-level security; adopting it today would buy isolation primitives we
cannot yet exercise (no deployed service, one worker host) while adding an
environment dependency the test matrix does not need.

## Decision

1. **SQLite with WAL, one file per installation** (`HARCH_DB`, default
   `core/var/harch.db`, gitignored). Every write goes through the
   repository layer; the schema is migrated by ordered, checksumed
   migrations recorded in `schema_migrations`.
2. **The SQL is deliberately boring and portable**: plain SQL, no
   SQLite-specific types beyond what Postgres also speaks, integer
   timestamps, TEXT ids. The repository layer is the seam — the swap point
   for Postgres.
3. **The migration path is written down, not improvised later**:
   - Postgres + RLS replaces the repository's engagement filter (the
     repository-level tenant gate becomes a session-level `tenant_id` —
     ADR-C5's discipline survives the move, enforced by the database
     instead of the repository);
   - the run journal and evidence log are natural table partitions;
   - `BEGIN IMMEDIATE` leases become `SELECT … FOR UPDATE SKIP LOCKED`
     worker queues (multi-host workers);
   - the hash chains (ADR-C3) are unaffected — they are content-level, not
     storage-level.
4. **Single-writer honesty**: SQLite WAL + one worker host is stated as a
   limit of the current core, in code comments and in the README — not
   worked around with cleverness.

## Consequences

- CI, sandboxes and laptops run the whole platform (fixture estate included)
  with zero external services.
- The persistence design is event-first (append-only tables, hash chains),
  so the eventual Postgres move is a driver swap, not a redesign.
- No ORM: repositories are explicit SQL with the queries visible where
  engineers will read them.
