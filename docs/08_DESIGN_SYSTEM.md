# 08 — Design System (Harch Security)

> Implements the Harch brand system (see `HARCH_BRAND_SYSTEM.md` and
> `HARCH_DESIGN_SYSTEM_V2.md` in `HarchCorp/harch-corp`) for the Security
> subsidiary. The accent choice is a documented assumption (ADR-006).

## Tokens

| Token | Value (Tailwind) |
|---|---|
| Background dark | `bg-neutral-950` (#0a0a0a) |
| Background light | `bg-white` |
| Surface light | `bg-neutral-50` |
| Surface dark | `bg-neutral-900` |
| Text primary (light bg) | `text-neutral-950` |
| Text primary (dark bg) | `text-white` |
| Text secondary | `text-neutral-500` / `text-neutral-600` |
| Text muted | `text-neutral-400` |
| Border light / dark | `border-neutral-200` / `border-neutral-800` |
| Brand CTA (always) | `bg-emerald-500 hover:bg-emerald-400 text-white` |
| **Security accent** | **sky-500** (labels, stats, icons, hovers) |

## Typography

- Display & body: **Inter** (`next/font/google`, `--font-inter`).
- Data/numbers/code: **Space Mono** (`--font-space-mono`).
- H1: `text-4xl sm:text-6xl lg:text-7xl font-bold tracking-tight`.
- H2: `text-2xl md:text-4xl font-bold tracking-tight`.
- Section label: `text-xs font-semibold uppercase tracking-[0.2em] text-sky-500`.

## Rules honored

- Alternating light/dark sections; `py-20 md:py-32`; container
  `mx-auto max-w-6xl px-6`.
- Primary CTA always emerald-500; secondary outline neutral.
- Cards `rounded-2xl border p-8`; badges full-round with accent dot.
- No custom hex colors, no serif fonts, no `transition-all` (colors only).
- Unique subsidiary detail: **crosshair grid** (hero, SVG) — the Security
  signature, not reused from other subsidiaries.
- The site includes a Tesla-style interactive section (three stage buttons
  switching a large screen) per the brand system's interaction mandate.

## Platform (internal operator UI)

Deliberately restrained and dense: white surfaces, neutral borders, sky-600
section labels, emerald actions, mono metadata. It is a production tool, not a
marketing surface — no decorative gradients, honest empty states.
