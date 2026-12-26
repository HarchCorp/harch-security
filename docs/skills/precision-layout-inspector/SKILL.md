---
name: precision-layout-inspector
description: Find tiny visual inconsistencies — overlaps, clipped text, misaligned baselines, icon centering, off-token spacing — by MEASURING DOM geometry (bounding boxes, computed styles) instead of eyeballing, then verify each candidate against a real screenshot before recording. Use for pixel-discipline QA where small layout bugs matter.
---

# Precision Layout Inspector

Doctrine: nothing is "fine" because it looks fine from afar. Measure. A label 3px off
its baseline, a module touching another module, an illustration crossing a cable,
a heading clipped by its container — these are real defects. Find them, measure
them, fix them, verify them.

## 1. The measurement instruments (DOM, in-page)

Run in page context (Playwright `page.evaluate`), scroll the page in ~0.8-viewport
steps and re-run per band:

- **Text-vs-text overlap**: leaf text elements from unrelated parents whose rects
  intersect > 6×6px. Exclude ancestor relations.
- **Clipped text**: `el.scrollWidth > el.clientWidth + 3` with `overflow != visible`
  (x and y variants). Beware `sr-only`/hidden elements (clientWidth 1px) — filter by
  visibility first or you drown in false positives.
- **Interactive overlap**: buttons/links (non-nested) whose rects intersect > 4px —
  wrong-click risk. Inline nav/footer links in one flex row over-match: exclude
  same-parent siblings.
- **Text-over-decorative**: text rects intersecting absolutely-positioned
  svg/canvas/img — the text-over-canvas hero is DESIGN; text crossing a line/cable/
  diagram stroke is a defect. Verify each hit visually.
- **page-h-overflow**: `documentElement.scrollWidth > innerWidth + 2` — on mobile
  this is a P1 (horizontal scroll).
- **Icon centering**: svg inside a/button whose center deviates > 3px from host
  center in BOTH axes — trailing chevrons are by design (dx-only, expect it).
- **font-too-small**: < 10px text outside console-mock micro-labels.

## 2. Triage doctrine — challenge every flag

Instrument flags include false positives. Four patterns that eat whole afternoons if
unverified (all hit in chantier 141):

1. **Scroll-reveal ghosts.** Element/full-page screenshots don't scroll; below-fold
   sections stay at opacity 0 and read as "invisible text" (VLM will call it P0).
   Ground truth: a real-scroll probe — classify every reveal AT-LOAD vs AT-REACH vs
   NEVER-REVEALS (`never_reveal: []` on a healthy site). Only NEVER counts as defect.
2. **Sticky-header overlay in section crops.** Element screenshots render the fixed
   header mid-crop — looks like the nav covering the H1. Real defect only if anchor
   jumps land obscured (check `scroll-margin-top` on targets).
3. **Designed overlaps.** Floating evidence cards over a product window; a packet
   dot riding a timeline; chip labels inside their own chips — all reference grammar.
   The floating-card bleed-through defect was real (95% opacity), the overlap itself
   was design. Fix the bleed, keep the overlap.
4. **VLM misreads at ≤8px.** VLM invents label text ("EDGE/API/RULE") for 8–9px
   micro-labels it cannot resolve. DOM text search settles it: if no such text node
   exists, it was a misread.

## 3. Tolerances (state them, don't wave hands)

text overlap > 2px = defect · interactive elements < 6px apart = defect · icon
off-center > 3px both axes = defect · h-overflow > 2px = P1 · component spacing
variance across routes > 8px = P2 · heading-size drift ±2px within a family = P2.

## 4. Cross-route consistency (the repeated-defect finder)

Computed-style sweep per route (section paddings, h1/h2 fontSize/weight/letterSpacing/
lineHeight, button paddings/radius, container widths, header height/position). Group
routes by page family, list variance, flag drift beyond tolerance. A defect that
repeats on N routes is usually ONE component fix — that's the highest-leverage fix
in the system.

## 5. Verification closure

Every recorded defect carries: id, url, section, viewport, repro, evidence path,
description WITH the measured numbers, severity, root cause, correction, agent,
verification state. Nothing is "resolved" until re-measured on production post-deploy.
