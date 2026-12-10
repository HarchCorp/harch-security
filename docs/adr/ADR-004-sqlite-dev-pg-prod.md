# ADR-004 — SQLite in development, PostgreSQL-ready in production

**Status:** Accepted (2026-11-28)

## Context

The platform needs persistence now; production hosting/data-residency is an
open founder decision.

## Decision

Develop and test against **SQLite** (`db/custom.db`, `db/test.db`), through
Prisma with a schema that remains **PostgreSQL-compatible** (no
SQLite-specific column types; statuses are strings validated in application
code).

## Rationale

- Zero infrastructure cost in the synthetic phase (no purchases allowed).
- One `DATABASE_URL` swap moves to PostgreSQL when the hosting decision lands.
- Enum-free schema keeps both engines on the same migration path.

## Consequences

- Status/classification values are validated by constants + Zod instead of DB
  enums (single source of truth: `src/lib/domain.ts`).
- Full-text and JSON features of PostgreSQL are avoided until the switch.
