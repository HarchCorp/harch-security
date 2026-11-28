# ADR-002 — Technology stack

**Status:** Accepted (2026-11-28)

## Context

The org's flagship repo (`HarchCorp/harch-corp`) already runs Next.js 16 +
React 19 + TypeScript + Prisma + Tailwind 4 + shadcn/ui in production-shaped
code. The audit (docs/01) found no existing Harch Security code.

## Decision

Adopt the same proven stack: **TypeScript + Next.js 16 (App Router) + Prisma +
Tailwind CSS 4 + shadcn/ui + Zod + Vitest**. Brand fonts: Inter + Space Mono.

## Rationale

- Organization consistency: same patterns, same hiring profile, same
  deployment story (Vercel-ready).
- Type safety end-to-end; Zod validates every mutation at the boundary.
- SQLite in development with a PostgreSQL-ready schema — no premature infra.

## Rejected alternatives

- Python/FastAPI backend: justified for specialized security tooling later,
  not for the platform core today.
- Python SDK alignment exists in the org (harchos-sdk-python), but the
  platform's domain benefits from one language.
- Redis/queues/GPU infra: unnecessary now; recorded in the backlog instead.
