# 08 — Design System (Harch Security)

> **Note Chantier 34 (2026-12-04).** Ce document reste valable pour le
> site vitrine (générateur statique). Sa partie « platform operator UI »
> (`/console`) décrit l'application opérateur retirée du dépôt au
> Chantier 34 — conservée comme trace historique. Voir
> `docs/34_CHANTIER34_RAPPORT_FINAL.md`.


> Two surfaces, two registers: the **marketing site** (static generator,
> `site/src/harch/`) and the **platform operator UI** (`/console`).
> Site design system v5 "Dark Console" (2026-11) — dark cinematic base with a
> single electric-cyan signature, set after a VLM-assisted audit against
> Cloudflare / CrowdStrike / Wiz references.

## Marketing site — v5 "Dark Console" (`assets/css/main.css`)

### Palette (CSS custom properties)

| Token | Value | Use |
|---|---|---|
| `--bg0` | `#05070D` | page base |
| `--bg1` | `#070B15` | alternate sections, breadcrumb |
| `--bg2` | `#0B1220` | cards, FAQ, chips |
| `--bg3` | `#101A30` | elevated surfaces (card hover) |
| `--line` | `rgba(151,168,204,.13)` | hairline borders |
| `--line2` | `rgba(151,168,204,.3)` | control borders |
| `--text` | `#E9EEF9` | body text |
| `--muted` | `#A6B3CE` | secondary text |
| `--dim` | `#71809F` | tertiary / labels |
| `--cyan` | `#00E0FF` | **signature accent** (links, icons, eyebrows, focus) |
| `--azure` | `#3D8BFF` | gradient partner |
| `--violet` | `#8B5CFF` | secondary gradient stop |
| `--green` | `#3DFFA0` | terminal OK, live status |
| `--red` | `#FF5D6E` | incident channel (topbar chip) |
| `--grad` | `135deg #00E0FF → #3D8BFF → #8B5CFF` | primary buttons, stat numerals, logo |

One accent, everywhere. No amber/gold in the site UI (reserved for the
terminal window dots only, which mimic macOS chrome).

### Typography

- Display (H1–H3, wordmark, stat numerals): **Space Grotesk** 600–700.
- Body / UI: **Inter** 400–700.
- Labels, eyebrows, stats captions, breadcrumb, terminal, chips headers,
  footer headers: **JetBrains Mono** 400–600, uppercase, `.14–.18em` tracking.
- H1: `clamp(34px, 4.9vw, 58px)`, `-.025em`, `text-wrap: balance`.

### Signature elements

- **Logo**: hexagon + knocked-out "H" monogram, cyan→azure gradient
  (`template.py: logo_svg()`); favicon mirrors it on `#05070D`.
- **Hero terminal**: `.term` window (dots, `harch@platform:~` title,
  coverage checks with dotted leaders, blinking block cursor). Honest by
  construction: rows state capabilities, never invented metrics.
- **Stats band**: 4 mono numerals with gradient text, computed from the data
  modules at build time (products, industries, 24/7 channel, EN·FR parity).
- **Buttons**: primary = gradient pill, dark text, cyan glow, `→` affordance
  on hover; ghost = glass with cyan hover.
- **Cards**: `--bg2`, 1px line, 18px radius, lift + cyan border + icon-chip
  fill on hover.
- **CTA band**: contained panel with gradient hairline border (mask-composite
  xor trick) and dual radial glows.
- **Section eyebrows**: `//` mono cyan prefix on every H2.

### Interaction

- Scroll reveal (IntersectionObserver, `html.js`-gated, staggered ≤8 per
  group, fully disabled under `prefers-reduced-motion`).
- Mega menus via `<details>` with hover-open on fine pointers; last two
  menus right-align to avoid viewport overflow.
- A–Z catalog: filter chips (active = gradient), search with inline glyph,
  alphabetical sort per locale.

## Platform (internal operator UI)

Deliberately restrained and dense: white surfaces, neutral borders, sky-600
section labels, emerald actions, mono metadata. It is a production tool, not
a marketing surface — no decorative gradients, honest empty states.
