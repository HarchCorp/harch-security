# CHANTIER 186 — ROLLOUT BRIEF (read fully before touching any file)

## Mission
The Harch Security site (Next.js 16 App Router, all static, warm paper + ink design) has a new
interaction engine (chantier 186, committed). The home page is the reference implementation.
Your job: wire the SAME living layer into your assigned pages so every page carries roughly
10–15 distinct, real interactions — while keeping 100% of existing copy, sections, SEO
(JSON-LD, canonicals) and the visual grammar intact.

Hard rules:
1. NEVER invent facts, clients, prices, metrics, testimonials. Use only copy already on the page.
2. NEVER delete or rewrite existing sections/copy. You ADD interaction, restructure only where told.
3. The design grammar: warm paper bg, ink (near-black) accent, mono micro-labels, hairline borders,
   IBM Plex Mono / Archivo / Space Grotesk. No new colors. No blue anywhere (the blue era is over).
4. All primitives are mobile-safe and reduced-motion-safe ALREADY. Do not add raw animations
   yourself; use the primitives.
5. `npx tsc --noEmit` must pass and `npm run build` must pass after your work.
6. Touch ONLY the files in your scope. Never run git commit/push (the orchestrator ships).
7. After editing, run a build; if a page of yours fails, fix it before finishing.

## The fx library — exact APIs (all under components/fx/)

All are client components; pages using them may need `"use client"` at top IF the page adds
event handlers directly. Server pages can import client components freely (no handler needed).

- `Magnetic` — components/fx/magnetic — `<Magnetic strength={5} scale><Btn .../></Magnetic>`
  wraps CTAs/buttons; strength px of pull (3–6), scale=true adds subtle grow. Wrap ONE button.
- `Tilt` — `<Tilt max={4} glare className="h-full">...</Tilt>` — 3D lean on pointer. Use on
  feature cards, max 3–6°. Wrap must fill height (`h-full`) when cards are in stretched grids.
- `SpotlightGrid` + `SpotCard` — grid container gets `<SpotlightGrid className="grid ...">`,
  each bordered card gets `SpotCard` class-carrying wrapper (it renders a div, so put your
  existing card classes INSIDE, or use SpotCard as the card itself). Cursor-tracked warm field.
- `Parallax` — `<Parallax speed={-26} zoom={0.01}>` — scroll-linked drift (px of travel over a
  viewport pass; negative = up). Use on floating chips/plates over photos, max |speed| 30.
- `Marquee` — `<Marquee speed={60} gap={48} reverse pauseOnHover>{items}</Marquee>` — infinite
  strip; each item a flex-none span. Good for keyword/framework/proof strips.
- `Accordion` — `<Accordion items={[{ q: "...", a: "..." }]} tone="paper"|"night" />` — replace
  existing FAQ markups (extract the q/a from the current page, keep the text EXACTLY).
- `Tabs` — `<Tabs tabs={[{ id, label, panel: <div>...</div> ]} tone="paper" dense />` — animated
  indicator; use for multi-format/multi-surface explanations.
- `BeforeAfter` — `<BeforeAfter before={<div className="absolute inset-0 ...">} after={...}
  labelBefore="..." labelAfter="..." initial={55} className="aspect-[16/9]"/>` — drag comparison.
  Children must be absolute-inset plates.
- `FlipCard` — `<FlipCard front={<div className="h-full ...">} back={...}/>` — hover flip (tap on
  touch). Both faces must fill (h-full). Use sparingly (definition cards, at most 2-3 per page).
- `HoverVideo` — `<HoverVideo src="/media/video/loop-*.mp4" poster=".../loop-*-poster.webp"
  caption="..."/>` — poster that wakes on hover. Available videos: loop-datacenter, loop-fiber,
  loop-keyboard, loop-serverroom, loop-systemtwo.
- `CopyChip` — `<CopyChip value="exact text to copy" label="copy"/>` — click-to-copy with morph.
  value MUST be real text shown on the page (a rule, an email, a hash you computed with python
  hashlib and verified — never an invented hash).
- `Constellation` — `<Constellation tone="paper"|"night" density={26} linkDist={130}
  className="h-full"/>` — interactive dot lattice; cursor repels nodes. Height via parent.
- `TextSplit` — `<TextSplit text="..." step={55} delay={0} by="words" as="h2"/>` — word-rise
  headline reveal. For display/H2 headings only.
- `DrawIn` — `<DrawIn dur={1600}><PathScene className="..."/></DrawIn>` — strokes draw on view.
  Wrap ANY atlas scene instance (ReconScene, PathScene, VerifyScene, MergeScene, OrbitScene from
  components/fx/atlas-scenes).
- `Ticker` — `<Ticker items={["...", ...]} interval={2200}/>` — rotating inline line. For lists
  of short truths (e.g. "web apps", "APIs", ...). 3–6 items max.
- `StatRing` — `<StatRing value={100} label="..." sub="..." size={124} tone="paper"/>` — animated
  ring+counter. value must be a real product truth stated on the page or a standing rule
  (100% findings carry proof / closure by retest). Never invent numbers.
- `Carousel` — `<Carousel label="mono kicker" itemClass="!w-[min(78vw,320px)]">{cards}</Carousel>`
  — drag/snap rail with arrows + progress hairline. Cards keep their own classes.
- `CountUp` (existing) — `<CountUp to={3} pad={2} suffix="%"/>` — odometer. Only real numbers.
- `Scramble` (existing) — `<Scramble text="..." trigger="hover" duration={420}/>` — hover-glyph
  resolve for mono labels/chips. NEVER trigger="view" on CTAs.
- `Corners` (existing) — registration marks for plates.
- `StickyStack` — `<StickyStack gapClass="space-y-8">{[card1, card2]}</StickyStack>` — pinned
  card deck for step-by-step stories (only where a long vertical list of plates exists).
- Existing scenes also: `SituationPath` (fx/situation-path), `HeroCanvas`, `SignalField`,
  `ScatterField`, `PixelField`, `Dial`, `Arm`, `MockTabs`, `AdvanceBar`, `useAutoAdvance`,
  `AsciiWordmark`, `Wordmark`, `PhotoFrame`, `PhotoCredit`, `VideoLoop`, `PixelBand`.

## Section rail (global)
The layout already renders `SectionRail` (right-edge dots). For it to appear, mark top-level
page sections: `<section id="sec-unique" data-rail-section="short label">…</section>`. Add ids
for the 4–8 major sections of each page. The rail only shows ≥1100px wide viewports.

## The reference — READ THESE FILES FIRST
- components/home/hero.tsx (ticker + magnetic + parallax + hint chip)
- components/home/stats-band.tsx (CountUp + StatRing + Ticker band)
- components/home/statement.tsx (SpotlightGrid + Tilt + DrawIn + TextSplit)
- components/home/attack-drawn.tsx (hover rail rows, DrawIn, Parallax chip inside plate)
- components/home/evidence.tsx (CopyChip, DrawIn, Ticker of questions)
- components/home/report-compare.tsx (BeforeAfter typographic plates)
- components/home/industries.tsx (Carousel)
- components/home/sections.tsx (equalized cards, Scramble chips, night Constellation)

## Interaction menu (aim 10–15 per page; pick what fits, never force)
1. TextSplit on the page H1/display heading
2. Magnetic on every primary/secondary CTA (max 2-3)
3. Ticker on a mono "truth line" (existing list items)
4. DrawIn on every atlas scene on the page
5. SpotlightGrid+SpotCard on every card grid
6. Tilt on 1–3 hero feature cards (not every card)
7. CountUp/StatRing ONLY if real numbers exist on the page
8. Accordion replacing static FAQ lists (keep text exact)
9. Tabs for multi-view content (e.g. formats, surfaces, deployments)
10. Marquee for keyword/framework strips
11. CopyChip on any rule/principle/email the page states
12. Carousel on card rails >3 items
13. Parallax on floating chips over photos (inside plates)
14. FlipCard on 2–3 definition/proof cards if a natural front/back exists
15. HoverVideo instead of a static photo plate where a video exists for the subject
16. BeforeAfter where a before/after story exists (report, fix, cloud estate)
17. Section rail ids + labels on major sections
18. Corners/tick registration marks on feature plates

## Styling rules
- New CSS: prefer NONE. If unavoidable, append to app/globals.css at the end, comment
  "/* chantier 186 — <page> */" and follow existing patterns (CSS vars, not raw colors).
- Classes available: pill-tag, kicker, atlas-card, media-frame, duo-tint, duo-img, photo-scrim,
  glass, glass-strong, glass-dark, offer-card, compliance-chip, num-badge, rail-photo, btn/btn-hero
  families, tick (registration marks), display-1/2, text-ink/-2/-3, bg-paper/-2/-3, night…
- If a page becomes "use client", keep all metadata/JSON-LD by leaving those in the same file
  (Next allows "use client" pages with exported metadata? NO — metadata cannot export from a
  client page. If the page has `export const metadata`, DO NOT add "use client" to that file.
  Instead extract interactive bits into a components/<family>/...tsx client child. Check first:
  if the page file already has handlers/"use client", metadata lives elsewhere (layout or via
  generateMetadata in a server parent). VERIFY with grep how current pages handle it.)

## Definition of done (per page)
- 10+ distinct interactions wired, all content intact
- tsc 0 errors, build green
- No blue anywhere, no invented facts, no broken layouts
- Sections have rail ids

Report at the end: per page — the list of interactions added, files touched, any concern.
