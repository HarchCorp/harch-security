# GAPS REGISTER — AGENT A1 — Desktop composition audit (chantier 142)

Agent: A1 (Team A — composition and geometry). Viewports: 1920×1280, 1440×900,
1280×800. Reference: https://trident.security (grammar only). Target:
https://harchsecurity.tech. All measurements from live Playwright sessions,
2026-12-26. Evidence root: `qa/chantier142/evidence/A1/`.

Severity: V1 = materially affects perceived quality; V2 = noticeable
section-level; V3 = micro.

---

## A1-01 — Homepage "runs" section: no scroll-staging (−1042px, −43%)
- **Route+section:** `/` — "The operating loop" (runs) section
- **Reference evidence:** `home-trident-home-1440x900-sec3.png`, `tree-trident-runs-TRI-1440x900.json`, `census2-trident-runs-1440x900.json`
- **Harch evidence:** `home-harch-home-1440x900-sec3.png`, `tree-harch-runs-HAR-1440x900.json`, `home-harch-home-1440x900-geom.json`
- **Viewport:** 1440×900 (confirmed 1920×1280, 1280×800 in `home-*-geom.json`)
- **Description:** Trident's section is 2402px tall: 32px h2, then a 2060px
  scroll track holding a sticky 780px two-plane composition — 586×756 SVG
  isometric illustration left, 480px-wide `ol` of interactive step buttons
  right (li 233/79px), 210 nodes, 65 words. Harch's is 1360px: 768px-wide
  display h2 (3 lines), then an 836px 2-col grid (620px airline list + 540px
  sticky console), 199 nodes, 261 words. Scroll track ≈300px vs 2060px.
- **Why it matters:** The reference stages its flagship narrative across 2+
  screens — time spent inside the section is the perceived substance. Harch
  compresses it into a single static view; text substitutes for staging. This
  is the single biggest density gap on the site (baseline §4.5 #1).
- **Severity:** V1
- **Proposed correction:** Rebuild as a sticky two-plane staging: h2 drops to
  32px single-line 1200px measure; left plane sticky illustration
  (≥580×750, CSS/SVG in gray/white/black) + right plane 480px step list with
  scroll-activated steps; give the sticky parent ≥2000px of track. Move the 261
  words into step microcopy (≤60 words/step). Keep the console as the final
  step's visual.

## A1-02 — Hero: 2 floating objects and 2 depth planes vs reference's 6 and 4
- **Route+section:** `/` — hero
- **Reference evidence:** `census-trident-hero-1440x900.json`, `home-trident-home-1440x900-sec0.png`
- **Harch evidence:** `census-harch-hero-1440x900.json`, `home-harch-home-1440x900-sec0.png`
- **Viewport:** 1440×900
- **Description:** Trident hero background = 4 stacked full-bleed layers
  (2496px gradient depth layer, 2×2560×1296, 1296px canvas) + floating
  objects: 2 flanking chips 56×100 at headline midline (y=70, y=518), one
  368×112 evidence card, one 258×76 score badge ("8.2" + 52×52 icon), a
  121×121 + 171×77 polygon cluster at z=-10 — 6 floaters on 3 planes above
  the 1104×690 console window. Harch: 3 background layers (canvas + 2 divs),
  2 floaters (270×125 and 218×125 cards, z=20), console 1340×697.
- **Why it matters:** Depth layering is the reference's sophistication signal;
  Harch's hero reads flatter (baseline §4.5 #3, hero-layering table).
- **Severity:** V1
- **Proposed correction:** Add reference-grammar floaters around the existing
  composition: 2 narrow mono chips (≈56×100) flanking the h1 at midline, 1
  small score/telemetry badge (≈260×76 with 52×52 icon) near the CTA row, and
  1 low-z polygon cluster (z<0) drifting below the console — all in ink/paper
  tones. Promote one existing background div to a 2500px slow-drift gradient
  depth layer.

## A1-03 — Kill-chain: text-led stack instead of a diagram stage
- **Route+section:** `/` — kill-chain (night section)
- **Reference evidence:** `tree-trident-killchain-TRI-1440x900.json`, `home-trident-home-1440x900-sec2.png`
- **Harch evidence:** `tree-harch-killchain-HAR-1440x900.json`, `home-harch-home-1440x900-sec2.png`
- **Viewport:** 1440×900
- **Description:** Trident 1160px = asymmetric heading row (h2 32px 721px
  left + 410px supporting paragraph right) → full-bleed 1440×640 interactive
  DOM stage (killchain-module, 38 abs-positioned elements) → 4-col step grid
  300×192. Harch 1540px = symmetric stacked header (768px-wide h2 + 82px
  para) → static 1440×376 SVG → chip row → 4-col grid 299×202 → 896×240
  terminal. Words 406 vs 141; abs elements 2 vs 38.
- **Why it matters:** Harch spends its +380px on chips/terminal text, while
  the reference spends its height on an interactive diagram — the section
  that names the product's core method should be diagram-led (skill §5:
  dead-simple stack where the reference has composed a stage = unfinished).
- **Severity:** V1
- **Proposed correction:** Adopt the asymmetric heading row (h2 left ≈720px +
  410px muted para right, baseline-aligned). Replace the 376px static SVG +
  chip row + terminal with one 640px interactive DOM stage (abs-positioned
  stages, ink-on-night palette) and keep the 4-col step grid below it.

## A1-04 — Ways-in section loses bottom breathing (64px vs 128px)
- **Route+section:** `/` — statement / "three ways in"
- **Reference evidence:** `tree-trident-waysin-TRI-1440x900.json`, `pads-home-both-1440x900.json`
- **Harch evidence:** `tree-harch-waysin-HAR-1440x900.json`, `pads-home-both-1440x900.json`
- **Viewport:** 1440×900
- **Description:** Trident: section pad 128px/128px, h2 48px 2-line two-tone
  (1200px), 3 cards 384×480. Harch: inner pad 96px top / 64px bottom
  (container `pt-16 md:pt-24` + grid wrapper `pb-16`), h2 48px 2-line, cards
  384×478 — card grid matches the reference almost exactly, but the section
  is 825px vs 900px. Node density 59.8 vs 21.3 nodes/100px.
- **Why it matters:** The cards are right; the frame is cramped at the bottom,
  which the eye reads as "cheaper" than the same cards with reference
  breathing.
- **Severity:** V2
- **Proposed correction:** Change ways-in container to the shared section
  rhythm: top 128px / bottom 128px (drop `pb-16` from the grid wrapper, use
  the 129.6px `py-section` token used by the runs/standards sections).

## A1-05 — Standards band: object-free compact card row vs asymmetric illustrated composition
- **Route+section:** `/` — standards band
- **Reference evidence:** `tree-trident-standards-TRI-1440x900.json`, `home-trident-home-1440x900-sec5.png`
- **Harch evidence:** `tree-harch-standards-HAR-1440x900.json`, `home-harch-home-1440x900-sec5.png`
- **Viewport:** 1440×900
- **Description:** Trident 796px: 2-col asymmetric grid 800/400 — left: h2
  430×120 + link para; right: 400×240 trust-object illustration (3 svgs, 33
  abs) + h3 19px + 336×69 text; full-width 760×96 link para below. Harch
  627px: equal-height 1200×188 grid (776px bordered card + 408px stack) +
  760×109 note; 0 svgs, 6 abs, 34 nodes vs 135.
- **Why it matters:** The band that must carry "we're held to standards" in
  the reference carries an illustrated object at 2:1 asymmetry; Harch's
  bordered-card pair reads as a form, not a claim.
- **Severity:** V2
- **Proposed correction:** Recompose as ≈800/400 asymmetric grid; right
  column gets a 400×240 technical object (SVG/CSS diagram, ink/paper tones —
  coordinate with Team B for the asset) + 19px h3 + 336px text beneath; keep
  the 760px link para as the closing line.

## A1-06 — Heading system: section h2s run 3–7 lines vs reference 1–2
- **Route+section:** system-wide; measured on `/solutions`, `/solutions/startups`, `/platform`, `/platform/agents`, `/about`, `/contact`, `/how-it-works`
- **Reference evidence:** `estate-trident-*-1440x900-geom.json` (h2s: 40px w321 1L; 56px w672 2L; 52px w1232 1L; 44px/36px 1L)
- **Harch evidence:** `estate-harch-*-1440x900-geom.json` (h2s 48.96px w768: 3L/5L/1L/5L/3L/3L/3L; `/about` h2 7L; `/contact` h1 6L)
- **Viewport:** 1440×900
- **Description:** Harch fixes every interior h2 at 768px measure and lets it
  wrap to 3–5 (worst 7) lines; the reference varies measure with content
  (321–1232px) and keeps h2s to 1–2 lines. Harch average h2 ≈3.4 lines vs
  reference ≈1.5.
- **Why it matters:** Multi-line display headings read as body text —
  hierarchy inverts (the reference uses the second line as a *muted
  qualifier*, not as more heading).
- **Severity:** V1 (systemic — one component fix across all interior routes)
- **Proposed correction:** Cap interior h2s at 2 lines: set measure
  400–900px by content, move qualifier clauses to a muted second span
  (reference two-tone pattern), 48px/500 stays. Route sweep post-fix with the
  estate probe.

## A1-07 — /how-it-works: 13 equal-weight sections, no long-form staging
- **Route+section:** `/how-it-works`
- **Reference evidence:** `estate-trident-how-it-works-1440x900-geom.json`, `estate-trident-how-it-works-1440x900-full.png`
- **Harch evidence:** `estate-harch-how-it-works-1440x900-geom.json`, `estate-harch-how-it-works-1440x900-full.png`
- **Viewport:** 1440×900
- **Description:** Harch: 10091px, 13 sections, four at exactly 702px (+
  962, 1330...) — metronome rhythm. Reference: 6737px, 3 sections, with the
  process as ONE 4412px staged narrative.
- **Why it matters:** The page that explains the method needs one sustained
  composition; equal 702px blocks flatten the argument into tiles.
- **Severity:** V2
- **Proposed correction:** Merge the four 702px process steps into one staged
  section using the A1-01 grammar (sticky visual + steps over ≈2400px);
  target page ≈7000px.

## A1-08 — /platform + /about: distributed equal sections vs one hero moment
- **Route+section:** `/platform`, `/about`
- **Reference evidence:** `estate-trident-products-1440x900-geom.json` (largest section 2783px)
- **Harch evidence:** `estate-harch-platform-1440x900-geom.json` (largest 1231px, 8 sections), `estate-harch-about-1440x900-geom.json` (5316px, 7 sections vs reference 2931px/4)
- **Viewport:** 1440×900
- **Description:** Harch `/platform` 6871px spreads 8 medium sections
  (385–1231px); the reference concentrates 7140px into one 2783px product
  grid moment. Harch `/about` is +82% taller than the reference with 7
  near-equal sections.
- **Why it matters:** Every section weighing the same means no section
  matters; the reference composes one large "catalog" gesture per hub.
- **Severity:** V2
- **Proposed correction:** On `/platform`, collapse the 5 platform-product
  sections into one ≈2800px staged grid (large cards with console previews);
  on `/about`, merge the three mid-band sections into one narrative block
  (target ≤4000px page).

## A1-09 — /writing: editorial estate −43% (no featured lead, no closing band)
- **Route+section:** `/writing`
- **Reference evidence:** `estate-trident-blog-1440x900-geom.json` (4897px, 4 sections: 447 + 2593 + 1879 + 812)
- **Harch evidence:** `estate-harch-writing-1440x900-geom.json` (2791px, 2 sections: 323 + 1234)
- **Viewport:** 1440×900
- **Description:** Reference composes the editorial index as hero → featured
  + list (2593px) → secondary tier (1879px) → CTA band (812px). Harch has
  hero + one 1234px list.
- **Why it matters:** Editorial depth is a credibility asset for a security
  firm; the index is where it shows.
- **Severity:** V2
- **Proposed correction:** Add a featured lead card (≈55% width) above the
  list, a second tier of compact rows, and a closing CTA band — target
  ≈4500px, 4 sections.

## A1-10 — Hero h1 measure +29% and fold start 81px higher
- **Route+section:** `/` — hero headline
- **Reference evidence:** `census-trident-hero-1440x900.json` (h1 619×138 @y=313; 625px at 1920; 64px held at 1280)
- **Harch evidence:** `census-harch-hero-1440x900.json`, `home-harch-home-{1920x1280,1440x900,1280x800}-geom.json` (h1 800px wide all viewports; y=232; drops to 56.96px at 1280)
- **Viewport:** all three desktop
- **Description:** Harch h1 spans 800px vs reference 619–625px (−23% measure
  available); h1 top at y=232 vs 313; at 1280×800 Harch's h1 falls to 56.96px
  while the reference holds 64px.
- **Why it matters:** A 620px measure at 64px is the reference's
  typographic posture (taller, narrower column); 800px reads as a wider,
  flatter block and the fold shows more heading before the console.
- **Severity:** V3
- **Proposed correction:** Cap h1 max-width at 640px (2 words per line at
  64px), raise hero content top offset to ≈310px, and hold 64px down to
  1280px (clamp floor).

## A1-11 — Section padding rhythm: outliers break the shared token
- **Route+section:** `/` — cross-section rhythm
- **Reference evidence:** `pads-home-both-1440x900.json` (128/128, 92/80, 112/112, 96/112, 96/96, 112/112)
- **Harch evidence:** `pads-home-both-1440x900.json` (ways-in inner 96/64; standards inner 129.6/16; runs + kill-chain 129.6)
- **Viewport:** 1440×900
- **Description:** Harch's `py-section` token is 129.6px, but ways-in uses
  custom `pt-16/24`+`pb-16` (96/64) and the standards band closes with 16px
  bottom pad before the 128px spacer strip. Reference varies 80–128
  deliberately; Harch's variance is accidental.
- **Why it matters:** Seams breathe unevenly — one section ends tight, next
  starts loose; the page rhythm loses its grid logic.
- **Severity:** V3
- **Proposed correction:** One token set: 128px py for major sections, 96px
  for bands, applied uniformly; remove per-section bespoke `pb-16`/`pb-4`.

## A1-12 — Solutions child pages: 10-line h1 + 5-line h2s (heading hierarchy inversion worst case)
- **Route+section:** `/solutions/startups` (and siblings)
- **Reference evidence:** `estate-trident-solutions-1440x900-geom.json` (h2s 40px 1L)
- **Harch evidence:** `estate-harch-solutions_startups-1440x900-geom.json` (h1 64px 10L; h2 48.96px w672 3L/5L; docH 6495)
- **Viewport:** 1440×900
- **Description:** The child-page h1 wraps to 10 lines (64px, 576px measure)
  — a full paragraph set as a heading; h2s at 3–5 lines.
- **Why it matters:** Worst instance of A1-06 on a route family; kills the
  page's hierarchy immediately at the fold.
- **Severity:** V1 (route-level instance of the systemic A1-06)
- **Proposed correction:** Split the h1 at one controlled break with a muted
  second line (reference two-tone h1 grammar), max 4 lines total; same h2
  treatment as A1-06.

---

## Coverage and instruments

- Routes×viewports inspected: homepage both sites × 3 viewports (6) with
  section-by-section element shots; Harch estate 14 routes @1440×900 + 5
  routes × {1280×800, 1920×1280}; Trident estate 11 routes @1440×900 + 4
  routes × {1280×800, 1920×1280} — 49 route×viewport geom records.
- Evidence: 193 PNG + 65 JSON (see `evidence/A1/`), incl. per-section element
  shots `home-*-1440x900-sec{0..7}.png`, recursive section trees
  `tree-*.json`, hero/runs censuses `census-*.json`, padding probe
  `pads-home-both-1440x900.json`.
- Instruments: `a1_common.py` (capture harness), `a1_home_deep.py`,
  `a1_sec_shots.py`, `a1_deep_sections.py`, `a1_section_tree.py`,
  `a1_estate.py`, `a1_estate_analysis.py`.
- VLM comparison attempted on hero pair — service rate-limited (429),
  per BASELINE §7; DOM measurement stands as the instrument.

## Not gaps (measured, matched — do not re-litigate)
- Ways-in card grid: 3×384×478 vs reference 3×384×480 — matched.
- Final CTA: 465px vs 464px, same two-line h2 grammar.
- Platform hub h1: 90px/400 w1200 3L vs reference 90px/400 w1100 3L.
- Research/lab-notes section: 967px vs 803px, Harch denser with 51 abs
  objects — reference-grammar compliant.
- Document heights overall: 10514 vs 9941 (homepage) — comparable.
