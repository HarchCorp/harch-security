# ADR-C1 — The operational core is a separate, real service

Date: 2026-12-27 · Chantier 148 · Status: accepted

## Context

Until now the Harch product experience (run record, engagement desk, report
reader) has been a *demonstrated* product: client-side reference
implementations rendering a public, fictional corpus (`components/canon.ts`).
The transition the founder set: build the foundations of what Harch will
*actually be* — engagement and scope management, persistent operational
records, execution orchestration, evidence with integrity and traceability,
the finding lifecycle, customer access and isolation, safe execution
boundaries, and recovery from process failure.

## Decision

The operational core is a Python package and service (`harch-core`, in
`core/`), **not** part of the Next.js site, with these boundaries:

1. **Language: Python.** The operational domain (HTTP agents, security
   tooling, evidence processing) is Python-native; the deployment target is a
   service we control, not the marketing site's serverless host.
2. **Own persistence.** A real database (SQLite first — see ADR-C6), real
   migrations, the operational record of record. Nothing durable lives in the
   website.
3. **The site stays honest.** The website remains the demonstrated product;
   it may state that the core exists and is tested, and must not imply any
   customer has used it. The desk-to-core wiring is explicit future work.
4. **The only target in-tree is owned.** A loopback fixture estate
   (`meridian_local`) built by us. Attacking it is authorized by construction.
   No code path executes against a host that was not scope-authorized, and the
   default scope authorizes only the fixture.

## Consequences

- The core is exercised by its own tests and CI, not by the site's build.
- The repo carries two worlds: `app/` (demonstrated product, Vercel) and
  `core/` (operational platform, deployable elsewhere). `.vercelignore`
  excludes `core/`.
- Every capability claim splits cleanly into "exists in core, tested" vs
  "still a demonstration" — the distinction the product's honesty depends on.
