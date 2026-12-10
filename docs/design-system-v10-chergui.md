# Harch Security — v10 “Chergui” Design System

Reverse-engineered from harmattan.ai (9 forensic screenshots + live CSS audit).
Codename: Chergui — the Saharan wind that reaches Morocco; Harch’s answer to Harmattan’s desert-wind identity.

## Source-extracted token values (from harmattan.ai live CSS)

| Token | Reference value | Harch v10 value | Usage |
|---|---|---|---|
| `--ink` | `#0c0c0c` | `#0c0c0c` | Page dark background |
| `--ink-2` | `#121212` | `#121212` | Inner-page / alt dark bg |
| `--band` | `#1d1c1a` | `#1d1c1a` | Tonal band on dark (hover rows, cards) |
| `--band-2` | — | `#26231e` | Active band (lighter step) |
| `--paper` | `#eee9e5` (clear-beige) | `#eee9e5` | Light section background |
| `--sand` | `#dbd6c9` (desert-sand) | `#dbd6c9` | Light alt surface |
| `--taupe` | `#baae9b` (dark-beige) | `#baae9b` | Contact band bg |
| `--karakum` | `#eff0d9` | `#eff0d9` | Pale accent tint |
| `--accent` | `#fcff55` | `#fcff55` | Acid yellow — primary accent |
| `--accent-ink` | near-black | `#101008` | Text on accent |
| `--lavender` | `#a6adff` (accent-blue) | `#a6adff` | Secondary accent (badges) |
| `--olive` | `#71865d` (sonora) | `#71865d` | Tertiary (solutions) |
| `--sahara` | `#8a827b` | `#8a827b` | Muted |
| `--barkhan` | `#c1ae99` | `#c1ae99` | Warm label accent |
| `--gobi` | `#7a8185` | `#7a8185` | Cool muted (network) |
| `--gibson` | `#655c54` | `#655c54` | Deep muted (operations) |
| `--hairline` | `#2b2925` | `#2b2925` | Hairline divider on dark |
| `--hairline-l` | — | `#d6cec1` | Hairline on light |

## Typography (fluid rem scale — html { font-size: 1vw } ≥1050px, 2.08333vw ≥500px, 4.10256vw below)

Reference: Figtree (sans) + IBM Plex Mono (labels). Harch uses the same families.

| Class | Size | Weight | Line | Case | Family |
|---|---|---|---|---|---|
| `.t-hero` | 5rem | 600 | .85 | UPPER | Figtree |
| `.t-page` | 4rem | 500 | 1 | sentence | Figtree |
| `.t-page-s` | 3rem | 500 | 1 | sentence | Figtree |
| `.t-h2` | 2.5rem | 500 | 1.05 | sentence | Figtree |
| `.t-h3` | 1.5rem | 600 | 1.15 | sentence | Figtree |
| `.t-h4` | 1.25rem | 500 | 1.2 | sentence | Figtree |
| `.t-lead` | 1.5rem | 500 | 1.3 | sentence | Figtree |
| `.t-body-lg` | 1.25rem | 500 | 1.35 | sentence | Figtree |
| `.t-body` | 1rem | 500 | 1.4 | sentence | Figtree |
| `.t-body-sm` | .875rem | 500 | 1.35 | sentence | Figtree |
| `.t-xs` | .75rem | 500 | 1.4 | sentence | Figtree |
| `.t-label` | .8125rem | 500 | 1.1 | UPPER mono | IBM Plex Mono |
| `.t-label-sm` | .6875rem | 500 | 1 | UPPER mono | IBM Plex Mono |

Body default weight is 500 (Figtree Medium) — the reference’s signature medium-weight text.

## Brand signatures (must appear on every page)

1. **■ eyebrow** — small filled square + IBM Plex Mono uppercase label, `.04em` tracking.
2. **Split buttons** — `[text cell][icon cell]` two-cell construction, 0–4px radius, yellow/black/white inversions.
3. **Corner arrow ↘** — diagonal-arrow link affordance bottom-right of cards.
4. **Tonal bands** — `--band` background strips instead of borders for hover/active rows.
5. **Background grid texture** — `--paper` 0.5px lines at 5% opacity on dark sections.
6. **Photo→dark blend** — dual gradient overlay `linear-gradient(#0c0c0c 2%, transparent 40%) + linear-gradient(transparent 30%, #1d1c1a)`.
7. **Hairline feature lists** — icon + title + body between `--hairline` dividers.
8. **Numbered sections** — `01` `02` mono numerals, left column.
9. **Floating pill nav** — centered frosted dark pill, active item = white pill w/ black text.
10. **Split badge nodes** — lavender `#a6adff` and accent `#fcff55` mono badges in diagrams.

## Logo — “Sweep” mark (original)

Concentric radar arcs (3 thin strokes, opening toward 45°) + sweep beam at 45° +
small filled square at the beam terminus (ties to the ■ eyebrow system).
Wordmark: “Harch Security” — Figtree 600, sentence case.
Favicon: mark only, accent-on-ink.

## Container & grid

- 12-column grid, `.75rem` gutter, `1.5rem` side margin (reference values).
- Max content width: 93rem, full-bleed sections with 30px inset.
- Section vertical rhythm: 6–9rem desktop.

## Component anatomy

- **Header**: transparent over hero; frosted `rgba(12,12,12,.55)` + blur once scrolled; height ~4.6rem; logo left; centered pill nav; right CTA (accent split button).
- **Mega dropdown**: `rgba(18,17,15,.97)` panel, mono column labels with ■, active row `--band-2` with yellow tick; preview card right with “Know more ↘” accent link.
- **Cards**: `--band` bg, 0 radius (4px max), media top, 1.4rem text pad, title 1.5rem/600, body `#c9c6bf`, corner ↘.
- **Footer**: `--ink` bg, logo left half, mono ■ label columns right, hairline-free, mono copyright bottom-right.
- **Contact band**: `--taupe` bg, near-black text, asymmetric 2-col (■ label left, statement + black CTA right).
