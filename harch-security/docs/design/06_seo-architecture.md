# 06 — SEO Keyword Architecture & Clustering Framework

> **Status:** Phase 0 design deliverable — workstream 6 of 6 (SEO keyword universe + clustering).
> **Companion artifact:** `docs/design/06_keyword-seeds.csv` — 509 curated seed keywords (EN/FR).
> **Cross-workstream inputs:** `03_sitemap-v1.md` (187 pages, families A–J, per-page keyword cluster
> column), `05_localization-architecture.md` (explicit `/en/` + `/fr/` prefixes, hreflang matrix,
> per-locale metadata budgets §6, per-locale sitemaps §1.4), `02_audience-journeys.md` (journey pages
> that sequence shared content — they never clone it), `01_competitor-benchmark.md` (40-site
> benchmark; SERP-landscape observations feed cluster re-prioritization).
> **Precedent from research phase:** `docs/research/02-seo-strategy.md` + `data/seo/keywords.csv`
> (programmatic 5,000-row universe) — this document formalizes the methodology that artifact ran.
> **Company facts:** `docs/00_FOUNDER_CONTEXT.md` — AI-native cybersecurity company, Morocco base,
> development stage; platform today is internal production infrastructure; services first, products
> progressively; no commercial claims of capabilities that do not exist.

**Binding rules for this document:**

1. **No invented metrics.** No search volumes, difficulty scores, CTR or traffic numbers appear
   anywhere. The volume column of the CSV is `[ESTIMATE-TBD]` on every row until real tool access
   exists. Priorities are editorial heuristics, never measured demand.
2. **Cite Google for every compliance claim.** All URLs below were verified live (HTTP 200).
3. **Honesty constraints propagate into keyword decisions.** Queries implying offerings that do not
   exist are retained in the universe but flagged so their target pages stay informational.

**Page-family letters** (from sitemap workstream, 187 pages ≤ 200 ceiling):

| Letter | Family | Pages | Primary SEO role |
|---|---|---|---|
| A | Brand & Home | 8 | brand + top-of-funnel positioning heads |
| B | Capabilities & Services | 14 | commercial "money" terms (all labeled In development) |
| C | Platform & Technology | 14 | AI-native differentiation, Implemented facts |
| D | Industries & Audiences | 19 | sector + role-based demand |
| E | Trust, Methods & Compliance | 12 | methodology, evidence, oversight, compliance approach |
| F | Insights & Resources | 95 | informational long tail (articles, concepts, glossary, guides, FAQ) |
| G | Interactive Explorations | 8 | tool/demo queries; all synthetic-data banners |
| H | Regional Hubs | 5 | geo demand: Morocco real, others long-term objective |
| I | Contact, Support & Onboarding | 5 | navigational/conversion exits |
| J | Legal & Policies | 7 | navigational hygiene |

---

## 1. Compliance-first framing — principles mapped to Google Search Essentials

The controlling references are Google Search Essentials
(https://developers.google.com/search/docs/essentials), its spam policies
(https://developers.google.com/search/docs/essentials/spam-policies) and the helpful-content
guidance (https://developers.google.com/search/docs/fundamentals/creating-helpful-content).
Every Harch rule below cites the official document that motivates it.

| # | Principle | Harch rule | Official source |
|---|---|---|---|
| P1 | People-first, not search-engine-first | Every page is written for a named audience and job-to-be-done; keyword placement never dictates content decisions | https://developers.google.com/search/docs/fundamentals/creating-helpful-content |
| P2 | No scaled content abuse | 187-page ceiling; every page passes publication gates (parity, honesty label, cross-link audit); nothing generated-for-ranking without distinct value | https://developers.google.com/search/docs/essentials/spam-policies#scaled-content-abuse |
| P3 | No doorway pages | One page per distinct purpose; industry/regional pages must carry sector- or region-specific substance, never boilerplate variations | https://developers.google.com/search/docs/essentials/spam-policies#doorway-pages |
| P4 | No fake location pages | City queries (Casablanca, Rabat) resolve on the Morocco regional hub with the real HQ statement; no city × service grids; non-Morocco regions labeled Long-term objective | https://developers.google.com/search/docs/essentials/spam-policies#doorway-pages + https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites |
| P5 | No link schemes | No bought, exchanged or widget-injected links; all links editorial; no fabricated PR or guest-post farms | https://developers.google.com/search/docs/essentials/spam-policies#link-spam |
| P6 | No fake freshness | `lastmod` and visible dates change only for significant updates; no date-stamping churn; year-bearing titles only where content is genuinely refreshed | https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap ("Google uses the `<lastmod>` value if it's consistently and verifiably accurate… an update to the copyright date is not [significant]") |
| P7 | Structured data must be true | Markup describes content that genuinely exists (no fake FAQ, no Service markup for non-existent services); validated before ship | https://developers.google.com/search/docs/appearance/structured-data/sd-policies |
| P8 | Locale duplicates handled by hreflang, not penalties | EN/FR twins are separate canonicals joined by hreflang; never cross-locale canonicals | https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls + https://developers.google.com/search/docs/specialty/international/localized-versions |
| P9 | Crawlable rendered content | Marketing pages ship complete HTML (SSG/ISR); no crawler-only or user-only variants (no cloaking) | https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics |
| P10 | Page experience budgets | Core Web Vitals field targets at p75 (§5.7) treated as engineering budgets, not afterthoughts | https://developers.google.com/search/docs/appearance/page-experience + https://web.dev/articles/vitals |

**On AI-generated content (this site is AI-assisted by design):** Google's stated position is that
appropriate use of AI to produce *helpful* content is not against its guidelines; producing content
primarily to manipulate rankings is spam
(https://developers.google.com/search/blog/2023/02/google-search-and-ai-content). The binding
constraint for Harch is therefore P2 (scale discipline) plus the honesty-label system from the
sitemap workstream — never "AI content" itself.

---

## 2. Keyword universe methodology (target ≈ 5,000)

### 2.1 Six seed axes

The starter inventory (`06_keyword-seeds.csv`, 509 rows) is editorially curated across six axes;
the full universe expands from them mechanically (§2.4).

| Axis | Examples (EN) | Seeds' job |
|---|---|---|
| A1 Capability terms | security assessment, vulnerability management, security monitoring, incident response, infrastructure hardening, application security | money-term heads for family B |
| A2 Industry terms | cybersecurity for banks/healthcare/SaaS/telecom, OT security | family D sector demand |
| A3 Technology terms | AI-native, AI agents, LLM security, zero trust, XDR, CSPM, containers | family C and F concept demand |
| A4 Comparison terms | penetration testing vs vulnerability assessment, SOC vs MDR, ISO 27001 vs SOC 2 | investigational queries, concept pages |
| A5 Informational questions | what is…, how to…, how much does… | family F explainers/guides/glossary |
| A6 FR equivalents | test d'intrusion, audit de sécurité, cybersécurité Maroc, prestataire… | 1:1 FR twins of A1–A5 heads + FR-native demand |

### 2.2 Modifier matrices

EN modifiers (intent effect in parentheses):

| Modifier | Intent effect | Target family bias |
|---|---|---|
| services, provider, consultant, company, for startups | commercial | B |
| managed, 24/7, continuous, outsourced, nearshore | commercial | B/H |
| in Morocco, Casablanca, Rabat, France, Africa | commercial (geo) | H |
| what is…, how to…, how does… | informational | F |
| …vs…, best, top, list of, how to choose | investigational | F |
| cost, pricing, quote, template, checklist, example, download | transactional | F/I |
| brand terms (harch…) | navigational | A/C/I/J |

FR modifiers: `prestataire`, `cabinet`, `société`, `entreprise`, `consultant` (commercial);
`services`, `gérés`, `continue`, `24/7`, `externalisé` (commercial); `Maroc`, `Casablanca`,
`Rabat`, `Tanger`, `France`, `Afrique` (geo); `qu'est-ce que`, `c'est quoi`, `comment`
(informational); `meilleures`, `liste`, `vs`, `comment choisir` (investigational);
`prix`, `tarif`, `devis`, `modèle`, `checklist` (transactional). French elision and acronym
juxtaposition are handled explicitly (`prestataire d'évaluation des risques Maroc`,
`consultant ISO 27001 Maroc`, `SOC Maroc`) — keywords are query strings, not editorial prose.

### 2.3 Geography tiers (the honesty-sensitive axis)

| Tier | Terms | Treatment |
|---|---|---|
| T1 Morocco (real base) | Morocco, Maroc, Casablanca, Rabat, Tanger, Marrakech, Agadir | family H-02 owns them; real HQ statement; no city pages |
| T2 Francophone Europe (long-term) | France, Belgique, Suisse, Luxembourg, Québec | H-03 only; `Long-term objective` label; no local-presence claims |
| T3 Africa/Maghreb (ambition scope) | Africa, Afrique francophone, Maghreb, West Africa | H-01 hub context; no fake footprint |
| T4 Middle East / North America (reserved) | Middle East, Dubai, North America | H-04/H-05 reserved pages; nothing published until substance exists |

Rule: a T2–T4 term never generates a service-claim page; only market-context or informational
treatment. This is the anti-doorway firewall (P4).

### 2.4 Expansion pipeline and arithmetic

```
509 curated seeds (06_keyword-seeds.csv)
  → seed × modifier grid            ≈ 4,000–6,000 raw candidates (deterministic, logged)
  → SERP inspection loop (§2.5)     + 200–400/quarter discovered terms
  → dedup + normalization (locale-aware)
  → tier caps (P0 ≤8% · P1 ≈28% · P2 ≈46% · P3 ≈18%)   [editorial priority bands]
  → ≈ 5,000-row universe (≈2,500 EN + ≈2,500 FR; FR = mirrors of EN heads + FR-native terms)
```

Priority bands are **editorial heuristics only** (P0 = brand + money heads × core geographies;
P3 = coverage-only tail). They carry no volume claim and will be re-cut once Search Console
impression data exists (§7). The research-phase artifact `data/seo/keywords.csv` already models this
universe at full scale; the CSV here is the curated restart point with honest gap flags.

### 2.5 SERP inspection loop (no tool budget required)

1. Manual SERP inspection of the top-20 results for each cluster head: autocomplete suggestions,
   People-Also-Ask boxes, related searches, and which *page types* win (concept page vs service
   page vs glossary) — this decides intent mapping, not just keyword collection.
2. Each discovered term is logged with cluster, intent, family and a one-line SERP observation.
3. Quarterly cadence (§7.3); nothing is auto-ingested without editorial review (P2 discipline).
4. All Google-side behavior claims (title rewriting, snippet generation, hreflang effects) are
   read from the official docs cited in §1/§5, never from folklore.

### 2.6 Tools (all optional, access-dependent)

| Tool | Status | Use | Volume data? |
|---|---|---|---|
| Google Search Console | free, required once site is live | query mining, impressions, indexation, hreflang/structured-data errors (https://search.google.com/search-console/about) | real impressions replace heuristics (no third-party needed) |
| GSC Performance report | free | quarterly cluster/family cuts (https://support.google.com/webmasters/answer/7576553) | impressions + CTR |
| GSC API | free, engineering access | scheduled exports (https://developers.google.com/webmaster-tools) | same |
| Google Ads Keyword Planner | optional, account-gated | EN/FR demand signals only; requires active Ads account | would unlock volumes → `[ESTIMATE-TBD]` until then |
| Third-party suites (Ahrefs/Semrush/etc.) | optional, paid | competitive gap vs benchmark workstream | same gate |

**The framework is deliberately operable with zero tool access** — clustering, mapping, content
production and audits run on editorial rules; tool data only re-prioritizes.

### 2.7 Anti-fabrication rules (restated wherever this data is used)

- Volume column `[ESTIMATE-TBD]` everywhere; no difficulty/CPC numbers ever.
- No keyword implies an offering that exists: offering-implying queries are flagged and their
  target pages stay informational until the service is real (honesty labels do the work).
- No regional row may trigger a fake-presence page (T1–T4 rules).

---

## 3. Clustering method

### 3.1 Intent taxonomy (CSV values)

| Intent | Definition | Example |
|---|---|---|
| informational | learn/understand a concept or process | what is attack surface management |
| commercial | seek a service/provider/category with buying context | security assessment services Morocco |
| investigational | active evaluation and comparison of options | SOC vs MDR · cybersecurity companies in Morocco |
| transactional | seek a resource/action (template, price, download, quote) | incident response plan template |
| navigational | seek Harch or a specific Harch destination | harch security platform |

`investigational` is the mid-funnel class between informational and commercial; Google's own
taxonomy is not prescriptive here, so this split is editorial and must be applied consistently
across EN and FR rows.

### 3.2 Semantic clustering rules

| Rule | Statement |
|---|---|
| R1 | Keywords share a cluster when they name the **same head entity** (capability/technology) and the **same intent class** |
| R2 | Same entity, different intent → different cluster→page mapping (e.g. `penetration testing` informational → F concept; `penetration testing services` commercial → B) |
| R3 | Comparison terms (`A vs B`) join the cluster of the *more complex* entity and live on concept pages, never service pages |
| R4 | Question modifiers (what is/how to) join the cluster as supporting keywords, absorbed as H2s on the existing page unless they prove distinct intent at scale in GSC |
| R5 | Geo modifiers inherit the base cluster; they change the *page*, not the cluster |
| R6 | FR keywords mirror EN clusters 1:1 where the concept exists; FR-native terms (prestataire/cabinet culture, RGPD/NIS2 naming) form their own cluster rows when the SERP intent genuinely differs |
| R7 | Brand terms form one navigational cluster; sub-brand intents (platform, login, pricing) map to their real destination pages |
| R8 | SERP co-occurrence is the tiebreaker: if two terms return the same dominant page types, they can share a page; if not, they cannot |
| R9 | No cluster without a plausible owner family in A–J; unownable clusters are parked, not spread thin |

### 3.3 Cluster naming convention and registry

Naming: `CL-{nn}-{slug}` (e.g. `CL-02-ai-llm-security`); the CSV uses the human-readable name.
The registry is closed at 27 clusters — adding one requires a documented gap in GSC/SERP evidence.

| ID | Cluster | Pillar (sitemap v1) | Spokes | Notes |
|---|---|---|---|---|
| CL-01 | Cybersecurity Fundamentals | F-09 concepts hub | glossary F-62…F-71 | broad educational base |
| CL-02 | AI & LLM Security | B-06 ai-security-posture | F-22/F-23/F-24, C-03/C-05/C-11, E-05/E-10 | differentiation core |
| CL-03 | Penetration Testing | F-10 concept | B-02, E-02, F-84 | no service page in v1 — v2 candidate |
| CL-04 | Vulnerability Management | B-03 | F-12, F-42 | money head `vulnerability management process` |
| CL-05 | Security Assessment & Audit | B-02 | F-14, F-27, F-85 | assessment is the first direction |
| CL-06 | Threat Modeling & Risk | F-13 concept | F-15, F-26, B-02 | |
| CL-07 | Incident Response | F-25 concept | B-09, F-67 | B-09 is readiness, not response |
| CL-08 | Security Operations & SOC | — (no v1 page) | F articles would host it | v2 candidate: no SOC/MDR page exists |
| CL-09 | Managed Security Services | — | — | parked cluster: no direction page; keywords held informational |
| CL-10 | Security Automation | C-04 task lifecycle | F articles | automation = mission orchestration here |
| CL-11 | Reporting & Evidence | C-06 evidence engine | F-04, F-30, E-03 | "verifiable security evidence" implemented |
| CL-12 | Cloud & Infrastructure Security | B-05 | F-19, F-20 | hardening head terms live here |
| CL-13 | Network Security | F-77 glossary | B-05 spoke | |
| CL-14 | Identity & Zero Trust | F-16 concept | F-76, F-72/F-73 | |
| CL-15 | Container & Supply Chain Security | — (no v1 page) | glossary adjacency (F-78…F-82) | v2 candidate |
| CL-16 | Application Security | B-04 | F-18, F-88 | |
| CL-17 | API Security | F-74 glossary | B-04 spoke | |
| CL-18 | Secure Development | F-17 concept | F-82, F-88 | |
| CL-19 | Security Testing & Validation | — (no v1 page) | F-43 (false positives) | v2 candidate |
| CL-20 | Compliance & Frameworks | B-10 compliance-readiness | glossary F-54…F-61 | regulatory terms are context-only |
| CL-21 | Data Protection & Privacy | E-07 trust data-protection | F-59, glossary | |
| CL-22 | OT/ICS Security | D-04 industrial-ot | F-21, F-77 | |
| CL-23 | Red/Purple/Blue Team | F-11 concept | — | |
| CL-24 | Security Posture & Maturity | F-33 concept | B-06 spoke | |
| CL-25 | Security Awareness | B-08 direction | F-66 | In development label |
| CL-26 | Threat Intelligence | — (no v1 page) | — | v2 candidate |
| CL-27 | Brand | A-01 home | A-03/A-06, C-01, I-01 | navigational |

The sitemap workstream's per-page `Keyword cluster` column is the head-keyword contract: each
page's declared cluster (e.g. B-03 → `vulnerability management process`, H-02 → `cybersecurity
Morocco`, C-06 → `verifiable security evidence`) must equal its cluster's chosen head term in
this registry — the two documents reconcile 1:1.

### 3.4 Cluster→page mapping rules

| Rule | Statement |
|---|---|
| M1 | **One primary cluster per page.** The 17-field brief (§6.1) records it; the page's declared sitemap keyword is its head term |
| M2 | A page may additionally serve ≤ 3 **supporting clusters** (explicit H2-level sections), never more |
| M3 | Family F pages own informational and investigational intents for their cluster; family B pages own commercial intents; neither may compete for the same query (R2) |
| M4 | Geo-modified keywords route to H hubs; H pages then deep-link into B/D/F pages — no geo pages deeper than the hub |
| M5 | Industry-modified keywords route to D industry pages (requirements framing) not to B service pages |
| M6 | Family G explorations target tool-intent queries (`evidence verification tool`) only where the synthetic-data banner preserves honesty; never for service intents |

### 3.5 Cannibalization guardrails

| # | Guardrail | Detection / enforcement |
|---|---|---|
| G1 | Single owner: each keyword is assigned to exactly one URL in the brief (F02 field); assignment conflicts fail the brief gate | brief review |
| G2 | Two pages never share a primary cluster; the 187-page ceiling is itself a guardrail | sitemap CSV reconciliation |
| G3 | Same query ranking on two URLs (both impressions in GSC, both in top 20): keep the URL with higher CTR history; the other retargets to a distinct cluster or merges with a 301 (only for true duplicate purpose) | GSC performance filter, quarterly |
| G4 | Money-grid ban: no new page may claim a cluster that already has an owner, even via modifiers | brief gate |
| G5 | Long-tail questions are absorbed as sections (R4); a new page requires distinct SERP evidence, not enthusiasm | SERP inspection log |
| G6 | EN and FR twins are the *same* page pair (1:1); hreflang + self-canonicals per locale prevent cross-locale cannibalization | build-time hreflang check |
| G7 | B-13 pricing and B-14 case-studies placeholders never absorb transactional queries — `cost`/`case study` queries stay informational until those pages are real | CSV honesty flags |
| G8 | Reserved H-04/H-05 and wave-4 rows are not keyword targets until published; their terms are tracked but unassigned | quarterly audit |
| G9 | Quarterly cannibalization sweep results are logged in the effort register (sitemap workstream §6) so merges are a decision with a paper trail | operations |

---

## 4. On-page architecture

### 4.1 Global title/meta rules

- Unique, accurate, descriptive titles per page; Google may rewrite them for display — write for
  the query, not the pixel
  (https://developers.google.com/search/docs/appearance/title-link). Unique meta descriptions
  likewise (https://developers.google.com/search/docs/appearance/snippet).
- Character budgets and EN/FR title + description templates are **owned by the localization
  workstream** (`05_localization-architecture.md` §6.1–6.2: EN ≤ 60 / FR ≤ 70 title; EN ≤ 155 /
  FR ≤ 165 description; template table per family). This document adopts them verbatim and adds
  only the SEO-side rules below.
- Keyword-bearing head first (truncation loses only the tail — 05 §6.1 rule); one continuous
  `H1` per page, template-driven.
- Year-bearing titles (05 §6.2 "Best Practices — {Year} Guide") only where the guide is
  genuinely refreshed that year (P6); otherwise evergreen titles without dates.

### 4.2 Per-template patterns (SEO additions on top of 05 §6.2)

| Template (family) | H1 pattern EN | H2 skeleton (fixed minimum) |
|---|---|---|
| Home (A-01) | brand statement (05 §6.2) | what we are · status label · what exists today · audiences |
| Capability (B) | {Service} — direction and method | what it covers · how missions run · evidence output · status label · related industries |
| Platform (C) | {Component} — how it works | what it is · what is implemented today · what stage 2–3 means (undated) · trust counterpart |
| Industry (D) | Cybersecurity in {sector} | sector requirements · regulatory context · relevant capabilities · what Harch does not claim |
| Audience journey (D) | For {role} | your entry points · the 5-step path · what to read next |
| Trust (E) | {Trust topic} | principle · how it is engineered · what can go wrong without it · implemented basis |
| Concept (F) | What is {concept}? | definition · why it matters · how it works · misconceptions · related terms |
| Guide (F) | How to {task} | prerequisites · steps · checklist · further reading |
| Glossary (F) | {Term} — definition | definition · in one sentence · related terms · canonical concept link |
| Regional hub (H) | Cybersecurity in {region} | market context · Harch's real footprint · languages · related pages |
| Exploration (G) | {Tool} — try it | what it shows · the data honesty banner · what it demonstrates |
| Contact (I) | Talk to us | what a conversation covers · what we cannot offer today · form |

### 4.3 Internal linking model (hub-and-spoke)

The sitemap workstream (03 §5) owns the quotas; SEO enforces and extends:

| Rule | Statement |
|---|---|
| L1 | Family hubs (A-01, B-01, C-01, D-01/D-12, E-01, F-01, G-01, H-01, I-01, J-01) are complete indexes of their family + the footer columns — the crawl-equity backstop |
| L2 | Cross-link minimums from 03 §5.2 apply verbatim (capabilities→2 industries+2 concepts+trust twin+exploration; platform→trust twin+glossary; industry→2 capabilities+concept+regulatory glossary; concept→3 concepts+2 glossary terms) |
| L3 | Anchor conventions: descriptive lowercase phrases matching the target's primary keyword *or* a close natural variant; one primary anchor per target per page; never "click here"; no exact-match anchor stuffing — vary anchors naturally so link context, not repetition, signals relevance |
| L4 | Link direction of flow: F (long-tail demand) → B (money pages) → H/I (geo/exit) — knowledge earns equity, capabilities spend it |
| L5 | Every page: locale twin link (language switcher), home, family hub, breadcrumbs — no orphans (build-time link audit in 03 §5.4 enforces) |

### 4.4 Breadcrumb policy

Adopted from sitemap workstream 03 §5.3 unchanged: `Home / Family / Page` (4 crumbs only at the
depth ceiling); localized labels (`Accueil / Plateforme / Architecture`); BreadcrumbList JSON-LD
per locale (source: https://developers.google.com/search/docs/appearance/structured-data/breadcrumb);
breadcrumbs on every page except locale roots; a fifth crumb means the URL is too deep and gets
restructured.

---

## 5. Technical SEO foundation

### 5.1 URL and locale architecture

Per localization workstream 05: explicit `/en/` + `/fr/` prefixes for both languages; root `/`
is a 302 negotiating redirect that never serves content, never carries a canonical, and never
appears in sitemaps; trailing-slash and slug conventions per 05 §3 (FR slugs are translated,
ASCII, lowercase). SEO adds: one canonical form + 301 discipline for every variant
(https://developers.google.com/search/docs/crawling-indexing/canonicalization,
https://developers.google.com/search/docs/crawling-indexing/url-structure).
**Open integration item:** 03 §4.3 specifies clean URLs (no trailing slash, 301 from slash
variants) while 05 §3.1 specifies consistent trailing slashes — one convention must win at
integration; SEO is indifferent *provided* a single canonical form plus 301s is enforced (P8
sources above).

### 5.2 Canonical policy

Self-referencing canonical per locale; never EN↔FR cross-canonicals (hreflang owns the pairing);
`?lang=` parameters stripped via self-canonical; localized pages are language versions, not
duplicates — consolidation is for true duplicates only
(https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls).

### 5.3 XML sitemap(s)

Per 05 §1.4: two locale sitemaps (`/en/sitemap.xml`, `/fr/sitemap.xml`) + one index. SEO rules:

- Only published pages (no placeholders, no reserved wave-4 rows, no root redirect URL).
- `lastmod` = date of last *significant* update — Google's own words: "Google uses the `<lastmod>`
  value if it's consistently and verifiably (for example by comparing to the last modification
  of the page) accurate"; `<priority>` and `<changefreq>` are ignored
  (https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).
- Googlebot discovers sitemaps via robots.txt `Sitemap:` line and Search Console submission
  (https://developers.google.com/search/docs/crawling-indexing/robots/intro).
- No image sitemaps at launch (no image-heavy families); revisit if explorations G grow
  (https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps).

### 5.4 robots.txt and indexing control

| Route class | robots.txt | Meta robots | Rationale |
|---|---|---|---|
| `/en/*`, `/fr/*` public pages | allowed | index,follow | the product |
| operator console + `/login` + `/api/*` | disallowed | noindex where reachable | operational surfaces, zero SEO value |
| draft/unpublished pages | not in sitemap; noindex until parity | noindex | parity gate (05 §4.5) |

Caution honored: a robots.txt-disallowed URL cannot be seen to honor `noindex`, so the
block-indexing guidance is respected for genuinely public-but-non-content URLs by choosing one
layer deliberately (https://developers.google.com/search/docs/crawling-indexing/block-indexing);
the console routes (already disallowed) accept the trade-off — if any ever leak into the index,
unblock → noindex → wait for recrawl. CSS/JS are never blocked
(https://developers.google.com/search/docs/fundamentals/seo-starter-guide).

### 5.5 hreflang (per localization workstream 05 §1.2)

Every page emits `en` → `/en/{slug}`, `fr` → `/fr/{slug}`, `x-default` → the EN page; absolute
URLs returning 200; bidirectional (each twin references the other + itself); no `ar` or future
locale placeholders — invalid or unmatched values are reported as hreflang errors
(https://developers.google.com/search/docs/specialty/international/localized-versions).
Automatic redirects can prevent crawlers from reaching all language versions — Harch avoids the
trap: only `/` redirects, and both locales stay reachable via the visible switcher, hreflang
clusters, and both sitemaps (same source, §11.1 of the localized-versions doc).
Error checklist enforced at build: missing return tag · invalid code (e.g. `en-MA`) · count
mismatch between twins · missing x-default · trailing-slash mismatch · cross-locale canonical.

### 5.6 Structured data plan

General rules: one locale-parameterized JSON-LD graph per page (05 §6.4); markup must be a true
and complete representation of on-page content
(https://developers.google.com/search/docs/appearance/structured-data/sd-policies); validation
before ship (https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data).

| Type | Where | Notes | Source |
|---|---|---|---|
| Organization | all pages (site graph) | name never translated; only real `sameAs` (HarchCorp) — no fabricated social profiles | https://developers.google.com/search/docs/appearance/structured-data/organization |
| WebSite | per-locale site node | per-locale `inLanguage`; the sitelinks-searchbox feature was retired — no `SearchAction` dependency | https://schema.org/WebSite + https://developers.google.com/search/updates |
| BreadcrumbList | every page except locale roots | mirrors visible breadcrumbs (03 §5.3) | https://developers.google.com/search/docs/appearance/structured-data/breadcrumb |
| Service | capability pages B-02…B-11 only | Google defines **no Service rich result** (not in the structured-data gallery) — schema.org markup is valid but must not imply a live commercial offering; B pages are labeled In development | https://schema.org/Service + https://developers.google.com/search/docs/appearance/structured-data/search-gallery |
| FAQPage | F-94 only, real Q&A | only genuinely published question/answer pairs; no synthetic FAQ blocks; FAQ rich results are no longer in Google's gallery — markup is optional and must not be fabricated | https://schema.org/FAQPage + sd-policies (above) |
| Article / WebPage | F articles and concept pages | `inLanguage`, ISO 8601 dates, `url` = own canonical | https://developers.google.com/search/docs/appearance/structured-data/article |

### 5.7 Core Web Vitals budgets (field data, 75th percentile)

| Metric | Budget | Primary levers | Source |
|---|---|---|---|
| LCP | ≤ 2.5 s | SSG HTML, priority hero image, preloaded fonts | https://web.dev/articles/vitals + https://web.dev/articles/optimize-lcp |
| INP | ≤ 200 ms | hydration discipline, interaction moments isolated | https://web.dev/articles/inp (INP replaced FID in March 2024) + https://web.dev/articles/optimize-inp |
| CLS | ≤ 0.1 | explicit image dimensions, reserved slots for interactive moments | https://web.dev/articles/optimize-cls |

Measured in the field (CrUX / Search Console CWV report) with PageSpeed Insights as the lab
proxy (https://developer.chrome.com/docs/crux/, https://pagespeed.web.dev/); page-experience
guidance: https://developers.google.com/search/docs/appearance/page-experience. CWV is a *tier*
signal, not a ranking guarantee — treated as engineering budgets regardless.

### 5.8 Rendering strategy

All marketing pages A–H are statically generated (SSG) with ISR for genuinely dynamic sections —
complete HTML ships to crawlers and users identically; interactive elements hydrate islands
(https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics).
The authenticated console is not part of the marketing render surface at all.

### 5.9 Image and font performance

- Images: modern formats (AVIF/WebP), explicit `width`/`height`, lazy except LCP hero (CLS/LCP
  levers above); decorative SVG inlined where small.
- Fonts: subset + `preload` + `swap` display, self-hosted (LCP lever; and no third-party font
  beacon — consistent with the minimal-cookies posture in 05 §2.3).
- Both families verified in the lab before each wave gate; field CWV monitored quarterly (§7.3).

---

## 6. Content operations

### 6.1 Content brief template (17 fields — one per page, gates publication)

| Field | Content |
|---|---|
| F01 primary_keyword | the page's cluster head term (= sitemap keyword cluster column) |
| F02 secondary_keywords | ≤ 3 supporting clusters' terms assigned to this URL (G1 single-owner record) |
| F03 url_pair | `/en/{slug}` + `/fr/{slug}` |
| F04 family | A–J |
| F05 honesty_label | Implemented / In development / Long-term objective |
| F06 primary_intent | one of §3.1's five values |
| F07 audience | from the sitemap page's audience column |
| F08 job_to_be_done | one sentence: who needs what from this page |
| F09 questions_to_answer | PAA-derived, from the SERP inspection log |
| F10 outline | H2/H3 skeleton per §4.2 |
| F11 links_in | mandatory inbound links (hub, siblings per 03 §5.2) |
| F12 links_out | minimum cross-links per 03 §5.2 rules |
| F13 assets | diagrams/interactive moment (geometry workstream) with data honesty banner |
| F14 structured_data | types from §5.6 permitted for this template |
| F15 eeat_evidence | named sources, authorship, review record (§6.2) |
| F16 word_floor | template minimum (§6.4) |
| F17 gates | parity ✓ honesty label ✓ link audit ✓ effort register ✓ |

A page failing any gate does not enter the sitemap (publication gates from the sitemap
workstream; identical mechanics).

### 6.2 E-E-A-T evidence requirements

E-E-A-T is evaluated by quality raters and expressed through the helpful-content system —
the sources are Google's rater guidelines
(https://guidelines.raterhub.com/searchqualityevaluatorguidelines.pdf) and
https://developers.google.com/search/docs/fundamentals/creating-helpful-content. Harch's
evidence rules:

| Dimension | Harch rule |
|---|---|
| Experience | first-hand content only where Harch has actually built: platform pages cite implemented behavior (22 passing tests, ADRs, engineering record C-14); nothing pretend-run |
| Expertise | technical accuracy, primary sources cited (standards bodies, official docs); no credential theater |
| Authoritativeness | brand honesty: development stage stated; no fabricated case studies, testimonials, client logos, or named experts with invented résumés |
| Trust | the status-label system *is* the trust artifact; Organization structured data carries only real identifiers; legal pages never publish unverified text |

### 6.3 Update cadence

| Object | Cadence | Rule |
|---|---|---|
| Money pages (B, H-02) + top concepts | quarterly review | content, links, lastmod updated only if significant (P6) |
| Glossary + regulatory pages | on regulatory change (DORA/NIS2/RGPD/09-08) or annual | factual updates logged in effort register |
| Long-tail articles | annual sweep or when GSC shows decay on their cluster | improvement, never date-bumping |
| Newsroom (A-08) | only real dated announcements | nothing fabricated to feed freshness |

### 6.4 Thin-page prevention (word floors + distinctiveness)

| Template | Floor | Distinctiveness requirement |
|---|---|---|
| Capability (B) | ~1,200 words | method, scope, evidence output, status — no generic agency copy |
| Industry (D) | ~900 words | ≥ 5 sector-specific requirements + regulatory context; zero boilerplate repeats across sectors |
| Concept (F) | 800–1,500 words | one concept per page; concept explains, glossary defines — never both |
| Glossary (F) | ~200+ words | substantive definition + cross-links or it is not published |
| Regional hub (H) | ~700 words | real footprint facts; long-term labels; no invented local presence |
| Guide (F) | ~1,500 words | usable steps, real checklist |
| Trust (E) | ~800 words | mirrors an implemented control or a published principle — nothing aspirational unlabeled |

Floors are necessary-not-sufficient: the anti-doorway rule (P3) is substance per page, checked at
the wave gates, not word count alone.

---

## 7. Measurement

### 7.1 GSC/GA4 setup plan

| Step | Action |
|---|---|
| 1 | Domain property verified via DNS (covers `/en/` + `/fr/` and the root redirect) |
| 2 | Submit sitemap index; monitor coverage vs the 187-page plan (leaks = gate failures) |
| 3 | GA4 property; events: `contact_form_submit`, `language_switch`, exploration interactions |
| 4 | Link GSC ↔ GA4 for query attribution |
| 5 | Regex filters per family for performance cuts (e.g. `/en/capabilities|/fr/capacites` → B) |
| 6 | Brand vs non-brand segmentation: `^(.*\bharch\b|\bharchcorp\b)` |
| 7 | Optional: scheduled API exports for the quarterly audit (GSC API, §2.6) |

### 7.2 KPI tree (no numeric targets before a live baseline — first quarter = baseline)

```
Indexation health          % of published pages indexed · hreflang errors = 0 · CWV p75 within budgets
└─ Rankings                cluster head-term positions per family (GSC average position)
   └─ Impressions          GSC impressions by family and cluster (regex cuts)
      └─ CTR               impressions → clicks per template type (title/meta iteration signal)
         └─ Conversions    contact_form_submit → qualified conversations (the only honest exit)
```

Direction-of-improvement only; fabricated traffic projections are banned by the same rule as
volumes (§2.7). Conversion is a *conversation request*, not a sale — matching the
development-stage posture.

### 7.3 Quarterly audit cadence

| Audit | Content |
|---|---|
| Q-check 1 | cannibalization sweep (G3): queries with two URLs in top 20 → merge/retarget decisions logged |
| Q-check 2 | hreflang + canonical integrity from GSC crawl stats and the build-time checker |
| Q-check 3 | CWV field data review per family; levers re-prioritized |
| Q-check 4 | thin-page prune: pages with impressions but CTR floor / no clicks for 2 quarters → improve, merge, or cut (cut rows stay in the effort register) |
| Q-check 5 | SERP-inspection refresh: new terms into the universe log; new clusters require evidence (R9) |
| Annual | full registry reconciliation vs sitemap v2; volume column re-cut **only** if tool access exists by then |

---

## 8. Risk register

| Risk | Policy anchor | Severity | Mitigation |
|---|---|---|---|
| AI-generated thin content at scale (scaled content abuse) | spam-policies#scaled-content-abuse + AI-content blog (§1) | high | 187-page ceiling; 17-field briefs; word floors; publication gates; human validation before publish (mirrors the platform's own drafts-until-validated rule) |
| Doorway pages from geo × service permutations | spam-policies#doorway-pages | high | no city pages; H hubs only; T2–T4 informational treatment; industry distinctiveness rule |
| hreflang errors (missing return tags, invalid codes, parity breaks) | localized-versions doc | medium | 1:1 parity gate (05 §4.5); build-time checker; no future-locale placeholders |
| Cross-locale duplicate-content confusion | consolidate-duplicate-urls | medium | self-canonical per locale; hreflang clusters; never cross-locale canonicals |
| Fake freshness (lastmod/date churn) | build-sitemap lastmod rule | medium | lastmod only on significant updates; evergreen titles unless truly refreshed |
| Structured data mismatch (Service/FAQ implying live offerings) | sd-policies | medium | no rich-result claim for Service/FAQ (§5.6); pre-ship validation; honesty labels precede markup |
| Cannibalization between B money pages and F concept pages | — (quality, not policy) | medium | R2/M3 intent split; G1 single-owner briefs; quarterly sweep |
| E-E-A-T weakness of an unknown development-stage brand | rater guidelines | medium | implemented-facts grounding; transparency page E-12; no fabricated authorship; honesty labels |
| Link schemes under growth pressure | spam-policies#link-spam | low | no purchased/exchanged links; editorial outreach only; documented in effort register |
| Index bloat from placeholders/reserved pages | block-indexing + sitemap rules | low | reserved rows never in sitemap.xml; noindex on unpublished; footer lists published pages only |

---

## 9. Starter seed inventory description (the CSV)

`06_keyword-seeds.csv` — **509 seed rows** (plus header), columns:
`keyword, language, intent, suggested_cluster, target_page_family, volume, notes`.

- `volume` is the literal `[ESTIMATE-TBD]` on every row — the anti-fabrication contract (§2.7).
- `suggested_cluster` uses the §3.3 registry names; `target_page_family` uses the sitemap
  workstream's letters A–J.
- `notes` carries four kinds of flags: **honesty flags** (no local presence / no pricing page /
  no training offering / never claim PASSI / never claim certification), **mapping rationale**
  (which sitemap page owns or should own the term), **gap flags** (clusters with no v1 page —
  pentesting, SOC/MDR/MSSP, threat intelligence — marked v2 candidates), and **FR-mirror flags**.

Distribution (verified against the file):

| Dimension | Split |
|---|---|
| Language | EN 332 · FR 177 |
| Intent | informational 255 · commercial 199 · investigational 23 · navigational 20 · transactional 12 |
| Family | A 11 · B 75 · C 16 · D 38 · E 9 · F 255 · G 4 · H 90 · I 8 · J 3 |
| Clusters | 27/27 represented; top: Cybersecurity Fundamentals 107 · AI & LLM Security 54 · Incident Response 31 · Compliance & Frameworks 31 · Security Operations & SOC 30 · Cloud & Infrastructure Security 30 |
| Coverage | AI-native concepts (CL-02 heads + platform terms) · services families (assessment, monitoring, response, hardening) · industries (D terms) · Morocco/Africa + francophone Europe (T1–T4 tiers) · comparison/informational (A4/A5 axes) · FR equivalents of the most important EN heads |

F-family dominance (255/509 ≈ 50%) mirrors the sitemap's own shape (F = 95/187 pages ≈ 51%):
the informational long tail is where a development-stage company can rank honestly first, before
any commercial claim exists. H (90) reflects bilingual Morocco/francophone demand. B (75) is the
money-term set awaiting real service pages — every row carries an honesty note.

The CSV is the *curated* core, not the whole universe: seeds × modifiers (§2.2) + the SERP loop
(§2.5) expand it toward ≈ 5,000 rows with tier caps (§2.4). Re-run reconciliation after every
sitemap revision: seed `target_page_family` values must always name a page that exists or a
logged v2-candidate gap (G8).

**Open questions (to resolve with other workstreams):**

1. Trailing-slash convention conflict between 03 §4.3 (clean) and 05 §3.1 (slash) — pick one at
   integration (§5.1).
2. When does a pentest/SOC/MDR direction page justify creation (CL-03/08/09 gaps) — sitemap v2
   decision driven by founder service sequencing, not by keyword demand alone.
3. Volume/difficulty tool access (Keyword Planner or third-party) — without it, `[ESTIMATE-TBD]`
   persists indefinitely; acceptable, per §2.6 the framework runs without it.
4. Whether the `notes` gap flags (v2 candidates) should flow into the sitemap workstream's
   headroom slots (13 spare pages under the 200 ceiling) at the next revision.
5. Competitor benchmark (workstream 01) landed mid-batch; its SERP observations were not yet
   folded into cluster priority bands — re-cut the bands when integrating (§2.4).
