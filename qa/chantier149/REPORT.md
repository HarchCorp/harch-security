# Chantier 149 — « The console » — the product experience leap

**Date**: 2026-12-27 · **Commit**: signed, pushed, Vercel-deployed (see §8).
**Mandate**: a massive leap in frontend and product experience — UI, UX, modules, interactions, animations, benchmarked against the best interfaces in the world (advanced SecOps platforms, professional developer tools, intelligence systems). Rich interconnected modules · sophisticated navigation and workspace · interactive operational consoles · advanced data viz and live-feeling activity · detailed run/agent/finding/evidence interfaces · powerful filtering · deliberate motion · responsive on every screen · one visual language. Keep Harch's identity, logo, monochrome palette. **Keep the operational core and its safety model intact; never invent capabilities for visuals.**

---

## 1. The architecture decision — the site becomes a product

Until 148, the product lived as *demonstrations embedded in marketing pages*. This chantier builds **the console** — `/console`, a real workspace with its own application frame:

- **A distinct app chrome**: brand strip (`harch / the console` + the honesty chip, one click from every screen), engagement header (HR-041 · Meridian · day 68 · watching · 02 open · 03 closed), **module rail** (six modules with glyphs and counts), **live status bar** (rotating ticker, agents alive, ceiling held, 0 scope drift), wall clock. On `/console` the site's marketing header and footer **step aside** (path-aware) — the workspace reads as the product itself, not a page under the website. Mobile: a bottom module tab bar, deliberately designed.
- **The command palette (⌘K / `/`)** — hand-built, no library: 30+ commands across six groups (modules, findings, runs, evidence pairs, agents, actions), subsequence fuzzy scoring with a substring bonus and a **density gate** (a scattered match is not a match), grouped results, full keyboard walk, footer count of what matches. Every object in the workspace is two keystrokes away, with its context in the hint column.
- **Motion**: module content transitions on route change (`.cs-view`), staggered tile landing (`.cs-stagger`), the request **odometer** that rolls digits, blink-on-change cells, palette spring, inspector slide, toasts (bottom-right, never over body copy), the ticker swap. All gated on `prefers-reduced-motion` — the house discipline, unchanged.

## 2. The six modules (all canon-derived — `components/canon-console.ts`, with its own derivation ledger)

1. **Overview** (`/console`) — the engagement alive: request odometer (484,233), findings/retests/surface tiles, **tonight's feed landing in sequence** (run 061's own lines, labeled replayed), the **68-day heat strip** (events marked where the canon records them — filed, reopened, the nightly rhythm), the **214-endpoint coverage dot grid** (04 carried findings lit), the **ceiling sparkline** (60/min held — the constraint as the hero graphic), the day scrubber (DAYS states), the roster strip, the boundary strip, the findings snapshot.
2. **Runs** (`/console/runs`) — the ledger's five runs as a working table (phase composition bars, filed/dropped chips, day-stamped), each row into its own module → **run detail** (`/console/runs/[id]`): the **journal player** — play/pause/replay, 1×/2×/4×, phase filters with counts, rows landing with stamps and phase tags, the request odometer running alongside, and (the buyer panel's own ask, implemented) **the proof inline**: any FILE/PROVE/RETEST line that mentions a finding opens that finding's raw request/response pair in place, one click from the full case. Run 041's 22-row canon log; the other runs' ledger facts as journal lines.
3. **Findings** (`/console/findings`) — the working queue: **severity × status × component filters + sort**, live counts, the empty state ("no finding matches every filter at once"), the severity split bars, the dropped-on-record panel → **the case** (`/console/findings/[id]`): master-detail (the queue stays in the master column — the mail-app grammar), the object tiles (endpoint, component, pairs, origin), four tab registers (**the proof · the path · the fix · the custody**), copy-the-replay to clipboard, four cross-links (the run that filed it, the proof's home, the desk's review, the report register).
4. **Evidence** (`/console/evidence`) — the store: the manifest counts, the **hash-chain visual** with its **verify walk** (12 blocks, one per beat, "first divergence: none" — the walk the core's verifier performs, replayed on the corpus; `?verify=1` deep-link autostarts it), the **pairs browser** (filter by finding, expand any pair to request/response, deep-preselect via `?pair=`), the discipline pane (capture, redaction, integrity, coverage — the covenant in the console's register).
5. **Agents** (`/console/agents`) — the roster: six cards (the named pair + four harness roles) with tonight's states, into the **inspector pane** (phase, tonight, filed findings as chips, the boundary line — the machine's curiosity never exceeds the written scope). Deep-link `?agent=kestrel`.
6. **Scope** (`/console/scope`) — the boundary object: the written scope, the authorization record, the ceiling held (sparkline), the two boundary events, the kill switch as the core executes it, the **scope builder** (seven toggleable elements, switch indicators, "in force"/"removed" states, each consequence from the record — remove staging and watch C-021's boundary disappear), the attestation summarized.

## 3. The interconnection layer — one object graph

The finding → the run that filed it → the journal line → its evidence pair → the agent that filed it → the scope rule that stopped the neighbor — every cross-link is wired in both directions. The marketing surfaces now open into the workspace: home's hero CTA ("Enter the console") and the "open the real console" chip riding the hero mock; /demo's machine-room band leads with the real console link; the run record carries "work this run in the console — the journal player"; the desk cross-links the operator's console; the report links the working queue; /status carries "The console, demonstrated" in *in the lab today* + a changelog entry. Nav mega-menu (first Platform item), drawer, footer tree, sitemap (+8 routes, 61 total), llms.txt — all carry the console, honestly described.

## 4. The honesty model — unchanged and load-bearing

The chrome itself carries the **demo chip** ("demo — what this is") that opens the honesty pane: the interfaces and generators work, every number traces to the public corpus; the engine underneath is real and tested in the open-source core, not yet wired to a customer's store; no customer has used this console. The **research-lead panel's catch** was honored in the copy: every "live" thing is labeled a **replay** ("replayed — not live" chip in the journal player, "replay the nightly" CTAs, "tonight — run 061, replayed" in the feed header). The reference agent is stated as a reference implementation; the autonomous engine remains being built.

## 5. Validation

- **Build**: `tsc` clean; production build clean — **61 routes** (8 new console routes).
- **Interaction suite (production build, Playwright)**: palette open → query "f-002" → Enter navigates to the F-002 case; Escape closes; the journal autoplays on view (9 rows in 6s), completes at 4× (23 rows), PROBE filter → 6+END; queue 5 rows, critical → 1, critical+came-back → the empty state (correct — F-002 is open); master-detail navigation F-001 → F-003; the inline proof opens F-001's GET pair from a FILE row; the chain walk verifies 12/12 (also via `?verify=1`); the agent inspector mounts and switches; the scope builder shows the staging consequence; **zero console errors** across every surface, desktop and mobile.
- **Palette relevance** (the r1 panel's catch): "retest" now returns exactly the 4 evidence pairs whose labels genuinely carry it — the density gate killed the scattered subsequence matches.
- **VLM panel** (CISO buyer · art director · principal engineer · security-research lead; r1 then r2 on the fixed surfaces):

| Surface | r1 → r2 |
|---|---|
| Overview | 8 → **9/10** |
| The palette | 9 → (relevance fixed, re-verified by query tests) |
| Runs roster | 6 → **9/10** (the illegible filed-chips, mixed when-units, dead band — all closed) |
| Journal player + inline proof | 8 → **8/10** ("the replayable, filterable journal is precisely the auditability I'd buy on") |
| Findings queue / case | 8 → **9/10** |
| Evidence store | 6.5 → **8.5/10** ("the chain-of-custody strip is the single best idea in the product") |
| Agents | 5 → fixed (the entity literal, the duplicate copy, the inspector chips — closed) |
| Scope | 6.5 → **8/10** (the "in scope" semantic inversion fixed: in force/removed; toggle affordances added) |

- **Defects the panels found, closed in the code**: the marketing footer and nav stapled to the workspace (removed on /console — path-aware chrome); ghost buttons rendering as empty bordered boxes and chips as unreadable blocks (root cause: the console frame lacked the `night` class — the `.night` variants of every component now apply); mixed "when" units (normalized to day stamps); truncation without affordance (roster lines shortened + wrap; titles line-clamped; tooltips on the heat strip, coverage grid, chain blocks); the inspector's literal `&apos;` and duplicated role text (rewritten, non-duplicative); tab active states (aria-selected now styled); the scope builder's "in scope" inversion and missing toggle affordance; the toast over body copy (bottom-right); the ceiling label clipped against the chart's top edge (rides whichever side has room); the palette's relevance ranking and footer count; the "watch the nightly" overclaim (now "replay the nightly" everywhere).
- **Mobile**: scrollWidth 390 on every console route; the bottom tab bar; **zero console errors**.

## 6. The honesty ledger — what is NOT claimed

- The console is a **reference implementation of the operator's workspace** — the data is Meridian's demonstration corpus, the module copy says so, and no screen implies a live deployment. The "live" feel is explicitly labeled replay.
- The `core/` operational kernel is not wired to any of this — the console renders the corpus; the core's journal/enforcement/chain exist and are tested in its own CI, and the console *demonstrates* their grammar (the journal player, the chain walk) without claiming to read from them.
- No customer, engagement, SLA or certification is invented anywhere. "No customer has used this console" is inside the honesty pane, one click from every screen.
- The palette indexes the workspace's own objects — it does not pretend to search the world.

## 7. What this chantier changed in the company's shape

Before 149, the product was *shown*: mock windows inside marketing pages, each a static glimpse. After 149, the product is **walkable**: a visitor opens the console and works — filters the queue, replays the nightly journal, opens a proof from a filed row, verifies the chain, removes a scope element and meets the consequence, all inside one coherent application frame with a command palette over it. The distance between "browsing a website about a security platform" and "operating a security platform" is now one keystroke — and the honesty model traveled with it: the workspace says precisely what it is, on every screen.

## 8. Delivery

Single GPG-signed commit (`feat(chantier 149 — the console): the product experience leap`): 8 routes, the shell, the palette, the journal player, six modules, the canon derivation layer, the bridges into every surface, the nav/footer/sitemap/llms.txt updates, and this report. Pushed to `main` → Vercel auto-deploys; production verified after the push (routes 200, SSR content, interactions on production, console errors 0). Evidence: this directory (`evidence/` — the capture sets, the VLM panel transcripts, the interaction transcripts).
