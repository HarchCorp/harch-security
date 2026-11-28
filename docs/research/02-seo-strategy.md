# 02 — SEO Keyword Universe & Strategy

> **Scope**: research and strategy only — no application code was modified by this work.
> **Artifacts**: keyword universe data at `data/seo/keywords.csv` (5,000 rows, EN + FR),
> generator script at `scripts/seo_keywords.py` (rerun with `python3 scripts/seo_keywords.py`).
> **Status of the company**: development-stage. Every page this strategy describes must carry
> honest status labels — **Implemented / In development / Long-term objective** — and must never
> claim customers, certifications, PASSI qualification, partnerships, operational statistics or
> production AI activation that do not exist.

---

## 1. Keyword methodology and honest limitations

### 1.1 What was built

A bilingual keyword universe of **5,000 queries** (2,500 EN + 2,500 FR) generated
programmatically from **editorially curated seed lists** combined combinatorially:

| Seed family | Size | Examples |
|---|---|---|
| Core entities | 72 (EN/FR pairs) | cybersecurity / cybersécurité, penetration testing / test d'intrusion, AI security / sécurité de l'IA, ISO 27001 |
| Modifiers | 42 EN + 44 FR | services, provider, consultant, guide, best practices, cost / prestataire, cabinet, méthodologie, prix |
| Sector qualifiers | 20 EN + 20 FR | for banks / pour les banques, for healthcare / pour l'assurance |
| Geographies | 24 EN + 22 FR (3 tiers) | Morocco, Casablanca, France / Maroc, Belgique, Québec |
| Curated "how to" pairs | 29 | how to do a penetration test / comment réaliser un test d'intrusion |
| Curated comparisons | 13 | penetration testing vs vulnerability assessment |
| AI-native differentiators | 22 | AI penetration testing, evidence-based security reporting |
| Brand / navigational | 8 | harch security, harchcorp, harch security login |

Query patterns combined: bare entity, "what is {entity}", entity×modifier,
entity×sector, entity×geography, entity×service-modifier×geo (money grid),
how-to, comparisons, differentiators, brand. French grammar is handled
explicitly (elision: *prestataire d'évaluation des risques Casablanca*;
juxtaposition for acronyms: *consultant ISO 27001 Maroc*). The full
candidate pool (≈15,200 strings) is deduplicated, then a deterministic
selection keeps 5,000 rows with **balanced tier caps** so the long tail is
not crowded out by head terms. Every row carries: `keyword, language, intent,
cluster, audience, geography, priority, candidate_page_family, notes`.

### 1.2 Derivation heuristics (all coded in `scripts/seo_keywords.py`)

- **Intent** — "what is / qu'est-ce que / guide / vs" → informational;
  "services / provider / prestataire / cost / platform" → commercial;
  "training / certification / checklist / template" → transactional;
  brand terms → navigational.
- **Cluster** — inherited from the seed entity's topic cluster (27 topic
  clusters + Brand).
- **Audience** — entity base audience (CISO, executive, IT director,
  developer, researcher, general) with modifier overrides (pricing/benefits/
  maturity/strategy → executive; training → general).
- **Priority** — P0 = must-win money/brand terms (importance-5 entities ×
  service modifiers × core geographies, e.g. *penetration testing services
  Morocco*); P1 = primary supporting terms (top entities' service variants,
  what-is, sector heads, how-to); P2 = long-tail content (guides, best
  practices, pricing-model queries, sector variations); P3 = coverage-only
  long tail (obscure geo/entity combinations, "near me" variants).

### 1.3 Honest limitations (must be restated wherever this data is used)

1. **No search-volume data.** We have no live keyword-tool data; no volume,
   difficulty or CPC numbers are used or invented anywhere. Priorities are
   **editorial heuristics**, not measured demand.
2. **Search Console will refine.** The heuristic priorities are placeholders
   to be replaced by real impression/click data once the site is live
   (see §9).
3. Keywords are **query strings, not prose** — forms like
   *prix test d'intrusion* or *SOC Maroc* reflect how people search, not
   editorial French/English.
4. Regional rows carry a mandatory honesty note: pages must state the real
   operational footprint (HQ Morocco) — **no fabricated local presence**.
5. Queries implying offerings we do not have (public training, published
   pricing) are kept in the universe but flagged so the targeting pages stay
   informational.

### 1.4 Resulting universe shape (from the generated CSV)

| Dimension | Distribution |
|---|---|
| Total | 5,000 (EN 2,500 / FR 2,500) |
| Priority | P0 395 (197 EN / 198 FR) · P1 1,400 · P2 2,300 · P3 905 |
| Intent | informational 2,419 · commercial 2,253 · transactional 312 · navigational 16 |
| Audience | ciso 1,550 · executive 1,247 · developer 774 · it-director 575 · general 491 · researcher 363 |
| Geography | global 2,965 · Casablanca 292 · France 289 · Rabat 288 · Morocco/Maroc 292 · Marrakech/Agadir/Tangier ≈ 380 · rest: Maghreb, Europe, Africa, Gulf, Canada/Québec |
| Candidate page families | Knowledge concepts 1,154 · regional market pages 1,075 · Knowledge guides 964 · Industries 690 · Capabilities 275 · Resources 256 · Trust & methodology 232 · Audiences (engineering) 144 · market coverage 126 · Platform 68 · Corporate 16 |

---

## 2. The 25 most important keyword clusters

Ranked by prioritized keywords (P0+P1) in the data. 13 clusters carry P0
keywords; the others' heads are P1 — P0 is deliberately reserved for
importance-5 "money" terms, which is why long-lead clusters (compliance
excepted via ISO 27001) start at P1. All keywords below exist verbatim in
`data/seo/keywords.csv`.

| # | Cluster | P0/P1 | EN head keywords | FR head keywords |
|---|---|---|---|---|
| 1 | Vulnerability Management | 66/148 | vulnerability assessment Morocco · vulnerability assessment Casablanca · AI vulnerability management | consultant en gestion des vulnérabilités Maroc · évaluation des vulnérabilités Casablanca · services de gestion des vulnérabilités |
| 2 | Threat Modeling & Risk | 32/112 | risk assessment Morocco · risk assessment services · threat modeling | évaluation des risques Maroc · consultant en évaluation des risques Maroc · modélisation des menaces |
| 3 | Compliance & Frameworks | 32/110 | ISO 27001 Morocco · ISO 27001 services Casablanca · GDPR compliance | ISO 27001 Maroc · consultant ISO 27001 Maroc · conformité RGPD |
| 4 | Security Assessment & Audit | 32/102 | security audit Morocco · security audit services · security assessment | audit de sécurité Maroc · audit de sécurité Casablanca · évaluation de sécurité |
| 5 | Penetration Testing | 34/84 | penetration testing Morocco · AI penetration testing · penetration testing services | test d'intrusion Maroc · services de test d'intrusion · prestataire de test d'intrusion Casablanca |
| 6 | AI & LLM Security | 33/81 | AI security Morocco · AI security platform · LLM security | sécurité de l'IA Maroc · consultant en sécurité de l'IA Maroc · plateforme de cybersécurité IA |
| 7 | Incident Response | 32/74 | incident response Morocco · incident response services · ransomware protection | réponse aux incidents Maroc · consultant en réponse aux incidents Maroc · protection contre les rançongiciels |
| 8 | Application Security | 32/72 | application security Morocco · application security services | sécurité des applications Maroc · consultant en sécurité des applications Maroc |
| 9 | Cloud & Infrastructure Security | 32/72 | cloud security Morocco · cloud security services · infrastructure security | sécurité cloud Maroc · consultant en sécurité cloud Maroc |
| 10 | Cybersecurity Fundamentals | 32/72 | cybersecurity Morocco · cybersecurity services · cybersecurity consultant Morocco | cybersécurité Maroc · consultant en cybersécurité Casablanca · prestataire de cybersécurité Casablanca |
| 11 | Secure Development | 0/72 | DevSecOps services · secure SDLC · code review | DevSecOps Maroc · cycle de développement sécurisé · revue de code |
| 12 | API Security | 32/38 | API security Morocco · API security services | sécurité des API Maroc · consultant en sécurité des API Casablanca |
| 13 | Security Operations & SOC | 0/70 | SOC Morocco · security operations · AI SOC automation | SOC Maroc · opérations de sécurité · automatisation du SOC par IA |
| 14 | Red, Purple & Blue Team | 0/44 | red team services · red team Morocco · purple team | équipe rouge Maroc · services d'équipe rouge · red team vs blue team |
| 15 | Identity & Zero Trust | 0/38 | zero trust services · privileged access · identity security | zero trust Maroc · accès privilégié · sécurité des identités |
| 16 | Data Protection & Privacy | 0/36 | data protection services · privacy engineering · GDPR compliance | protection des données Maroc · ingénierie de la vie privée · conformité RGPD |
| 17 | Network Security | 0/36 | network security services · network security Morocco | sécurité des réseaux Maroc · services de sécurité des réseaux |
| 18 | Security Automation | 0/34 | security automation platform · continuous security · security orchestration | automatisation de la sécurité · sécurité continue · orchestration de la sécurité |
| 19 | Security Posture & Maturity | 0/34 | security posture services · security maturity | posture de sécurité · maturité de la cybersécurité · modèle de maturité sécurité de l'IA |
| 20 | Security Testing & Validation | 0/34 | security testing services · security validation · security testing Morocco | tests de sécurité Maroc · validation de la sécurité |
| 21 | Managed Security Services | 0/27 | managed security services Morocco · managed security services | services de sécurité gérés Maroc · prestataire de services de sécurité gérés |
| 22 | Brand (navigational) | 6/10 | harch security · harchcorp · harch security platform | harch sécurité · harch security maroc · harchcorp |
| 23 | Container & Supply Chain Security | 0/0 (P2 102) | container security checklist · container security for SaaS | sécurité des conteneurs · sécurité de la chaîne d'approvisionnement |
| 24 | OT / ICS / SCADA Security | 0/0 (P2 92) | OT security services · SCADA security · OT security | sécurité OT Maroc · sécurité SCADA |
| 25 | Reporting & Evidence | 0/0 (P2 50) | evidence-based security reporting · verifiable security evidence | rapport de sécurité fondé sur des preuves · preuves de sécurité vérifiables |

Coverage tail (kept in the universe, not in the top 25): Security Governance
& Metrics, Security Awareness, Threat Intelligence.

**Why this ordering matters to Harch**: clusters 5, 6, 13, 18 and 25 are where
an AI-native, evidence-first entrant can differentiate (*AI penetration
testing, AI security platform, AI SOC automation, evidence-based security
reporting*) while clusters 1–4, 7, 10 carry the classic commercial demand that
defines credibility in Morocco and francophone Europe.

---

## 3. Topic-cluster architecture: pillars, clusters and the 200-page plan

### 3.1 Hub-and-spoke model

Each topic cluster gets **one pillar page** (broad, continuously maintained)
and **cluster pages** (spokes answering one distinct visitor need each).
Rules:

1. Every spoke links up to its pillar (and the pillar links down to every spoke).
2. Sibling spokes cross-link only where genuinely related (e.g. *penetration
   testing vs vulnerability assessment* ↔ both concept pages).
3. Every page has breadcrumbs (also emitted as BreadcrumbList structured data).
4. No orphans: a page that no family links to does not ship.
5. Link equity flows **from Knowledge (long-tail demand) toward Capabilities,
   Platform and Contact** — informational pages earn links and pass relevance
   to conversion pages through contextual links, never through boilerplate.
6. FR pages mirror the EN hub-and-spoke structure 1:1 (same graph, `/fr` paths).
7. One page = one distinct visitor need = one primary keyword set (from the
   universe). Overlap is resolved by choosing the stronger page and
   canonical/merging the weaker — no doorway-style duplication.

### 3.2 Families, page budgets and pillar mapping (~200 pages)

| Family | Pages | Pillar(s) | Spoke types |
|---|---|---|---|
| Corporate | ~12 | Company, vision, mission, principles | About HarchCorp, careers (honest), contact, brand/coverage pages |
| Capabilities | ~28 | `/capabilities` hub + one pillar per capability cluster | Direction pages (penetration testing, vulnerability management, assessments, application/API security, cloud & infrastructure, incident response, OT, red team) + 4–6 honest regional market pages |
| Industries | ~20 | `/industries` hub | Banks & financial services, insurance, industry/OT, healthcare, telecom, SaaS & digital, public institutions, energy, logistics, retail/e-commerce, fintech |
| Audiences | ~16 | `/audiences` hub | Business leaders, CISOs & security professionals, IT directors, developers/engineering, partners |
| Platform | ~16 | `/platform` hub + AI workforce | Architecture, missions & orchestration, Model Gateway, evidence & validation, human validation gates, reporting, R1 status |
| Trust & methodology | ~10 | `/trust` hub | Methodology, evidence & hash verification, human validation doctrine, compliance-readiness (ISO 27001 direction, honestly labeled), responsible AI |
| Knowledge | ~80 | `/knowledge` hub | ~30 concept pages (what-is/vs), ~35 guides (how-to, best practices), ~15 glossary entries (growing) |
| Resources | ~14 | `/resources` hub | Buying guides (how security services are priced — no fabricated numbers), checklists, maturity self-assessment, comparison pages |
| Legal | ~6 | — | Privacy, terms, responsible disclosure, cookies/consent |
| **Total** | **~200** | | |

### 3.3 Keyword → family mapping from the data

The `candidate_page_family` column maps each keyword to the family that would
own it, e.g.:

- *penetration testing services Morocco* (P0, commercial) → Capabilities
  (regional market page, honesty-labeled);
- *what is zero trust* (P1, informational) → Knowledge (concepts);
- *vulnerability management best practices* (P2) → Knowledge (guides);
- *ISO 27001 pour les banques* (P1) → Industries;
- *penetration testing cost* (P2, price) → Resources (buying guide — honest
  pricing-model guidance only);
- *AI security platform* (P0, commercial) → Platform (exists internally as
  R1, development stage — must say so).

---

## 4. URL strategy

1. **Language architecture**: EN at root (`/`), FR under `/fr` with identical
   structure; every page pair linked with reciprocal `hreflang` —
   `en`, `fr`, and `x-default` pointing at the EN version. FR slugs may
   differ from EN where the French term differs
   (`/capabilities/penetration-testing` ↔ `/fr/capacites/test-intrusion`).
2. **Depth ≤ 3** (counted as slug segments after the language root):
   `/capabilities/penetration-testing` (2), `/knowledge/guides/how-to-do-a-penetration-test` (3) is the maximum.
3. **Descriptive slugs**: lowercase, hyphenated, ≤5 words, no dates, no IDs,
   stable forever (renames use 301 redirects and update the sitemap).
4. Examples:

| Page | EN URL | FR URL |
|---|---|---|
| Capability pillar | `/capabilities/penetration-testing` | `/fr/capacites/test-intrusion` |
| Regional market page | `/capabilities/penetration-testing/morocco` | `/fr/capacites/test-intrusion/maroc` |
| Concept page | `/knowledge/concepts/what-is-zero-trust` | `/fr/savoir/concepts/zero-trust` |
| Guide | `/knowledge/guides/vulnerability-management-best-practices` | `/fr/savoir/guides/gestion-vulnerabilites-meilleures-pratiques` |
| Industry page | `/industries/financial-services` | `/fr/industries/services-financiers` |
| Platform page | `/platform/model-gateway` | `/fr/plateforme/model-gateway` |
| Comparison | `/knowledge/comparisons/penetration-testing-vs-vulnerability-assessment` | `/fr/savoir/comparisons/test-intrusion-vs-evaluation-vulnerabilites` |
| Buying guide | `/resources/how-security-services-are-priced` | `/fr/ressources/prix-services-cybersecurite` |

5. Trailing slashes consistent; parameters none; canonicals self-referencing
   absolute URLs; one canonical per page, FR and EN each canonical to itself
   (never cross-language canonicals — hreflang handles pairing).

---

## 5. On-page metadata patterns per family

Character budgets: **title ≤ 60 chars** (pixels matter more; keep brand
suffix + ` | Harch Security` = 16 chars), **meta description 140–155 chars**
(EN) / **≤ 160 chars** (FR — French runs longer; truncate sense, not words).
One primary keyword per page, in title, H1, first 100 words, URL; secondary
keywords in H2/H3 only where they read naturally. Never stuff; never
promise anything that does not exist.

| Family | Title formula (EN) | Example (EN ≤60) |
|---|---|---|
| Corporate | `{Entity} \| Harch Security` | `Harch Security — AI-Native Cybersecurity \| Harch Security` → use `About Harch Security \| Harch Security` (avoid double brand) |
| Capability pillar | `{Capability} — Direction & Services \| Harch Security` | `Penetration Testing — Approach & Services \| Harch Sec…` (trim) |
| Regional market page | `{Capability} in {Region} \| Harch Security` | `Penetration Testing in Morocco \| Harch Security` |
| Industry | `{Capability} for {Industry} \| Harch Security` | `Security Testing for Banks \| Harch Security` |
| Audience | `{Topic} for {Audience} \| Harch Security` | `Security posture for CISOs \| Harch Security` |
| Platform | `{Platform feature} \| Harch Security` | `Model Gateway — Provider Policy \| Harch Security` |
| Trust & methodology | `{Methodology topic} \| Harch Security` | `Evidence & Verification \| Harch Security` |
| Concept | `What Is {Concept}? Definition \| Harch Security` | `What Is Zero Trust? Definition \| Harch Security` |
| Guide | `{How-to/Best-practice} Guide ({Year}) \| Harch Security` | `How to Do a Penetration Test: 2026 Guide \| Harch Sec…` |
| Comparison | `{A} vs {B} \| Harch Security` | `Red Team vs Purple Team \| Harch Security` |
| Buying guide | `How {Service} Is Priced \| Harch Security` | `How Penetration Testing Is Priced \| Harch Security` |
| Legal | `{Document} \| Harch Security` | `Privacy Policy \| Harch Security` |

FR mirrors follow the same skeleton with French equivalents
(`Test d'intrusion — Approche & services | Harch Security`,
`Qu'est-ce que le zero trust ? | Harch Security`,
`Test d'intrusion au Maroc | Harch Security`).

**Description formulas** (state the benefit honestly + status label +
language; examples ≈150 chars):

- Capability: "How Harch Security approaches {capability} — methodology,
  evidence-backed findings, human validation. Status: in development."
- Concept: "A clear, practical definition of {concept}, how it works, and
  when it matters for security teams."
- Regional: "Harch Security's {capability} direction for {region} —
  Morocco-based, honest about what operates today."
- Platform: "Inside Harch's {feature}: how it works today (R1) and the
  roadmap ahead — transparently labeled."

**Honesty labels on-page** (mandatory): *Implemented* (e.g. mission
orchestration, evidence records with hash verification, human validation
gates, Model Gateway with provider registry/policies/budgets, RBAC, tenant
isolation, audit trails — per the tested release), *In development*
(commercial activation, first customer-facing services), *Long-term
objective* (PASSI direction, international certifications, further
geographies). Legal/compliance language never claims certification status
we do not hold.

---

## 6. Editorial calendar — first 6 months (bilingual from day one)

Principles: EN and FR publish **together** with hreflang; ~10–15 pages/month
(≈80 pages by month 6 of the ~200-page architecture); P0-driven pages first,
long tail progressively; every page gets internal links from existing pages
on its publish day; no page targets a keyword without a distinct need.

| Month | Family focus | Clusters/pages built | Pages (EN+FR each) |
|---|---|---|---|
| 1 | Corporate + Trust & methodology | Company, vision, mission, principles, HarchCorp context, contact; methodology hub, evidence & verification, human validation doctrine, compliance-readiness (honest status), responsible AI | ~12 |
| 2 | Capabilities pillars | Penetration testing, vulnerability management, security assessment & audit, incident response, cloud & infrastructure, application & API security direction pages + `/capabilities` hub | ~12 |
| 3 | Knowledge wave 1 + regional | What-is concepts for P1 clusters (zero trust, threat modeling, ransomware, red team…), how-to guides from the curated set, first 2 regional market pages (Morocco, Casablanca — honest footprint), Resources: pricing-model guide | ~14 |
| 4 | Industries + Audiences | Banks & financial services, insurance, telecom, healthcare, SaaS & digital, public institutions (6–8 industry pages); audiences: CISO, IT director, business leaders; remaining Rabat/France regional pages | ~12 |
| 5 | Platform + AI & LLM Security | Platform architecture, AI workforce, missions & orchestration, Model Gateway, evidence & validation, reporting (status labels everywhere); AI security pillar, LLM security, agentic AI security, AI SOC automation | ~14 |
| 6 | Glossary + long tail + comparisons | Glossary (15–20 entries), comparisons (13 curated), remaining P2 guides (best practices, checklists), OT/ICS and supply-chain direction pages, security posture & maturity; first quarterly measurement review (§9) | ~16 |

From month 7 onward: remaining industries/audiences, glossary growth,
refresh loop for month-1 pages using Search Console data, and expansion of
P3 coverage only where queries actually appear in Search Console.

---

## 7. Technical SEO foundation checklist

**Crawlability & indexing**
- [ ] `robots.txt` allows all public pages; disallows platform authenticated areas; references sitemap(s)
- [ ] XML sitemaps: one per language (`/sitemap.xml`, `/fr/sitemap.xml` or a single sitemap index with hreflang alternates), auto-updated on publish, submitted in Search Console
- [ ] `hreflang` on every page pair: `en`, `fr`, `x-default` (EN); implemented via `<link>` tags or sitemap alternates, mutually consistent
- [ ] Self-referencing canonicals; no cross-language canonicals; parameter-free URLs
- [ ] 301 redirect map maintained for any slug change; custom 404 with navigation
- [ ] No orphan pages; breadcrumbs on all pages (also BreadcrumbList JSON-LD)

**On-page & rendering**
- [ ] Semantic HTML (one H1, logical H2/H3), `lang="en"` / `lang="fr"` on `<html>`, UTF-8
- [ ] Mobile-first responsive; Core Web Vitals budgets (LCP < 2.5 s, INP < 200 ms, CLS < 0.1); image `alt` text; server-side rendering / static generation for all content pages
- [ ] HTTPS, HSTS, security headers (fits a security company's credibility)

**Structured data — only what is honest today**
- [ ] `Organization` — real facts only (name, URL, logo, sameAs only for profiles that actually exist, `areaServed` honestly, `knowsAbout` from the clusters) — no invented awards, reviews or ratings
- [ ] `WebSite` (with in-scope SearchAction if search ships)
- [ ] `BreadcrumbList` on all pages
- [ ] `FAQPage` **only** on pages with real, written FAQs — not templated fake Q&A
- [ ] `Service` markup **only when services genuinely operate** — NOT at launch (development-stage honesty); never `AggregateRating`, `Review` or `EmployerAggregateRating` fabrication
- [ ] No structured data for non-existent offerings (training, certifications)

**Content hygiene (per Google Search Essentials)**
- [ ] Every page serves a distinct visitor need; no near-duplicate/doorway pages across regions (one honest regional page per region we can truthfully describe)
- [ ] No scraped/stitched/boilerplate content; no mass-generated pages without review; no expired feel
- [ ] People-first: written for visitors first, with the primary keyword naturally placed; no keyword stuffing, no hidden text, no link schemes

---

## 8. SERP reality and compliance statement

**Reality**: nobody can guarantee rankings — not us, not any agency. Search
engines rank pages by relevance and authority they compute; positions move
with algorithm updates and competition. This strategy therefore commits to a
**durable-authority approach**, not ranking promises: solve a real visitor
need per page; be the most honest source in the segment (verifiable
evidence, transparent status labels); build bilingual topical depth
systematically (hub-and-spoke); earn links over time by being useful and
technically correct from day one. A development-stage company should expect
long-tail (P2/P3 informational) traction first, head terms later — and
should measure honestly (§9) rather than chase vanity positions.

**Compliance statement**: this plan follows Google Search Essentials and
its people-first content guidance and spam policies. Specifically we will
not: fabricate search volumes or statistics; create fake local pages or
claim physical presence where the company does not operate; generate
doorway or duplicated near-identical pages; use schema we do not qualify for
(Service, ratings, reviews); publish AI-generated bulk content without
human review (human validation gates are literally the product's doctrine);
stuff keywords or hide text; buy links or participate in link schemes. Each
page serves one distinct visitor need and carries honest status labels
(Implemented / In development / Long-term objective). This document itself
uses heuristic priorities only and states that limitation wherever
priorities appear.

---

## 9. Measurement plan

**Tooling (launch day)**
1. **Google Search Console** verified for the domain; both language
   sections (root and `/fr`) monitored; sitemaps submitted; international
   targeting reviewed via hreflang reports.
2. Privacy-friendly, cookie-consent analytics (aggregate only, no PII
   profiling; CNIL/EU-consent compatible for FR pages).
3. Quarterly export of Search Console queries → mapped against
   `data/seo/keywords.csv` (join on keyword string + language).

**Cadence**
- **Monthly ops**: indexation coverage (submitted vs indexed; investigate
  `Crawled – not indexed`), clicks/impressions/CTR/position for the 395 P0
  keywords, hreflang errors, canonical mistakes, CWV field data.
- **Quarterly re-prioritization**: rerun/patch of `scripts/seo_keywords.py`
  priorities **replacing heuristics with measured impressions/clicks**;
  retire keywords with zero impressions after 2 quarters of coverage;
  promote rising queries; feed learnings into the editorial calendar.
- **Honesty-label audit** every quarter: every capability/platform page
  still accurately reflects Implemented / In development / Long-term
  objective status.

**KPIs (directional, not promised)**
- Indexation: % of published pages indexed (target: nearly all).
- Discovery: impressions growing month-over-month on P1/P2 clusters.
- Engagement: clicks on P0 set; contact-form and platform-demo requests
  attributed to organic landing pages.
- Language balance: FR impressions roughly proportional to EN over time
  (validates the bilingual-from-day-one decision).
- Topical authority: presence in top-10 results for a growing set of
  long-tail cluster keywords before head terms.

**What we will never do with measurement**: publish fabricated traffic or
ranking numbers, or present heuristic priorities as measured demand.

---

### Regeneration

```bash
python3 scripts/seo_keywords.py   # regenerates data/seo/keywords.csv (~5,000 rows)
```

The script is deterministic (same seeds → same universe) and prints a full
summary (total rows, per-language, per-priority, per-intent, per-family
counts and top clusters with sample P0 keywords).
