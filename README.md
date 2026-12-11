# Harch Security

> AI-native cybersecurity company built by **HarchCorp**.
> **Status:** resumed from the pre-reset checkpoint by founder mandate ("continue what already exist"), then driven through Chantiers 106–108 — the VLM perfection loop, the « Go copy all of this » Palantir references, and the global evaluation (996 page-loads measured, 5 functional ruptures repaired, verdict live PASS). Chantier 109 (« delete every old thing ») removed the accumulated legacy the build no longer needs; the deployed artifact is ~23 MB lighter and every page stayed byte-identical (sha256 verified against production). Production deploys from `main` on push.

## What this repository contains (post-109)

- **`site/`** — the deterministic bilingual (EN/FR) 336-page site generator; `build_v4.py` imports the content modules from the canonical `content/` location (no duplication). Build: `python3 site/src/harch/build_v4.py && python3 scripts/fingerprint_assets_65.py` → `dist/`. The 5 pinned product artifacts (assessment, cbom, migration, orchestration, ecnull_case) live canonically in `site/src/harch/data/`, sha256-verified at load time by `build_modules.py`.
- **`api/`** — the product serverless functions: `lead.py` (contact intake, anti-spam, privacy-first), `scan.py` (post-quantum readiness scan), `report.py` (report delivery). Live on the existing Vercel deployment; 43/43 local tests pass.
- **`content/`** — `site_data_*.py`: 14 modules of verified EN/FR business and technical content — the canonical content source.
- **`brand/`** — the Signal logo marks and lockups, favicons, icons, og image and self-hosted fonts (Archivo, Space Grotesk, IBM Plex Mono).
- **`docs/`** — the governing documentation: `clone_protocol_v22.md` (the permanent execution prompt), design systems v23 «Harmattan» / v24 «Direction» / v25 «Parcours», `architecture.md`, ADRs, the v25 design manifests and tokens, the EN/FR dictionary (generated).
- **`scripts/`** — the active toolchain: `fingerprint_assets_65.py` (post-build asset pipeline — part of the Vercel buildCommand — now also purges unreferenced media), `test_build.sh` (battery), the eval108 measurement harness (capture/VLM/measure), the three API test suites, serve/audit tools, `screenshot_intake.py` (v22 caliper), `gpg-wrapper.sh` (signing).
- **`qa/chantier65/`** — the fingerprint report, regenerated at every build; **`qa/chantier108/`** — the global-evaluation QA evidence (current record); **`qa/chantier109/`** — this chantier's report.
- **`HARCH_SECURITY_STATE.md`** — the project memory (every chantier's status entry, batteries, findings, next steps).

## Reset references — do not delete

- Branch `archive/pre-reset-2026-12-11` and tag `reset-recovery-2026-12-11` — the pre-reset state (`ec3f07ec`, chantier 105) — the source of the Chantier-106 restoration.
- Branch `archive/chantier91-state-02651a8` — the Chantier-91-era state referenced by the founder, with its 188-commit ancestry.
- Branch `feature/foundation-r1` — the original product foundation (2026-11-27).

Everything removed by Chantier 109 (old research captures, superseded QA evidence, one-off chantier scripts, legacy docs, dead media) remains recoverable through git history. Nothing was force-pushed.

## Deployment

Vercel auto-deploys from `main`; the build command runs `build_v4.py` then `fingerprint_assets_65.py`, so pushes to `main` deploy deliberately-verified builds (local dist is byte-verified against what production serves before pushing).
