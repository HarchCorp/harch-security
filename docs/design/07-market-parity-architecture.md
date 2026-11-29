# 07 — Market-Parity Architecture (Three-Leader Replication, site v2)

> Status: implemented. This document records the information architecture of the v2
> harchsecurity.tech static site: the research it derives from, the unified taxonomy,
> the URL system, the EN/FR terminology dictionary, the page inventory, and the
> build/deploy pipeline. Source of truth: `site/src/harch/` generator — every table
> below is generated from its data structures, not hand-typed.

## 1. Mandate

Replicate — exhaustively — the market-validated information architecture of the three
category leaders, **Palo Alto Networks, CrowdStrike and Cloudflare, and only these
three**, into the full Harch Security website. Hard rules:

- **No invented vocabulary or categories.** Only real market terminology is used
  (Zero Trust, SASE, EDR, XDR, WAF, DLP, ZTNA, SIEM, SOAR, Threat Intelligence, …).
- **EN/FR parity is both-or-neither:** every route exists in `/en/` and `/fr/` or does not exist.
- **No fabricated pricing, customers, certifications, partnerships or claims.**
  Capability claims carry an explicit launch status (§8).
- IA, navigation, URL taxonomy, page types and UX patterns are replicated;
  code, brand, copy and visual design are Harch originals.

## 2. Research method & corpus

Primary research was performed over the three leaders' public web estates:
navigation bars and mega-menu panels, `sitemap.xml` / `robots.txt` crawls, page
anatomy of each page family (hero, breadcrumb, body pattern, CTA band, FAQ),
commercial journeys (browse → evaluate → contact), and UI patterns (search,
language switching, footer architecture). The derived research base for this
architecture is in this directory (`docs/design/01–06`: competitor benchmark,
audience journeys, sitemap, geometry/tokens, localization, SEO); the v2 decisions
are recorded in §3–§7.

## 3. Market patterns adopted

| Market pattern (leaders) | Harch implementation | Where |
| --- | --- | --- |
| Platform narrative as first nav entry | `Platform` page under the company voice | `/en/platform`, `/fr/platform` |
| Products grouped in families by security domain (PANW-style) | 10 product families | `/products/{family}` |
| Named capability pages per family (EDR, XDR, WAF…) | 9 capability detail pages | `/products/{family}/{capability}` |
| Solutions segmented **by need** and **by industry** | 6 needs + 6 industries | `/solutions/…` |
| Professional services incl. MDR and IR (CrowdStrike-style) | 4 services | `/services/{slug}` |
| Resource ecosystem: blog + learning center + docs (Cloudflare-style) | 3 resource hubs | `/blog`, `/learning`, `/docs` |
| Mega-menu panels with cross-links and “all X” links | nav panels per section | global header |
| Breadcrumbs on every page | breadcrumb trail per route | all 120 pages |
| Site-wide search | JSON search index + `/search` page | client-side, no backend |
| Partners, Pricing, Company (About/Careers/Newsroom/Contact) | full page set | `/partners`, `/pricing`, `/company/…` |
| Language negotiation at root | accept-language 302 + JS negotiation | `/`, `vercel.json` |

## 4. Unified taxonomy

### 4.1 Product families (10)

| slug | EN | FR |
| --- | --- | --- |
| `network-security` | Network Security | Sécurité des réseaux |
| `cloud-security` | Cloud Security | Sécurité du cloud |
| `endpoint-security` | Endpoint Security | Sécurité des terminaux |
| `identity-security` | Identity Security | Sécurité des identités |
| `application-security` | Application & API Security | Sécurité des applications et des API |
| `data-security` | Data Security | Sécurité des données |
| `security-operations` | Security Operations | Opérations de sécurité |
| `sase-zero-trust` | SASE & Zero Trust | SASE et Zero Trust |
| `threat-intelligence` | Threat Intelligence | Renseignement sur les menaces |
| `saas-security` | SaaS Security | Sécurité SaaS |

### 4.2 Capability detail pages (9)

| family | capability slugs (market terms) |
| --- | --- |
| Endpoint Security | `edr` |
| Security Operations | `xdr`, `siem`, `soar` |
| Application & API Security | `waf`, `api-security`, `ddos-protection` |
| Data Security | `dlp` |
| Identity Security | `ztna` |

### 4.3 Solutions — by need (6) and by industry (6)

| needs (EN / FR) | industries (EN / FR) |
| --- | --- |
| Zero Trust migration / Migration Zero Trust | Financial Services / Services financiers |
| Ransomware resilience / Résilience au ransomware | Healthcare / Santé |
| Cloud migration security / Sécurité de la migration cloud | Public Sector / Secteur public |
| Compliance readiness / Conformité réglementaire | Retail / Commerce de détail |
| SOC modernization / Modernisation du SOC | Manufacturing / Industrie manufacturière |
| AI security / Sécurité de l’IA | Technology / Technologie |

### 4.4 Services (4), resource hubs (3), company pages (4)

| services EN / FR | resources EN / FR | company EN / FR |
| --- | --- | --- |
| Managed Detection & Response / Détection et réponse gérées (MDR) | Blog / Blog | About Harch Security / À propos de Harch Security |
| Incident Response / Réponse aux incidents | Learning Center / Centre d’apprentissage | Careers / Carrières |
| Security Assessment / Évaluation de sécurité | Documentation / Documentation | Newsroom / Presse |
| Security Consulting & Architecture / Conseil et architecture de sécurité | — / — | Contact sales / Contact commercial |

## 5. URL architecture

- **Locale prefixes:** every page under `/en/…` or `/fr/…`; slugs are shared across
  locales (1:1 hreflang pairing, no translated slugs).
- **Routes:** 120 total — 60 EN + 60 FR (strict parity).
- **Root negotiation:** `/` → 302 `/en/` (Vercel), overridden to `/fr/` when
  `accept-language` starts with `fr`; `index.html` also carries a JS + meta-refresh fallback.
- **Canonical redirects:** `/en` → `/en/` and `/fr` → `/fr/` (308). `cleanUrls: true`.
- **Sitemap:** `/sitemap.xml` with `hreflang` `en`/`fr` pairs per URL and
  `x-default` pointing at the EN version of each page (market convention).
- **Robots:** allow all, sitemap declared.
- **404:** bilingual shell with both-locale exits; custom pages for both locales.

## 6. EN/FR terminology dictionary (core)

| EN | FR |
| --- | --- |
| Platform | Plateforme |
| Products | Produits |
| Solutions | Solutions |
| Services | Services |
| Resources | Ressources |
| Partners | Partenaires |
| Pricing | Tarifs |
| Company | Société |
| Contact sales | Contacter l’équipe commerciale |
| Request a demo | Demander une démonstration |
| Security engineering, built with intent. | L’ingénierie de la sécurité, construite avec intention. |
| Available now | Disponible |
| In active development | En développement |
| Roadmap | Feuille de route |

Full family/need/industry/service labels: §4 tables (they are the dictionary).

## 7. Page inventory

| section | EN | FR | routes |
| --- | --- | --- | --- |
| (home) | 1 | 1 | e.g. `/en/` |
| platform | 1 | 1 | e.g. `/en/platform` |
| products | 20 | 20 | e.g. `/en/products` |
| solutions | 13 | 13 | e.g. `/en/solutions` |
| services | 5 | 5 | e.g. `/en/services` |
| resources | 1 | 1 | e.g. `/en/resources` |
| blog | 3 | 3 | e.g. `/en/blog` |
| learning | 5 | 5 | e.g. `/en/learning` |
| docs | 1 | 1 | e.g. `/en/docs` |
| partners | 1 | 1 | e.g. `/en/partners` |
| pricing | 1 | 1 | e.g. `/en/pricing` |
| company | 5 | 5 | e.g. `/en/company` |
| support | 1 | 1 | e.g. `/en/support` |
| search | 1 | 1 | e.g. `/en/search` |
| legal | 1 | 1 | e.g. `/en/legal` |

**Build totals:** 120 content routes (60 EN / 60 FR) + root `index.html` +
`404.html` + assets (`main.css`, `main.js`, `search-index.json`) + `favicon.svg` +
`robots.txt` + `sitemap.xml` + `vercel.json` = **129 files**.

## 8. Launch-status honesty system (Harch original)

Every capability claim carries one explicit status — **Available now / In active
development / Roadmap** (`Disponible / En développement / Feuille de route`). This is
the guardrail that keeps the market-parity architecture honest: the *structure*
matches the leaders, but no capability is claimed as shipping before it ships.

## 9. Build & deploy system

- **Generator:** `site/src/harch/` — `build.py` (routes, rendering, sitemap, QA),
  `i18n.py` (navigation + terminology + design tokens), `content_core.py` (platform,
  products), `content_solutions.py` (solutions, services), `content_resources.py`
  (blog, learning, docs, partners, pricing, company, support, search, legal, 404),
  `style.py` (CSS), `app_js.py` (mega-menu, search, mobile nav).
- **CI:** `.github/workflows/deploy-site.yml` — on push to `main` touching
  `site/src/**`, builds with Python 3.12, replaces the deployed static tree at repo
  root and publishes `[skip ci]`. Vercel then auto-deploys `main`.
- **Verified locally:** clean-room simulation of the CI build step reproduces the
  QA'd build byte-identically (129 files).

## 10. Verification record

- Route parity: 60 EN / 60 FR — exact.
- Built-in QA: 122 files, 120 links checked, **0 problems**.
- Search index: 118 entries (59 EN / 59 FR).
- Sitemap: 120 `<loc>` entries; `hreflang` en/fr pairs + `x-default` → EN page.
- v2.0.1: `x-default` corrected to point at the EN version of each page
  (was: opposite locale root); CI workflow copy path corrected to `site/src/out/site`.

## 11. What was NOT replicated

Brand, wordmark, color system, typography, copy, imagery, code, pricing figures,
customer logos, certification badges, partnership claims. Visual identity remains
the Harch design system (ink/ivory/gold, 16/8/4 geometry) and all content is
original text under the market taxonomy.

