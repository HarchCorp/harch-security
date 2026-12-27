# Chantier 149 — « The console » — the product experience leap

**Date**: 2026-12-27
**Mandate**: a massive leap in frontend and product experience. UI, UX, modules,
interactions, animations — the best interfaces in the world (advanced SecOps
platforms, professional developer tools, intelligence systems) as the bar.
Rich interconnected modules · sophisticated navigation and workspace · interactive
operational consoles · advanced data viz and live-feeling activity · detailed
run/agent/finding/evidence interfaces · powerful filtering and contextual
interaction · deliberate motion design · responsive on every screen · one visual
language. Keep Harch's identity, logo, monochrome palette. Keep the operational
core and its safety model intact; never invent capabilities for visuals.

## The architecture decision

The site today *demonstrates* the product through marketing pages with embedded
mock windows. The leap: **the console** — a real workspace at `/console`, its own
application frame (module rail · engagement header · live status bar · command
palette), where the visitor *is* the operator. Eight routes, six modules, all
drawing from the one canon (HR-041), all honestly labeled as the reference
implementation. The marketing pages stay — and every product moment on them now
opens into the workspace.

## The modules

1. **Overview** (`/console`) — the engagement alive: request odometer, findings
   state, activity feed landing tonight's lines, the 68-day heat strip, the
   day scrub, the roster strip, the boundary strip.
2. **Runs** (`/console/runs`) — the run ledger with phase-composition bars →
   **run detail** (`/console/runs/[id]`): the journal as a *player* — play/pause/
   speed, lines landing with enforcement ticks, request counter, phase filters;
   the candidates, the investigation, the filing.
3. **Findings** (`/console/findings`) — the working queue: severity/status/
   component filters, sort, counts; **the case** (`/console/findings/[id]`):
   master-detail, the full case (repro · evidence · path · solution · history)
   with cross-links to its run, its evidence, its desk review.
4. **Evidence** (`/console/evidence`) — the store: the manifest, the
   hash-chained custody visual with a *verify the chain* walk, the pairs
   browser, "requests, not screenshots".
5. **Agents** (`/console/agents`) — the roster: kestrel, azim, the four harness
   roles — lifecycles, tonight's state, attributed findings, the inspector.
6. **Scope** (`/console/scope`) — the boundary object: the written scope, the
   ceiling held, the two boundary events, the attestation, the kill switch, the
   scope builder with its consequences.

## The interaction layer

- **The command palette** (⌘K / `/`) — hand-built: modules, findings, runs,
  evidence pairs, agents, actions ("watch the nightly", "verify the chain",
  "open the desk"), fuzzy filter, keyboard walk, grouped results.
- **Contextual cross-links** everywhere — finding → its run's journal line →
  its evidence pair → the agent that filed it → the scope rule that stopped
  the neighbor. The platform reads as one connected object graph.
- **Toasts** on actions; blink-on-change cells; staggered row landing;
  module-content transitions keyed on the route.
- Reduced-motion gated throughout — the house discipline holds.

## The data-viz set (all canon-derived)

Request sparkline with the 60/min ceiling line · the 68-day activity heat strip ·
the 214-endpoint coverage dot grid · phase-composition bars per run · the
hash-chain custody blocks · severity distribution · the day scrubber.

## Honesty model — unchanged and load-bearing

The console is the *operator-side reference implementation* of the product being
built: the demo chip sits in the workspace chrome and opens the honesty pane
(demonstrated: the working interfaces, the real generators, the canon — being
built: the engine in `core/`, tested and not yet wired to a customer's store).
No invented capability, no implied customer, no fake liveness beyond the canon's
own stamps — everything "live" is labeled as the nightly's replay.

## Validation

Local: build · typecheck · zero console errors · scrollWidth 1440/390 ·
interactions at the Playwright level (palette walk, filters, journal player,
chain verify, master-detail) · captures of every module. VLM panel (CISO buyer ·
art director · principal engineer · research lead) on every surface, defects
closed in code. Production: deploy, verify all routes, sitemap + llms.txt.

Delivery: GPG-signed commits, single push, Vercel, report in `qa/chantier149/`.
