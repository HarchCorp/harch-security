# 05 — Cost Model (explicit assumptions)

> No real money is spent in this phase. The platform measures usage so that
> **real** operating costs can later be derived from records instead of
> guesses. Every number below is labeled verified, estimated or assumption.

## What is measured (implemented)

Per `ModelInvocation` and per `CostRecord`:

- Model calls per mission and per organization (count).
- Input/output/total tokens per call (estimated as chars/4 by the mock
  provider — an **estimate**, flagged as such).
- Cost units per call (**bookkeeping units, not currency**): mock provider
  carries 0 units; the accounting structure exists for real providers).
- Latency per call (measured).
- Human validation effort: one HUMAN_VALIDATION cost record per validated
  finding (0 units, estimate source).
- Per-mission aggregates via `/api/costs` (usage summary included).

## Verified facts in this phase

- Mock provider usage cost: **0 real spend** — no provider accounts exist,
  no purchases were made, no subscriptions exist.
- Development infrastructure: the sandbox/git tooling used is the only
  consumed infrastructure; no paid services were engaged by this engineering
  phase.

## Estimates and assumptions

- Token accounting (`chars/4`) is an approximation that will be replaced by
  provider-reported usage when a real connector activates.
- Currency bookkeeping defaults to MAD; amounts are synthetic placeholders
  (0) until a real pricing input exists.
- GLM pricing is **not** recorded here because no verified price schedule has
  been reviewed; inventing one is forbidden. When contractual engagement
  starts, verified per-token prices enter this table.

## Open cost questions (to be answered by measurement, not guesses)

- Cost per completed mission (requires real provider pricing).
- Cost per accepted finding (requires validation-effort baselining).
- Infrastructure baseline (hosting decision pending).

## Reporting

The delivery report for each phase will read aggregated numbers from the
platform itself — the point of building cost visibility first.
