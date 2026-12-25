# Chantier 126 — QA report : the world-class pass (6 rounds, measured)

**Date** : 2026-12-25. **Mandate** : "it needs to be perfect 100 %" — audit the v2 site at the
standard of a global cybersecurity company a CTO/CISO would take seriously; fix what is real,
refute what is false — **by measurement, never on a vision model's word**.

## Method

Live Playwright capture (desktop 1440 + mobile 390, fine-grained scroll to trigger reveals,
console errors collected) → world-class-standard VLM review → **every allegation triaged by
dedicated crop + DOM measurement** → fix → re-capture → re-review. Rounds: r1 (14 pages,
~400 raw findings) → r2 (4) → r3 (10, certification) → r4–r6 (targeted).

## Confirmed real — fixed (measured before/after)

| # | Defect | Fix | Measured |
| --- | --- | --- | --- |
| 1 | Footer tree squeezed into ~700px — nearly every label wrapped mid-compound; watermark crossed the legal row on every page | Full-width restructure (brand / tree @200px-col / bottom bar); watermark ends above the bar, 0.045→0.03 | 0 wrapped rows; overlap=false |
| 2 | Money sections (ClosingCta/FinalCta) hidden behind scroll-triggered Reveal — a missed observer left a ~600px empty dark band **on production** | No Reveal on money sections, ever | CTA h2 opacity 1 on load |
| 3 | Reveal missed on fast jumps; content invisible without JS | rAF scroll check + IO; `html.js` gate + inline script | 40 hidden w/o JS → 0 |
| 4 | Solutions heroes: right half of first viewport empty | Honest ScopeCard (scope/access/proof/retest) on 4 pages | aside 360px rendered |
| 5 | Agent console truncated at 390px (header + finding rows) | Responsive header, inner truncate, shorter mock labels | 0 hard-clipped spans |
| 6 | Mock counts contradicted visible rows ("07" for 2) + ambiguous "↓ 12/30d" | 02 everywhere; "12 fixed / 30d" | — |
| 7 | ScopeCard "Pre-pilot" chip used the live-green dot | Neutral tone, like every pre-pilot chip | — |
| 8 | /status closing CTA linked to /status (dead button) | Contextual secondary CTA ("How it works") | self-CTA gone from band |
| 9 | "Pre-pilot" was a 4th word outside the status page's three-word legend | Legend now defines it as the umbrella state | — |
| 10 | The letter page carried the bar announcing the letter | Bar suppressed there (verified both ways) | — |
| 11 | Announcement bar stacked 3 lines at 390px | Compact under lg, full sentence at lg+ | 1 line at 390/768/1280/1440 (34px) |
| 12 | Article key points ~7px apart (run-on); no author byline | 14px/item; "By Amine Harchelkorane — founder" | gaps: 14px ×4 |
| 13 | Contact hero→form ~184px gap | Section padding tightened | — |
| 14 | Mobile drawer links focusable under aria-hidden when closed | `inert` when closed | — |
| 15 | Platform pages spoke present tense next to pre-pilot chips; how-it-works had no status chip | "is being built to…"/"planned" alignment; chip added | — |
| 16 | GEO assets lost in v2 rewrite | robots.ts: 15 named answer-engine crawlers; **llms.txt** (verifiable facts); FAQPage JSON-LD on home + all FaqBlocks | live: 16 UA sections, llms.txt 200, FAQPage in HTML |

## Refuted by measurement (kept for the record)

- "Two fonts in the platform headline" — same typeface, different weights (crop-verified).
- "~600px empty band on /writing" — cards present; 80–90px normal gap.
- "Inconsistent explore/READ THE GUIDE casing" — all lowercase, consistent.
- "Broken glyphs before AN HARCHCORP COMPANY" — the Signal mark rendered cleanly (2x zoom).
- "Clipped nav / sliced announcement bar at top" — capture artifact: `scroll-behavior: smooth`
  + 250ms settle; capture script now waits 900ms.
- "Future-dated content (Dec 2026)" — **the current month**; the vision model lacks calendar
  awareness (documented three times).
- "Footer READ THE WRITING is circular on /writing" — footers repeat site-wide by convention.

## Final state

- Build: 0 errors, 38 routes. Typecheck: 0 errors.
- **Live E2E: 38/38** (`e2e-live-final.json`) — 32 routes + content markers, 5 vercel.json
  redirects, /api/lead honeypot rejection, honesty guard (no invented-credibility patterns).
- 0 console errors on final captures (desktop + mobile).
- CI/CD green on all 6 deployments this chantier; every commit signed (G, Vitalcheffe).
- Certification verdicts on the last pass: contact SHIP, status SHIP, home-mobile clean after
  the bar fix; remaining "FIX" flags were the calendar false-positive and refuted artifacts.

## Tooling (reusable)

`scripts/capture_126.py` (parameterized BASE/OUT, fine scroll, smooth-scroll settle),
`scripts/measure_126.py` (overflow, watermark, wrapping, empty zones),
`scripts/vlm_126.sh` (batch VLM). Evidence: `captures-r1/r2/r3/final`, `vlm/`, `vlm-r2/`,
`vlm-r3/`, `vlm-final/`, `e2e-live-final.json`.
