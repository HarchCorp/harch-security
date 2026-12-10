# HARCH SECURITY — WEBSITE IMPLEMENTATION RESET REPORT

**Date:** 2026-12-11
**Operation:** Full retirement of the legacy website frontend implementation.
**Founder mandate:** Stop the old development process; preserve the Harch Security project; retire the website implementation; leave a clean, documented baseline for a completely new website reconstruction performed separately. No replacement website was built in this operation.

---

## 1. Previous repository state

- Repository: `HarchCorp/harch-security` (public), default branch `main`.
- Pre-reset HEAD: `ec3f07ec` — a 6-commit history created on 2026-12-10:
  - `2946f27` Initial commit
  - `e5a2725` feat(site — chantier 104): the 9 founder captures applied
  - `c8ed326` chore(repo): cleanup before push (.gitignore restored; dist/, upload/, download/, tool-results/, .env, .gnupg/ ignored; files de-indexed)
  - `e43e57f` chore(repo): .footage-cache (216 MB webm) removed from index
  - `ba4a310` fix(site — chantier 105): VLM loop on the live site; 3 root defects fixed; batteries green (build 336 / parity 167 / 13/13 URLs / e2e 10/10)
  - `ec3f07e` chore(qa — chantier 105): live acceptance proofs; Vercel deployment confirmed by fingerprint served on harchsecurity.tech
- Tracked files before reset: **2,172**:
  - `site/src/harch/` — 135 files: the deterministic bilingual (EN/FR) site generator (template, build_v4/build_site/build_pqc/build_modules, viz87/viz88, palantir93, fetch_footage, 14 site_data content modules, assets: CSS visual layers, JS, fonts, hero footage, brand marks, 5 pinned data artifacts)
  - `qa/` — 1,389 files (captures, VLM verdicts, QA batteries per chantier)
  - `prototypes/chantier-91a/` — 162 files (the abandoned prototype experiment)
  - `scripts/` — 154 files (capture / VLM / measure / audit / e2e / serve / report-generation tooling)
  - `research/` — 225 files (Chantier 90 Palantir reference captures, OSINT competitor research, sitemaps, reference HTML captures)
  - `docs/` — 91 files (foundation docs 00–10, ADRs, Phase-0 design research, per-chantier construction reports, design-system lineage docs v10–v25)
  - `api/` — 3 files (lead.py, scan.py, report.py — product serverless functions); `data/seo/` — 2; root configs and state docs
- Branch `feature/foundation-r1` (11 commits, 2026-11-27) — the product foundation (db, core, api, ui, platform, site, tests, docs). Not touched by this reset.
- **About `02651a8`:** the commit referenced by the founder ("chantier 91, phase 3", 2026-12-09) was NOT on any branch. The pre-2026-12-10 main history (Chantier 91 era) had been discarded when `main` was recreated with a fresh root on 2026-12-10. `02651a8` existed only as an unreachable object in GitHub's object store, still resolvable by SHA via the API. It was recovered and re-anchored by this reset (see §2).

## 2. Recovery checkpoint reference (created and pushed BEFORE any deletion)

- Branch **`archive/pre-reset-2026-12-11`** → `ec3f07ec` — the true current state of the retired website implementation.
- Tag **`reset-recovery-2026-12-11`** (annotated) → `ec3f07ec`.
- Branch **`archive/chantier91-state-02651a8`** → `02651a8ef1c9fc7c7c0a58ca7589187401e92eaa` — the founder-referenced Chantier-91 state. Fetched from GitHub by direct SHA (its **188-commit ancestry** came with it) and pushed. That lineage is permanently re-anchored on the remote and no longer at risk from garbage collection.
- All three refs were pushed to origin **before** the reset commit was created. Do not delete these refs.

## 3. Exact categories of files removed (1,818 files, 523,445 lines)

| Category | Files | Content |
|---|---|---|
| `site/src/harch/` (remainder after preservation) | 91 | build_v4.py, build_site.py, build_pqc.py, build_modules.py, build_dictionary.py, template.py, viz87.py, viz88.py, palantir93.py, fetch_footage.py — the deterministic 336-page generation pipeline; assets/css/main.css + main_old_99.css.bak — the accumulated visual layers (v2x / f88 / f91 lineage); assets/js/main.js — old frontend JavaScript; assets/video/ — hero ambient + real footage, posters, stills; `__pycache__` |
| `qa/` | 1,380 | QA evidence, captures, VLM verdicts and batteries validating exclusively the abandoned implementation |
| `prototypes/` | 162 | the chantier-91a prototype experiment |
| `scripts/` | 149 | capture / VLM / measure / audit / e2e / serve / report-generation tooling of the retired website process (5 files kept, see §4) |
| `docs/` | 36 | design-system-v10/21/22/23/24/25.md, clone_protocol_v22.md, CHANTIER-87/88/91/91A/92 construction reports, chantier 24/30/31/32/33 final reports |

The 336-page generated output itself never lived in the repository (`dist/` is git-ignored); it exists only in the Vercel build state, which was deliberately not modified (see §6/§7).

## 4. Important assets and systems preserved

- **Product APIs:** `api/lead.py`, `api/scan.py`, `api/report.py` — serverless functions (contact intake with anti-spam, security scan, report delivery). Live on the existing Vercel deployment; 117/117 local tests pass post-reset.
- **Content source:** `content/site_data_*.py` — 14 modules of verified EN/FR business and technical content (core meta/UI strings, products ×2, solutions, services, sections, offers, method, glossary 50 terms, PQC branch, crypto branch, scan, f88, misc) — moved verbatim from `site/src/harch/`.
- **Data:** `data/seo/` (keywords.csv, sitemap-plan.csv) + `data/reference/` — 5 pinned product artifacts (assessment__reference.json, cbom__reference.json, migration__reference.json, orchestration__reference.json, ecnull_case.json).
- **Brand:** `brand/` — Signal logo marks (mark-dark/light/mono.svg), lockups, favicons, apple-touch icons, 192/512 icons, og-default.png, self-hosted fonts (Archivo, Space Grotesk, IBM Plex Mono; 12 woff2).
- **Research:** `research/` — Chantier 90 Palantir reference captures (162 files), OSINT competitor research, live/pan/cs/cf sitemaps + reference HTML captures, phase1, and the founder reference VLM analyses (`research/founder-refs/`, moved from `qa/chantier91/vlm/founder-refs/`).
- **Documentation:** `docs/` — 00_FOUNDER_CONTEXT … 10_DELIVERY_REPORT, ADRs (6), `docs/design/` Phase-0 research (benchmark, audiences, sitemap plan, tokens, localization, SEO architecture), CHANTIER-90 final report, 34_CHANTIER34 (platform removal record), architecture.md, en-fr-dictionary.md, domain-readiness.md, replication-protocol-v1.md, ia-research-three-leaders.md; CHANTIER-87's COMPETITIVE-INTELLIGENCE.md and EVALUATION-INTELLIGENCE.md moved into `docs/research/`.
- **Config (untouched):** vercel.json (locale redirects, security headers, function config), .vercelignore, Caddyfile, package.json, pyproject.toml, .gitignore.
- **State docs:** README.md (rewritten for the reset), HARCH_SECURITY_STATE.md (reset entry prepended), ECOSYSTEM_ARCHITECTURE.md, ECOSYSTEM_ROADMAP.md, MASTER_ECOSYSTEM_STATE.md.
- **Scripts kept (5):** gpg-wrapper.sh, gen_brand_icons.py (the brand asset generator), test_api_lead.py, test_api_report.py, test_api_scan.py.
- **Branch `feature/foundation-r1`** — untouched.
- **Other repositories and the HarchCorp organization** — untouched (no other repo, setting or project was modified).

## 5. Dependencies identified and protected

- `api/*.py`: standard-library imports only, plus one intra-API import (`api/scan.py` → `api.report.make_token`); **no dependency on `site/`** — verified by import audit. Their function entries in `vercel.json` remain valid.
- `scripts/test_api_*.py`: load `api/` via importlib, stdlib only — kept functional and passing (117/117) after the reset.
- `content/site_data_*.py`: preserved verbatim as content source; they are not standalone-runnable (historical intra-references to the retired builder remain in docstrings, e.g. `site_data_sections.py` mentions `build_site.py` — cosmetic, kept as provenance).
- `vercel.json` buildCommand references the retired `site/src/harch/build_v4.py` — intentional: any future auto-deploy attempt now fails before changing production (frozen production; see §6 and §7).
- `package.json` (docx, image-size) served the retired report generators; left in place as harmless config.
- The three API functions, locale-negotiation redirects and security headers of `vercel.json` protect live behaviour; **production was not modified**.

## 6. Verification results

- Reset is a normal commit on top of `ec3f07ec`; Git history intact; no force-push; no history rewrite.
- Recovery checkpoints pushed before deletion: `archive/pre-reset-2026-12-11`, `archive/chantier91-state-02651a8`, tag `reset-recovery-2026-12-11` — all three confirmed present on the remote by `ls-remote` after the operation (§8).
- Post-reset tree: `site/`, `prototypes/`, `qa/` gone; obsolete generation pipeline removed; preserved trees present: `api/` (3), `content/` (14), `data/` (7), `docs/` (55), `brand/` (25), `research/` (234), `scripts/` (5), root configs and state docs. No obsolete build process remains in the repository.
- Preserved product systems verified functional after the reset: **api/lead 22/22, api/scan 43/43, api/report 52/52 — 117/117 tests pass.**
- Databases and schemas: none tracked in this repository (the platform's Prisma schema lives on `feature/foundation-r1`, untouched); `data/` preserved unchanged.
- No deployment was performed; no Vercel CLI or dashboard action was taken; production was not modified (live-site check recorded in §8).
- No unrelated repository, organization setting or project was modified.

## 7. Remaining limitations and unresolved risks

1. **Vercel auto-deploys from `main`.** The reset push triggers a build that cannot succeed (buildCommand targets removed files). Result: production stays frozen on the last pre-reset deployment — which is exactly the mandate ("do not deploy anything") — but the Vercel dashboard will show a failed build for the reset commit until the new website is built and deployed deliberately.
2. **Commits are not cryptographically signed.** The GPG signing keys used in earlier chantiers (6EE58C35D4149897, 360FE13C) were lost to sandbox recycles and do not exist in this environment. Reset commits are attributed to Vitalcheffe and carry a `Signed-off-by` trailer.
3. **Other unreachable objects from the discarded pre-2026-12-10 history** (e.g. local commits 4409339 / 0c72ba2 mentioned in the state log) remain only in GitHub's object store, recoverable by SHA until garbage collection. The founder-referenced `02651a8` lineage is now permanently re-anchored via `archive/chantier91-state-02651a8`.
4. **The live site still serves the retired frontend** (336 pages) from the existing Vercel deployment until a new website is built and deployed.
5. **Credential hygiene.** The GitHub PAT used for this operation was pasted in plaintext in the conversation; it must be rotated.
6. One historical docstring reference to the retired builder remains in `content/site_data_sections.py` (cosmetic provenance note, intentionally kept).
7. Chantier 90 captures, Chantier 91-era work, prototypes and QA evidence remain accessible through the checkpoint refs — they were removed from the working tree, not from Git history.

## 8. Final Git commit and synchronization status

- **Reset commit: `7336ecd`** — "RESET: retire the legacy website implementation", parent `ec3f07ec`, pushed as a fast-forward (`ec3f07e..7336ecd` — no force-push, no history rewrite). Authored `Vitalcheffe <amineharchelkorane5@gmail.com>` with a `Signed-off-by` trailer (cryptographic GPG signing unavailable — §7.2).
- **Remote refs verified by `ls-remote` after the push:**
  - `refs/heads/main` → `7336ecd` (reset state live on the default branch)
  - `refs/heads/archive/pre-reset-2026-12-11` → `ec3f07ec`
  - `refs/heads/archive/chantier91-state-02651a8` → `02651a8ef1c9fc7c7c0a58ca7589187401e92eaa`
  - `refs/tags/reset-recovery-2026-12-11` → `ec3f07ec` (annotated tag object `6812d08`)
  - `refs/heads/feature/foundation-r1` → `b73354a1` (untouched, unchanged)
- **Live production check after the reset:** `harchsecurity.tech` → HTTP 302 (locale negotiation redirect, unchanged behaviour) and `harchsecurity.tech/en/` → HTTP 200 — the existing deployment still serves; nothing was deployed and nothing was removed from production.
- Working tree clean after the reset commit; `main` synchronized with origin.
- This verification addendum is committed as `chore(qa — reset): post-reset verification record`, the final commit of the operation.

---

**Honest summary:** what was actually deleted — 1,818 tracked files belonging exclusively to the abandoned website implementation (generator, visual layers, prototypes, QA evidence, pipeline scripts, website-specific docs). What was preserved in place or relocated — product APIs, content source, SEO and reference data, brand identity, all research including Chantier 90, foundation documentation, configuration, the foundation branch. What remains active — the three live serverless functions and the frozen production deployment, which were not modified. Nothing was deployed; nothing was destroyed irrecoverably: every removed byte remains reachable through the pushed checkpoint refs.
