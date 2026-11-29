# 10 — Foundation Release Delivery Report

> Factual record of the first foundation release (Foundation R1).
> Generated 2026-11-28. Everything below is either executed and evidenced, or
> explicitly listed as unfinished.

## 1. Audit (Phase 0) — completed

| Integration | Result |
|---|---|
| GitHub | Identity verified (`Vitalcheffe`); HarchCorp org inventoried (10 repos); **no existing harch-security repo**; brand docs reused |
| Vercel | No teams / no projects exist; read-only integration — no deployment created |
| Figma | Connected; files not enumerable without team ID — no assets consumed |
| Gmail | Scoped read-only search; Z.ai threads exist (~15); no mailbox mutations |

Full evidence: `docs/01_AUDIT_BASELINE.md`.

## 2. Delivered — corporate website

Six public pages (`/`, `/company`, `/capabilities`, `/technology`,
`/methodology`, `/contact`) implementing the Harch brand system v2 with the
sky-500 Security accent and crosshair-grid signature (ADR-006). Content rules
honored: capabilities marked planned vs built; no invented customers,
certifications, PASSI, partnerships, history or contact details. Browser-
verified: all routes 200, interactive pipeline section functional, mobile
responsive.

## 3. Delivered — Harch Platform foundation

- **Vertical slice (browser-tested end to end):** Client → Engagement →
  Authorization → Mission → gateway planning → 5 tasks executed → 7 findings
  with hashed evidence → independent validation (self-validation refused
  structurally) → report FINAL → mission COMPLETED → costs + audit recorded.
- **Model Gateway:** provider registry, policy evaluation (models,
  classifications), token/cost budgets, org rate limit, usage accounting for
  all outcomes, structured-output validation, audit events. Mock provider
  enabled (deterministic); **GLM connector disabled by default** with a
  double-gate (OWNER permission + `HARCH_GLM_CONTRACTUAL_CLEARANCE` env flag).
- **No-failover guarantee tested:** requesting GLM while only mock is
  enabled yields PAUSED recorded against glm — never rerouted.
- **Tenant isolation tested:** cross-tenant reads NotFound; lists scoped by org.
- **RBAC + separation of duties enforced in code** (5 operator roles; the
  task executor cannot validate their own findings).
- **Auth:** scrypt + DB sessions + HttpOnly cookies; demo accounts seeded
  (synthetic).

## 4. Quality evidence (executed)

- ESLint: 0 errors · `tsc --noEmit`: 0 errors · vitest: **22/22 passed**
  (14 unit + 8 integration incl. full workflow, isolation, gateway
  enforcement).
- Browser (agent-browser): login → platform; full mission lifecycle in the
  UI; finalization refused while findings unvalidated; audit page shows the
  complete trace; mobile 390×844 verified.

## 5. Blockers and unfinished work (honest list)

1. **GitHub delivery — RESOLVED (2026-11-30):** `HarchCorp/harch-security`
   (private) now carries the complete history on `main` at merge `63a116db`:
   the v4 build line (waves 1–4, `build_v4.py`, Vercel build-from-source,
   mega-menu generator fix) integrated with the market-parity v2 line (site,
   flagship `harch-test/` build, docs, research). `feature/foundation-r1`
   and PR #1 were already present from the earlier delivery. Delivered by
   git CLI with a founder-supplied PAT — the token was never written to
   disk, never echoed in outputs, and no MCP-plugin call was used. The v2
   `site/` snapshot was also repaired in the same pass: 8,254
   locale-concat hrefs (`/enindustries/…` → `/en/industries/…`) fixed
   across 217 files (`scripts/fix_locale_hrefs.py`).
2. Vercel preview not created (read-only integration; no deployment tool).
3. Figma deliverables not produced (no enumerable files without a team ID).
4. No production build executed (dev-server verification only in this
   environment).
5. Playwright e2e suite, 2FA, evidence object storage, report PDF export —
   backlog (`docs/09_BACKLOG.md`).

## 6. Repository destination decision

`HarchCorp/harch-security` — new repository (verified non-duplicate), private
to match the organization's other repositories. Planned branch:
`feature/foundation-r1` → draft PR to `main`. No merges without approval.

## 7. Cost model status

Measured (synthetic): token accounting per invocation, latency, model-call
counts, human-validation effort records — all visible via `/api/costs`.
Zero real spend; no verified GLM price table exists (inventing one is
forbidden) — see `docs/05_COST_MODEL.md`.

## 8. Remaining founder decisions unchanged

See `docs/00_FOUNDER_CONTEXT.md` — open decisions were neither answered nor
assumed. The Z.ai contractual inquiry remains a blocking dependency
(`docs/06_ZAI_DEPENDENCY_REGISTER.md`); nothing was sent.
