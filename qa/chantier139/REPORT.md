# CHANTIER 139 — FULL-SITE REVERSE ENGINEERING & RECONSTRUCTION

**Directive: not another small improvement cycle — a deeper, broader
reverse-engineering operation. Treat trident.security as the primary design
and interaction specification.**

This chantier rebuilt the decode → reconstruct → compare loop at the level
of the reference's OWN generated geometry, applied it to the signature
system the whole site rides on, and pushed the result through three signed
rounds to production.

---

## 1. The reference inventory (37 routes, live, 1440×900)

Four parallel recon agents inventoried the full route tree (`.inv.json` +
`.type.json` + full-page PNG per route, under the workspace evidence base):

- **Products (8)**: hub + web-app / black-box / white-box / pentest /
  cloud / pr-review / agents. Four hero families (blue-centered,
  dark-centered, light-centered, light-split); h1 76–108px display fw400,
  ls −4.5%; the mockups are real DOM (46–156 interactive elements inside
  framed windows, not raster).
- **Solutions (10)**: hub + cloud / web-app / soc-2 / banks / enterprise /
  fintech / healthcare / hipaa / startups. SPLIT heroes with a canvas art
  panel (~800×310, slow animation on /cloud: 270 pixels changed over 7s);
  every subpage: 6-card grid → 4-step process → comparison cluster → navy
  band → 1094–1151px matrix → FAQ → CTA.
- **Research/company (12)**: blog (serif design language, canvas charts in
  articles), resources + 5 long-form guides (8k–9.3k docH, comparison
  tables, sticky TOC, `<details>` FAQ), about, demo (form), enterprise,
  partner (90px h1), government (own 3-field DS: night/paper/cobalt).
- **Misc (7)**: integrations, attack (the numbered-tabs interactive demo,
  93 int / 70 gfx), compare, security (the does/never table), privacy,
  terms (sticky numbered TOC), one blog article in full.

## 2. The temporal recon

Timed captures (t0 / t2s / t5s / t10s) on the reference homepage, scroll
videos (30fps), hover states, and the dividers decoded only after
scrolling (their `d` attributes populate on intersection — static
full-page stitches show them empty). Top folds are static on 6 of 8
probed routes; /solutions/cloud steps a canvas every few seconds; the
homepage's motion is field drift + the dither transitions.

## 3. The signature system decoded (the chantier's core finding)

The reference's homepage is bridged at EVERY section seam by a **160px
dither band**, and its interior pages by a **64px divider** — the DOM
transcription:

| | homepage seam | interior divider |
|---|---|---|
| height | 160px | 64px |
| solid row | 40px of the exiting color | none |
| bricks | 80px SVG, 2 rows of 40px blocks, widths 40–440 (53 segments, viewBox `-1920 0 5280 80`) | 2 rows of 32px blocks, widths 32–736 (33+35 segments, viewBox `0 0 4096 64`) |
| ground | the LIGHT side's color | the ENTERING side's color |
| orientation | solid flush against the dark side; `scaleY(-1)` when the dark side follows | bricks at top, flush with the exiting side |

Harch had **empty 160px spacers** at every seam (DOM-verified: `gfx=0`,
empty innerHTML). That gap — the reference's single most visible systemic
signature — is now closed:

- `components/fx/pixel-band.tsx` — `PixelBand`, the measured
  transcription of both patterns (deterministic, SSR-safe).
- **7 seams rebuilt on the homepage** (night→paper-2 ×4, paper→ink→cream,
  cream→night).
- **17 seams across the 9 product/solutions pages** (the 64px "page"
  divider) + the shared `ClosingCta` carries its own entry seam (inherited
  by every route using it).

## 4. The homepage bands rebuilt

1. **Hero field** — the halftone mosaic at ~2× base alpha (full coverage,
   not a corner patch), the halo behind the headline, a fan of secondary
   diagonal streaks, corner vignette; the dashboard gains the
   integration-banner row (the reference's "Linear is connected" moment →
   Harch's tracker-connected sentence + filled action + plain opt-out);
   headline second line lifted to bright silver.
2. **The three ways cards** — the flat checkerboard art replaced by
   gradient-faced isometric objects (the depth the reference has), the
   dither now riding as texture; soft pooled shadows, ambient particle
   fields, the ghost cube, the reader's focus halo, the gate's halo, the
   pass-marks above the merged line; corner crop-ticks on every frame,
   bullet squares before every title.
3. **The runs band** — the chantier's second find: the upgraded
   `RunsSection` (5-step accordion + pipeline card + incident strip) was
   **orphaned dead code**; the homepage still rendered the old `WaysIn`.
   The swap landed the reference's actual grammar: source nodes → glowing
   hub → surface cards, the comet on the active route, tool chips per
   step, the structured incident strip (source/why/result + severity
   tag), the red branch from hub to incident. VLM stacked verdict:
   accordion / expanded state / body / chips / diagram / incident —
   **all equivalent**.
4. **The CTA band** — 465px tall (the reference's own 464), its edges
   carried by the PixelBand seams, the ink accent rising through the
   paper ahead of the cream band, the cream exiting through bricks into
   the night footer.

## 5. Before/after evidence (workspace `qa-139/`)

Band-montage pairs (reference above, Harch below, viewport-aligned after
scroll — the honest method: full-page stitches don't fire reveal
animations): `cmp-hero2.jpg` (hero: "comparably rich — most visible
remaining difference is directional streak softness"), `cmp-ways3.jpg`
("comparable craft overall: yes"), `cmp-runs5.jpg` (accordion/diagram/
chips/density — match), `cmp-cta2.jpg` (near-equivalent), `cmp-gap1.jpg`
(the seam itself), plus the mobile trio and the production captures.

Animation evidence: `evidence/home139.webm` (30fps, the full homepage
scroll through all 7 seams) + `evidence/home139-contact.jpg`.

## 6. Interaction & QA record

- `tsc --noEmit` 0 · production build **40/40 static**.
- **23 routes return 200** (full sweep).
- Console: **0 errors** across the 7-route sample (dev) and the
  production spot-checks.
- Mobile 390px: no horizontal spill (top + full scroll), the three
  mobile captures clean (`evidence/m139-*.png`).
- Production verified live: `harchsecurity.tech` 200, the dither markup
  in the served HTML (`crispEdges` ×2), and the seam VLM-confirmed on
  production: *"the dither band is present — dark bar dissolving into
  light via irregular chunky brick protrusions — reads clean and
  intentional."*

## 7. Commits (all GPG-signed, verified on GitHub)

| sha | verified | round |
|---|---|---|
| `b3c35cd6` | **True** | r1 — the PixelBand system, the hero field, the ways cards, the incident strip, the CTA proportion |
| `d6d31be5` | **True** | r2 — the 64px interior divider at 17 seams |
| `37e7a871` | **True** | r3 — the orphaned RunsSection swap, the behavior video, the route sweep |

(Signature note: chants 136–138's commits show `unknown_signature_type` on
GitHub — the manual-signing workaround; git's native signing with the
session key is what verifies True, as all three 139 rounds do.)

## 8. Remaining discrepancies (queued for 140)

1. **The split-hero canvas art** on the solutions family — the reference
   carries a live ~800×310 canvas per subpage; Harch's solutions heroes
   are static SVG.
2. **Card 3's illustration** (PR review) — weakest of the three cards
   ("mostly flat plaques"); needs the gradient-face treatment the other
   two got.
3. **The writing/blog index** — Harch's `/writing` is 2753px/2 sections
   vs the reference's 4933px featured-card + writeups-grid with teaser
   graphics.
4. **The guides' long-form depth** — the reference's guide articles carry
   comparison tables, canvas CTA strips, sticky TOCs (Harch's `/guides`
   hub is 2840px; its articles exist but thinner).
5. **The hero streaks** remain softer than the reference's hard
   directional fan — a deliberate half-step, revisitable.
6. The reference's mega-menu pixel icons vs Harch's glyph tiles; the
   how-it-works below-fold sticky rail density.

**The loop continues** — the reference is the benchmark, the production
site is the measure, and the next biggest gap is the solutions split-hero
canvas art.
