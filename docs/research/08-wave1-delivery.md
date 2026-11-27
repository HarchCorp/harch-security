# 08 — Wave-1 Website Delivery (EN/FR)

> Delivery record for the first public-website wave of Harch Security.
> Companion to `docs/research/01`…`07` (competitive benchmark, SEO strategy,
> information architecture, design system v3, brand identity, page specs).

## What shipped

**Bilingual architecture (EN root / FR mirror, hreflang 1:1).**
`next-intl` with `localePrefix: "as-needed"`: English at `/`, French at `/fr`,
identical slugs, self-referencing canonicals per locale, `x-default` → EN.
Middleware owns every public route; `/console`, `/login` and `/api` are
locale-independent. Messages live in `src/messages/{en,fr}/*.json`
(12 family catalogs per locale, merged in `src/i18n/`).

**28 Wave-1 pages × 2 locales** (matches `data/seo/sitemap-plan.csv`, wave 1):

- Home, company, contact, 404
- Capabilities: index, security-assessments, vulnerability-management, methodology
- Industries index (10 sector sections with anchors)
- Audiences index (12 audience journeys, each 4–5 steps to live pages)
- Platform: index + architecture, ai-workforce, mission-management,
  model-gateway, evidence, validation, reporting, operational-infrastructure
- Trust: index + authorization, human-oversight, governance, data-protection
- Knowledge: index + concepts index (21 planned explainers, honestly labeled)
- Legal: privacy, terms, cookies (skeletons, `[PENDING LEGAL VERIFICATION]`)

**Interactive modules (real functionality, no decoration):**

| Module | Page | What it does |
|---|---|---|
| Mission Stage (Tesla-style, ARIA tabs) | `/`, `/platform` | 3 stage-pair buttons switch the pipeline screen; roving focus, arrow keys, progress bar |
| Capability Explorer | `/capabilities` | Need-based routing to capability directions; labeled "Guidance, not an assessment" |
| Mission Lifecycle | `/capabilities/methodology` | Walks the real MISSION_TRANSITIONS; illegal jump rejected exactly as the service layer does |
| Architecture Explorer | `/platform/architecture` | Layer stack mapped to implemented code, per-layer facts |
| Role Board + SoD demo | `/platform/ai-workforce` | 4 roles with permission keys; self-validation attempt rejected |
| Gateway Ladder | `/platform/model-gateway` | 7-rung enforcement replay ending in PAUSED (no-failover, integration-tested behavior) |
| Evidence Timeline | `/platform/evidence` | Follow one synthetic finding: hash → human decision → blocked/allowed finalization |
| Audience Router | `/` | 3 archetype cards with recommended path |
| Development inbox | `/contact` | Form posts to `/api/contact` → Prisma `ContactMessage` (zod-validated, honeypot, rate-limited) |

**Design System v3 ("Engineering Cinema")** — `@theme` tokens in
`globals.css`: 13-step type scale (12→120px), container ladder
(wide 1600 / standard 1280 / editorial 720 / lede 760), `dk`/`wide`
breakpoints, four easings; scroll-reveal primitive reduced-motion-gated;
AA-checked palette (sky-700 on light, sky-500 on dark, neutral-600 body on
white; emerald CTA documented as brand exception); sharp buttons, `p-8`
cards, alternating dark/light scene cuts; crosshair grid signature;
sticky two-tier header with mega-menus, "I am a…" panel (12 doors),
EN/FR switcher; full-sitemap footer with honesty microcopy.

**SEO system:** per-page metadata (title/description from catalogs,
canonical + hreflang trio), Organization + BreadcrumbList JSON-LD,
`sitemap.ts` (28×2 URLs with language alternates), `robots.ts`
(console/login/api disallowed), semantic HTML, one `h1` per page,
skip-link, breadcrumbs.

**Console migration:** authenticated application moved
`/platform/*` → `/console/*` (collision with the public Platform section,
per IA research §4.4); legacy redirects in `next.config.ts`;
`/technology` → `/platform`, `/methodology` → `/capabilities/methodology`.

## Verification evidence

- `bun run lint` — 0 errors (after converting `generate-delivery-report` to ESM)
- `bunx tsc --noEmit` — 0 errors
- `bun run test` — 22/22 passed (R1 platform suites unaffected)
- Routes smoke-tested (curl): all 28 pages EN + FR → 200; `/xyz` → 404;
  `/technology`, `/methodology` → redirect; `/sitemap.xml`, `/robots.txt` → 200
- Agent Browser (headless): homepage renders (screenshot non-blank, 73%
  inked); Tesla stage tabs switch content; EN→FR switch preserves path;
  contact form stores a message in French UI end-to-end
- Metadata verified in HTML: canonical, hreflang (en/fr/x-default), localized
  titles both locales

## Honesty register (what is NOT claimed)

No commercial services, customers, certifications, PASSI, partnerships,
operational statistics, production AI activation or completed engagements
are claimed anywhere. Every capability statement carries one of the three
labels: Implemented / In development / Long-term objective.

## Effort register (Wave 1)

| Page family | Research base | Implementation status |
|---|---|---|
| Home | 07-spec §Page 1 | Published (bespoke) |
| Capabilities ×4 | 07-spec Pages 2–4, 8 | Published (explorer + lifecycle modules) |
| Platform ×9 | 07-spec Pages 13–16 + platform facts | Published (all 4 signature modules) |
| Industries index | 07-spec Page 9 + IA sector set | Published (10 anchor sections) |
| Audiences index | 03-IA §3 (12 journeys) | Published (12 journey cards) |
| Trust ×5 | Trust pillar framework | Published |
| Knowledge ×2 | 03-IA knowledge lanes | Published (indexes honest about planned content) |
| Legal ×3 | 07-spec Pages 25–26 + cookies | Skeleton, pending legal verification |
| 404 | 07-spec Page 27 | Published |

Wave 2 (50 pages) opens per `data/seo/sitemap-plan.csv`; each page passes
the four publication gates (bilingual parity, honesty label, cross-link
audit, effort register) before entering `sitemap.ts`.
