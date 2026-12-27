# Harch Security

> Autonomous offensive security company, built by **HarchCorp**. The pivot from
> cryptography-first security to autonomous offensive security agents — "the offensive turn" —
> is documented in the founder's letter: [`/writing/the-offensive-turn`](https://harchsecurity.tech/writing/the-offensive-turn).

## What this repository contains

- **`core/`** — the operational core (chantier 148): the engine behind the demonstrated product —
  engagements with hashed, sealed scope contracts; deny-by-default scope enforcement checked on
  every action (targets, exclusions, rate ceiling, testing window, kill switch); durable runs on
  an append-only, hash-chained journal with idempotent replay and crash recovery (a killed worker
  resumes from its journal); content-addressed evidence on a tamper-evident hash chain with a
  byte-level verifier; the finding lifecycle (candidate → reported → challenged → retest → closed →
  regression); tenant-scoped access with hashed tokens; a `/v1` HTTP API (the contract the
  engagement desk will be wired to) and the `harchctl` CLI. Python, its own test suite (60 tests,
  including a real SIGKILL crash-recovery test and database-level tamper-detection attacks) and
  its own CI. The only target in-tree is the owned loopback fixture estate
  (`harch_core/fixtures/meridian_local.py`) — attacking it is authorized by construction.
  Run: `cd core && pip install -e ".[dev]" && python -m pytest tests -q`, then
  `python -m harch_core.cli demo` for the full story end to end.
- **`app/` + `components/` + `lib/`** — the harchsecurity.tech website: a Next.js 16 (App Router,
  TypeScript, Tailwind CSS v4) application. Marketing pages, guides, essays, the lead intake API
  and the SEO infrastructure (sitemap, robots, RSS, JSON-LD, dynamic OG images) all live here.
  Build: `npm install && npm run dev` (port 3000) — production: `npm run build && npm start`.
- **`brand/`** — the Harch signal marks and lockups, favicons, icons, OG baseline and the
  self-hosted fonts (Archivo, Space Grotesk, IBM Plex Mono). Canonical — never edit casually.
- **`content/` + `site/` + `api/*.py`** — the retired v1 site (bilingual post-quantum generator)
  and its content modules. Kept for history and reference; not part of the current deployment.
- **`scripts/` + `qa/`** — the historical toolchain and QA evidence (chantiers 65–123).
- **`docs/`** — governing documentation of the v1 era (clone protocol, design systems v23–v25, ADRs).

## Design system (v2 « Papier / Offensive »)

Warm paper `#f6f4ef`, near-black ink `#1a1815`, hairline 1px rules, one acid accent `#b5e02e`
reserved for actions, proof and live states — never decoration. Space Grotesk display, Archivo
body, IBM Plex Mono labels. Dark "night" sections `#151412` alternate with paper. The tokens live
in `app/globals.css` (`@theme`); shared primitives in `components/ui.tsx` and `components/page.tsx`.

## Honesty rules

The site describes a platform in development: status chips mark what is **in the lab**, **next**
(cohort 01, early 2027) and **planned**. No invented customers, benchmarks, certifications or
integrations. All product mocks are labeled illustrative (Meridian is a fictional target).
`/status` is the source of truth for the state of the build.

The operational core (`core/`) is real working code with its own tests and CI — but it is not
deployed and not customer-facing, and nothing on the site implies otherwise. The demonstrated
product (run record, engagement desk, report reader) still renders the public Meridian corpus;
the core runs its own lab engagement against the owned fixture estate only. The reference agent
in the core is a reference implementation, not the autonomous offensive engine.

## Deployment

The production domain `harchsecurity.tech` serves the Vercel project **`harchsecurity`**.
The GitHub ↔ Vercel Git integration is live: **every push to `main` auto-deploys** and
posts the `Vercel – harchsecurity` commit status — poll that status after pushing, then
verify the deployment. The domain is attached to the live project via the
**`Ops — production domain`** workflow (chantier 132, 2026-12-25); until that chantier it
had been stuck on the retired `harch-security` project (broken edge routing, 404 since
2026-12-23).

- `.vercelignore` keeps the retired v1 stack (Python `api/`, `content/`, `site/`, …) out of
  every deployment. Without it Vercel zero-config builds the v1 Python functions and mounts
  them at `/api/*`, hijacking the v2 routes — this was live for a few hours on 2026-12-25.
- `Deploy harchsecurity.tech (manual backup)` — the prebuilt-CLI deploy workflow, now
  **manual-only**: the Vercel free-plan upload quota (`api-upload-free`, 5000/24h) made it
  fail on every push from chantier 127 to 131 while the Git integration already covered
  deploys.
- The retired `harch-security` project keeps auto-building but serves nothing.

`vercel.json` carries security headers and legacy `/en/*`, `/fr/*` redirects to `/`.
Leads from `/contact` POST to `/api/lead` (honeypot + time-trap + caps), stored in Vercel
Blob when `BLOB_READ_WRITE_TOKEN` is set — otherwise recorded in function logs, stated
honestly in the response.

## Reset references — do not delete

- Branch `archive/pre-reset-2026-12-11` and tag `reset-recovery-2026-12-11` — the pre-reset state (`ec3f07ec`, chantier 105) — the source of the Chantier-106 restoration.
- Branch `archive/chantier91-state-02651a8` — the Chantier-91-era state referenced by the founder, with its 188-commit ancestry.
- Branch `feature/foundation-r1` — the original product foundation (2026-11-27).

Everything removed by Chantier 109 remains recoverable through git history. Nothing was force-pushed.
