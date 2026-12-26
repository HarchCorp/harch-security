# GAPS REGISTER — AGENT B1 — Desktop visual-depth audit (chantier 142)

Agent: B1 (Team B — visual depth and assets). Viewports: 1920×1280, 1440×900,
1280×800 (depth system measured viewport-invariant — identical counts at all
three; every inventory below taken at 1440×900 unless noted). Reference:
https://trident.security (grammar only, never assets). Target:
https://harchsecurity.tech. All numbers from live Playwright sessions,
2026-12-26. Evidence root: `qa/chantier142/evidence/B1/`.

Builds on A1 (`registry/gaps-A1.md` — composition, heights, proportions,
hierarchy). Where A1 found the geometry gap, this register quantifies the
DEPTH system: layered surfaces, shadow families, gradients, object
illustration density, mock chrome, animated-depth character.

Severity: V1 = materially affects perceived quality; V2 = noticeable
section-level; V3 = micro.

---

## B1-01 — Hero background stack: 5 depth planes vs 3 (no tonal texture layers, no tall color plane, no vignette)
- **Route+section:** `/` — hero background stack
- **Reference evidence:** `b1herostack-trident-home-1440x900.json`, `b1depth-trident-home-1440x900.json`, `b1depth-trident-hero-1440x900.png`
- **Harch evidence:** `b1herostack-harch-home-1440x900.json`, `b1depth-harch-home-1440x900.json`, `b1depth-harch-hero-1440x900.png`
- **Viewport:** 1440×900 (stable at 1920×1280, 1280×800)
- **Description:** Trident stacks 5 full-bleed background planes before any
  content: (1) a 1440×2496px solid tonal color plane `rgb(10,66,188)` rising
  1394px above the hero, (2) a 2560×1296px image texture layer `tone.png`,
  (3) a second 2560×1296px image texture layer `ray.png`, (4) a 1440×1296px
  animated canvas, (5) a 1440×1102px z-index:1 overlay (vignette). Harch's
  hero background = 3 planes: canvas (1440×1169) + one radial wash div
  (`radial-gradient(760px 420px at 50% 26%, rgba(255,255,255,0.13), transparent 62%)`)
  + one 30deg sheen div (`linear-gradient(30deg, transparent 40%, rgba(255,255,255,0.05) 50%, …)`).
  Big abs layers ≥300px: 7 vs 4.
- **Why it matters:** The reference's hero reads as a lit scene — a color
  atmosphere, a tonal texture, a light direction, a living field, a framed
  vignette. Harch's reads as a canvas plus two faint washes; the mid-zone of
  the hero has no tonal body. This is baseline §4.5 #3 (hero depth layering),
  quantified.
- **Severity:** V1
- **Correction (tonal only, Harch's own assets):** Keep the canvas. Add two
  texture planes and a vignette, all in the paper/ink ramp:
  1. **Tone plane** — a 2560×1296px centered `div` behind the canvas (same
     geometry grammar as the reference's tone layer) filled with Harch's own
     dot-grid at low density: `background-image: radial-gradient(rgba(63,63,70,0.05) 1.1px, transparent 1.1px); background-size: 28px 28px` (ink-2 at 5%).
  2. **Ray plane** — one directional tonal band: `linear-gradient(115deg, rgba(255,255,255,0.07) 0%, rgba(255,255,255,0.02) 38%, transparent 60%)` on a 2560×1296 plane.
  3. **Vignette overlay** — full-hero `z-index:1, pointer-events-none` div:
     `radial-gradient(1200px 640px at 50% 30%, transparent 55%, rgba(16,16,20,0.05) 100%)` (ink at 5% edges).
  4. Promote one existing wash to a **tall tonal plane**: a 2400px-tall
     full-width div starting ~1000px above the hero with
     `linear-gradient(180deg, rgba(244,244,245,0) 0%, rgba(244,244,245,0.9) 100%)`
     (paper-2 ramp) — the reference's tall color plane, in paper tones.
  Never copy tone.png/ray.png — the grammar is "two texture planes + a
  vignette", the pixels must be Harch's.

## B1-02 — Hero floaters: 6 objects on 3 z-planes vs 2 objects on 1 plane; missing cut-line ring and light-elevation shadow families
- **Route+section:** `/` — hero floating objects
- **Reference evidence:** `b1depth-trident-home-1440x900.json` (zPlanes −10/1/1/2/2; shadows: 2px white ring ×3, `rgba(5,7,11,0.35) 0 18px 40px` ×2), `b1herostack-trident-home-1440x900.json`
- **Harch evidence:** `b1depth-harch-home-1440x900.json` (zPlanes: single z=20 ×2; shadows: `rgba(0,0,0,0.8) 0 38px 80px -16px`, `rgba(0,0,0,0.7) 0 32px 70px -18px`), `b1herostack-harch-home-1440x900.json`
- **Viewport:** 1440×900
- **Description:** Trident hero floats 6 objects across 3 depth planes: 2
  flanking chips (117×19, 55×19 — micro-elevation shadows
  `rgba(39,41,47,0.1) 0 1px 2px -1px, rgba(39,41,47,0.04) 0 1px 1px`), 1
  evidence card 224×162 and 1 score badge 368×112 (each `rgba(5,7,11,0.35) 0 18px 40px` + 2px white ring cut-lines), 1 polygon cluster 121×121+171×77 at
  z=−10. Harch: 2 cards (270×125, 218×125) both at the same z=20 plane,
  shadows `rgba(0,0,0,0.8) 0 38px 80px -16px` / `rgba(0,0,0,0.7) 0 32px 70px -18px` — 2× the reference's alpha, no rings, no negative plane.
- **Why it matters:** Depth layering is signalled by objects at *different*
  planes and by *different shadow classes*, not by two objects with the same
  heavy drop. Harch's floaters read as stickers; the reference's read as
  paper sheets in space. Composition counts are A1-02's; the depth
  *treatment* is missing here.
- **Severity:** V1
- **Correction (with A1-02's object set, tonal treatment):**
  - New floater shadow family (replaces the 0.7/0.8 alphas):
    `shadow-[0_18px_40px_-8px_rgba(16,16,20,0.18)]` for hero-adjacent
    cards; keep `0 40px 80px -32px rgba(21,20,18,0.35)` ONLY for the
    console window itself.
  - Cut-line ring on paper surfaces: `ring/shadow 0 0 0 2px rgba(16,16,20,0.06)`
    around each floater (the reference's 2px white ring, tonally inverted for
    light ground).
  - Micro-chips (2 flanking chips ≈56×100): `shadow-[0_1px_2px_-1px_rgba(16,16,20,0.1),0_1px_1px_rgba(16,16,20,0.04)]`.
  - The low polygon cluster goes to `z:-10` (a real negative plane below the
    canvas) at opacity 0.5, ink-2/35 fill.

## B1-03 — Hero console mock-chrome: flat night slabs + one heavy drop vs reference's translucent border + inset lit edges + layered app shell
- **Route+section:** `/` — hero console window (`components/mocks/console.tsx` live)
- **Reference evidence:** `b1console-trident-home-1440x900.json`, `b1console-trident-home-1440x900.png`
- **Harch evidence:** `b1console-harch-home-1440x900.json`, `b1console-harch-home-1440x900.png`
- **Viewport:** 1440×900
- **Description:** Trident's console window: 923×658 white surface with a
  **translucent hairline border** (`oklab(0 0 0/0.1)` 1px), 10px radius, and
  **no window drop shadow** — its depth comes from the surrounding app shell
  (a saturated blue ramp: shell `rgb(0,53,185)`, icon `rgb(27,74,192)`, active
  row `rgb(66,124,219)`, borders `rgb(62,111,216)`/`rgb(44,92,203)`) plus an
  **inset top highlight on the active nav row** (`rgba(255,255,255,0.16) 0 1px 0 inset`)
  and white/60 text opacities. Subtree: 40 els, 3 borders, 18 radii (6–10px),
  5 colored surfaces. Harch's console: 1340×697 night-2 slab, hard `nline`
  border, 5px radius, one heavy drop
  (`rgba(21,20,18,0.55) 0 48px 90px -36px`); inside 26 hard nline borders,
  35 flat night-tone surfaces, 40 radii (2–5px), 0 inset highlights, 0
  translucency, 0 z-usage. Source-level (`b1mocks-source-inventory.json`): 23
  mock files carry 24 arbitrary shadows — ALL in the single big-drop family
  (alpha 0.35–0.7), 0 inset, 0 ring, 0 backdrop, 0 gradient surfaces.
- **Why it matters:** The console is the product's hero object on every page.
  The reference's chrome reads as physical hardware (lit edges, translucent
  seams, layered shell tones); Harch's reads as flat slabs separated by dark
  lines. This is the single most leveraged craft fix in the mock system — it
  propagates to every page that embeds a console/terminal mock.
- **Severity:** V1
- **Correction (tonal, night-mode tokens):**
  1. **Window frame:** outer border `border-white/10` (translucent) on the
     night-2 window instead of full `nline`; keep radius 5–6px.
  2. **Active sidebar row:** `bg-white/[0.04]` + `shadow-[inset_0_1px_0_rgba(241,241,243,0.16)]`
     + `border-white/12` — the reference's lit-edge grammar in cream tones.
  3. **Inner elevated rows** (in-flight/finding rows): replace `border-nline`
     with `border-white/[0.08]` + `bg-white/[0.03]`; active/hot rows get the
     inset highlight too.
  4. **Window drop:** reduce to `0 40px 80px -32px rgba(0,0,0,0.45)`; the
     existing `0 48px 90px -36px rgba(21,20,18,0.55)` reads heavier than any
     reference window shadow.
  5. **Shell ramp:** give the console a 3-step night ramp instead of 2 flat
     tones — sidebar `bg-night`, main `bg-night-2`, elevated content
     `bg-night-3`, separated by the translucent white borders above (the
     reference's 5-step blue ramp translated to the night ramp).
  6. Radius grammar: window 6px → rows 3px → chips 2px (current 5/2/2 — close,
     keep).

## B1-04 — Shadow scale is ONE family (big soft drops, alpha 0.35–0.8) vs the reference's FIVE families (avg alpha ≈0.15)
- **Route+section:** system-wide; measured on `/` (hero, runs, CTA), `/platform/*`, `/solutions/*`, `/how-it-works`
- **Reference evidence:** `b1depth-trident-home-1440x900.json`, `b1prod-trident-products_cloud-security-1440x900.json`, `b1prod-trident-products_agents-1440x900.json`, `b1prod-trident-products_black-box-pentest-1440x900.json`
- **Harch evidence:** `b1depth-harch-home-1440x900.json`, `b1mocks-source-inventory.json` (10 distinct values, all one family), `b1prod-harch-platform_agents-1440x900.json`
- **Viewport:** 1440×900 (invariant across all 3)
- **Description:** The reference's measured shadow families: (1) ring halos
  `rgba(62,115,240,0.12) 0 0 0 4px` ×18 on cloud-security page; (2)
  micro-elevations `rgba(39,41,47,0.1) 0 1px 2px -1px` + `0 1px 1px 0.04` ×11
  (black-box); (3) ambient lifts `rgba(12,14,20,0.16) 0 24px 48px` ×4, `0 30px 60px`; (4) inset lit edges `rgba(255,255,255,0.16) 0 1px 0 inset` ×6;
  (5) tactile bases `rgb(201,208,221) 0 6px 0` + `rgba(12,14,20,0.14) 0 14px 24px` ×18 (agents page). Average alpha ≈0.15. Harch: 10 distinct
  values, all large drops (`0 10px 24px −14px …0.35` up to `0 48px 90px
  −36px …0.55`), average alpha ≈0.47 — heavy, uniform, one register.
- **Why it matters:** A shadow SYSTEM is scale: near objects cast small tight
  shadows, far objects cast large soft ones, active surfaces glow lit edges.
  One heavy family everywhere = every object sits at the same distance — the
  page loses its depth field even where objects exist.
- **Severity:** V1 (systemic; one token set, propagates everywhere)
- **Correction — define the tonal shadow scale in `globals.css` as named
  utilities (paper mode / night mode):**
  - `shadow-h-1` (chips, tags): `0 1px 2px -1px rgba(16,16,20,0.10), 0 1px 1px rgba(16,16,20,0.04)`
  - `shadow-h-2` (tactile object/card): `0 6px 0 rgb(228,228,231), 0 14px 24px rgba(16,16,20,0.14)` (paper-3 base + soft drop)
  - `shadow-h-3` (panel/elevated surface): `0 24px 48px -12px rgba(16,16,20,0.16)`
  - `shadow-h-4` (window/console): `0 40px 80px -32px rgba(21,20,18,0.35)` paper / `rgba(0,0,0,0.45)` night — replaces today's 0.5–0.8 alphas
  - `shadow-h-ring` (object halo): `0 0 0 4px rgba(16,16,20,0.06)` paper / `0 0 0 4px rgba(241,241,243,0.08)` night
  - `shadow-h-lit` (night active rows): `inset 0 1px 0 rgba(241,241,243,0.16)`
  Then sweep the mocks/hero/CTA to the right family per object class. The
  current 10 ad-hoc values collapse into these 6.

## B1-05 — Product-page object illustration density: 95 svg + 10 img per route vs 8–17 svg + 0 img
- **Route+section:** `/platform` + 5 platform children, `/solutions` + 4 children vs reference `/products` + 7 `/products/*`
- **Reference evidence:** `b1prod-trident-products_*-1440x900.json` (+`-top.png`), `b1prod-trident-solutions-1440x900.json`
- **Harch evidence:** `b1prod-harch-{platform_*,solutions_*}-1440x900.json` (+`-top.png`)
- **Viewport:** 1440×900
- **Description:** Page-total averages — reference product pages: **95.1 svg**
  objects, 10.4 img, 15.9 visible shadows, 120.8 abs elements per route
  (worst `/products/pentest`: 116 svg + 589 abs + 24 anims). Harch platform
  pages: 17.3 svg, 0 img, 5.8 shadows, 42 abs. Harch solutions children:
  **8.2 svg, 0 img, 1.0 shadow, 13.8 abs**. The reference's worst-to-best
  range is 9–289 svg; Harch's whole range is 8–21. Zero `<img>` assets site-wide vs reference's photos/renders on 7 of 8 product routes.
- **Why it matters:** The reference's product pages are illustrated catalogs —
  cutaway diagrams, exploded objects, isometric meshes — that is most of what
  "substance" means there. Harch's equivalents are typographic pages with
  mono-diagrams. (Reference `/solutions` hub is equally minimal — 2 shadows,
  0 svg — the hub is NOT the gap; the child pages are.)
- **Severity:** V1
- **Correction (tonal illustration grammar, per page):** Each platform child
  gets one composed focal object of ≥40 svg parts (cut lines, layered planes,
  labeled parts) in the 3-step ramp — ink `#101014` strokes/fills, ink-2
  `#3f3f46` mid-plane, paper-3 `#e4e4e7` fill planes on paper; night heroes
  invert (cream strokes, night-3 fills). Focal objects carry `shadow-h-2`
  (tactile base) or `shadow-h-ring`; supporting mini-objects at `shadow-h-1`.
  Density target: ≥60 svg parts per platform child, ≥40 per solutions child
  (the reference's floor, not its ceiling). No proprietary reference asset
  may be traced; the grammar (cut lines + layered planes + ring halo) is the
  spec. Images: replace with Harch's own night-console captures/mocks if
  raster is needed at all — 0 img is acceptable, flat 8-svg pages are not.

## B1-06 — Solutions hero-cards: CardShell is a flat white card (no shadow, no lit edge) — the fold object of 5 routes
- **Route+section:** `/solutions/startups|security-teams|engineering-teams|enterprise` — hero card (`components/mocks/hero-cards.tsx` CardShell)
- **Reference evidence:** `b1prod-trident-products_white-box-pentest-1440x900.json` (hero: 7 shadows, 36 svg, 12 abs), `b1prod-trident-products_pr-review-1440x900.json` (hero: 1 shadow, 38 svg, 3 abs)
- **Harch evidence:** `b1prod-harch-solutions_*-1440x900.json` (hero shadows 0 on 4 of 5 routes; `b1mocks-source-inventory.json` — CardShell carries no shadow class), `b1anim-harch-solutions_startups-1440x900.json`
- **Viewport:** 1440×900
- **Description:** Harch's four solutions fold visuals are CardShell:
  `rounded-[6px] border border-hairline-2 bg-white` — no shadow of any
  family, no ring, no lit edge. Measured hero totals: 0 visible shadows,
  0–1 svg, 5–6 abs on the routes. The reference's product heroes (the
  equivalent slots) run 1–19 hero shadows and 36–55 svg objects.
- **Why it matters:** The fold card is the first object the eye locks onto on
  these routes; a borderless-flat card on paper reads as a form, not an
  object — the page's first depth cue is absent. (A1-06/A1-12 already flag
  these routes' heading inversions; this is the object-level complement.)
- **Severity:** V1
- **Correction:** CardShell gets the tactile-object grammar (B1-04 tokens):
  `shadow-h-2` (`0 6px 0 rgb(228,228,231), 0 14px 24px rgba(16,16,20,0.14)`)
  + keep `border-hairline`; header strip `bg-paper-2/60` already exists — add
  a 1px bottom `border-hairline` (has it) and give the footer strip
  `bg-paper-3/40` to close the object. The inner content mini-objects (week
  strip, ledger rows, line-comment diff) each get `shadow-h-1` or a hairline
  inset — small objects must sit visibly ABOVE the card, not printed on it.

## B1-07 — Kill-chain: the diagram stage has no depth field (3 abs, 0 shadows, no glow layers) vs reference's 38-object lit stage
- **Route+section:** `/` — kill-chain night section
- **Reference evidence:** `b1depth-trident-kill-chain`… in `b1depth-trident-home-1440x900.json` (section `kill-chain`: 38 abs, glow shadow `rgba(157,182,255,0.85) 0 0 10px 3px, rgba(76,125,255,0.45) 0 0 26px 8px`, 2 radial glow gradients, `brightness(0.42) saturate(0.8)` floor filter, 7 anims), `b1depth-trident-kill-chain-1440x900.png`
- **Harch evidence:** `b1depth-harch-home-1440x900.json` (section `kill-chain`: 3 abs, 0 shadows, 2 gradients — grid + acid wash, 3 filters — 2× `drop-shadow(rgba(255,255,255,0.9) 0 0 6px)` node glows + `url(#kc-lit-glow)`), `b1depth-harch-kill-chain-1440x900.png`
- **Viewport:** 1440×900
- **Description:** The reference's kill-chain is a lit stage: an interactive
  DOM diagram with 38 absolutely-positioned objects, one glowing core node
  (10px + 26px layered glow), two radial light pools on the floor, and a
  brightness filter darkening the stage so lit objects pop. Harch's is a
  single static SVG (1440×376) whose lit nodes do carry 6px white
  drop-shadows — the node glow grammar is present — but there is no stage:
  no floor plane, no light pools beyond the two faint washes, no layered
  planes, 3 abs objects total.
- **Why it matters:** A1-03 specifies replacing the static SVG with an
  interactive DOM stage; without a depth-field spec that stage would land
  flat too. This entry is the depth treatment that A1-03's stage must carry.
- **Severity:** V2 (contingent on A1-03's rebuild; the depth spec is binding
  when it lands)
- **Correction (tonal night tokens):** Stage floor: `bg-night` slab with
  `filter: brightness(0.8) saturate(0.8)` on the floor plane only. Light
  pools: 2 radial gradients — `radial-gradient(560px 300px at 30% 40%, rgba(241,241,243,0.10), transparent 70%)` and `radial-gradient(820px 460px at 70% 60%, rgba(63,63,70,0.25), transparent 70%)`. Core node glow (layered, the
  reference's 2-step glow tonally): `0 0 10px 3px rgba(241,241,243,0.85), 0 0 26px 8px rgba(241,241,243,0.35)`. Lit secondary nodes keep the existing 6px
  white drop-shadow. Steps/grid below the stage keeps hairline borders.

## B1-08 — Standards band: the trust object zone has zero illustration, zero motion, no glint
- **Route+section:** `/` — standards band
- **Reference evidence:** `b1depth-trident-home-1440x900.json` (section `standards`: 3 svg, 33 abs, 1 gradient — glint sweep `linear-gradient(100deg, transparent 0%, rgba(76,125,255,0.85) 50%, transparent 100%)`, 2 anims incl. `trust-glint`, z-plane 10), `b1depth-trident-standards-1440x900.png`
- **Harch evidence:** `b1depth-harch-home-1440x900.json` (section `standards`: 0 svg, 6 abs, 1 hatch gradient, 0 anims, 0 z-planes), `b1depth-harch-standards-1440x900.png`
- **Viewport:** 1440×900
- **Description:** The reference's standards band carries a 400×240 trust
  object (3 svgs, 33 abs) with a periodic glint sweep across it at z=10. Harch's
  band: 35 elements total, 0 svg, 6 abs, one 45deg hatch texture, nothing
  animates.
- **Why it matters:** The band that claims "held to standards" is the trust
  gesture of the homepage; a static bordered card pair reads as a form (A1-05
  flags the composition; this flags the missing depth treatment of the object
  that should be there).
- **Severity:** V2
- **Correction (with A1-05's 800/400 recompose):** The 400×240 object is
  built in ink/paper (CSS/SVG diagram, Team B asset); it carries `shadow-h-ring`
  halo + `shadow-h-2` tactile base. Glint sweep, tonal: a 100deg
  `linear-gradient(transparent 0%, rgba(16,16,20,0.18) 50%, transparent 100%)`
  overlay animating across the object every ~6s (`@keyframes` translating the
  gradient plane −100%→100%, 1.2s duration) — the reference's signature
  "light passes over the object" moment in ink tones.

## B1-09 — Final CTA: reference gives its CTA the site's biggest window shadow; Harch's CTA has zero shadow treatment
- **Route+section:** `/` — final CTA band
- **Reference evidence:** `b1depth-trident-home-1440x900.json` (section `cta`: 1 shadow — `rgba(3,10,40,0.6) 0 40px 80px -30px`, 2 anims, 13 abs), `b1depth-trident-cta-1440x900.png`
- **Harch evidence:** `b1depth-harch-home-1440x900.json` (section `cta`: 0 shadows, 1 grid-line gradient, 0 anims, 4 abs), `b1depth-harch-cta-1440x900.png`
- **Viewport:** 1440×900
- **Description:** The reference closes the page by lifting the CTA panel on
  the largest shadow on the site (80px blur) with entrance animations. Harch's
  CTA (465px tall, composition matched per A1) is a flat night slab with a
  graph-paper texture and no shadow, no motion.
- **Why it matters:** The last fold is the page's closing gesture; the
  reference spends its deepest shadow budget there. Composition already
  matches — only the depth cue is missing. Cheap fix, high visibility.
- **Severity:** V2
- **Correction:** Night CTA slab gets `shadow-h-4` night variant:
  `0 40px 80px -32px rgba(0,0,0,0.45)` (Harch's own existing hero-console
  scale — the token already exists, just unapplied here); inner content keeps
  the existing grid-line gradient; add the existing `h-rise` entrance
  (0.6s, 8px) on the panel. No new tones.

## B1-10 — `/how-it-works`: object depth 8× below reference (49→6 shadows, 154→11 svg)
- **Route+section:** `/how-it-works` (all sections)
- **Reference evidence:** `b1prod-trident-how-it-works-1440x900.json` (page: 49 shadows, 8 gradients, 154 svg, 112 anims, 39 abs)
- **Harch evidence:** `b1prod-harch-how-it-works-1440x900.json` (page: 6 shadows, 4 gradients, 11 svg, 46 anims, 65 abs)
- **Viewport:** 1440×900
- **Description:** The reference's process page is its most object-dense
  interior route (49 shadows — tactile bases and rings across a 4412px staged
  narrative). Harch's is 13 text sections with one staged console (the anims —
  46 — are concentrated in the console mock).
- **Why it matters:** A1-07 prescribes merging the 13 equal sections into one
  staged narrative; that rebuild must carry object depth or it will be a tall
  flat page. This entry sets its depth floor.
- **Severity:** V2
- **Correction:** When the A1-07 staging lands: each step's visual object
  carries `shadow-h-2` or `shadow-h-ring`; the sticky plane alternates a
  paper object / night console every 2 steps (tonal rhythm); step objects
  ≥30 svg parts each. Floor: page totals ≥30 visible shadows across the
  staged section — currently 6.

## B1-11 — Runs section: animated-depth density 2× below reference (21 vs 41 running animations on the flagship section)
- **Route+section:** `/` — "runs at every step" section
- **Reference evidence:** `b1depth-trident-home-1440x900.json` (section `runs`: 41 anims — `rd-comet` ×8, `rd-draw` ×5, `rd-fade` ×12, `rd-pop`/`rd-blink`/`rd-row` ×3 each; 23 transforms), `b1depth-trident-runs-1440x900.png`
- **Harch evidence:** `b1depth-harch-home-1440x900.json` (section `runs`: 21 anims — `h-blink` ×9, `h-type/h-rise-sm` ×6, `h-ripple` ×3, `h-comet` ×1, `h-pop` ×1; 5–7 transforms), `b1depth-harch-runs-1440x900.png`
- **Viewport:** 1440×900
- **Description:** On the reference's flagship 2402px section, animation IS
  the depth system (0 shadows, 0 gradients — 41 running animations: comets
  traveling the loop, SVG paths drawing themselves, rows pulsing). Harch's
  1360px version runs 21, concentrated in the console (typewriter/blink) —
  the step plane itself has almost no animated depth.
- **Why it matters:** A1-01 rebuilds this section as a sticky two-plane
  staging; without the animation density spec it will still feel static.
- **Severity:** V2 (contingent on A1-01's rebuild)
- **Correction:** In the A1-01 staging: the left illustration plane carries
  the loop animation grammar — a `h-comet` traveling the full loop path
  (≥2 instances, 8–12s period), path `stroke-dashoffset` draws on step change
  (`h-draw`), active step node `h-pop` + `h-blink` dot; right step list rows
  get `h-row` highlight slide on activation. Target ≥35 concurrent running
  animations in section scope, matching the reference's per-100px density
  (1.7/100px vs Harch's 1.5 — the reference's density comes from the
  illustration plane, not the console).

## B1-12 — Hero animated-depth character: churn (5.4%/4.4% pixel-diff) where the reference drifts (0.5%) — motion is text-burst, not spatial
- **Route+section:** `/` — hero animated behavior (3 frames / 4s)
- **Reference evidence:** `b1anim-trident-home-1440x900.json` + `b1anim-trident-home-f{0,1,2}.png` (diff 0.52%→0.55% per 1.5–2s window; 9 anims; glint sprite moved +148px/−296px over 3.5s; canvas 1440×1296 drifting)
- **Harch evidence:** `b1anim-harch-home-1440x900.json` + `b1anim-harch-home-f{0,1,2}.png` (diff 5.37%→4.36% — 10× the churn; 11 anims; 2 cards bob dy 3/9px; churn source = console typewriter + blinking + dither canvas)
- **Viewport:** 1440×900
- **Description:** Both heroes are alive, differently: the reference moves
  LARGE SLOWLY (a glint crossing hundreds of px, a field drifting); Harch
  moves SMALL FAST (text typing, cursors blinking, dots flickering). The
  reference's depth impression comes from slow spatial drift at landscape
  scale; Harch's pixel churn is real but localized to the console.
- **Why it matters:** Animated depth ≠ animation quantity — it's motion at
  the scale of the scene. Harch has the console right and the scene wrong.
  (Measured as intensity proxy per skill §2, not a verdict.)
- **Severity:** V3
- **Correction:** With B1-01's tone plane: add a slow drift — the tone plane
  translates ±40px over 24s (`h-drift-slow`); floaters' bob periods stretch
  to 8–10s (currently ~2-3s, dy 3–9px); keep typewriter as-is (it is correct
  grammar for a console). Target hero diff% staying ~5% but redistributed:
  scene-scale drift up, console churn unchanged.

---

## Coverage and instruments
- Sessions: real Playwright navigations of both live domains, 2026-12-26.
  Homepage section depth ×3 desktop viewports ×2 sites (counts identical
  across viewports — the depth system is viewport-invariant); 8 reference
  product routes + /solutions + /how-it-works; 11 Harch routes (6 platform,
  5 solutions) + /how-it-works + /writing + /about; hero-stack probe;
  pseudo-element + visible-shadow probe (both sites: 0 pseudo-element depth
  — all depth is on real elements); console-window computed subtree dumps;
  mocks static source inventory; timed 3-frame/4s captures on 4 routes per
  site (32 frame PNGs).
- Evidence: 108 files under `evidence/B1/` (49 JSON, 59 PNG) —
  `b1depth-{site}-home-{vp}.json` (×6), section shots
  `b1depth-{site}-{hero,kill-chain,runs,notes,standards,cta}-1440x900.png`
  (×12), `b1herostack-{site}-home-1440x900.json` (×2),
  `b1console-{site}-home-1440x900.{json,png}` (×4), `b1pseudo-{site}-…` (×2),
  `b1chrome-{site}-…` (×2), `b1mocks-source-inventory.json`,
  `b1prod-{site}-{route}-1440x900.json` + `-top.png` (×23 routes),
  `b1anim-{site}-{route}-1440x900.json` + f0/f1/f2 PNGs (×8 routes).
- Instruments: `b1_common.py` (harness + depth-inventory JS with
  Tailwind-dormant-shadow filtering), `b1_depth_home.py`, `b1_hero_stack.py`,
  `b1_pseudo_probe.py`, `b1_chrome_probe.py`, `b1_console_dump.py`,
  `b1_mocks_source.py`, `b1_products_depth.py`, `b1_timed_hero.py`.

## Not gaps (measured, matched or better — do not re-litigate)
- **Notes/lab-notes section:** Harch 17 gradients (12 scanline + dot grid) +
  51 abs objects vs reference 12 gradients + 29 abs — Harch EXCEEDS the
  reference's depth treatment here.
- **Ways-in card depth:** both sites 0 shadows / 0 gradients on the ways-in
  section — the reference also keeps these cards flat (depth parity;
  A1 already matched the card grid geometry).
- **Interior hero motion:** reference product/solutions heroes measured
  0.0% pixel-diff over 4s (static); Harch's `/platform/cloud` runs 40
  animations (1.43%/0.03%), `/solutions/startups` canvas animates (0.15–0.25%)
  — Harch interior heroes are MORE alive than the reference's, not less.
- **Solutions hub:** reference `/solutions` is equally minimal (2 shadows,
  0 svg) — both hubs are text-led; no depth gap at the hub level.
- **Hero console shadow existence:** Harch's console does carry a window
  shadow (0 48px 90px −36px 0.55) — the grammar exists; B1-03 corrects its
  weight and inner surfaces, not its presence.
- **Kill-chain node glow:** Harch's SVG nodes already carry 6px white
  drop-shadow glows — node-level glow grammar is present; B1-07 addresses the
  stage-level light pools it lacks.
- **Hero gradients:** Harch hero carries 2 gradient washes where the
  reference carries 0 on real elements (its tonal depth is image layers —
  B1-01): Harch is not "missing gradients"; it's missing texture planes.
- **Document/section heights, heading scale, card grid parity:** owned by A1;
  not re-measured here.
