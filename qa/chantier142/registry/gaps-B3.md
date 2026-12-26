# GAPS REGISTER — AGENT B3 — Visual-storytelling / motion audit (chantier 142)

Agent: B3 (Team B — visual storytelling: motion-as-depth, technical-object
animation, canvas behavior, narrative objects). Viewports: desktop 1440×900 +
mobile 390×844. Reference: https://trident.security (behavior grammar only —
no assets, no copy). Target: https://harchsecurity.tech. All numbers from
live Playwright sessions; evidence root `qa/chantier142/evidence/B3/`
(472 files at close: 456 from the first run + 16 from the coherence sweep
and synthesis).

Builds on A1 (composition), B1 (depth system). Where A1/B1 fixed WHAT the
objects are, this register specifies how they must MOVE — the storytelling
layer: what moves, how much (pixel-diff % over fixed windows), when
(scroll-linked vs autonomous), with which trigger/timing/easing.

Intensity proxy: 6 frames over 6s, viewport pixel-diff > 12 tolerance.
Character classes: static (<0.05%), subtle-drift (0.05–0.1%), living
(0.1–1%), high-churn (>1%).

Severity: V1 = materially affects perceived quality; V2 = noticeable
section-level; V3 = micro/character.

---

## B3-01 — Kill-chain: static chart where the reference runs a click-advancing stage
- **Route+section:** `/` — kill-chain (night section, the 1440×376 SVG + stepper)
- **Reference evidence:** `click-probes.json` (click @ (480,746) net **+1.711%** — a stage node visibly changes state on click; 3 other nodes animate autonomously), `clk-trident-killchain-stage-*.jpg`, `timed-frames.json` (t-killchain auto 1.646% desktop, **9.124% mobile**), `time-trident-t-killchain-*.jpg`, `change-localizer.json` t-killchain-m (bursts 8.58%/2.12%)
- **Harch evidence:** `timed-frames.json` (h-killchain auto 5.293% desktop / 15.109% mobile — mostly the acid node-pulse + tab SVG), `pointer-probes.json` (harch killchain **tabs** hover diff 4.7% at tab positions vs 0.12% off-tab — tabs DO highlight), `time-harch-h-killchain-*.jpg`
- **Viewport:** 1440×900 + 390×844
- **Description:** Trident's kill-chain is an interactive DOM stage: 38 abs objects, an attacker path that draws itself, nodes that respond to clicks (net +1.71% state change measured) and re-run their cycle autonomously (mobile: 9.1% churn). Harch's is a static SVG diagram with a step strip: the pulse on the active node animates, the stepper tabs highlight on hover (4.7%) — but the diagram itself never re-stages: clicking/choosing a step does not redraw the path or re-light the stage. The section narrates by text labels, not by the attacker visibly moving stage to stage.
- **Why it matters:** The section is named "the kill chain" — the product's core story. A1-03 already prescribes the interactive DOM stage; without the motion spec the rebuilt stage would land static again. The reference's stage *tells* the intrusion; Harch's *lists* it.
- **Severity:** V1
- **Correction (element / trigger / timing):** In the A1-03 stage: each kill-chain step node (01 Internet → 05 Data) becomes a clickable stage object. On step activation (tab click OR scroll-into-view OR node click, 120ms debounce): the attacker path draws to that node via `stroke-dashoffset` from full to 0 over **500ms ease-out**, the reached nodes re-light with the existing 6px white drop-shadow glow + `h-pop` (240ms), the not-yet-reached nodes dim to opacity 0.35 (300ms fade). Active node carries the existing `h-ping` (3 instances today) but staggered per node. Reduced-motion: path snaps to state without dash animation (honor `prefers-reduced-motion` as today).

## B3-02 — Runs: no scroll-linked storytelling — 300px track vs the reference's 2000px animated loop
- **Route+section:** `/` — "The operating loop" (runs)
- **Reference evidence:** `scroll-probes.json` (sticky composition `sticky flex items-start pt-6` 1200×780 @top:96px held over the walk y 3900→5900 — `walk-trident-w-runs-*.jpg` 11 sticky shots; overlap band 16.7–17.8%), `timed-frames.json` (t-runs-a/b/c: 0.73–1.22% churn, 41 running animations — `rd-comet` ×8, `rd-draw` ×5, `rd-fade` ×12), `time-trident-t-runs-*.jpg`
- **Harch evidence:** `scroll-probes.json` (runs y=4350: **no sticky plane** — the only sticky is the console column 540×836 at earlier offsets; walk 4350→5450 = 1100px), `timed-frames.json` (h-runs-a 5.457%, h-runs-b 15.242% — churn concentrated in the console typewriter: `change-localizer.json` h-runs-b frame 3 = 15.2% viewport = typewriter line completing; 21 running animations site-wide in section), `pointer-probes.json` (runs **rows have no hover feedback**: pointer diffs 0.022–0.047% at row positions), `walk-harch-w-runs-*.jpg`
- **Viewport:** 1440×900
- **Description:** The reference's flagship section is a scroll-driven story: a sticky two-plane composition (isometric illustration + step list) that holds while the page scrolls 2000px, with 41 concurrent animations — comets traveling the loop, SVG paths drawing as steps activate. Time-in-section = substance. Harch's runs section compresses to a 1360px static view (A1-01): scroll track ≈300px, the only sustained motion is the console's typewriter text burst (15% churn at mid state), and the step rows do not even highlight on hover (0.02–0.05%).
- **Why it matters:** This is the site's operating-loop narrative — the reference makes the *loop itself* the animated object; Harch animates a terminal inside a static list. Biggest single storytelling gap (A1-01's density gap, expressed as motion).
- **Severity:** V1
- **Correction (element / trigger / timing):** With A1-01's sticky two-plane rebuild: (1) the left loop illustration carries a comet on the loop path — 2 SVG circles with `offset-path` (or dashoffset trick), period **10s and 16s** (two comets, offset), linear, uninterrupted — the reference's `rd-comet` grammar; (2) each step activation (scroll position via `IntersectionObserver` on the step list, 25% threshold) draws that step's connector path (`stroke-dashoffset` 0, **450ms ease-out**) and pops the step node (`h-pop` 240ms); (3) step list rows get hover feedback — `bg-paper-2` + border-ink transition **150ms ease-out** (today: none); (4) the console stays as the final step's visual, typewriter unchanged (correct grammar). All scroll-triggered effects respect `prefers-reduced-motion` (verified today: both sites fully honor it — ledger `reduced_motion_1440`).

## B3-03 — Hero field is pointer-dead where the reference's field tracks the cursor
- **Route+section:** `/` — hero (canvas field + floating objects)
- **Reference evidence:** `pointer-probes.json` (trident hero: drift 0.648%, pointer-move diffs 0.57–1.08%, **net up to +0.43%** — the field/chips respond to pointer position), `ptr-trident-hero-*.jpg`
- **Harch evidence:** `pointer-probes.json` (harch hero: drift 4.362%, pointer nets −0.93 to +0.03 — zero pointer response; the 4.4% churn is all autonomous console/typewriter), `ptr-harch-hero-*.jpg`, `timed-frames.json` (h-hero 2.757% vs t-hero 0.845%)
- **Viewport:** 1440×900
- **Description:** Trident's hero canvas field subtly reacts to pointer position (measured net +0.43% at mid-right positions); Harch's hero field and floaters are pointer-dead — motion is typewriter/blink/dither only. The scene doesn't acknowledge the visitor.
- **Why it matters:** Pointer-responsiveness is the difference between a scene and a video. The reference's hero "notices" the cursor; Harch's doesn't. Cheap to add on existing objects (B1-02 floaters), high perceived-craft return.
- **Severity:** V2
- **Correction (element / trigger / timing):** On `hero-cards.tsx`'s two floating cards: pointermove listener on the hero section → cards translate up to **±8px** (inverted per card for parallax), CSS `transform` transition **600ms ease-out**, clamped and rAF-throttled; disabled under `prefers-reduced-motion` (keep today's static offset). Optional: the canvas field gains a 40px-radius soft light following pointer x (paper-mode: `rgba(63,63,70,0.06)` disc). No new easing curves beyond ease-out; no bounce.

## B3-04 — `/how-it-works`: steady-state static where the reference's process states stay alive
- **Route+section:** `/how-it-works` — the 13-section process (sticky swap visual)
- **Reference evidence:** `timed-frames.json` (t-hiw-a 0.276%, t-hiw-b **0.784%**, t-hiw-c 0.150% — states keep animating at rest), `time-trident-t-hiw-*.jpg`, `scroll-probes.json` s-hiw-a/b (overlap bands 9.7–10.4%)
- **Harch evidence:** `timed-frames.json` (h-hiw-a **0.000%**, h-hiw-b 0.005%, h-hiw-c 0.611% — only state C (the console mock) lives), `time-harch-h-hiw-*.jpg`, `walk-harch-w-hiw-*.jpg` (sticky `hiw-swap` 380×540 @top:112px works)
- **Viewport:** 1440×900
- **Description:** Harch's how-it-works states are one-shot: entrance animations fire (46 page-wide, B1 count) then the page sits static (0.00–0.005%). The reference's process illustrations keep moving at rest (0.15–0.78%): loops draw, data ticks, diagrams pulse. Harch's sticky swap changes on scroll but cross-cuts without transition.
- **Why it matters:** The page that explains the method needs living objects through 10k px of reading (A1-07). Static states make a long page feel abandoned midway.
- **Severity:** V2
- **Correction (element / trigger / timing):** (1) The `hiw-swap` sticky visual gets a transition on state change: outgoing opacity 1→0 + slight y −8px over **220ms ease-in**, incoming 0→1 + y +8px→0 over **280ms ease-out** (crossfade, not hard cut); (2) each step's technical object gets ONE continuous micro-animation (reuse existing `arm-dash` on a connector line, 4s linear infinite; a blinking status dot `h-blink` 1.6s steps(2) — both already exist in the codebase); (3) target: each probed state ≥0.1% at rest (reference floor), ≤0.8% (reference ceiling — no gratuitous motion per briefing rules).

## B3-05 — Mockup-data coherence: 3 hard contradictions in the Meridian engagement story (directive §10)
- **Route+section:** `/` hero console + notes ledger + standards band; `/solutions/security-teams` LedgerCard; `/report` — cross-route data
- **Reference evidence:** n/a (internal-consistency audit of Harch's own mocks)
- **Harch evidence:** `b3coherence-verdicts.json`, `b3coherence-*-1440x900.json` (14 routes swept), live hero console full-text probe, `components/mocks/console-app.tsx` + `components/home/hero-cards.tsx` + `components/mocks/console.tsx` source reads
- **Viewport:** 1440×900
- **Description and verdict — sweep result:** 7 coherent cross-references (F-001 IDOR arc identical across 7 surfaces: 8.2/68d/orders-endpoint/come-back; kill-chain badge 05 = 5 stages; surface inventory 214/03/04/03 consistent everywhere; open-count 02 internally consistent; coupon-dropped grammar; F-ID continuity; honest "fictional target" labeling). **3 contradictions:** **X1** Exports bucket is OPEN on the hero console ("Fix these first — closes 02", Crit/High classes) + standards band ("reproduced with proof") but FIXED d21 on the homepage's own notes ledger and the solutions LedgerCard — same engagement, same finding, opposite states; **X2** console sidebar badge "Code 12" vs inventory "Repositories 04" / "04 repos watched" (every other badge matches inventory: Kill chain 05, Findings 02, Cloud 03); **X3** floating hero card headlines "Open findings 14 ↓ 37 · 30 days" while the console says 02 open / ↓ 12 closed / 30 days — the card drops the temporal qualifier (the console's trend labels 14 as the 30-days-ago value) and its closed-delta 37 contradicts 12. Soft: X4 the floating finding card's "IDOR on /api/orgs/:id/members" (8.2, reproduced) appears in no accounting (not in the 02 open, not F-001..F-005, not /report's 5 cases); X5 "across 05 assets" vs 04 distinct asset tags; X6 trend's "IDOR found" annotation sits at the 30-days-ago mark while every other surface dates the IDOR at 68d. Latent: X7 `components/mocks/console.tsx` (AgentConsole — "Exports bucket public **9.1** critical", "12 assets · 03 cloud") is imported by no route; if revived as-is it contradicts the live story.
- **Why it matters:** The site's core claim is "no invented numbers — every finding proven." Mock data that contradicts itself across mocks breaks that claim's credibility in the one place it is checkable. (Directive §10.)
- **Severity:** V2 (content-craft defect, not layout)
- **Correction (element / values):** Pick one canonical state per entity and propagate: (1) **Exports bucket = fixed d21** everywhere → hero console fix-first list shows 2 open as IDOR + a NEW second open finding (or drop "closes 02" to "closes 01" + one open); the cleanest minimal fix: standards band row 02 becomes "fixed — verified by retest" (retest-passes grammar already exists on `/` step 05); (2) sidebar **Code badge → "04"** (matches Repositories 04); (3) floating card becomes "**02** open findings · ↓ 12 · 30 days" (matches console) OR relabel to "was 14 · 30 days ago" (keeps the trend story); (4) orgs/:id/members card either gets F-006 + enters the counts (03 open → tracker sentence "The 03 open findings…") or the endpoint becomes /api/v1/orders/:id (single-story); (5) delete or reconcile the unused AgentConsole mock (X7) so the component library has one data truth; (6) trend annotation label "IDOR found" moves to the window's left edge or the finding age becomes 30d consistently.

## B3-06 — Motion character: text-burst churn, not scene-scale drift (hero + notes)
- **Route+section:** `/` — hero + notes section (system character)
- **Reference evidence:** `timed-frames.json` (t-hero 0.845% with a glint sprite crossing hundreds of px — B1 measured +148px/−296px over 3.5s; t-notes **0.000%** — the reference's notes section is fully static at rest), `change-localizer.json` t-killchain-m
- **Harch evidence:** `timed-frames.json` (h-hero 2.757%, h-notes adjacent pair **52.43%** = the reveal cascade; h-runs-b 15.2% typewriter), `change-localizer.json` h-notes frame 2 (98.7% of viewport changed in one reveal step), `time-harch-h-notes-*.jpg`
- **Viewport:** 1440×900
- **Description:** Harch's autonomous motion budget is spent on text churn (typewriter lines, blinks, reveal cascades: one notes-section reveal re-paints 98.7% of the viewport in a single step) while the reference spends its budget on slow spatial drift (glint across the scene) and keeps its notes section perfectly still. Harch animates MORE overall (hero 3.3×, mobile kill-chain 1.7×) but at the wrong scale: nothing moves at the scale of the scene.
- **Why it matters:** Animated depth ≠ animation quantity — the reference's depth impression comes from large slow motion; burst-churn reads as busy, not deep. (Measured as intensity proxy per skill; not a verdict on any single animation.)
- **Severity:** V3
- **Correction (element / timing):** (1) notes reveal cascade staggers its rows — the existing `h-rise` entrance gets per-row `animation-delay: i × 80ms` (today one 52% step repaints the whole viewport); (2) hero gets one scene-scale drift: the B1-01 tone plane translates ±40px over **24s** linear infinite; floater bob periods stretch to 8–10s (from ~2–3s); (3) typewriter cadence slows ~30% (hold 90 → 120 frames) — keeps the grammar, drops the churn share. All keep reduced-motion kills.

---

## Coverage and instruments
- Sessions: live Playwright, both sites; desktop 1440×900 + mobile 390×844
  (both) + reduced-motion 1440 contexts. 33 timed intensity records (6
  frames/6s each) across 11 paired regions + 3 extra reference probes;
  pointer-move probes on 5 objects (7 positions each); click probes on the
  reference's kill-chain stage (4 nodes); scroll-sticky probes at 11
  positions + 3 sticky walks (runs + how-it-works, both sites); change
  localization on 5 churn regions; heading/section maps on 14 route×viewport
  pairs; mockup-data coherence sweep over 14 routes ×91 mock-dense sections.
- Evidence: **472 files** — 20 JSON records (`timed-frames.json`,
  `b3-intensity-ledger.json`, `b3coherence-verdicts.json`,
  `b3coherence-*.json` ×14, `pointer-probes.json`, `click-probes.json`,
  `scroll-probes.json`, `change-localizer.json`, `locate-*.json` ×14) + 452
  frame/shot images (`time-*.jpg` 234, `walk-*.jpg` 78, `ptr-*.jpg` 52,
  `clk-*.jpg` 12, `sc-*.jpg` 24, `dbg-jump-*.jpg` 30, `locate` map pairs;
  jpeg policy).
- Instruments: `b3_common.py`, `b3_timed_frames.py`, `b3_pointer_probe.py`,
  `b3_interaction_probe.py`, `b3_scroll_probe.py`, `b3_locate.py`,
  `b3_change_localizer.py`, `b3_mocks_coherence.py` (this run), `b3_ledger.py`
  (this run — consolidated ledger + coherence verdicts).

## Not gaps (measured, matched or better — do not re-litigate)
- **Solutions hero canvases:** Harch 0.293% vs reference 0.005% (mobile
  0.15–0.25% vs 0.0) — Harch's solutions heroes are MORE alive than the
  reference's. Alive and correct.
- **Platform interiors:** `/platform/cloud` 40 running animations (1.43%/0.03%
  churn), `h-platform-4ways` 1.62%, `h-security-night` 5.87% — interior night
  canvases run; no dead interior pages (B1-10's object-density gap is the
  remaining issue, not motion health).
- **Reduced-motion:** both sites fully honor `prefers-reduced-motion`
  (≤0.03% residual = jpeg noise floor) — ledger `reduced_motion_1440`.
- **Mobile kill-chain:** Harch 15.1% vs reference 9.1% — Harch's mobile
  kill-chain animates harder than the reference's (character: text-heavy but
  alive; no dead mobile sections).
- **Sticky grammar exists:** Harch's how-it-works sticky swap (380×540
  @top:112px) and runs console column (540×836 @top:96px) both implement the
  reference's sticky pattern correctly — the gap is track length + what the
  sticky plane DOES (B3-02), not the mechanism.
- **Console typewriter:** correct grammar at correct cadence; the notes 52%
  "burst" is a one-shot reveal, not a runaway loop — only its staggering
  (B3-06) is proposed.
- **Trident runs step buttons / Harch runs rows clicks:** click probes
  recorded only for the reference's kill-chain stage (runs-region cursor
  sweep returned no clickable points at the probed offsets in both sites' runs
  columns — left column buttons exist but are below the fold at that scroll;
  not evidence of absence site-wide).
