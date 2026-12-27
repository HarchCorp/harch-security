# Harch — Meridian demonstration package index

> Illustrative — Meridian is a fictional target. The format is the product being built for cohort 01.
> Generated 2026-12-27 from the public demonstration corpus (canon.ts).

Engagement HR-041 · Meridian Commerce · day 68 · 05 findings · 02 open · 03 closed

## Findings

### F-001 — Broken object-level authorization on /api/v1/orders/:id
- severity high · CVSS 8.2 · CWE-284 · status came-back
- endpoint /api/v1/orders/:id · component checkout-web · first seen run 041 · 68 days ago
- The order lookup is authenticated but not tenant-scoped: any registered session of any tenant can read any other tenant's order history by iterating the :id parameter.
- origin: src/api/orders.ts:41 — introduced PR #482 — relax order lookup · 71 days ago
- fix: PR #512 — scope the query by orgId

### F-002 — Permissive policy on the exports bucket
- severity critical · CVSS 9.1 · CWE-732 · status open
- endpoint s3://meridian-exports · component cloud · data platform · first seen run 052 · 34 days ago
- The exports bucket allowed public read on objects written by the reporting job — a chunked URL would have exposed tenant export files.
- origin: infra/policies/exports.json:12 — introduced bucket policy, reviewed 2 quarters ago
- fix: fix drafted — policy scoping to the reporting job, awaiting the change window

### F-003 — Tenant boundary missing on invoice download
- severity high · CVSS 7.4 · CWE-284 · status fixed
- endpoint /api/v1/invoices/:id.pdf · component billing · first seen run 041 · 61 days ago
- The invoice PDF endpoint checked the session but not the tenant — the same missing-ownership class as F-001, in the billing service.
- origin: services/billing/src/routes/invoices.ts:27 — introduced billing v2 migration · last quarter
- fix: PR #491 — scope invoice render to the session tenant

### F-004 — No rate limit on the sign-in endpoint
- severity medium · CVSS 6.5 · CWE-307 · status fixed
- endpoint /api/v1/auth/login · component identity · first seen run 041 · 66 days ago
- The sign-in endpoint accepted unlimited attempts per session and per address — credential stuffing at line rate, no lockout on the account side.
- origin: services/identity/src/routes/auth.ts:18 — introduced identity service, first deploy
- fix: PR #495 — sliding-window limiter on auth routes

### F-005 — Verbose error responses leak stack traces
- severity low · CVSS 3.1 · CWE-209 · status fixed
- endpoint api.meridian.shop — 5xx responses · component checkout-web · first seen run 041 · 63 days ago
- Uncaught exceptions returned a stack trace with framework versions and file paths — recon material, handed over for free.
- origin: src/middleware/errors.ts:9 — introduced first deploy of the error middleware
- fix: PR #496 — error envelope, trace ids, no stacks

## Dropped candidates
- C-017 — SSRF candidate in the webhook processor: Reported by a candidate run — did not reproduce from a clean session. The egress filter held. Dropped, never reported. (run 044)
- C-021 — GraphQL introspection on api.meridian.shop: Enabled on staging only. Out of production scope by the engagement's own rules — dropped with the scope citation attached. (run 047)

## Scope attestation
- 484,233 requests · 0 scope drift · ceiling 60/min enforced
- boundary events: C-017 egress filter held · C-021 stopped by the written scope
