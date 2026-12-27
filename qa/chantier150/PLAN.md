# Chantier 150 — « Visual excellence, motion engineering & performance »

**Date**: 2026-12-27
**Mandate**: exceptional visual quality (SVG-first where SVG wins), sophisticated
motion, and a serious performance-and-stability effort across the whole platform —
the current site's lag and sluggish interactions root-caused and fixed with
measurements. Operational truth model untouched.

## The plan

1. **Measure first** — a repeatable harness (FPS under scripted scroll, frame-gap
   histograms, idle frame rate, heap, console/page errors, click latency) run
   against the production build before any change.
2. **Performance core** — one discipline for every ambient canvas: park when
   offscreen, park when the tab hides, park while scrolling, sample at the
   rate the animation needs (30/12fps), paint through alpha LUTs. Typewriters
   pause offscreen; the nav scroll handler caches its queries.
3. **SVG-first rebuild** — the console's four data visualizations redrawn as
   purpose-built interactive SVG (day strip, coverage map, rate-vs-ceiling
   chart, hash chain) plus a new attack-path graph on the finding case: real
   hit targets, keyboard paths, crosshair readouts, draw-in motion.
4. **Motion system** — sliding tab indicator, journal progress rail, palette
   stagger, press states, focus rings, mobile bar scroll — all on the shared
   ease, all reduced-motion safe.
5. **QA ledger** — fix every named defect from the VLM rounds; verify data
   accuracy at the DOM; interaction sweep of every module desktop + mobile;
   re-measure and compare.
