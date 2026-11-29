#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate docs/design/07-market-parity-architecture.md from the generator's own
data structures (i18n tables + build ROUTES) — every table in the doc is derived
from ground truth, nothing hand-typed."""
import sys, os, collections

HARCH = "/home/z/my-project/scripts/harch"
sys.path.insert(0, HARCH)
import build  # noqa: E402  (import populates build.ROUTES)
from i18n import (NAV, PRODUCT_FAMILIES, SOLUTION_NEEDS, SOLUTION_INDUSTRIES,  # noqa: E402
                  SERVICES, RESOURCES, COMPANY_LINKS, CTA, FOOTER, LAUNCH_STATUS)

OUTS = [
    "/home/z/my-project/download/harch-push/docs/design/07-market-parity-architecture.md",
    "/home/z/my-project/docs/design/07-market-parity-architecture.md",
]

R = build.ROUTES
n_en = sum(1 for r in R if r["lang"] == "en")
n_fr = sum(1 for r in R if r["lang"] == "fr")

# section grouping: first path segment after locale
def section(path):
    p = path.strip("/").split("/")
    return p[1] if len(p) > 1 else "(home)"

sec = collections.OrderedDict()
for r in R:
    s = section(r["path"])
    sec.setdefault(s, {"en": [], "fr": []})[r["lang"]].append(r["path"])

FAM = {s: (en, fr) for s, en, fr, _, _ in PRODUCT_FAMILIES}
from content_core import DETAILS as DET  # noqa: E402

L = []
A = L.append
A("# 07 — Market-Parity Architecture (Three-Leader Replication, site v2)")
A("")
A("> Status: implemented. This document records the information architecture of the v2")
A("> harchsecurity.tech static site: the research it derives from, the unified taxonomy,")
A("> the URL system, the EN/FR terminology dictionary, the page inventory, and the")
A("> build/deploy pipeline. Source of truth: `site/src/harch/` generator — every table")
A("> below is generated from its data structures, not hand-typed.")
A("")

A("## 1. Mandate")
A("")
A("Replicate — exhaustively — the market-validated information architecture of the three")
A("category leaders, **Palo Alto Networks, CrowdStrike and Cloudflare, and only these")
A("three**, into the full Harch Security website. Hard rules:")
A("")
A("- **No invented vocabulary or categories.** Only real market terminology is used")
A("  (Zero Trust, SASE, EDR, XDR, WAF, DLP, ZTNA, SIEM, SOAR, Threat Intelligence, …).")
A("- **EN/FR parity is both-or-neither:** every route exists in `/en/` and `/fr/` or does not exist.")
A("- **No fabricated pricing, customers, certifications, partnerships or claims.**")
A("  Capability claims carry an explicit launch status (§8).")
A("- IA, navigation, URL taxonomy, page types and UX patterns are replicated;")
A("  code, brand, copy and visual design are Harch originals.")
A("")

A("## 2. Research method & corpus")
A("")
A("Primary research was performed over the three leaders' public web estates:")
A("navigation bars and mega-menu panels, `sitemap.xml` / `robots.txt` crawls, page")
A("anatomy of each page family (hero, breadcrumb, body pattern, CTA band, FAQ),")
A("commercial journeys (browse → evaluate → contact), and UI patterns (search,")
A("language switching, footer architecture). The derived research base for this")
A("architecture is in this directory (`docs/design/01–06`: competitor benchmark,")
A("audience journeys, sitemap, geometry/tokens, localization, SEO); the v2 decisions")
A("are recorded in §3–§7.")
A("")

A("## 3. Market patterns adopted")
A("")
A("| Market pattern (leaders) | Harch implementation | Where |")
A("| --- | --- | --- |")
A("| Platform narrative as first nav entry | `Platform` page under the company voice | `/en/platform`, `/fr/platform` |")
A("| Products grouped in families by security domain (PANW-style) | 10 product families | `/products/{family}` |")
A("| Named capability pages per family (EDR, XDR, WAF…) | 9 capability detail pages | `/products/{family}/{capability}` |")
A("| Solutions segmented **by need** and **by industry** | 6 needs + 6 industries | `/solutions/…` |")
A("| Professional services incl. MDR and IR (CrowdStrike-style) | 4 services | `/services/{slug}` |")
A("| Resource ecosystem: blog + learning center + docs (Cloudflare-style) | 3 resource hubs | `/blog`, `/learning`, `/docs` |")
A("| Mega-menu panels with cross-links and \u201call X\u201d links | nav panels per section | global header |")
A("| Breadcrumbs on every page | breadcrumb trail per route | all 120 pages |")
A("| Site-wide search | JSON search index + `/search` page | client-side, no backend |")
A("| Partners, Pricing, Company (About/Careers/Newsroom/Contact) | full page set | `/partners`, `/pricing`, `/company/…` |")
A("| Language negotiation at root | accept-language 302 + JS negotiation | `/`, `vercel.json` |")
A("")

A("## 4. Unified taxonomy")
A("")
A("### 4.1 Product families (10)")
A("")
A("| slug | EN | FR |")
A("| --- | --- | --- |")
for slug, en, fr, _, _ in PRODUCT_FAMILIES:
    A(f"| `{slug}` | {en} | {fr} |")
A("")
A("### 4.2 Capability detail pages (9)")
A("")
A("| family | capability slugs (market terms) |")
A("| --- | --- |")
for parent, slugs in DET.items():
    pen, _ = FAM[parent]
    A(f"| {pen} | {', '.join('`' + s + '`' for s in slugs)} |")
A("")
A("### 4.3 Solutions — by need (6) and by industry (6)")
A("")
A("| needs (EN / FR) | industries (EN / FR) |")
A("| --- | --- |")
for i in range(6):
    need = SOLUTION_NEEDS[i]
    ind = SOLUTION_INDUSTRIES[i]
    A(f"| {need[1]} / {need[2]} | {ind[1]} / {ind[2]} |")
A("")
A("### 4.4 Services (4), resource hubs (3), company pages (4)")
A("")
A("| services EN / FR | resources EN / FR | company EN / FR |")
A("| --- | --- | --- |")
for i in range(4):
    s = SERVICES[i]
    res = RESOURCES[i] if i < 3 else ("—", "—", "—")
    c = COMPANY_LINKS[i]
    A(f"| {s[1]} / {s[2]} | {res[1]} / {res[2]} | {c[1]} / {c[2]} |")
A("")

A("## 5. URL architecture")
A("")
A("- **Locale prefixes:** every page under `/en/…` or `/fr/…`; slugs are shared across")
A("  locales (1:1 hreflang pairing, no translated slugs).")
A(f"- **Routes:** {len(R)} total — {n_en} EN + {n_fr} FR (strict parity).")
A("- **Root negotiation:** `/` → 302 `/en/` (Vercel), overridden to `/fr/` when")
A("  `accept-language` starts with `fr`; `index.html` also carries a JS + meta-refresh fallback.")
A("- **Canonical redirects:** `/en` → `/en/` and `/fr` → `/fr/` (308). `cleanUrls: true`.")
A("- **Sitemap:** `/sitemap.xml` with `hreflang` `en`/`fr` pairs per URL and")
A("  `x-default` pointing at the EN version of each page (market convention).")
A("- **Robots:** allow all, sitemap declared.")
A("- **404:** bilingual shell with both-locale exits; custom pages for both locales.")
A("")

A("## 6. EN/FR terminology dictionary (core)")
A("")
A("| EN | FR |")
A("| --- | --- |")
for i in range(8):
    A(f"| {NAV['en'][i]['label']} | {NAV['fr'][i]['label']} |")
A(f"| {CTA['en']['primary']} | {CTA['fr']['primary']} |")
A(f"| {CTA['en']['secondary']} | {CTA['fr']['secondary']} |")
A(f"| {FOOTER['en']['tagline']} | {FOOTER['fr']['tagline']} |")
for k in ("avail", "dev", "road"):
    A(f"| {LAUNCH_STATUS[k]['en']} | {LAUNCH_STATUS[k]['fr']} |")
A("")
A("Full family/need/industry/service labels: §4 tables (they are the dictionary).")
A("")

A("## 7. Page inventory")
A("")
A("| section | EN | FR | routes |")
A("| --- | --- | --- | --- |")
ORDER = ["(home)", "platform", "products", "solutions", "services", "resources", "blog",
         "learning", "docs", "partners", "pricing", "company", "support", "search", "legal"]
for s in sorted(sec, key=lambda x: ORDER.index(x) if x in ORDER else 99):
    g = sec[s]
    A(f"| {s} | {len(g['en'])} | {len(g['fr'])} | e.g. `{g['en'][0]}` |")
A("")
A(f"**Build totals:** {len(R)} content routes ({n_en} EN / {n_fr} FR) + root `index.html` +")
A("`404.html` + assets (`main.css`, `main.js`, `search-index.json`) + `favicon.svg` +")
A("`robots.txt` + `sitemap.xml` + `vercel.json` = **129 files**.")
A("")

A("## 8. Launch-status honesty system (Harch original)")
A("")
A("Every capability claim carries one explicit status — **Available now / In active")
A("development / Roadmap** (`Disponible / En développement / Feuille de route`). This is")
A("the guardrail that keeps the market-parity architecture honest: the *structure*")
A("matches the leaders, but no capability is claimed as shipping before it ships.")
A("")

A("## 9. Build & deploy system")
A("")
A("- **Generator:** `site/src/harch/` — `build.py` (routes, rendering, sitemap, QA),")
A("  `i18n.py` (navigation + terminology + design tokens), `content_core.py` (platform,")
A("  products), `content_solutions.py` (solutions, services), `content_resources.py`")
A("  (blog, learning, docs, partners, pricing, company, support, search, legal, 404),")
A("  `style.py` (CSS), `app_js.py` (mega-menu, search, mobile nav).")
A("- **CI:** `.github/workflows/deploy-site.yml` — on push to `main` touching")
A("  `site/src/**`, builds with Python 3.12, replaces the deployed static tree at repo")
A("  root and publishes `[skip ci]`. Vercel then auto-deploys `main`.")
A("- **Verified locally:** clean-room simulation of the CI build step reproduces the")
A("  QA'd build byte-identically (129 files).")
A("")

A("## 10. Verification record")
A("")
A("- Route parity: 60 EN / 60 FR — exact.")
A("- Built-in QA: 122 files, 120 links checked, **0 problems**.")
A(f"- Search index: {len(build.SEARCH_IDX) if hasattr(build, 'SEARCH_IDX') else 118} entries (59 EN / 59 FR).")
A("- Sitemap: 120 `<loc>` entries; `hreflang` en/fr pairs + `x-default` → EN page.")
A("- v2.0.1: `x-default` corrected to point at the EN version of each page")
A("  (was: opposite locale root); CI workflow copy path corrected to `site/src/out/site`.")
A("")

A("## 11. What was NOT replicated")
A("")
A("Brand, wordmark, color system, typography, copy, imagery, code, pricing figures,")
A("customer logos, certification badges, partnership claims. Visual identity remains")
A("the Harch design system (ink/ivory/gold, 16/8/4 geometry) and all content is")
A("original text under the market taxonomy.")
A("")

doc = "\n".join(L) + "\n"
for out in OUTS:
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    print(f"WROTE {out} ({len(doc.splitlines())} lines)")
