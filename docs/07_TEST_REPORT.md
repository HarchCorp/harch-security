# 07 — Test and Validation Report

> Results actually executed on 2026-11-28 (UTC). Nothing below is claimed
> without a run behind it.

## Suites

```
bun run lint          → ESLint: PASS (0 errors, 0 warnings)
bun run typecheck     → tsc --noEmit: PASS (0 errors)
bun run test          → vitest: 2 files, 22 tests, 22 passed, 0 failed
```

## Unit tests (14) — tests/unit/domain.test.ts

- Mission state machine: legal transitions, illegal jumps rejected,
  PAUSED as recovery path.
- RBAC: OWNER full; ANALYST denied validation/gateway-config; VIEWER
  read-only; unknown role denied.
- Separation of duties: self-validation blocked.
- Password hashing round-trip; stable content hashes.
- Mock fixtures: ≥3 planning steps; findings drafts obviously synthetic;
  ≥3 validation checks; report drafts carry human-approval statements.

## Integration tests (8) — tests/integration/workflow.test.ts

1. **End-to-end vertical slice** (the acceptance workflow): client →
   engagement → authorization → activation → mission → gateway planning →
   all tasks executed → findings proposed with hashed evidence →
   self-validation blocked → independent validation → report FINAL →
   mission COMPLETED → invocations/costs/audit verified.
2. Illegal mission transition rejected.
3. **Tenant isolation**: cross-tenant reads raise NotFound; lists scoped.
4. **GLM disabled**: PAUSED, recorded, and **no failover to the mock
   provider** (provider stays glm in the record).
5. Unknown provider denied.
6. Non-synthetic classification denied.
7. Policy-restricted model denied.
8. Mission token budget exhaustion denied.

## Browser verification (agent-browser, this delivery)

- All 6 public pages + /login + /platform respond 200.
- Login → platform session flow works.
- **Full golden path in the UI**: mission created → plan generated (5 tasks)
  → all 5 tasks run via gateway → 7 findings proposed → owner self-validation
  REFUSED (structural) → validator validated all 7 → finalization REFUSED
  while 2 findings remained unvalidated → report FINAL → mission COMPLETED.
- Audit page shows the complete trace (5 COST_RECORDED, 7 FINDING_VALIDATED,
  6 GATEWAY_INVOCATION_COMPLETED, 5 TASK_EXECUTED, MISSION_PLANNED,
  REPORT_FINALIZED, MISSION_STATUS_CHANGED).
- Interactive Tesla-style pipeline section switches content on click.
- Mobile (390×844): nav collapses to hamburger; layout holds.
- No page errors; console clean (React devtools notice only).

## Known gaps in verification honesty

- No automated end-to-end browser suite yet (manual browser verification
  performed; Playwright suite is backlog).
- No production build run in this environment (dev server verified; build
  script present).
