# ADR-C5 — Tenancy: hashed tokens, permission sets, engagement binding

Date: 2026-12-27 · Chantier 148 · Status: accepted

## Context

The customer-side surfaces (desk, exports, attestation, kill switch) need
"customer access, permissions and isolation" as a real property of the
platform. The strongest multi-tenant SaaS pattern (Postgres RLS and its
equivalents) makes isolation a property of the *storage and session*, not of
each handler remembering to filter. On SQLite there is no RLS primitive, so
the discipline moves to a single, non-optional repository gate.

## Decision

1. **Principals and tokens are real rows**: a principal is `operator` or
   `customer`; a customer principal is bound to exactly one engagement.
   Tokens are random 32-byte secrets shown once; the store keeps only
   `sha256(token)` and compares by hash — never the token itself.
2. **Permission sets are explicit** (`read:desk`, `read:evidence`,
   `export:package`, `run:kill`, `run:start`, `finding:challenge`,
   `finding:retest`, `operate:all`). The API's dependency resolves the token
   → principal → engagement and *every* repository read for customer
   principals is filtered by the bound engagement at the repository layer —
   a handler cannot forget to filter, because the connection's tenant is set
   by the auth dependency, not by the route.
3. **Cross-tenant access is tested as an attack**: a customer token for
   engagement A requesting engagement B's runs, findings, exports and
   attestation must 403 — with a test that proves it, not a comment.
4. **The kill switch is the customer's most sensitive permission**: it is
   granted to the engagement's customer principal and to operators, and
   pulls are audit-logged with the principal that pulled them.
5. **What is deliberately absent, stated**: no passwords, no password reset,
   no email flows, no session cookies, no SSO — cohort 01 work. The token
   is a capability reference, and its design (scoped, revocable, shown once,
   stored hashed) is the foundation those flows will sit on.

## Consequences

- Operator vs customer is a real boundary in the storage layer, exercised by
  tests from both sides.
- The desk's future wiring has an auth model to wire to, instead of
  inventing one under time pressure.
- Token revocation is immediate (a `revoked` flag checked at resolve time).
