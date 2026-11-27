# HARCH SECURITY — World-Class Digital Experience

Repository for the complete re-launch of Harch Security's digital presence: website, brand experience, UX, design system, content architecture, localization, and SEO. Phase 0 (global design coherence) is complete; page production follows the wave plan below.

Grounded in `docs/00_FOUNDER_CONTEXT.md` — the single source of truth for strategic facts and open decisions. Nothing in this repository may contradict it.

## Phase plan

| Phase | Scope | Status |
|---|---|---|
| 0 | Global design coherence: benchmark, audiences, IA, geometry, localization, SEO architecture | Complete (`docs/design/01–06`) |
| 1 | Remaining pre-deliverables: design language, typography, color, logo & brand applications, motion principles, cinematic media strategy, component library, 17-field page specs for Wave 1 | Next |
| 2 | Wave 1 "core 30" pages (EN+FR parity) | Planned |
| 3 | Waves 2–4 across the full 187-page architecture + interactive modules (family G) | Planned |
| 4 | Performance / accessibility / SEO hardening + launch readiness | Planned |

## Phase-0 foundational documents

| # | Document | Contents |
|---|---|---|
| 01 | `docs/design/01_competitor-benchmark.md` | 40 verified world-class sites in 5 groups, 20 transferable patterns, 10 anti-patterns, 12 Harch-specific opportunities |
| 02 | `docs/design/02_audience-journeys.md` | Audience taxonomy (personas, verticals, lifecycle), "one brand, many doors" architecture, 6 journey blueprints, messaging library, objection matrix |
| 03 | `docs/design/03_sitemap-v1.md` (+ `.csv`) | 187-page architecture in 10 families A–J, URL rules, hub-and-spoke model, Wave-1 core-30, placeholder register |
| 04 | `docs/design/04_design-geometry-system.md` (+ `.json` + `.css`) | 16/8/4 grid, 4/8 spacing ladder, 2/4/8 composition, 70%-scale-feel width tiers, layout patterns, full token set |
| 05 | `docs/design/05_localization-architecture.md` | `/en/` + `/fr/` architecture, language negotiation, hreflang rules, 94-term FR security glossary, parity model, ar-MA RTL readiness |
| 06 | `docs/design/06_seo-architecture.md` (+ `.csv`) | Compliance-first SEO: ~5,000-keyword methodology, 27-cluster registry, on-page templates, technical foundation, 509 seed keywords |

## Canonical decisions (Phase 0 — binding for all later work)

1. **URL routing:** explicit `/en/` and `/fr/` prefixes for both locales; the bare `/` root is a 302 language-negotiation entry only. No default-locale ambiguity. Supersedes earlier drafts (including `docs/research/02-seo-strategy.md` and `docs/research/03-information-architecture.md`, which assumed EN-at-root; the `docs/research/` folder belongs to the previous session and is retained for reference only).
2. **Trailing slashes:** canonical URLs carry no trailing slash, except the locale roots `/en/` and `/fr/`.
3. **Page families:** A–J exactly as defined in `docs/design/03_sitemap-v1.md` — 187 pages, ceiling 200, 13 slots headroom.
4. **Placeholders:** `[PLACEHOLDER: …]` is the only representation of founder-open decisions (pricing, PASSI strategy, legal structure, hosting, launch date, first commercial service…). They are quarantined to wave 4 and never published until unblocked by the founder.
5. **Wave 1:** the "core 30" list in `docs/design/03_sitemap-v1.md` §7 is the first production batch.

## Non-negotiable rules

1. Never fabricate: no invented clients, awards, certifications, PASSI status, partnerships, metrics, or case studies.
2. No commercial claims of capabilities that do not exist — the platform today is internal production infrastructure (stage 1); customer-facing functionality arrives in stage 2.
3. EN+FR parity from day one: 100% substance parity with a both-or-neither publication gate.
4. Every page: 17-field specification, at least one interactive element, and the 10 quality gates (brand, geometry, UX, content, SEO, localization, accessibility, performance, responsiveness, fact review).
5. Geometry: 16-col desktop / 8-col tablet / 4-col mobile; 4/8 spacing multiples; 2/4/8 composition; the "70% scale feel" is achieved via layout width — never via transform scaling.
6. Cinematic understated media (original or properly licensed); no "hacker green" clichés; never imply ownership of depicted infrastructure.
7. SEO within Google Search Essentials: no keyword stuffing, no doorway pages, no fake geo pages; search volumes stay `[ESTIMATE-TBD]` until real tool data exists.

## Working agreements

- Sole-developer workflow: direct pushes to `main`; SHA verified after every push.
- No public deployment, purchases, or contractual commitments without explicit founder authorization.
- The R1 application (task state machine, RBAC, tenant isolation, model gateway, Prisma, 22 passing tests) is the evolution base; its source is imported in follow-up commits.

Maintainer: Vitalcheffe (HarchCorp)
