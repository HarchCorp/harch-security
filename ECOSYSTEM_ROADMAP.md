# ECOSYSTEM ROADMAP — HarchCorp

> Ranked by commercial impact. Owned by the lead. Last updated: 2026-12-05 (session 3).
| Rank | Item | Where | Why now | Effort |
|---|---|---|---|---|
| 0 | **Sell the offer that now exists** — traffic to `/pqc-assessment` + founder handles inbound `topic=audit` mail | harch-security + founder | The published-fee PQC assessment (€1.9K/€4.9K/€12.5K) is live and conversion-wired; **the fee tiers were invisible in production until Chantier 45 (CSS reveal specificity bug, fixed 2026-12-05)** — the page now actually shows the prices. Every next dollar depends on demand reaching it. SEO: the page is in sitemap 0.9 with FAQPage JSON-LD; next: Google Search Console verification, a LinkedIn post by the founder, listing on security directories | ongoing, founder + lead |
| 1 | **Create the 3 Vercel projects** (app / lab / docs) and assign the verified subdomains | Vercel dashboard | Cryptomap now carries its conversion section — the app is the demo asset behind the offer; it is deployed nowhere until the project exists. Code-complete, CI-green; DNS verified. Runbook: `harch-crypto-docs/operations/deployment.md` | ~10 min, founder-only |
| 2 | ~~Engine tag `v0.2.0`~~ **DONE (2026-12-05)**: `v0.1.0` (ebd6671) + `v0.2.0` (41c80de) tagged, signed, pushed, GitHub releases published. A `0.2.1` bump stays coordinated with cryptomap's parity tests (they pin `engine` metadata) | harch-crypto-engine | Released versions existed with no git tags | done |
| 3 | ~~Free-tier lead magnet~~ **DONE — Chantier 36 live**: `/pqc-scan` (free TLS scan, Vercel Python function `api/scan.py`) — see master state | harch-security | Shipped & verified in production (11/11 browser checks). Next increment on top of it: SEO discovery (Search Console), a "scan your own estate" multi-host export (email-gated) as the second rung | small |
| 4 | ~~Composite PQC classification alignment~~ **DONE (2026-12-05, coordinated)**: parameterized PQC names resolve to their families on BOTH sides — engine `risk.py` (64/64 tests) + cryptomap `risk.ts` (37/37, tsc/eslint clean) — with parity vectors; zero dataset drift (fresh engine export identical to cryptomap's committed `data/lab/` modulo per-run noise) | engine + cryptomap | `classify("ml-kem-768")` fell to "unknown" on both sides — the bare `ml-` prefix key never existed in the KB; `slh-dsa-*` names missed entirely | done |
| 5 | ~~Cross-repo dataset sync CI~~ **DONE (2026-12-05, chantier 46, coordinated)**: the PROVENANCE convention is machine-enforced on BOTH sides. Engine side: `lab/check_sync.py` (new, noise-normalizing comparator, exit 0/1/2/3) + CI `dataset-sync` job (clone cryptomap, fresh export, check; version-pin mismatch = notice). Cryptomap side: CI `dataset-sync` job clones the engine **at the tag the dataset itself pins** and requires a faithful re-export. Prerequisite fixed first: engine output was environment-dependent — equal scores kept filesystem order (ranks 9/11 of the demo report could swap between machines) and the inventory array was walk-order → canonical orders added in `risk.py` (`_tiebreak`) and `discovery.py` (`canonical_order`), mirrored in cryptomap's `risk.ts`. Released as engine **v0.2.1** (tag signed, GitHub release published; dataset refreshed from the tag; 86/86 engine tests, 39/39 cryptomap tests) | engine + cryptomap | The committed dataset could silently diverge from the engine that claims to produce it — a hand-edit or partial refresh had no gate | done |
| 6 | ~~Site QA hardening~~ **DONE (Chantier 45, 2026-12-05)**: dead Wave-1 scripts deleted; sitemap-uniqueness assertion in test_build.sh AND e2e; honesty bands on solutions/industries; **+ production reveal bug fixed** (fee tiers invisible) with a permanent e2e reveal-visibility gate | harch-security | The `e63e5f2` bug class and the reveal bug class can no longer pass a gate | done |
| 7 | **Sentinel cross-run enrichment** | harch-sentinel | Normalize over seeded∪fresh records so a KEV-after-NVD arrival enriches instead of overwriting; then alert on total outage | medium |
| 8 | **Cryptomap viewport automation** | harch-cryptomap | Playwright 390px overflow test to automate the "0 px overflow" policy; key `edgeByKey` by `from>to>type` | small |
| 9 | **Design-owner decisions (documented, not blockers) — VLM-audited 2026-12-05 (`harch-security/qa/vlm_audit_2026-12-05.md`)** | harch-security | Hero CTA placement (no primary CTA in hero — confirmed critical), contrast floor on dark sections, mobile tap targets ≥ 44px, CTA-style unification, inventory-stats framing, self-host fonts vs Google CDN, 15px mobile root vs "fixed 16px" doc. All require clone-protocol measurement before changing | decisions |
| 10 | **Engine inventory extensions** | harch-crypto-engine | SPKI public-key PEMs, crv-only JWKs, SSH `serves` edges | medium |
| 11 | ~~Sentinel scope declaration~~ **DONE (2026-12-05)**: architecture.md "What deliberately did NOT change" now declares harch-sentinel explicitly outside the crypto branch | harch-crypto-docs | Was implicit (roadmap: "currently implicit") | done |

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
