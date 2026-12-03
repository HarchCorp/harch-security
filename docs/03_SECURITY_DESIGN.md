# 03 — Security Design: Data Classification and Tenant Isolation

> **Historique — Chantier 34 (2026-12-04).** Ce document décrit
> l'application opérateur « Harch Platform » (`src/`, `prisma/`, arbre
> Next.js), retirée de ce dépôt lors du Chantier 34. Le site vivant est le
> générateur statique (`site/src/harch/build_v4.py` → `dist/`). Le document
> est conservé comme trace historique ; l'historique git garde le code.
> Voir `docs/34_CHANTIER34_RAPPORT_FINAL.md`.


> Enterprise readiness starts in the foundations. Everything below is
> **implemented and tested**, not aspirational.

## Data classification

Three levels are modeled: `SYNTHETIC`, `INTERNAL`, `RESTRICTED`.
**Only SYNTHETIC is permitted in this phase.** The enforcement points:

1. `createAuthorization` refuses non-SYNTHETIC classifications — the
   constraint is structural, not advisory.
2. The Model Gateway denies any call whose data classification is not in the
   active policy's allow-list (default: SYNTHETIC only) — tested.
3. Every client and engagement record carries its classification, so the
   platform can state processing restrictions before any live integration.

## Tenant isolation

- Every organization-scoped query filters by `orgId` at the service layer;
   cross-tenant reads raise `NotFound` (verified by tests and by
   browser-driven attempts).
- Isolation is enforced by the **application and persistence layers**, never
   by instructions to AI agents.
- Sessions bind a user to one organization; a session cannot reference another
   tenant's records.

## RBAC

Permission matrix in code (`src/lib/rbac.ts`), checked in every service
operation. VIEWER is read-only; gateway configuration is OWNER-only;
`finding:validate` is held by VALIDATOR and OWNER.

## Separation of duties

`MissionTask.executedBy` records who ran the proposing ANALYSIS task.
`canValidateFinding` refuses validation when the validator is the proposing
executor. Verified twice in the browser during delivery (owner blocked,
validator allowed).

## Session and credential handling

- scrypt password hashing (`node:crypto`, 16-byte salt, 64-byte key).
- Opaque session tokens (32 random bytes, hex) in the DB; HttpOnly, SameSite
  cookies; server-side revocation; 12-hour expiry.
- No secrets in source: `.env` is git-ignored; `.env.example` documents
  variables. No credentials in frontend code.

## Input validation and error handling

- Every API mutation validates through Zod schemas; invalid payloads return
  structured 400 responses.
- Service errors map to 400/403/404 — no stack traces leak to clients.
- Gateway refusals are recorded with reasons; the platform fails closed.

## Audit trail

Append-only `AuditLog`: actor (USER/AGENT:role/SYSTEM), action, entity,
metadata JSON. Verified during delivery: 5×COST_RECORDED, 7×FINDING_VALIDATED,
6×GATEWAY_INVOCATION_COMPLETED, MISSION_PLANNED, TASK_EXECUTED×5,
REPORT_FINALIZED, MISSION_STATUS_CHANGED for one mission lifecycle.

## Safe error handling around the AI layer

- Model outputs are drafts; no autonomous professional determination.
- No production changes, no active testing against third-party systems.
- Structured-output validation gates machine-readable outputs; failures are
  recorded, not silently accepted.

## Known gaps (honest list)

- No 2FA/password reset flow yet (backlog).
- Evidence content is described + hashed, not stored as binary objects.
- Rate limits are org-hourly, not per-mission-minute (fine at this scale).
- `Security configuration checks` in CI are limited to lint/typecheck/test
  suites; a dedicated dependency scanner is a backlog item.
