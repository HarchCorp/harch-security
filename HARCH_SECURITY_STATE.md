# HARCH_SECURITY_STATE.md

## Status

Healthy — 300-page deterministic bilingual site + **two live serverless functions**, build/tests/E2E green; **Chantier 35 (2026-12-04): first published fees** — fixed-fee PQC assessment at `/pqc-assessment` (EN/FR); **Chantier 36 (2026-12-04): the ecosystem's first self-service product LIVE in production** — a free Post-Quantum TLS Scan at `/pqc-scan` (EN/FR) backed by `api/scan.py` (Vercel Python function): one handshake, DER-read certificate facts, NIST IR 8547 verdicts, funnel → the paid offer. Last updated 2026-12-05 (Chantier 43).

**Chantier 43 (2026-12-05): self-serve PDF report + a lost-lead bug fixed.** Two things shipped together. (1) **Critical fix**: in single-host mode the scan page never placed the result token in the DOM, so every "Email me this report" submission went out WITHOUT the token → silent 401 → **every report lead was lost** (estate mode was unaffected; found by e2e interception, which now asserts the token is in the request body). The token holder (`<i data-scan-token>` hidden) is inserted after every successful scan. (2) **Self-serve PDF report**: `api/report.py` now renders a downloadable A4 PDF directly from the HMAC-signed token payload (`format=pdf`, POST or GET) — nothing stored, no email required, no account; the PDF renders ONLY what the signed token carries (host, verdict, compact findings, KB version), so an edited report cannot carry the signature chain. The PDF generator is pure stdlib (base-14 Helvetica/Helvetica-Bold, AFM-width text wrapping, findings table, per-host sections, estate summary, schedule + honesty copy, published-fee CTA, footer page numbers). Tokens now carry compact findings (surface code / value ≤96 chars / normalized verdict, ≤8 rows) + KB version; `check_token` structurally validates them. Scan page: "Download the PDF report" button + privacy note (EN/FR). Verified: **37/37** report API tests (16 new: PDF render EN/FR/estate/no-findings, oversize + non-normalized verdicts rejected, HTTP 200/pdf, filename, forged 401, no-token 400, 6-tokens 400, GET path), **102/102 e2e** (13 new: token holder in DOM, token sent with report request, locale sent, PDF button + request body, estate PDF), build 11/11, scan 44/44, lead 22/22. PDF inspected: pdftoppm renders; pdftotext -layout shows correct verdict/table/wrapping in EN and FR.

**Chantier 41 (2026-12-04): estate scan live (rung 3).** `/pqc-scan` now has two modes — single host (unchanged, no-JS fallback intact) and **Estate — up to 5 hosts**: client-side validation/dedupe, *sequential* scans with progress line, per-host blocks (verdict + findings), aggregated estate summary (X/Y quantum-vulnerable, X/Y PQ key exchange), client-side CSV export (no server round-trip). The report step sends the *batch* of tokens; `api/report.py` accepts `tokens` (≤5, strict validation, per-host dedupe, 401 on any forged token) and stores a `pqc-scan-report-estate` lead with per-host verdicts + estate summary. Bug caught by e2e before ship: the submit button was hidden in estate mode (whole row hidden instead of just the input). Verified: 21/21 report API, 97/97 e2e, 44/44 scan API, 22/22 lead API, live browser 12/12 + live API estate flow (harchsecurity.tech + github.com batch → estate lead stored).

**Chantier 39 (2026-12-04): scan → lead bridge live.** `/api/scan` now issues an HMAC-signed result token (6 h TTL, no PII; secret derived from Vercel's auto-injected runtime env — zero dashboard setup). The scan page renders an "Email me this report" step when a token exists: the request stores a lead with the scan verdict attached (source=pqc-scan-report, host, qv count, PQ-KEX flag) — a lead pre-qualified by the tool itself. Verified live end-to-end (scan → token → report request stored).

**Chantier 38 (2026-12-04): the scanner now covers BOTH layers.** Recon: DigiCert's PQC Checker tests only the key-exchange layer (no cert signature/key analysis, no NIST IR 8547 framing). `/api/scan` now also probes the transport layer — one extra handshake offering ONLY X25519MLKEM768: negotiated ⇒ quantum-safe KEX today; failed ⇒ classical only. Verified live: harchsecurity.tech (Vercel) = PQ transport + quantum-vulnerable RSA cert — the textbook mixed case; github.com = classical only (3 qv findings). The free tool now exceeds the incumbent's capability on both layers.

**Chantier 37 (2026-12-04): the money path fixed.** Root cause found live: `harchsecurity.tech` has NO MX record — `contact@harchsecurity.tech` could not receive mail, so the mailto-only contact form silently destroyed every lead at the last step. New `api/lead.py` (Vercel Python function): server-side submission with client-anti-spam ported (time-trap 2.5 s + honeypot, spam answered indistinguishably from success), per-field validation, storage cascade (Vercel Blob when `BLOB_STORE_ID` set → logged fallback in function logs), no IP/cookie/fingerprint; privacy policy + form note rewritten to match (GDPR honesty). Verified: 22/22 API tests, 89/89 e2e, **live 12/12** (`scripts/test_live_contact.py`) + production API paths (valid 200+ref / invalid 400 / spam 200-ok / oversize 400-size). Founder TODO for durable storage: create a Blob store → set `BLOB_STORE_ID`; for email: add an MX record.

## What the project is

The bilingual (EN/FR) corporate website of Harch Security (AI-native cybersecurity company, HarchCorp), generated deterministically from structured data by pure Python (no dependencies), auto-deployed to https://harchsecurity.tech by Vercel on every push to `main`. The former "Harch Platform" operator app was removed in Chantier 34; the Cryptographic Intelligence branch was extracted to its own 4-repo ecosystem in Chantier 32 (this repo keeps its public page).

## Architecture map

- `site/src/harch/build_v4.py` — entry point (what Vercel runs): idempotent footage pipeline (`fetch_footage.py`, degrades gracefully to placeholders) → `build_site.main()` → v4 pages (pricing, support, compliance, blog hub + 8 posts, crypto-intelligence) → search index (`dist/assets/js/search-index.json`, 294 entries) → sitemap update.
- `site/src/harch/build_site.py` — base build: home, products (7 domain groups + 31 capability pages), solutions (8), industries (9), services (10), resources + glossary (50 terms), partners (3), company (4), legal (2), get-started, method — EN and FR, 134 paths per locale.
- `site/src/harch/template.py` — shared chrome: head/nav/footer, hero (ambient-video), design components, v22 "Calque" scene system (`data-scene`: sahara/earth/sky/dusk/terra/night/void).
- `site/src/harch/site_data_*.py` — the structured data (core/UI, products1+2, solutions+industries, services, sections, glossary, crypto, method, misc).
- `dist/` — generated output (gitignored; Vercel `outputDirectory`).
- `scripts/` — `test_build.sh` (build + integrity + 11 URLs), `serve_dev.py` (Vercel-faithful cleanUrls server), `e2e_chantier30.py` (51-check Playwright E2E), plus many historical one-off QA/report scripts.
- `docs/` — founder context, audit baseline, design systems (v22 "Calque" is governing + `clone_protocol_v22.md`), chantier reports (24, 30–34), historical platform docs (bannered).

## What works

- Build: `python3 site/src/harch/build_v4.py` — 296 HTML pages (147 EN / 147 FR), ~0.25 s when footage is cached, byte-identical on re-run (verified by checksums).
- `bash scripts/test_build.sh` — 296 pages, EN/FR parity 147/147, all pages in sitemap, critical assets present, 11/11 URLs served — exit 0.
- `python3 scripts/e2e_chantier30.py http://127.0.0.1:8088` (against `serve_dev.py`) — 51/51 checks pass.
- Independent audit (agent script, see "Tests & verification"): 27,446 internal links all resolve; 0 broken; 0 locale-concat hrefs; per-page canonical + hreflang cluster (en/fr/x-default) correct on all 294 content pages; robots.txt + sitemap coherent; EN/FR structural parity (links/imgs/headings/sections) identical on all 147 pairs; single h1 per page; honesty bands on products (31), product domains (7), services (10), hubs, crypto, get-started — balanced 41/41 EN/FR.
- Design tokens v22: Figtree + IBM Plex Mono via `@import`, fixed 16px scale, `data-scene` on every page, sentence-case headlines — in place.

## What is broken or incomplete

- Nothing blocking. First build in a clean sandbox without cached Wikimedia footage + network may take minutes (download backoff) — normal, and it degrades to placeholders if impossible.
- Subdomains for the crypto ecosystem repos not yet assigned to Vercel projects (founder action; Chantier 34 report, "Limites et suites").
- Design items deferred to backlog (Chantier 33/34): spacing rhythm, footer balance, hero CTA placement, mobile text density on the crypto page — govern via `docs/clone_protocol_v22.md`, do not redesign ad hoc.

## Work completed this session

All verified by re-running build + test_build.sh + 51/51 E2E + independent audit before commit:

1. `e63e5f2` — `fix(seo)` : sitemap v4 URLs duplicated (each of the 13 v4 paths was recorded once per locale in the writing loop, then emitted once per locale again → every v4 URL twice; 320 `<url>` blocks → 294, zero duplicates; final print now correctly says 26 new pages). Site: `site/src/harch/build_v4.py`.
2. `5472f06` — `fix(contenu — honnêteté)` : the 7 product-domain pages (`/en|fr/products/{network-security,sase-zero-trust,endpoint-xdr,security-operations,cloud-security,identity-security,ai-security}`) claimed "Complete coverage across N capabilities" with no honesty label while the hub and all 31 capability pages carry one; added the standard "In development / En développement" status band (same markup/copy family as the products hub). Site: `site/src/harch/build_site.py` (`render_group_hub`).
3. `fa1c3cf` — `fix(build)` : (a) `_default_out()` returned the repo root instead of its `dist/`, so the README-documented `python3 site/src/harch/build_site.py` dumped 300+ files at the repo root and overwrote the production `vercel.json` with the generator's embedded stale copy (verified live: the embedded copy lacks the `pip install imageio-ffmpeg` fallback from commit 44cd502 — a push after such a run would have broken the Vercel build); (b) removed the stale embedded `VERCEL` constant and its write into `dist/` (it was publicly served at `/vercel.json` — 200 — with outdated content). README output-dir sentence updated.
4. `ebe48f4` — `feat(commerce — chantier 35)` : **first published fees on the site** — new page `/pqc-assessment` (EN/FR): fixed-fee Post-Quantum Exposure Assessment, three tiers (Baseline €1,900 / Estate €4,900 / Regulated €12,500 ex. VAT), each with scope, deliverables list, duration and explicit defensive boundary; honesty status band ("Scoped engagements — delivered today"; CryptoMap = laboratory prototype; no client track record claimed); market-benchmark section sourced from same-day research; full fee credited to a follow-on engagement within 60 days. Conversion wiring: hero + tier CTAs → `/contact?topic=audit` (preselects the intake form), offer strip on `/pricing` and on `/services/pqc-readiness`, Resources mega-menu + footer links, sitemap priority 0.9 with hreflang. New module `site_data_offers.py`, renderer `render_pqc_offer` (build_v4.py), `.tier-*`/`.offer-strip` CSS. E2E extended: 65/65.
5. `7a87366` (+`c89c0bd` deploy fix, `f7093fb` QA fix) — `feat(commerce — chantier 36)` : **first self-service product, LIVE in production** — free Post-Quantum TLS Scan at `/pqc-scan` (EN/FR) backed by `api/scan.py`, a Vercel Python function (BaseHTTPRequestHandler, pure stdlib): user enters a hostname → ONE TLS handshake → certificate facts read from the DER (signature-algorithm OID, SPKI algorithm OID, RSA modulus bits — hand-rolled TLV/OID walker, no dependencies) + negotiated cipher + TLS version + expiry, each classified against the vendored engine KB (NIST IR 8547: quantum-vulnerable → deprecated 2030 / disallowed 2035; PQC standards → no migration). Defensive-only charter explicit; results never stored (no-store, no disk, no logs). Page: no-JS fallback (plain GET to the API), in-place JS render (color-coded verdict, findings table, KB-version + defensive note), privacy charter, CTA → the paid offer; funnel wired into the offer hero (scan = primary CTA), crypto-intelligence hub engage card, mega-menu, footer, sitemap 1.0. Deploy fix: `vercel.json functions` + `pyproject.toml` (`tool.vercel.entrypoint`) were required — the bare `api/` dir was NOT picked up (verified live 404 before / 200 after). QA fix caught live: HTML `pattern` attribute invalid under Chromium's `v`-flag regex (unescaped `-`). Verification: 39/39 `scripts/test_api_scan.py` (classifier, OID maps, real DER, HTTP handler 400/dns/refused/timeout), 84/84 e2e (incl. intercepted JS flow), **11/11 `scripts/test_live_scan.py` against production** (real scans of harchsecurity.tech/github.com/google.com rendered in place, EN+FR, error path, mobile 375px zero overflow), test_build 300 pages / parity 149/149.

## Tests & verification (commands + results)

- `python3 site/src/harch/build_v4.py` → exit 0; "HTML pages per locale: 134 — total: 268", "Search index: 294 entries", "v4 build complete: 26 new pages".
- Determinism: full `dist` checksum tree identical across two consecutive builds (`f665ce9a…`).
- `bash scripts/test_build.sh` → exit 0: "build OK (296 pages html)", "parité EN/FR : 147 fichiers", "sitemap : toutes les pages EN présentes", "assets et pages critiques OK", "11/11 URLs OK".
- `python3 scripts/serve_dev.py 8088 &` + `python3 scripts/e2e_chantier30.py http://127.0.0.1:8088` → exit 0, "51/51 vérifications passées".
- `python3 scripts/audit_dist.py dist` → "Aucun problème détecté".
- Independent audit (`/home/z/my-project/scripts/agent1_audit.py dist`): all clean except one known false positive (root redirect page `dist/index.html` canonicalizes to `/en/`, correct for a locale-negotiation redirect).
- Sitemap duplicate check: 294 `<loc>`, 294 unique, 0 duplicates (was 320/294/26 before fix 1).

## Findings not yet fixed (ranked)

1. **Dead Wave-1 audit scripts** — `scripts/audit_bilingual_seo.py`, `scripts/visual_sweep.py`, `scripts/audit_routes.py` are hardcoded to `localhost:3000` (the removed Next.js dev server) and the old v1 URL scheme/domain (`harchsecurity.com`, `/platform/…`); they can never run against this repo. Recommend deletion per Chantier 34 precedent (left in place — repo hygiene call for the lead).
2. **`scripts/e2e_chantier30.py` does not assert sitemap uniqueness** — the duplicate-sitemap bug shipped through every prior QA gate; adding "no duplicate `<loc>` in sitemap" to the E2E or `test_build.sh` would close the gap (candidate ~10-line check).
3. **Solutions (8) and industries (9) pages carry no honesty status band** — they describe programs/capabilities; the honesty architecture currently labels at products/services/hub level. Judgment call for the lead (adding bands would mirror fix 2).
4. **`build_site.py` dead `README` constant** (~40 lines, sandbox-era, never written anywhere) — inert, misleading to readers.
5. **`sitemap.xml` `lastmod` hardcoded** to `TODAY = "2026-11-29"` — deterministic by design, but goes stale; consider updating on meaningful content changes.
6. **Google Fonts via CSS `@import`** (render-blocking; `<link rel=preconnect>` + `<link>` would be faster) — design-system change, govern via clone protocol.
7. **`html{font-size:15px}` at ≤640px** (main.css) deviates from the documented "fixed 16px scale" — likely an intentional v23 mobile measure; align docs or CSS.
8. **GitHub API access**: no MCP GitHub tools / `gh` CLI in this sandbox; issues/PRs/releases/branches were listed via the git credential helper against the REST API (repo public, 0 open issues, 1 merged PR, 0 releases, branches: `main` + `feature/foundation-r1`). Unauthenticated API is rate-limited (429).

## Blockers & access limitations

- None blocking. Live-site visual QA is out of scope here (the lead screenshots and VLM-analyzes the live site separately; flagged design-level candidates in findings 3, 6, 7 instead of touching them).
- First-run footage generation needs network to Wikimedia (HTTP 429 backoff handled); cached afterwards in `site/src/harch/assets/.footage-cache/` (gitignored).

## Exact next steps (ranked)

1. Push `main` (done this session — see Work completed; Vercel auto-deploys; verify the deployment shows `build_v4.py` building and spot-check `/sitemap.xml` (294 entries) and `/en/products/network-security` (status band) on the live site).
2. Delete the three dead Wave-1 scripts (finding 1) and add a sitemap-uniqueness check to `test_build.sh` (finding 2).
3. Lead decision: honesty bands on solutions/industries pages (finding 3).
4. Founder action (unchanged, Chantier 34): create the 3 Vercel projects for the crypto-ecosystem subdomains.
5. Optional cleanups: dead `README` constant (finding 4), `lastmod` policy (finding 5), font loading (finding 6).
