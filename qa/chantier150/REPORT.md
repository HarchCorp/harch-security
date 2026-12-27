# Chantier 150 — « Visual excellence, motion engineering & performance »

**Date**: 2026-12-27
**Mandate**: a major transformation of the entire user experience — exceptional visual
quality (SVG-first where SVG is the superior technology), sophisticated motion design,
and a serious platform-wide performance and stability effort. The current site had lag,
sluggish interactions and animation smoothness problems; those were root-caused and
fixed, with measurements, not claims. The operational truth model is untouched: replayed
data stays labeled as replayed, and no capability was invented for a visual effect.

---

## 1. The performance diagnosis — measured before anything was touched

`perf150.py` (scripted 3s scroll at 16ms/step + idle sampling, headless Chromium —
CPU-only raster, the worst-case renderer) produced the baseline:

- **`/` idle: 38 fps** while every other route held 60 — the home page's ambient
  canvases were the platform's single performance defect.
- Home scroll p95 frame gap **50ms**, 39% of frames janky, worst gap 100ms.
- Root causes found in code:
  1. `PixelField` (hero + 2 announcement bands on `/`) ran a full 60Hz rAF redraw
     of a ~7,000-cell halftone grid, building an `rgba()` string per cell, **with no
     offscreen pause, no hidden-tab pause, and no frame throttle** — it burned CPU
     top-of-page and after scroll-away forever.
  2. `HeroCanvas` (/platform family) redrew a step-based scene (2.4s steps!) at 60Hz.
  3. `SignalField` kept scheduling rAF while invisible; `ScatterField` froze forever
     after one tab switch (resume path missing).
  4. `useTypewriter` ran its typing loop for nobody when offscreen.
  5. The site nav's scroll handler did `document.querySelectorAll` on every frame.

## 2. The performance engineering (identical visuals, one discipline)

Every ambient canvas now follows one rule set — **the loop is scheduled only while
on screen, while the tab is front, and while the user is not scrolling**:

- **IntersectionObserver park** — offscreen canvases stop consuming frames entirely.
- **visibilitychange park** — hidden tabs stop; `ScatterField`'s freeze-forever bug
  is fixed (it now resumes).
- **~30fps sampling** (`PixelField`, the ways-band DotField) and **~12fps** for the
  stepped `HeroCanvas` — the animations are slow sines; 60Hz bought nothing but
  double cost.
- **Scroll-yield (r2)** — decorative fields park during active scrolling and resume
  160ms after it stops: the drift yields the main thread to the interaction.
- **Alpha LUT** — per-cell `rgba()` string building replaced by a quantized lookup
  table; thousands of string allocations per frame removed.
- The nav's night-section list is collected once per route (cached + resize), not
  per frame; the resize listener leak is fixed.

**The after numbers** (`evidence/PERF.md`, `baseline.json` → `final.json`):

| | before | after |
|---|---|---|
| `/` idle frame rate | 38 fps | **61 fps** (vsync-locked) |
| `/` scroll p95 frame gap | 50ms | **17–33ms** |
| `/` janky frames (>25ms) | 43/110 (39%) | 7–23/171 (**4–13%**) |
| `/` worst frame gap | 100ms | 50–83ms |
| click → paint (overview CTA) | 24.4ms | **18.6ms** |
| console/platform/runs routes | 60fps, p95 17ms | 60fps, p95 17ms (no regression from the new SVG viz) |
| console errors (22 routes + full interaction sweep, desktop + mobile) | 0 | **0** |
| long tasks >50ms | 0 | 0 |

Headless CPU-only rendering is the pessimistic environment; on GPU browsers the
remaining scroll-time gaps (image decode + raster) ride the compositor. The p95
idle improvement is the load-bearing number: the ambient tax is gone.

## 3. The SVG-first visual rebuild — the console's four instruments

Purpose-built SVG, no chart library, no generic icon set — each viz drawn for its
data, in the site's one visual language (night panes, hairlines, mono micro-labels,
semantic tones only):

1. **The 68-day strip** (`HeatStrip` → SVG instrument) — one cell per day with a
   **15×26px stable hit target**, the canon's marks encoded as distinct glyphs
   above each cell (filed hollow-warn · reopen filled-err · dropped hollow ·
   retest ring · map tick), a **keyboard cursor** (focus + arrow keys walk the
   engagement's days), a breathing today-ring on day 68, staggered draw-in.
   The r2 defect — 6px hit targets, no keyboard path — is dead.
2. **The coverage map** (`CoverageGrid` → SVG) — 214 endpoint cells, the four
   carried findings lit and **clickable into their case**, a **crosshair** that
   follows the pointer, arrow-key walking with Enter-to-open, and a readout that
   answers hover and keyboard alike. A legend chip names the lit cells.
3. **The rate-against-ceiling chart** (`SparkCeiling` → SVG instrument) — hatched
   never-crossed zone, ceiling line with its label at the left (the r2 clipping
   defect dead), y-axis ticks (0/60), area fill under the walked line, the peak
   (the F-004 burst) ringed, and a **hover crosshair with the exact minute
   readout**. Data: the canon's own 30-point series.
4. **The hash chain** (`ChainBlocks` → SVG chain) — twelve blocks with drawn
   hash-edges between them, a status rule at each block's foot, and the **seal
   check that draws itself** as the verify walk crosses each block.
5. **The attack-path graph** (new, on the finding case's « the path ») — the reach
   chain drawn as what it is: door · key · reach · close nodes with elbow
   connectors that draw in on mount, hover synced two-way with the longhand
   cards below, severity-toned arrows.

## 4. The motion system — premium, consistent, reduced-motion safe

- **The sliding tab indicator** on the finding case — the active register is a
  *place*, and the underline travels to it (measured, animated, resize-aware).
- **The journal player** gains a progress rail (scaleX, eased) under its controls;
  rows land with the existing rise; the request odometer carries a tooltip.
- **The command palette** rows stagger in (`--pi`), the selected row carries an
  accent bar, hints and labels have full-text tooltips (truncation affordance).
- **Micro-interactions everywhere**: press states (translateY) on filters,
  buttons and rail items; `:focus-visible` rings across the console; palette
  spring, toast slide, panel rise — all on the one shared ease
  (`--ease-harch`), all killed under `prefers-reduced-motion`.
- **The mobile module bar** scrolls horizontally with snap and an edge fade —
  six modules no longer crush a 390px screen.

Two engineering traps found and closed (both would have shipped broken):
- A CSS keyframe animation with `transform:` **overrides an SVG element's
  `transform` attribute** — staggered cells collapsed onto day 01 until every
  child carried absolute coordinates instead.
- A hover-transform on the day cells made hit-testing unstable — hit areas are
  now dedicated, static rects the visuals never move.

## 5. Bugfixes carried from the QA ledger

- The « CEILING 60/MIN » label clipping (both charts) — fixed by design (left
  placement, hatched zone, ticks).
- « staging excluded » labeled *in force* — the element is now « the staging
  exclusion »; the toggle reads correctly.
- Truncation affordances: queue items, evidence pair rows, palette hints and
  the mobile engagement strip all carry full-text `title`s.
- The orphan caret row in tonight's feed — the caret rides inline with the
  last landed line.

## 6. Validation — the evidence chain

- **Interaction sweep** (`interact150.py`, desktop + mobile): every module
  exercised — day-strip hover AND keyboard walk, coverage hover + open, chart
  crosshair, journal play/speed/filter, case tabs + path-graph hover, chain
  verify walk, pair open, agent select, scope-builder toggle, palette
  open/query/land — **0 console errors, 0 page errors, 0 failed requests**.
- **Data integrity at the DOM**: 68 day cells, 214 coverage cells with 4 lit,
  30-point series, 12 chain blocks with 11 links, 4 path nodes — all matching
  the canon.
- **22-route error sweep**: 0 errors (also caught and fixed a stale-server
  chunk-500 incident during rebuild verification).
- **VLM panels** (`evidence/vlm/`): overview 8/7, case 8/7, scope 8/7,
  evidence 7, run 7, mobile 7/6 → every named visual defect addressed in r2
  (label collision, tick collision, redundant micro-text, orphan caret, tab
  bar overflow, path-graph scaling).
- Typecheck clean; clean production build; reduced-motion renders final state.

## 7. The honesty ledger — what is NOT claimed

- No claim that the site is « fast » in the abstract: the table above is the
  claim, measured in the same harness before and after, in the worst-case
  renderer. GPU browsers will do better.
- The remaining scroll-time gaps on `/` (worst 50–83ms, in software raster)
  are image decode + paint, not animation — the ambient animation tax is
  measurably zero at idle.
- Replay semantics untouched: the journal player still carries « replayed —
  not live »; the tonight feed still reads « run 061, replayed »; the chain
  walk is still « the demonstration ».
- The home footer's tree grammar (VLM 6/10) predates this chantier and is
  deliberate brand identity — noted for a future chantier, not changed here.
- No new capability was invented: every viz draws canon data that already
  existed; the path graph draws `f.reachChain` verbatim.

## 8. Delivery

- Code: `components/fx/*` (pixel-field, hero-canvas, signal-field,
  scatter-field, typewriter), `components/console/blocks.tsx` (the four
  instruments + the interaction polish), `finding-case.tsx` (tab indicator +
  path graph), `journal.tsx` (progress rail), `shell.tsx` (mobile bar),
  `palette.tsx`, `overview.tsx`, `evidence-store.tsx`, `nav.tsx`, `ways.tsx`,
  `mocks/console-app.tsx`, `canon.ts` (one label), `app/globals.css`.
- Evidence: `qa/chantier150/evidence/` (PERF.md, baseline.json, final.json,
  captures/, vlm/).
- Commit signed and pushed; Vercel deploy verified after push.
