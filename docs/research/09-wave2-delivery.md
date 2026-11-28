# 09 — Wave-2 Website Delivery (EN/FR)

> Delivery record for the second public-website wave of Harch Security:
> the founder's "GO ALL IN" directive — domain integration, cinematic
> hero, Wave-2's 50 pages, new interactive modules and the resources
> family. Companion to `08-wave1-delivery.md`.

## What shipped

**Official domain: `harchsecurity.tech`** — migrated across the entire SEO
surface (canonical `ORIGIN`, `metadataBase`, robots sitemaps,
Organization JSON-LD, legal copy) and documented without inventing any DNS
state (`docs/domain-readiness.md`: purchased, prepared, NOT connected).

**50 new pages × 2 locales** (Wave-2 of `data/seo/sitemap-plan.csv`, all
parity-gated and substance-complete):

| Family | Pages |
|---|---|
| Corporate | `/about/{vision,mission,principles,technology-philosophy}` |
| Capabilities | `/capabilities/{application-security,infrastructure-cloud-security,ai-security-posture,engagement-lifecycle}` |
| Industries | `/industries/{financial-services,insurance,industrial-ot,saas-technology,healthcare}` |
| Audiences | `/audiences/{business-leaders,security-professionals,developers-engineering,it-directors}` |
| Trust | `/trust/{privacy,evidence,quality}` |
| Concepts | `/insights/concepts/{penetration-testing,red-team,vulnerability-management,threat-modeling,security-assessment,attack-surface,zero-trust}` |
| Glossary | index + 19 term pages (`/insights/glossary/...`) |
| Guides | index (wave-3 content honestly pending) |
| Resources | index + `/resources/documentation` (real operator API surface) |

Published total: **78 routes × 2 locales** (28 wave-1 + 50 wave-2), all in
`sitemap.ts` with hreflang trios.

**Cinematic hero — "Operations Canvas"** (`operations-canvas.tsx`):
an original, deterministic SVG choreography behind the homepage statement —
a scan front sweeps a 24×12 environment field; findings turn amber
(detected) then emerald (validated); the evidence rail records
DETECTED → VALIDATED → REPORTED. Pure CSS keyframes (no JS loop, no
randomness), globally disabled under `prefers-reduced-motion`, labeled in
both locales as an illustration with synthetic data. Verified animating
via differential pixel analysis.

**New interactive modules:**

| Module | Page | Function |
|---|---|---|
| Operations Canvas | `/` | Deterministic scan-and-validate choreography in the hero |
| Industry Explorer | `/industries` | 10-sector selector; live detail panel; dual CTA (detail page vs ledger anchor) |
| Glossary A–Z index | `/insights/glossary` | Client-side search + first-letter filter, aria-live count; 19 terms |
| Corporate routes rail | `/about` | Four corporate pages surfaced with per-locale titles |

**Developer experience (seed):** `/resources/documentation` documents the
four implemented platform disciplines and the REAL operator API surface
(18 endpoints: auth, missions, transitions, findings, validation,
finalization, gateway, audit, costs, contact) with an explicit
"not a public API" honesty line.

**Navigation:** 6th header family (Resources) with its own mega-menu;
wave-2 pages wired into all mega-menus (capabilities, industries,
audiences, insights); footer gains Resources, Glossary and Documentation
links; industries ledger rows and audience journey tiles now link their
detail pages; concept index renders 7 live explainers + 14 honestly
pending.

**Content production — five parallel bilingual workstreams**
(WS-2a…WS-2e, non-overlapping file ownership): glossary (19 terms),
concepts (7 explainers), industries (5), audiences + corporate (4+4),
capabilities + trust (4+3) — each EN+FR, schema-validated
(`python3 -m json.tool`), word-count bounded, href-whitelisted,
honesty-checked (no clients/certs/PASSI/partners/metrics anywhere).

## Verification evidence

- `bun run lint` — 0 errors
- `bunx tsc --noEmit` — 0 errors
- `bun run test` — 22/22 passed (R1 platform suites unaffected)
- Route smoke (curl): all 50 new routes EN + FR → 200; legal pages → 200;
  unknown route → 404; `/en/sitemap.xml` → 200 with 78 `<loc>` entries
  on `harchsecurity.tech`
- Metadata verified in HTML: FR glossary term page carries canonical
  `…/fr/connaissances/glossaire/constat`, hreflang trio
  (en→`/en/insights/glossary/finding`, fr, x-default→en)
- Agent Browser (headless, 1600×900):
  - Homepage renders (1 `h1`, 334-rect canvas, no page errors)
  - Canvas animation confirmed progressing (differential screenshot test);
    sky/emerald pixels present in the validated phase
  - Glossary search "hash" → exactly 1 result ("Hash verification"),
    aria-live count 1/19
  - Industry Explorer: "SaaS & technology" → panel updates, CTA
    "Open the sector page"; "Telecommunications" → ledger-anchor fallback
  - Mega-menu: Resources family opens with Platform documentation link
  - Language switch `/en/about/technology-philosophy` →
    `/fr/a-propos/philosophie-technologique` (translated slug preserved)

## Honesty register (unchanged, enforced again)

No clients, certifications, PASSI, partnerships, revenue, team size,
24/7 operations, performance metrics or completed engagements are claimed
anywhere in Wave-2 content. Every capability statement carries
Implemented / In development / Long-term objective. The domain is stated
as purchased-but-not-connected. The operator API is documented as the
console's private surface. Industry pages are framing/education only.

## Effort register (Wave 2)

| Family | Template | Content |
|---|---|---|
| Corporate ×4 | about/[slug] (editorial rows + position cards) | WS-2d |
| Capabilities ×4 | capabilities/[slug] (principles/scope/evidence/closing) | WS-2e |
| Industries ×5 | industries/[slug] (context/requirements/fit/related) | WS-2c |
| Audiences ×4 | audiences/[slug] (journey steps + Q&A + pathways) | WS-2d |
| Trust ×3 | trust/[slug] (principles/practices/closing) | WS-2e |
| Concepts ×7 | insights/concepts/[slug] (is/is-not/evidence/FAQ/related) | WS-2b |
| Glossary ×19+index | glossary/[term] + interactive index | WS-2a |
| Guides ×1 | insights/guides (planned set, honest) | in-house |
| Resources ×2 | bespoke (API table from real routes) | in-house |

Wave 3 (50 pages) opens per `data/seo/sitemap-plan.csv`: remaining
concept explainers, glossary terms, guides, and research lane — same four
publication gates (bilingual parity, honesty label, cross-link audit,
effort register) before entering `sitemap.ts`.
