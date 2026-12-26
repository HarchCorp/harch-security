# CHANTIER 143 — THE MISSING ELEMENTS, RECREATED

**Directive: study the reference, identify the visual components, product
demonstrations, technical interfaces, diagrams, interactive sections,
research presentations, trust elements and design features Harch's site is
missing — then recreate them from scratch: original designs, original
illustrations, content consistent with our actual capabilities and identity.
Reach the reference's level of visual richness, polish, detail and product
presentation quality — without copying its brand or assets. Not limited to
decorative illustration: technical demonstrations, vulnerability findings
with evidence, attack-path visualizations, product interfaces, technical
workflows, research showcases.**

The reference material: eight live screenshots of trident.security (the
uploads IMG_2195–IMG_2202), analyzed one by one, plus the chantier 142.1
comparison data. What the screenshots actually show:

| screenshot | the reference element |
|---|---|
| IMG_2195 | the research section — featured post with an embedded **benchmark widget**: a five-row model leaderboard, segmented bars, fractions and percents ("runs that ended in a confirmed flaw, of 44"), plus a three-article row |
| IMG_2196 | the runs walkthrough — numbered accordion **+ node-graph diagram carrying real integration logos** (GitHub, Bitbucket, AWS, GCP, Azure, K8s, Linear, Jira) and a "Blocked at install / DEPENDENCY GUARD" alert card |
| IMG_2197/8 | the attack-path hero — a **numbered five-stage band (01 INTERNET → 05 DATA)** over the annotated attack path (host, POST route, proof-of-concept marker, app.py:48, PR #212, EC2 instance, terraform file, YOUR DATA) |
| IMG_2199 | the three-pillar band — **isometric dithered cube illustrations** in selection frames (had a Harch answer since chantier 138) |
| IMG_2200 | the product dashboard mockup floating in the hero with callout cards (has a Harch answer since chantiers 136/142) |
| IMG_2201/2 | the PLATFORM and SOLUTIONS mega-menus — one icon tile per item (has a Harch answer in the nav's own signal-dot glyph vocabulary) |

What Harch was missing, measured in chantier 142.1: **glyph-level technical
density** — the reference's homepage carries 109 SVGs to Harch's 44; its
small meaningful marks ride every surface. Harch's depth was built from
planes, shadows and composition; the reference builds it additionally from
dozens of small marks that each name a thing.

## What was built

### 1. The technical mark alphabet — `components/fx/glyphs.tsx`

Eighteen mono-weight marks in one design language: square terminals,
hairline strokes, one pixel accent each, drawn in `currentColor` so every
tone context inherits automatically. Every mark has a job — a mark names a
thing (a probe, a vault, a retest loop) the way an engineering drawing names
a part. No decorative shapes. The full alphabet: map, probe, window,
endpoint, branch, cloud, retest, vault, packet, scope, key, git, globe,
hex, terminal, users, route, lock.

### 2. Where the alphabet rides (the density work)

| surface | the marks it gained |
|---|---|
| kill-chain | the **stage rail** — the reference's own numbered band (01 internet / 02 web app / 03 api / 04 code+cloud / 05 data), five equal cells each carrying its glyph, acid-lit when the active story-step touches the stage; **plus in-diagram node marks** riding each node's label line, dim when quiet, bright when the story touches it |
| runs | every tool chip carries its mark (crawler→probe, dns→globe, github→git, aws→cloud, kubernetes→hex…); the active pipeline card carries its **provider row** (github · gitlab · bitbucket / web · api · flows / aws · azure · gcp · k8s / tracker · editor · mcp) |
| runs mobile | the quiet grammar — below sm the open body carries the one-line caption instead of the paragraph, and the incident as **one ruled line** (severity mark + result · value); measured: the mobile band drops 1734 → **1604px** against the reference's 1378 |
| lab notes | the bench (below) + the research cards' per-article marks (users for the IDOR essay, key for SSRF, git for dependency confusion) |
| proof band* | the accordion rows and the "what every finding carries" list — requests→probe, impact→vault, origin→git, fix→branch, retest→retest |
| ways-in* / status band* | the five numbered ways-in rows and the three-column status items carry their marks |
| /status | all twelve track items (attack engine→probe, proof format→key, scope→scope, pilots→users, cloud graph→cloud, merge gate→branch, dependency guard→hex…) |
| /how-it-works | each station's domain line carries its mark (connect→key, map→map, prove→probe, fix→branch, retest→retest) |
| /report | the three "one story, several surfaces" cards (terminal, endpoint, probe) |
| /writing | all eight article cards — the same per-article grammar the homepage lab notes carry |
| /guides | the five field-guide rows (probe, retest, cloud, scope, git) |
| /platform | the four ways-in accordion rows (probe, window, branch, cloud) |

*components marked * are chantier-124–138 legacy exports not currently
rendered on any route (see §5, the honest record).

### 3. The bench — `components/home/bench.tsx`

The reference's research section embeds a benchmark widget: a leaderboard
of models ranked by "runs that ended in a confirmed flaw." Harch cannot
publish that comparison — it would be an invented performance claim. What
the lab does own, and shows exactly, is the discipline every candidate
passes. So the bench is the funnel, in two tiers, every number derived from
`canon.ts`:

- **The bar**: 07 candidates raised → 05 reported (reproduced with proof
  from a clean session, 71%) + 02 dropped (never reproduced, never
  counted, 29%).
- **The five reported**: 03 closed (fix landed · retest passed) + 01
  reopened (a later change undid the fix) + 01 open (fix awaited · retest
  armed) — one segmented state strip, the severity bar's own grammar.
- Footer: "Retests 12 run · 11 passed — the failed replay is the reopen,
  not a doubt." and the honesty line: "Illustrative — Meridian is a
  fictional target · the discipline is the product."

### 4. The evidence already standing (from earlier chantiers, kept)

The reference's other element types all had Harch answers before this
chantier — recorded here so the recreation ledger is complete:
attack-path visualization (kill-chain circuit, chantier 142), the
findings-with-evidence interface (FindingDetail's reproduction/network/
analysis tabs), the report product (/report's shell — five case files,
filterable, keyboard-walkable), the workflow (/how-it-works' five stations),
the dithered isometric illustrations (ways-cards, chantier 138), the
dashboard mockup with floating cards (hero, chantiers 136/142), the
mega-menu glyph vocabulary (nav's 3×3 signal-dot marks).

## Verification (all on the local dev server, production retest below)

- typecheck clean, `next build` clean (31 routes generated).
- **31/31 sitemap routes HTTP 200**; console-error sweep clean on 19 routes.
- No horizontal overflow at 390 on the seven changed pages.
- Stage rail: five cells ≈240px each at 1440, no label truncation (DOM-measured).
- Provider row renders under the active card only ("web · api · flows"
  under LIVE APPS at step 01) — the design intent.
- Incident line at 390: "result · 214 endpoints in scope" fits, no clipping.
- The bench: correct canon arithmetic verified in DOM (05/07 71%, 02/07 29%;
  chips 03/01/01; retests 12 · 11 — matches `canon.ts` L33-36 and L702).
- **SVG density: home 44 → 78**; /status 19; /how-it-works 30; /platform
  31; /report 15; /writing 13; /guides 14.
- Mobile runs band 1734 → 1604px; desktop runs band unchanged at 2549px.
- GPG identity resolved against the live git history:
  `Vitalcheffe <amineharchelkorane5@gmail.com>` (the korane spelling),
  key `6B0C32919F1F6EEA`, `Good signature` verified on HEAD before
  committing.

## The honest record (what this chantier did NOT close)

1. **Home SVG count 78 vs the reference's 109** — 72% of the reference's
   count. The remaining delta is glyph-level marks inside the hero's
   floating cards and micro-label rows; density is now a deliberate
   gradient, not a cliff.
2. **The kill-chain band is still taller** than the reference's (1504 vs
   1160 at 1440) — but it now carries the stage rail, the node marks, the
   PR-fix branch and the proof chip; height bought with content, not
   padding.
3. **Copy volume** — the home still says ~30% more per scroll than the
   reference; the mobile caption change removed ~130px of it on the runs
   band alone, but the full paragraph still serves sm+.
4. **Five orphaned components** (ProofSection, StatusStrip, TrustBar, Faq
   in `sections.tsx`; WaysIn in `ways.tsx`) are chantier-124–138 legacy
   exports rendered on no route — their stories moved to /report, /status
   and the solutions pages. The glyph edits made to them this chantier are
   inert until they are re-wired or the files are retired in a cleanup
   chantier; they are dead weight, not defects on the live site.
