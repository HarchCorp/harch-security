# CHANTIER 142 — BASELINE

**Established 2026-12-26 before any modification. The mission changes here:
from correctness (chantier 141, closed) to composition, depth and craft.**

---

## 1. Repository and deployment state

| item | state |
|---|---|
| repo | `/home/z/my-project/harch-security` → `github.com/HarchCorp/harch-security` |
| branch | `main`, clean, up to date with `origin/main` |
| HEAD | `897074d` — "docs(qa — chantier 141 final) : le registre complet fermé" |
| signing | GPG signed commits (user Vitalcheffe, key 9358CFBB…), `commit.gpgsign=true` |
| push path | `core.askpass` → token helper at sandbox root (credential never in repo) |
| production | https://harchsecurity.tech — HTTP 200, title verified, all **31/31 routes 200** (re-probed today, `baseline/routes-probe.json`) |
| reference | https://trident.security — HTTP 200; sitemap holds **44 routes** |
| Vercel | deploy verified in chantier 141 via shipped-CSS probing; will re-verify post-fix |

## 2. What chantier 141 actually closed (inherited position)

- 31/31 production routes 200; zero broken internal links; console/hydration errors 0.
- 25/25 working defects fixed and VERIFIED on production; 8 dismissed with rulings
  (reveal-artifact ghosts, designed overlaps, VLM misreads) — recorded so they are
  not re-litigated.
- Geometry round-2 sweep: Δ=0 regressions across 62/62 route×viewport pairs.
- Correctness is NOT the open front. The open front — stated in the 141 report's
  own last line — is "composition depth, the reconstruction program against the
  reference." That is precisely this chantier's mandate.

## 3. Reusable instruments inherited (to be REUSED, not rebuilt)

- Seven skills in `docs/skills/`: `production-website-audit`,
  `precision-layout-inspector`, `responsive-visual-qa`,
  `motion-and-interaction-audit`, `visual-regression-engineering`,
  `trident-reverse-engineering`, `harch-reconstruction`,
  `frontend-defect-triage`.
- Chantier 141 probe library (`qa/chantier141/scripts/`, 143 files): capture
  harnesses, geometry sweeps, VLM batch runners, timed-frame recorders.
- Route registry: `qa/chantier141/registry/routes.json` (31 routes, titles, H1s).
- The seam grammar (PixelBand 160px + 5280px-wide brick-dither SVG) already
  matches the reference exactly on both sites — verified in today's geometry probe.

## 4. Today's independent baseline measurements (fresh evidence)

Instruments: Playwright/Chromium, real navigation of both live domains,
slow-scroll reveal firing, six viewports per site. Files under
`qa/chantier142/baseline/`.

### 4.1 Full-route reachability — re-verified

31/31 Harch routes HTTP 200 (`routes-probe.json`), titles unchanged.
Reference reachable; its `/research` URL is not a page (sitemap carries
`/resources`, `/blog`, `/products/*` instead — 44 real routes).

### 4.2 Dual-site capture matrix (12 combos) — done

`{trident,harch}-{wide,desktop,laptop,tablet,mobile,narrow}/` — each with
initial-viewport shot, post-scroll top shot, section-geometry JSON. All 12 OK.

### 4.3 Homepage composition — first hard numbers (desktop 1440×900)

| measure | Trident | Harch | reading |
|---|---|---|---|
| document height | 9941px | 10514px | comparable overall length |
| hero height | 1102px | 1169px | matched |
| "ways in" section | 900px (pad 128/128) | 825px (pad 96/0) | Harch slightly leaner |
| kill-chain section | 1160px | 1540px | Harch taller — needs composition study, not shrink |
| "runs at every step" | **2402px** | **1360px** | **the big density gap (−1042px)** |
| research section | 803px | 967px | Harch fine |
| standards band | 796px | 627px | Harch leaner |
| final CTA | 464px | 465px | matched |
| top-level sections | 14 | 1 wrapper div, 8 sections + 7 seam bands | structure OK |

**Mobile 390×844:** Harch 14485px vs Trident 11834px — **+2651px (+22%)**.
Harch's mobile reflow stacks taller than the reference's; the reference packs
its densest section (the 2402px one) far more efficiently on mobile. This is
a composition-efficiency gap, not a bug.

**Hero layering (depth proxy, desktop):** Trident's hero contains a 2496px-tall
absolutely-positioned gradient/depth layer, a 1296px canvas, and three stacked
full-bleed div layers plus a 432px console-window + 64px chip strip; Harch's
hero has canvas + content + a 697px console row. Layer count and depth props
will be quantified by Team B.

### 4.4 What has genuinely improved since chantier 140 (verified today)

- Hero window amputation fixed (auto heights, verified in 141).
- The brick-dither seam grammar deployed at every section seam (139–140).
- Solutions hero canvases animate; interior night canvases animate (141 B3).
- Zero console/hydration errors, zero broken links, zero geometry regressions.

### 4.5 What remains visually weak (the honest list this chantier attacks)

1. **Visual density of the flagship "runs" section** — Trident 2402px of staged
   operating-loop composition vs Harch 1360px. The single biggest gap on the
   homepage; affects the whole page's sense of substance.
2. **Mobile reflow efficiency** — +22% page height vs reference at 390px.
3. **Hero depth layering** — Trident stacks more independent layers
   (gradient depth layer, canvas, floating chips, console window at three depth
   planes); Harch's hero is flatter.
4. **Asset/illustration richness** — to be quantified by Team B (isometric
   objects, technical diagrams, gradients, particle systems per section).
5. **Motion sophistication** — chantier 141 verified motion HEALTH (all
   running, reduced-motion safe), not motion RICHNESS vs reference.
6. **Mockup data coherence** (§10 of the directive) — unverified until C3 audits.

## 5. Comparison methodology (binding for all agents)

- Identical viewports for both sites: 1920×1280, 1440×900, 1280×800, 768×1024,
  390×844, 320×568.
- Per important section, the five-state capture protocol: initial, mid-scroll,
  fully-revealed, hover/interaction, animation frames over time (≥3 samples).
- DOM measurement alongside every visual claim: bounding boxes, section
  heights, padding, layer counts, z-index inventories, font sizes/weights,
  spacing values. Visual inspection alone is never sufficient; DOM geometry
  alone is never sufficient.
- Pixel-diff is never the sole decision mechanism (antialiasing, animation,
  dynamic content).
- Every register entry cites evidence files under `evidence/<agent>/`.
- The acceptance environment is https://harchsecurity.tech; the specification
  is https://trident.security observed as a live site over time.

## 6. Route coverage plan (this chantier)

All 31 Harch routes in scope; reference set: trident `/`, `/products`,
`/products/*` (7), `/solutions/*` (9), `/how-it-works`, `/attack`, `/blog`,
`/resources`, `/about`, `/security`, `/compare`, `/government`, `/enterprise`,
`/demo`, `/integrations` — reference pages studied for grammar, never copied.

Coverage matrix: every Harch route audited at desktop+mobile by its team;
tablet/laptop + narrow by the A3/C teams; the homepage gets the full
section-by-section reconstruction audit (§7 of the directive) by A1+A2+C1+C2.

## 7. Honest limits stated up front

- The VLM service can rate-limit (429 windows) — DOM measurement is the
  stricter fallback, as in 141.
- The sandbox's subagent launcher can cut result collection (`context deadline
  exceeded`); agents must write evidence to disk as they go so a cut run still
  leaves its artifacts. Agents are counted complete only on their artifacts,
  not on their launch.
- Local build ≠ production verification. Every fix lands in production and is
  re-verified on the live domain before it counts as closed.
