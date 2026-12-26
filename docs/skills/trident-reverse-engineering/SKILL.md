---
name: trident-reverse-engineering
description: Reverse-engineer a reference site's behavior with a real browser — full route tree inventory, temporal observation, DOM-transcribed signature systems (seams, dividers, tokens), and fidelity rules for adapting patterns without copying assets. Use whenever trident.security (or any superior reference) is the bar a site must match.
---

# Trident Reverse-Engineering

The reference is the specification. Not a screenshot of it — the live site, behavior
and all, measured with a real browser. This skill is how that was done and what must
never be lost.

## 1. Route-tree inventory of the reference

Sitemap + nav + footer + internal links + editorial indexes → every accessible route,
captured at the reference viewport (1440×900) with full-page PNG + section geometry
JSON + `.inv.json` (interactive element count) + `.type.json` (per-section typography
computed styles). The inventory is per-route EVIDENCE, not memory — re-visit the live
site each time; old captures go stale.

## 2. Temporal observation (the part static analysis cannot give)

t0/t2s/t5s/t10s frame sequences per key route; hover states; scroll-triggered states
(some references populate SVG `d` attributes only on intersection — static stitches
show them EMPTY — always scroll before concluding a divider is blank); click states;
screen-recordings (30fps) of slow scrolls. Classify motion: drift fields, stepped
canvases (e.g. a canvas re-drawing every few seconds), dither transitions, typewriters.

## 3. DOM-transcribed signature systems

The reference's section seams were decoded by reading the DOM, not guessing: a 160px
dither band (2 rows of 40px blocks, viewBox `-1920 0 5280 80`) on the homepage at
every section boundary; a 64px divider (2 rows of 32px blocks, viewBox `0 0 4096 64`)
on interior pages; ground = the ENTERING side's color; `scaleY(-1)` when the dark side
follows. Harch had empty 160px spacers where those bands belong — only DOM
transcription revealed that. Transcribe before you rebuild.

## 4. Measured tokens, not vibes

Computed styles per family: h1 sizes/weights/tracking per route family (hubs 64/500
ls −0.035em; products 90/400 ls −0.045em...), h2 scale, container widths, chrome
heights (40px announcement + 64px nav), hero canvas placements. Convert the reference
palette through the target's own system (Trident blue/white/black → graphite
paper/ink steps) and KEEP the contrast hierarchy — never invent a new palette.

## 5. Fidelity rules (the honesty line)

- Patterns, grammar and proportions: adopt.
- Proprietary assets, copy, branding, actual pixels: never.
- The reference's mockups are real DOM with dozens of interactive elements — a
  static SVG standing in for them is a fidelity failure.
- Interiors: 6-card grid → 4-step process → comparison cluster → navy band →
  matrix → FAQ → CTA is a grammar, adapt the content to the target's own truth.
- Dead-simple layouts where the reference has composed asymmetry = unfinished
  reconstruction, keep going.
