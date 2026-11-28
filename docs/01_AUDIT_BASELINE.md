# 01 — Environment Audit Baseline (Phase 0)

> Evidence-based audit performed before any code was written. Executed
> against the connected integrations on 2026-11-28.

## GitHub — verified findings

- **Authenticated identity:** `Vitalcheffe` (Amine Harch el korane, company
  "Harch Corp", Casablanca, Morocco) — matches the expected account.
- **Organization:** `HarchCorp` (id 281466601) exists with 10 repositories:
  `harch-corp` (flagship, Next.js/TypeScript), `harchos-server`,
  `harchos-sdk-python`, `harchos-sdk-js`, `harchos-grafana-plugins`,
  `harchos-cli`, `harchos-terraform-provider`, `harchos-examples`,
  `harch-atelier`, `.github` (org profile). All private.
- **No existing Harch Security repository** — organization-wide search and a
  global `harch-security in:name` search returned zero results. Creating
  `HarchCorp/harch-security` is therefore **not** duplication.
- **Personal account:** 27 public repositories reviewed; none related to
  Harch Security.
- **Flagship repo inspected:** `harch-corp` — Next.js 16 + React 19 + Prisma 6
  + Tailwind 4 + shadcn/ui + next-auth + next-intl stack; brand documents
  `HARCH_BRAND_SYSTEM.md` and `HARCH_DESIGN_SYSTEM_V2.md` reused for this
  project's visual identity. Branches: `main` + two stale `vercel/*` install
  branches. Recent commits authored by Vitalcheffe.
- **Security observation (reported, not modified):** a `.env` file is committed
  at the root of `harch-corp`. This unrelated repository was not touched; the
  observation is recorded here for the founder to remediate.

## Vercel — verified findings

- The connected Vercel account exposes **no teams** and no linked Git
  projects (`list_teams` and `get_git_deployment_context` both empty).
- No existing deployments to preserve; no production domains in play.
- The available Vercel integration is read-only (no deployment tool), so
  **no preview deployment was created by this session**. The repository
  remains Vercel-ready (`vercel.json` not required; standard Next.js output).

## Figma — verified findings

- Connected as "Amine" (amineharchelkorane5@gmail.com).
- The integration cannot enumerate files without a team/project ID, and no
  Harch Security design file reference was provided. **No Figma assets were
  consumed or produced.** Design tokens for this release are documented in
  `docs/08_DESIGN_SYSTEM.md` and implemented directly in code.

## Gmail — verified findings (read-only, scoped)

- Searches limited to project-relevant terms. A "Z.ai" search returned ~15
  relevant threads; "Harch" matched mostly GitHub notifications.
- No consolidated Z.ai inquiry draft was identified within the reviewed
  draft list; unrelated personal correspondence was not browsed further.
- **No email was sent, forwarded, archived or deleted** — the mission
  forbids mailbox mutations without separate authorization.

## Conclusions

1. Source of truth for Harch Security: new repository `HarchCorp/harch-security`.
2. Brand: reuse Harch brand system v2 (neutral palette, Inter + Space Mono,
   emerald CTA, one accent per subsidiary — sky-500 chosen for Security,
   documented as an assumption).
3. Stack: align with the organization's proven Next.js + TypeScript + Prisma
   stack (see ADR-002).
4. Deliverables hosted on a feature branch; no merges to `main`, no public
   deployments, no purchases.
