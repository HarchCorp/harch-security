# ADR-C2 — Durable runs: an append-only journal with idempotent replay

Date: 2026-12-27 · Chantier 148 · Status: accepted

## Context

The founder's requirement list includes "reliable execution orchestration and
agent lifecycle" and "the ability to recover and continue when processes
fail." The strongest existing approach for execution that survives crashes is
durable execution (Temporal's model): every step of a workflow is appended to
a durable event history; after a crash, the workflow is restored by replaying
the history; activities are idempotent so replay is safe. We adopt the
pattern, not the dependency: a single-node worker with a journal is the
honest, testable first rung.

## Decision

1. **Every run has an append-only journal** (`run_events`): state transitions,
   every action attempted (with the enforcer's decision), evidence filed,
   heartbeats, failures. Rows are immutable — no updates, no deletes.
2. **Each journal row carries an idempotency key** unique to (run, step).
   The worker never executes a step whose key is already committed — replay
   after a crash skips completed work and continues the plan.
3. **The journal is hash-chained** (each row's hash covers the previous row's
   hash), giving tamper-evidence over the operational record the same way the
   evidence log does (ADR-C3).
4. **Heartbeats** are journal events; a supervisor marks runs `stalled` when
   the latest heartbeat is older than a lease timeout. `recover()` resumes
   stalled runs from the journal — demonstrated by a real kill -9 test
   (SIGKILL the worker mid-run; restart; the run completes with exactly-once
   evidence).
5. **Single worker host, SQLite `BEGIN IMMEDIATE` lease** — one run is owned
   by one worker at a time. Multi-node worker fleets are the Postgres-era
   migration (ADR-C6), deliberately not faked now.

## Consequences

- A crash loses at most the step in flight — never committed evidence, never
  the run's history.
- Run state is always derivable from the journal (event-sourced state), so
  "persistent engagement state and operational records" is a property of the
  storage design, not a dashboard feature.
- The agent's plan is explicit and replayable, which keeps the reference
  agent deterministic and honest about what it does.
