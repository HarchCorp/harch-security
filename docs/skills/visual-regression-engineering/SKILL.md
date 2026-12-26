---
name: visual-regression-engineering
description: Build reusable visual QA — controlled viewport/state capture matrices, pixel-diff comparisons that account for animation and antialiasing, DOM-geometry assertions as the stable complement, and before/after evidence chains. Use when fixes need proof they didn't regress anything.
---

# Visual Regression Engineering

Pixel-diff alone lies on animated sites. This skill combines it with DOM geometry so
the comparison is trustworthy and the evidence chain is reproducible.

## 1. The capture matrix

Controlled dimensions (the six canonical viewports) × page states (initial viewport,
scrolled-to-section, after-interaction, timed frames t2/t10 for animation states) ×
routes. Same URL, same wait discipline (networkidle + fixed settle), same device
scale factor — the entire value of the diff dies with inconsistent capture.

## 2. Reading pixel diffs honestly

- **Legitimate motion noise**: living canvases drift 0.2–10% between frames —
  expected, not regression. Mask known animated regions or accept a baseline noise
  floor.
- **Antialiasing**: 1px edge shimmer at borders/text — threshold the diff (ignore
  < 2% area change at borders) or compare downscaled copies.
- **Dynamic content**: timestamps, typewriter text mid-cycle — freeze time
  (`page.clock` / freeze counters) or capture at a deterministic state.
- **True regressions**: layout shifts (whole bands moving), missing sections,
  changed geometry — these exceed any noise floor and also show in DOM geometry.

## 3. DOM geometry as the stable channel

Pair every screenshot diff with geometry assertions: document height ±2px per route
at fixed viewport, section count, section top positions, h1 rect, container widths.
Geometry is deterministic where pixels are not — a changed doc height with a same-looking
screenshot is a real regression (content gained/lost). Store per-route geometry
snapshots as JSON; assert on deltas.

## 4. Before/after evidence chains

For every fix: capture BEFORE on production, AFTER locally on the same route ×
viewport, and AFTER-PRODUCTION post-deploy. Ship the trio — a fix without a
production-side re-capture is an unverified claim. Name files
`<route>.<viewport>.<state>.{before,after}.png` under a chantier evidence dir;
commit the curated key set, not the bulk.

## 5. Console + network as regression channels

A fix that silences one visual defect but introduces a hydration error is a
regression: collect console/pageerror/requestfailed per capture; diff those lists
between before and after too.

## 6. Rate-limit-aware VLM inspection

VLM inspection of crops is the visual read for changes too subtle for thresholds —
but quota is shared and bursts 429. Batch sparingly, save every response to JSON
(`-o`), retry with backoff (10/20/30s), and treat VLM text it cannot resolve at ≤8px
as unreliable — DOM search settles those.
