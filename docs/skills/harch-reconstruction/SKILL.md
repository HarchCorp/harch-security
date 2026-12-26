---
name: harch-reconstruction
description: The permanent mission skill for reconstructing a world-class security-company frontend experience for Harch Security (harchsecurity.tech), reverse-engineering behavioral references with a real browser, and shipping signed, verified releases. Use for ANY work on the Harch v2 site: design, components, motion, QA, deployment.
---

# Harch Frontend Reconstruction — Mission Skill

This skill preserves everything learned on the mission to bring Harch's frontend to the
experience level of the best security-company sites on the web. Read it before touching
`harch-security-repo`. Keep it updated with every finding.

## 1. The mission

Reference class: trident.security (studied live, with a real browser, behaviorally).
Goal: Harch must deliver the same class of visual excitement, interface realism, motion
quality and interaction craft — while remaining 100% Harch.

**Non-negotiables:**
- Harch logo, paper/ink/acid palette, Archivo / Space Grotesk / IBM Plex Mono type system.
- Honesty: no invented customers, benchmarks, certifications, integrations or numbers.
  All product interfaces are ILLUSTRATIVE, labeled "Meridian is a fictional target".
  Comparative charts are forbidden until defensible in public — use protocol diagrams
  ("The Bar") instead of scoreboards.
- No copying of reference assets, copy, or branding. Patterns yes; pixels and words no.
- Accessibility floor: keyboard operable, focus-visible, prefers-reduced-motion paths,
  no-JS visibility, contrast, aria roles on all tabs/accordions/menus.

## 2. Brand tokens (from globals.css — source of truth)

**Chantier 135 — the GRAPHITE system** (the reference's white/black/blue logic,
translated to grayscale; the acid accent is retired):
Paper #fafafa / paper-2 #f4f4f5 / paper-3 #e4e4e7 · Ink #101014 / ink-2 #3f3f46 /
ink-3 #52525b · Hairline #e4e4e7 / hairline-2 #d4d4d8 · Acid (graphite action-black on
light) #101014, acid-2 hover #26262b, acid-night (white accent on dark) #ffffff ·
Band (the charcoal CTA band) #1f1f24 · Night #0c0d10 / night-2 #141519 / night-3
#1e1f24 / nline #2b2d33 · Cream #f1f1f3 / cream-2 #a1a1aa / cream-3 #71717a ·
ok #2e7d4f/#7dcaa1 · warn #a8681f/#e0a35c · err #b03a2e/#e08585 (semantic data
colors — severity only, never decoration). Type scale measured on the reference:
hubs/home 64px/500 ls -0.035em lh 1.07; products 90px/400 (display-xl) to 108px (xxl)
ls -0.045em lh 1.04; h2 48px; container 1280px; chrome = 40px announcement + 64px nav.

Ease: `--ease-harch: cubic-bezier(.32,.72,0,1)`. Display: Space Grotesk. Body: Archivo.
Labels/UI: IBM Plex Mono (uppercase, tracking .08–.14em).

## 3. Tooling (this environment — do not install redundant tools)

- **Real browser**: `agent-browser` (playwright-backed CLI) — open/hover/click/scroll/
  screenshot/set viewport/record video/eval JS. Already installed. This replaces
  Playwright-MCP (a desktop-MCP product) and browser-use (needs LLM keys).
- **REA-Web skills** studied from https://github.com/Atharvsinh-codez/REA-Web — methodology
  adopted (below). Its Context.dev capture step is NOT needed here: agent-browser + DOM
  extraction + VLM covers it with strictly more capability (real interaction, not snapshots).
- **VLM review**: `z-ai vision -p "<prompt>" -i <img>` for design QA of captures.
- **Video analysis** (optional): record with `agent-browser record`, analyze via
  video-understand skill.
- Dev server: `cd harch-security-repo && npm run dev` (port 3000, detached with setsid).
  Preview check: `node skills/fullstack-dev/scripts/preview-check.mjs --log <log>`.

## 4. Methodology (from REA-Web + anthropic frontend-design, adapted)

### 4.1 Investigation — discover BEHAVIOR, not looks
For every page of a reference: open at 1440×900 AND 390×844. Scroll in ~700px steps,
capturing each state. Hover every nav item, button, card. Click every tab, stepper,
accordion. Screenshot every state change. Extract computed reality with
`agent-browser eval`:
- All `@keyframes` + animation names in use: walk `document.styleSheets`.
- `:root` custom properties (design tokens).
- Elements with `animation`/`transition` inline + their computed timing.
Record a table per page: `Showcase | Pattern | States | Trigger | Auto-plays | Source`.

### 4.2 Motion spec — one row per distinct animation
`Animation | Elements | Trigger | From→To | Duration | Stagger | Easing | Repeats | Source`
Rules: cheapest tool that works (CSS keyframes > IO class toggle > rAF); visible by
default (gate on `html.js`); reveals fire once; end state = resting layout; animate
transform/opacity only; stagger 30–110ms; loops pause when offscreen (IO); every row has
a reduced-motion path.

### 4.3 Micro-interaction state table — per element type
`Element | Rest | Hover | Press | Focus-visible | Source`. CSS transitions only (retarget),
never `transition: all`, never animate layout props; hover gated on
`@media (hover:hover) and (pointer:fine)`; focus rings instant.

### 4.4 Showcase rule
If a visitor can operate it on the reference, it must operate on Harch (real DOM, ARIA,
keyboard). Product "screens" are simulated interfaces built from real DOM (never images,
never videos): window chrome, sidebars, rows, chips, dials, diffs, terminals.

### 4.5 Design discipline (frontend-design skill)
Spend boldness in ONE place per page. Motion that answers action beats ambient noise.
Copy: active voice, CTAs name the action, one vocabulary everywhere. Self-critique from
screenshots ("remove one accessory"). Numbered markers only for true sequences.
Note: Harch's paper/ink/acid + mono-label system predates this mission and is pinned by
the client — it stays even where it resembles a "default look".

## 5. Harch component library (chantier 127+ — reuse before building)

- `components/fx/`: `Corners` (4 corner pixels, --pxc color), `Scramble` (hover/view
  resolve), `useAutoAdvance` + `AdvanceBar` (step machine with pin-on-click, progress bar),
  `useTypewriter`, `useMotionOK`.
- `components/mocks/`: `ConsoleApp` (full simulated product window), `Terminal`,
  `FindingDetail`, `ScanReport`, `PrReview`, `CloudGraph` — all "real software" DOM mocks.
- CSS motion helpers in globals.css: `.h-rise/.h-pop/.h-swap/.h-ripple/.h-ping/.h-blink/
  .h-breathe/.h-float/.h-comet/.h-marquee/.h-type(-loop)/.h-glint/.h-advance/.h-segfill`,
  `.segbar`, `.h-underline`, `.nav-ul`, `.fx-wipe`, `.px-corner`, `.draw-line`.
- Shared layout: `PageHero/SectionHead/FeatureGrid/CrossLinker/ClosingCta/FaqBlock` in
  `components/page.tsx`; `Reveal` in components/reveal.tsx.

## 6. QA gates (all must pass before any commit)

1. `npx tsc --noEmit` — zero errors.
2. `npm run build` — zero errors, all routes static.
3. `python3 scripts/e2e_v2_production.py http://127.0.0.1:3100` after `next start -p 3100`
   — 0 failures (Vercel-only redirects exempt).
4. Browser QA on BOTH viewports (1440×900, 390×844): console errors, hydration errors
   (fresh console count = 0), no horizontal overflow, mega-menu + accordions operable.
5. VLM design review of key-region captures; findings classified blocking/should-fix/note;
   each finding needs location + evidence. Fix and re-capture until clean.
6. Compare against reference captures at matching viewports; list gaps; fix top gaps.

## 7. Deployment workflow (never change it)

Git identity: `Vitalcheffe <amineharchelkorane5@gmail.com>`, 100% commits GPG-signed.
**The sandbox is recycled between sessions** — the signing key does not survive. Each
session: generate a fresh key under `GNUPGHOME=/home/z/my-project/.gnupg`, register its
public key via the PAT (`admin:gpg_key` scope, field `armored_public_key` — the account
already carries one key per session), then `git config gpg.program
"scripts/gpg-wrapper.sh"` + `user.signingkey` + `commit.gpgsign true`; verify "Good
signature" with `git log --show-signatures`.
Push with the PAT via `GIT_ASKPASS` (a script that reads the token from the
environment) — never embed the token in a remote URL, argv or a file.
After pushing, poll `api.github.com/repos/HarchCorp/harch-security/commits/<sha>/status`
until `Vercel – harchsecurity` reports success (the Git integration auto-deploys every
push to main — the CLI-deploy workflow is manual-only, free-plan upload quota), then
verify the new build live on `https://harchsecurity.tech` (marker grep + viewport
captures). Domain attachments are managed by the `Ops — production domain` workflow.

## 8. Reference behavior notes (live-browser findings)

Homepage behavior, confirmed live at 1440×900 (Dec 2026 session):
- Announcement bar: two mirrored canvas waves scroll pixel-dither bands in 6 blues; center
  text + "READ THE LAUNCH" mono CTA. Marquee-free — the wave IS the motion.
- Nav: hover opens a two-column mega panel after ~80ms intent; underline animates with
  steps(); panel has pixel icon rows (7×7 bitmaps) + right context column (sample-report
  doc art with pop-in rows + blinking cursor); footer link inside panel.
- Hero: pixel-art ocean canvas (2560px art, dither bands at per-band speeds, glint sprite
  every 8s) + FULL simulated SaaS window (navy sidebar: active item highlight, in-flight
  runs with 4-segment progress bars, "3 found" red signal bars; light main: greeting,
  coverage chips, open-findings card with stacked severity bar + self-drawing SVG
  sparkline + date axis; right rail: scans/PRs/fixes cards; "Fix these first" list with
  severity sparkbars) + floating stat cards with corner pixels + CVSS ring.
- Kill chain: isometric pixel route image; lit-flaw mask fades in; breach glow radial;
  breathing vault; 3 offset-path packets (lead+2 trails, 4.6s); callout chips pop per step;
  4-step stepper auto-advances (~7s) and drives phases.
- Runs: 5-row accordion auto-advances with bottom progress bar; right pipeline SVG:
  actors→hub (ripple rings)→surface trays; per-step path draw + comet + outcome card rows
  staggering 90ms apart; terminal variant types an MCP transcript.
- Bench chart: segmented 6px/8px repeating-gradient bars; winner row inset accent.
- Trust: certificate SVG with dashed strokes self-drawing (900ms), glint sweep ×2,
  blink/shake micro-anims on data points.
- Footer: terminal-tree link columns with scramble-on-hover; giant pixel wordmark at base;
  "Ask AI about Trident" tiles with prefilled prompts; SOC 2 chip; BACK TO TOP.
- Motion system: NO animation libraries at all — CSS keyframes + IO + rAF canvas + SMIL.
  Workhorse easing cubic-bezier(.32,.72,0,1) (identical philosophy to --ease-harch).
  Reveal = opacity 0 + 16px rise, once, staggered 80–180ms.
- /attack page: 4-row accordion with 7s top advance bar auto-cycling; each row opens a
  full mock (finding detail w/ CVSS dial + reproduction steps + curl; scan report w/ delta
  tiles New/Fixed/Still there/Came back; GitHub PR diff w/ bot comment + commit buttons;
  cloud node graph w/ active borders + hop chips); 01/04 pager with prev/next.
- Mobile (390): hero app mock collapses sidebar; kill chain becomes vertical numbered
  timeline; menus become sheet with grouped accordions.

(This section is extended as new investigation rounds happen. Full page-by-page data in
docs/design/trident-behavior-notes.md in the repo.)

## 9. Known traps (do not re-learn these)

- Hydration: never read `document`/`window` during render in client components (AdvanceBar
  learned this). `<html>` needs `suppressHydrationWarning` (js-class injection script).
- agent-browser `eval` dispatchEvent does NOT trigger React hover handlers — use
  `agent-browser hover @ref` from a snapshot, or real `find text X hover`.
- Smooth-scroll (CSS `scroll-behavior`) breaks programmatic scrollIntoView captures —
  set `document.documentElement.style.scrollBehavior='auto'` before scripted scrolls.
- VLM sometimes answers with code instead of analysis — re-prompt or simplify the image.
- Screenshots of the reference live in `/home/z/my-project/qa-trident-ref/` (NOT in the
  public repo — no competitor imagery on GitHub). Text notes only in the repo.
- Console buffer accumulates across reloads: `agent-browser console --clear` before
  counting fresh errors.
- `agent-browser eval` shares one JS context per page — wrap probe scripts in IIFEs or
  `const` re-declaration throws.
- `next start` spawns a process named `next-server (v1…)` — `pkill -f "next start"` does
  NOT kill it. Find the pid with `ss -tlnp | grep <port>` and `kill` it, or a stale server
  serves the old build and you chase ghosts.
- Viewport-based breakpoints (sm:/lg:) inside component mocks break when the mock is
  placed in a narrow column (product-hero visual): the homepage-wide layout activates
  inside a 600px container. Long-term fix: container queries. Chantier-128 workaround:
  `compact` prop + tighter paddings + hero scale `display-1-paired` (56px class, matching
  the reference's product-hero scale).
- Ambient canvas art must be probed, not trusted: "paints" ≠ "visible" (alpha too low,
  below the fold, or washed out by an overlay gradient). Probe with getImageData AND
  check element rects vs viewport, then VLM the capture.
- ASCII/character art legibility: uniform density beats gradient ramps at low opacity
  (sparse top rows make letterforms collapse); vertically double pixels for presence;
  ~13% cream on night is the legible-faint floor.
- The reference's own site throws React #418 hydration errors — don't inherit anxiety
  from their console; clear yours and count fresh.
- **THE CHANTIER-131 LESSON — the sandbox is recycled between sessions**: anything not
  pushed to GitHub is destroyed. The 131 agent's three signed commits, its evidence
  package and its .gnupg keyring were wiped with its sandbox; the SHAs 404 on GitHub and
  the whole chantier had to be rebuilt. Rule: push every chantier the moment it is green;
  keep evidence inside the repo (`qa/chantierNN/`) — never only in
  /home/z/my-project/download/; re-create the signing key each session (see §7).

## 10. Chantier 128 — what shipped (the A→Z round)

Live-browser investigation (evidence: /home/z/my-project/qa-trident-ref/, 64 captures +
keyframes/tokens/widgets JSON) → behavior notes at docs/design/trident-behavior-notes.md.
Shipped on top of 127:
- `components/fx/signal-field.tsx` — ambient hero canvas (3 layered ink sine-bands +
  halftone crest cells + drifting acid live cells; rAF, offscreen/visibility pause,
  reduced-motion static frame). Baselines 0.55/0.65/0.76 so crests show at first paint.
- Kill-chain 2.0: stepped circuit route, per-step MOVING corner brackets (SVG g with CSS
  transform transition), flaw ignition (red scatter squares + radial glow), 4-column
  auto-advancing stepper (mobile keeps vertical), artifact panel below.
- Product pages: PageHero `visual` variant (paired headline+machine at 56px scale) with
  per-mock compact modes; sticky scroll-spy tours (`components/platform/tour.tsx`) with
  overlay chips + corner framing; per-stop honest status chips.
- How-it-works: sticky left step column + tick-strip rail + scroll-synced panels
  (`components/how-it-works/journey.tsx`); RetestLedger + MiniTermCover extracted to
  `components/mocks/` for reuse.
- Chrome: tone-aware header (`data-tone` + scroll probe), live Lockup sweep on mount,
  mega-menu proof-sheet context art (rows pop in), Ask-AI footer tiles with honest
  prefilled prompts, ASCII dot-matrix wordmark (`components/fx/ascii-wordmark.tsx`).
- Writing index: featured dark card + typed terminal covers everywhere.
- AdvanceBar now holds full-width when pinned (was vanishing).

Ship record: commit f536850 (GPG Good signature, Vitalcheffe), pushed, both Vercel
projects success, verified live on https://harchsecurity.tech (console + Ask-AI markers,
HTTP 200). E2E 32/37 (0 fail), 0 console/hydration errors, 0 overflow, both viewports.

## 11. Where Harch already EXCEEDS the reference (do not level down)

- The console mock is ALIVE at rest (typing line, blinking dots, progress bars) — the
  reference's hero mock is static until scrolled.
- Honesty system: fictional-target captions, "The Bar" protocol diagram instead of a
  benchmark scoreboard, pre-pilot status chips everywhere, Ask-AI prompts that ask for
  what exists vs planned.
- Header/nav legibility (VLM-judged better than the reference's blue-on-blue).

## 12. Chantier 129 — the operable machine (the second deep investigation)

Investigation upgrade: scripted `r129_probe` (Playwright, saved in workspace scripts/) —
scroll-through + hover/click captures + JSON behavior profile per page (keyframes,
:hover-transform rules, sticky, canvases, SMIL, tab/accordion census). Verified with
VLM reviews of BOTH sites at matching viewports.

**The decisive insight:** the reference is quiet AT REST (0–1 running animations on
product pages) — its motion is SCROLL-ARMED one-shot choreography ([data-armed] →
bespoke keyframe families) plus 20–30 operable tab controls per page. Harch had zero
tabs/canvas/SMIL on product pages. The gap was OPERABILITY + ARMED SEQUENCES, not
ambient loops.

**Shipped:** `Arm` + arm-* choreography CSS (pop/rise/slide/settle/grow/wipe/dot/lit/
join/dash, --ai×--astep stagger), `CountUp`, `MockTabs` (ARIA + arrows), `ScatterField`
canvas, `.mtab/.dchip/.sdot/.lift`. Mocks: FindingDetail 2.0 (delta ledger + 4 tabs),
SetupWizard (operable 4 steps), ExploitProof (request→verdict pairs), ScanReport 2.0
(Report/Trace + blame popover), CodeToCloud (armed 4-card chain, PR canon #482→#512),
PrReview 2.0 (comment thread + checks + SMIL pipeline), AttackPath (swimlanes, wires
draw hop by hop, PR card slide-in), ScannersOneList (VLM 9/10), AgentIde (generic
editor, sequenced MCP calls), McpOrbit (honest, no-vendor-chrome). ClosingCta gained
the particle field on 15 pages.

## 13. New traps learned (129)

- **CSS layer war**: rules in `@layer components` LOSE to Tailwind utilities
  regardless of specificity — the tone-aware header bg was silently dead. Fix at the
  component (swap utility per state), or use unlayered/!important for state overrides.
- **Masked mobile spill**: nowrap buttons + `min-width:auto` grid items widen implicit
  mobile tracks (574px!); `overflow-x: clip` on html hides it from scrollWidth checks.
  Fix: `grid-cols-1` explicit + `min-w-0` on items. PROBE with an ancestor-aware
  right-edge sweep (contained = has an overflow ancestor that fits the viewport),
  never trust document.scrollWidth alone.
- Chips can exceed the viewport: `.chip{max-width:100%}` + wrap under 420px;
  keep status labels short (the note span carries detail).
- A chip > its row, a label > its node, a caption > its curve: VLM catches these
  when section captures miss them — VLM every new mock region BEFORE shipping.
- VLM reads scrollable containers (code blocks, tab strips) as "clipped" in static
  shots — verify with scrollWidth vs clientWidth probes before "fixing".
- animateMotion in a stretched viewBox (preserveAspectRatio="none") distorts the
  traveling dot — skip it there or use true coordinates.
- Site canon ledger (keep IDs consistent everywhere): flaw introduced in PR #482
  ("relax order lookup"), fixed by PR #512, PR #491 = the separate invoices finding.

## 14. Ship record — chantier 129

Commit 84ecf79 (GPG Good signature, Vitalcheffe), pushed, both Vercel projects
success, verified LIVE on https://harchsecurity.tech (wizard + tabs + 06→01 chip +
MCP hub present, 0 console errors). QA: tsc 0, build 0 (39/39 static), 25/25
interaction checks, 16/16 mobile spill-clean (ancestor-aware probe), VLM rounds:
wizard 8.5→fixed, finding window 9/10, scanners 9/10, orbit 9/10 after fixes;
mobile finding window mechanically verified (swipeable pre/tabs, wrapped chips).

## 15. Chantier 130 — the three flagship experiences

**The canon module** (`components/canon.ts`): one source of truth for the Meridian
engagement — FINDINGS (F-001 IDOR came-back canon + F-002 exports bucket + F-003 invoices
PR #491 + F-004 login rate limit + F-005 verbose errors), DROPPED (C-017, C-021), ENGAGEMENT
(HR-041, 214 endpoints, run 041→061), DAYS (5 scrub states: 01/03/12/21/68). Every mock
imports from it — one story, many surfaces. Extend the canon, never fork it.

**Shipped:**
1. `/report` — the flagship report reader. Toolbar (print via @media-print token flip,
   copy-as-JSON → clipboard), reading progress bar, sticky contents rail with scroll-spy
   (findings win the batch over sections), severity/status filters that filter rail + flow,
   FindingCase: 5 tabs (Repro/Evidence/Path/Solution/History), EXPANDABLE request/response
   pairs (wrap, don't scroll), attack-path chain, code diff + remediation, custody timeline,
   prev/next + global arrow-key walking (guarded: only when target is not a button/tab —
   `t instanceof Element && t.closest(...)`; document has no .closest!).
2. `/how-it-works` — EngagementConsole: 5-day scrubber (useAutoAdvance 8s, click pins),
   agent roster (sdot states), findings ledger rows re-pop per day, remediation segments,
   run log types line-by-line (useFeed: setInterval 750ms, gated on inView+motionOK).
   Ends at "day 68 — came back": the honesty beat.
3. Solutions pages each got a DISTINCT demo (no shared illustration):
   startups=DealDesk (questionnaire answered by artifacts, answers link /report anchors),
   security-teams=RedTeamOps (triage: real filters, row→case panel, dropped visible),
   engineering-teams=DeliverySurfaces (3 MockTabs: PR comment+diff+merge gate / CLI command
   chips that swap output / editor inline hint), enterprise=EstateMap (unit cards auto-rotate,
   rollup panel drills, per-unit findings link the report).
4. Coherence: mega-menu Platform item + context art → /report, footer tree, sitemap,
   homepage proof card → /report, black-box tour explore → /report, report → story strip
   (console/triage/finding). Engagement console footer → /report#findings.

**New traps learned (130):**
- IntersectionObserver batch order is UNDEFINED: when a section and its child finding
  intersect in the same batch, collect ids first, then apply (finding wins; section still
  updates). Sequential setActive calls inside the loop lose to the last random entry.
- `e.target` of keydown can be `document` (no .closest) — guard with `instanceof Element`.
- Absolutely-positioned copy buttons over code blocks collide with content on narrow
  viewports — put the action in a row, not an overlay.
- `.mtab` on mobile: 0.625rem + px .45rem fits 5 tabs in 390px minus page paddings;
  overflow hint = class-toggled CSS mask (`mtab-more`), removed when scrolled to end.
- A 5-item strip in `grid-cols-3` on mobile leaves a holey 6th cell — count items so
  rows fill (6 stats), or span the last.
- Evidence JSON in half-width pre: use whitespace-pre-wrap + break-all (wrap > scroll
  for report evidence); code that users copy verbatim keeps horizontal scroll.
- VLM flags sticky-header overlap on every `scrollIntoView({block:'start'})` capture —
  test artifact, not a defect; add scroll-mt for real anchors only.
- Hydration races make click() tests lie — wait ≥2.5s after load before interaction
  assertions in prod builds.

QA record (130): tsc 0, build 40/40 static, e2e 33/38+5 vercel-only/0 fail, sweep 14 route×viewport
= 0 console errors, 0 spill (ancestor-aware probe), interactions live-verified (filters,
tabs, expand, arrows, scrubbers, pins, clipboard, print), VLM rounds: report 7.5/10 ship,
console 7→ship, estate 9/10 ship, dealdesk 8/10 ship, mobile re-reviews confirmed fixes.

## 16. Chantier 132 — the lost 131 rebuilt, the production domain reattached

**Recovery first.** The 131 sandbox was recycled: its three signed commits were
never pushed (404 on GitHub) and the evidence package + keyring were wiped.
Recovered from the real remote (main = 130-b), re-created the session signing
key (registered via `admin:gpg_key` — field `armored_public_key`), and moved
the production domain onto the live project with the `Ops — production domain`
workflow (the domain had been 404 since 2026-12-23, attached to the retired
project). The CLI-deploy workflow is now manual-only: the Vercel free-plan
upload quota (api-upload-free, 5000/24h) failed it on every push from 127 on;
the GitHub↔Vercel Git integration deploys every push to main (poll the
`Vercel – harchsecurity` commit status, then verify the domain live).

**Shipped (the visual foundation, rebuilt past 131):** centered hero with
display ~86px and a 980px console running under the fold (322px visible at
first paint), floating evidence cards (severity histogram, CVSS, coverage),
SignalField presence +40% / fade retargeted; kill chain full-bleed with a
per-step lit route (glow twin), erratic red breach run-in, five node forms
(origin/surface/flaw/code/vault), curved PR branch, per-node forensic
metadata; the runs pipeline as a night hero-object (halo hub, acid surface
chips, consequence chip); essays titles +25% + card fixes; footer grid+glow.
QA: tsc 0, build green, 0 console errors, 0 spill both viewports; VLM: essays
8/10 = reference parity. Evidence: `qa/chantier132/`.

**New traps learned (132):**
- Fold-budget geometry: the announcement bar + header eat ~104px of the
  viewport before the hero even starts. Probe with getBoundingClientRect on
  the hero elements (`console_top`, `visible`) — four geometry-driven rounds
  moved the console from 70px visible to 322px; opinions did not.
- Display size vs line length: at 6.5rem "the way an attacker would." wraps to
  three lines in a 1240px container (≈26 chars × ~0.5em). Set the clamp from
  the LONGEST line, not the average.
- VLM comparison cadence: cap it at "max 3 gaps / max 3 leads" per composite —
  long lists diverge; short lists converge in one or two rounds.
- Composites with reference imagery never enter this public repo; Harch-only
  captures do (qa/chantierNN/) — that is the durable evidence trail.
- Chantier 133 queue (from the VLM): essays featured-card void + fold payoff;
  loop collapsed-weight ~24px; hero atmosphere depth; then the SUBPAGE
  reconstruction audit (platform, how-it-works, about, writing, report
  reader, solutions) — each page with its own art direction.

## 17. Chantier 135 — the Trident-fidelity reconstruction (the direction change)

The client's directive: the reference IS the specification — faithful grayscale
translation, no creative deviation. Method: fresh 16-route live probe of the reference
(timestamped frames + DOM facts), the same probe over the Harch build, fix, re-probe,
VLM rounds on stacked montages. Route matrix verdicts: home / products / split
heroes / hubs at 8-9/10 and 92%; how-it-works and the solutions subpage diagrams
still carry 133 identities in places (queued).

Shipped: the graphite token system (see section 2), the measured type scale, night
home hero (SignalField night + twin glows + skewed dense-dither streak + bracketed
badge), PageHero rebuilt into three grammars (centered stack with the window cropped
at the section floor / asymmetric split with the window absolutely placed at x 36-40
percent bleeding off the right edge at y about 495 / light hub), per-page hero tones
(black-box dark; pr-review, cloud, white-box, agents light; cloud + white-box at
108px), 2-line hero titles, the charcoal CTA band, 40px dither-wave announcement,
64px mono-tracked chrome, the writing index rebuilt (76px/400 + rules/stats ledger +
split featured plate with halftone dither art), solutions proof card lightened,
about all-light with bordered facts cells, agents editor window in fold,
ScatterField particle bands in standard heroes.

New traps learned (135):
- The VLM reads half-width side-by-side montages as clipped/offset — build STACKED
  full-width montages (reference above, reconstruction below) for honest
  comparisons, and treat cut-at-the-bottom-edge flags below y=900 as fold-crop noise.
- Verify every VLM overlap/clipping claim with a DOM intersection probe before
  fixing — montage seams manufacture defects that do not exist.
- A hero at 90px needs 2-LINE titles (max ~28 chars per line at 1280px) — 4-line
  h1s push the product window below the fold; restructure the copy, never the scale.
- The asymmetric split hero: the window must be ABSOLUTELY placed (top ~390px in
  the section, left ~36-40 percent, bleeding off the right edge) and the section
  needs an explicit min-height or it collapses under the out-of-flow window.
- Legacy bug hunt pays: grid-cols-inmax( (a 133 typo) silently killed the solutions
  hero grid for two chantiers — grep for malformed arbitrary-value classes.
- getPropertyValue with camelCase (fontSize) returns the empty string — always use
  kebab-case (font-size) in probe scripts.

## 18. Chantier 137 — the reference's own two-button system, the cream CTA strip, the fold cards

Fresh behavioral probe of every weak queue item, then six rebuild rounds. What
the probe found (all measured on the live reference):

- The reference runs TWO button languages: the **hero CTA pair is 16px
  sentence-case sans PILLS** (radius 20px, h 56, filled primary + bordered
  transparent secondary); the mono uppercase button is chrome only (nav,
  announcement bars, the final CTA strip). Harch now mirrors the split:
  `.btn-hero`/`.btn-hero-fill`/`.btn-hero-line` in globals.css + `HeroPair`
  in ui.tsx for heroes; the notched mono button stays the chrome CTA.
- The reference's CTA strip is h 464, and its staircase rises over the DARK
  night gap (not the light section) — it works because the saturated blue
  contrasts the dark ground. The graphite translation that keeps that pop:
  the **cream band (#f1f1f3) with ink type** and a cream staircase. The
  charcoal #1f1f24 band is INVISIBLE as a staircase over the night ground.
- The reference's research band (803px): header row with filled accent
  button → ONE featured card split essay-left / bench-table-right (the row
  grammar: name+sub | segmented barcode bar | score | second numeric,
  tinted winner) → 3-card row of CATEGORY/SUBCATEGORY chips over a
  hairline. Harch's honest bench: the Meridian engagement ledger (severity
  barcode bars, the came-back finding as the winner row, fiction footer).
- The pr-review hero mock is a LIGHT GitHub PR page replica (chrome bar,
  repo tabs with counts, PR header + Open pill + merge line, tab row with
  diff stats, file tree rail, unified diff, inline bot comment) — PrPage.
- The how-it-works hero = a loud band asymmetric split; solutions folds
  carry framed product cards (cadence diagram / ledger / line-comment /
  estate map — `hero-cards.tsx`).

New traps learned (137):

- **A staircase only exists where its color contrasts BOTH neighbors** —
  paint a band edge treatment only after checking what actually sits above
  and below it at that scroll position (the 160px gaps are the page's ground
  color, not the neighboring band's).
- **Branch order in a multi-grammar hero component is load-bearing**:
  `if (visual)` must come AFTER `if (paired)` or paired+visual pages render
  the dark stack hero. The bug is invisible in the code and loud in the
  capture.
- The hero CTA pair being pills (not mono notched) survived three VLM
  comparisons at 78-94 — when the reference's own grammar contradicts the
  site's established button identity, the reference wins on heroes; the
  chrome grammar stays mono.
- A tiny mono caption at cream-3 on the band tone is below the legibility
  floor — cream-2 minimum for any mono caption on charcoal bands.
- agent-browser eval returning "" on a fresh page = the page had not
  finished loading; re-open or sleep before probing.

Ship record: tsc 0, build 40/40, e2e 0 fails / 0 console / 0 spill (both
viewports), VLM stacked montages: research 94, code-review 88, how 88,
startups 78, FinalCta staircase + rails confirmed. Evidence: qa/chantier137/.

## 19. Chantier 138 — the empty-air discovery (band one carries cards)

The cycle's probe of the reference's band one found the largest single gap
of the chantier: the "One team. Three ways in." band (h 900) is NOT a
statement band — under its headline sit three 384×480 illustration cards
(Black-box / White-box / PR review): a bordered square frame of dithered
isometric pixel art, the 30px title row with the arrow at the right edge,
the one-line sub. Harch had shipped that band as two lines of text over
640px of "deliberate air". **Lesson: measure what the band CONTAINS at
every scroll position, not only its height** — a height-matched band with
missing content is still an empty band.

Shipped: `ways-cards.tsx` — the three cards with Harch's own dithered SVG
pixel art (Bayer 4×4 ordered dither clipped to iso polygons; patterns from
the reference, pixels ours: cube-with-door / open-wireframe-with-layers /
two-lines-through-one-gate), the statement band rebuilt to carry them, the
runs band re-titled to the reference's grammar. Montage 92/100, mobile
clean, e2e 0.

## 20. Chantier 142 — the depth/composition grammars (nine agents, live)

The chantier that closed craft, not correctness. New reusable grammars,
all measured on both live sites and verified on production:

1. **The scroll-walk (runs):** an authored-height track (`lg:h-[2100px]`)
   holding a STICKY two-plane composition sized to the viewport budget
   (≤ ~804px at 900: pipeline panel + capped artifact window left, the
   480px step list right). Progress-mapped activation: step =
   floor(((0.6vh − trackTop) / (trackH + 0.2vh)) × count). Click pins.
   Verify the mapping at 10%/50%/85% and the pin-hold at the end.
2. **The tonal shadow scale:** six families (micro/ring/card/lift/window/lit,
   avg α≈0.15) replacing all big-drop shadows; night surfaces get cut-line
   rings (white at 5%) + inset lit edges, not heavier drops.
3. **The mobile glimpse:** below lg the full mock NEVER renders — a capped
   strip (h≈216px) with a bottom fade + one floating card over it; the
   full window returns at lg. Never scale a desktop render down (mock
   internals are viewport-responsive); crop instead.
4. **The hero depth stack:** 5 planes (tall tonal plane / living canvas /
   tone dot-grid / ray sheen / z-1 vignette) + 6 floaters on 3 z-planes
   (2 flanking micro-chips at headline midline, score badge at window
   corner, negative-z polygon cluster, 2 evidence cards).
5. **The asymmetric heading row:** display h2 ≈728px left + muted para
   ≈416px right, baseline-aligned (`items-end`) — the reference's section
   header grammar, not the symmetric stack.
6. **Two-tone h1 discipline:** the accent breaks to its own muted BLOCK
   line; paired solution heroes run 48px (the reference's solutions
   scale) while hubs keep 64px. Font-metrics trap: Space Grotesk at 64px
   needs 778px for "the way an attacker would." — do NOT import the
   reference's 620px measure across fonts; measure the natural line width
   (clone with `white-space:nowrap; display:inline; font:inherit`) first.
7. **The data canon (§10):** one Meridian story everywhere — 02 open
   (IDOR 8.2/68d + Exports 9.1/34d OPEN), 12 closed/30d, Code 04, the
   endpoint /api/v1/orders/:id; the trend label "14 open" is the
   30-days-ago point (14−12=02), not a contradiction.
8. **Editorial register:** 19px/1.65 at a 600px measure (576 guides),
   ramp 58/32/22; `text-balance` stays OFF on authored two-tone h1s.

New traps: the tool-output display can EAT BRACKET CHARACTERS (a
`const [mobileOpen…]` line "corrupted" only in the terminal echo — hexdump
before believing a syntax error); a footer rendered by BOTH page.tsx and
layout.tsx survives four chantiers of geometry sweeps — diff the DOM count
(`<footer>` ×2), not the CSS.
