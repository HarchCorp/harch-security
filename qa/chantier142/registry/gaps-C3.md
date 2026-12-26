# GAPS REGISTER — AGENT C3 — Forensic challenge audit (chantier 142)

Agent: C3 (Team C — forensic specialist, CHALLENGE AUTHORITY). Viewports:
desktop 1440×900 + mobile 390×844, live Playwright sessions on both
domains, 2026-12-26. Evidence root: `qa/chantier142/evidence/C3/`.
Every number below is a fresh C3 measurement — no other agent's JSON was
re-used as evidence. Token inventories:
`tokens-harch.json` (20 routes), `tokens-trident.json` (8 routes),
`tokens-drift.json` (cross-route drift + cross-site summary).
Instruments: `c3_common.py`, `c3_tokens.py`, `c3_drift.py`,
`c3_baseline.py`, `c3_challenge.py`, `c3_headlines.py`, `c3_typography.py`.

---

## PART I — CHALLENGE RULINGS (six entries re-measured)

### R-1 — A1-01 "runs section: no scroll-staging (2402 vs 1360)" → **CONFIRMED**
Re-measured post-reveal, 1440×900 (`c3baseline-*.json`):
- Trident runs section h=**2402** (idx 3, y=3682, pad 112/112), words 63,
  nodes 211, **sticky 1200×780 top=96px, scroll track 2060px**
  (`sticky flex items-start pt-6`). Harch runs h=**1360** (y=4119),
  words **261**, nodes **199**, sticky = console column 540×836 top=96px
  whose "track" is the section itself (1359px) — the sticky never holds
  against a scroll track, matching A1-01's ≈300px effective staging.
- Artifact check: heights identical initial vs fully-revealed (docH
  10514/10514 and 9941/9941) — **no capture-state artifact**; the
  −1042px (−43.4%) gap is real at any reveal state. Mobile: 1841 vs 1378
  (+463) — A2-03's decomposition confirmed.

### R-2 — A2-01 "footer rendered twice" → **CONFIRMED**
`c3challenge-all.json` footers block: live DOM on `/` holds **2 `<footer>`
elements, each 1168px at 1440×900 and each 1821px at 390×844** (33 links /
229 words each — A2's numbers exact). `/about` holds **1** footer (1821px @390).
Net effect verified: mobile docH 14512 − 1821 = 12691 → the page's mobile
excess vs Trident drops from +2678px (+22.6%) to **+857px (+7.2%)**.
Desktop: 10514 − 1168 = 9346 vs 9941 → **−595px (Harch would be LEANER
than the reference)** once the dupe is removed.

### R-3 — B1-01 + B1-02 "hero depth planes + floater treatment" → **CONFIRMED**
`c3baseline-*-1440x900.json` hero blocks, my own census:
- Trident hero (1102px) abs full-bleed planes: **6** — div 1440×2496
  (tonal color plane), 2× div 2560×1296 (`tone.png`/`ray.png` art layers),
  canvas 1440×1296, div 1440×84 top strip (z=1), div 1440×1102 vignette
  (z=1). Composed floaters: console window **923×658**, evidence card
  **224×162**, score badge **368×112** (svg 52×52 inside), polygon cluster
  svg 121×121 + svg 171×77 at **z=−10**, 2 glint sprites 56×100 —
  z-planes span −10…2. Harch hero (1169px): **4** abs planes — canvas
  1440×1169 + radial wash + 30° sheen + console wrapper span — and **2
  floaters (270×125, 218×125), both on one plane z=20**, shadows
  `rgba(0,0,0,0.8) 0 38px 80px -16px` / `rgba(0,0,0,0.7) 0 32px 70px -18px`
  (both values re-found in my site-wide shadow census, `tokens-harch.json`).
- B1-01's "5 vs 3" counts differ from mine (6 vs 4) only by definitional
  threshold (the 84px strip; the console wrapper). Every specific plane
  B1-01 named (2496 / 2×2560×1296 / canvas 1296 / vignette z=1) re-measured
  EXACTLY. Ruling: confirmed; counts normalized to 6 vs 4.

### R-4 — A1-06 + A1-12 "h2s wrap 3–7 lines, h1 10-line worst" → **NEEDS-REFINEMENT**
Ground truth via `Range.getClientRects()` unique-line-tops + height/lineHeight
(cross-validated: every heading divides to an integer; two instruments agree,
`c3head-lines-groundtruth.json`, `c3head-uniquetops.json`,
`c3-h1-startups-1440.png`):
- `/solutions/startups` h1: **5 visual lines** (342px / 68.48 lh), not 10.
  A1-12's "10L" = the raw fragment-rect count (10) — two-tone spans produce
  **2 rects per line**; a rect-counting instrument over-counts visual lines 2×.
- `/about` worst h2: **5 lines** (259/51.9), not 7. `/contact` h1: **4 lines**
  (274/68.48), not 6.
- True system numbers (7 Harch interior routes, 42 h2s): **avg 1.79 lines,
  max 5**; reference (4 routes, 33 h2s): **avg 1.27, max 4** (h2s 1–2 lines
  on 3 of 4 routes). Not "3.4 vs 1.5" — the ratio is ~1.4×, not ~2.3×.
- What SURVIVES intact (measured): the **fixed 768px h2 measure** (41 of 42
  Harch h2s at w=768 vs Trident varying 321–1232 by content), the fixed
  48.96/44.64 two-token sizes, and the two-tone-qualifier grammar. A1-06's
  *systemic direction is real*; its *magnitudes are inflated by the
  rect-count artifact*. Severity: keep V1→ downgrade to **V2** on corrected
  numbers (worst case is a 5-line h2 and one 5-line h1, not 7/10).

### R-5 — B2-01 + B2-03 "mobile mock grammar: reflow (1.1–1.9vh) vs scaled glimpse (0.25vh)" → **CONFIRMED**
`c3challenge-all.json` mockscale block, 390×844:
- Trident `/` hero: scaled element **scale=0.211, rendered 338×211,
  natural 1600×1000** (`origin-top-left`) — B2-01's numbers exact to the
  pixel; hero retains 390×2196 depth layer + 2× 2560×884 art planes;
  canvas `display:none` at 390 (B2's "reference kills hero canvas at
  mobile" re-verified).
- Harch `/` hero: **zero scaled elements**; console window `290×921`
  natural reflow (=1.09vh; B2-01 measured 930 — ±9px capture-state, same
  verdict). Harch `/platform/agents` mock 350×770 (=0.91vh, B2-03 exact);
  `/platform/black-box` mock 350×717 (B2 said 744 — ±27px element-choice
  refinement, same verdict). `scaled=[]` on every probed Harch route —
  no glimpse grammar anywhere on the estate: confirmed.

### R-6 — B3-05 "mockup-data contradictions X1–X3" → **CONFIRMED in live DOM**
Full-text probes after typewriter settle (`c3challenge-all.json` mockdata
block — exact live quotes):
- **X1 Exports bucket**: hero console "FIX THESE FIRST — CLOSES 02" lists
  "02 Exports bucket grants public read · Cloud · 34d" (OPEN); standards
  band: "02 Exports bucket grants public read — REPRODUCED WITH PROOF"
  (OPEN); homepage notes ledger: "F-002 · Exports bucket · FIXED · D21";
  `/solutions/security-teams` queue: "F-002 · Exports bucket — FIXED".
  Same engagement, same finding, **OPEN on two surfaces and FIXED on two**.
- **X2 badge mismatch**: console sidebar "Code **12**" vs inventory
  "Repositories **04**" and footer line "**04** REPOS WATCHED" (other
  badges do match inventory: Kill chain 05 / Findings 02 / Cloud 03).
- **X3 floating card**: z=20 card reads "OPEN FINDINGS **14** ↓ **37** ·
  30 days"; console reads "OPEN FINDINGS / **02** ACROSS 05 ASSETS /
  ↓ **12** closed / 30 days" and trend "IDOR found 30 DAYS AGO **14** OPEN
  → TODAY · **02**". The card dropped the "30-days-ago" qualifier on 14
  and contradicts ↓12 with ↓37.
- Soft X4 also verified: floater "IDOR on /api/orgs/:id/members" (8.2,
  reproduced) matches no accounting (F-001 is /api/v1/orders/:id everywhere).
- Coherence that B3 credited also re-verified: F-001 arc identical
  (8.2 / 68d / orders endpoint / CAME BACK·D68) across hero console,
  standards, notes, security-teams; `/report` carries F-001..F-005 with
  F-002 = s3://meridian-exports; "Meridian is a fictional target" honest
  labeling present.

**Challenge tally: 5 CONFIRMED (A1-01, A2-01, B1-01/B1-02, B2-01/B2-03,
B3-05), 1 NEEDS-REFINEMENT (A1-06/A1-12 — direction real, magnitudes
artifact-inflated 1.4–2×). 0 refuted.**

---

## PART II — TOKEN TRUTH (the inventories + drift)

`tokens-harch.json` / `tokens-trident.json` hold the full per-dimension
censuses; `tokens-drift.json` the cross-route analysis. Highlights:

### C3-T1 — Display classes are overridden by route-local clamps → **V3 drift, systemic**
The named classes exist (`display-1/2/3`) but routes bolt on bespoke
`!text-[clamp(...)]` overrides, so the SAME class renders at different px
at 1440: display-1 → **64** (9 routes) / **63.2** (`/status`,
clamp 2.2rem,4.4vw,3.95rem — its own recipe, 0.8px under the family) /
**74.88** (`/writing`, clamp 2.5rem,5.2vw,4.75rem); display-2 → **48.96**
(token) / **47.952** (`/` ways-in, 3.33vw) / **48** (`/` CTA, clamped max).
Homepage h2s alone render at three sizes (47.952/48/48.96). Within ±2px
tolerance per skill → P3 class, but it is a token-discipline leak: the
clamp overrides, not the classes, are the de-facto type system.
Evidence: `c3drift-probes.json`, `tokens-drift.json`.

### C3-T2 — h2/h3 tag semantics carry 4+ sizes site-wide → **V3**
`h2` renders at **48.96 / 44.64 / 22 / 19px** (the 19–22px ones are
`/report`'s `text-[1.1875rem]` intro subtitles marked up as h2, alongside
its 48.96px display-2 h2). `h3` at 30/28/19. Two display tiers + editorial
subtitles share one tag — semantics pollute the scale census.
Same class of nit as `/status` (C3-T1): deliberate values, accidental
*tag* assignment.

### C3-T3 — Uppercase micro-label grammar: 4× the labels, 4× the variance → **V2**
Homepage census (`c3typography-harch.json` vs `c3typography-trident.json`):
Harch **129 uppercase micro-labels in 19 distinct size/ls combos, all IBM
Plex Mono, floor 9px** (58% of all micro labels are 9px); letter-spacing
on the SAME 9px role spans **0.36–1.44px** (0.36/0.54/0.72/0.9/1.26/1.44
coexist). Trident: **32 labels in 5 combos** (Geist Mono Symbols), floor
10.5px, ls 0.77–1.32px. The reference's micro-label grammar is ONE family
at 11–13px with ~0.1em tracking; Harch's is a 9px default with per-instance
tracking. (The 9px floor itself is the chantier-141 fix — legal; the
*variance* is the gap.)

### C3-T4 — Shadow scale: ONE family, avg alpha 0.523 — independent confirmation of B1-04 → **V2 (joins B1-04)**
My site-wide census (20 routes): **13 distinct visible box-shadows, all
large soft drops** (blurs 24–90px), alpha range 0.25–0.8, weighted avg
**0.523**. Trident (8 routes): **35 distinct values across ≥5 families**
(ring halos `0 0 0 4px` ×18; micro-elevations `0 1px 2px -1px`; ambient
`0 24px 48px`; inset lit edges `inset 0 1px 0 rgba(255,255,255,.16)`;
tactile `0 6px 0` bases), weighted avg **0.175**. B1-04's claim
reproduced within measurement error (B1: 0.47 vs 0.15; C3: 0.523 vs 0.175).

### C3-T5 — Radii / z-index / easing / fonts-per-role: measured, **no gap** (do not re-litigate)
- Radius: Harch **11 distinct values, modal 2px at 48% concentration**
  (531/1102) — TIGHTER than the reference (33 distinct, modal 6px at 15%).
  Harch's radius discipline is better than the reference's; not a gap.
- z-bands: Harch {0,1,10,20,40,50,60,80} vs Trident {0,1,2,3,10,49,50,60} —
  same band count, no over-crowding.
- Easing: Harch `cubic-bezier(0.32,0.72,0,1)` (dominant) + `(0.4,0,0.2,1)`
  + `ease`; durations 0.14/0.15/0.65s vs Trident 0.15/0.16/0.3s —
  comparable grammar; the reference additionally uses `steps(8)` and
  `(0.22,1,0.36,1)`. Parity.
- Fonts per role (confirmed both sides): Harch = **Space Grotesk**
  (display h1–h3, 783 els) / **Archivo** (body, 6576) / **IBM Plex Mono**
  (mocks + labels, 6747); Trident = Geist/Geist Symbols/Inter/Geist
  Mono/JetBrains Mono (+Newsreader serif in blog). Body: Harch 16–17px
  Archivo, Trident 16–18px Geist — matched.
- Spacing: ~62 distinct positive px values on Harch vs ~37 on Trident —
  both lumpy; Harch's outliers are its own tokens (13px button pad ×284,
  129.6px py-section ×97) — deliberate, not drift.

---

## PART III — BASELINE §4.3 FACTS: INDEPENDENT VERDICTS

| fact | baseline claim | C3 re-measure | verdict |
|---|---|---|---|
| document height | 9941 / 10514 | **9941 / 10514** (identical initial & revealed) | CONFIRMED |
| hero | 1102 / 1169 | **1102 / 1169** | CONFIRMED |
| ways-in | 900 / 825 | **900 / 825** (pads 128/128 vs 0/0+inner) | CONFIRMED |
| kill-chain | 1160 / 1540 | **1160 / 1540** | CONFIRMED |
| **runs** | **2402 / 1360** | **2402 / 1360**; sticky 1200×780/track 2060 vs sticky 540×836/track=section | **CONFIRMED** |
| notes | 803 / 967 | **803 / 967** | CONFIRMED |
| standards | 796 / 627 | **796 / 627** | CONFIRMED |
| CTA | 464 / 465 | **464 / 465** | CONFIRMED |
| mobile docH | 14485 vs 11834 (+22%) | **14485 initial → 14512 revealed** vs 11834 → +2651 (+22.4%) initial, +2678 (+22.6%) revealed | **CONFIRMED + state nuance**: the baseline number is the pre-reveal state; A2's 14512 is post-reveal; Trident is reveal-invariant (11834/11834). Ledger entries must state capture state. |
| hero layer counts | Trident 2496 gradient layer + 1296 canvas + stacked divs + 432 console + 64 chips; Harch canvas+content+697 console | **Trident 6 abs full-bleed planes + console 923×658 + 6 composed floaters (z −10…2); Harch 4 planes + console 1340×697 + 2 floaters (z=20)** | **CONFIRMED** (normalized counts, per R-3) |

## PART IV — TYPOGRAPHY FORENSICS (both homepages, 1440×900)

`c3typography-{harch,trident}.json`:
- **Ramp**: matched at the top — both h1 64px/500, h2 ~48px (48.96 vs 48,
  1.31 vs 1.33 ratio). Below: Harch h3 = one 30px token everywhere
  (incl. 168px-wide card labels that wrap to 2 lines at CPL 5); Trident
  sizes h3 by role (16px card labels / 34px notes intro / 19px detail).
  Harch's single h3 token is the flatter ramp.
- **h1 measure**: Harch 800px vs Trident 619px = **+29.2%** — A1-10's
  claim reproduced EXACTLY (same 4 lines, ls −1.7984 vs −1.8px).
- **Line lengths (CPL)**: body parity (Harch 41–76 at 16–17px Archivo;
  Trident 22–105 at 15–18px Geist — both sites' hubs/cards sit at CPL
  41–45, mains at 68–76). Harch headings: h1 CPL 11, h2 18–31 — inside
  the reference's range (12–15 h1, 9–20 h2). No line-length defect.
- **Micro-label grammar**: see C3-T3 — the one real typography gap
  (129 labels / 19 combos / 9px floor vs 32 / 5 / 10.5px).
- **Letter-spacing inventory**: Harch 12 values (0.6px ×153 dominant);
  Trident 12 values (0.91 ×31) — comparable discipline at page level;
  the drift is concentrated in the 9px micro-label family (C3-T3).

## PART V — MOCKUP DATA: verified numbers (live DOM, `/` hero console)

Open findings **02** (one critical, one high) across **05** assets ·
**↓12** closed / 30 days · trend 14→02 · **214** endpoints · **03** flows
walked · **04** repos watched · **03** cloud accounts · F-001 IDOR on
/api/v1/orders/:id 8.2 CVSS 68d · F-002 Exports bucket 5.3 fixed d21 ·
F-003 invoice 7.4 PR#491 · F-004 rate limit 6.5 d12 · F-005 verbose 3.1
d9 · sidebar badges Kill chain 05 / Findings 02 / **Code 12 (≠04)** /
Cloud 03. All cross-route contradictions exactly as B3-05 ruled (R-6).

---

## Coverage & instruments
- Sessions: Harch 20 routes + Trident 8 routes @1440 (token census);
  both homepages × {1440×900, 390×844} baseline re-verification with
  slow-scroll reveal; 11-route heading ground-truth probe; mock-scale
  probes at 390 on 5 routes; mock-data full-text on 3 routes; typography
  probes on both homepages.
- Evidence: 44 JSON files + 3 heading PNGs under `evidence/C3/`, incl.
  `tokens-harch.json`, `tokens-trident.json`, `tokens-drift.json`
  (the briefing's token contract), `c3baseline-*`, `c3challenge-all.json`,
  `c3typography-*`, `c3head-lines-groundtruth.json`.
- C1/C2 registers did not exist at close of this audit (registry holds
  A1–A3, B1–B3 only); their entries could not be challenged.
- VLM not used (DOM measurement is the stricter instrument; BASELINE §7).

## Not gaps (measured, matched — do not re-litigate)
- Radius scale, z-index bands, easing/duration set, font families per
  role, body size/measure, heading line lengths (CPL): parity or better
  (C3-T5, Part IV).
- Hero h1 typographic posture: same 64px/500/4-line grammar as the
  reference (only measure differs — A1-10 owns that gap).
- Trident's own ways-in h2 wraps to 4 lines at w=1200 — multi-line h2s
  exist in the reference grammar too; Harch's drift is the FIXED measure,
  not wrapping per se.
- `/status` h1 63.2px vs family 64px: within ±2px tolerance (recorded in
  C3-T1 as evidence of the clamp-override habit, not as a standalone defect).
