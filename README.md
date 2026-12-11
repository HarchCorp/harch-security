# Harch Security

> AI-native cybersecurity company built by **HarchCorp**.
> **Status:** after the 2026-12-11 founder-mandated reset (see `RESET_REPORT.md`), the founder ordered the site **resumed from what already exists** ("continue what already exist"). The website implementation was restored from the `archive/pre-reset-2026-12-11` checkpoint and continues as **Chantier 106**: the VLM perfection loop ran against the rebuilt site, 7 real defect classes were fixed and all batteries are green. Production deploys again from `main` on push.

## What this repository contains (post-resume, Chantier 106)

- **`site/`** — the deterministic bilingual (EN/FR) 336-page site generator, restored verbatim from the pre-reset checkpoint; `build_v4.py` imports the content modules from the canonical `content/` location (no duplication). Build: `python3 site/src/harch/build_v4.py && python3 scripts/fingerprint_assets_65.py` → `dist/`.
- **`api/`** — the product serverless functions: `lead.py` (contact intake, anti-spam, privacy-first), `scan.py` (post-quantum readiness scan), `report.py` (report delivery). Live on the existing Vercel deployment; 117/117 local tests pass.
- **`content/`** — `site_data_*.py`: 14 modules of verified EN/FR business and technical content — the canonical content source.
- **`data/`** — `seo/` (keywords, sitemap plan) and `reference/` (5 pinned product artifacts: assessment, cbom, migration, orchestration, ecnull_case).
- **`brand/`** — the Signal logo marks and lockups, favicons, icons, og image and self-hosted fonts (Archivo, Space Grotesk, IBM Plex Mono). Generator: `scripts/gen_brand_icons.py`.
- **`research/`** — Chantier 90 Palantir reference captures, OSINT competitor research, live/pan/cs/cf sitemaps, reference HTML captures, founder reference analyses.
- **`docs/`** — foundation documentation (00–10), ADRs, Phase-0 design research, chantier construction reports (incl. the 36 restored with the reprise).
- **`scripts/`** — the full toolchain (restored): capture / VLM / measure / e2e / serve / batteries, plus `gpg-wrapper.sh`, `gen_brand_icons.py` and the three api test suites.
- **`qa/chantier106/`** — the resume-chantier QA evidence (captures, VLM verdicts, measurements, report).
- **`RESET_REPORT.md`** — the complete 2026-12-11 reset report (what was removed, preserved, protected, verified).

## Reset references — do not delete

- Branch `archive/pre-reset-2026-12-11` and tag `reset-recovery-2026-12-11` — the pre-reset state (`ec3f07ec`, chantier 105) — the source of the Chantier-106 restoration.
- Branch `archive/chantier91-state-02651a8` — the Chantier-91-era state referenced by the founder, with its 188-commit ancestry.
- Branch `feature/foundation-r1` — the original product foundation (2026-11-27).

The historical QA evidence (1,380 files) and chantier-91a prototypes (162) remain recoverable through these refs (not in the working tree); Chantier-106 evidence lives in `qa/chantier106/`. Git history is intact; nothing was force-pushed.

## Deployment

Vercel auto-deploys from `main`; since the Chantier-106 restoration the build command is valid again, so pushes to `main` deploy deliberately-verified builds (local dist is byte-verified against what production serves before pushing).

## Non-negotiable constraints (unchanged)

- No real customer data — synthetic fixtures only.
- No claims of certifications, PASSI qualification, customers or history.

## License

Proprietary — HarchCorp. All rights reserved.
