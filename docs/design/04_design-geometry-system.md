# HARCH Security — Design System Foundations 04: Geometry, Spacing, Grid, Scale

| Field | Value |
|---|---|
| Document | 04_design-geometry-system.md |
| Project | HARCH Security — world-class digital experience, Phase 0 (global design coherence) |
| Status | Approved foundation — binding for all page production |
| Owner | Design systems workstream (geometry) |
| Siblings | 01 competitor benchmark · 02 audience journeys · 03 sitemap · 05 localization · 06 SEO (parallel Phase 0 workstreams) |
| Machine tokens | `04_design-tokens.json` (JSON) · `04_tokens.css` (CSS custom properties, `--h-*`) — values are identical to this document |
| Governing mandate | 16-column desktop / 8-column tablet / 4-column mobile grid; spacing in multiples of 4/8; composition balance ratios 2/4/8; "70% scale feel" via layout width and whitespace distribution — never via `transform: scale()` |

**Notation used throughout.** `cols a–b` = element placed from grid line `a` to grid line `b+1`, i.e. it spans `b−a+1` columns. Span width = `span × col + (span−1) × gutter`. `vw` = viewport width in px. Values marked **(est.)** are estimates; all others are exact.

---

## 0. Scope and boundaries

This document is **geometry only**: spacing, grid, layout, scale, rhythm, measure.

| In scope (this document) | OUT of scope (later workstreams — do not preempt) |
|---|---|
| Grid, columns, gutters, margins | **Color system** (palette, themes, contrast tokens) |
| Spacing ladder and rhythm | **Font families / typography pairing** (sizes and line-heights here are family-agnostic) |
| Composition ratios, whitespace policy | **Logo, brand marks, wordmark clear-space** |
| Content-width tiers, measure | **Imagery, art direction, photography, illustration** |
| Modular type scale (px sizes, line-heights, clamps) | **Motion principles** (easing, choreography — only duration *values* are reserved here) |
| Radii (as geometry), z-index scale, breakpoints | **Iconography design** (only fixed icon *boxes* are pinned here) |
| Layout pattern library, section anatomy | **Content/copy, IA** (sitemap workstream) |

Tracking values (`--h-track-*`) are included because letter-spacing is horizontal geometry; family-specific optical tuning is explicitly deferred to the typography workstream.

Grounding references (all URLs verified live at authoring): Material Design 4dp baseline grid and responsive grid [1][2], Bootstrap 5.3 grid/breakpoints [3][4], W3C CSS Grid [5], Practical Typography line length [6], MDN `clamp()` [7], CSS-Tricks fluid typography [8], Utopia linear-interpolation approach [9], Tailwind 4px spacing scale [10], WCAG 2.2 target size [11], Apple HIG touch targets [12]. Full list in §References.

---

## 1. Grid system

### 1.1 Breakpoints — exact ranges

| Tier | CSS range | Columns | Canonical audit widths |
|---|---|---|---|
| Mobile | `< 768px` (`max-width: 767.98px`) | 4 | 320, 375, 430 |
| Tablet | `≥ 768px` and `< 1200px` | 8 | 768, 1024, 1199 |
| Desktop | `≥ 1200px` and `< 1440px` | 16 | 1200, 1439 |
| Wide | `≥ 1440px` | 16 (geometry frozen) | 1440, 1920 |

The three primary breakpoints (768 / 1200) match the founder mandate; 1440 is a *freeze* point, not a layout change. Bootstrap 5.3 uses 768/1200 as `md`/`xl` boundaries [3]; HARCH adds 1440 as the hard cap where geometry stops scaling.

### 1.2 Columns, gutters, outer margins — per breakpoint

| Property | Mobile `<768` | Tablet `768–1199` | Desktop `1200–1439` | Wide `≥1440` |
|---|---|---|---|---|
| Columns | 4 | 8 | 16 | 16 |
| Gutter | 16px | 24px | 32px | 32px |
| Outer margin (each side) | 20px | 40px | 96px | `max(96px, (vw−1248)/2)` |
| Column width | fluid `(vw−88)/4` ≈ 58–72px (est.) | fluid `(vw−248)/8` = 65–118.9px | fluid `(vw−672)/16` = 33–47.9px | **fixed 48px** |
| Grid region (cols+gutters) | `vw−40` | `vw−80` | `min(vw−192, 1248)` | **fixed 1248px** |
| Max layout width | — | — | — | 1440px |

Arithmetic anchors (exact): tablet col @768 = 65px, @1024 = 97px, @1199 = 118.9px; desktop col @1200 = 33px; wide col 48px and `16×48 + 15×32 = 1248`; region + 2×96 outer = `1248 + 192 = 1440`. Every value above is a multiple of 4; gutters and desktop/wide margins are multiples of 8.

**Freeze rule (the geometry cap).** At `vw ≥ 1440`: column = 48px, gutter = 32px, region = 1248px, all fixed. Surplus viewport becomes symmetric outer whitespace: at 1920 each side receives `(1920−1248)/2 = 336px`. Nothing grows past 1440 — the "cinematic calm at scale" effect comes from this cap, not from larger elements. Material constrains its grid similarly (fixed margins per device class) [2]; HARCH simply hard-stops at 1440.

### 1.3 Implementation contract (mirrors `04_tokens.css`)

```
.h-page  { max-width: 1440px; margin-inline: auto; padding-inline: 20px; }   /* mobile */
≥768     .h-page  { padding-inline: 40px; }
≥1200    .h-page  { padding-inline: 96px; }
.h-grid  { display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); column-gap: 16px; }
≥768     .h-grid  { grid-template-columns: repeat(8,  minmax(0,1fr)); column-gap: 24px; }
≥1200    .h-grid  { grid-template-columns: repeat(16, minmax(0,1fr)); column-gap: 32px; }
```

Verification: in a 1248px container, `repeat(16, minmax(0,1fr))` with `column-gap: 32px` yields exactly `(1248 − 15×32)/16 = 48px` columns. At 1200 viewport: region = `1200 − 192 = 1008`, column = `(1008 − 480)/16 = 33px`. The CSS contract reproduces §1.2 arithmetic exactly — no bespoke per-page math is ever permitted.

### 1.4 Grid overlay spec (QA)

- Fixed full-viewport overlay, `z-index: 9990`, `pointer-events: none`, drawn behind nothing else above it; per-breakpoint variables: mobile `col 72 (est. @375) / gutter 16 / outer 20`, tablet `col 97 (est. @1024) / gutter 24 / outer 40`, desktop+ `col 48 / gutter 32 / outer 96`, region box `width: min(100% − 2×outer, 1248px)` centered via `margin-inline: auto`.
- Columns rendered as translucent fills (≤12% opacity, any hue — color system is out of scope, value is QA-only); gutters fully transparent.
- Toggle: keyboard key **G** adds/removes `h-qa-grid` on `<html>`; also togglable via `data-h-qa="grid"` attribute. Full CSS in `04_tokens.css` (§QA utilities); toggle JS ships in the QA harness, never in production bundles.
- Acceptance: every structural element edge (section headers, card edges, dividers, footer boundaries) lands within **1px** of a column boundary or grid line at the canonical audit widths (320, 375, 430, 768, 1024, 1199, 1200, 1439, 1440, 1920). Sub-pixel rounding ≤ 0.5px is tolerated; anything else is a defect.

---

## 2. Spacing scale

Base unit **4px**; rhythm unit **8px**. All margins, paddings, gaps, and offsets come from the ladder. 4px and 12px values are legal **only** for intra-component spacing (R2 below); everything else snaps to 8px multiples. Material Design enforces the same discipline via its 4dp baseline grid [1]; Tailwind's default scale is built on 4px increments [10].

### 2.1 Token ladder

| Token | px | rem | Tier | Primary usage |
|---|---|---|---|---|
| `--h-space-4` | 4 | 0.25 | intra | icon ↔ label, dense list rows, tag internals |
| `--h-space-8` | 8 | 0.5 | intra | label ↔ control, button icon ↔ text, chip internals |
| `--h-space-12` | 12 | 0.75 | intra-lg | field help text, stacked form rows (dense) |
| `--h-space-16` | 16 | 1 | intra-lg | input padding, list rows, card internal stack |
| `--h-space-24` | 24 | 1.5 | component | sibling components, card body stacks |
| `--h-space-32` | 32 | 2 | component | component ↔ component default gap, card padding (sm) |
| `--h-space-40` | 40 | 2.5 | block | card padding (lg), block-to-block inside a section |
| `--h-space-48` | 48 | 3 | block | feature-card padding, section header ↔ section content |
| `--h-space-64` | 64 | 4 | section | standard section padding (desktop), major dividers |
| `--h-space-80` | 80 | 5 | section | emphasis section padding (tablet), large blocks |
| `--h-space-96` | 96 | 6 | section | emphasis section padding (desktop), hero top pad |
| `--h-space-128` | 128 | 8 | macro | inter-section rhythm (desktop), hero height blocks |
| `--h-space-160` | 160 | 10 | macro | page-level anchors, footer top pad (desktop) |
| `--h-space-192` | 192 | 12 | macro | emphasis inter-section rhythm, hero bottom pad |

### 2.2 Usage mapping (binding rules)

| Rule | Statement |
|---|---|
| R1 | Every margin/padding/gap value in production CSS resolves to a token above; no free-form values. |
| R2 | 4px and 12px may appear **only inside a component** (within its border). Between components and above, values are ≥ 16px and multiples of 8. |
| R3 | Vertical rhythm between sibling sections = 128px desktop / 96px tablet / 64px mobile (§5.1), built from section padding, never from ad-hoc margins. |
| R4 | Whitespace is structural, never leftover: if a gap is not on the ladder, the layout is wrong, not the ladder. |
| R5 | Spacing compression across breakpoints follows the fixed map in §8.2 — no improvised values. |

### 2.3 Semantic aliases (subset)

`--h-gap-intra: 8px` · `--h-gap-intra-lg: 16px` · `--h-gap-component: 32px` · `--h-gap-block: 48px` · `--h-pad-card-sm: 32px` · `--h-pad-card-lg: 48px` · `--h-section-y: 64px` (desktop std) · `--h-section-y-emphasis: 96px` · `--h-macro: 192px`. Aliases resolve to ladder values only; they exist for readability, not for new numbers.

---

## 3. Composition rules

### 3.1 The 2/4/8 balance principle

Asymmetric visual-weight ratios produce the calm, engineered feel HARCH mandates. **Visual mass** = area × density (fill, contrast, motion — density itself is later-workstream territory; geometry controls area and position).

| Rule | Statement | Canonical grid mapping (16-col) |
|---|---|---|
| C1 — trio | Sibling elements in one composition target mass ratio **8 : 4 : 2** (≈ 57% / 29% / 14%) | spans 8 / 4 / 2 columns, e.g. cols 9–16 / 4–7 / 1–2, voids at cols 3 and 8 |
| C2 — pair | Two-mass compositions use the **7 : 9 house split** (44% / 56%) | e.g. text cols 1–7 (528px) + visual cols 9–16 (608px) |
| C3 — doubling | Hierarchy steps double or halve (×2), never ×1.5: a primary is 2× its secondary | 8+4+4 featured trio; 608 + 288 + 288px |
| C4 — whitespace escalation | Breathing room escalates with mass: clear space around the primary mass is 2× that around the secondary, 4× that around the tertiary | e.g. 96 / 48 / 24px clearance rings |
| C5 — symmetry exceptions | Symmetric division (8/8, mirrored bands) is legal only for cadence patterns: standard feature trio, evidence band, footer link grid | 3× span 4 centered; mirrored split ABAB |

Tolerance: measured mass ratios within **±10%** of target (audited with overlay + screenshot area measurement). The eye calibrates; the overlay arbitrates.

### 3.2 The 70% scale feel — via layout width, never via transform

The "70% scale feel" is achieved by **constraining layout width and distributing the remainder as whitespace**. It is NEVER achieved by shrinking things (`transform: scale()`, `zoom`, fixed-width stages that are then scaled).

Width tiers (see §4 for measure rules):

| Tier | Token | Width | Ratio @1440 | Usage |
|---|---|---|---|---|
| Prose | `--h-width-prose` | 640px (guard; real limit 65–75ch) | 44% | running text |
| Feature / standard band | `--h-width-feature` | 1008px = **span 13, cols 2–14** | **70%** | primary content compositions |
| Data-dense | `--h-width-data` | 1248px = full grid region | 87% | tables, spec sheets, dashboards |
| Grid region | `--h-grid-region` | 1248px | 87% | structural frame |
| Full-bleed | — | 100vw | 100% | hero media, evidence bands, CTA band, footer |

Rules:

- **G1 (the 70% rule).** At `vw ≥ 1440`, a primary text/feature composition occupies ≤ 1008px = 70% of the reference width; ≥ 30% of the viewport is whitespace. Feature tier spans cols 2–14: leading whitespace 1 column, trailing 2 columns — a 2:4-family asymmetry (C4).
- **G2.** The 70% ratio holds only at desktop/wide; as the viewport narrows, the content ratio deliberately rises toward the grid region, reaching 100% of the region on mobile. Scale feel is a wide-viewport property.
- **G3.** Below 1440 nothing is "scaled up" to fill space — the region grows by formula (§1.2) and elements reflow across columns (§8.1).
- **G4 — banned implementations:** `transform: scale()`, `zoom`, `scale()` keyframes on compositions, fixed 1920px-wide stages scaled down. The only sanctioned fluid mechanism is `clamp()` on typography (§6) and grid reflow.
- **G5.** Prose never expands past its measure (§4.1) to "fill" a wide layout — extra width becomes whitespace, always.

### 3.3 Negative-space policy

- **N1.** At 1440, any composed section reserves ≥ 30% of viewport width as clear whitespace (except full-bleed bands and data tier, which are exempt by tier definition).
- **N2.** Minimum clearance around any primary mass: 2 gutter units (64px desktop). Around secondary: 1 unit (32px). Tertiary: 16px. (C4 escalation.)
- **N3.** Whitespace is never "filled" with ornament, extra copy, or decorative elements — emptiness is the design.
- **N4.** Vertical whitespace between sections is never < 64px on desktop, < 48px tablet, < 32px mobile (§5.1 floor).
- **N5.** Intra-component whitespace never exceeds component-to-component whitespace (an element must never breathe internally more than the space that separates it from siblings).

---

## 4. Measure and content widths

### 4.1 Prose — 65–75 characters

Practical Typography recommends 45–90 characters per line, with 66 as a classical target [6]; HARCH narrows the working band to **65–75ch** for a calmer, slower read (security audience, long-form trust content).

| Element | Measure | px guard (est., family-pending) |
|---|---|---|
| Body prose | `65–75ch`, token default **70ch** | 640px max (`--h-width-prose`) |
| Lead paragraphs | 60–70ch | 528–608px (span 7–8) |
| Captions, asides | 35–45ch | ≤ 320px (span 3 max) |
| Form helper text | 45–55ch | ≤ 400px |

The px guard exists because `ch` depends on the font (not yet chosen); once the typography workstream lands, the guard is recalibrated and `ch` remains authoritative. At 16px body, 70ch ≈ 560–640px depending on face (est.).

### 4.2 Width tier rules

- **T1.** Feature bands: 1008px (span 13, cols 2–14). Headline blocks inside may extend to span 10 (768px) but text columns stay ≤ 608px (span 8) with prose clamped to 70ch.
- **T2.** Full-bleed allowlist (100vw backgrounds/media only): hero media panel, evidence/stat band, CTA band, footer, section divider washes. Text never sits outside the grid region; in full-bleed bands, text stays within the feature tier.
- **T3.** Data-dense zones (tables, spec sheets, comparison matrices): full 1248px region, minimum effective type 12px (`--h-type-meta`), row heights 64px spec / 48px table / 56px mobile, cell padding 16/24px, 1px hairline dividers on grid lines. If a table cannot fit 1248px it scrolls horizontally inside the region — the region width itself never grows.
- **T4.** Dashboard/synthetic-data previews: panel may use the full data tier; the panel's internal mini-grid uses 8px gutters and 16px minimum cell padding; all preview data is synthetic and labeled (§7.4).

---

## 5. Section anatomy

### 5.1 Standard vertical rhythm

| Token | Mobile | Tablet | Desktop |
|---|---|---|---|
| Section padding-block (standard) | 32px | 48px | 64px |
| → inter-section rhythm (two adjacent std sections) | 64px | 96px | **128px** |
| Section padding-block (emphasis: hero, CTA band) | 64px | 80px | 96px |
| → emphasis inter-section rhythm | 128px | 160px | 192px |
| Section header block internals | eyebrow→H2: 16px · H2→lede: 24px · lede→content: 48px | same | same |

Standard sections compose their rhythm from padding only (R3): two adjacent standard sections produce 64/96/128px of separation; an emphasis section adjacent to a standard one produces 96+64=160px desktop. Both values are on the ladder — that is why the ladder tops out at 192.

### 5.2 Hero anatomy (16-col placement map)

Min-height `clamp(560px, 78vh, 896px)`; all vertical values on the ladder.

```
cols:   1    2    3    4    5    6    7    8    9    10   11   12   13   14   15   16
        ┌────┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────┐
R0 pad  │ 96px emphasis top padding (64 tablet / 32 mobile)                            │
R1      │ eyebrow ▸ cols 1–4 · span 4 = 288px                                        │
        │ +32px                                                                          │
R2      │ H1 (display-xl) ▸ cols 1–10 max · span 10 = 768px                           │
        │ +24px                                                                          │
R3      │ sub (lead) ▸ cols 1–8 · span 8 = 608px, prose clamp 70ch                    │
        │ +48px                                                                          │
R4      │ CTA group ▸ cols 1–5 · span 5 = 368px     │ meta/trust strip ▸ cols 6–8     │
R5 pad  │ 96px bottom padding; baseline sits 64px above fold floor                   │
VISUAL  │ visual panel ▸ cols 9–16 · span 8 = 608px, spans R1–R4, vertically centered  │
VOID    │ col 8 = 48px + 2×32px gutters = 112px clear between text mass and visual      │
```

- Text mass (cols 1–8 territory) vs visual (cols 9–16): 528px active text block vs 608px visual — a 7:9 house split (C2). Full-bleed visual variant: visual extends from col 9 to the right viewport edge (624px @1440); the text mass and void column are unchanged.
- Hero H1 caps at span 10; if a headline exceeds one line pair, it wraps to cols 1–7 — never widens past 10.

### 5.3 CTA band anatomy

Full-bleed background (T2); inner content cols 3–14 (span 12 = 928px = 64%); headline cols 3–10 (span 8 = 608px, ≤ 2 lines); action group cols 11–14 (span 4 = 288px, primary + secondary side-by-side, 16px gap); padding-block 96px desktop / 80 tablet / 64 mobile; legal microcopy row below actions at `--h-space-16` with meta type, cols 11–14.

### 5.4 Footer grid

```
brand + blurb + social ▸ cols 1–5 (span 5 = 368px)   void col 6
link groups ▸ cols 7–9 · 10–12 · 13–15 (span 3 = 208px each)   void col 16
legal row: 1px hairline divider across cols 1–16 → 32px pad → legal cols 1–8 · aux (language, top) cols 9–16 → 32px pad
```

Footer top padding 160px desktop / 96 tablet / 64 mobile (macro tier); link-group internal stack 8px; group-to-group separation is the 1-col void structure itself. Four-group variant: link groups at cols 6–8, 9–11, 12–14 and a contact/newsletter block at cols 14–16 (span 3) — never narrower than span 3.

---

## 6. Modular type scale (family-agnostic)

Ten steps; sizes are geometry (scale positions), not font recommendations. Fluid steps use `clamp(min, preferred, max)` interpolating linearly from **375px to 1440px** viewport — the same interpolation model as Utopia [9] and standard fluid-typography practice [7][8]. Below 375 and above 1440 the min/max clamp. Mobile minimum value active at 375; desktop maximum at 1440+.

| Token | Class | px min→max (mobile→wide) | `font-size` | Line-height | Tracking | Role |
|---|---|---|---|---|---|---|
| `--h-type-display-xl` | `.h-type-display-xl` | 56 → 96 | `clamp(3.5rem, 2.62rem + 3.76vw, 6rem)` | 1.04 | −0.015em | hero H1 only |
| `--h-type-display` | `.h-type-display` | 48 → 72 | `clamp(3rem, 2.47rem + 2.25vw, 4.5rem)` | 1.08 | −0.015em | page H1, primary stat |
| `--h-type-h1` | `.h-type-h1` | 40 → 56 | `clamp(2.5rem, 2.15rem + 1.5vw, 3.5rem)` | 1.12 | −0.01em | section H1s |
| `--h-type-h2` | `.h-type-h2` | 32 → 40 | `clamp(2rem, 1.82rem + 0.75vw, 2.5rem)` | 1.20 | −0.01em | section headers |
| `--h-type-h3` | `.h-type-h3` | 24 → 32 | `clamp(1.5rem, 1.32rem + 0.75vw, 2rem)` | 1.25 | −0.01em | sub-sections, stat secondary |
| `--h-type-h4` | `.h-type-h4` | 20 → 24 | `clamp(1.25rem, 1.16rem + 0.38vw, 1.5rem)` | 1.30 | 0 | card titles, stat tertiary labels |
| `--h-type-lead` | `.h-type-lead` | 20 → 20 | `1.25rem` (fixed) | 1.50 | 0 | intros, sub-heroes |
| `--h-type-body` | `.h-type-body` | 16 → 16 | `1rem` (fixed) | 1.60 | 0 | body prose |
| `--h-type-small` | `.h-type-small` | 14 → 14 | `0.875rem` (fixed) | 1.50 | 0 | dense UI, table cells |
| `--h-type-meta` | `.h-type-meta` | 12 → 12 | `0.75rem` (fixed) | 1.40 | +0.08em | eyebrows, captions, labels (caps) |

Checks (computed): display-xl renders 56px @375, ≈71px @768, 96px @1440; h1 renders 40 → ≈46 → 56px. Nothing below 12px ever (hard floor). `lead`/`small`/`meta` are fixed — small text does not fluidly scale; only display-scale steps breathe.

**Rules.** (a) Clamps interpolate between the 375 and 1440 anchors only; never add mid-anchors. (b) Line-heights are binding; they are the vertical rhythm half of the type scale (type baseline grid: body 16×1.6 = 25.6px line box — spacing stacks snap to 8px, not to line boxes; do not mix the two systems inside one component). (c) Tracking tokens are provisional em values; optical re-tuning belongs to the typography workstream once families land. (d) Headings never exceed 2 lines at their clamp max; if longer, drop one scale step.

---

## 7. Layout pattern library (16-col placement maps)

Span widths @48px cols / 32px gutters: span 2 = 128 · 3 = 208 · 4 = 288 · 5 = 368 · 6 = 448 · 7 = 528 · 8 = 608 · 10 = 768 · 12 = 928 · 13 = 1008 · 16 = 1248px.

### 7.1 Hero
See §5.2 map. Text cols 1–7 / void col 8 / visual cols 9–16 (7:9 split); CTA cols 1–5; trust strip cols 6–8 or below CTAs at +32px. Tablet: text span 8 (region), visual below, full-width, 32px separation; H1 clamp ≈71px. Mobile: single column, visual after text, 32px gap.

### 7.2 Feature trio
Standard (symmetric cadence, C5): card A cols 2–5 · card B cols 7–10 · card C cols 12–15 (span 4 = 288px each); voids at cols 6 and 11 (112px gaps); margin columns 1 and 16. Featured (asymmetric, C3): primary cols 1–8 (608px) · secondary cols 9–12 (288) · tertiary cols 13–16 (288) — mass 8:4:4, sibling doubling rule. Card padding 48px (lg) / 32px (sm); internal stack 16px; trio header sits at cols 1–6 (448px). Tablet: standard → 2×2 grid, span 4 each; featured → primary span 8 row 1, two span 4 row 2. Mobile: stacked span 4.

### 7.3 Split storytelling
Variant A: visual cols 1–7 (528px) · void col 8 · text cols 9–16 (608px, prose clamp 70ch). Variant B mirrored: text cols 1–8 · void col 9 · visual cols 10–16. Alternate A/B down the page (ABAB cadence). Text block: H3 header → 24px → body prose → 32px → link. Tablet: stacked, visual first, 32px gap; text span 8. Mobile: stacked, 24px gap.

### 7.4 Dashboard preview (synthetic data)
Intro row: heading cols 1–6 (448px) · "synthetic data — illustrative only" badge cols 14–16 (208px), `--h-type-meta`. Panel: cols 1–16 (1248px, data tier), min-height 480px, radius 16px, 1px hairline frame, internal mini-grid gutters 8px, cell padding 16px. Caption row: cols 1–4 (288px), meta type, +16px. Mobile: panel scrolls horizontally inside full region at min-width 640px with sticky first column; badge stays fixed above panel. **All dashboard-preview data is synthetic, labeled in-component, and never derived from real customer or telemetry data.**

### 7.5 Evidence / stat band (full-bleed)
Canonical 2/4/8 trio (C1): tertiary stat cols 1–2 (128px) · void col 3 · secondary stat cols 4–7 (288px) · void col 8 · primary stat cols 9–16 (608px). Type: primary `display` 72, secondary `h2` 40, tertiary `h3` 32 (mass corrected by whitespace per C4 — exact 2× type doubling is not available on the ladder). Label row under each stat: 16px, meta type. Band padding-block 96px desktop. Tablet: primary span 8 row 1; secondary pair span 4+4 row 2; tertiary row of two span-4. Mobile: stacked, primary first, 32px gaps.

### 7.6 Comparison table (data tier)
Table region cols 1–16 (1248px). Header row 48px, sticky; body rows 64px (spec sheets) / 48px (dense tables); cell padding 16px block / 24px inline; column boundaries on grid lines — 1px hairline dividers sit exactly on grid lines, never eye-indented. First column spans ≥ 3 cols; a 5-feature comparison uses ~cols 1–3 label + 4–16 split 3/3/3/3... remainder to whitespace (asymmetric trailing). Mobile (<768): horizontal scroll inside region, first column sticky, min row 56px, touch targets ≥ 44px.

### 7.7 CTA band
See §5.3. Full-bleed; headline cols 3–10 (608px); actions cols 11–14 (288px); vertical padding 96/80/64; secondary link +24px below primary pair if needed. Tablet: stacked centered, headline span 8, actions row span 8; mobile: full-width actions, 16px gaps.

### 7.8 Footer
See §5.4 map. Brand cols 1–5 · void 6 · groups 7–9/10–12/13–15 · void 16 · legal row with hairline on region top edge. Tablet: brand span 8 row 1; groups 2×2 at span 4; legal stacked. Mobile: all stacked span 4; groups 2×2 at span 2.

---

## 8. Responsive behavior

### 8.1 Column collapse rules (span mapping)

| Desktop span (16-col) | Tablet span (8-col) | Mobile span (4-col) |
|---|---|---|
| 16 (region/full) | 8 (region) | 4 (region) |
| 13 (feature 1008px) | 8 | 4 |
| 10 (768px) | 6 | 4 |
| 9 / 8 / 7 (7:9 splits) | 8 then stack | 4 (stacked) |
| 5 / 4 (cards, CTA) | 4 (2×2 grid) | 4 (stacked) |
| 3 / 2 (badges, meta) | 2 | 2 (never 1-col below 320px content) |

Rules: (a) collapse happens at the 768/1200 boundaries only — no intermediate breakpoints, no container queries for grid (container queries may be used for *components*, never for page grid). (b) 7:9 pairs stack (visual first) rather than collapsing to 4:4 — asymmetric composition must not become a false symmetry. (c) Stacked blocks separate by 32px tablet / 24px mobile (§8.2).

### 8.2 Spacing compression map

| Token | Mobile | Tablet | Desktop |
|---|---|---|---|
| Gutter | 16px | 24px | 32px |
| Outer margin | 20px | 40px | 96px |
| Component gap | 16px | 24px | 32px |
| Card padding | 16px (dense) / 24px | 24px | 32px (sm) / 48px (lg) |
| Stacked-block separation | 24px | 32px | 48px |
| Section padding-block | 32px | 48px | 64px |
| Emphasis padding-block | 64px | 80px | 96px |
| Hero min-height | 560px | 78vh (min 640px, est.) | 78vh capped 896px |

### 8.3 Type clamps
As §6 — six fluid steps scale 375→1440; four small steps fixed. No additional text shrinking on mobile beyond clamp minimums.

### 8.4 What must NEVER scale or shift
1. **1px hairlines and dividers** — always exactly 1px, always aligned to grid lines at every breakpoint; never 2px "to be visible", never indented by eye.
2. **2px focus rings** and their 2px offset — constant geometry.
3. **Radii** — from the token set {4, 8, 12, 16, 24, full}; never viewport-scaled.
4. **Icon boxes** — 16/20/24px fixed squares; icon *art* may vary inside, box never scales with viewport.
5. **Structural edges** — header/footer/divider x-positions sit exactly on grid lines (col 1 / col 16 region edges) at all breakpoints.
6. **Z-index values** — only from the token scale (§9); no situational numbers.
7. **Type floor** — nothing renders below 12px at any viewport.
8. **Touch targets** — ≥ 44×44px always (Apple HIG 44pt [12]; WCAG 2.2 SC 2.5.8 floor is 24×24 [11]; HARCH enforces the stricter Apple figure).
9. **`transform: scale()` on compositions** — banned outright (G4); the only sanctioned scaling mechanisms are the type clamps and grid reflow.

---

## 9. Tokens

Machine-readable emission (values identical across all three files — this is audited at CI):

- **`04_design-tokens.json`** — complete token graph: breakpoints, grid, spacing ladder + semantic + responsive maps, layout widths, composition ratios, type scale with clamps, radii, z-index, motion durations (reserved), rows/targets, QA overlay.
- **`04_tokens.css`** — the same values as CSS custom properties under `--h-*`, plus binding utilities: `.h-page`, `.h-grid`, `.h-container-*`, `.h-section`, `.h-type-*`, and QA overlay utilities.

Naming conventions: spacing `--h-space-{px}` · grid `--h-grid-{mobile|tablet|desktop}-{columns|gutter|outer}` · widths `--h-width-{prose|feature|data}` + `--h-layout-max` · breakpoints `--h-bp-{tier}-{min|max}` (reference only — CSS custom properties do not work inside media queries; media queries hardcode the px) · radii `--h-radius-{xs|sm|md|lg|xl|full}` · z `--h-z-{content|raised|sticky-local|sticky-header|dropdown|drawer|backdrop|modal|toast|tooltip|skip|qa}` · motion `--h-motion-instant: 150ms · --h-motion-fast: 250ms · --h-motion-base: 400ms · --h-motion-slow: 600ms` (values reserved for the later motion workstream; geometry consumes none) · type `--h-type-{display-xl|display|h1|h2|h3|h4|lead|body|small|meta}` + `--h-lh-*`, `--h-track-*`.

Excerpt (see files for the full set): `--h-space-32: 32px; --h-grid-desktop-gutter: 32px; --h-width-feature: 1008px; --h-radius-md: 12px; --h-z-modal: 70; --h-motion-fast: 250ms;`

---

## 10. Geometry QA checklist (per-page quality gate)

Run at canonical widths 320/375/430/768/1024/1199/1200/1439/1440/1920 with overlay on:

| # | Check | Pass condition |
|---|---|---|
| 1 | Overlay alignment | every structural edge within 1px of a grid line at all 10 widths |
| 2 | Spacing provenance | every computed margin/padding/gap resolves to a ladder token; 4/12px only intra-component (R2) |
| 3 | Inter-section rhythm | measured content-edge separation = 128/96/64px std (±0) between standard sections |
| 4 | Prose measure | 65–75ch on all running text; px guard ≤ 640px |
| 5 | 70% audit @1440 | primary compositions ≤ 1008px; whitespace ≥ 30% of viewport (G1) |
| 6 | 2/4/8 audit | sibling mass ratios within ±10% of 8:4:2 (trios) / 7:9 (pairs) |
| 7 | Scale-implementation ban | `rg "transform:\s*scale|zoom:" src/` returns zero composition hits (G4) |
| 8 | Divider fidelity | hairlines exactly 1px, on grid lines, unchanged across breakpoints (§8.4) |
| 9 | Type clamps | min at 375, max at ≥1440, monotonic between; nothing < 12px |
| 10 | Line-heights | every text node uses its `--h-lh-*` token |
| 11 | Z-index discipline | all z values from token scale; `rg "z-index:\s*\d+"` matches only token references |
| 12 | Radii | every corner ∈ {4, 8, 12, 16, 24, full} |
| 13 | Touch targets | ≥ 44×44px on all interactive elements; rows ≥ 48px (tables 48, spec 64; mobile 56 min) |
| 14 | Table geometry | sticky header; no clipped columns at 768; region width never exceeds 1248px |
| 15 | Breakpoint edges | 767↔768, 1199↔1200, 1439↔1440 transitions change only token-mapped values (no layout jumps) |
| 16 | Full-bleed discipline | 100vw elements only from the T2 allowlist; no text outside grid region |
| 17 | Synthetic-data labels | every dashboard preview carries the synthetic-data badge (§7.4) |
| 18 | Freeze audit @1920 | region still exactly 1248px centered; surplus = symmetric whitespace only |

A page ships only when all 18 pass. Checklist failures block merge regardless of visual approval.

---

## References

| # | Source (verified live at authoring) | Grounds |
|---|---|---|
| 1 | https://m2.material.io/design/layout/spacing.html | 4dp baseline grid; spacing-on-a-scale discipline |
| 2 | https://m2.material.io/design/layout/responsive-layout-grid.html | responsive column/gutter/margin model (4/8/12 cols) |
| 3 | https://getbootstrap.com/docs/5.3/layout/breakpoints/ | 768/1200 breakpoint boundaries; 24px gutters |
| 4 | https://getbootstrap.com/docs/5.3/layout/grid/ | 12-col grid implementation reference |
| 5 | https://www.w3.org/TR/css-grid-1/ | grid lines, `minmax(0,1fr)`, gap semantics |
| 6 | https://practicaltypography.com/line-length.html | line-length 45–90ch guidance (we tighten to 65–75ch) |
| 7 | https://developer.mozilla.org/en-US/docs/Web/CSS/clamp | `clamp()` semantics and support |
| 8 | https://css-tricks.com/simplified-fluid-typography/ | fluid type via clamp + interpolation |
| 9 | https://utopia.fyi/ | linear interpolation min→max viewport model |
| 10 | https://tailwindcss.com/docs/customizing-spacing | 4px-based spacing scale conventions |
| 11 | https://www.w3.org/TR/WCAG22/#target-size | WCAG 2.2 target-size minimums (24px floor) |
| 12 | https://developer.apple.com/design/human-interface-guidelines/ | 44pt touch-target minimum |

Estimates in this document: mobile column widths (fluid, ≈58–72px), tablet column ceiling (118.9px @1199), ch→px conversions (family-pending), tablet hero 78vh min (640px). All other values are exact by construction.

*End of 04_design-geometry-system.md — tokens continue in 04_design-tokens.json and 04_tokens.css.*
