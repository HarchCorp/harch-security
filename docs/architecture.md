# Harch Security — Site Architecture

Unified information architecture merging the market-proven structures of
Palo Alto Networks, CrowdStrike and Cloudflare (see
`ia-research-three-leaders.md` for the research). Bilingual EN/FR with full
parity. All categories are real industry terms — no invented vocabulary.

## 1. Top-level navigation (7 + utility)

| Nav | Pattern origin | Children |
| --- | --- | --- |
| Products | PANW "Products" tabs + Cloudflare product groups | 7 group hubs + A–Z directory (31 capabilities) |
| Solutions | all three "Solutions / use cases" | 8 use-case programs |
| Industries | PANW/CrowdStrike industry sections | 9 sector pages |
| Services | PANW Unit 42 + CrowdStrike services | 9 professional/managed services |
| Resources | all three (library/glossary/101/learning) | glossary hub + 26 terms |
| Partners | all three partner sections | hub + MSSP / alliances / resellers |
| Utility bar | all three (emergency + CTA + locale) | EN/FR switch · "Under attack?" · Get started |

Company links (about, careers, newsroom, contact, privacy, terms) live in the
Resources mega-menu and the footer — the PANW pattern.

## 2. URL architecture

- Locale prefix: `/en/...` and `/fr/...`, **same slugs in both locales**
  (CrowdStrike/Cloudflare pattern), root `/` redirects by accept-language
  (`vercel.json`), default EN.
- hreflang on every page: `en`, `fr`, `x-default → en` + canonical per locale.
- `sitemap.xml`: all 216 URLs with alternates. `robots.txt` allow-all + sitemap.
- `cleanUrls` enabled (Vercel): files are `<path>.html`, served at `<path>`.

| Section | URL pattern | Count |
| --- | --- | --- |
| Home | `/en/`, `/fr/` | 2 |
| Products A–Z | `/en/products` | 2 |
| Product groups | `/en/products/{group}` (7) | 14 |
| Product pages | `/en/products/{slug}` (31) | 62 |
| Solutions hub + use cases | `/en/solutions[/{slug}]` (8) | 18 |
| Industries hub + sectors | `/en/industries[/{slug}]` (9) | 20 |
| Services hub + services | `/en/services[/{slug}]` (9) | 20 |
| Resources + glossary + terms | `/en/resources`, `/resources/glossary[/{term}]` (26) | 56 |
| Partners hub + programs | `/en/partners[/{slug}]` (3) | 8 |
| Company | `/en/about`, `/careers`, `/newsroom`, `/contact`, `/privacy`, `/terms` | 12 |
| Get started | `/en/get-started` | 2 |
| **Total** | | **216** |

### Product groups (7) and their 31 capabilities

- **Network Security (5):** NGFW · WAF · DDoS Protection · Protective DNS · API Security
- **SASE & Zero Trust (6):** SASE · ZTNA · SD-WAN · CASB · Email Security · DLP
- **Endpoint & XDR (3):** EPP · EDR · XDR
- **Security Operations (5):** SIEM · SOAR · Threat Intelligence Platform · Vulnerability Management · Attack Surface Management
- **Cloud Security (5):** CNAPP · CSPM · CWPP · CIEM · Kubernetes & Container Security
- **Identity Security (4):** IAM · PAM · ITDR · Secrets Management
- **AI Security (3):** AI Gateway · AI Runtime Security · AI Security Posture Management

### Use cases (8) / Industries (9) / Services (9)

- Use cases: Zero Trust Transformation · SASE Adoption · SOC Modernization ·
  Secure Cloud Migration · Ransomware Defense · Hybrid Workforce Security ·
  OT & Industrial Security · Secure AI Adoption
- Industries: Financial Services · Healthcare · Public Sector · Retail &
  E-Commerce · Manufacturing · Energy & Utilities · Education ·
  Transportation & Logistics · Small & Medium Business
- Services: Incident Response (24/7) · MDR · Penetration Testing · Red Team ·
  Tabletop Exercises · Compromise Assessment · SOC Assessment · vCISO ·
  Security Awareness Training

## 3. EN/FR terminology glossary (head terms)

Zero Trust → Zero Trust (confiance zéro) · SASE / SSE / ZTNA → same acronyms,
French gloss on first use · NGFW → pare-feu nouvelle génération ·
WAF → pare-feu applicatif · EDR → détection et réponse sur les terminaux ·
XDR → détection et réponse étendue · MDR → détection et réponse gérées ·
SIEM/SOAR → spelled out in French · Threat Intelligence → renseignement sur
les menaces · CSPM/CWPP/CIEM/CNAPP → gestion de la posture (du cloud / des
charges / des droits / des applications cloud-natives) · CASB → courtier de
sécurité d'accès au cloud · DLP → prévention des fuites de données ·
IAM → gestion des identités et des accès · PAM → gestion des accès à
privilèges · ITDR → détection et réponse aux menaces sur les identités ·
Secrets → secrets · Ransomware → rançongiciel · Phishing → hameçonnage ·
Attack Surface → surface d'attaque.

## 4. Page template (all 216 pages)

Topbar (locale switch, incident link, CTA) → sticky header (logo, 6 mega
menus) → breadcrumb (inner pages, JSON-LD BreadcrumbList) → hero (eyebrow /
H1 / claim / 2 CTAs) → capability cards → use-case list → related links
(auto-computed from category data) → FAQ (`<details>`) → CTA band →
footer (7 columns) . Products A–Z adds client-side filter chips + search.
Mobile: accordion nav. No tracking cookies, no third-party scripts.

## 5. Growth roadmap to ~200+ URLs (real categories only)

1. **Glossary expansion** (the #1 SEO engine of all three leaders: PANW 813
   / CrowdStrike 211 / Cloudflare 527 pages) — target 80–120 terms.
2. **Resources library** (`/resources/{type}/{slug}`): whitepapers, guides,
   webinars — as real material is produced.
3. **Blog** (`/blog/{slug}/`) with category hubs, once real articles exist.
4. **Comparison pages** (CrowdStrike/PANW pattern) where factually sound.
5. **Customer stories / case studies** only when real references exist.
6. Additional locales (de, es) via the same path-mirroring scheme.

Current: 216 URLs · 108 EN pages · 108 FR pages · 0 fabricated facts
(no invented customers, prices, certifications, partners or press).
