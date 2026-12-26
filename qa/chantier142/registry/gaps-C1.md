# GAPS REGISTER — AGENT C1 — Desktop interaction & motion QUALITY (chantier 142)

Agent: C1 (Team C — motion/interaction quality). Real Playwright sessions at
**1440×900** (`reduced_motion=no-preference`): per-element hover triggering with
before/mid/settled frames + pixel-diff vs a no-hover rest pair, computed
transition/animation snapshots (self + `::before/::after` + transitioning
kids), `:active` press states via held mousedown, header dropdown probe
(hover-open, mouse-out close, Escape close, click-open), CSSOM census
(`:hover`/`:focus-visible`/`:active`/transition-rule counts, duration +
easing histograms, selector lists), and a keyboard focus-stop probe (14 tab
stops per site, computed outline + clip shots). Reference =
https://trident.security, acceptance = https://harchsecurity.tech.
Every claim cites a file under `qa/chantier142/evidence/C1/` (1 237 files,
25 JSON inventories). Scripts: `c1_common.py`, `c1_inventory.py`,
`c1_focus_probe.py` (under `scripts/`).

**Coverage:** Harch `/`, `/solutions`, `/platform`, `/how-it-works`,
`/writing`, `/guides`, `/about`, `/contact` (8 routes, 152 instrumented
elements). Trident `/`, `/products`, `/products/black-box-pentest`,
`/products/cloud-security`, `/products/white-box-pentest`, `/how-it-works`,
`/solutions/enterprise`, `/solutions/startups` (8 routes, 177 elements) —
the reference routes the briefing requires.

**Headline:** Harch's desktop interaction engine is healthy and in places
*richer* than the reference (card lifts 7/27 and nav lift+shadow+bg vs
Trident's 0; focus-visible uniformly present where Trident's header is
focus-invisible). The real gaps are: dead accordions, sluggish writing-card
zoom, thin link grammar, near-absent press states, an easing monoculture,
and hover menus that never dismiss.

---

## Interaction-class comparison (desktop 1440×900)

Class = element class instrumented; "net%" = avg pixel change on hover
(clip around element, tol 12). Sources: `c1-inv-*.json` (per-element),
`c1-dd-*.json` (dropdowns), `c1-focus-*.json` (keyboard).

| Class | Trident (n, net%, hover grammar, dur) | Harch (n, net%, hover grammar, dur) | Verdict |
|---|---|---|---|
| nav | 40, 11.2%, color change 19/40, mega-panel slide `translateY(-110px)` 0.62s `cubic-bezier(0.3,0.6,0.25,1)` | 48, 12.2%, lift 8 + shadow 8 + bg 8 + color 29/48, 90–150ms | Harch richer/faster; parity ok |
| button | 36, 2.8%, bg/border fill 14/36, **press 6/36**, 90–150ms | 15, 2.9%, color/border only 6/15, **press 1/15**, 90–300ms | Harch thin: no fill, no press |
| card | 14, 2.7%, bg+border 10/14 (e.g. cloud card bg `rgb(27,32,48)` + border), kid nudge 2px, 150–500ms | 27, 2.6%, kid `translate 4px` + color, 150ms (+ **1.1s** outlier on /writing), lift 7/27 | Harch faster + lift; writing card sluggish |
| link | 36, 8.1%, label-swap wipe (2 stacked labels `translate ±16px`, bg fill, 220–240ms, `steps(2)` ticks) | 48, 4.8%, `text-decoration: underline` + `opacity: 0.7` only, 90–140ms | Harch clearly thinner |
| tab | 11, 0.13% — hover-inert, click-driven | 4, 46.8% — hover swaps entire panel (300ms) | Grammar mismatch (too eager) |
| accordion | — (not on reference) | 7, **0.0%**, `transitionDuration: 0s` | Dead on Harch |
| input | 4, 0% | 3, 0% (bg on 1) | Parity (both flat) |
| header dropdown | hover-open 10–49%, Esc closes on `/products*`, mouse-out closes on inner routes | hover-open 37–42%, **Esc never closes, mouse-out never closes** (3/3 routes) | Harch: no dismissal path |
| focus-visible | 83 CSS rules, rich (rings, translate, bg) **but header stops #02–#08 show NO indicator** | 11 CSS rules, uniform `outline: 2px solid ink, offset 3px` — all 14 stops visible | Harch more consistent; trident richer where present |

CSSOM census per route (all 8 Harch routes identical — global sheet):
`:hover` 98 vs 244–250 · `:focus-visible` 11 vs 73–85 · `:active` 5 vs 5 ·
transition rules 51 vs 143–167 · keyframes 32 vs 60.

---

## C1-01 — FAQ accordions have zero hover feedback
- **Route+section:** `/how-it-works` + `/platform` — FAQ accordion headers (7)
- **Reference evidence:** `c1-inv-trident-how-it-works-1440x900.json` (23
  elements, 17 respond >0.5% net on hover; their rows/links answer to hover)
- **Harch evidence:** `c1-inv-harch-how-it-works-1440x900.json`
  (accordion i27–i30 `net_hover: 0.0`, `transitionDuration: "0s"` —
  hover frames below the 0.05% diff floor were auto-dropped),
  `c1-inv-harch-platform-1440x900.json` (accordion i31–i33 same)
- **Viewport:** 1440×900
- **Description:** the accordion headers (e.g. "Does the agent need
  credentials?") show no hover state at all: no color, no bg, no glyph
  motion; computed `transitionDuration: 0s`.
- **Why it matters:** the FAQ is one of the densest interactive surfaces on
  both routes; every other row-class on Harch answers hover (tree-row,
  atlas-row do), so the accordion reads as broken rather than calm.
- **Severity:** V2
- **Correction:** `accordion header button:hover { background:
  var(--color-cream-raised); }` + arrow rotate `rotate: 90deg`,
  150ms `cubic-bezier(0.32,0.72,0,1)`; keep the existing open animation
  untouched. All under `@media (prefers-reduced-motion: no-preference)` for
  the transform only.

## C1-02 — /writing card image zoom at 1.1s (reference tops out at 0.5s)
- **Route+section:** `/writing` — essay cards (image zoom on hover)
- **Reference evidence:** `c1-inv-trident-home-1440x900.json` card i0
  (kid nudge 2px, net 0.118), `c1-inv-trident-products_cloud-security-1440x900.json`
  card i96 (bg+border, net 1.924) — max card-hover duration observed: 500ms
- **Harch evidence:** `c1-inv-harch-writing-1440x900.json` card i7 (kid
  `transitionDuration: "1.1s"`), CSSOM duration histogram:
  `"1.1s": 2` rules (all routes' census, e.g.
  `c1-inv-harch-home-1440x900.json` css_census.durations)
- **Viewport:** 1440×900
- **Description:** the writing index cards zoom their image on hover over
  1.1s — 2.2× the reference's slowest card transition and 7× Harch's own
  card default (150ms). The net visual change is tiny (0.055%), so the eye
  sees a sluggish creep.
- **Why it matters:** 1.1s is past the "perceived as slow" threshold for a
  pointer-driven micro-interaction; users re-enter and leave before it
  settles, so the card reads dead.
- **Severity:** V2
- **Correction:** writing-card image `transition: scale 500ms
  cubic-bezier(0.32,0.72,0,1)` (from 1.1s ease) — matches the reference's
  slowest card surface; disable the zoom itself under
  `prefers-reduced-motion`.

## C1-03 — Button hover/press grammar is thin (no fill, press on 1 of 15)
- **Route+section:** all routes — `.btn-*` family
- **Reference evidence:** `c1-inv-trident-home-1440x900.json` /
  `c1-inv-trident-products_black-box-pentest-1440x900.json` (buttons:
  bg@hover 14/36, **press states 6/36** via held-mousedown snapshot)
- **Harch evidence:** `c1-inv-harch-home-1440x900.json` (btn i9 "+ show 1
  more": only `color`+`borderColor` change), press states **1/15** across
  all Harch inventories (94 pressable elements instrumented)
- **Viewport:** 1440×900
- **Description:** Harch buttons answer hover with a color/border tweak and
  almost never compress on press; the reference gives buttons a fill change
  and a press state (held-mousedown produces measurable transform/bg
  deltas on 6/36 vs Harch's 1/15).
- **Why it matters:** the press state is the only feedback a click "landed"
  before navigation; without it, primary CTAs ("Request access", "Send")
  feel unresponsive even though they work.
- **Severity:** V2
- **Correction:** `.btn:active, .btn-primary:active, .btn-hero:active {
  translate: 0 1px; scale: 0.99; }`, 90ms ease-out, plus
  `.btn-primary:hover { background: var(--color-ink-strong); }` 150ms
  `cubic-bezier(0.4,0,0.2,1)` to echo the reference's fill change.

## C1-04 — Link hover grammar: underline+dim vs the reference's label-swap wipe
- **Route+section:** all routes — inline links, `.link-h`, `.prose-harch a`,
  `.read-body a`, CTA links
- **Reference evidence:** `c1-inv-trident-home-1440x900.json` link i7
  "START FREE TRIAL": two stacked kid labels swap — `translate ±16px` +
  `backgroundColor` fill (fx-wipe), 220–240ms, `steps(2)` tick census;
  links avg net 8.1% over 36 elements
- **Harch evidence:** `c1-inv-harch-home-1440x900.json` link i0 "Request
  access →": only `textDecorationLine: underline` + `opacity: 0.7`;
  links avg net 4.8% over 48 elements, durations 90–140ms
- **Viewport:** 1440×900
- **Description:** Harch's default link hover is a plain underline plus a
  dim (opacity 0.7); the reference animates a label wipe (16px slide with
  bg fill) and leaves plain underline to prose only. Harch has the
  `.fx-wipe:hover::before` rule in its sheet but it covers only the CTA
  band, not ordinary links.
- **Why it matters:** links are the most numerous interactive class (48
  instrumented); a dim+underline reads as a disabled state, and 90ms
  feels hair-trigger vs the reference's 220ms.
- **Severity:** V2
- **Correction:** drop `opacity: .7` from `.link-h:hover` (a dim is
  ambiguous); use underline sweep `background-size: 0% 1px → 100% 1px`,
  200ms `cubic-bezier(0.32,0.72,0,1)`; CTAs keep `.fx-wipe` but at 220ms
  (from 90–140ms) to match the reference wipe.

## C1-05 — Header mega-menus never dismiss (no Esc, no mouse-out close)
- **Route+section:** all routes — Platform / Solutions / Research dropdowns
- **Reference evidence:** `c1-dd-trident-products-1440x900.json` /
  `c1-dd-trident-products_white-box-pentest-1440x900.json` ("Solutions"
  hoverOpen 10.8%, `closes_on_mouseout: true`, `esc_closes: true`)
- **Harch evidence:** `c1-dd-harch-home-1440x900.json`,
  `c1-dd-harch-solutions-1440x900.json`, `c1-dd-harch-writing-1440x900.json`
  — Platform/Solutions/Research `hover_open_pct` 37–42% but
  `closes_on_mouseout: false` AND `esc_closes: false` on all 3 routes × 3
  triggers
- **Viewport:** 1440×900
- **Description:** Harch's hover-open mega menus (a 40% viewport change)
  stay open once opened: leaving the trigger doesn't close them and
  Escape does nothing; only re-hovering another trigger swaps content.
- **Why it matters:** a keyboard user who tabs past the trigger is left
  with an opaque 40%-screen overlay they cannot dismiss; the reference
  closes on both paths (inner routes) — this is a behavior-quality gap,
  not cosmetic.
- **Severity:** V2
- **Correction:** in the header hover-menu controller: (1) `onMouseleave`
  with a 250ms grace timer closes the panel (fade-out 200ms
  `cubic-bezier(0.32,0.72,0,1)`); (2) a keydown listener closes on
  `Escape` when a panel is open. Both are dismissal logic only — the
  open animation is untouched.
- **Note:** Harch triggers are `A` (links) vs the reference's `BUTTON` —
  pair with `aria-expanded` when fixing (V3, overlaps C2's drawer work).

## C1-06 — Easing monoculture: two curves carry 137 of 152 elements
- **Route+section:** all routes — global transition sheet
- **Reference evidence:** census easing histograms: `ease` 75,
  `cubic-bezier(0.22,…)` 27, `cubic-bezier(0.4,…)` 20, `steps(2)` 9,
  `cubic-bezier(0.3,…)` 6, `cubic-bezier(0.32,…)` 4 — six+ families; nav
  panels get a dedicated `cubic-bezier(0.3,0.6,0.25,1)` 620ms curve
  (`c1-inv-trident-home-1440x900.json` nav i1)
- **Harch evidence:** element-level easing census across 152 elements:
  `cubic-bezier(0.4,0,0.2,1)` 79, `cubic-bezier(0.32,0.72,0,1)` 58,
  `ease` 15 — nothing else; CSSOM easings: `ease` 25, `steps(6)` ×2, no
  custom curves (`css_census.easings` in every `c1-inv-harch-*.json`)
- **Viewport:** 1440×900
- **Description:** every animated thing on Harch uses one of two curves; the
  reference differentiates: micro-nudges vs large surfaces vs mechanical
  ticks (`steps(2)` on arrows) vs the 620ms panel glide.
- **Why it matters:** one curve family for cards, nav, panels and ticks is
  why the whole site's motion reads "same everywhere" — the briefing's
  "same easing everywhere" smell.
- **Severity:** V3
- **Correction:** split into three tokens: micro `--dur 150ms +
  cubic-bezier(0.32,0.72,0,1)`; surfaces (panels, mega menus)
  `500–620ms + cubic-bezier(0.3,0.6,0.25,1)`; mechanical (arrows,
  chevrons) `200ms steps(2)` — all behind `prefers-reduced-motion` guards.

## C1-07 — Focus-visible: consistent but inert (no echo of hover grammar)
- **Route+section:** all routes — keyboard tab order
- **Reference evidence:** `c1-focus-trident-home-1440x900.json` — 84
  focus rules (rings, translate, bg fills) BUT stops #02–#08 (brand,
  Platform, Solutions, Research, Sign in, Book a demo) show **no visible
  focus indicator** (outline 0px/none, no shadow)
- **Harch evidence:** `c1-focus-harch-home-1440x900.json` — 24 rules,
  uniform `:focus-visible { outline: 2px solid var(--color-ink);
  outline-offset: 3px }`, all 14 tab stops visible (incl. mega-menu rows
  #05–#11); clips `c1focus-harch-home-*.png`
- **Viewport:** 1440×900
- **Description:** Harch beats the reference on coverage (nothing is
  focus-invisible) but the indicator is a static monochrome box: no
  underline sweep on nav links, no lift on cards — focus doesn't echo the
  hover grammar the way the reference's cards do
  (`group-focus-visible:translate-x-1` etc.).
- **Why it matters:** focus is the keyboard user's hover; a flat outline
  is legible but gives none of the "this row is live" affordance mouse
  users get, and in night sections a solid ink outline can vanish against
  `--color-night`.
- **Severity:** V3
- **Correction:** for `nav-link:focus-visible` and card links add the same
  underline sweep / border-color as `:hover` (200ms, from C1-04); add
  `.night :focus-visible { outline-color: var(--color-acid-night); }`
  (rule already exists — verify it applies on the header's night tone).
- **Note:** `:focus-visible` rule count 11 vs reference 73–85 per route —
  breadth gap only; empirically coverage is fine.

## C1-08 — Home probe tabs swap 60% of the panel on bare hover
- **Route+section:** `/` — "The way in / The proof / What's at risk /
  Where to fix it" tab strip (probe section)
- **Reference evidence:** `c1-inv-trident-home-1440x900.json` tabs n=11,
  avg net **0.13%** — reference tabs are hover-inert, selection is
  click/keyboard-driven
- **Harch evidence:** `c1-inv-harch-home-1440x900.json` tabs i13–i16:
  `net_hover` 0.11 / **60.2 / 64.1 / 62.8** (panel swaps on hover,
  300ms)
- **Viewport:** 1440×900
- **Description:** skimming the cursor across the four tabs re-renders the
  entire probe panel each time (300ms), with no hover-intent delay; the
  reference keeps hover inert and commits on click.
- **Why it matters:** pass-through hovers trigger full-panel swaps — the
  classic "hover-mega-menu on content" feel; also the first tab (i13)
  shows no hover state at all, so the strip is inconsistent within itself.
- **Severity:** V2
- **Correction:** keep the 300ms panel transition but gate the swap on
  hover-intent: 150ms dwell before committing (cancel on leave); give
  tab i13 the same hover state as i14–16 (label color 150ms). Under
  `prefers-reduced-motion` the swap must be instant (already the case per
  the `0.01ms` reduced-motion durations in the census).

---

### Non-gaps (verified, do not "fix")
- Card lift/shadow on hover — Harch 7/27 cards lift vs reference 0/14:
  Harch is richer; keep.
- Nav hover (lift 8 + shadow 8 + bg 8) — richer than reference's
  color-only; keep.
- "Request access" CTA label swap (0.09s/0.16s two-phase) — matches the
  reference's fx-wipe pattern; keep.
- Harch duration floor 90ms on links — acceptable; raised to 200ms only
  as part of C1-04's sweep rewrite.
