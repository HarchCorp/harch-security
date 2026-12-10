# 10 — Foundation Release Delivery Report

> Factual record of the first foundation release (Foundation R1).
> Generated 2026-11-28. Everything below is either executed and evidenced, or
> explicitly listed as unfinished.

## 0. Site redesign — v5 "Dark Console" (2026-11-30)

Founder-directed full visual reboot of the bilingual corporate site, after an
explicit verdict that the previous light corporate theme (single blue on
white, gold-H logo) read as basic and dated. Delivered in-repo on `main`:

- **Method**: live-site screenshots + competitor captures (Cloudflare,
  CrowdStrike, Wiz homepages) analyzed with VLM; two design directions were
  rejected implicitly (pastel-light, gold heritage) in favor of the dark
  cinematic register the security market reads as premium.
- **Identity**: new hexagon-H monogram logo (cyan→azure gradient, SVG,
  `template.py: logo_svg()`), matching favicon; Space Grotesk display /
  Inter body / JetBrains Mono technical labels.
- **Design system v5**: dark console palette (`#05070D` base, `#00E0FF`
  signature cyan, cyan→azure→violet gradient), documented in
  `docs/08_DESIGN_SYSTEM.md` (rewritten).
- **Hero**: SOC-style terminal window (coverage checks, dotted leaders,
  blinking cursor) replacing the flat coverage list — honest by construction;
  deterministic stats band (counts computed from data modules, none invented).
- **UX**: gradient primary buttons with arrow affordance, hover-glow cards,
  glass sticky nav with dark mega menus (last two right-aligned), scroll
  reveal (reduced-motion safe, JS-gated), A–Z catalog sorted alphabetically
  per locale with filter chips and inline-glyph search, numbered process
  lists, FAQ with rotating plus, gradient-hairline CTA panel.
- **QA**: three VLM-assisted passes over full-page screenshots (home FR/EN,
  products A–Z, pricing, contact) — final verdicts 88/90/89 per page,
  "ready to ship at premium level"; natural-scroll reveal verified PASS.
  Fixed en route: corrupted `aref]` selectors in `main.js` v4 block (never
  matched, so v4 nav surfacing was dead), CTA over-load in topbar, label
  redundancies, contrast, section rhythm.
- **Snapshots**: all committed build snapshots regenerated from the same
  generator (`site/`, `harch-test/`, `site_v4/` — now the full v4 build —
  and the root `fr/`+`en/` tree). Root `README.md` / `vercel.json` were
  restored after the root build clobbered them (known sharp edge of running
  `HARCH_OUT=.`, left unfixed in the builder and handled manually).
- **Deployment**: unchanged pipeline — Vercel builds from source
  (`build_v4.py` → `dist`), so the redesign ships on the next deploy of
  `main` with no config change.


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
