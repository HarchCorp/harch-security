# ADR-006 — Harch Security brand accent

**Status:** Accepted as a reversible assumption (2026-11-28)

## Context

The Harch brand system (docs in `HarchCorp/harch-corp`) fixes the palette
(neutral-950/white, emerald-500 CTA) and typography (Inter, Space Mono), and
assigns **one accent color per subsidiary**. No accent is registered for
Harch Security yet.

## Decision

Use **sky-500** as the Harch Security accent (section labels, key stats, icon
backgrounds, hover accents — never CTAs, borders or body text, which stay on
the fixed brand system). The subsidiary's unique visual detail is a
**crosshair grid** (fine grid + small crosshairs), distinct from other
subsidiaries' scanlines/circuit traces.

## Rationale

- Defensive-security "blue team" semantics; harmonizes with the emerald
  brand thread; distinct from Water's cyan-500 and Technology's blue-500.

## Alternatives considered

- cyan-500 (assigned to Water), blue-500 (assigned to Technology),
  violet-500 (assigned to Intelligence) — avoided collisions.
- red-500 — reads as threat/alert; too aggressive for the restrained system.

## Reversibility

One Tailwind token change; no structural dependency. If the founder assigns a
different accent, update `docs/08_DESIGN_SYSTEM.md` and the `sky-*` classes.
