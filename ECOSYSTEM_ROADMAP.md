# ECOSYSTEM ROADMAP — HarchCorp

> Ranked by commercial impact. Owned by the lead. Last updated: 2026-12-04 (session 2 — commercial layer).
| Rank | Item | Where | Why now | Effort |
|---|---|---|---|---|
| 0 | **Sell the offer that now exists** — traffic to `/pqc-assessment` + founder handles inbound `topic=audit` mail | harch-security + founder | The published-fee PQC assessment (€1.9K/€4.9K/€12.5K) is live and conversion-wired; every next dollar depends on demand reaching it. SEO: the page is in sitemap 0.9 with FAQPage JSON-LD; next: Google Search Console verification, a LinkedIn post by the founder, listing on security directories | ongoing, founder + lead |
| 1 | **Create the 3 Vercel projects** (app / lab / docs) and assign the verified subdomains | Vercel dashboard | Cryptomap now carries its conversion section — the app is the demo asset behind the offer; it is deployed nowhere until the project exists. Code-complete, CI-green; DNS verified. Runbook: `harch-crypto-docs/operations/deployment.md` | ~10 min, founder-only |
| 2 | **Engine tag `v0.2.0` (+ decide `v0.2.1`)** | harch-crypto-engine | Released versions exist with no git tags; a 0.2.1 bump must be coordinated with cryptomap's parity tests (they pin `engine` metadata) — additive-only | small, coordinated |
| 3 | ~~Free-tier lead magnet~~ **DONE — Chantier 36 live**: `/pqc-scan` (free TLS scan, Vercel Python function `api/scan.py`) — see master state | harch-security | Shipped & verified in production (11/11 browser checks). Next increment on top of it: SEO discovery (Search Console), a "scan your own estate" multi-host export (email-gated) as the second rung | small |
| 4 | **Composite PQC classification alignment** | engine `risk.py` + cryptomap `src/lib/risk.ts` | `classify("ml-kem-768")` diverges between Python and TS (unknown vs pqc_standard); fix both KBs together, add parity vectors | small |
| 5 | **Cross-repo dataset sync CI** | engine + cryptomap | Replace the manual PROVENANCE convention with a CI check that cryptomap's committed `data/lab/*.json` matches a fresh engine export (ignoring per-run noise) | medium |
| 6 | **Site QA hardening** | harch-security | Delete dead Wave-1 scripts (`audit_bilingual_seo.py`, `visual_sweep.py`, `audit_routes.py` — hardcoded dead URLs); add a sitemap-uniqueness assertion to the e2e suite (the class of bug fixed in `e63e5f2`); decide honesty bands for solutions/industries pages | small |
| 7 | **Sentinel cross-run enrichment** | harch-sentinel | Normalize over seeded∪fresh records so a KEV-after-NVD arrival enriches instead of overwriting; then alert on total outage | medium |
| 8 | **Cryptomap viewport automation** | harch-cryptomap | Playwright 390px overflow test to automate the "0 px overflow" policy; key `edgeByKey` by `from>to>type` | small |
| 9 | **Design-owner decisions (documented, not blockers)** | harch-security | Hero display treatment (all-caps vs the sentence-case rule) — intentional?; 15px mobile root vs "fixed 16px scale" claim; self-host fonts instead of Google Fonts CDN. All flagged in `HARCH_SECURITY_STATE.md`; all require clone-protocol measurement before changing | decisions |
| 10 | **Engine inventory extensions** | harch-crypto-engine | SPKI public-key PEMs, crv-only JWKs, SSH `serves` edges | medium |
| 11 | **Sentinel scope declaration** | harch-crypto-docs | State explicitly in the architecture that sentinel is intentionally outside the crypto branch (currently implicit) | tiny |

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
