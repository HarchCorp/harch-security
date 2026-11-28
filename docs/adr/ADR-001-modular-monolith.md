# ADR-001 — Modular monolith

**Status:** Accepted (2026-11-28)

## Context

Harch Security needs an internal production platform for its AI workforce.
Options: microservices, serverless functions, or a modular monolith.

## Decision

Build a **modular monolith**: one Next.js application with clean domain
boundaries (services, gateway, API layer), one relational database.

## Rationale

- The team is small; operational overhead of microservices buys nothing yet.
- One deployable simplifies tenant isolation, audit and transactional integrity
  (the mission state machine must never be split across services).
- Domain boundaries (`src/server/services`, `src/server/gateway`) keep
  extraction possible later where justified.

## Consequences

- Extraction to services remains possible per module if scale demands it.
- All state transitions share one transactional store — audit integrity by
  construction.
