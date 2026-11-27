# 05 — Design System v3: "Engineering Cinema"

> **Harch Security — spacious, cinematic, mathematical.**
> Research/design specification. This document is **spec-only**: it changes no
> application source. It defines the target design language for the public site
> (the operator platform keeps its deliberately dense production-tool style
> per `docs/08_DESIGN_SYSTEM.md`).
>
> Brand DNA is **fixed** (palette, fonts, emerald CTA, sky accent scope,
> crosshair signature, Tesla-style interactive section). v3 evolves everything
> else: layout architecture, geometry, type scale, motion choreography,
> composition rules, bilingual tolerance, performance budgets.

---

## Table of contents

1. [Design philosophy — engineering cinema](#1-design-philosophy)
2. [Geometric system](#2-geometric-system)
3. [Type system](#3-type-system)
4. [Color usage matrix](#4-color-usage-matrix)
5. [Motion & cinematography](#5-motion--cinematography)
6. [Component library spec](#6-component-library-spec)
7. [Composition rules](#7-composition-rules)
8. [Accessibility](#8-accessibility)
9. [Performance](#9-performance)
10. [Tailwind 4 mapping](#10-tailwind-4-mapping)
11. [Component inventory](#11-component-inventory)
12. [Delta audit vs current code + implementation order](#12-delta-audit)

---

## 1. Design philosophy

### 1.1 What "engineering cinema" means concretely

The site must feel like a **world-class technology company presenting precise
engineering through the grammar of film** — Tesla, Stripe, Apple keynote
restraint — not a cybersecurity vendor. Concretely, in each of the four
cinematic dimensions:

**Composition.** Every viewport is a *composed shot*: one subject per screen —
one statement, one diagram, one stage — with a wide frame around it. Heroes are
establishing shots (full-bleed dark canvas, one sentence, one action). The
page reads as a sequence of shots, not a stack of boxes. Negative space is a
first-class material: the frame around content is as deliberate as the content.

**Light.** Light is expressed by *scene cuts*, not by glow: full-screen
alternation between `neutral-950` and `white` sections is the lighting rig.
The sky accent behaves like a practical light on set — small, purposeful
(a label, a key stat, a thin bar) and never floods the scene. Shadows never
exceed `shadow-md`; there are no gradients, no blurred orbs, no bloom.

**Motion.** Motion is *camera movement*, not decoration: one-shot reveals
that decelerate like a dolly easing to rest (ease-out-expo), crossfades
between stage screens like cuts, and staggered entrances that read as a
single orchestrated move. Nothing moves unless it carries meaning; nothing
loops forever except functional status indicators.

**Restraint.** Two colors do all the work (neutral + one accent). One accent
per element. Mono type is reserved for data — hashes, keys, timestamps —
never decoration. Every number on the page is a multiple of 4 or 8. Every
alignment is intentional and verifiable against the grid. Mathematical
consistency **is** the aesthetic.

### 1.2 The "70% zoom feeling" (the founder directive)

The site must feel like a browser at ~70% zoom **achieved through layout
architecture, never actual zoom or browser hacks**. Techniques, all mandatory:

| # | Technique | Concrete rule |
|---|---|---|
| Z1 | Wide stage | Container ladder tops at **1600px** (wide canvas) vs the current 1152px (`max-w-6xl`) — a 39% wider stage |
| Z2 | One idea per viewport | A viewport never shows more than: label + title + one content row. Major heroes occupy ≥70vh at laptop |
| Z3 | Larger type at the same breakpoints | Every role is one step larger than v2 at the same breakpoint (§3) — e.g. H1 hits 60px at 1280, not 72px at 1024+ only |
| Z4 | Double industry margins | 96px page margins at laptop (typical SaaS: 32–48px); 256px effective at 1920 |
| Z5 | 1.5–2× vertical rhythm | Section padding 64/96/128 (heroes up to 96/192) vs current 80/128 |
| Z6 | Lower density | Max **4 cards visible per viewport**; never 6+ tiles per screen |
| Z7 | Big internal padding | Cards `p-8` (32px) minimum; internal gaps 24–32 |
| Z8 | Large-scale diagrams | Diagrams span the full 1600px canvas, ≥240px tall, generous labels |
| Z9 | Narrow measures inside wide frames | The *contrast* between a 1600px canvas and a 720px text measure **is** the zoom feeling — wide world, human reading line |
| Z10 | Breathing between zones | 96–128px separation between major modules inside a section |

### 1.3 What this system explicitly forbids

- **No hacker aesthetic**: no green code rain, no matrix characters, no random
  particles, no glowing padlocks, no skulls, no red "breach" drama.
- No decorative gradients of any kind; no glassmorphism; no blurred orbs or
  "aurora" backgrounds; no neon glows or text-shadows.
- No serif fonts, no sans other than Inter; no display fonts; no italics in
  UI chrome.
- No color outside the fixed palette (neutrals + emerald CTA + sky accent);
  red is reserved for platform destructive actions only, never marketing.
- No infinite decorative loops, no parallax, no scroll-jacking, no pinned
  sections, no marquee text, no autoplay carousels (the controlled 3-button
  stage is the only "slideshow" pattern allowed).
- No text rotated or scaled in reveals; no 3D spinning objects.
- No second accent family, no "one more color for emphasis" decisions.
- No unbalanced grids: odd content counts are redesigned (§7), never squeezed.
- No dense 12-column marketing grids at <1280px; no card wall pages —
  full-width modules, split compositions and editorial sections are required
  rhythm-breakers.
- The crosshair grid is the **only** texture. Scanlines, circuit traces and
  hexagon patterns belong to other subsidiaries and are banned here.

---

## 2. Geometric system

### 2.1 Breakpoints (design targets)

| Name | Viewport | Tailwind | Grid | Page margin (each side) | Gutter | Content width | Avg column |
|---|---|---|---|---|---|---|---|
| Mobile | 375 | base | **4 cols** | 24 (`px-6`) | 16 (`gap-4`) | 327 | ≈69.75 |
| Tablet | 768 | `md` | **8 cols** | 48 (`px-12`) | 24 (`gap-6`) | 672 | 63 |
| Laptop | 1280 | `xl` | **16 cols** | 96 (`px-24`) | 24 (`gap-6`) | 1088 | 45.5 |
| Desktop | 1600 | `dk` (custom) | **16 cols** | 96 in-canvas (+0 auto, wide) or 160 auto (standard) | 32 (`gap-8`) | 1408 (wide) | 58 |
| Wide | 1920 | `wide` (custom) | **16 cols** | 96 in-canvas + 160 auto (wide canvas 1600) | 32 | 1408 (wide) | 58 |

- `lg` (1024) exists in Tailwind and is treated as **large tablet**: 8-col
  grid, standard container, type may already adopt laptop sizes' first step.
- Column widths may be fractional — CSS `1fr` absorbs it; the *ladder* (4/8/16
  columns, 16/24/32 gutters, 24/48/96 margins) is the invariant.
- The 16-col grid is only engaged ≥1280 (`xl`). Below that, layouts use the
  8-col (tablet) and 4-col (mobile) grids; components stack by the same rules.

### 2.2 Container ladder

| Token | Max width | Tailwind | Used for |
|---|---|---|---|
| `container-wide` | **1600px** | `max-w-[1600px]` (`--container-wide`) | Heroes, stat bands, Tesla stage, full-bleed modules, architecture diagrams |
| `container-standard` | **1280px** | `max-w-[1280px]` | Section bodies: card grids, splits, editorial sections |
| `container-editorial` | **720px** | `max-w-[720px]` | Reading text: paragraphs, FAQ answers, long-form |
| `container-lede` | **760px** | `max-w-[760px]` | Hero intros and section ledes (one step wider) |
| Diagram canvas | up to **1600px** | `max-w-[1600px]` + internal `px-12` label padding | Large-scale diagrams |

Shared horizontal padding on **every** container, all breakpoints:
`px-6 md:px-12 xl:px-24` (24 / 48 / 96 — the margin ladder).

**The 70% zoom container rule:** a wide canvas (1600) carrying a narrow
measure (720/760) is the signature composition. Never widen text measures to
"fill" a wide canvas (§3 measure rules).

### 2.3 Spacing scale (all multiples of 4; vertical rhythm multiples of 8)

| Step | px | Tailwind | Usage |
|---|---|---|---|
| 1 | 4 | `p-1`, `gap-1` | Micro: icon↔dot gaps, chip internals |
| 2 | 8 | `p-2`, `gap-2` | Inline gaps: label↔dot, button icon gap |
| 3 | 12 | `p-3`, `gap-3` | Dense list rhythm (`space-y-3`), card internal small stacks |
| 4 | 16 | `p-4`, `gap-4`, `mb-4` | Default inline gap; section label → title |
| 6 | 24 | `p-6`, `gap-6` | Card grids mobile/tablet (`gap-6`); title → body inside cards; CTA row gap |
| 8 | 32 | `p-8`, `gap-8` | Card padding (`p-8`, mandatory); card grids ≥ laptop; group → group |
| 12 | 48 | `p-12` | Sub-block separation; split-hero gap (md) |
| 16 | 64 | `p-16`, `mt-16` | Section header block → content (≥ laptop); split-hero gap (lg) |
| 24 | 96 | `p-24` | Module → module inside sections; dense-section padding (lg) |
| 32 | 128 | `p-32` | Standard section padding (lg); hero padding (md) |
| 40 | 160 | `p-40` | Hero padding (dk); major module separation |
| 48 | 192 | `p-48` | Cinematic hero padding (wide) |

**Rules:**
- No spacing value outside the ladder (`p-5`, `gap-7`, `mt-9` are errors —
  audit in code review). The only sanctioned exceptions: `py-1.5`-scale micro
  padding inside chips is replaced by height tokens (§6), and border widths.
- Vertical rhythm is **8px baseline**: component heights are multiples of 8
  (32/40/48/56/64); line-heights are multiples of 4 (§3); two consecutive
  vertical spaces must either be equal or differ by ≥2 ladder steps (16→32 ok,
  16→24 must be justified as an intentional "tight" rhythm).
- Micro 4 and 8 gaps are for *within-element* spacing only; *between-element*
  spacing starts at 16.

### 2.4 Section rhythm (vertical breathing)

| Section type | Mobile | Tablet | Laptop+ | Notes |
|---|---|---|---|---|
| Cinematic hero (statement / full-bleed) | 96 (`py-24`) | 128 (`py-32`) | 160 → 192 at wide (`py-40` → `py-48`) | Dark, full-bleed, ≥70vh at laptop |
| Split hero | 80 (`py-20`) | 96 (`py-24`) | 128 (`py-32`) | 7:9 split at `xl` |
| Standard section | 64 (`py-16`) | 96 (`py-24`) | 128 (`py-32`) | Default for content sections |
| Dense section (stat band, CTA band) | 48 (`py-12`) | 64 (`py-16`) | 96 (`py-24`) | Full-width modules |
| Section header → content | 48 (`mt-12`) | 48 | 64 (`mt-16`) | Label+title block to first module |

### 2.5 Baseline grid

8px baseline. All block-level vertical positions land on multiples of 8
(x = 0 mod 8 for section starts, module tops, card tops). Cards `p-8` (32) +
18px title with 28px line-height + 24px gap to 14px/20px body = internal stack
also lands on the baseline. Icon boxes are 32 or 64; icons themselves 16/24.

### 2.6 Radius scale

| Token | px | Tailwind | Used on |
|---|---|---|---|
| Sharp | 0 | (none) | **Buttons** — the engineering signature: sharp actions, soft containers |
| Micro | 4 | `rounded-sm` | Inline code chips, table cell highlights, mono hash chips |
| Nested | 8 | `rounded-lg` | Panels nested *inside* cards; stage list rows; inputs |
| Card | 16 | `rounded-2xl` | **Cards, stage screens, media frames, tiles** (mandatory brand) |
| Module | 24 | `rounded-3xl` | Oversized feature panels ≥ laptop only |
| Full | 9999 | `rounded-full` | Badges, pills, chips, dots, status chips |

### 2.7 Border weights

| Weight | Tailwind | Used on |
|---|---|---|
| Hairline 1px | `border` + `border-neutral-200` (light) / `border-neutral-800` (dark) | Cards, dividers, nav bottom, panel separators |
| Hairline 1px (deep) | `border-neutral-900` on dark | Inner footer divider (subtle, current pattern preserved) |
| Focus 2px | `outline-2 outline-offset-2` | Focus rings only (§8) |
| Accent bar 2–4px | `h-0.5 w-8` / `h-1 w-8` in `bg-sky-500` | Thin accent bars under labels/sections |
| Emphasis 1px @ 30–40% | `border-white/30`, `border-sky-500/40`, `border-emerald-500/40` | Dark secondary buttons, status chips |

Borders are always 1px except focus (2px) — no 2px decorative borders.

---

## 3. Type system

### 3.1 Inter scale — 13 modular steps, 12 → 120px

All line-heights are multiples of 4; all sizes map to tokens (§10). The scale
is deliberately "one step larger at the same breakpoint" vs v2 (Z3).

| Role | px | Line-height | Tailwind token | Letter-spacing | Weight |
|---|---|---|---|---|---|
| Micro label / mono key | 12 | 16 | `text-label` | `tracking-[0.2em]` if uppercase | 600 |
| Caption / small body | 14 | 20 | `text-caption` | 0 | 400/500 |
| Body | 16 | 24 | `text-body` | 0 | 400 |
| Emphasized body | 18 | 28 | `text-body-lg` | 0 | 400/500 |
| Lede / intro | 21 | 32 | `text-lede` | 0 | 400 |
| Subtitle / card feature title | 24 | 32 | `text-subtitle` | `-0.01em` (`tracking-tight` light) | 600/700 |
| H3 | 30 | 40 | `text-h3` | `-0.01em` | 700 |
| H2 / section title | 36 | 44 | `text-h2` | `-0.025em` (`tracking-tight`) | 700 |
| H1 | 48 | 52 | `text-h1` | `-0.025em` | 700 |
| Display | 60 | 64 | `text-display` | `-0.025em` | 700 |
| Display large | 72 | 76 | `text-display-lg` | `-0.025em` | 700 |
| Mega | 96 | 100 | `text-mega` | `-0.025em` | 700 |
| Statement | 120 | 120 | `text-statement` | `-0.025em` | 700 |

### 3.2 Responsive role map ("larger type at same breakpoints")

| Role | 375 | 768 | 1280 | 1600 | 1920 |
|---|---|---|---|---|---|
| H1 (hero) | 36 | 48 | 60 | 72 | 96 (cinematic only) |
| H2 (section title) | 24 | 30 | 36 | 36 (48 for major) | 48 major |
| H3 | 18 | 21 | 21–24 | 24 | 24 |
| Lede | 18 | 21 | 21 | 21 | 21 |
| Body | 16 | 16 | 16 | 16 | 16 |
| Caption | 14 | 14 | 14 | 14 | 14 |
| Label | 12 | 12 | 12 | 12 | 12 |

Utilities: H1 = `text-h2 md:text-h1 xl:text-display dk:text-display-lg`
(+ `wide:text-mega` only in the full-bleed cinematic hero). H2 =
`text-subtitle md:text-h3 xl:text-h2` (+ `dk:text-h1` for major sections).

### 3.3 Letter-spacing rules

- **Display type (≥36px):** `tracking-tight` (−0.025em) — always.
- **Titles 24–30px:** −0.01em (`tracking-tight` reads fine).
- **Body/caption:** 0 — never tracked body text.
- **Uppercase labels (section labels, nav, buttons):**
  `tracking-[0.2em]` (the brand constant, preserved from v2).
- **Mono data (keys, hashes, timestamps):** `tracking-[0.05em]` wide;
  micro-mono keys may use `tracking-[0.1em]` (widest) at 12px only.
- Never tighten uppercase text; never track lowercase display.

### 3.4 Space Mono usage rules

Space Mono is the **data voice** — it appears only where the content is
machine-generated or machine-read: hashes and evidence IDs, stat keys
(`PHASE`, `CLIENT`, `MISSION`), timestamps, terminal chrome
(`harch://platform`), coordinates in diagrams, status chips, footer
system line. Never for headings, body, nav labels, or buttons. Sizes: 12
primary; 10px is retired in v3 (bilingual + AA, see §12). Weight 400 normal,
700 for emphasis. Mono never italic, never letter-spaced beyond 0.1em.

### 3.5 EN/FR bilingual tolerance rules (mandatory, day one)

French runs ~20% longer; French has accented caps and different quote marks.
Components must tolerate both without layout breakage:

1. **No fixed-width text containers.** Text modules use `max-w-*` measures
   only (never `w-[Npx]` on anything containing copy). Chips and buttons use
   `min-w-0` + intrinsic width, never fixed widths.
2. **Buttons:** no `whitespace-nowrap` on CTA labels longer than 3 EN words;
   height = `min-h` not `h` so a FR 2-line label grows the button instead of
   clipping. Label budget: EN ≤ 3 words, FR ≤ 5 words.
3. **Uppercase:** `uppercase` is permitted only on strings ≤ 3 words. Never
   apply `uppercase` to French sentences; on French labels with accented caps
   (É, À, Ç) prefer sentence case or keep uppercase but reduce tracking to
   `tracking-[0.15em]` when the label exceeds 2 words. Never combine
   `uppercase` + `tracking-[0.2em]` + accented FR caps in one long string.
4. **Measures:** editorial measure stays 720px for both languages — do not
   widen for FR; the measure absorbs 20% growth via more lines, not wider
   lines. Test rule: a container is valid only if it renders the FR string
   at 1.25× EN length without horizontal overflow or text collision.
5. **Nav/language:** nav gap grows `gap-6 lg:gap-8`; language labels are
   always ISO codes (`EN`, `FR` — mono, 12px, never translated).
6. **Quotes/punctuation:** FR uses « » with narrow no-break spaces; keep
   them outside `font-mono` spans. FR numerals/dates use narrow no-break
   spaces — mono digit slots must use `tabular` figures (Space Mono is
   monospaced by definition ✓).
7. **Test gate:** every page ships with FR copy mocked at 1.25× length
   before layout sign-off.

---

## 4. Color usage matrix

Verified WCAG 2.1 contrast (computed against exact Tailwind palette hexes;
ratios below are measured, not estimated).

### 4.1 Dark sections (bg `neutral-950` #0a0a0a)

| Element | Class | Ratio | Verdict |
|---|---|---|---|
| H1/H2/H3, stat values | `text-white` | **19.80:1** | ✅ AAA |
| Body, card copy, secondary | `text-neutral-400` | **7.85:1** | ✅ AA |
| Emphasized soft text | `text-neutral-300` | **13.36:1** | ✅ AAA |
| Mono micro keys — decorative only | `text-neutral-500` | **4.18:1** | ⚠ AA-large only — never informative body (§12 audit) |
| Section label | `text-sky-500` | **7.14:1** | ✅ AA |
| Key stat / mono hash / accent value | `text-sky-400` | **9.24:1** | ✅ AA |
| "Implemented" status chip text | `text-emerald-400` | **10.30:1** | ✅ AA |
| Card surface | `bg-neutral-900` + `text-neutral-400` | **7.11:1** | ✅ AA |
| Card surface headings | `bg-neutral-900` + `text-white` | **17.93:1** | ✅ AAA |
| Card surface label | `bg-neutral-900` + `text-sky-400` | **8.37:1** | ✅ AA |
| Hairline borders | `border-neutral-800` / `border-neutral-900` | structural | n/a (decorative) |

### 4.2 Light sections (bg `white`; `neutral-50` where noted)

| Element | Class | Ratio | Verdict |
|---|---|---|---|
| Headings | `text-neutral-950` | **19.80:1** | ✅ AAA |
| Body | `text-neutral-600` | **7.81:1** | ✅ AA |
| Captions/secondary | `text-neutral-500` | **4.74:1** (4.54 on `neutral-50`) | ✅ AA |
| ~~Body~~ `text-neutral-400` on white | — | 2.52:1 | ❌ **banned** |
| Section label | `text-sky-700` | **5.93:1** | ✅ AA (see accent ladder) |
| Icons (non-text, need 3:1) | `text-sky-600` | **4.10:1** | ✅ non-text AA |
| "Implemented" status chip text | `text-emerald-700` | **5.48:1** | ✅ AA |
| Hairline borders | `border-neutral-200` | structural | n/a |

### 4.3 Accent shade ladder (the one AA-driven refinement of the DNA)

The DNA fixes **sky as the Security accent** and fixes *where* it may appear
(labels, key stats, icons, hovers, thin bars — never backgrounds, borders of
general elements, body text or CTAs). It does not fix the shade — so the
shade adapts to pass AA while staying in-family:

| Context | Sky token | Ratio | Use |
|---|---|---|---|
| Text on dark | `sky-500` | 7.14 (n950) | Section labels, key stats — default |
| Text on light | `sky-700` (#0369a1) | 5.93 (white) | Section labels on white/n50 |
| Icons/graphics on light | `sky-600` | 4.10 (white) | ≥3:1 non-text ✓ |
| Non-text accents (bars, dots) | `sky-500` | — | Any bg (decorative reinforcement, never sole indicator) |
| Hover reinforcement on dark stage | `sky-400` | 9.24 | Stage active state |

**Emerald is never text on light backgrounds** (1.92–2.54:1). On dark,
emerald-400/500 text is legal (10.30/7.80) but reserved for status semantics.

### 4.4 The brand CTA — documented exception

`bg-emerald-500 text-white` measures **2.54:1** (hover `emerald-400`:
1.92:1) — below AA 4.5:1 and large-text 3:1. The founder DNA fixes this
pairing, so it is retained as a **documented brand exception** with
compensating controls (WCAG allows equivalent facilitation in practice; we
still log it):

- CTA labels are always ≥14px `font-semibold` `uppercase` — weight and form
  carry meaning beyond hue.
- The emerald CTA is never the *sole* carrier of its destination — a secondary
  CTA or an in-content link to the same destination always coexists nearby.
- 48px minimum target, 2px high-contrast focus ring (§8), no reliance on color
  alone for state.
- Recorded as a known AA exception in the a11y statement; if the founder ever
  relaxes the DNA, `emerald-700` + white = 5.48:1 is the drop-in AA fix.
- Emerald-500/600 as *text on dark* (7.80/5.25) is fine and used in mono
  status lines.

### 4.5 State colors

| State | Light | Dark |
|---|---|---|
| Link/button hover | `hover:bg-neutral-100`, text → `neutral-950` | `hover:bg-white/10`, text → `white` |
| Active nav item | `text-neutral-950` + 2px `bg-sky-500` underline bar (reinforcement, not sole cue) | `text-white` + same bar |
| Focus-visible | `outline-2 outline-offset-2 outline-neutral-950` (19.80 vs white ✓) | `outline-2 outline-offset-2 outline-sky-400` (9.24 vs n950 ✓) |
| Pressed (active) | `active:bg-neutral-200` / CTA `active:bg-emerald-600` | `active:bg-white/20` / CTA `active:bg-emerald-600` |
| Disabled | `bg-neutral-200 text-neutral-400` (2.52 — disabled is exempt from AA) | `bg-neutral-800 text-neutral-600` |
| Stage button active | `border-sky-500 bg-sky-500/10 text-sky-700` (light) | `border-sky-500 bg-sky-500/10 text-sky-400` |
| Status: Implemented | `text-emerald-700` | `text-emerald-400` |
| Status: In development | `text-sky-700` | `text-sky-400` |
| Status: Long-term objective | `text-neutral-500` + `border-dashed` | `text-neutral-400` + `border-dashed` |

All focus rings pass 2.4.11/2.4.13 focus-appearance (3:1 vs adjacent).

---

## 5. Motion & cinematography

### 5.1 Motion tokens

| Token | Value | Tailwind / CSS |
|---|---|---|
| `duration-micro` | **150ms** | `duration-150` — hovers, focus, color feedback |
| `duration-component` | **250ms** | `duration-[250ms]` — stage crossfade, menu, accordion |
| `duration-reveal` | **500ms** | `duration-500` — section reveals |
| `duration-cinematic` | **750ms** | `duration-[750ms]` — hero entrance, diagram draw |
| `ease-standard` | `cubic-bezier(0.2, 0, 0, 1)` | `ease-standard` — hovers/buttons (fast start, soft land) |
| `ease-enter` | `cubic-bezier(0.16, 1, 0.3, 1)` | `ease-enter` — reveals (expo decel: the "dolly stops") |
| `ease-stage` | `cubic-bezier(0.65, 0, 0.35, 1)` | `ease-stage` — stage crossfades (in-out) |
| `ease-exit` | `cubic-bezier(0.4, 0, 1, 1)` | `ease-exit` — dismissals (rare) |
| `stagger-tight` | **60ms** | groups of ≤4 |
| `stagger-standard` | **90ms** | groups of ≤8 |
| `stagger-sparse` | **120ms** | cinematic rows (hero stats, timeline phases) |

Hard limits: any stagger sequence ≤ 480ms total; any single animation ≤ 750ms;
no infinite decorative loops (functional status pulse exempt, ≤2.5s period,
gated on reduced-motion). `transition-all` is banned (brand rule): only
`transition-colors`, `transition-opacity`, `transition-transform`.

### 5.2 Scroll choreography

- **Section-level reveals only.** One IntersectionObserver per section; the
  whole section's content appears as one orchestrated shot (title first at
  `stagger-standard` if sub-blocks exist). Element-level animation is allowed
  **only inside interactive modules** (stage panels, timeline, mega-menu).
- **The reveal primitive** (the only one): opacity 0→1 + `translateY(16px)`→0
  (exactly 16px = 2 baseline units), 500ms `ease-enter`, threshold 0.15,
  once-only. Never rotate text, never scale text, never clip-path wipe text.
- No parallax, no scroll-driven transforms, no scroll-hijack, no pinned
  sections, no progress-of-scroll indicators except the stage progress bar.
- Diagrams may draw once (stroke-dashoffset draw-in, 750ms) — the crosshair
  grid may draw in heroes as the single cinematic gesture of the page.
- Above-the-fold content (hero) never animates its entrance on load — the
  first shot is already lit; only below-fold sections reveal on scroll.

### 5.3 Interactive module transitions

- **Tesla stage screen switch:** outgoing content fades 150ms
  `ease-exit`, incoming fades + rises 8px in 250ms `ease-stage`; the 3
  buttons switch state at 150ms; the 2px progress bar width transitions
  250ms `ease-stage`. No slide/carousel motion — a cut, not a wipe.
- **Mega-menu:** panel fades + rises 8px, 250ms `ease-enter`; hover-intent
  delay 120ms; Esc/outside-click closes with 150ms `ease-exit`.
- **Accordion:** `grid-template-rows: 0fr → 1fr` technique, 250ms
  `ease-standard` (the one sanctioned height animation; user-triggered, not
  scroll-triggered). Chevron rotates 180° (icons may rotate; text never).
- **Language switcher / dropdowns:** 150ms fade, no translate (menus are
  attached to triggers; movement would read as drift).

### 5.4 Video usage rules

- Poster-first: every video ships a designed poster frame (a real frame of
  the narrative, never a black rectangle); the poster alone must communicate
  the idea (video is an enhancement, never the carrier).
- `muted`, `loop`, `playsinline`, `preload="none"`; playback starts only
  after IntersectionObserver confirmation (lazy), paused when out of view.
- **Never autoplay with sound. Sound requires an explicit control.**
- Budgets: ≤ 8s loop, ≤ 2MB (H.264 + WebM fallback), 1600px max width.
- **No decorative video.** Every video must carry information the poster
  cannot (e.g., pipeline flow sequence). If the motion adds nothing, it is a
  static image.
- Reduced-motion: video is never started; the poster image stands alone.

### 5.5 Reduced-motion policy (mandatory)

All animation — reveals, staggers, crossfades, the stage switch (content swaps
instantly), diagram draws, logo breathe, video autoplay — is gated on
`prefers-reduced-motion: reduce`:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

Plus JS gating: the reveal observer checks
`window.matchMedia('(prefers-reduced-motion: reduce)')` and renders sections
in final state without transitions. Static alternatives (poster image) are
first-class, not fallback scraps.

---

## 6. Component library spec

Conventions for every component: heights are multiples of 8; internal spacing
from the ladder (§2.3); focus rings per §4.5; states = default / hover / focus /
active / disabled; `transition-colors` 150ms unless noted. All classes are
Tailwind; `dark` denotes placement in a `bg-neutral-950` section.

### 6.1 Primary button (brand CTA)

- Classes: `inline-flex min-h-12 items-center justify-center gap-2 bg-emerald-500 px-8 text-sm font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400 active:bg-emerald-600`
- Sizes: default `min-h-12 px-8` (48/32); large `min-h-14 px-10 text-base` (56/40) for hero pairs; icon 16px, `ArrowRight`.
- Radius **0** (sharp — engineering signature). Label ≤3 EN words / ≤5 FR.
- Focus: `focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-white` on dark, `outline-neutral-950` on light.
- Disabled: `bg-neutral-200 text-neutral-400` (light) / `bg-neutral-800 text-neutral-600` (dark), `cursor-not-allowed`.
- Documented AA exception §4.4.

### 6.2 Secondary button

- Light: `inline-flex min-h-12 items-center gap-2 border border-neutral-300 px-8 text-sm font-semibold uppercase tracking-wider text-neutral-950 transition-colors hover:bg-neutral-100 active:bg-neutral-200`
- Dark: `border-white/30 text-white hover:bg-white/10 active:bg-white/20`
- Same sizes/heights/focus as primary; radius 0.

### 6.3 Section label + title block

- Label: `mb-4 text-label font-semibold uppercase tracking-[0.2em] text-sky-700` (light) / `text-sky-500` (dark).
- Optional thin accent bar: `mt-4 h-0.5 w-8 bg-sky-500` under the title when the section opens a major act.
- Title: `text-subtitle md:text-h3 xl:text-h2 font-bold tracking-tight` + `text-neutral-950`/`text-white`; major sections `dk:text-h1`.
- Lede: `mt-4 max-w-[760px] text-body-lg leading-relaxed text-neutral-600`/`text-neutral-400`.
- Block → content: `mt-12 xl:mt-16`. Optional `flex items-end justify-between` title row (title left, mono index right: `font-mono text-label uppercase tracking-widest text-neutral-400`).

### 6.4 Hero patterns (3 variants)

**A. Statement hero** — the establishing shot. Section: `bg-neutral-950 py-24 md:py-32 dk:py-40 wide:py-48` + `CrosshairGrid` absolute right half, `opacity-60`, `aria-hidden`. Canvas `container-wide`. Stack: badge → `mt-8` H1 `text-h2 md:text-h1 xl:text-display dk:text-display-lg` `max-w-[1200px]` → `mt-8` lede `max-w-[760px] text-body-lg md:text-lede` → `mt-10` CTA row `flex flex-col gap-4 sm:flex-row` → `mt-12`/`md:mt-16` stat strip (§6.5) above `border-t border-neutral-800 pt-8`.

**B. Split hero with diagram.** Same padding. `xl:grid xl:grid-cols-[7fr_9fr] xl:gap-16`: text zone (7) = badge/H1(`max-w-[720px]`)/lede/CTAs; diagram zone (9) = large-scale SVG (≥640px tall at laptop) or the crosshair grid at full opacity with a mono coordinate legend. Mobile/tablet: text, then diagram `mt-12`.

**C. Full-bleed cinematic hero.** `container-wide` only; content = one statement at `text-h1 xl:text-mega` `max-w-[1280px]`, one `text-lede` line, one CTA; the crosshair grid spans the full section; below the fold of the hero, a single full-width media band (1600×900 image or compliant video) `mt-16`; stat band optional below. 1920: H1 may reach `text-statement` for one-word statements only.

### 6.5 Stat band

`py-12 md:py-16` full-width, `container-wide`. Grid: `grid grid-cols-2 md:grid-cols-4 gap-6 xl:gap-8`. Key: `font-mono text-label uppercase tracking-[0.1em] text-neutral-500` (dark: `text-neutral-500` decorative only — informative keys use `text-neutral-400`). Value: `mt-2 text-subtitle xl:text-h3 font-bold text-neutral-950`/`text-white`; the **one** key stat per band may be `text-sky-700`/`text-sky-500` (never the whole band). Top hairline `border-t border-neutral-200`/`border-neutral-800` + `pt-8` when opening a section.

### 6.6 Capability card

Light: `rounded-2xl border border-neutral-200 bg-white p-8 transition-colors hover:border-neutral-300` (v3 replaces `hover:shadow-md` with a border-color shift — §9.4). Dark: `rounded-2xl border border-neutral-800 bg-neutral-900 p-8 transition-colors hover:bg-neutral-800/70`. Stack: icon `h-6 w-6 text-sky-600`/`text-sky-500` + `mb-6`; title `text-body-lg xl:text-subtitle font-bold` + `text-neutral-950`/`text-white`; body `mt-3 text-caption xl:text-body leading-relaxed text-neutral-600`/`text-neutral-400`; optional status chip `mt-6`. Grid placement per §7.

### 6.7 Industry card

For the 6 industries. Light-card base + `flex flex-col`: top row = icon 24 sky + mono index `font-mono text-label text-neutral-400` (`01`…`06`, right); title `text-subtitle font-bold mt-6`; body `mt-3 text-caption xl:text-body text-neutral-600 flex-1`; footer link `mt-6 inline-flex items-center gap-2 text-caption font-semibold text-neutral-950 hover:text-sky-700` + ArrowRight 16. Grid: `md:grid-cols-2 xl:grid-cols-3` (2 rows × 3 — §7).

### 6.8 Audience entry tile

Entry tiles for the 2–3 audience archetypes. `min-h-40 rounded-2xl border border-neutral-200 bg-white p-8` (or dark twin). Stack: mono role label `font-mono text-label uppercase tracking-widest text-sky-700/500`; headline `mt-4 text-subtitle font-bold`; body `mt-3 text-caption text-neutral-600`; CTA link `mt-6`. Layout: 2 tiles = `md:grid-cols-2 gap-8`; 3 tiles = asymmetric 1 wide + 2 (§7.4).

### 6.9 Mega-menu panel

Trigger row in nav (≥`xl`): nav item with chevron-down 16. Panel: full-width `border-b border-neutral-200 bg-white/95 backdrop-blur`, top offset under the 64px header, inner `container-wide px-6 md:px-12 xl:px-24 py-12`, `xl:grid xl:grid-cols-16 xl:gap-8`: link groups occupy cols 1–12 (3 groups × 4 cols: group = label `font-mono text-label uppercase tracking-widest text-neutral-400` + links `text-body text-neutral-600 hover:text-neutral-950`, `space-y-4`); cols 13–16 = promo tile (`rounded-2xl border border-neutral-200 bg-neutral-50 p-8`: label + one-line pitch + secondary CTA). Open/close per §5.3; focus trap + Esc + outside click; hover-intent 120ms; the panel is dark-inverted (`bg-neutral-950`) when the header sits on a dark section.

### 6.10 Language switcher

In nav, right cluster before CTA: button `inline-flex h-10 items-center gap-2 px-4 text-caption font-medium text-neutral-500 hover:text-neutral-950` (dark: `text-neutral-400 hover:text-white`) = globe 16 + `font-mono text-label uppercase` current code (`EN`). Dropdown (150ms fade): two items `font-mono text-label uppercase tracking-widest`, active = `text-sky-700`/`text-sky-400` + dot; ARIA `menu`/`menuitem` pattern, arrow-key nav, Esc closes; selection persists (`hreflang` links). Codes are never translated (§3.5).

### 6.11 Evidence / mission timeline

**Vertical (default, methodology/evidence pages):** left rail `absolute w-px bg-neutral-200`/`bg-neutral-800`; entries `relative pl-8 space-y-8`, node dot `w-2 h-2 rounded-full bg-sky-500` (done) / `border border-neutral-400 bg-transparent` (pending) at `left-0 top-2`; entry stack: mono timestamp `font-mono text-label uppercase tracking-widest text-sky-700/500` → title `mt-1 text-body-lg font-bold` → body `mt-2 text-caption text-neutral-600` → optional hash chip `mt-3 inline-flex rounded-sm border border-neutral-200 px-2 py-1 font-mono text-label tracking-wide text-neutral-500` (dark: `border-neutral-800 text-neutral-400`). Phase gaps `mt-12`; single entries `space-y-8` (8×ladder). **Horizontal (≥xl, 3–5 milestones):** `xl:grid xl:grid-cols-3 gap-8` with a connecting `h-px bg-neutral-200` line through the dots.

### 6.12 Tesla-style interactive stage (mandatory on key pages)

The `PipelineDemo` pattern, v3 geometry: wrapper `mt-12 xl:mt-16`; screen
`rounded-2xl border border-neutral-800 bg-neutral-950 overflow-hidden`
with `lg:min-h-[560px]` (aspect-video optional at wide); header bar `flex items-center justify-between border-b border-neutral-800 px-6 py-4` with `font-mono text-label uppercase tracking-widest text-neutral-500` chrome string + status dot pair (`h-1.5 w-1.5 rounded-full` emerald + mono label `text-emerald-500`); body `p-6 md:p-8 lg:p-12` containing title `text-subtitle xl:text-h3 font-bold text-white`, then the 2×2 line grid `grid gap-3 md:grid-cols-2 xl:gap-4` (rows = `rounded-lg border border-neutral-800 bg-neutral-900 px-4 py-3`: mono key `text-sky-400` + value `text-neutral-300`), then note `mt-6 max-w-[720px] text-caption text-neutral-400`. Buttons: `mt-6 flex flex-wrap gap-4`; each `min-h-12 px-6 text-caption font-semibold uppercase tracking-wider` — active: `border border-sky-500 bg-sky-500/10 text-sky-400`; inactive: `border border-neutral-800 text-neutral-400 hover:border-neutral-600 hover:text-neutral-200`. Progress: `mt-6 h-0.5 bg-neutral-800` with inner `h-full bg-sky-500 transition-[width] duration-[250ms] ease-stage` at `w-1/3|2/3|3/3`. Transitions per §5.3. ARIA: `role="tablist"` on buttons, `role="tab"` + `aria-selected`, panels `role="tabpanel"` + `aria-labelledby`, container `aria-live="polite"`; arrow-key roving focus (§8.2). Exactly 3 stages (DNA: 3 buttons, one screen).

### 6.13 Accordion FAQ

Editorial measure: wrapper `mx-auto max-w-[720px]`. Item: `border-b border-neutral-200` (dark `neutral-800`). Question button: `flex min-h-12 w-full items-center justify-between gap-4 py-6 text-left text-body font-semibold text-neutral-950`/`text-white`; chevron `h-5 w-5 text-neutral-500 transition-transform duration-[250ms] rotate-180` when open. Panel: `grid grid-rows-[0fr] → [1fr] transition-[grid-template-rows] duration-[250ms]`; answer `overflow-hidden pb-6 text-caption xl:text-body leading-relaxed text-neutral-600`/`text-neutral-400`. ARIA: button `aria-expanded` + `aria-controls`, panel `role="region"` + `aria-labelledby`; single-open at a time optional.

### 6.14 CTA band

`bg-neutral-950 py-12 md:py-16 xl:py-24`, `container-standard` centered text: optional label; H2 `mx-auto max-w-[720px] text-h3 xl:text-h2 font-bold tracking-tight text-white`; `mt-8` CTA row `flex flex-col items-center gap-4 sm:flex-row` (primary + secondary dark); footnote `mt-8 text-label text-neutral-500` (decorative) or `text-neutral-400` (informative). Variant light for closing bands before the footer cut.

### 6.15 Footer sitemap

Dark `bg-neutral-950 border-t border-neutral-800`. Top zone `container-wide py-12 md:py-16 xl:py-24` in `xl:grid xl:grid-cols-16 xl:gap-8`: brand block cols 1–6 = logo row + `mt-4 max-w-sm text-caption leading-relaxed text-neutral-400` + `mt-6 font-mono text-label tracking-wide text-neutral-500` address line; link groups cols 8–16: 4 groups (each 4 links, 16 total — balanced §7): header `font-mono text-label uppercase tracking-widest text-neutral-500`, links `text-caption text-neutral-400 hover:text-white` in `space-y-4`. FR: group headers may exceed one line — allowed, `space-y-3` internal. Bottom bar `border-t border-neutral-900`: `py-6 flex flex-col gap-4 md:flex-row md:items-center md:justify-between text-label text-neutral-500` (legal, informative lines use `text-neutral-400` per audit §12) + mono `font-mono` system chip.

### 6.16 Badge / chip

`inline-flex h-8 items-center gap-2 rounded-full border px-4 text-label font-medium uppercase tracking-[0.15em]`. Light: `border-neutral-200 bg-white text-neutral-700`; dark: `border-neutral-800 bg-neutral-900 text-neutral-400`. Dot: `h-2 w-2 rounded-full bg-sky-500` (dark `bg-sky-400`). Height exactly 32 (8×4 — v3 replaces `py-1.5`). Long FR badges: drop `uppercase tracking-[0.15em]` → `tracking-normal` (§3.5).

### 6.17 Status chips (honesty chips)

`inline-flex min-h-8 items-center gap-2 rounded-full border px-3 font-mono text-label uppercase tracking-wider`. States:
- **Implemented**: dark `border-emerald-500/40 text-emerald-400` (10.30 ✓); light `border-emerald-600/40 text-emerald-700` (5.48 ✓).
- **In development**: dark `border-sky-500/40 text-sky-400` (9.24 ✓); light `border-sky-600/40 text-sky-700` (5.93 ✓).
- **Long-term objective**: `border-dashed` + dark `border-neutral-700 text-neutral-400`; light `border-neutral-300 text-neutral-500` (4.74 ✓).
Payload text after the state word: `text-neutral-500`/`text-neutral-600`. Chips state facts, never marketing verbs.

### 6.18 Breadcrumbs

`nav aria-label="Breadcrumb"` → `ol flex flex-wrap items-center gap-2 py-4 text-caption`: links `text-neutral-500 hover:text-neutral-950` (dark `text-neutral-400 hover:text-white`); separator `font-mono text-neutral-300`/`text-neutral-600` `/`; current `font-semibold text-neutral-950`/`text-white` + `aria-current="page"`. One line max; FR labels wrap via `flex-wrap` — never truncate.

### 6.19 Nav shell (context for 6.9/6.10)

`sticky top-0 z-50 h-16 border-b bg-white/90 backdrop-blur` (light pages; dark-hero pages use `bg-neutral-950/90 border-neutral-800`). Inner `container-wide flex h-16 items-center justify-between`: logo lockup (32px mark + `text-caption font-semibold uppercase tracking-[0.15em]`), nav links `text-caption font-medium text-neutral-500 hover:text-neutral-950` with active state per §4.5, right cluster = language switcher + `Operator Login` ghost button. Mobile drawer: full-width panel under header, `p-6` list `space-y-4`, same tokens.

---

## 7. Composition rules

### 7.1 Preferred counts (2, 4, 8 — the balanced set)

- **2** — paired composition: `grid gap-8 md:grid-cols-2`; the pair should be
  *complementary opposites* (Built / Not-yet-real, dark/light card twins).
- **4** — one row of 4 at `xl:grid-cols-4` (gap-8), or a 2×2 at md, or a
  **stat band strip** (preferred for pure numbers — never 4 stat *cards*).
- **8** — two rows of 4 (`xl:grid-cols-4`), one row of 8 only for chips/tags.
  Heterogeneous 8 = 2 featured (span-2) + 6 standard.

### 7.2 Uneven counts — redesign, never squeeze

- **3** → (a) asymmetric hero+grid: 1 wide feature (`xl:col-span-8`) + 2
  stacked (`xl:col-span-8` in a 2-row sub-grid); (b) editorial split: 1
  narrative column + 2 supporting; (c) triptych **only** if all three are
  strict peers (e.g. three principles — the current home pattern is correct).
- **5** → **1 hero + 4 grid** (founder's rule): featured item as a full-width
  module (image/diagram/statement) above a standard 4-row.
- **7** → 3 + 4 balanced two-zone, or 1 editorial + 6 grid; prefer
  **diagram + list pairs** (a continuous diagram with 7 annotated callouts).
- **6** → 2×3 (`xl:grid-cols-3`) when peers (industries); or 2 featured + 4.

### 7.3 When NOT to use cards

Cards are banned as the default layout. Specifically these become non-card
modules:

- **Values/principles/manifesto** → editorial list: full-width rows with
  hairline dividers (`border-t border-neutral-200`), number + title + body
  inline, `py-8` rows — typographic, not boxed.
- **Process/pipeline** → continuous diagram (full-width connected module).
- **Stats** → single stat band (§6.5), never 4 cards.
- **Evidence/mission flow** → single timeline rail (§6.11).
- **Quotes/beliefs** → full-width typographic module (statement type on wide
  canvas, no border, no card).
- **FAQ** → accordion inside editorial measure (§6.13).

Rhythm rule: **no page may contain more than 2 consecutive card-grid
sections** — every page interleaves at least one full-width visual module
(diagram, stat band, stage, editorial list, or cinematic hero).

### 7.4 Full-width module patterns (the rhythm-breakers)

1. Stat band (numbers) — §6.5.
2. Architecture layer diagram — full 1600 canvas, horizontal layer bands
   (1px connected stack, alternating neutral-50/neutral-900 layer fills,
   mono layer names at left, 48px layer height min).
3. Cinematic quote/statement band — `text-h2→display` on `container-wide`,
   generous `py`, no border.
4. Tesla stage — §6.12 (mandatory on Home, Capabilities, Technology).
5. Crosshair field — hero or section filler with mono coordinate legend.
6. CTA band — §6.14 (page closer).

### 7.5 Section transition patterns

- **Scene cut rule:** sections alternate dark→light→dark strictly; two
  adjacent same-family sections are forbidden. Exception: `neutral-50` may
  follow `white` only with a `border-t border-neutral-200` divider (and
  vice-versa `neutral-900` after `neutral-950` with `border-neutral-800`).
- Pages **open dark** (hero) and **close dark** (CTA band → dark footer
  counts as the closing dark pair: CTA band `neutral-950` + footer
  `neutral-950` separated by `border-t border-neutral-800` — sanctioned
  closing exception).
- Between major acts (not within), a full-width thin accent bar
  `h-0.5 bg-sky-500 w-24 mx-auto` may mark the cut — max once per page.
- Never gradient-fade between sections: hard cuts only — that is the
  lighting grammar (§1.1).

---

## 8. Accessibility

### 8.1 AA contrast commitments

- All body/label/stat pairings in §4 measure ≥4.5:1 (verified values in the
  tables; the two banned pairings — `neutral-400` on white, `neutral-600` on
  `neutral-950` — are linted in review).
- The emerald CTA is a logged, mitigated brand exception (§4.4); everything
  else passes AA. AAA pairs (≥7:1) are used wherever available
  (`white`/`neutral-950`/`neutral-300` on dark; `neutral-950`/`neutral-600`
  on light).
- Non-text UI (icons, focus rings, stage bars): ≥3:1 via `sky-600` on light,
  `sky-400`/`sky-500` on dark.

### 8.2 Focus management

- **Global:** skip-link first focusable (`sr-only-focusable` "Skip to
  content"); every interactive element visible on keyboard focus (2px ring,
  2px offset, per §4.5); `tabindex="0"` never on non-interactive elements.
- **Mega-menu:** opening moves focus to the panel's first link; Tab cycles
  within panel; **Esc** closes and returns focus to the trigger; focus at
  last link + Tab closes naturally; outside click closes; `aria-expanded` +
  `aria-controls` on the trigger.
- **Tesla stage:** ARIA tabs pattern — buttons `role="tab"` in
  `role="tablist"`; `aria-selected`; panels `role="tabpanel"`
  `aria-labelledby`; roving `tabindex` (active tab 0, others −1); ←/→ switch
  stages; Home/End jump; panel swap announced via `aria-live="polite"`.
- **Accordion / language switcher:** button semantics + `aria-expanded`;
  dropdown uses the ARIA menu pattern with arrow keys.
- Focus never trapped except inside intentionally transient surfaces
  (mega-menu panel, open dropdown), which all close on Esc.

### 8.3 Keyboard navigation

All functionality reachable by keyboard in DOM order matching visual order;
CTA pairs (`flex-row`) keep primary before secondary in DOM. Stage buttons
and accordion questions are real `<button>`s. No hover-only information
(mega-menu opens on click and on hover-intent — click is the guaranteed
path).

### 8.4 Interactive diagrams & screen readers

- Decorative geometry (crosshair grid, connector lines): `aria-hidden="true"`.
- Informative diagrams: `role="img"` + `aria-label` one-sentence summary +
  `aria-describedby` → visually-hidden paragraph
  (`sr-only`) carrying the data (layer names, counts, flows) in prose.
- Data embedded as text alternatives, never only in SVG text nodes.
- Motion is never the only signal (stage change updates text + progress bar
  + ARIA live region).

### 8.5 Reduced motion

Policy §5.5 (CSS global override + JS observer gate + poster-only video +
logo breathe gate). Reduced-motion is a **first-class rendering mode**: all
states and information remain complete without any transition.

---

## 9. Performance

### 9.1 Budgets (per page load, site pages)

| Metric | Budget | Target |
|---|---|---|
| LCP | ≤ 2.5s | 1.8s |
| CLS | ≤ 0.05 | 0 |
| INP | ≤ 200ms | — |
| JS transferred (site pages) | ≤ 180KB gzip | — |
| Hero image | ≤ 200KB | 120KB (AVIF) |
| Any below-fold image | ≤ 150KB | — |
| Video | ≤ 2MB / 8s loop | — |
| Web fonts | 2 families, ≤ ~130KB woff2 total | — |

### 9.2 LCP guidance

Preferred LCP element = the **hero H1 text** (statement heroes): server
rendered, zero client JS in the hero, font preloaded by `next/font` — LCP is
a font swap away, with `display: swap` and metric-compatible fallback sizing
to keep CLS 0. If a hero image is used: `priority` + `fetchPriority="high"`,
AVIF/WebP with explicit `width`/`height` (or `fill` + sized parent),
`sizes` tuned to the container ladder (375/768/1280/1600), ≤200KB.
Never a video or a client-rendered component as LCP.

### 9.3 Media & lazy loading

Below-fold images: `loading="lazy" decoding="async"` + dimensions; SVG
diagrams inline (styled, cacheable via component). Video per §5.4
(poster-first, `preload="none"`, observer-gated). No image sprites, no icon
fonts — lucide tree-shaken SVGs.

### 9.4 Animation performance rules

- Animated properties: **`transform` and `opacity` only** (reveals use
  `translateY`; the stage bar animates `width` as its single sanctioned
  exception — 250ms, 3 elements max).
- `will-change` never statically applied; set only for the duration of an
  animation via the animation utility.
- Reveal wrappers get `content-visibility: auto` with `contain-intrinsic-size`
  on long pages (preserves scroll bar stability with sized placeholders).
- `transition-shadow` is retired in v3 (current `LightCard` hover swap →
  border-color transition — logged in §12; paint-heavy on wide cards).
- Fonts: `next/font/google` — Inter weights 400/500/600/700, Space Mono
  400/700, `subsets: ["latin"]`, `display: "swap"`, self-hosted at build
  (zero runtime requests, zero CLS via metrics override).

---

## 10. Tailwind 4 mapping

Append to the existing `@theme` block in `src/app/globals.css` (v4 merges
multiple `@theme` blocks; the existing `@theme inline` shadcn variable
bindings are untouched and stay compatible — shadcn component classes
continue to resolve against `:root`/`.dark` oklch vars exactly as today).

```css
@theme {
  /* ---- type scale (semantic steps, px/line-height pairs) ---- */
  --text-label:        0.75rem;   --text-label--line-height:        1rem;    /* 12/16  */
  --text-caption:      0.875rem;  --text-caption--line-height:      1.25rem; /* 14/20  */
  --text-body:         1rem;      --text-body--line-height:         1.5rem;  /* 16/24  */
  --text-body-lg:      1.125rem;  --text-body-lg--line-height:      1.75rem; /* 18/28  */
  --text-lede:         1.3125rem; --text-lede--line-height:         2rem;    /* 21/32  */
  --text-subtitle:     1.5rem;    --text-subtitle--line-height:     2rem;    /* 24/32  */
  --text-h3:           1.875rem;  --text-h3--line-height:           2.5rem;  /* 30/40  */
  --text-h2:           2.25rem;   --text-h2--line-height:           2.75rem; /* 36/44  */
  --text-h1:           3rem;      --text-h1--line-height:           3.25rem; /* 48/52  */
  --text-display:      3.75rem;   --text-display--line-height:      4rem;    /* 60/64  */
  --text-display-lg:   4.5rem;    --text-display-lg--line-height:   4.75rem; /* 72/76  */
  --text-mega:         6rem;      --text-mega--line-height:         6.25rem; /* 96/100 */
  --text-statement:    7.5rem;    --text-statement--line-height:    7.5rem;  /* 120/120 */

  /* ---- container ladder (feeds max-w-* utilities) ---- */
  --container-wide:      100rem;  /* 1600px — heroes, stages, diagrams   */
  --container-standard:   80rem;  /* 1280px — section bodies            */
  --container-editorial: 45rem;  /* 720px  — reading text              */
  --container-lede:      47.5rem;/* 760px  — hero/section intros        */

  /* ---- breakpoints (dk/wide are new; md/lg/xl stay default) ---- */
  --breakpoint-dk:   100rem;  /* 1600px */
  --breakpoint-wide: 120rem; /* 1920px */

  /* ---- motion easing (feeds ease-* utilities) ---- */
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
  --ease-enter:    cubic-bezier(0.16, 1, 0.3, 1);
  --ease-stage:    cubic-bezier(0.65, 0, 0.35, 1);
  --ease-exit:     cubic-bezier(0.4, 0, 1, 1);

  /* ---- durations: use duration-150 / duration-[250ms] / duration-500 /
         duration-[750ms] (250/750 are non-default in v4) ---- */

  /* ---- radius additions (rounded-2xl/3xl are v4 defaults; restated) ---- */
  --radius-2xl: 1rem;
  --radius-3xl: 1.5rem;
}
```

Notes:
- Spacing needs **no tokens**: v4's dynamic spacing scale (base
  `--spacing: 0.25rem` = 4px) already yields the whole ladder — `p-1…p-48`
  covers 4→192px exactly; the ladder in §2.3 is enforced by review.
- 16-column grid: v4 numeric `grid-cols-16` is dynamic; fallback syntax
  `grid-cols-[repeat(16,minmax(0,1fr))]` if ever needed.
- Fonts stay as-is (`--font-sans: var(--font-inter)`,
  `--font-mono: var(--font-space-mono)` in the existing `@theme inline`).
- shadcn compatibility: do not rename any existing `--color-*` /
  `--radius-*` shadcn variable; the `--radius` base (0.625rem) keeps driving
  shadcn `rounded-lg` internals while v3 site components use explicit
  `rounded-2xl`/`rounded-lg` utilities.
- Reveal utility (one primitive, reduced-motion-gated) as a component class:

```css
.reveal { opacity: 0; transform: translateY(16px);
          transition: opacity 500ms var(--ease-enter),
                      transform 500ms var(--ease-enter); }
.reveal.is-visible { opacity: 1; transform: none; }
@media (prefers-reduced-motion: reduce) {
  .reveal { opacity: 1; transform: none; transition: none; }
}
```

---

## 11. Component inventory

| # | Component | Purpose | Appears on |
|---|---|---|---|
| 1 | `SiteNav` shell | Sticky header, 64px, logo, links, right cluster | All site pages |
| 2 | `MegaMenuPanel` | Full-width dropdown, 16-col, focus trap | Nav ≥xl (Capabilities, Technology, Company) |
| 3 | `LanguageSwitcher` | EN/FR toggle, ARIA menu | Nav (all), footer bottom |
| 4 | `LogoLockup` | 32px H-mark + wordmark, mono | Nav, footer, print |
| 5 | `CrosshairGrid` | The Security signature texture | Heroes, split diagrams, cinematic bands |
| 6 | `SectionLabel` / `SectionTitle` block | Act header: sky label + tight title + lede | Every section |
| 7 | `PrimaryCta` / `SecondaryCta` | Brand actions (emerald / outline) | All pages |
| 8 | `LightCard` / `DarkCard` | Base card `rounded-2xl p-8` | Grid sections |
| 9 | `Badge` (light/dark) | Rounded-full pill + sky dot | Heroes, stage headers |
| 10 | `StatusChip` | Honesty chips: Implemented / In development / Long-term | Capability/roadmap sections |
| 11 | `StatBand` | 4-key full-width number strip | Home, Company, Technology |
| 12 | `CapabilityCard` | Capability/feature card + optional status | Capabilities, Home preview |
| 13 | `IndustryCard` | 6 industries, mono index, link | Capabilities, Company |
| 14 | `AudienceTile` | Audience entry tile | Home, Capabilities |
| 15 | `InteractiveStage` (Tesla) | 3 buttons switch one large screen | Home, Capabilities, Technology (mandatory) |
| 16 | `StagePanel` rows | Screen inner key/value grid | Inside InteractiveStage |
| 17 | `EvidenceTimeline` | Mission/evidence flow, mono timestamps, hashes | Methodology, Technology, evidence pages |
| 18 | `ArchitectureDiagram` | Full-width layer stack, 1600 canvas | Technology |
| 19 | `AccordionFaq` | Editorial-measure FAQ | Methodology, Contact, Company |
| 20 | `CtaBand` | Closing action band | Every page bottom |
| 21 | `FooterSitemap` | 16-col dark footer + system bar | All pages |
| 22 | `Breadcrumbs` | Trail nav, mono separators | Deep pages (Company, Methodology children) |
| 23 | `EditorialList` | Hairline-divided typographic rows (non-card) | Principles, values, honest-status sections |
| 24 | `QuoteBand` | Full-width typographic statement module | Company, Methodology |
| 25 | `MediaBand` | Full-bleed image/compliant video band | Cinematic heroes, split heroes |

---

## 12. Delta audit vs current code + implementation order

Findings from the current implementation (spec-only record; fixes land in a
later build task):

1. **AA violations to fix:** hero stat keys `text-neutral-600` on
   `neutral-950` (2.53:1) and footer legal/bottom bars same → use
   `text-neutral-400` (7.85:1) / `text-neutral-500` only for decorative mono.
   `StatusChip` "built" uses `text-emerald-400` inside `LightCard` on white
   (1.92:1) → light context needs `text-emerald-700` (§6.17).
2. **Light-bg labels:** `SectionLabel` uses `text-sky-500` everywhere; on
   white it measures 2.77:1 → light sections adopt `text-sky-700` (5.93:1)
   per the accent ladder (§4.3).
3. **Container widths:** `max-w-6xl` (1152) everywhere → migrate to the
   1280/1600 container ladder (§2.2) with `px-6 md:px-12 xl:px-24`.
4. **Section rhythm:** `py-20 md:py-32` → v3 ladder (§2.4) for the 70% zoom
   feeling; hero stat strip `mt-12` stays, promoted to `md:mt-16`.
5. **Micro-mono 10px:** `text-[10px]` mono keys → 12px (`text-label`) for FR
   tolerance and readability.
6. **Chip/badge heights:** `py-1.5` badges (28px) → `h-8` (32) baseline-clean
   (§6.16).
7. **Stage ARIA:** `PipelineDemo` uses `aria-pressed` buttons → v3 tabs
   pattern with roving focus + arrow keys (§6.12, §8.2); add the 2px sky
   progress bar.
8. **Logo SVG:** `z-breathe` infinite animation has no
   `prefers-reduced-motion` gate inside `logo.svg`'s `<style>` — add the media
   query there (currently ships motion to reduced-motion users).
9. **Hover shadow:** `LightCard` `transition-shadow hover:shadow-md` →
   border-color hover transition (§9.4).
10. **Focus rings:** CTAs/nav links lack `focus-visible` rings → §4.5 spec.
11. **i18n groundwork:** no language switcher exists yet; nav labels need FR
    budget check at 1.25× (§3.5.7).

**Implementation order (for the build task):** (1) `@theme` tokens + globals
reduced-motion block → (2) container/section-rhythm migration of the site
shell (nav, footer, layout) → (3) brand primitives (label/title/badges/chips/
cards/CTAs with focus + AA fixes) → (4) heroes (3 variants) + stat band →
(5) Tesla stage upgrade (ARIA + progress + motion) → (6) editorial/timeline/
accordion/footer-sitemap modules → (7) mega-menu + language switcher →
(8) FR copy pass at 1.25× + final contrast/performance audit.

---

*End of specification — Harch Security Design System v3, "Engineering
Cinema". Version 3.0.0. Palette, fonts, CTA and accent-scope decisions fixed
by founder DNA; geometry, motion and composition evolve under this document.*
