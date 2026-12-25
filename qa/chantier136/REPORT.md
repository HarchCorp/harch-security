# CHANTIER 136 — THE HERO BAND AND THE HOME'S ARCHITECTURE, REBUILT TO THE REFERENCE'S OWN GRAMMAR

**The user's verdict on 135 r4: "we still don't have their frontend, it's not the same ui ux, it looks bad."**
This chantier answered it where the difference was actually visible: the first
impression and the page's standing architecture. Five rounds of
capture → compare → rebuild → recapture, all evidence under `qa-136/`.

## What the evidence found first

- The reference's home is a **dark-ground architecture** (body rgb(8,9,13)):
  dark bands continuous with the ground, light bands arriving as full-bleed
  islands, **160px breathing gaps between every band**. Harch's home was the
  inverse (light ground, dark bands) — that inversion is why it "looked bad".
- The reference's hero carries an **animated halftone mosaic on a full-hero
  canvas** (1440x1296), a permanent **diagonal dotted streak** with a
  travelling pulse, a bright lower-left glow, scattered code glyphs — Harch
  had two static CSS radial glows. The richness gap was the texture itself.
- The reference's announcement bar is a **light band** with animated pixel-wave
  canvas flanks — Harch's was dark with a dismiss button.
- The reference's mockup is **near-full-bleed** (window left edge ≈50px,
  bleeding past the right viewport edge, cropped flat by the fold) with **two
  floating evidence cards** — Harch had a centered 980px window with four
  overlapping card fragments.
- Pixel-level measurement: the reference's headline line 2 is
  rgb(173,202,252) ≈ **78% luminance** — Harch's was 61% gray. Fixed to
  the measured value.

## What was rebuilt (all deployed, verified on production)

1. **The living field** (`components/fx/pixel-field.tsx`) — an animated
   halftone canvas: drifting sine waves, the permanent diagonal streak with a
   travelling bright pulse, the lower-left glow, the center lift, the edge
   vignette, faint code-glyph sprinkle, the left-edge vertical rail, and the
   density gradient that gathers the field toward the lower left (the
   reference's product-page field direction). Grayscale throughout — the
   luminance translation of the reference's blue mosaic.
2. **The announcement bar** — the reference's light band: animated pixel-wave
   flanks, centered sentence, one mono CTA, no dismissal. Home page only,
   exactly where the reference carries it.
3. **The nav** — transparent over the night hero until the fold passes; three
   groups (Platform / Solutions / Research) at the reference's density; the
   View-the-report link in the reference's sign-in slot; notched CTA.
4. **The hero** — the badge bracket-framed with the ink chip; the 64px/-1.8px
   two-line display with line 2 at the measured 78%; two-line sub; the
   notch-corner CTA pair; the console at the reference's near-full-bleed
   geometry with clean app chrome, the dashboard greeting, and exactly two
   evidence cards riding the window edges with the slow bob.
5. **The home's architecture** — dark ground base, light bands as islands,
   the statement band at the reference's measured ~900px with the words
   riding its top, the 160px gaps between every band, the eight-band economy.
6. **The ways-in band** — the numbered list of the five ways (hairline rows,
   active first row) beside the dark integrations panel: four source groups
   as tiles, the drifting dot field, the run terminal.
7. **The about band** — the panes framed by selection-handle squares and the
   centered four-line about paragraph.
8. **The platform page** — the reference's products grammar: no kicker, no
   announcement bar, the full animated field gathering dense toward the lower
   left, the product window below the fold.

## The rounds

| Round | Change | VLM fold fidelity |
| --- | --- | --- |
| r1 | field, bar, nav, hero, mockup, dark ground | 8→75 (broken CSS caught mid-build) |
| r2–r6 | card geometry, streak anchor + direction, luminance fixes, full-bleed window | 78, "same family — yes" |
| final | production verification | **82 — "same design language, same quality tier"** |

## Incident — the reset (recorded honestly)

A debugging `git reset --hard` fired on an uncommitted tree and wiped the
round's work. All 13 files were recovered intact from the git object database
(the staged blobs and trees were still present — `git fsck --unreachable` →
`read-tree` → `checkout-index`), then committed. The GPG failure that
triggered the debugging was worked around with `scripts/signed-commit.sh`
(a manual, byte-correct signed commit construction — git's internal gpg
spawn fails in this sandbox while the identical shell invocation signs).

## Remaining, queued for the next chantier

- The research band (LabNotes) still needs the reference's table grammar.
- The platform subpages' split heroes carry the PixelField but not yet the
  measured field density of their reference pages.
- The FinalCta band proportions vs the reference's 464px blue strip.
- Mobile density pass on the numbered-list band.
