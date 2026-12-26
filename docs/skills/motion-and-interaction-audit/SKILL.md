---
name: motion-and-interaction-audit
description: Audit every interactive element and animation honestly — timed capture sequences, canvas animation verified by pixel-diff, scroll-reveal ground truth (AT-LOAD / AT-REACH / NEVER), sticky/jitter probes, dead-control detection, keyboard/reduced-motion passes. Use when "every control must work" is the bar.
---

# Motion & Interaction Audit

A control that looks clickable but does nothing is a dead control (P1 minimum).
An animation that is assumed running but is actually frozen is a P1. This skill
measures both — never assume, always probe.

## 1. Interaction inventory + dead-control sweep

Enumerate all `a, button, [role=button], [role=tab], summary, select, input, label`.
For each visible one: click it, assert a state change (aria-expanded, class flip,
URL change, DOM mutation). Styled elements that look like buttons but produce no state
change = dead controls. Record per route: count probed, count working, dead list.

Forms: submit empty → validation visible + readable at mobile width; happy path
→ network call fires (watch for the /api/ request), success state renders.

## 2. Timed capture sequences (the temporal record)

Load → screenshots at t0 / t2s / t5s / t10s. Compare: late hydration pops, content
jumping in, CLS. For canvases: screenshot the same canvas region twice ≥3s apart and
pixel-diff (PIL ImageChops) — report `changed_pct`; 0.0% = frozen canvas, a real
defect when the design promises a living field. Distinguish slow drift (0.2–0.3%
per window) from animation (5–10%+) from frozen (0).

## 3. Scroll-reveal ground truth (the artifact killer)

Slow-scroll in ~300px steps with a mutation/IO observer; classify every reveal
element AT-LOAD / AT-REACH(opacity reaches 1) / NEVER-REVEALS. `never_reveal: []` is
the healthy baseline. Only NEVER items are defects. This classification is what
separates real invisible content from the full-page-screenshot artifact — static
stitches always show reveals at opacity 0 (chantier 141's biggest false-positive
source: VLMs called those sections P0 "invisible text" from unscrolled crops).

## 4. Sticky & scroll behavior

Probe sticky elements with 60px scroll steps: getBoundingClientRect over steps —
oscillation = jitter. Scroll past pinned sections, verify clean release. For anchor
links, verify landing positions clear the sticky header (`scroll-margin-top`).

## 5. Keyboard + reduced motion + a11y floor

Tab chain through header → hero → one mid-section: focus indicators visible at every
step (count x/y with indicators / total). Enter activates. Menu aria-expanded flips.
`prefers-reduced-motion: true` context: content still reachable, no
invisible-with-reduced-motion bugs, canvases/static acceptable.

## 6. Nav/menu behavioral checks

Dropdown opens (hover on desktop, click on touch), items listed, links resolve 200,
closes on mouseout/Escape/click-out, browser back/forward restores sane state, body
scroll lock while overlay open (check `document.body.style.overflow`), mobile menu
overlay lists all groups, close button works, second open works.

## 7. What motion defects look like

Elements remaining invisible after scrolling (P1) · entrance animations shifting
sibling layout (P2) · animation clipped by an overflow-hidden parent (P2) ·
inconsistent timing/timing functions between adjacent components (P3) · unintended
looping/stutter (P2) · frozen canvas that the design presents as living (P1).
