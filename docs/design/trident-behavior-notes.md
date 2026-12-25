# Reference Behavior Notes — the live-browser investigation (chantier 128)

Text-only behavioral spec distilled from a real-browser investigation of
https://trident.security (desktop 1440×900 + mobile 390×844, Dec 2026).
Evidence captures live in the workspace (not in this public repo).
These notes describe *interaction patterns and engineering techniques* — Harch
implements its own original assets, copy and visuals in every case.

## Global motion system (extracted from document.styleSheets, live)

- **Zero animation libraries.** Every animation is CSS keyframes + IntersectionObserver
  + rAF canvas + SMIL. 60 distinct keyframe sets in play on the homepage.
- Workhorse easing `cubic-bezier(0.32, 0.72, 0, 1)` — same curve family as Harch's
  `--ease-harch`.
- Hero exit is **scroll-driven CSS** (`animation: home-hero-exit auto linear`,
  i.e. animation-timeline: scroll()): fades + translateY(56px) + scale(0.985) as you scroll.
- Hero entrance: per-line `lift12/rise12` 0.6s, 60ms stagger.
- Sparkline "draw" is a **clip-path inset wipe**, not stroke-dashoffset.
- Pixel button: press `transform 0.09s`; cells `background-color 0.15s`.
- Outline-fill button: fill layer `transform .21s steps(6,start)`.
- Reveal: opacity 0 + 16px rise, once, staggered 80–180ms (IntersectionObserver).
- `rd-comet`: dashoffset 16px → -100px over first 25% of duration, then invisible.
- `rd-ripple`: scale .55 → 1.9, opacity .7 → 0, loop.
- Announcement bar: mirrored canvas dither waves; that wave is the ambient motion —
  **the hero app mock itself is static at rest** (draws in on reveal only).

## Homepage section behaviors (confirmed by click/hover captures)

1. **Nav mega-menu**: 80ms hover intent; two columns of rows (pixel icon + label +
   one-line note) + right context column; group headers are grey letter-spaced mono;
   footer strip with overview/partner links; Solutions context column holds a
   "sample report" mini-illustration (panel with severity tick rows) that pops in.
2. **Kill chain**: square node boxes on an isometric pixel route; **corner brackets
   MOVE between nodes as steps change** (request node → written-in node); the flaw
   node ignites red (pixel-scatter glow) on the proof step with a caption card
   (red mono kicker + white bold line); the dashed branch to code/PR lights up on
   the fix step; 4-**column** stepper under the map (active = blue top rule +
   white text, inactive grey), auto-advancing ~7s.
3. **Runs pipeline**: numbered accordion rows with a thin progress bar on the active
   row (short filled segment + long pale track); right diagram: 3 actor circles →
   elbow connectors → central badge with concentric glow rings → 4 surface trays
   with logos; per step the connector re-colors (red for flaw, green for retest)
   and an **outcome card** appears below with mono key/value rows and a colored
   glow matching the step's semantics.
4. **Research**: winner row of the bench chart gets a tinted row + inset accent bar;
   segmented tick bars (6px on / 2px off repeating gradient).
5. **Trust**: dashed strokes self-draw (900ms), glint sweep ×2, blink/shake on points.
6. **Footer**: terminal-tree columns with scramble-on-hover; giant pixel wordmark at
   the base; "Ask AI" tiles with prefilled prompts; BACK TO TOP.

## Page-level behaviors

- **/attack**: 4-row accordion auto-cycles with a 7s advance bar on the active row;
  panels are full simulated interfaces; white-box panel is the whole app window with
  tabs (Overview/Investigation/Code to cloud/Remediation/Activity) and a right meta
  tile (Status, Severity, Reaches, Proof, Owner, First seen, Last retest) plus an
  attack-path canvas with a legend (solid = proven, dashed = not connected).
- **/products**: sticky left scroll-spy tour nav (active = dark + bar glyph); demo
  blocks = big H3 + one-liner + dark pill + large mock with a small **overlay chip
  pinned to the mock corner** naming the screen; the nav column stays fixed while
  the mock column scrolls.
- **/how-it-works** (11.7k px): left column STICKY — dash, mono "01 / 05", domain,
  giant step word, two paragraphs; right: rail of numerals 01–05 over a **tick
  strip** (completed ticks solid, remaining pale); panels swap on scroll; mock is a
  white card with a pixel border + breadcrumb toolbar ("EXAMPLE" chip).
- **Mobile**: hero mock drops its sidebar; kill chain becomes a vertical numbered
  timeline; nav becomes a sheet with grouped accordions ("Open menu" button).
- **Hero app sidebar has collapsible sections** (Surface / Cloud / Inventory) — real
  `<button aria-expanded>` widgets inside the simulated window.

## What Harch already exceeds (keep, don't level down)

- Harch's ConsoleApp has continuous ambient life (typing agent line, blinking
  dots, animated progress bars) — the reference mock is static at rest.
- Harch's honesty system (fictional-target labels, "The Bar" protocol diagram
  instead of a benchmark scoreboard) is a brand asset.

## Reconstruction deltas chosen for Harch (chantier 128)

1. Signal-field canvas hero (ink-halftone wave + sparse acid live cells) — the
   paper-world answer to the pixel ocean. Ambient, offscreen-paused.
2. Kill-chain 2.0: 4-column stepper, moving corner brackets, flaw ignition with
   caption card, lit code branch.
3. Chrome: live signal-mark sweep, tone-aware header, morphing mega-menu with
   proof-sheet context art, Ask-AI tiles, ASCII wordmark footer.
4. Product pages: hero mock windows + sticky scroll-spy tours with overlay chips.
5. How-it-works: sticky step journey with tick-strip rail.
6. Writing index: featured card + typing terminal covers + meta chips.
