# IA Research — Palo Alto Networks, CrowdStrike, Cloudflare

Reverse-engineering of the three market leaders' public sites, performed before
building the Harch Security information architecture. Method: live fetching of
`robots.txt`, sitemaps, homepage headers/mega-menus, hub pages and locale
sitemaps; every figure below was observed, not estimated.

## 1. Palo Alto Networks (paloaltonetworks.com)

- **Stack:** Adobe Experience Manager; nav served asynchronously by a header
  renderer; WordPress multisite for blog (+7 category subsites).
- **Primary nav (7):** Products · Solutions · Services · Industries ·
  Partners · Resources + utility (search, language, accounts, "Demos and
  Trials" → `/get-started`).
- **Products mega-menu:** left tabs per platform family (Network Security,
  SASE, Security Operations, Cloud, Identity, Observability, AI Security),
  each with product pages; plus `/products/products-a-z` directory (tabbed,
  43 product cards) and comparison pages (`/cortex/crowdstrike-vs-cortex-xdr`).
- **URL taxonomy (volume in main sitemap):** `/resources/{type}/{slug}`
  (3,607) · `/cyberpedia/{slug}` glossary (813) · `/company/press/{year}/{slug}`
  (396) · `/customers/{slug}` (349) · `/cortex/...` (117) · `/services/...`
  (89) · `/explore/{campaign}` (66) · `/network-security/{topic}` (64) ·
  `/sase/{topic}` (48) · `/unit42/{program}/{service}` (42) ·
  `/idira/{human|machine|agentic}/...` (30) · `/industry/{sector}` (27) ·
  60 root-level campaign pages. Blog ≈ 7,070 URLs. Main sitemap: 5,935 URLs
  (flat, one `<urlset>`).
- **Localization:** 18 locales on separate country domains; French exists
  (`paloaltonetworks.fr`); same URL paths as EN; full 18-way hreflang cluster
  + x-default.
- **Conversion:** nav "Demos and Trials" → `/get-started` (product finder) →
  `/demos`, test drives, free trials, `/company/contact-sales`; emergency
  funnel "Under attack?" → Unit 42 incident response; proof layer
  (customers, analyst reports, Cyberpedia SEO glossary) feeding the funnel.

## 2. CrowdStrike (crowdstrike.com)

- **Stack:** AEM; Yoast sitemap index on WordPress.
- **Primary nav (7):** Platform · Services · Solutions · Cyber SI Lab · Why
  CrowdStrike · Resources · Pricing (+ utility: search, events, login, cart).
- **Platform mega-menu:** 3 columns by outcome — Cross-Domain Detection &
  Response (Endpoint, Identity, Cloud, SaaS, AI D&R, Data), Agentic SOC
  (Next-Gen SIEM, SOAR, Charlotte AI, Data Pipeline), Continuous Threat and
  Exposure Management (Threat Intel, Exposure Mgmt, IT, XIoT). Pillar →
  module hierarchy: `/en-us/platform/endpoint-security/falcon-insight-xdr/`.
- **URL taxonomy:** locale prefix `/en-us/` (13 locales, `fr-fr` included);
  `/en-us/platform/{pillar}/{module}/` · `/services/{service}/` (prepare /
  respond / fortify programs) · `/solutions/{topic}` (use cases + industries
  together) · `/pricing/{bundle}` (Falcon Go/Pro/Enterprise/Flex) ·
  `/products/trials/try-falcon{product}/` + thank-you pages ·
  `/resources/{type}/{slug}` (data-sheets, crowdcasts, customer-stories,
  white-papers, reports, demos) · `/cybersecurity-101/{category}/{term}/`
  (211 SEO glossary pages) · `/blog/{slug}/` + category hubs ·
  `/compare/crowdstrike-vs-{vendor}/` · `/adversaries/{name}/` (180 profiles)
  · `/interactive-demos/{product}/demo/`.
- **Sitemap:** index with child sitemaps; `cms-sitemap.xml` 13,015 URLs; total
  ≈ 14,788. en-us split: blog 1,631 · resources 1,508 · press-releases 727 ·
  cybersecurity-101 211 · platform 68 · solutions 54 · services 50.
- **Notable IA shifts:** "Solutions" hub now 301s into the pricing/products
  page (mega-menu only); `/en-us/products/` 301s to `/en-us/pricing/` —
  products and pricing merged into a bundle-comparison page with FAQ.
- **Conversion:** three parallel funnels — self-serve trial (15-day),
  sales-led demo/contact, and the "Experienced a breach?" emergency funnel;
  localization is partial per tree (fr-fr 546 pages vs en-us 4,585).

## 3. Cloudflare (cloudflare.com)

- **Stack:** new Astro-based site (`NavigationContainer` JSON island powers
  nav; `.md` twin of every page, `llms.txt`, AI-crawler-friendly robots.txt)
  coexisting with a legacy template on section pages.
- **Primary nav (4):** Products · Solutions · Resources · Pricing + utility
  (Under attack? hotline, login, contact sales, start building).
- **Products mega-menu (7 groups):** Compute · Storage · AI · SASE/Zero
  Trust · Security · Network & Content Delivery · Media — each product with
  one-line descriptor.
- **URL taxonomy:** `/products/{slug}/` (71) · `/solutions/{slug}/` (use
  cases + industries; `/industries/` returns 404) · `/sase/...` flagship
  platform with `/sase/products/`, `/sase/use-cases/` · `/plans/...`
  (Free/Pro/Business/Contract + add-ons) · `/case-studies/{company}/` (268)
  · `/learning/{topic}/{slug}/` (527 SEO articles + glossary) ·
  `/perspectives/{slug}/` (153) · `/resource-hub/?resourcetype=` (faceted)
  · `/resource/{slug}/` gated forms · `/lp/{slug}/` analyst lead-gen.
- **Sitemap:** single `<urlset>` of 1,071 URLs, all with 11-way hreflang
  (`fr-fr` included; estimated ~10–15k URLs sitewide incl. locale variants
  and legacy sections not listed).
- **Localization:** locale path prefixes mirroring EN paths
  (`/fr-fr/products/cdn/` verified 200).
- **Conversion:** developer funnel (free tier → dashboard sign-up → plans),
  enterprise funnel (solutions → SASE flagship → `/resource/contact-enterprise-sales/`
  → enterprise plans), "Under attack?" hotline, SMB `/plans/` self-serve.

## 4. Cross-leader patterns replicated by Harch

1. **Top nav 6–7 items** with grouped mega-menus (platform/product groups
   with one-line descriptors), utility bar with emergency link + primary CTA.
2. **Section spine:** Products → Solutions (use cases) → Industries →
   Services → Resources (glossary + library) → Partners → Company.
3. **URL taxonomy:** flat section roots with short slugs; per-locale path
   prefix mirroring EN slugs (CrowdStrike/Cloudflare pattern, since Harch is
   one domain: `/en/...`, `/fr/...`).
4. **SEO engine:** the glossary is the largest real content category on all
   three (PANW 813 · CrowdStrike 211 · Cloudflare 527) — Harch ships 26
   terms, expansion is the primary growth vector.
5. **Conversion architecture:** request demo / contact + dedicated
   get-started page + 24/7 incident entry ("Under attack?" / "Experienced a
   breach?" / under-attack-hotline present on all three).
6. **hreflang discipline:** reciprocal EN/FR clusters + x-default, same
   paths per locale, XML sitemap with alternates.
7. **Not replicated (on purpose):** fabricated customers, analyst reports,
   pricing, certifications, partner names, or blog posts — per program rule,
   no unverifiable proof assets are published.

## 5. Source snapshots

- paloaltonetworks.com — sitemap.xml (5,935 URLs), header renderer,
  locale sitemaps (.fr 1,152 URLs), blog sitemap index (~7,070).
- crowdstrike.com — sitemap_index.xml (14,788 URLs incl. cms-sitemap 13,015),
  header nav (7 mega-menus), /fr-fr/ tree verified.
- cloudflare.com — sitemap.xml (1,071 URLs), NavigationContainer island,
  legacy nav on /architecture/, /fr-fr/ tree verified.
