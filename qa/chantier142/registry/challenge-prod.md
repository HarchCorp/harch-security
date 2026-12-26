# CHANTIER 142 — POST-DEPLOYMENT CHALLENGE VERDICT (C3 lineage, production)

**Inspector:** C3 post-deploy challenger (independent). **Target:** `https://harchsecurity.tech`
(live). **Method:** 11 fresh Playwright instrument runs (`qa/chantier142/scripts/ch_*.py`),
evidence in `qa/chantier142/evidence/director/challenge/` (13 JSON + 11 screenshots).
Every number below is my own measurement on production — the director's JSONs were read
only to be challenged, never trusted. Viewports: 1440×900, 1280×800, 1920×1080, 390×844,
320×568.

**Verdict: the director's claims SURVIVE. 23 claims re-measured → 23 CONFIRMED,
0 REFUTED, 2 NEEDS-REFINEMENT (evidence labeling, not deployed behavior).
0 material regressions found; 3 V3 micro-observations recorded below.**

docH (mine, identical to director): **desktop 10820 · mobile 12029**.

---

## 1. Claim re-measurements

| # | claim (as briefed) | my numbers on prod | verdict |
|---|---|---|---|
| 1 | A2-01 footer ×1 on / (×1 on /about) | `footer` count: 1 on `/` (1168px tall), 1 on `/about` | **CONFIRMED** |
| 2 | B1-01 hero 5 background depth planes | 5 direct `aria-hidden` planes in the hero section (tonal plane, dot grid, ray sheen, halo trio, vignette) | **CONFIRMED** |
| 3 | B1-02 6 floaters on 3 planes | 6 floaters — finding card (270×108, y594), open-findings (218×125, y717), 9.1 badge (195×74, y607), polygon cluster (172×128, y1294, z−10), 2 flanking chips; 3 depth planes: above-window / on-window-edge / below-window | **CONFIRMED** |
| 4 | B1-02 ring + 18px/40px shadow families | computed shadows: cards = `rgba(241,241,243,.05) 0 0 0 2px` (ring) + `rgba(0,0,0,.38) 0 18px 40px −8px`; chips = `0 1px 2px −1px / 0 1px 1px` micro family | **CONFIRMED** (exact values) |
| 5 | B1-04 tonal shadow scale in prod CSS | all 6 tokens present in the shipped stylesheet: `--sh-micro/ring/card/lift/window/lit` | **CONFIRMED** |
| 6 | B1-03 console chrome | strip border alpha 0.1 (translucent oklab), 1 inset lit-edge shadow, 20 distinct background tones (≥5-step night ramp) | **CONFIRMED** |
| 7 | A1-10 hero h1 max-width 640 | h1 rendered measure 640px @ 64px font | **CONFIRMED** (renders 3 lines — see §3) |
| 8 | A1-04 ways-in 128px bottom breath | wrapper computed padding-bottom **128px** | **CONFIRMED** |
| 9 | A1-05 standards band 2:1 + trust object | computed grid columns **773px / 387px (ratio 1.997)**; trust SVG 387×232, aspect 1.667 = 400:240 viewBox; h3 "A defensible guest, in writing." 19px + body text | **CONFIRMED** |
| 10 | A1-01/B3-02 runs walk: 2100px track, 784px sticky, 10%→01 / 50%→03 / 85%→05, click pins | track class `lg:h-[2100px]`, measured **2100px**; sticky grid **784px** (top 96px); walk re-driven through the component's own progress formula → 10%: step 01, 50%: step 03, 85%: step 05; click step 04 → stays 04 at 85% scroll with "pinned" label | **CONFIRMED** (see refinement R1) |
| 11 | A1-03/B3-01 kill-chain: h2 728 + para 416, stage 446, callouts attached | h2 **728px** (2 lines, muted second line rgb(161,161,170) = two-tone), para **416px**, 56px gutter; stage full-bleed 1440×**446**; callout row **10px** below stage, 1200px wide | **CONFIRMED** |
| 12 | A2-02 glimpse @390: 216px strip + bottom fade + one floating card | strip **216px** tall, fade overlay 104px (`to-night` gradient, `lg:hidden`), exactly **1** floating card visible (open-findings, 186px) | **CONFIRMED** |
| 13 | A2-03 runs @390: pipeline + accordion only, incident+artifact in open body | desktop track `display:none` below lg; 5 accordion rows; open panel contains "The incident, structured" + artifact (`harch — surface map` Terminal) | **CONFIRMED** |
| 14 | A1-06/A1-12 solutions heroes 48px two-tone ≤4 lines | all 4 routes: font-size **48px**, two-tone (ink rgb(16,16,20) vs ink-3 rgb(82,82,91)); lines 4/4/2/4 — none exceed 4 | **CONFIRMED** (3 of 4 sit exactly at the cap — see §3) |
| 15 | A3-01 reading type 19px/600px | `.read-body` **19px** / measure **600px** (guides 576px) | **CONFIRMED** |
| 16 | A3-03 article ramp | h1 54.72px / sec-title 31.68px / h3 22px → ratios 1.73/1.44 (spec ≈1.8/1.45) | **CONFIRMED** |
| 17 | A3-02 /how-it-works 3 new PixelBands | 3 page-level bands live (viewBox `0 0 4096 64`, 64px) + 1 from shared CTA chrome = 4 total | **CONFIRMED** |
| 18 | C1-01 accordion hover | rows `transition: opacity .3s`, icon `transition-transform .3s` + `rotate-45` on open | **CONFIRMED** |
| 19 | C1-02 0.5s motion budget | writing essay cards **0.3s** transition | **CONFIRMED** |
| 20 | C1-03 press states | prod CSS: 8 `:active` rules, 12 `scale(` rules | **CONFIRMED** |
| 21 | C2-01 44px nav targets | mobile toggle **44×44px**; drawer rows 63px (overview rows 49px) — all ≥44 | **CONFIRMED** |
| 22 | C2-03 drawer notes | every drawer item row carries a note subtext ("Your live app, attacked from the out…", etc.) | **CONFIRMED** |
| 23 | B3-05 canon coherence | sidebar **Code 04**; findings **02**; "↓ 12 closed / 30 days" + "↓ 12 · 30 days"; `/api/v1/orders/:id` and `/1043`; trend 14→02 (14−12 ✓); Exports bucket **open** with **9.1** on every surface I could surface it: home hero queue, about-band row 02, LabNotes F-002, and the engineering-teams shell (`F-002 exports bucket policy crit 9.1 open · proof held` after running `harch findings list`). **No contradiction found anywhere.** | **CONFIRMED** |

Console/page errors: **0 errors, 0 failed responses** across 6 routes (`/`, `/how-it-works`,
`/solutions/enterprise`, `/writing`, `/platform`, `/about`) × 2 viewports (ch_errors.json).

## 2. Regression hunt (the briefed suspects)

| suspected regression | my measurement | verdict |
|---|---|---|
| text overlaps in the runs walk caption rows (1440 + 1280) | visibility-aware leaf scan: **0 visible overlaps** (54 leaves @1440, 46 @1280); raw-rect hits were clipped mock content inside the 196px artifact window + fade | **no regression** |
| kill-chain asymmetric header at 1280×800 | h2 728 / para 416 with **56px gap** (overlap −56px), 2-line h2, stage 1280×396 full-bleed inside viewport | **no regression** |
| trust object at 390 | drawn frame ends at screen x≈381 < 390 — content intact; SVG *canvas* overhangs 14px past the viewport edge with **no horizontal scroll** (empty canvas tail only) | no visible defect (V3 cosmetic) |
| glimpse strip at 320×568 | strip 216×220 at x=50, floating card right edge 260 < 320, h1 38px/4 lines, no h-scroll | **no regression** |
| runs sticky at 1280×800 | sticky 684px (capped `100vh−116px`), bottom 780 < 800 → **0px clipped below fold**; last step row visible with 134px margin | **no regression** |
| floating cards overlapping console text at mobile | overlaps exist at 390/320 (card over "Harch console"/"demo"/"Good afternoon", ox up to 129px) — but the **same grammar exists at desktop** (8 overlap pairs: "Meridian", "Overview", "Kill chain", "Harch console"…) — floating evidence cards riding the window is the design, at every viewport | **no new regression** (grammar, not defect) |
| flanking chips vs h1 at 1920 | left chip 315–425 vs h1 640–1280 → **215px clear**; right chip 1489–1605 → **305px clear** | **no collision** |
| C1 geometry sweep (clipped text, overlapping interactives) on `/` | interactive-element overlaps @1440: **0**; @390 all "hits" are the closed `inert` drawer's clipped links (false positives). Clipped text: all hits are hidden mega-menu panels (cw=1) or intentional mock truncations — **one real micro-clip**, see §3 | **clean** (1 micro-find) |

## 3. Micro-findings (V3 — none block the claims)

1. **Trust-object micro-label clipped (all viewports).** Inside the trust-scope SVG, the
   micro-label `EVIDENCE — READ-ONLY` (x=276, 8.5px mono) runs to ≈viewBox 406 of 400:
   measured scrollWidth 407 vs clip 387 — the last ~20px of the label are cut at the SVG
   canvas edge. Visible but micro (8.5px decorative label).
2. **Hero h1 renders 3 lines at 1440.** The 640px cap (claim = 640 measure, confirmed)
   wraps the muted line "the way an attacker would." into two; total 3 rendered lines vs
   the source's two-line design intent. Cosmetic posture note, not a claim violation.
3. **Solutions heroes at the cap.** 3 of 4 paired h1s (enterprise, startups,
   engineering-teams) wrap to exactly 4 lines — the claim's cap is honored, but with zero
   headroom.
4. (cosmetic) trust SVG canvas overhangs the 390 viewport by 14px (empty canvas, no
   content loss, no horizontal scroll).

## 4. Refinements (challenging the director's *evidence*, not the product)

- **R1 — mislabeled instrument.** `prod-verify.json` reports `runsTrackH: 2548` — that
  element is the section container, not the walk track; the actual track is the authored
  `lg:h-[2100px]` div, which I measure at **2100px** on prod. Their walk probe also used
  a hardcoded 2100px scroll span from the section top rather than the component's progress
  formula (`start = 0.6vh`, `end = −(trackH − 0.4vh)`). Both their conclusions (track
  exists; 01/03/05 mapping) happen to be right — my formula-driven re-run confirms them.
- **R2 — h1 line count.** The briefing says "hero h1 max-width 640px" (true); the design
  comment says two-line display; production renders 3 lines at 1440. The measure claim
  stands; the two-line intent does not. Filed as V3, not a refutation.

## 5. Canon note

The one number that looks wrong at first glance — "14 open" in the hero console — is the
trend chart's *30-days-ago* axis label ("30 days ago · 14 open · today · 02"). 14 − 12 = 02:
coherent with the canon, not a contradiction.

---

**Bottom line:** Rounds 1+2 hold on production under independent challenge. No claim
refuted; no new regression of any severity introduced; the two refinements are about how
the director measured (R1) and a cosmetic line-wrap (R2), and the three micro-findings are
V3 polish candidates for a future round, not blockers.
