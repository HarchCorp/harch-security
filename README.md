# Harch Security

> AI-native cybersecurity company built by **HarchCorp**.
> **Status:** the legacy website implementation was fully retired on **2026-12-11** (founder-mandated reset). This repository now holds the preserved Harch Security project assets — product APIs, verified content, data, brand identity, research and documentation — as a clean baseline for a completely new website reconstruction in a separate effort. No replacement website has been built here.

## What this repository contains (post-reset, 2026-12-11)

- **`api/`** — the product serverless functions: `lead.py` (contact intake, anti-spam, privacy-first), `scan.py` (post-quantum readiness scan), `report.py` (report delivery). Live on the existing Vercel deployment; 117/117 local tests pass.
- **`content/`** — `site_data_*.py`: 14 modules of verified EN/FR business and technical content (products, solutions, services, offers, method, glossary, PQC / Cryptographic Intelligence branch, crypto branch). The content source for the next website.
- **`data/`** — `seo/` (keywords, sitemap plan) and `reference/` (5 pinned product artifacts: assessment, cbom, migration, orchestration, ecnull_case).
- **`brand/`** — the Signal logo marks and lockups, favicons, icons, og image and self-hosted fonts (Archivo, Space Grotesk, IBM Plex Mono). Generator: `scripts/gen_brand_icons.py`.
- **`research/`** — Chantier 90 Palantir reference captures, OSINT competitor research, live/pan/cs/cf sitemaps, reference HTML captures, founder reference analyses.
- **`docs/`** — foundation documentation (00–10), ADRs, Phase-0 design research, CHANTIER-90 report, platform removal record (34). Historical records, not binding for the next build.
- **`scripts/`** — `gpg-wrapper.sh`, `gen_brand_icons.py`, and the three api test suites.
- **`RESET_REPORT.md`** — the complete 2026-12-11 reset report (what was removed, preserved, protected, verified).

## Reset references — do not delete

- Branch `archive/pre-reset-2026-12-11` and tag `reset-recovery-2026-12-11` — the last complete state of the retired website implementation (`ec3f07ec`, chantier 105).
- Branch `archive/chantier91-state-02651a8` — the Chantier-91-era state referenced by the founder, with its 188-commit ancestry.
- Branch `feature/foundation-r1` — the original product foundation (2026-11-27).

The retired implementation (site generator, 336-page pipeline, visual layers, prototypes, QA evidence) is recoverable only through these refs. Git history is intact; nothing was force-pushed.

## Deployment

Vercel auto-deploys from `main`, but production is deliberately frozen at the last pre-reset deployment: the legacy build command can no longer succeed (see `RESET_REPORT.md` §7). The next website will be built and deployed as a deliberate act, from this baseline.

## Non-negotiable constraints (unchanged)

- No real customer data — synthetic fixtures only.
- No claims of certifications, PASSI qualification, customers or history.

## License

Proprietary — HarchCorp. All rights reserved.
