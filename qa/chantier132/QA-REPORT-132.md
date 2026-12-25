# QA REPORT — Chantier 132 · la fondation visuelle reconstruite

**Context.** Chantier 131 was lost with its recycled sandbox — its three
GPG-signed commits (402d79a, 6c9a5c5, 525b349) were never pushed and 404 on
GitHub; the local evidence package and the signing keyring were destroyed with
it. Chantier 132 rebuilt the visual foundation on the real base (`main` = 130-b,
`56520da`) using the mission method: live-browser investigation of the reference
at equivalent states → VLM comparative critique → redesign → verify.

**Method this round.** Reference captured live at 1440×900 (hero, kill chain,
operating loop, essays, footer) + Harch production equivalents; stacked
composites reviewed by VLM with a brutal-art-director prompt (gaps / leads /
highest-impact changes). Four hero iterations were driven by DOM geometry
probes, not opinions. All composites containing reference imagery stay in the
workspace — only Harch captures live in this repo.

## What shipped

1. **Hero** — centered stack, display at `clamp(2.6rem,6vw,5.5rem)`, one-line
   proof strip, oversized 980px console running under the fold (the viewport
   crops the window; 322px visible at first paint = 36% of the viewport),
   floating evidence cards (severity histogram + CVSS dial + coverage chips),
   SignalField presence raised ~40% with the fade retargeted to the headline.
2. **Kill chain** — full-bleed route (enters and exits outside the frame),
   base trace brightened, per-step lit segment with blurred glow twin, erratic
   red breach run-in, five node *forms* (origin/surface/flaw/code/vault), curved
   PR #482 branch, per-node forensic metadata, strengthened atmosphere fog.
3. **Operating loop** — the pipeline became a night hero-object: signal hub in
   its own halo, active surface as an acid chip with a consequence chip under
   it, thicker connectors, bigger accordion titles with an acid rule on the
   active row.
4. **Editorial + footer** — essays titles +25%, compact card layout fixed
   (`min-w-0`), atmosphere glows; footer grid + origin glow.

## Gates (all green)

| Gate | Result |
| --- | --- |
| `tsc --noEmit` | 0 errors |
| `next build` | exit 0, 30 static + 9 SSG routes |
| Console errors (prod build) | 0 desktop, 0 mobile |
| Horizontal spill (ancestor-aware probe) | 0 @1440×900, 0 @390×844 |
| VLM vs reference | essays **8/10 = reference parity**; hero validated full-bleed with fold crop judged "correct"; kill chain & loop ahead on discipline, behind on atmosphere |

## Ship record

Commit `6202a73` (GPG Good signature, session key 6B0C32919F1F6EEA registered
via PAT), pushed 10:15 UTC, `Vercel – harchsecurity` reported success at
10:16 UTC, verified live on **https://harchsecurity.tech** (markers + geometry
probe: console at y=578, 322px visible, 0 console errors).

## Carried forward (chantier 133 targets)

- Essays featured card: bottom-left dead void; right-rail composite dies at the
  fold in captures — compose the payoff inside one viewport.
- Operating loop: collapsed-step typographic weight (~24px medium at the
  reference); diagram drama ceiling (iconography inside trays is a reference
  pattern we translate honestly — mono glyph chips, no vendor logos).
- Hero: atmosphere still flatter than the reference's field; the launch-strip →
  hero seam is a chrome-level integration question.
- Then the main mission: **the subpage reconstruction audit** (platform pages,
  how-it-works, about, writing/guides, editorial pages, report reader,
  solutions) — each with its own art direction, per the mission rules.
