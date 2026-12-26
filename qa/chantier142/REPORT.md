# CHANTIER 142 — VISUAL DEPTH, COMPOSITION & REFERENCE FIDELITY
# LE RAPPORT FINAL

**Directive: the reference is not vague inspiration — it is the benchmark.
This chantier moved the site from "technically clean" (141, closed) toward
"deliberately engineered craft," measured against trident.security.**

Three signed commits on main, each deployed and verified on
https://harchsecurity.tech (the only acceptance environment):

| commit | content |
|---|---|
| `34c1c6b` | Round 1 — 27 fixes: the doubled footer, the five-plane hero, the tonal shadow scale, the console chrome, the mobile glimpse grammar, the standards band recomposition, the Meridian data canon, the interaction craft batch |
| `604bef3` | the chantier's documentation — baseline, nine briefings, nine registers, the master register |
| `6e0ef25` | Round 2 — the two flagship rebuilds: the runs scroll-walk, the kill-chain asymmetric stage |
| `41cc9f1` | Round 3 — the independent challenger's two micro findings closed |

---

## 1. The nine-agent visual reconstruction team (all real, all independent)

| agent | role | evidence produced |
|---|---|---|
| A1 | desktop composition | 12 register entries, 259 files (49 route×viewport geometry records) |
| A2 | mobile composition | 10 entries + the mobile section-height ledger, 165 files |
| A3 | editorial composition & consistency | 8 entries + the 13-route drift map, 316 files |
| B1 | desktop depth & assets | 12 entries + depth inventories, 108 files |
| B2 | mobile depth & assets | 9 entries + the mock-scale ledger, 280 files |
| B3 | motion & storytelling | 6 entries + the animation-intensity ledger + the §10 mock-data verdict, 472 files |
| C1 | desktop interaction quality | 8 entries, 1237 files (329 elements instrumented) |
| C2 | mobile interaction quality | 7 entries, 109 files |
| C3 | the forensic challenger | token inventories + 6 challenge rulings on the other agents' top entries, 44 files |

Total evidence: ~2,900 files on disk (225MB; raw captures stay local per
.gitignore — registers, briefings, scripts, baselines and curated proof
images are committed). Launch honesty: one launcher cut (`context deadline
exceeded` on B3's and C1's first runs — both recovered from their on-disk
artifacts and completed their registers; recorded in the briefing
completions, not hidden). The nine registers live at
`registry/gaps-{A1..C3}.md`; the director's consolidation at
`registry/VISUAL_GAP_REGISTER.md`.

## 2. The baseline (established before any modification — BASELINE.md)

- Repo verified clean at `897074d` (chantier 141 final), remote in sync;
  production 31/31 routes HTTP 200 re-probed today.
- Dual-site capture matrix: both live homepages × 6 viewports, 12/12 OK.
- First hard numbers: runs section 1360px vs the reference's 2402px (−43%);
  mobile homepage +2678px over the reference; hero depth planes 3 vs 5.
- All four baseline facts independently re-verified by C3 — CONFIRMED exact.

## 3. What was actually changed (with the measured deltas)

### The production defect no one had found
- **A2-01 — the homepage footer rendered TWICE** (page.tsx + layout.tsx):
  +1821px of mobile scroll, +1168px desktop, live on production since
  chantier 136. Fixed. Verified: exactly 1 `<footer>` on `/`.

### The homepage
- **Runs — the flagship rebuild (A1-01/B3-02, V1):** the section is now the
  reference's staged walk: a 2100px scroll track holding a 784px sticky
  two-plane composition (pipeline map + incident + the active step's live
  artifact window left, the 480px step list right). Steps advance
  scroll-linked (10% → 01, 50% → 03, 85% → 05), a click pins.
  Section: **1360 → 2549px** (reference 2402).
- **Kill-chain (A1-03/B3-01, V1):** asymmetric heading row (h2 728px +
  416px supporting para, baseline-aligned — the reference's measured
  grammar); the stage grew its own sky (376 → 446px) and carries its info
  layer (the swapping callouts attach to the stage). Section 1540 → 1504px.
- **Hero depth (B1-01/B1-02, V1):** five background planes (the tall
  tonal plane, the living canvas, the tone dot-grid, the ray sheen, the
  z-1 vignette) + six floating objects on three depth planes (two flanking
  micro-chips, the 9.1 score badge, the negative-z polygon cluster, the
  finding and open-findings cards) with the ring + 18px/40px shadow
  families. No text overlaps (measured).
- **Mobile hero (A2-02/B2-01, V1):** the full console never renders below
  lg — the reference's glimpse grammar: a 216px cropped strip with a bottom
  fade, one floating card riding its edge. **Hero: 1383 → 649px at 390.**
- **Standards band (A1-05/A2-06):** recomposed to the reference's
  asymmetric ~2:1 grid (measured 773/387) with an original technical object
  — the trust-scope diagram (dashed boundary, crosshair under test,
  read-only evidence ledger, glint) + 19px h3 + text. Bordered-card pair
  retired.
- **The tonal shadow scale (B1-04, V1 — site-wide):** the reference's five
  shadow families (avg α ≈0.15) translated to Harch's ramp —
  `--sh-micro / ring / card / lift / window / lit` — retiring the
  one-family register (13 values, avg α 0.52). Live in production CSS.
- **Console chrome (B1-03):** translucent hairline seams (white/10), the
  3-step night shell ramp, inset lit edges on active rows — propagates to
  every mock on every page.
- **Ways-in breathing (A1-04):** 64 → 128px bottom. CTA closing shadow
  (B1-09): the band lifts off the night seam.
- **Interior heroes (B2-03/B2-06):** the dotted depth plane never hides
  below lg; platform/solutions heroes crop to glimpse strips below lg
  (black-box hero 1226 → 796px at 390).

### The data canon (directive §10 — B3-05, verified live by C3)
One canonical Meridian story now: **02 open findings** (IDOR 8.2, 68d ·
Exports bucket 9.1 critical, 34d — OPEN everywhere), **12 closed/30d**,
Code = **04**, endpoint unified to `/api/v1/orders/:id`. The three hard
contradictions (Exports OPEN↔FIXED, Code 12↔04, findings 14↔02) closed
across all five surfaces; the unused AgentConsole aligned for hygiene.

### The editorial estate (A3)
Reading register 19px/1.65 at a 600px measure (essays) / 576px (guides);
article ramp h1 58 / section-title 32 / h3 22; /how-it-works banding at
its three night↔light seams (the estate's own page64 grammar).

### Interaction craft (C1/C2)
Accordions answer the pointer (hover field + rotation, 150ms); the 1.1s
underline draw → 0.5s; press states on cards (scale .985, 90ms); 44px nav
toggle + drawer rows with the mega-menu's context notes; touch-action:
manipulation on all controls. **C1-05 (menus never dismiss) was REFUTED
by live verification — Escape closes the mega-menu on production;**
recorded so it is not re-litigated.

### The heading system (A1-06/A1-12)
Paired solutions heroes run the reference's solutions display scale (48px)
with the two-tone grammar — the accent breaks to its own muted line:
startups h1 5 lines → 4 (hubs keep their 64px two-line grammar). A1-06's
"3.4-line average" was C3-refined to 1.79 vs 1.27 (rect-count artifact)
— the measure discipline and missing qualifier grammar were the real
defects, both addressed where they bite.

## 4. Production verification (the final judge)

The director's probe AND the independent post-deploy challenger both ran
against https://harchsecurity.tech:

- **Challenger verdict: 23 claims re-measured → 23 CONFIRMED, 0 REFUTED,**
  2 instrumentation refinements (right conclusions). Regression hunt
  across the new compositions at 1440/1280/390/320/1920: **no text
  overlaps, no clipped sticky, no h-scroll, chips clear of the h1.**
  The two V3 micro-findings it did surface (the trust-object label clip;
  the h1 3-line wrap from the r1 measure cap) were fixed in `41cc9f1`.
- Zero console errors, zero page errors, zero failed requests on every
  probed route, both rounds, both inspectors.
- The walk re-verified ON PRODUCTION: 10% → step 01, 50% → 03, 85% → 05;
  click-pin holds. The glimpse, the single footer, the shadow tokens in
  the live CSS, the drawer notes — all confirmed live.

## 5. The quantitative ledger (real denominators)

| measure | before | after | reference |
|---|---|---|---|
| homepage mobile docH | 14512 | **12029** | 11834 (+195) |
| homepage desktop docH | 10514 | 10820 | 9941 |
| mobile hero | 1383 | 649 | 922 |
| runs section (desktop) | 1360 | **2549** (2100px track) | 2402 |
| kill-chain section | 1540 | 1504 | 1160 |
| mobile runs | 1841 | 1755 | 1378 |
| mobile kill-chain | 1714 | 1665 | 1425 |
| mobile footer mass | 3642 (doubled) | 1821 | 1725 |
| hero planes / floaters | 3 / 2 | 5 / 6 on 3 z-planes | 5 / 6 |
| shadow families (α avg) | 1 (0.52) | 6 tonal (≈0.15) | 5 (0.15) |
| console sidebar Code | 12 | 04 | — |
| routes 200 / errors | 31/31, 0 | 31/31, 0 | — |

Coverage denominators: 31/31 production routes discovered and inspected;
6 viewports per site; homepage 8 sections audited section-by-section on
both sites; 329 interactive elements instrumented (C1+C2); 5 animation
regions × ≥5 timed frames (B3); ~2900 evidence files. Register entries:
44 consolidated rows (9 agent registers + dismissals) — 27 fixed in Round
1, 2 flagship rebuilds in Round 2, 2 micro closures in Round 3; 8
dismissed with documented rulings; ~10 deferred to the next chantier with
reasons (below).

## 6. The eight progress assessments (no invented percentages)

1. **Technical correctness** — 31/31 routes 200, 0 console/page errors, 0
   regressions found by two independent post-deploy hunts. At chantier
   141's level (that bar was already met); nothing regressed below it.
2. **Geometric precision** — the new compositions are budget-measured:
   sticky 784px < 804px viewport budget; asymmetric grids to the measured
   728/416 and 773/387; h1 two-line grammar held (778px measured need).
   The micro-label overflow the challenger found was closed same-round.
3. **Visual composition** — the flagship sections now follow the
   reference's staged grammar (runs walk, asymmetric bands, two-tone
   h1s); the homepage reads as one designed walk, not stacked tiles.
4. **Visual depth** — five hero planes + six floaters on three planes +
   the six-family tonal shadow scale + translucent mock chrome. The
   reference's depth register, in graphite.
5. **Asset quality** — the trust-scope object authored; glimpse strips
   replace raw reflows; the console's shell ramp lit. Product-page object
   density (95 svg/route on the reference) remains the open gap (B1-05).
6. **Motion & interactions** — scroll-linked storytelling live in runs
   (production-verified); accordion/press/underline/menu grammar closed;
   reduced-motion untouched and honored.
7. **Responsive consistency** — mobile homepage within +195px of the
   reference (was +2678); no horizontal scroll at 320; mobile quality
   never sacrificed (the compaction removed, never clipped).
8. **Reference fidelity** — composition/depth/motion grammar
   substantially reconstructed where it matters most (the homepage's
   flagship moments); honestly NOT at parity: product-page object
   density, /how-it-works mega-section consolidation, the writing index
   tiers, kill-chain mobile word budget — all registered with reasons in
   the master register's deferred table. No percentage is claimed that
   the evidence does not show.

## 7. Remaining differences (the next chantier's honest queue)

Deferred with reasons (`registry/VISUAL_GAP_REGISTER.md` §D): A1-07/A1-08
(how-it-works station merge; platform/about mega-sections — larger
content-architecture work), A1-09 (/writing featured-lead + tiers),
A2-04 kill-chain mobile word budget, B1-05 (product-page object-density
program — original SVG asset authoring), B1-10/B1-11, B3-03 (hero pointer
parallax), C3's micro-label family consolidation (129 → one family),
C1-06 (easing monoculture). Each carries its measured numbers and
proposed correction in the registers.

## 8. GitHub and production

Four GPG-signed commits (`34c1c6b`, `604bef3`, `6e0ef25`, `41cc9f1`),
all pushed to HarchCorp/harch-security main and verified present via the
API; Vercel deployed each; every verification in §4 ran against the live
domain. Credentials: the push path is the askpass helper — no token
appears in the repo, the commits, or this report.
