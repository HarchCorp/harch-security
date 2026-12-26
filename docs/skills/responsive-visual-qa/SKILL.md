---
name: responsive-visual-qa
description: Test responsive behavior honestly — real mobile contexts (touch UA), in-between breakpoints (tablet 768, laptop 1280) where compositions actually break, single-column reflow of two-column heroes, full-width decorative panels, and the geometry of the reflow. Use whenever a layout must work across viewports.
---

# Responsive Visual QA

Mobile inspection is not a resized desktop screenshot. Tablet/laptop are not
"between" desktop and mobile — they are where two-column compositions get squeezed,
hero grids collapse, and decorative panels go full-width and read as broken.

## 1. Contexts (Playwright)

| viewport | context flags | what it catches |
|---|---|---|
| 1920×1280 | plain | wide composition, empty right halves |
| 1440×900 | plain | the design viewport — reference geometry |
| 1280×800 | plain | laptop: squeezed 2-col heroes, measure caps |
| 768×1024 | plain | tablet: single-column reflow, card rail misalignment |
| 390×844 | is_mobile + has_touch + iPhone UA | real mobile: fixed-height crops, hover traps |
| 320×568 | is_mobile + touch | narrow: edge-to-edge text, cramped CTAs |

## 2. The reflow checks that actually find defects

- **Fixed-height containers at mobile.** A window that is `h-[420px] overflow-hidden`
  at a viewport where its content stacks vertically amputates content — measure
  `innerH − winH` per breakpoint (chantier 141: 191–331px of console mock gone at
  mobile). The fix grammar: let self-contained mocks define their height (auto),
  keep the crop only where a fade makes it read intentional.
- **Two-column heroes below lg.** When `lg:grid-cols-[...]` collapses, the right
  column (plate/diagram) becomes full-width. A right-anchored mask (e.g. dots
  centered at 78% 30%) on a full-width panel = blank panel with a corner blob.
  Re-center masks and shorten panels below lg.
- **Card rail alignment at tablet.** Cards designed for the 400px column keep the
  hero's full width while the reading column below keeps its measure cap — the
  rail reads "collapsed column". Measure both right edges before calling it a
  defect: a deliberate reading measure (max-w-40rem) is correct typography, not
  a broken reflow.
- **H1 wrapping.** Near-widows ("route," alone on line 2) — fix with
  `[text-wrap:balance]` on display headings; verify the rewrap after.
- **Touch affordances.** Hover-only disclosures die at mobile — check the
  `<details>`/accordion fallbacks actually render.

## 3. Transition forensics (the resize sweep)

Load at 1440, resize through 1280 → 1024 → 900 → 768 → 640 → 480 → 390 → 320 with a
screenshot at each step. Compositions that "snap" badly between two steps (content
jumping columns, a grid going 2→1 leaving a stranded orphan card) are found only
this way. Also capture a mobile menu open/close at each of 390 and 320.

## 4. Severity calibration

- P1: horizontal scroll, content amputated, wrong-tap targets, unreadable reflow.
- P2: blank-panel reflow, near-widow headings, edge-to-edge cramped display text,
  mask asymmetries below lg.
- P3: rhythm unevenness that only appears at one width.

Record viewport + breakpoint on every defect — "responsive" findings without the
viewport are unusable.
