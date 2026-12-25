# CHANTIER 137 — THE REMAINING BANDS, REBUILT TO THE REFERENCE'S OWN GRAMMAR

**The directive: still not their frontend — bigger, reverse-engineered, 100%.**
This chantier took the 136 queue (the research band's table grammar, the
product heroes' CTA economy, the FinalCta strip's measured proportions, the
solutions folds' product cards, the mobile density) and rebuilt each at the
behavior level, measured live against the reference. All evidence under
`qa/chantier137/` (stacked montages = reference above, reconstruction below;
composites with reference imagery stay workspace-only, Harch-only captures
enter the repo).

## The reference, measured live (trident.security, 1440×900)

- The homepage's band economy strictly alternates dark / light; the CTA strip
  is the only saturated band: **h 464px**, a **pixel-staircase top edge**
  rising out of the dark gap above it, vertical rail hairlines at the margins,
  a 48px two-tone headline, one notched mono button.
- The research band ("Notes from the lab", h 803): a header row with a
  **filled accent button**, ONE featured card split ~45/55 (essay left, data
  panel right), the bench table's row grammar `name+sub | segmented barcode
  bar | score | second numeric` with a tinted winner row, then a 3-card row
  (`CATEGORY / SUBCATEGORY` chip + title + arrow) over a hairline.
- The product hero CTA pair is **not the mono button**: 16px sentence-case
  sans **pills** (radius 20px, 56px tall) — filled primary + bordered
  transparent secondary. The mono button is the chrome CTA only.
- The pr-review hero mock is a **light GitHub-style PR page** (chrome bar,
  repo tab row with counts, PR header with Open pill + merge line, tab row
  with diff stats, file-tree rail, unified diff, inline bot comment).
- The how-it-works hero is a **loud band with an asymmetric split** (left
  2-line display, right column sub + one CTA) and a dashed process ruler at
  the fold. The solutions folds carry **framed product cards** (the startups
  page: a "one year by week" cadence card).

## What was rebuilt (rounds, with the comparison verdicts)

1. **The research band** — 1579px → 967px (reference 803): the header row
   ("Notes from the lab." one line, two-tone, filled white notched ALL
   WRITING button), ONE featured card carrying the essay left (chip, 2-line
   title, dek, glitch strip, READ THE LETTER) and **the engagement ledger**
   right — crosshair corner marks, mono header + caption, 5 rows in the
   reference's 4-column grammar (F-001..F-005 | barcode severity bars |
   score | state), the came-back finding as the tinted winner, the fiction
   footer — then the 3-card row (IDOR/SSRF/SUPPLY CHAIN chips, titles,
   arrows). VLM stacked-montage: **94/100** — "the two-column numeric
   grammar and first-row highlight state" matched after the round-2 fix.
2. **The FinalCta strip** — 648px → **434px** (reference 464): the pixel
   staircase now rises out of the night gap in the strip's own color, edge
   rails, one 48px two-tone headline, one-line sub, ONE notched mono button.
   The graphite translation of the reference's saturated blue strip is the
   **cream band with ink type** — the loudest light-dark contrast in the
   system, exactly the pop the blue strip has against its dark ground.
   Montage verdict: 82 → the staircase + rails + single-line subline all
   confirmed present.
3. **The hero CTA pair, site-wide** — new `HeroPair` + `.btn-hero` grammar
   (16px sentence-case pills, 56px tall, filled + bordered): home hero, all
   five platform pages, all four solutions pages. The mono notched button
   remains the chrome CTA (nav, final strips) — the reference's own split.
4. **The product heroes** — kickers removed, chip rows converted to quiet
   mono honesty lines, subs tightened to two lines, the window at the
   measured 1240px inside a light frame card. `/platform/code-review` got
   **PrPage** — the full light GitHub-style PR replica (chrome, repo tabs
   with counts, PR header with Open pill and merge line, Files-changed tab
   row with diff stats and Review button, file-tree rail, the unified diff
   with the flaw line, the agent's inline comment anchored under it, checks
   strip). Montage verdict: **88/100** — "strong structural match".
5. **The how-it-works hero** — the loud-band asymmetric split at the
   reference's grammar: bracket eyebrow, left 2-line display, right column
   sub + one pill + the pre-pilot note, the dashed process ruler inset at
   the fold (reads as a ruler, not a torn edge, after the fix). Verdict:
   **88/100**.
6. **The solutions folds** — every subpage now carries its own framed hero
   card (`hero-cards.tsx`): startups the **cadence diagram** (annual pentest
   — one bar in 52 — vs the planned deploy cadence, month axis, the F-001
   status line), security-teams the **finding queue ledger**, engineering
 -
   teams the **on-the-line comment card**, enterprise the **estate map**.
   Startups montage vs its reference: **78/100**, "matches the card
   structure almost row-for-row".
7. **Mobile** — the ledger rows restructured (name+score, sub, full-width
   bar), spill probe clean on all 11 changed routes at 390px, 0 console
   errors, e2e 0 fails.

## The daily trap, caught twice

The pixel staircase was INVISIBLE in round 1: the band color was nearly the
night ground's own color, so the strip rose over a gap it could not be seen
against. The fix is the cream-band translation above (recorded in the skill:
**a staircase only exists where its color contrasts BOTH neighbors**). The
second catch: `if (visual)` fired before `if (paired)` in PageHero — the
solutions pages rendered the dark stack hero for a full round before the
branch order was fixed. Both found by capture, not by assumption.

## QA record

`tsc --noEmit` 0 · build 40/40 static · e2e (routes, console, interactions,
spill) **0 failures, 0 console errors, 0 spill** on desktop and 390px ·
mobile spill sweep 11/11 routes clean · VLM stacked montages: research 94,
code-review 88, how-it-works 88, FinalCta staircase confirmed, startups 78,
security-teams clean.

## Remaining, queued for 138

- The ways-in band's integrations panel vs the reference's rich pixel-icon
  rows (the reference's mega-menu pixel icons vs Harch's glyph tiles).
- The how-it-works page below the fold: the sticky journey column and the
  reference's tick-strip rail density.
- A final full-site route-by-route matrix re-run at the new grammar (the
  hub pages' hero scales after the HeroPair change).

---

## Chantier 138 (same session) — the empty-air band found and filled

The comparison cycle's next probe found the biggest single gap yet: the
reference's band one ("One team. Three ways in.", h 900) carries THREE
384×480 illustration cards — Black-box / White-box / PR review, each a
bordered square frame of dithered isometric pixel art, a 30px title row
with the arrow at the right edge, a one-line sub. Harch had rendered that
band as a statement and 640px of deliberate empty air.

**Rebuilt** (`ways-cards.tsx` + the statement band rebuilt): the headline
riding the top, then the three cards — Harch's own grayscale pixel
illustrations drawn as dithered SVG (a Bayer-ordered dither clipped to the
iso faces):

1. **Black-box** — an isometric cube in three dither densities, the solid
   dark doorway on its face, the probe ray from off-frame.
2. **White-box** — the open wireframe cube holding three dithered code
   layers on pins, the reader cell dropped in from the top.
3. **PR review** — two branch bands of commits converging through one
   solid gate square, one merged line out, one held-dropped at the gate.

The runs band re-titled to the reference's own grammar ("The agent runs at
every step of shipping."). VLM stacked montage vs the reference band:
**92/100** — "all structural anchors land correctly". Mobile stacked clean,
e2e 0 fails, spill 0.
