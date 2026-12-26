# REGISTRY B2 — Mobile depth-system gaps (chantier 142)

Agent B2 — mobile visual DEPTH and asset specialist (390×844 dsf=2 + 320×568
real touch sessions, iPhone UA). Reference = https://trident.security,
acceptance = https://harchsecurity.tech. Every claim cites a file under
`qa/chantier142/evidence/B2/`. Central instruments: the mock-proportion
ledger `evidence/B2/b2-mock-scale-ledger.json` (25 route rows), the
per-route depth inventories `b2-depth-*.json`, the timed animation probes
`b2-anim-*.json` (3 frames, 0.9s apart, + canvas-luminance sampler), the
hero floating-plane probe `b2-hero-floating-390.json`. Scripts:
`b2_common.py`, `b2_depth_inventory.py`, `b2_mock_ledger.py`,
`b2_anim_probe.py`, `b2_depth_summary.py` (all under `scripts/`).

**The measured reference grammar (how Trident keeps depth at 390):**
1. **Scaled glimpses, never reflows.** The full desktop mock ships at
   natural size (1600×1000) and is *scaled* into the fold — 0.21 @390 /
   0.17 @320, `origin-top-left`, inside a ~350px-wide overflow-hidden strip.
   Rendered mock height lands at 0.21–0.47vh on every audited route that
   carries a hero mock.
2. **Retained art planes.** The hero keeps a 390×2196 depth layer + two
   2560×884 bitmap planes (tone.png / ray.png) at mobile — full art, not
   re-composed gradients; mid-page keeps object images (3–11 per section).
3. **Retained micro-depth.** 9 shadow-carrying elements in the hero (inset
   top-highlights on buttons, ring dots), 3 visible z-indexed layers
   (text col z-2, chip strip z-2 riding the mock, top glow z-1), radial
   gradients on kill-chain (red/blue at 0.4–0.55 alpha), 12 gradients incl.
   repeating scanlines on notes, `trust-glint` on the about band.
4. **Deliberate simplification.** The hero CANVAS is `display:none` at 390
   — life at mobile comes from looping keyframe anims where they matter
   (runs section: 41 running at 390, `rd-comet/rd-draw`; solutions heroes:
   `segSweep` 5.2s loops) and from static richness elsewhere.

Harch's mobile depth today: animated full-bleed canvases (home, /platform,
/platform/black-box — genuinely alive, Δ10–25 luma) + 2 gradient hero planes
on home only; interior heroes drop their one depth plane below lg; mocks
reflow at natural scale (0.3–1.94vh, zero scale transforms on any audited
route); several home sections are prop-less walls.

**Mock-proportion ledger (rendered mock height ÷ viewport):**

| route | Trident | Harch |
|---|---|---|
| `/` hero mock @390 | 211px = **0.25vh** (scale 0.21) | 930px = **1.10vh** (natural) |
| `/` hero mock @320 | 168px = **0.29vh** (scale 0.17) | 1103px = **1.94vh** |
| products/solutions heroes @390 | 380/400/222/231 = 0.26–0.47vh | platform: 555–770 = 0.66–0.91vh; solutions: 297–361 = 0.35–0.43vh |
| worst Harch hero | — | /platform/black-box: canvas 1225px (1.45vh) + mock 744px (0.88vh) in one 1226px hero |

---

## B2-01 — Homepage `/` hero — the reference's mobile mock grammar is SCALE, Harch's is REFLOW
- **Route+section:** `/` — hero console (extends A2-02 with the grammar + numbers)
- **Reference evidence:** `b2-mock-trident-home-390x844.json` (hero 922px; glimpse: natural 1600×1000 scaled **0.21**, `origin-top-left` → 338×211 = 0.25vh, strip container overflow-hidden), `b2-mock-trident-home-320x568.json` (scale **0.17** → 268×168 = 0.29vh; hero 894), `b2-depth-trident-home-390x844.json` (hero planes: 390×2196 depth layer + 2× 2560×884 art planes), `b2-mock-trident-home-390x844-fold.png`
- **Harch evidence:** `b2-mock-harch-home-390x844.json` (console window 290×930 = 1.10vh, scale none, crop none), `b2-mock-harch-home-320x568.json` (window 220×1103 = **1.94vh**, hero 1666), `b2-depth-harch-home-390x844.json` (planes: halo + haze gradients + 288×946 window; census sh=3), `b2-mock-harch-home-390x844-fold.png`
- **Viewport:** 390×844, 320×568
- **Description:** Trident ships the FULL desktop mock at natural size and
  scales it into a cropped strip — the phone sees a dense glimpse of 1600px
  of art in 211px. Harch reflows the same mock to column width and renders
  it naturally (930px @390, 1103px @320): every internal block (findings
  rows, stacked report columns, status bar) becomes real mobile height.
  Scale keeps richness AND caps height; the reflow keeps neither.
- **Why it matters:** the mock's height IS the fold's depth budget; at 320
  the console alone consumes two viewports before the CTA is reached.
- **Severity:** V1
- **Correction:** below lg, wrap `ConsoleApp hero` in the glimpse grammar:
  render the mock at its desktop layout width (≥1200px, sidebar visible)
  inside an `overflow-hidden` strip h≈200–210px @390 (≈170px @320), with
  `transform: scale(0.21–0.25); transform-origin: top left`. Keep ≥lg
  exactly as-is. Hero @390 then lands ≈700–750px (text col 435 + strip
  ~211 + padding — inside A2-02's ≤950px target, leaner than the
  reference's own 922) with the mock visibly richer than today's reflow.
  No color change — pure geometry.

## B2-02 — Homepage `/` hero — zero visible floating depth planes at mobile
- **Route+section:** `/` — hero (evidence cards / chips)
- **Reference evidence:** `b2-hero-floating-390.json` (Trident hero @390: 3 visible z-indexed layers — text col z-2, a 390×132 chip strip z-2 riding the mock's bottom edge, top glow z-1)
- **Harch evidence:** `b2-hero-floating-390.json` (Harch hero @390: **0** visible z-indexed elements — the two `z-20` evidence cards are `hidden xl:block`, `components/home/hero-cards.tsx:63,85`)
- **Viewport:** 390×844 (same at 320)
- **Description:** the reference's fold keeps three depth PLANES (text over
  glow over mock-with-chips); Harch's fold at mobile is two planes (text,
  mock) — the evidence cards that give the desktop hero its floating
  layered look vanish entirely below xl, and nothing replaces them.
- **Why it matters:** overlapping planes are the cheapest depth cue a
  phone has; the reference spends one on the fold, Harch spends none.
- **Severity:** V2
- **Correction:** below lg, show ONE floating card — the finding card —
  overlapping the glimpse strip from B2-01: ~72% card width, top-right
  offset −28px, keeping its existing shadow (`0_38px_80px_-16px_rgba(0,0,0,0.8)`),
  border `#26262b`, and the 7s bob. The open-findings card stays
  desktop-only (one plane is enough at 390; zero is not).

## B2-03 — `/platform/*` heroes — mocks at natural scale up to 0.91–1.45vh, no glimpse grammar anywhere
- **Route+section:** `/platform/black-box`, `/platform/agents`, `/platform/code-review`, `/platform/white-box`, `/platform` (hub)
- **Reference evidence:** `b2-mock-trident-products_white-box-pentest-390x844.json` (mock 380px = 0.45vh), `b2-mock-trident-products_cloud-security-390x844.json` (400px = 0.47vh), `b2-mock-trident-products_black-box-pentest-390x844.json` (hero carries 5 scaled mocks, scales 0.22–0.89; 23 shadows), `b2-depth-trident-products_cloud-security-390x844.json` (hero sh=8 gr=2 pos=26)
- **Harch evidence:** `b2-mock-harch-platform_black-box-390x844.json` (hero 1226px = full-bleed canvas 1225px (1.45vh) + engagement mock 350×744 (0.88vh) stacked), `b2-mock-harch-platform_agents-390x844.json` (mock 770px = 0.91vh), `b2-mock-harch-platform_code-review-390x844.json` (742px = 0.88vh), `b2-mock-harch-platform-390x844.json` (canvas 839px = 0.99vh), `b2-mock-harch-platform-320x568.json` (black-box @320: hero 1333, canvas 2.35vh), `b2-mock-*-fold.png`
- **Viewport:** 390×844, 320×568
- **Description:** `glimpses=0` on every Harch route in the ledger — no
  mock on the entire platform estate is scaled or cropped; each renders at
  natural column scale. The black-box hero is the worst fold on the
  estate: a 1225px canvas section carrying a 744px mock. The reference's
  same-named page carries five scaled mocks (scales 0.22–0.89) through
  its 6603px hero section and never lets one exceed 0.47vh rendered.
- **Why it matters:** every platform fold reads as a long scrolling
  document instead of a layered product surface; the mock pushes the
  hero's CTA a full screen away (black-box) or half a screen (agents,
  code-review).
- **Severity:** V1
- **Correction:** apply the glimpse strip to platform hero mocks below
  lg: `overflow-hidden` strip h≈300–380px + `transform: scale(0.45–0.5);
  origin-top-left` on the mock (agents 770→~350px visible, code-review
  742→~340, white-box 555→~280). For `/platform/black-box`: keep the
  night canvas full-bleed but crop the engagement mock to a ~360px
  strip with a bottom fade (`linear-gradient(transparent → bg-night)`);
  target hero ≤ ~900px @390. Tonal: fades use existing `--color-night`
  stops, no new colors.

## B2-04 — `/solutions/*` heroes — natural-reflow mocks + a whisper-quiet canvas strip
- **Route+section:** `/solutions/{engineering-teams,enterprise,security-teams,startups}`
- **Reference evidence:** `b2-mock-trident-solutions_enterprise-390x844.json` (mock 222px = 0.26vh), `b2-mock-trident-solutions_startups-390x844.json` (231px = 0.27vh), `b2-anim-trident-solutions_startups-390x844.json` (52 looping `segSweep` 5.2s anims at 390), `b2-anim-trident-solutions_enterprise-390x844.json` (`segPacket` 3.2s loop)
- **Harch evidence:** `b2-mock-harch-solutions_enterprise-390x844.json` (mock card 350×342 = 0.40vh, natural; canvas strip 348×178), same shape for the other three (`b2-mock-harch-solutions_*.json`: mocks 297–361px), `b2-anim-harch-solutions_*.json` (canvas Δ0.3–1.7 luma, 0 CSS anims in hero)
- **Viewport:** 390×844
- **Description:** the solutions heroes are the closest Harch comes to the
  reference's mock discipline (0.35–0.43vh) — but achieved by REFLOWING a
  small card rather than scaling a rich one, and the paired hero's
  `HeroCanvas` strip (348×178, `page.tsx:183` fixed h) drifts at Δ0.3–1.7
  luma: technically alive, perceptually static. The reference's
  equivalents run visible looping segment sweeps.
- **Why it matters:** the hero strip is the page's only moving depth; at
  Δ<2 luma it reads as a dead image, and the mock card carries no crop
  grammar to fall back on.
- **Severity:** V2
- **Correction:** (a) scale, don't reflow: render the solutions mock card
  at ~700px wide and `scale(0.5) origin-top-left` inside a ~170px strip —
  the same glimpse grammar, denser artifact; (b) make the canvas strip
  read alive at arm's length: one looping acid-tone segment sweep
  (~5s, reduced-motion safe) on the existing path scene, amplitude ≥ the
  reference's visible `segSweep`.

## B2-05 — Homepage `/` — the flat walls: ways-in, runs, kill-chain, about band carry no depth props at 390
- **Route+section:** `/` — sections 02 (ways-in), 04 (kill-chain), 06 (runs), 10 (about band)
- **Reference evidence:** `b2-depth-trident-home-390x844.json` — sec02: 3 object **images** + 24 positioned layers + 5 transforms; sec04: 2 radial gradients (rgba(255,90,72,.55) / rgba(220,230,255,.4)) + `breathe`/`run` keyframe anims + a 0.27-scaled diagram; sec06: 22 transforms + **41 running anims** (`rd-comet`, `rd-draw`) + 4 images; sec10: 30 transforms + 1 object image + `trust-glint`
- **Harch evidence:** `b2-depth-harch-home-390x844.json` — sec02: sh=0 gr=0 tr=0 imgs=0 svg=0; sec04: 1 gradient, 0 shadows (loops present: `h-ping`/`h-pop`); sec06: 5 transforms, 21 anims (incl. the infinite `h-comet`/`h-ripple`/`h-blink` — half the reference's 41), **0 images** vs 4; sec10: 2 transforms, 0 images; section shots `b2-depth-harch-home-390x844-sec{02,04,06,10}.png` vs `b2-depth-trident-home-390x844-sec{02,04,06,10}.png`
- **Viewport:** 390×844
- **Description:** mid-page Harch sections are depth-prop deserts: the
  ways cards are paper rectangles with zero shadows/gradients/images
  (the reference ships 3 raster illustrations in the same band); the
  kill-chain figure strip and finding panel have one gradient between
  them; the runs section runs 21 anims (its infinite comet/ripple loops
  are real and good) but carries zero object images where the
  reference's rail runs 41 anims over 4 illustrated stations; the about
  band has 2 transforms and no object where the reference has 30
  transforms, 1 object image and a glint.
- **Why it matters:** composition fixes (A2-03/04/06) remove height; this
  entry is what to ADD so the sections read layered, not merely shorter.
- **Severity:** V2
- **Correction (mobile-native, all in existing tokens):** (a) ways cards:
  1px inset top-highlight (`inset 0 1px 0 rgba(255,255,255,0.16)`-class
  cue in paper tones) + the existing `bg-dots` corner crop behind each
  illustration block; (b) kill-chain: retain the two radial glows behind
  the diagram (acid `rgba(...acid,0.4)` / ink `0.55` alpha, 60% radius)
  and keep the open stage's `h-blink` running; (c) runs: give the
  accordion's open step the reference's station-object grammar — the
  existing `bg-dots`/scope-card object blocks at ~120px, riding the
  step's evidence (folds into A2-03's open-body swap); (d) about band:
  the A2-06 trust-grid rebuild brings the object image — add the
  `trust-glint` equivalent (a 100deg `rgba(ink,0.2)` linear sweep) on
  the lead card.

## B2-06 — Interior light heroes — the only depth plane is `hidden lg:block`
- **Route+section:** all `/solutions/*` + `/platform/*` light heroes (paired/split/compact variants)
- **Reference evidence:** `b2-depth-trident-products_white-box-pentest-390x844.json` (hero sh=7, gr=1, pos=12 — layered at 390), `b2-mock-trident-home-390x844.json` planes (2560×884 art planes retained at mobile)
- **Harch evidence:** `components/page.tsx:62,133,208` — the `bg-dots-paper` dotted field is `hidden lg:block` in all three light hero variants; `b2-depth-summary.json` hero rows (solutions heroes: sh=0, gr=0–6, pos=5–6)
- **Viewport:** 390×844, 320×568
- **Description:** every Harch light hero deletes its single decorative
  plane (the masked dot field) below lg, leaving paper + text + mock.
  The reference RETAINS its art planes at 390 (they ARE its mobile depth).
- **Why it matters:** the light heroes read as flat walls at the fold
  precisely where the reference reads layered.
- **Severity:** V2
- **Correction:** make the dotted field visible below lg with a
  re-centered mask (the responsive-visual-qa skill's rule: a
  right-anchored mask on a full-width panel reads as a corner blob):
  `mask-image: linear-gradient(to top right, black 8%, transparent 58%)`
  re-anchored to the mock's right edge, opacity 0.4 (vs 0.55 desktop).
  Keep it `pointer-events-none` and excluded from height.

## B2-07 — `/platform/cloud` — the only hero that is fully static at 390
- **Route+section:** `/platform/cloud` — hero (split variant)
- **Reference evidence:** `b2-anim-trident-products_cloud-security-390x844.json` + `b2-depth-trident-products_cloud-security-390x844.json` (its analogue hero: sh=8, gr=2, pos=26; the page's next section runs 23 anims, 7 images at 390)
- **Harch evidence:** `b2-anim-harch-platform_cloud-390x844.json` (frame diffs **[0.0, 0.0]** — pixel-identical hero across 1.8s; canvases=[] in hero; census anims = `h-ping`/`h-breathe`, not visible in the fold region), `b2-mock-harch-platform_cloud-390x844.json` (mock 350×255, natural), frames `b2-anim-harch-platform_cloud-390x844-f{0,1,2}.png`
- **Viewport:** 390×844
- **Description:** cloud is the one split hero whose fold has no canvas,
  no visible loop and no floating plane — a static paper + small mock.
  Every other Harch hero is measurably alive (home Δ23–37, /platform
  Δ16.7, black-box Δ25.5); this one measures dead.
- **Why it matters:** the cloud page is the platform's flagship
  path-hunting story; its first mobile impression is the flattest on
  the estate.
- **Severity:** V2
- **Correction:** below lg give the split hero the night-hero depth
  grammar: a full-bleed `HeroCanvas` (the `cloud attack-path` variant
  already exists for the hub) behind the mock strip at h≈420px with the
  existing ink `rgba` beam tones — OR, if the light hero is kept, apply
  B2-06's visible dot field + a `segSweep`-class 5s loop on the
  attack-path mock's drawn route. Either way the fold must move.

## B2-08 — Narrow 320×568 — mock ratios explode where the reference self-adjusts
- **Route+section:** whole estate (mock scale discipline worst case)
- **Reference evidence:** `b2-mock-trident-home-320x568.json` (glimpse 168px = 0.29vh; scale drops 0.21→0.17 automatically), `b2-mock-trident-products_black-box-pentest-320x568.json` (top mock rendered 137px = 0.24vh)
- **Harch evidence:** `b2-mock-harch-home-320x568.json` (console 1103px = **1.94vh**), `b2-mock-harch-platform_black-box-320x568.json` (canvas 1332px = 2.35vh), `b2-mock-harch-solutions_enterprise-320x568.json` (mock 415px = 0.73vh), `b2-mock-harch-platform_cloud-320x568.json` (285px = 0.5vh)
- **Viewport:** 320×568
- **Description:** the reference's scale grammar self-adjusts at 320
  (scale factor is strip-width ÷ mock-width, so the glimpse shrinks with
  the viewport). Harch's natural reflow does the opposite: the console
  grows 930→1103px against a 568px viewport (1.10→1.94vh) — every
  column-inch lost becomes mock height gained.
- **Why it matters:** the narrow-phone fold is the worst case of the
  estate; B2-01/B2-03's strips must be verified at 320, not only 390
  (acceptance: rendered mock ≤0.35vh at 320 on every hero).
- **Severity:** V2
- **Correction:** the scale/crop grammar from B2-01/03 is inherently
  320-safe (recompute scale per strip: `stripW/mockW`); add a hard
  `max-height` + bottom fade fallback for any mock still taller than
  0.5vh at ≤360px.

## B2-09 — `/solutions/*` heroes — the mock window is a shadowless flat card
- **Route+section:** `/solutions/{engineering-teams,enterprise,security-teams,startups}` — hero mock card
- **Reference evidence:** `b2-depth-trident-products_white-box-pentest-390x844.json` (its analogue hero holds 7 shadow-carrying elements at 390)
- **Harch evidence:** `b2-mock-harch-solutions_{*}-390x844.json` — hero mock unit on all four routes: `rounded-[6px] border border-hairline-2 bg-white overflow-hidden`, **shadow: NONE**, while the platform mocks carry `0_18px_50px_-30px`-class soft shadows (`b2-mock-harch-platform_{agents,code-review,black-box}-390x844.json`)
- **Viewport:** 390×844
- **Description:** the four solutions hero mocks are the only window
  mocks on the estate without the soft drop shadow — a bordered white
  card lying flat on paper. The home console (`0_48px_90px_-36px`) and
  every platform mock have the lifted-window cue; these four don't.
- **Why it matters:** it's Harch's own grammar applied inconsistently;
  the cheapest depth cue on the page is simply missing at the fold.
- **Severity:** V3
- **Correction:** apply the platform mock shadow token to the four
  hero mock cards (`shadow-[0_18px_50px_-30px_rgba(16,16,20,0.4)]`,
  the existing `PageMock` token at `components/page.tsx:331`), plus
  B2-04's scaled-glimpse strip — a scaled, shadowed window reads as an
  object, not a box.

---

## Verified OK (no gap — do not relitigate)
- **Home hero depth planes retained:** halo + haze gradient divs live at
  390 (`b2-depth-harch-home-390x844.json` gr=2) — the reference's
  equivalent is its 2196px depth layer; both folds carry a lit field.
- **Home hero canvas ALIVE at mobile — richer than the reference:** Δ10.3
  luma, frame diffs 23–37 (`b2-anim-harch-home-390x844.json`); the
  reference `display:none`s its hero canvas at 390
  (`b2-mock-trident-home-390x844.json` canvases[0].display='none').
  Harch's mobile-native animated field is a legitimate depth decision,
  not a defect.
- **Notes section gradients:** 16 gradient-carrying elements @390 vs the
  reference's 12 — matched or better.
- **Solutions hub figure:** 350×318 with a real shadow (ledger unit) —
  the closest any Harch mock comes to the reference discipline.
- **No horizontal scroll** on any audited route at 390/320 (`hScroll:false`
  in every `b2-depth-*.json`).
- **Mid-page loop systems run at mobile:** the runs section runs the
  infinite `h-comet`/`h-ripple`/`h-blink` and kill-chain the `h-ping`
  at 390 (`b2-depth-harch-home-390x844.json` sec04/06 anims;
  `globals.css:486–493` — all infinite) — sustained motion EXISTS; the
  gap to the reference is density (21 vs 41) and object images, not
  presence.
- **Mock census shadows on platform mocks** (agents/code-review/black-box
  windows carry 18–50px soft shadows at 390) — the shadow grammar exists;
  the missing half is scale.

## Coverage
- Harch @390×844 (dsf=2): `/`, `/solutions`, 4× `/solutions/*`,
  `/platform`, 5× `/platform/*` — depth inventories + hero folds.
  @320×568: `/`, `/solutions/enterprise`, `/platform/black-box`,
  `/platform/cloud`.
- Trident @390×844: `/`, 3× `/products/*` (black-box, white-box,
  cloud-security), `/how-it-works`, 2× `/solutions/*` (enterprise,
  startups). @320×568: `/`, `/products/black-box-pentest`.
- Instruments: depth inventories (computed style census per section —
  shadows/gradients/transforms/z-index/backdrop/opacity/text-shadow/
  pseudo-gradients/canvases/positioned/running-anims + hero plane
  stack), mock-proportion ledger (natural vs rendered vs viewport +
  glimpse detection), timed 3-frame animation probes (element frames +
  canvas luminance sampler + CSS anim census), hero floating-plane
  probe. 280 evidence files; PNG shots: 57 anim frames, 125 depth
  initial/section shots, 25 hero folds.
