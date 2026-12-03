# MASTER ECOSYSTEM STATE — HarchCorp

> Lead-agent coordination file. Last updated: 2026-12-04 (session 1 of the
> six-repo audit + development program). One state file per repository lives at
> that repository's root (see table). This file is the single cross-repo view.

## What the ecosystem is

HarchCorp operates one coherent security-engineering ecosystem across six
repositories, deployed on four surfaces:

| Repository | Role | Deploy surface | Repo state file |
|---|---|---|---|
| `harch-security` | Bilingual (EN/FR) corporate site, 294 pages, deterministic pure-Python generator | https://harchsecurity.tech (Vercel, auto-deploy from `main`) | `HARCH_SECURITY_STATE.md` |
| `harch-sentinel` | CTI observatory: 5-source ingestion → provenance gate → committed JSON snapshot → static site | https://harchcorp.github.io/harch-sentinel/ (GitHub Pages) | `HARCH_SENTINEL_STATE.md` |
| `harch-crypto-engine` | Cryptographic risk engine (discovery, NIST IR 8547 scoring, dependency graph v0.2.0, reporting, CLI) — Python stdlib only | none (pip-style package + CLI; feeds cryptomap) | `CRYPTO_ENGINE_STATE.md` |
| `harch-cryptomap` | Product application: Next.js 16 + TS risk port, parity-tested | app.harchsecurity.tech (**Vercel project pending**) | `CRYPTOMAP_STATE.md` |
| `harch-crypto-lab` | Charter-governed mathematical research laboratory (RSA/Shor/PQC notes + protocol experiments) | lab.harchsecurity.tech (**Vercel project pending**) | `CRYPTO_LAB_STATE.md` |
| `harch-crypto-docs` | Governance: ADR-E001..E006, architecture, methodology, operations runbooks | docs.harchsecurity.tech (**Vercel project pending**) | `CRYPTO_DOCS_STATE.md` |

Cross-repo contracts and the architecture map: `ECOSYSTEM_ARCHITECTURE.md`.
Priorities: `ECOSYSTEM_ROADMAP.md`.

## Session 1 — 2026-12-04 (verified work, all pushed, all commits GPG-signed)

Six dedicated parallel agents audited one repository each; the lead
cross-checked, screenshot/VLM-audited the live site and pushed a second QA pass.

| Repository | Commits | Key fixes (evidence in repo state file) | Verification |
|---|---|---|---|
| harch-security | `e63e5f2` `5472f06` `fa1c3cf` `06c65bc` `b91cc2e` | sitemap URL duplication (320→294); missing honesty bands on 7 product pages; base-build output-directory bug that overwrote production `vercel.json`; + lead pass: no-JS invisible content (`html.js` scoping), duplicate Google-Fonts `@import`, "Get Started" title case, About EN/FR duplicated phrase, group-page hero lede repeated in signature section | test_build 11/11, e2e 51/51, live redeploy verified (sitemap 294, `/vercel.json` 404, honesty band live) |
| harch-sentinel | `212350e` `4a6a884` `9941c35` | cold-store pipeline bug (orphaned records), total-outage guard, committed `scripts/validate_data.py` wired into CI + pre-commit, workflow timeouts | 44/44 tests; 1964 records = index = stats, 0 orphans; cold-run simulation |
| harch-crypto-engine | `f959b5e` `fa265dd` `7f12401` `2a0a11b` | SHA-1/MD5 signature-path scoring never applied; Ed25519/X25519/DSA keys misclassified as `ec`; openssl 1.1.x/LibreSSL DN form; JWK compact-JSON regex; CLI tracebacks → clean exit 2 | 62/62 unit tests (was 38), selftest 31/31, **output formats unchanged, zero score drift** |
| harch-cryptomap | `36e6d55` `dab840c` `6005898` `c2b3e48` | parser silently dropped 4/34 graph nodes + 8/33 edges (`source-reference` alias) — real data loss; 16 hand-computed parity vectors; PROVENANCE/README/methodology realigned with engine v0.2.0 | 35/35 tests, lint/typecheck/build clean, `SOURCE REFERENCES` group verified in prerendered `/demo` |
| harch-crypto-lab | `38c61ec` `2dca3d1` `130a894` | provable math error ("~66 bits" → 61, RSA-768→RSA-250); undefined bits/year rate when two records share a year | both experiments re-run exit 0; E1 cross-checked incl. 12 Carmichael numbers; external audit harness |
| harch-crypto-docs | `2c00856` `66fe3ae` `13be7e9` `2fa93c5` | engine test counts 36→38; architecture.md console-removal correction (Chantier 34); deployment.md DNS re-verification dated 2026-12-04 | link check 15 files/23 links, 0 broken; engine↔cryptomap dataset parity proven byte-identical; every major factual claim verified against source repos |

Total: 24 signed commits across six repositories, one session.

## Commit signing (the standing rule)

- 100% of commits are signed. Git identity: `Vitalcheffe <amineharchelkorane5@gmail.com>`.
- Signing key: GPG EdDSA `68A077D4BCBC6FE0F3D086154D6BCCADE76760F2`, generated
  in this workspace (`config/gnupg`, wrapper `config/git-gpg.sh`). Public key:
  `harch_signing_key.pub` (delivered with reports; add it once in GitHub →
  Settings → SSH and GPG keys → *New GPG key* to turn every signature into a
  green **Verified** badge).
- Conventions to keep: French conventional commits `type(scope) : description`;
  "chantier" numbers are coordinated here, not minted ad hoc; honesty policy
  (no invented claims/clients/certifications) applies ecosystem-wide.

## Ecosystem-level blockers (none of these are code)

1. **Three Vercel projects pending** (app / lab / docs subdomains): DNS verified
   2026-12-03; code green on all three. Founder action in the Vercel dashboard
   (~10 min) — runbook: `harch-crypto-docs/operations/deployment.md`. The
   connected Vercel plugin exposes no teams/projects, so this cannot be done
   from the agent workspace.
2. **Engine has no git tags** despite released 0.1.0/0.2.0; tag + optional 0.2.1
   bump must be coordinated with cryptomap's parity tests first.
3. **GitHub MCP was not available inside subagent sandboxes** — open
   issues/PRs were checked via authenticated REST where possible (none open on
   any of the six repos at audit time); re-verify before relying on it.

## Lead's next-step queue

See `ECOSYSTEM_ROADMAP.md` for the full ranked plan. Top three:
(1) founder creates the 3 Vercel projects and flips the "pending" labels;
(2) engine tagging/version coordination + cryptomap parity re-run;
(3) harch-security follow-ups (delete dead Wave-1 scripts, add sitemap-uniqueness
check to e2e, decide solutions/industries honesty bands).
