# Harch Security

> Autonomous offensive security company, built by **HarchCorp**. The pivot from
> cryptography-first security to autonomous offensive security agents — "the offensive turn" —
> is documented in the founder's letter: [`/writing/the-offensive-turn`](https://harchsecurity.tech/writing/the-offensive-turn).

## What this repository contains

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

## Deployment

The production domain `harchsecurity.tech` serves the Vercel project **`harchsecurity`**
(created in chantier 125, 2026-12-25, after the v2 promotion broke the previous project's
edge routing beyond API repair — full forensic in `qa/chantier125/QA-REPORT-125.md`).

- **Push to `main` → GitHub Actions deploys** (`.github/workflows/deploy.yml`):
  `vercel pull` → `vercel build --prod` → `vercel deploy --prebuilt --prod`.
- `.vercelignore` keeps the retired v1 stack (Python `api/`, `content/`, `site/`, …) out of
  every deployment. Without it Vercel zero-config builds the v1 Python functions and mounts
  them at `/api/*`, hijacking the v2 routes — this was live for a few hours on 2026-12-25.
- The repo cannot be Git-linked to the `harchsecurity` project until a GitHub login
  connection is added to the Vercel account (dashboard → Settings → Login Methods); the
  Actions workflow covers deploys in the meantime.
- The old `harch-security` project keeps the Git integration and still builds — it serves nothing.

`vercel.json` carries security headers and legacy `/en/*`, `/fr/*` redirects to `/`.
Leads from `/contact` POST to `/api/lead` (honeypot + time-trap + caps), stored in Vercel
Blob when `BLOB_READ_WRITE_TOKEN` is set — otherwise recorded in function logs, stated
honestly in the response.

## Reset references — do not delete

- Branch `archive/pre-reset-2026-12-11` and tag `reset-recovery-2026-12-11` — the pre-reset state (`ec3f07ec`, chantier 105) — the source of the Chantier-106 restoration.
- Branch `archive/chantier91-state-02651a8` — the Chantier-91-era state referenced by the founder, with its 188-commit ancestry.
- Branch `feature/foundation-r1` — the original product foundation (2026-11-27).

Everything removed by Chantier 109 remains recoverable through git history. Nothing was force-pushed.
