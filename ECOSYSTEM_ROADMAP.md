# ECOSYSTEM ROADMAP — HarchCorp

> Ranked by impact. Owned by the lead. Last updated: 2026-12-04.
| Rank | Item | Where | Why now | Effort |
|---|---|---|---|---|
| 1 | **Create the 3 Vercel projects** (app / lab / docs) and assign the verified subdomains | Vercel dashboard | The branch is code-complete and CI-green on all three repos; this is the only step between the ecosystem and a fully deployed product surface. No DNS work left (verified 2026-12-03 and re-verified 2026-12-04) | ~10 min, founder-only (the connected Vercel plugin exposes no teams/projects) |
| 2 | **Engine tag `v0.2.0` (+ decide `v0.2.1`)** | harch-crypto-engine | Released versions exist with no git tags; a 0.2.1 bump must be coordinated with cryptomap's parity tests (they pin `engine` metadata) — additive-only | small, coordinated |
| 3 | **Composite PQC classification alignment** | engine `risk.py` + cryptomap `src/lib/risk.ts` | `classify("ml-kem-768")` diverges between Python and TS (unknown vs pqc_standard); fix both KBs together, add parity vectors | small |
| 4 | **Cross-repo dataset sync CI** | engine + cryptomap | Replace the manual PROVENANCE convention with a CI check that cryptomap's committed `data/lab/*.json` matches a fresh engine export (ignoring per-run noise) | medium |
| 5 | **Site QA hardening** | harch-security | Delete dead Wave-1 scripts (`audit_bilingual_seo.py`, `visual_sweep.py`, `audit_routes.py` — hardcoded dead URLs); add a sitemap-uniqueness assertion to the e2e suite (the class of bug fixed in `e63e5f2`); decide honesty bands for solutions/industries pages | small |
| 6 | **Sentinel cross-run enrichment** | harch-sentinel | Normalize over seeded∪fresh records so a KEV-after-NVD arrival enriches instead of overwriting; then alert on total outage | medium |
| 7 | **Cryptomap viewport automation** | harch-cryptomap | Playwright 390px overflow test to automate the "0 px overflow" policy; key `edgeByKey` by `from>to>type` | small |
| 8 | **Design-owner decisions (documented, not blockers)** | harch-security | Hero display treatment (all-caps vs the sentence-case rule) — intentional?; 15px mobile root vs "fixed 16px scale" claim; self-host fonts instead of Google Fonts CDN. All flagged in `HARCH_SECURITY_STATE.md`; all require clone-protocol measurement before changing | decisions |
| 9 | **Engine inventory extensions** | harch-crypto-engine | SPKI public-key PEMs, crv-only JWKs, SSH `serves` edges | medium |
| 10 | **Sentinel scope declaration** | harch-crypto-docs | State explicitly in the architecture that sentinel is intentionally outside the crypto branch (currently implicit) | tiny |

## Definition of done for each item

Verified by the repository's own test suite (or the founder's dashboard for
item 1), committed in the repo's convention (French conventional commits,
signed), recorded in that repo's `*_STATE.md` and re-ranked here.

## Standing rules (unchanged)

- Honesty policy ecosystem-wide: no invented claims, clients, certifications.
- No breaking changes to frozen contracts (graph schema 1.0, report parity,
  EN/FR parity) without a coordinated ADR in harch-crypto-docs.
- Preserve: engine stdlib-only, lab code isolation, sentinel independence,
  single marketing surface (harchsecurity.tech).
