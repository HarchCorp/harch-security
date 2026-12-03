# 04 — Harch Model Gateway Specification

> **Historique — Chantier 34 (2026-12-04).** Ce document décrit
> l'application opérateur « Harch Platform » (`src/`, `prisma/`, arbre
> Next.js), retirée de ce dépôt lors du Chantier 34. Le site vivant est le
> générateur statique (`site/src/harch/build_v4.py` → `dist/`). Le document
> est conservé comme trace historique ; l'historique git garde le code.
> Voir `docs/34_CHANTIER34_RAPPORT_FINAL.md`.


> Implemented in `src/server/gateway/`. Everything below exists in code and
> is covered by tests.

## Responsibilities

| Capability | Implementation |
|---|---|
| Provider registry | `ModelProvider` DB rows + code adapters (mock: enabled; glm: disabled) |
| Model registry | `ModelDefinition` per provider (mock/general; glm/5.3, glm/5.4 reserved) |
| Capability descriptions | JSON capability descriptors per model |
| Provider adapters | `mock-provider.ts`, `glm-connector.ts` (refuses while disabled) |
| Policy evaluation | `ModelPolicy` (org default or engagement-scoped) |
| Client-specific policies | engagement-scoped policy takes precedence |
| Data classification | allow-list check before any invocation (SYNTHETIC only by default) |
| Budget enforcement | per-mission token budget + cost budget, checked before invoke |
| Usage accounting | `ModelInvocation` row per call — all outcomes, never only successes |
| Availability status | disabled provider ⇒ PAUSED (no failover) |
| Timeout and retry controls | request timeoutMs parameterized; retries not automatic |
| Audit records | completions and refusals emit `AuditLog` entries |
| Response normalization | `NormalizedResponse` (text, structured, tokens, latency) |
| Structured-output validation | Zod schemas per purpose |

## Enforcement order

1. Provider exists in registry (else DENIED: unknown provider).
2. Provider enabled (else **PAUSED**: disabled-by-default — no rerouting).
3. Model allowed by policy (else DENIED).
4. Data classification allowed (else DENIED).
5. Mission token/cost budget not exhausted (else DENIED).
6. Org hourly rate limit not exceeded (else DENIED).
7. Invoke; on adapter failure or schema-invalid output → FAILED (recorded).

## Mock provider

- Deterministic (sha256 of purpose+role+prompt as seed) — reproducible.
- Generates: planning (≥3 steps), analysis (finding drafts, obviously
  synthetic), validation-support checklists, report-draft markdown.
- Latency simulated (15–55 ms); token estimate = chars/4; cost units = 0.

## GLM connector (disabled)

- Interface implemented; `invoke` refuses while `enabled === false`.
- Enabling requires OWNER + `HARCH_GLM_CONTRACTUAL_CLEARANCE=true`.
- No credentials exist anywhere in the codebase for this connector.

## No-failover guarantee (tested)

Requesting `glm/5.3` while only the mock provider is enabled yields status
**PAUSED** recorded against provider `glm` — the call is never silently
rerouted to `mock`. See `tests/integration/workflow.test.ts`.
