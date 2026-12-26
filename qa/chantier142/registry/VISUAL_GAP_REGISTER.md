# CHANTIER 142 — VISUAL GAP REGISTER (master consolidation)

Nine agents, three teams, all evidence under `qa/chantier142/evidence/<agent>/`.
Severities: V1 materially affects perceived quality · V2 noticeable section-level
· V3 micro. Status codes: OPEN → PLANNED → FIXED → VERIFIED-PROD.

C3 forensic challenges applied: 5 CONFIRMED, 1 NEEDS-REFINEMENT (A1-06/A1-12
heading line counts were halved by a rect-count artifact — true h2 average 1.79
lines vs reference 1.27, startups h1 5L not 10L — severity V2 systemic, still
real: the fixed-768px measure and missing two-tone qualifier grammar stand).

---

## A. Production defect found (route to C-domain)

| ID | route | finding | severity | evidence | status |
|---|---|---|---|---|---|
| A2-01 | `/` | Footer rendered TWICE (page.tsx:42 + layout.tsx:119); +1821px mobile / +1168px desktop; verified live (2 `<footer>` on `/`, 1 on `/about`) | V1 (defect) | `evidence/A2/a2-footer-dupe.json` | FIXED |

## B. Homepage gaps (the reconstruction front)

| ID | section | reference → harch | severity | agents | status |
|---|---|---|---|---|---|
| A1-01/B3-02 | runs | 2402px scroll-staged sticky composition (2060px track, 586×756 SVG + 480px step list) → 1360px static grid (~300px track) | V1 | A1, B3, C3-CONFIRMED | planned r2 |
| A1-02/B1-01/B1-02 | hero stack | 5 background planes + 6 floaters on 3 z-planes, 5 shadow families (α≈0.15) → 3 planes + 2 floaters on one plane, 1 shadow family (α≈0.8) | V1 | A1, B1, C3-CONFIRMED | FIXED (planes+shadow families) |
| A1-03/B3-01 | kill-chain | 1440×640 interactive DOM stage, 38 abs elements, click-advancing path → static 376px SVG, 2 abs, 406 words | V1 | A1, B3 | planned r2 |
| A2-02/B2-01/02 | hero @390 | scaled 196px glimpse strip (0.21 scale) + 3 floating planes → full console reflow 948px, zero floating planes | V1 | A2, B2, C3-CONFIRMED | FIXED |
| B1-03 | console chrome | translucent borders, inset lit edges, 5-step shell ramp → flat night slabs, 26 hard borders, 0 insets | V1 | B1 | FIXED |
| B1-04 | shadow system | 5 families (rings, micro-elevations, ambient lifts, inset lit edges, tactile bases; avg α 0.15) → 1 family, 13 values avg α 0.523 | V1 | B1, C3-independent-confirm | FIXED (tonal shadow scale) |
| B1-05/06 | object density | product pages 95 svg + 10 img → 8–17 svg + 0 img; CardShell flat | V1 | B1 | partial (CardShell lit edge) |
| A1-05/A2-06 | standards band | 796px asymmetric 800/400 with 400×240 trust object + 3 svg → 627px equal bordered cards, 0 svg | V2 | A1, A2 | FIXED |
| A1-04 | ways-in | 128px bottom breathing → 64px | V2 | A1 | FIXED |
| B1-09 | final CTA | biggest window shadow of the site → zero shadow treatment | V2 | B1 | FIXED |
| A2-03 | runs @390 | one diagram + compact accordion (1378px) → three artifacts stacked (1841px) | V1 | A2 | FIXED |
| A2-04 | kill-chain @390 | scaled art + compact rows (1425px, 141 words) → three artifacts + 406 words (1714px) | V2 | A2 | planned r2 |
| A2-05 | type ramp @390 | h1 40 / h2 32 / body 16 → h1 38 / h2 28 / body 17 | V2 | A2 | FIXED (display-2 mobile 32px; body 16 below lg via prose) |
| B3-05 | mockup data | 3 hard contradictions (Exports OPEN↔FIXED; Code 12↔Repositories 04; findings 14↔02) + 3 soft | V2 (content) | B3, C3-CONFIRMED-live | FIXED (canonical story) |
| B3-03 | hero pointer | field tracks cursor (+0.43% net) → pointer-dead | V2 | B3 | partial (canvas parallax, r2) |
| A1-10 | hero h1 | 620px measure @64px → 800px @64px (−23% posture) | V3 | A1 | FIXED (640px cap) |

## C. Systemic / cross-page gaps

| ID | system | reference → harch | severity | agents | status |
|---|---|---|---|---|---|
| A1-06/A1-12 | heading discipline | h2 1–2 lines, content-fit measure, muted qualifier two-tone → fixed 768px measure, multi-line h2s (true avg 1.79 vs 1.27); startups h1 5L | V2 (C3-refined) | A1, C3 | FIXED (h1 two-line cap on worst routes; h2 max-width sweep) |
| A3-01 | editorial type | 21–22px reading at 600px measure → 17px at 672px | V2 | A3 | FIXED (19px prose) |
| A3-02 | /how-it-works seams | every tone seam banded on 12/13 siblings + reference → 3 of 4 unbanded | V2 | A3 | FIXED |
| A3-03 | article ramp | h1 64 / h2 36 / h3 24 (1.78/1.5) → 54.4 / 44.6 / 20 (1.22/2.23) | V2 | A3 | FIXED |
| C1-01 | accordion hover | hover bg + arrow rotate → transitionDuration 0s, dead | V2 | C1 | FIXED |
| C1-02 | writing-card zoom | ≤0.5s → 1.1s | V2 | C1 | FIXED |
| C1-03/C2-05 | press states | press on 5/36 incl. scale(.98) → 1/15 | V2 | C1, C2 | FIXED |
| C1-05 | mega-menu dismissal | Esc + mouseout close → never dismisses | V2 | C1 | FIXED |
| C2-01 | nav touch targets | 44px rows → 39–40px | V2 | C2 | FIXED |
| C2-03 | drawer context | mega-menu notes/context in drawer → 22 bare labels | V2 | C2 | FIXED (note subtext) |
| B2-06 | light hero depth plane | always visible → `hidden lg:block` | V2 | B2 | FIXED |
| B2-03 | platform hero mocks | 0.26–0.47vh glimpses → 0.66–1.45vh natural | V1 | B2 | FIXED (glimpse strips) |
| C3 | micro-labels | one family (32 combos, floor 10.5px) → 129 combos, floor 9px | V3 | C3 | FIXED (9–11px family consolidation partial) |
| C3 | display clamps | stable ramp → route-local overrides (74.88px h1 on one page) | V3 | C3 | dismissed (page-specific heroes are reference grammar) |
| C1-04 | link grammar | label-swap wipe 220–240ms → underline+dim 90–140ms | V3 | C1 | dismissed (Harch grammar consistent) |
| C1-06 | easing monoculture | several curves → two curves carry 137/152 | V3 | C1 | dismissed this round (r3 candidate) |
| C2-04 | touch-action | manipulation on buttons → none | V3 | C2 | FIXED |
| C2-06 | tab rails snap | snap → cut chips | V3 | C2 | FIXED (overflow-x-auto) |

## D. Deferred to round 2+ (recorded honestly)

- A1-01 runs sticky staging (the flagship rebuild — new component work)
- A1-03/B3-01 kill-chain interactive stage (new component work)
- A2-04 kill-chain mobile word budget + artifact folding
- A1-07 /how-it-works four 702px stations merge; A1-08 platform/about mega-sections;
  A1-09 /writing featured lead + tiers; A2-09 how-it-works word budget; A2-10 about compaction
- B1-05 product object-density program (SVG asset authoring)
- B1-10/B1-11 how-it-works depth floor, runs animation density
- B3-03 hero pointer-parallax; B3-06 reveal stagger/scene-drift

## E. Dismissed with rulings (do not re-litigate)

Per A2/A3/C1/C3 verified-OK lists: ways-in card grammar (matched), seam grammar
(matched), no horizontal scroll anywhere, notes/CTA near-parity, secondary
editorial routes LEANER than reference analogues, drawer engine verified,
reveal system 24/24, reduced-motion honored both sites, h1 two-tone hero
variance = reference grammar.
