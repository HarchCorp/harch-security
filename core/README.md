# Chantier 148 — the operational core (`core/`)

> **Status**: working code, tested in CI, not yet customer-facing.
> The site (`app/`) is the demonstrated product; this directory is what the
> product is actually built on. The two are deliberately separate worlds until
> the desk is wired to this core (cohort 01's work, not implied today).

## What this is

`harch-core` is the operational kernel of the Harch platform: engagements,
scope as an enforced contract, durable runs, tamper-evident evidence, the
finding lifecycle, tenant-scoped access — as a real Python service with a real
database, a real HTTP API and a CLI, tested end to end (including a
kill -9 crash-recovery test and an evidence-tamper detection test).

What it deliberately is **not**:

- It does not run against any target we do not own. The only target in the
  tree is `harch_core/fixtures/meridian_local.py` — a local fixture estate
  built and owned by Harch (loopback only). Attacking it is authorized by
  construction. There is no code path that reaches any other host except
  through the scope enforcer (deny-by-default), and the default scope for the
  fixture only covers the loopback fixture.
- It is not deployed. It runs where you run it (sandbox, laptop, a VM). The
  production deployment story (Postgres, queues, multi-node workers) is
  documented as the migration path in `docs/adr/ADR-C6-storage.md`.
- It has no customers, no certifications, no SLAs. It has tests.

## Run it

```bash
cd core
pip install -e ".[dev]"        # fastapi, uvicorn, pydantic, httpx, pytest
python -m pytest tests -q      # the full suite (enforcer, chain, recovery, tenancy, API)

# the demo engagement, end to end, on the owned fixture:
harchctl demo                    # or: python -m harch_core.cli demo
harchctl verify                  # verify the evidence chain + attestation
```

`harchctl demo` boots the owned fixture estate on loopback, creates the
engagement, signs the scope, runs the reference agent (every action checked),
files findings with chained evidence, closes one finding by retest, triggers
the regression, and prints the boundary events. `harchctl verify` re-opens the
store and verifies the whole chain from scratch.

The HTTP API: `python -m harch_core.api` (FastAPI/uvicorn, default
`127.0.0.1:8910`; OpenAPI at `/openapi.json` — the contract artifact).

## Layout

```
harch_core/
  domain/        typed model: Engagement, ScopeContract, Run, Finding, Evidence
  storage/      SQLite (WAL), migrations, repositories — the operational record
  safety/       the scope enforcer (deny-by-default, per action) + controls
  evidence/      content-addressed store + hash-chained append-only log + verifier
  orchestration/ run journal, worker, idempotent replay, crash recovery
  agents/        reference agent v0 (deterministic, scope-checked)
  fixtures/      meridian_local — the owned loopback target estate
  access/        principals, hashed tokens, permission checks (tenant isolation)
  api/           FastAPI /v1 — the operational surface
  exports/       package JSON / CSV / MD from the real store
  cli.py         harchctl
docs/adr/        the six architectural decisions
tests/           the proof (incl. crash recovery + tamper detection)
```

## Honesty ledger

- The reference agent is a **reference implementation**: deterministic,
  signature-based, honest about its simplicity. It is not the autonomous
  offensive engine the site describes as being built — it is the loop that
  proves the platform mechanics (enforcement, evidence, lifecycle, recovery)
  work for real.
- Scope "signatures" are HMAC integrity hashes under a platform-held key —
  tamper-evidence, not legal signatures. Real signature flows (customer-held
  keys) are cohort 01.
- Single-node SQLite with `BEGIN IMMEDIATE` leases — one worker host,
  honestly stated. The migration path is written down (ADR-C6).
