# 02 — System Architecture

> **Historique — Chantier 34 (2026-12-04).** Ce document décrit
> l'application opérateur « Harch Platform » (`src/`, `prisma/`, arbre
> Next.js), retirée de ce dépôt lors du Chantier 34. Le site vivant est le
> générateur statique (`site/src/harch/build_v4.py` → `dist/`). Le document
> est conservé comme trace historique ; l'historique git garde le code.
> Voir `docs/34_CHANTIER34_RAPPORT_FINAL.md`.


> The architecture of what is actually built in this release.

## Shape

A **modular monolith**: one Next.js 16 application containing the corporate
website, the operator platform, the API layer and the domain services. No
microservices, no GPU infrastructure, no managed dependencies beyond the
app/database boundary.

```
┌────────────────────────────────────────────────────────────┐
│ Next.js 16 (App Router, TypeScript)                        │
│                                                            │
│  (site)        public corporate website (6 pages)          │
│  (auth)        operator login                              │
│  (platform)    operator application (guarded route group)   │
│  api/*         JSON API (auth, catalog, workflow, gateway)   │
└───────────────────────────┬────────────────────────────────┘
                            │
┌───────────────────────────┴────────────────────────────────┐
│ Domain services (src/server/services)                        │
│  catalog.ts   clients, engagements, authorizations          │
│  workflow.ts  missions, tasks, findings, validation,         │
│               reports, costs, audit reads                   │
└───────────────────────────┬────────────────────────────────┘
                            │
┌───────────────────────────┴────────────────────────────────┐
│ Harch Model Gateway (src/server/gateway)                     │
│  provider registry → policy → budgets → invoke → account    │
│  mock-provider.ts (enabled)  glm-connector.ts (disabled)    │
└───────────────────────────┬────────────────────────────────┘
                            │
                 Prisma 6 → SQLite (dev) / PostgreSQL-ready
                 + append-only audit log
```

## Route groups

- `(site)` — public marketing pages, no auth.
- `(auth)/login` — credential login (scrypt + DB sessions, HttpOnly cookie).
- `(platform)` — server-guarded operator app; every page resolves the session
  and redirects unauthenticated visitors.

## Data model (prisma/schema.prisma)

Identity & tenancy: `Organization`, `User`, `Session`.
Commercial slice: `Client`, `Engagement`, `AuthorizationRecord`.
Mission pipeline: `Mission`, `MissionTask` (records `executedBy` for
separation-of-duties), `Finding`, `Evidence` (content-hash), `Report`,
`CostRecord`.
AI workforce: `AgentRole` (four logical roles).
Gateway: `ModelProvider`, `ModelDefinition`, `ModelPolicy`,
`ModelInvocation` (usage accounting; refusals included).
Traceability: `AuditLog`.

## Mission state machine

```
PLANNING → EXECUTING → VALIDATION → REPORTING → COMPLETED
     └──────────┴────────────┴──────────────┘ (any → PAUSED)
```

Illegal transitions are rejected in the service layer (tested). A mission can
only be COMPLETED when a FINAL report exists. Status advances walk the ladder
one legal step at a time.

## Vertical slice (implemented and browser-tested)

Client → Engagement → Authorization → Mission → Plan (coordinator, gateway)
→ Tasks (gateway per purpose) → Findings (PROPOSED + evidence) → Independent
human validation → Report FINAL → Mission COMPLETED → Cost records → Audit.

## Extension points (deliberately not built yet)

- Customer-facing access (stage 2) — auth roles already anticipate it.
- GLM connector activation — interface exists, disabled by default.
- Object storage for evidence binaries — evidence currently records hashes
  and descriptions of synthetic content.
- Durable job queue — tasks are operator-triggered; background scheduling is
  a backlog item, not a silent assumption.
