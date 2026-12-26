# GAPS REGISTER — AGENT C2 — Mobile touch interaction & motion quality (chantier 142)

Agent: C2 (Team C — mobile interaction specialist). Real touch sessions:
Playwright Chromium contexts with `has_touch=True, is_mobile=True`, iPhone UA,
dsf 2, at **390×844 and 320×568**; taps/swipes driven at the CDP level
(`Input.dispatchTouchEvent`); motion profiles from rAF samplers (transform/
translate/clip-path/opacity/height timelines); computed-transition
inventories; stylesheet `:active/:hover/touch-action` rule censuses.
Reference = https://trident.security; acceptance = https://harchsecurity.tech.
Every claim cites a file under `qa/chantier142/evidence/C2/`. Scripts:
`c2_common.py`, `c2_menu_probe{,2,3}.py`, `c2_tap_inventory.py`,
`c2_accordion_probe.py`, `c2_reveal_press.py`, `c2_cssrules_probe.py`,
`c2_page_enter.py`, `c2_rails_probe.py` (all under `scripts/`).

**Headline:** Harch's mobile interaction ENGINE is healthy and in places
*more* crafted than the reference (animated accordion open, pinned
auto-advance, tone-aware sticky header, scroll-locked inert drawer — all
verified below). The gaps are the touch AFFORDANCE layer: tap targets
below the 44px floor on real controls, no press feedback beyond buttons,
no `touch-action: manipulation`, and the drawer dropping the desktop
menu's entire context layer.

---

## C2-01 — Global nav: 40px menu toggle + 39px drawer rows (44px floor)
- **Route+section:** all routes — site-header mobile toggle + mobile drawer
- **Reference evidence:** `c2-menu2-summary.json` (trident 390×844: toggle
  44×44; menu rows 44–68px, all ≥44, 30 links; same at 320×568),
  `c2-menu-trident-390x844-menubtns.json`
- **Harch evidence:** `c2-menu2-summary.json` (harch: toggle 40×40
  `w-10 h-10`; drawer link heights: 20 rows @39px + 2 CTA rows @49px),
  `c2-menu-harch-390x844-menubtns.json`,
  `c2-menu-harch-390x844-menu-open.png`
- **Viewport:** 390×844, 320×568
- **Description:** the estate's only global navigation is reached through
  a 40×40 target (the reference ships 44×44) and opens a drawer whose 20
  item rows are 39px tall (`py-1.5` links, `nav.tsx:466,472`).
- **Why it matters:** the menu is the most-tapped control on a phone; the
  44px floor (responsive-visual-qa skill: "wrong-tap targets" = P1 class)
  is missed on both layers of it.
- **Severity:** V2
- **Correction:** `components/nav.tsx:438` toggle `w-10 h-10` → `w-11
  h-11` (44px, bar travel 6.5px→7px); drawer links `py-1.5` → `py-2.5`
  (rows 39→47px; with C2-03's note subtext ~56px). Verify at 320.

## C2-02 — /how-it-works station buttons 29×32px; /platform arrows 36px
- **Route+section:** `/how-it-works` — the sticky station strip (mobile
  primary nav); `/platform` — four-ways prev/next
- **Reference evidence:** `c2-inv-trident-how-it-works-390.json`
  (sub-44 controls: 0 — all their real controls ≥44)
- **Harch evidence:** `c2-inv-harch-how-it-works-390.json` (sub44List:
  buttons "01…05" h=29 w=32 ×5 at the sticky `lg:hidden sticky
  top-[68px]` strip; plus mock-tab buttons h=26 ×9),
  `c2-inv-harch-platform-390.json` (2 buttons h=36 at y=1840 — the
  four-ways arrows; mock tabs h=26),
  `c2-rail-summary.json` (the strip is the `overflow-x-auto` Stepper,
  `journey.tsx:64-68`, snap: none)
- **Viewport:** 390×844 (320 worse)
- **Description:** the how-it-works journey is navigated at mobile via
  five 29×32px station buttons pinned under the header
  (`journey.tsx:78-96`); the platform four-ways carousel arrows are 36px.
  These are real navigation controls, not mock interiors (the 26px
  "New 01/Fixed 01" buttons are inside decorative mocks — lower weight).
- **Why it matters:** 29px targets inside a *sticky* strip get tapped
  constantly during reading; mis-taps hit the neighboring station.
- **Severity:** V2
- **Correction:** below lg give the Stepper buttons an `aria` intact
  `min-h-11 min-w-11` hit area (invisible padding around the visible
  tick — `p-2.5 -m-2.5` negative-margin trick keeps layout), and the
  four-ways arrows `h-9 w-9` → `h-11 w-11` at <lg. Mock tabs stay as-is
  (illustrative).

## C2-03 — Mobile drawer drops the desktop mega-menu's context layer
- **Route+section:** all routes — mobile drawer vs desktop mega-menu
- **Reference evidence:** `c2-menu2-summary.json` (trident menu census:
  30 links, rows 44–68px, includes group labels + 52px CTA rows)
- **Harch evidence:** `c2-menu2-summary.json` (harch census: 22 links,
  `hasNote: false` on every row — labels only), `components/nav.tsx:180-205`
  (`GROUP_ITEMS` carries a one-line `note` per item; `CONTEXT` carries
  kicker+body+CTA cards — none rendered in the drawer),
  `c2-menu2-harch-390x844-open.png`
- **Viewport:** 390×844, 320×568
- **Description:** the desktop mega-menu surfaces, on hover, a note per
  item ("Your live app, attacked from the outside") plus three context
  cards (proof-sheet, cohort, lab). At mobile the drawer renders bare
  labels — the hover-equivalent content is lost, not re-surfaced. The
  reference's mobile menu keeps its taller rows and its CTA rows.
- **Why it matters:** mission item 2 (mobile hover-equivalents): a phone
  visitor gets the tree without any of the orientation copy that
  desktop gets; the drawer is the one place mobile users *always* meet
  the whole estate.
- **Severity:** V2
- **Correction:** in the drawer (`nav.tsx:470-477`), render each item's
  existing `item.note` as `block text-[0.75rem] text-ink-3 leading-snug`
  under the label (data already in `GROUP_ITEMS`, zero new content), and
  keep the two drawer CTAs. Rows become ~56px (also fixes C2-01's
  height). Drawer is already `overflow-y-auto` (`nav.tsx:460`).

## C2-04 — No `touch-action: manipulation` anywhere on Harch; reference sets it on buttons
- **Route+section:** estate-wide — buttons, tabs, accordion rows
- **Reference evidence:** `c2-cssrules-summary.json` (trident:
  `touch-action` rules on `.button-module__btn` (manipulation),
  `.touch-pan-y` utility, `touch-action:none` on their draggable strip;
  their "Book a demo" button computed `touchAction: manipulation`)
- **Harch evidence:** `c2-cssrules-summary.json` (harch: touch-action
  rules **0**; every audited control computed `touchAction: auto` —
  `c2-inv-*.json` touchActions all `['auto']`)
- **Viewport:** 390×844, 320×568
- **Description:** iOS Safari double-tap-zooms on fast repeated taps of
  `touch-action: auto` targets; the reference immunizes its buttons
  (and pins pan-y on scroll surfaces). Harch's accordion rows, station
  tabs and CTAs are all `auto`.
- **Why it matters:** double-tapping the runs accordion (the natural
  "next step" gesture) can trigger viewport zoom instead of two step
  taps — a classic mobile interaction-quality defect.
- **Severity:** V3 (sharp but narrow), reported estate-wide
- **Correction:** in `app/globals.css` layer components:
  `.btn, .btn-hero{touch-action: manipulation}` and
  `.site-header a, .site-header button{touch-action: manipulation}`;
  add `touch-action: manipulation` to the runs rows (`components/home/
  runs.tsx:309`), kill-chain tabs (`kill-chain.tsx:559`) and Stepper
  buttons. No visual change.

## C2-05 — Press feedback exists only on buttons; cards/rows/tabs have no :active state
- **Route+section:** estate-wide — card links (ways, writing, guides,
  four-ways), accordion rows, station tabs
- **Reference evidence:** `c2-cssrules-summary.json` (trident
  `:active` rules: `.active\:scale-[0.98]:active → scale:0.98` —
  press-in on tap GROUPS/cards — plus `.group-active\/sb\:translate-y-px`,
  their btn translateY(1px), `.fx-pb/.fx-ob:active`)
- **Harch evidence:** `c2-cssrules-summary.json` (harch `:active`
  rules: **4, all buttons** — `.btn-primary/.btn-ghost/.btn-inverse/
  .btn-hero:active → translateY(1px), box-shadow:none`;
  `:hover` 82 rules that never fire on touch). Big tappables measured in
  `c2-inv-harch-home-390.json` (90 tappables incl. 350×478 ways cards)
  carry zero press state.
- **Viewport:** 390×844, 320×568
- **Description:** on a phone the only elements that acknowledge a
  finger are the 48px CTA buttons (1px press). Every card-sized tap
  surface (ways cards, essay/guide cards, four-ways panels, accordion
  rows) is inert under touch — no scale, bg, or border response.
  The reference scales its tap groups to 0.98.
- **Why it matters:** touch feedback is the "did it register" signal —
  on a slow network the tap→navigation gap is 300ms+; a dead-feeling
  card reads as broken.
- **Severity:** V2
- **Correction:** add a mobile-native press grammar in existing tokens:
  on card links (`ways-cards.tsx`, `app/writing/page.tsx`,
  `app/guides/page.tsx`, `four-ways.tsx`):
  `active:scale-[0.99] active:bg-paper-2 transition-transform 90ms
  var(--ease-harch)` (the existing `.btn` press duration/easing —
  globals.css:188-200); on accordion rows and tabs:
  `active:opacity-70` to match the existing row opacity grammar
  (`runs.tsx:315`). Desktop hover states untouched; reduced-motion
  unaffected (press states are not decorative motion).

## C2-06 — Mock tab rows overflow at 390 with no snap (cut chips)
- **Route+section:** `/how-it-works`, `/platform` — `mtab-row` mock tab
  strips (+ code-block `overflow-x-auto`)
- **Reference evidence:** `c2-inv-trident-*.json` (rails detected: 0 on
  every audited route — the reference never overflows at 390)
- **Harch evidence:** `c2-inv-harch-how-it-works-390.json`,
  `c2-inv-harch-platform-390.json` (`mtab-row mtab-more` w 314 /
  scrollW 351 → a 37px half-chip; snap: none),
  `c2-rail-summary.json` (all Harch rails `snap: none`)
- **Viewport:** 390×844
- **Description:** the pr-page mock tab row overflows its column by
  19–37px, cutting a chip mid-glyph at the right edge, with no
  scroll-snap anywhere on the estate (0 snap rules in
  `c2-cssrules-summary.json`).
- **Why it matters:** a half-clipped label reads as a defect, not a
  scroll affordance; tiny rails (<40px of travel) invite accidental
  horizontal drags that do nothing.
- **Severity:** V3
- **Correction:** for the mock tab rows: `overflow-x-auto snap-x
  snap-mandatory` + `snap-start` per tab (mocks/`pr-page.tsx:65,120`
  strips), or `overflow-hidden` if the "more" chip already communicates
  continuation (the `mtab-more` class suggests it does — then just clip
  cleanly). Code-block rails are correct as-is.

## C2-07 — Reveal grammar at 390: single duration, no long-tail staging
- **Route+section:** `/` — scroll reveals (all sections)
- **Reference evidence:** `c2-enter-summary.json` (trident after-enter
  census: 12 CSS animations of **2400ms** staged SVG line-draws + 60
  load animations at 600ms — their fold draws for 2.4s),
  `c2-reveal-trident-home-390.json`
- **Harch evidence:** `c2-reveal-harch-home-390.json` (24 watched
  elements, ALL `0.65s` ease-harch, delays 0–220ms, median visible
  transition 298ms; stagger deltas 1.5–2.8s driven by scroll cadence)
- **Viewport:** 390×844
- **Description:** every Harch reveal is the same 650ms fade-up; the
  reference pairs its 600ms fades with a long-tail 2.4s staged draw on
  the hero diagram — mobile arrival has a headline moment.
- **Why it matters:** at 390 the first 2 screens are where a phone user
  decides; one staged long-tail element (line-draw / count-up) gives the
  fold a signature. Harch's hero DOES animate (canvas + typewriter —
  B2/B3 verified), so this is polish, not health.
- **Severity:** V3
- **Correction:** on the hero's console window at <lg, add one staged
  draw: the window's hairline border + findings rows via the existing
  `.draw-line` grammar (`globals.css:324`, 1.1s) triggered on
  `.is-in`, delays 0/300/600ms per row; everything else unchanged.

---

## Verified OK (no gap — do not re-litigate)
- **Runs accordion mechanics BEAT the reference:** Harch's open/cross-
  collapse animates via `grid-template-rows 0fr→1fr` **450ms
  cubic-bezier(.32,.72,0,1)** (measured: row-03 panel 0→183px while
  row-01 208→0, `c2-acc-summary.json` + `c2-acc-harch-runs03-*.png`);
  the reference's accordion swaps instantly (zero intermediate heights
  sampled, ~400ms response) — `c2-acc-trident-row-*.png`,
  `c2-acc-summary.json` trident rowHeightSamples.
- **Auto-advance PIN works on mobile:** tapped row 03 stayed expanded
  after 9.5s (> the 7000ms interval) — `runsPinnedAfter9s` in
  `c2-acc-summary.json`, frame `c2-acc-harch-runs03-pinned9s.png`.
  Kill-chain vertical stepper: 65px tabs, aria-selected flips, 300ms
  max-h expansion (`kill-chain.tsx:557-584`).
- **Drawer engine:** 300ms `cubic-bezier(.32,.72,0,1)` translate-slide,
  body scroll-lock ON, `inert` when closed, hamburger 3-bar morph,
  second open works, link-tap navigates, back leaves it closed
  (`c2-menu3-summary.json` open/close translate timelines;
  `c2-menu2-summary.json` afterNav/afterBack; reference: 380ms
  clip-path wipe `cubic-bezier(.22,1,.36,1)` — `c2-menu3-summary.json`
  trident clip samples 100%→0).
- **Tone-aware sticky header at mobile:** data-tone day↔night flips over
  night sections during the scroll walk, header always pinned y=0
  (`c2-enter-summary.json` headerWalk).
- **Page-enter choreography exists:** after tap-nav, 57 running
  animations at enter (650ms reveals + 750ms h-rise + 400ms bars —
  `c2-enter-summary.json`); back re-fires the cascade. Client-side
  transitions are app-like on both sites; no dead-enters.
- **No horizontal page scroll** at 390 on any audited route (rails are
  contained; `c2-inv-*.json`).
- **No bottom-anchored CTA on either site** — parity (sticky census in
  every `c2-inv-*.json`: headers only), so no Harch deficit.
- **Reveal health at 390:** 24/24 watched reveal elements reached
  opacity 1 during slow scroll (`c2-reveal-harch-home-390.json`
  revealed=24, withTimeline=17 within window) — no never-reveals.
- **Reference's own sub-44 interiors:** Trident's scaled mock nodes
  measure 6–39px at 390 (`c2-inv-trident-products_cloud-security-390.
  json`) — their glimpses have the same trade-off; not a Harch gap.

## Coverage
- Harch @390×844 (touch): `/`, `/solutions/enterprise`,
  `/solutions/startups`, `/platform`, `/platform/agents`,
  `/how-it-works`, `/guides`, `/writing`, `/contact` (tappable/rail/
  sticky inventories); home deep: menu (3 passes), accordions (runs +
  kill-chain), reveal timeline, press/CSS-rule censuses, page-enter,
  rail swipes. @320×568: menu + drawer + CSS-rule passes both sites.
- Trident @390×844 (touch): `/`, `/products/black-box-pentest`,
  `/products/cloud-security`, `/how-it-works`, `/solutions/enterprise`;
  home deep: menu (clip-path timeline + census), accordion rows, reveal,
  button profiles, CSS-rule censuses, page-enter. @320×568: menu both.
- Honest limits: CDP touch events do not hold `:active` or drive native
  touch-scroll — press feedback measured via stylesheet censuses
  (`:active` rule grammar) instead of runtime pixel-diffs; rail swipe
  verified via scrollLeft/wheel census (snap:none from computed styles).
  Runtime reveal classification (AT-REACH) per the skill's ground truth
  — 24/24 reached on Harch home.
- Evidence: **109 files** (33 JSON inventories/timelines + 76 PNG
  frames) under `evidence/C2/`.
