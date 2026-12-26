# GAPS REGISTRY — AGENT A3 — CHANTIER 142
Editorial composition & cross-page consistency. Viewports: 1280×800 + 1440×900
primary, 768×1024 secondary. Reference = trident.security measured live;
acceptance site = harchsecurity.tech. Every entry cites evidence under
`evidence/A3/`. Severities: V1 breaks the design system, V2 a real
composition gap vs the reference, V3 polish/consistency. No V1 found: the
estate's editorial architecture (container 1280, reading columns, exhibit
system, seam bands) is fundamentally sound — the gaps are scale, ramp and
consistency refinements.

---

## A3-01 — Editorial reading type scale 24–29% smaller than the reference
- **route+section**: `/writing/*` (4 essays) + `/guides/*` (4 guides) — `.read-body` paragraphs
- **ref evidence**: `evidence/A3/editorial/trident-blog-{pkgconf-env-shell-injection,oracle-bounds-mismatch-vault-freeze,cisco-cucm-rce}-desktop.json` — body serif **21px / 34.02 lh 1.62** in a 680px column; `trident-resources-{ai-penetration-testing,cloud-attack-path-analysis}-desktop.json` — Geist **22px / 33 lh 1.5** in a 740px column
- **harch evidence**: `evidence/A3/editorial/harch-writing-*-desktop.json` + `harch-guides-*-desktop.json` — Archivo **17px / 30.26 lh 1.78**, columns 672px / 640px; pStyles identical on all 8 routes (`app/globals.css:786` `.read-body{font-size:1.0625rem}`)
- **viewport**: 1440×900, 1280×800, 768×1024 (same on all three)
- **description**: At near-identical measures (CPL 65–75 both sites) the reference sets editorial text at 21–22px; Harch sets it at 17px. The reference's long-form pages read as larger, calmer, more confident type; Harch's read as interface-size text — visibly lighter pages for the estate's most text-heavy routes.
- **why**: Reading size is the primary "sense of substance" signal on editorial pages; the reference deliberately spends vertical space on bigger glyphs where Harch spends it on line-height (1.78 vs 1.5–1.62).
- **severity**: **V2**
- **correction**: `.read-body` → `1.1875rem` (19px) with `line-height:1.65`; narrow the columns to hold the measure: essays `max-w-[37.5rem]` (600px → CPL ≈ 71), guides `max-w-[36rem]` (576px → CPL ≈ 68). Keeps both sites inside the 65–75 comfort band while matching the reference's apparent text scale.

## A3-02 — /how-it-works breaks the interior seam grammar (3 of 4 tone seams unbanded)
- **route+section**: `/how-it-works` — night hero strip → paper body; paper-2 → mid night section (`"what one bug can reach"`, `app/how-it-works/page.tsx:234`); night → paper-2
- **ref evidence**: `evidence/A3/drift/trident-ref-heroes.json` — reference `/how-it-works` carries 2 page64 bands
- **harch evidence**: `evidence/A3/drift/harch-how-it-works-{desktop,laptop,tablet}.json` — bands=1 (only the ClosingCta band); seams analysis: 3 light↔dark transitions with NO band; all 12 sibling interior routes: 3–4 page64 bands, **zero** missing (`harch-solutions-*`, `harch-platform-*`)
- **viewport**: 1440×900 (same at 1280×800, 768×1024)
- **description**: Every solutions/platform interior bridges each light↔dark transition with the 64px brick-dither PixelBand; `/how-it-works` cuts three of its four tone changes as hard color edges. One page in the estate breaks the seam grammar its siblings keep.
- **why**: The seam band is the estate's signature transition (decoded in chantier 139–140); a hard color cut on this route reads as an unfinished reconstruction, exactly the class of seam defect PixelBand was built to close.
- **severity**: **V2**
- **correction**: In `app/how-it-works/page.tsx`, insert the page-size PixelBand at the three tone seams using the exact invocations proven on `/solutions/startups` (`brick="var(--color-night)" ground="var(--color-paper)"` for dark-below, `brick="var(--color-paper-2)" ground="var(--color-night)"` for dark-above — see `app/solutions/startups/page.tsx:129,152`).

## A3-03 — Article heading ramp compressed (h1≈h2) with an h3 hole
- **route+section**: `/writing/*` + `/guides/*` — hero h1, `.sec-title` h2, `.read-body h3`
- **ref evidence**: Trident blog ramp **64 / 36 / 24** px (ratios 1.78, 1.5), resources **64 / 32 / 20** (2.0, 1.6) — `evidence/A3/editorial/trident-blog-*-desktop.json`, `trident-resources-*-desktop.json` `ramp`
- **harch evidence**: `evidence/A3/editorial/harch-writing-*-desktop.json`, `harch-guides-*-desktop.json` `ramp` — h1 **54.4px**, h2 **44.64px**, h3 **20px** (ratios **1.22**, **2.23**); `app/globals.css:655` `.sec-title{font-size:var(--text-h2)}`, `:796` `.read-body h3{font-size:1.25rem}`
- **viewport**: 1440×900, 1280×800
- **description**: Harch's section titles (44.6px) nearly rival the article title (54.4px) — the h1 barely wins. Below h2, nothing exists between 20 and 44.6px: every sub-headline jumps 2.23×. The reference steps 1.5–1.8× per level.
- **why**: The h1/h2 collision flattens page hierarchy (sections compete with the masthead); the h2/h3 hole forces sub-topics to either inflate into sections or shrink into body text.
- **severity**: **V2**
- **correction**: Give the reading room its own ramp instead of reusing the marketing `--text-h2`: `.sec-title` → `2rem` (32px), hero h1 → `clamp(2.6rem,4vw,3.9rem)` (≈58px at 1440), `.read-body h3` → `1.375rem` (22px). Resulting ratios ≈ 1.8 / 1.45 — the reference's own stepping, in Harch's tokens.

## A3-04 — Essay reader vs guide reader: two sets of numbers for one pattern
- **route+section**: `/writing/*` body grid vs `/guides/*` body grid (contents rail + reading column + hero right column)
- **ref evidence**: n/a (internal consistency)
- **harch evidence**: `evidence/A3/editorial/harch-writing-*-desktop.json` (rail **232px**, column x=416 w=672, hero grid `724px 420px`) vs `harch-guides-*-desktop.json` (rail **240px**, column x=424 w=640, hero grid `744px 400px`); `components/reading/essay.tsx:225` (`lg:grid-cols-[232px_...]`, `:182` `_420px`) vs `guide.tsx:266` (`[240px_...]`, `:216` `_400px`)
- **viewport**: 1440×900, 1280×800 (below lg both stack)
- **description**: The two readers share one visual system (sticky numbered TOC rail left, reading column right, hero card right) but measure it twice: rail 232 vs 240, column 672 vs 640, hero card 420 vs 400. Cross-page drift of 8–32px in a repeated pattern.
- **why**: Repeated-defect doctrine (precision skill §4): the same component pattern rendered at two widths is one component fix away from estate-wide consistency.
- **severity**: **V3**
- **correction**: Pick one set — rail `240px`, reading column `max-w-[40rem]` (640px) for both readers; hero right column `400px` for both (the specimen's 420px → 400px). If essays keep a longer measure deliberately, document it as a rule; unmeasured variance is the defect.

## A3-05 — Essays lose their TOC below lg; guides keep a disclosure
- **route+section**: `/writing/*` contents rail at 768×1024
- **ref evidence**: `evidence/A3/editorial/trident-blog-*-tablet.json` (rails=0 — reference drops its rail at tablet too, so tablet TOC loss is *reference-legal*; the defect is Harch's own cross-family inconsistency)
- **harch evidence**: `harch-writing-*-tablet.json` rails=0 (rail `hidden lg:block`, `essay.tsx:226`) vs `harch-guides-*-tablet.json` rails=0 but `<details>` disclosure renders (`guide.tsx:275–283` `details lg:hidden` "12 sections")
- **viewport**: 768×1024
- **description**: On tablet the guide reader degrades gracefully (numbered TOC becomes a disclosure); the essay reader degrades to nothing — no way to navigate a 10k-px essay by section on a 768px screen.
- **why**: Same estate, two navigation behaviors for the identical pattern; tablet is the reading-with-coffee viewport where a TOC matters most.
- **severity**: **V3**
- **correction**: Port the guide reader's `<details>` disclosure into `essay.tsx`'s aside (same `lg:hidden` pattern), keeping the "Contents" kicker.

## A3-06 — Code exhibits lack the reference's copy control
- **route+section**: `/writing/*` + `/guides/*` — `figure.exhibit > pre.code-block`
- **ref evidence**: `evidence/A3/editorial/trident-code-chrome.json` — reference block code: language label row + **"Copy code"** control above the block, transparent bg, mono 14px
- **harch evidence**: `evidence/A3/editorial/harch-writing-anatomy-of-an-idor-desktop.json` `codeBlocks` — IBM Plex Mono **13px**, night plate, `exhibit-cap` carries the label but no copy affordance (`essay.tsx:106–118`)
- **viewport**: 1440×900
- **description**: Harch's exhibit chrome shows "Exhibit NN — caption" + language, but no copy interaction; reference code carries one. Also 13px vs reference 14px mono.
- **why**: A copy affordance is cheap utility credibility for a security shop whose exhibits are meant to be reproduced (fictional-but-real-shape payloads).
- **severity**: **V3**
- **correction**: Add a mono "copy" control in the `exhibit-cap` right slot (alongside the lang label) with a `navigator.clipboard` handler + `Copied` state; optionally `.code-block` font-size `.875rem`.

## A3-07 — Exhibits never break the measure; the reference's hero figures do
- **route+section**: `/writing/*` — hero + body figures
- **ref evidence**: `evidence/A3/editorial/trident-blog-cisco-cucm-rce-desktop.json` `figures` — hero figure **1000px wide vs 680px column (1.47×)**, aspect 1.6/1, rounded 6px, border; body figures at 1.0×
- **harch evidence**: `harch-writing-*-desktop.json` `figures` — all exhibits at **672px = 1.0× column**; hero media = 420px specimen card (0.63×); `harch-guides-*` same at 640px
- **viewport**: 1440×900
- **description**: The reference opens its strongest articles with a wide breakout figure that deliberately exceeds the measure — a signature editorial gesture. Harch's essays confine every figure to the column; the hero's specimen card is narrower than the text.
- **why**: Composition variety inside a disciplined grid (1.0× + occasional 1.4× breakout) is what makes an editorial system feel composed rather than templated. The writing hub's dither plate already bleeds right (`app/writing/page.tsx:105`) — the gesture exists in the estate, just not in the articles.
- **severity**: **V3**
- **correction**: Allow one designated breakout exhibit per long essay (e.g., the first diagram after the hero): width ≈ 1.35–1.45× the reading column, bleeding toward the container's right edge while the caption strip keeps the column's left edge — `figure.exhibit.wide{margin-inline: calc(50% - 33rem)…}` or a `lg:-mr-[calc(...)]` negative bleed, mirroring the hub plate.

## A3-08 — Hub card grammar has no visual layer
- **route+section**: `/writing` featured plate + 3-col cards; `/guides` manual rows
- **ref evidence**: `evidence/A3/editorial/trident-blog-desktop.json` — 2-col **570px image cards**: 356px 1.6/1 cover image, serif h3 32px `max-w-[30ch]`, 60ch clamped excerpt, date row
- **harch evidence**: `harch-writing-desktop.json` (cards 567px text-only, CPL 46) + `harch-guides-desktop.json` (manual-row text rows); `app/writing/page.tsx:131` 3-col text grid
- **viewport**: 1440×900
- **description**: The reference's editorial index leads with imagery; Harch's hubs are text-only (writing: text cards; guides: bordered rows). Not a defect of pattern — a gap in the card grammar's visual layer (asset richness is Team B's count; the composition slot is A3's).
- **why**: The index is the shop window; the reference's covers make the writing section feel like a publication, Harch's like a sitemap.
- **severity**: **V3**
- **correction**: Reserve a 1.6/1 cover slot in the writing hub's featured plate (already dither-plate based) and per-card small plates (dither/art plates, not photos — identity-safe), keeping the text hierarchy identical.

## A3-09 — Dismissed with rulings (recorded so they are not re-litigated)
- **a) Editorial footer entry is a hard light→night cut, no band**: reference articles do exactly the same (gap 0, no band on both sites — `editorial/*-desktop.json` `footer`). Match, not gap.
- **b) Platform hero variance (stack night / stack light / split) page-by-page**: the reference's own products family runs 90/96/108px centered + one 776/420 split (`drift/trident-ref-heroes.json`); Harch's per-page variants mirror that grammar (comments in `components/page.tsx:64–68` cite the measured pages). Not drift.
- **c) 3–6px radii on night mockup windows**: window chrome, not card grammar — marketing cards are uniformly radius 0 (`drift/harch-*-desktop.json` `cards`). Not drift.

---

**Counts**: 8 actionable gaps (3×V2 — A3-01 type scale, A3-02 seam grammar, A3-03 heading ramp; 5×V3 — A3-04…A3-08), 3 rulings recorded. Evidence: 57 editorial JSONs + 204 editorial captures, 40 drift JSONs + 13 drift captures, 1 reference-heroes JSON, 1 code-chrome JSON. The drift map: `evidence/A3/harch-consistency-map.json` (13 routes × 3 viewports, per-route hero/column/cards/seams, 9 drift entries).
