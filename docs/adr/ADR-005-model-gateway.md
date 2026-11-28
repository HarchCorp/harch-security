# ADR-005 — Harch Model Gateway design

**Status:** Accepted (2026-11-28)

## Context

Founder decisions: GLM-first, Harch-owned infrastructure, **no automatic
failover**, agents never hold credentials, policies enforced outside agents.

## Decision

All model access passes one facade (`src/server/gateway/index.ts`):

1. **Provider registry** — code-level adapters (mock: enabled; GLM:
   disabled) mirrored in a DB registry for operator visibility.
2. **Policy evaluation** — engagement-scoped or org-default policy: allowed
   models, allowed data classifications, token and cost budgets per mission.
3. **Rate limit** — org-level hourly cap (120 invocations) as runaway guard.
4. **Invocation** — normalized request/response; timeout parameterized.
5. **Structured-output validation** — Zod schemas per purpose (planning,
   analysis, validation support, report draft).
6. **Accounting** — every call recorded (completed, denied, paused, failed)
   with tokens, latency, cost units, truncated summaries; audit events
   emitted for completions and refusals.

### No-failover semantics

- Unknown provider → DENIED.
- Registered but disabled provider (GLM) → **PAUSED** with recorded reason;
   the request is never rerouted to another provider.
- Budget/classification/rate violations → DENIED with recorded reason.

### GLM activation gate

Enabling the GLM provider requires OWNER permission **and** the environment
flag `HARCH_GLM_CONTRACTUAL_CLEARANCE=true`, which must only be set after
written Z.ai contractual compatibility is established. The refusal (including
the attempt) is audited.

## Consequences

- The mock provider is deterministic — reproducible tests and demos.
- Cost units are bookkeeping-only this phase (mock = 0 units); the accounting
  structure is what matters until real providers activate.
