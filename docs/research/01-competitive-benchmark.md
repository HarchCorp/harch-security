# 01 — Competitive Website Benchmark

> Research document for the new Harch Security website.
> **Scope rule:** this is research only. We borrow **functional design patterns** (information architecture, interaction models, trust mechanics, SEO structure). We never copy source code, written copy, imagery, logos, or the distinctive visual identity of another company. Every recommendation below is filtered through Harch's fixed brand DNA (neutral-950/white surfaces, Inter + Space Mono, emerald-500 primary CTA, sky-500 security accent, alternating dark/light sections, 16/8/4 grids, 4/8px spacing multiples).
>
> Observation period: November 2026. Live-web evidence was captured via `curl` (HTTP/2, desktop user-agent, `Accept-Language: en`) and parsed for title/meta/canonical/hreflang/robots, H1–H2 sequences, link graphs, sitemaps, robots.txt, llms.txt, font and interaction signals.

---

## 1. Methodology

**What was studied.** 46 websites across five categories:

1. Global cybersecurity vendors (17): CrowdStrike, Palo Alto Networks (incl. its Idira identity page, formerly CyberArk), Zscaler, Fortinet, SentinelOne*, Sophos*, Trend Micro, Check Point, Recorded Future*, Snyk, Tenable, Rapid7, Qualys, Mandiant (Google Cloud Security), Okta, Wiz.
2. Managed security / offensive-security firms (12): NCC Group*, Bishop Fox, Trail of Bits, Offensive Security*, Cobalt, HackerOne, Bugcrowd, Synack*, Intigriti, Praetorian, TrustedSec, SANS.
3. AI-native technology companies (4): Anthropic, OpenAI, Cohere, Scale AI.
4. Cloud & infrastructure companies (7): Vercel, Stripe, Cloudflare, AWS, Palantir, Databricks, Supabase.
5. Design-led product companies (6): Apple, NVIDIA, Tesla*, Linear, Anduril, SpaceX*.

(* = the site was behind a bot-protection or geo-restriction wall; analysis for those relies on search snippets plus prior knowledge and is marked accordingly in the confidence register.)

**How it was studied.** For each site: (a) homepage HTML was fetched and cached locally; (b) a parser extracted `<title>`, meta description, canonical, hreflang set, robots meta, the H1/H2 sequence (a good proxy for homepage section architecture), the deduplicated internal link graph (a proxy for navigation and IA), and font-family declarations; (c) selected deep resources were fetched — robots.txt, sitemap.xml indexes, llms.txt, trust centers, R&D/publications pages, one French-locale page — to study SEO architecture and trust mechanics directly; (d) technology signals (canvas/WebGL, video, Framer-motion, custom webfonts) were grepped from raw HTML.

**Limitations.**

- Static HTML analysis only: no rendered screenshots, no Lighthouse runs, no scroll-timeline capture. Visual judgments on spacing/typography are inferred from markup, class names, and font declarations rather than pixel inspection.
- 8 of 46 sites actively block non-browser clients (Cloudflare/Azure-WAF/Sucuri challenges, Vercel security checkpoint). For those we used knowledge-based descriptions, clearly marked, with lower confidence.
- Headless (client-rendered) sites can hide H1/H2 content from plain HTML; e.g. Palantir, NVIDIA and Anduril render headings via JS/JSON payloads. Where detected, this is reported as a finding (crawler-hostility is itself an SEO anti-pattern), not as missing data.
- One snapshot in time (November 2026): A/B tests, seasonal banners (e.g. Apple's Black Friday tile, CrowdStrike "cyber-Monday deals" page) may not be representative of the steady state.
- We studied homepages deeply and only sampled deeper pages; conclusions about docs portals and product pages are directional.
- The environment does not provide dedicated WebSearch/WebFetch tools; equivalent HTTP fetching was performed with `curl` inside the sandbox. Confidence levels are assigned per site.

---

## 2. Benchmark table (46 sites)

Legend: **HA** = hero architecture (homepage section order); **NAV** = navigation pattern; **INT** = notable interaction; **TRUST** = trust approach; **SEO** = SEO/URL pattern; **W** = one weakness. Confidence: (F) fetched-and-parsed; (K) knowledge-based due to bot-wall.

### Category 1 — Global cybersecurity

| Name | URL | Homepage architecture (HA) | NAV | Notable interaction | Trust approach | SEO / URL pattern | One weakness (W) |
|---|---|---|---|---|---|---|---|
| CrowdStrike (F) | crowdstrike.com/en-us/ | Hero "One unified platform to secure the agentic enterprise" → frontier-AI lab story → tailored bundles → solutions-by-platform grid | Global nav + language selector; subdomains: community, developers, marketplace, support, IR | `/adversaries/` threat-research hub as content destination | Press releases (acquisitions), platform taxonomy; robots meta `max-image-preview:large` | `/en-us/` locale prefix; `/platform/<domain>/<feature>` tree; `/products/trials/try-falcon/` free-trial URL | Falcon-brand sprawl: every product renamed "Falcon", hard to mentally separate capabilities |
| Palo Alto Networks (F) | paloaltonetworks.com | Hero "Platformization… AI-ready infrastructure" → "Secure whatever, whenever, wherever — with less complexity" → capability lanes | Mega-nav; dedicated Unit42 research subdomain; docs subdomain | Publishes `llms.txt` and `.md` versions of pages (index.md) — AI-agent-facing | hreflang across ~20 ccTLDs (.de .fr .cn …) + x-default | ccTLD-per-country; `index.md` + `llms.txt` for AI crawlers | ccTLD architecture fragments domain authority; "platformization" jargon |
| Zscaler (F) | zscaler.com | Hero "Zero trust architecture beats AI threats" → "One platform" → scale/trust w/ named customer + employee count → industry journeys carousel → final CTA | Language subdirs /br /de /es /fr…; trust.zscaler.com and threatlabz research subdomains | Industry-journey carousel (Financial Services, Healthcare, …) | Named customers with employee counts ("Deutsche Börse Group, 16,000 employees"); trust portal | Language subdirectories; dedicated research subdomain | Extremely long homepage; repeated "largest enterprise" self-claims; several admin subdomains leak into footer |
| Fortinet (F) | fortinet.com | Hero "AI-Enabled OT Security / Give AI Room to Run. Not Free Rein" → quantified customer stories (2 case cards) → "Largest Organizations trust" logo wall → events → news | /br /cn /de /fr /it /jp… language dirs; separate community/docs/training subdomains | Cyber Glossary as interactive encyclopedia | Case stories with hard numbers (IHG ~60% IT efficiency; 2,500+ restaurants) | `/resources/cyberglossary/<term>` programmatic SEO pages | UTM/Eloqua campaign parameters pollute public links; dated visual language |
| CyberArk → "Idira" by Palo Alto (F) | paloaltonetworks.com/idira | Hero "One platform to Secure Every Identity — Identity is the control plane for the AI enterprise" → "See Idira in Action" demo block → FAQ directly on product page | Single-product IA under parent brand; full hreflang set preserved on /idira path | "See it in action" product demo section | Analyst claims in H1 ("8x a PAM Leader, 8x furthest in vision") | Same page available at `/idira.md` (markdown variant) | Analyst-speak ("furthest in vision") is opaque to non-analysts; brand transition confuses legacy customers |
| SentinelOne (K) | sentinelone.com | Hero "The Autonomous Cybersecurity Platform" → animated console/product visual → capability grid | Platform/solutions split nav; docs portal | Purple AI assistant demos | Global-500 logo walls; named customers | Clean slugs; gated demo | Vercel bot-checkpoint blocks non-browser clients (accessibility/crawler hostile); dense jargon |
| Sophos (K) | sophos.com/en-us | Product-family grid hero ("Cybersecurity evolved") → product tiles (endpoint, firewall, email) → free trial CTAs | Dropdown mega-nav by product family; separate product microsites | Free tool/trial CTAs per product | Product breadth + long history | Country+language paths | Sub-brand fragmentation; mixed visual systems |
| Trend Micro (F) | trendmicro.com | Hero "Advancing AI-Native Security with Anthropic" → TrendAI product unveiling → Spark event → "Where security meets what's next" | Dual-brand transition (trendmicro.com ↔ trendaisecurity.com); canonical to `/en_us/business.html` | Partnership announcement as hero story | "62 global offices" stat; big-partner (Anthropic) announcement | Legacy `.html` pages, `en_us` underscore locales | Worst-in-class URL hygiene (underscores + .html suffixes); brand transition splits identity |
| Check Point (F) | checkpoint.com | Hero "Helping You Secure AI Where You Use It. Everywhere." → "Protecting Customers Around the Globe" → "Setting New Industry Standards" → insights → "Test Drive Check Point Today" | hreflang /es/ /fr/ /de/ /it/ /pt/ /jp/ /kr/ /tw/ + .com.cn; product-brand nav (Quantum/Harmony silos) | "Test Drive" interactive demo CTA | research.checkpoint.com; gated Gartner/Forrester report subdomain (engage.) | Language subdirectories; research subdomain | Analyst reports locked behind lead-gen forms; product-silo nav hard to map to problems |
| Recorded Future (K) | recordedfuture.com | Intelligence-first hero → Intelligence Cloud modules → Insikt Group research feed → demo | Product-module nav; research hub | Live intelligence feed demos | Government/think-tank citations; daily research cadence | Clean slugs; JS-heavy | Cloudflare "Just a moment" challenge blocks crawlers (site serves `noindex,nofollow` to bots) |
| Snyk (F) | snyk.io | Hero "Build with AI. Secure with Snyk." (two-beat promise) → "Three problems defining AI security" → product grid | Product + developer docs split; language dirs /de/ /es/ /fr/ /jp/ /pt-BR/ (verified fully translated FR page) | security.snyk.io vulnerability DB (public good) | Public vuln database, labs.snyk.io research, learn.snyk.io academy, trust.snyk.io | Locale subdirs; signup-first product funnel | Developer-jargon heavy; homepage copy visibly carved by A/B tests |
| Tenable (F) | tenable.com | Hero "Tenable One — Unify visibility / Unify insight / Unify action" (3-beat cadence) → "Close your exposure now" → Hexa AI → analyst recognition strip | hreflang on language subdomains (ar. de. es-la. fr. it. jp. kr. pt-br.) + .cn | 3-beat cadence subheads | "Recognized as a leader… by industry analysts" + compliance subdomain | Language subdomains (fragments authority) | Subdomain-per-locale splits SEO equity; exposure-management jargon |
| Rapid7 (F) | rapid7.com | Hero "The Preemptive MDR Leader that Outpaces Attackers — Open platform. AI-powered. Human-led." → platform → services → demo CTA | /de/ /ja/ locales; docs/community/academy subdomains | "AI-powered. Human-led." narrative strip | Threat-research blog category; academy; community | Clean product tree; blog taxonomy | MDR-first positioning buries the platform; "Outpace attackers" claim unquantified |
| Qualys (F) | qualys.com | Hero "Unified Cybersecurity and Risk Management Platform" → TruRisk model → scanless detection → "Meet Agent Val" (AI persona) → 25-year anniversary → Forbes/Fortune-100 trust claim | Platform + product grid nav; many regional app subdomains | AI agent persona ("Agent Val") intro | 25-years; "majority of the Forbes Global 100 and Fortune 100 trust…"; FedRAMP High ATO | Flat-ish product pages; heavy blog | Homepage doubles as a live news ticker (CVE briefing banner) — noisy; bloated inline CSS in HTML |
| Mandiant / Google Cloud (F) | cloud.google.com/security/mandiant | Hero "Mandiant Cybersecurity Consulting — Elevate your cyber defense" → "Tackle breaches confidently… world-renowned experts" → talk-to-sales | Submerged inside Google Cloud mega-IA; docs, blog, careers subdomains | 2 MB homepage; hundreds of nav links | "World-renowned experts", frontline-incident lineage, Google backing | Canonical + `max-image-preview:large`; part of Google Cloud tree | Brand subsumed by parent IA; page weight (2 MB) harms mobile |
| Okta (F) | okta.com | Hero "No one can secure the agentic future alone" (identity platform framing for employees/customers/AI) | hreflang /en-gb/ /fr-fr/ /de-de/ /ja-jp/…; dual Okta+Auth0 brand nav | Dual-platform audience split (Okta enterprise / Auth0 developers) | Status pages, developer communities, IR | Locale subdirectories | Dual-brand nav duplicates everything; abstract hero copy ("No one can secure the agentic future alone") |
| Wiz (F) | wiz.io | Hero "Protect Everything You Build and Run" + security-graph paragraph → G2 review widget ("941 Reviews") → "Wiz secures the AI frontier — most frontier AI labs rely on Wiz" → customer-story pages → "Driving Outcomes" | Clean platform nav; locales /de-de /es-es /fr-fr /it-it /ja-jp /ko-kr /pt-br; docs.wiz.io | Shadow-root UI components; Framer-motion micro-interactions | Review-platform ratings + named customers (/customers/aon, bridgewater, fox…) + niche frontier-lab claim | Sitemap index split: `sitemap-1.xml`, `sitemap-1-extend.xml`, **`sitemap-cve-1.xml`** (programmatic CVE pages) | Superlative stacking ("#1", "Everything"); review widget crowds the hero; acquisition-era uncertainty messaging |

### Category 2 — MSSP / offensive-security firms

| Name | URL | HA | NAV | INT | TRUST | SEO/URL | W |
|---|---|---|---|---|---|---|---|
| NCC Group (K) | nccgroup.com | Practice-led hero (assurance & pentest, incident response, managed services) → sectors → certifications | Practice mega-nav; office grid | Service-methodology pages | CREST/CHECK certifications; global office footprint | Practice subfolders | Corporate/legacy design; dense text; Azure-WAF challenge blocks crawlers |
| Bishop Fox (F) | bishopfox.com | H1 "Attack to Protect" → "SECURITY IS IN OUR DNA" → Offensive Security Services grid → "Trusted by Industry Leaders" logo wall → Labs R&D → "Are you ready?" CTA | `/services/<service>` flat service tree; /tools; /resources | Open-source tools page; research blog (AI-agent infra testing) | Logo wall + published research + GitHub org + Discord | Clean flat service slugs | Logo wall without quantified outcomes; tagline ("Attack to Protect") says nothing concrete |
| Trail of Bits (F) | trailofbits.com | H1 "Security Research, Audits, and Tools" → **public audit-publication table (Domain — Date — Client — Effort)** → explore-the-work drawer | Minimal top nav + "Explore the work" drawer | Publications table with effort estimates; searchable | **Evidence-based: complete list of engagements with client/date/effort**; open-source arsenal (Slither); Empire Hacking Slack | Minimal IA; blog subdomain | Engineer-first aesthetics, sparse navigation; hard for non-technical buyers |
| Offensive Security (K) | offsec.com | Training-first hero ("We create cybersecurity leaders") → course catalog → subscription plans | Course catalog nav; Learn subscriptions | Hands-on lab previews | OSCP as industry-standard credential; alumni stats | Course subfolders | Sucuri firewall blocks bots; aggressive upsell banners |
| Cobalt (F) | cobalt.io | H1 "Continuous Offensive Security Testing" → "Build the offensive security program your risk profile demands" → "AI-powered offensive security testing grounded in human expertise" → PTaaS→continuous story → "Trusted by security leaders" → latest → kicker "Someone will uncover your vulnerabilities. It should be you." | /services + /customers/<name> case tree; /demo-center; /learning-center | Demo-center page | Named case studies (Aircall, Algolia, Mulesoft…); Omdia ROI reports | Flat clean slugs; customer-story subpath | Case studies often qualitative-only; education content dominates conversion path |
| HackerOne (F) | hackerone.com | H1 "Not every vulnerability matters. Fix the ones that do." → CTEM framing → "We protect the world's top innovators" → what's new → **"Numbers that speak for themselves"** → "Real-world impact, backed by CISOs" → final CTA | Main nav + account menu; public leaderboard | **Public hacker leaderboard** (live community proof) | Community-scale numbers; CISO quote wall; customer stories (Shopify, Snap) | /customer-stories/<slug>; /resources | Trust model depends on community scale Harch does not have; dated page build |
| Bugcrowd (F) | bugcrowd.com | H1 "Get the bad news while it's still good" → value → solutions → "What security teams think about Bugcrowd" (peer quotes) → hacker-community story | WordPress (wp-json visible); researcher/tracker dual login | Leaderboard; researcher docs portal | Peer-review quotes; researcher community; leaderboards | WordPress slugs + REST clutter | Meta title self-claims "#1 platform" (unverifiable); WordPress performance overhead |
| Synack (K) | synack.com | SaaS-pentest hero ("smartest hackers + platform") → mission story → compliance/federal proof | Product nav; gated content | Platform demo videos | Federal/DoD customers; compliance posture | Clean slugs | Almost everything gated; Cloudflare bot wall serves noindex to crawlers |
| Intigriti (F) | intigriti.com | H1 "Global crowdsourced security provider trusted by the world's leading organizations" → "Why Intigriti? Security that works the way you do" → hybrid always-on + on-demand | Trust subdomain; KB on Intercom; public researcher profiles | **Public researcher profiles + leaderboard; manifesto page; swag store** | trust.intigriti.com; manifesto; ambassador program; researcher community | `/index` canonical quirk; mostly EN-only content | Above-the-fold is one long sentence (poor scannability); FR not served |
| Praetorian (F) | praetorian.com | H1 "Find the breach point before the compromise finds you" → "An AI Offensive Security Engine" → **provocative cadence: "You'd Never Run an EDR 2 Weeks out of the Year"** → "Stop the Bleeding / Build Immunity" → platform → testimonials → research feed | /category/<topic> research taxonomy; /challenges | Branded research blog (own domain); CTF challenges | Research feed with CVE write-ups; GitHub org; customer-success stories | `/category/cve/` programmatic research pages; `/customer-success…/<client>` slugs | Metaphor soup (military + medical); dense homepage; S3 widget dependencies |
| TrustedSec (F) | trustedsec.com | H1 "Your security partner for good" → Solutions/Services/About rails → AI-consulting block → news (joined OpenAI Daybreak network) → blog/tools/newsletter | Simple flat nav; merch subdomain | humans.txt (engineering culture signal) | **CREST certification announcement; team-bios page; humans.txt; tools** | Flat clean slugs; RSS feed | Dated visual design; flat service list without outcome framing |
| SANS (F) | sans.org | H1 "World-Class, Expert-Led Cybersecurity Training. Purpose-Built for the AI Era." → featured courses → practice-area catalog | Dual IA: training / degrees (sans.edu) / research (isc.sans.edu) | Internet Storm Center as live public threat data | "Most trusted resource" + 60+ courses; GIAC certification ecosystem | Clean root domain; subdomain separation | Overwhelming catalog density; heavy promo overlays |

### Category 3 — AI-native

| Name | URL | HA | NAV | INT | TRUST | SEO/URL | W |
|---|---|---|---|---|---|---|---|
| Anthropic (F) | anthropic.com | H1 "AI research and products that put safety at the frontier" → model/product news cards | Ultra-minimal nav (Research / News / Claude / Platform) | **Custom brand typefaces (AnthropicSans + AnthropicMono)** | Public-benefit-corporation status; safety-first research; radical restraint | Minimal site; separate claude.ai product domain | Minimalism starves non-technical buyers of context; product discovery split across domains |
| OpenAI (F) | openai.com | News/product feed hero ("Our latest announcements") → research → products | Locale set ~50 language dirs (/es-ES/, /fr-CA/, /am-ET/…) | deploymentsafety.openai.com dedicated safety subsite | Research archive; enterprise product tiers (chatgpt.com/business/…) | Massive hreflang coverage; index,follow | Product names (codex, dots) unexplained; IA split across chatgpt.com / openai.com / developers |
| Cohere (F) | cohere.com | H1 "Your AI. Your rules." → North platform paragraph → Platforms/Models product grid → demo CTA | Product grid nav; docs subdomain; **trustcenter.cohere.com** | Trust center as first-class subdomain | **Trust center: SOC 2, ISO 27001, GDPR, penetration-test summary** (verified counts in page) | Clean slugs; trust subdomain | Platform names (North, Compass) opaque to newcomers |
| Scale AI (F) | scale.com | H1 "The world's most important decisions need reliable AI systems. Reliable AI has no shortcuts." → work-across-labs/government/enterprise → "Our legacy, your success" demo CTA | Minimal top nav; labs.scale.com research subdomain | **Public leaderboards (labs.scale.com/leaderboard)** — community benchmarking | "AI labs, governments, Fortune 500" audience framing; open brand portal (brand.scale.com) | Minimal slugs | Demo-only conversion (no self-serve); thin on-site product detail |

### Category 4 — Cloud & infrastructure

| Name | URL | HA | NAV | INT | TRUST | SEO/URL | W |
|---|---|---|---|---|---|---|---|
| Vercel (F) | vercel.com | Title "Agentic Infrastructure — the autonomous stack for every app and agent" → hero copy chain ("For coding agents… to ship apps and agents") → named customer (Notion) → "Built by you, or your agents" stack grid | Developer-docs-first; ecosystem sites (v0.app, skills.sh, eve.dev) | **`llms.txt` + per-page `.md` variants + `Accept: text/markdown` negotiation** | "Trusted by Meta, OpenAI, Ramp" (in llms.txt); security.vercel.com disclosure | robots.txt with explicit noindex-vs-disallow commentary; OG-image API routes | Deep developer jargon ("Paste to your agent") assumes identity |
| Stripe (F) | stripe.com | H1 "Financial infrastructure to grow your revenue." → "Flexible solutions for every business model" → product grid | docs.stripe.com as canonical knowledge base; status; press; marketplace | Locale matrix by country+language (/en-hk, /de-be, /de-li…) | docs-first growth; 50+ locales | Country-language combinatorics explode the URL space |
| Cloudflare (F) | cloudflare.com | H1 "Everything we learned from powering 20% of the Internet—yours by default" → "One platform for your apps, agents, and workforce" → **"Region: Earth" globe section** → why-choose → build-without-boundaries | Full hreflang set + x-default; developers.cloudflare.com as separate universe | **WebGL globe ("Region: Earth")** | Quantified network stat (20% of the Internet); radar.cloudflare.com public data; disclosure page; trademark page | Language subdirectories; radar public-data SEO | Enormous product catalog → nav overload; legal pages read cold |
| AWS (F) | aws.amazon.com | H1 "Get the greatest choice of cloud and AI capabilities" → what's-new → agentic-engineering story → 20-years innovation → **6 quantified named-customer stories in sequence** → industries → infrastructure → in-page "Did you find what you were looking for today?" feedback module | 15+ language dirs (/de/ /fr/ /es/…); builder.aws.com community | In-page relevance feedback widget | Quantified outcomes per named customer (5,000 daily flights; 175 years of data) | Language subdirs; community subdomain | Tracking params (nc1=f_dr) pollute URLs; mega-IA overwhelms newcomers |
| Palantir (F) | palantir.com | JS-rendered minimal hero ("We build software that empowers organizations to effectively integrate their data, decisions, and operations") | Nearly empty crawlable nav (careers/blog only) | Extreme minimalism | Minimal copy; product as proof | **No H1/H2 in served HTML** — crawler-hostile | Crawl-hostile (empty headings); gated demo; near-zero SEO surface |
| Databricks (F) | databricks.com | H1 "One database for AI, apps and agents — Lakebase…" → "Build and run apps, agents and AI on your data" product grid → "How innovators win" (customers + awards) → **homepage FAQ section** | /br /de /es /fr /it /jp /kr locales; learn subdomain | FAQ block directly on homepage with internal links | Named customers + awards strip; Apache lineage; certification program | Homepage FAQ with internal links (tracked: `itm_data=homepage-faq-prefooter`) | Acquisition sprawl (Neon) complicates story; category jargon |
| Supabase (F) | supabase.com | H1 "Build in a weekend, Scale to millions" → product feature grid (Postgres/Auth/Storage/Realtime/Vector) → "Open source from day one… built in the open" → templates | GitHub-first; docs subdomain; status page | **`llms.txt` + `llms-full.txt` + `/index.md` homepage markdown variant** | Open-source transparency; **embedded authentic developer tweets**; status page | Markdown variants for AI agents; library of examples | Developer-only targeting (no enterprise trust center); long text-wall footer |

### Category 5 — Design-led product companies

| Name | URL | HA | NAV | INT | TRUST | SEO/URL | W |
|---|---|---|---|---|---|---|---|
| Apple (F) | apple.com | **Product-tile grid homepage** (each tile a full visual story: iPhone, MacBook, entertainment, seasonal event) → global footer as IA hub | Country-locale paths (/befr/, /benl/, /cn/); enormous footer index | Tile-grid composition (alternating full/half/third tiles) | Product beauty as self-evident proof; no claims needed | Country paths; footer as sitemap | Seasonal commerce tiles (Black Friday) dilute product clarity; JS dependency |
| NVIDIA (F) | nvidia.com/en-us/ | Video/JS hero (no crawlable H1/H2) → product lanes → blog feed | hreflang ~30 locales incl. **regional groupings (en-me covers MENA incl. Tunisia)**; legacy NOODP/NOYDIR robots meta | Research-blog-driven authority (blogs.nvidia.com deep posts) | "World leader in AI computing" + engineering blog depth | Locale dirs w/ regional groupings | Crawler-unfriendly (empty headings, "enable-javascript" fallback); locale mapping quirks |
| Tesla (K) | tesla.com | Full-screen model imagery; page-per-model; order-online CTAs | Ultra-minimal top nav | Cinematic full-bleed hero imagery | Product as proof | Page-per-model slugs | Near-zero crawlable text; geo-blocked bots (365-byte response) |
| Linear (F) | linear.app | H1 "The system for product development — for teams and agents" (word-by-word reveal) → "A new species of product tool" → feature sections (intake, integrations) → changelog block | Minimal nav; status subdomain; changelog in flow | **InterVariable font**; changelog as first-class content ("What's new") | Changelog cadence + status page as trust | Minimal SEO surface; method/brand page | Abstract hero (no product screenshots above fold); tiny crawlable surface |
| Anduril (F) | anduril.com | Cinematic product-led homepage: **product titles as sequence (Arsenal-2, Steelfin, Barracuda, Lattice Mesh, Roadrunner, Fury, Menace-X, Dive-XL, ArsenalOS)** → newsroom → "Rebooting the Arsenal" manifesto rail | JS-app nav; newsroom | Cinematic full-bleed product tiles; product codenames as brand | **Single flagship proof: "Anduril, U.S. Navy Invest $6.6 Billion…"** | Minimal crawlable slugs | Content locked in JS payloads (headings invisible to plain HTML); defense-only framing |
| SpaceX (K) | spacex.com | Video hero → mission narrative → launch updates | Minimal nav | Video-hero storytelling | Mission cadence as proof | Minimal metadata | Cloudflare geo-block serves `noindex` — worst-in-class crawl posture |

**Cross-category observations (headline).**

- **Everyone converged on the same homepage skeleton:** outcome-promise hero → platform/capability grid → proof → research/news → final CTA. Differentiation is almost entirely in *what counts as proof* (logos vs. numbers vs. named cases vs. research vs. evidence).
- **Bilingualism is table stakes at the top:** ~38 of 46 sites implement locale directories or hreflang; the *dominant* implementation is `/{lang}/` subdirectories + `hreflang` + `x-default` (Cloudflare, Okta, Check Point, Snyk, Wiz, Databricks, AWS, OpenAI).
- **Docs/research subdomains are universal trust anchors** (docs., community., trust., research., labs., status.).
- **The most future-facing sites (Vercel, Palo Alto, Supabase) publish `llms.txt` and `.md` variants for AI-agent consumption** — an emerging pattern essentially absent from cybersecurity vendors.

---

## 3. Synthesis — 14 proven functional patterns to adopt

Each pattern below is implementation-ready, mapped to Harch's constraints (evidence-first honesty, bilingual EN/FR, Inter + Space Mono, emerald-500 CTA, sky-500 accents, 16/8/4 grids, no generic hacker aesthetic).

1. **Two-beat hero formula.** The strongest heroes across all categories compress to: (a) 3–7-word outcome promise, (b) one clarifying sentence, (c) single primary CTA + one outline secondary. References: Snyk ("Build with AI. Secure with Snyk."), Stripe ("Financial infrastructure to grow your revenue."), Supabase ("Build in a weekend, scale to millions"), Bugcrowd ("Get the bad news while it's still good"). Harch implementation: H1 states the *outcome customers buy* (verifiable security work product, human-validated), sub-sentence states the mechanism (AI workforce + human validation gates + evidence chain), emerald-500 primary CTA ("Request a walkthrough" — honest, non-commercial), outline secondary ("See the methodology").

2. **Three-beat cadence subheads.** Tenable's "Unify visibility / Unify insight / Unify action" and Anduril's product-title rails show the 3-element rhythm aids scanning and maps perfectly onto Harch's 2/4/8-element composition rule. Use for capability triads: "Draft / Validate / Verify", "Agents / Gates / Evidence".

3. **Interactive pipeline demonstration as the hero's successor section.** Cloudflare's "Region: Earth" globe, Wiz's security-graph section, and the Tesla-style three-stage button+screen switcher (already mandated in Harch's brand system) all prove that one interactive diagram outperforms any logo wall for a platform-led story. Harch implementation: three stage buttons ("Mission created → AI agents draft → Human validates") switching a large screen showing the actual mission state machine from Platform R1, with Space Mono status labels and sky-500 state accents. Static fallback markup for crawlers (learned from NVIDIA/Palantir's crawler-hostility anti-pattern).

4. **"How it works" methodology section with named steps.** Bishop Fox's service-methodology pages and Praetorian's "Stop the Bleeding / Build Immunity" progression show that buyers in security expect a *method*, not adjectives. Harch already owns a real state machine — publish the mission workflow as a numbered methodology section (state names, transitions, who owns each gate). This is honest (it exists) and differentiating (nobody publishes their actual workflow semantics).

5. **Evidence instead of logos (young-company trust block).** Where incumbents place logo walls, Harch places *internally-true numbers*: the count of automated tests passing (22), the number of engineering documents and ADRs (10 + 6), the count of evidence records with hash verification in the demo fixture, the count of human validation gates. Model: HackerOne's "Numbers that speak for themselves" — but with Harch's numbers being verifiable engineering facts, not market claims.

6. **Trust center as a first-class section.** Cohere's trustcenter.cohere.com, Zscaler's trust.zscaler.com, Fortinet's trust.fortinet.com, Intigriti's trust.intigriti.com converge on the same pattern: one addressable place holding security posture, compliance *roadmap*, and disclosure. Harch implementation: `/trust` (and `/fr/trust`) with the three honesty labels — "Implemented" (RBAC, tenant isolation, scrypt sessions, audit trails, hash verification), "In development" (production model activation awaiting contractual clearance), "Long-term objective" (certifications/PASSI — never claimed as current).

7. **Research/engineering hub separated from marketing.** Unit42 (Palo Alto), threatlabz (Zscaler), research.checkpoint.com, labs.snyk.io, Trail of Bits research, blogs.nvidia.com: all separate credibility content from product pages. Harch implementation: an "Engineering notes" section seeded with distilled versions of the 10 engineering docs + 6 ADRs (what was decided and why — including the Model Gateway budget/policy design). This converts existing internal assets into public authority without inventing anything.

8. **llms.txt + markdown variants for AI agents.** Vercel publishes llms.txt ("Add `.md` to the URL… or request with `Accept: text/markdown`"), Palo Alto serves `index.md`/`idira.md`, Supabase serves `/index.md` and `llms-full.txt`. No cybersecurity vendor in this benchmark does it. Harch — whose story is literally "an AI workforce reads, drafts, and validates" — can be the first security site designed to be *read by agents as well as humans*. Fits the 200-page SEO ambition: one canonical markdown rendering per page.

9. **hreflang + locale subdirectories (the Cloudflare/Okta model).** The dominant bilingual implementation: `/fr/...` paths, canonical per page, reciprocal `hreflang="en"`/`hreflang="fr"` + `x-default`. Verified French-localized example: snyk.io/fr/ with fully translated title tag. Avoid Palo Alto's ccTLD split and Tenable's language-subdomain split (both fragment authority) — one domain, `/fr/` subdirectory, French from day one (Harch requirement).

10. **Programmatic-SEO content spine, honestly scoped.** Wiz's dedicated `sitemap-cve-1.xml`, Fortinet's `/resources/cyberglossary/<term>`, Praetorian's `/category/cve/`, Snyk's vulnerability database all demonstrate compounding programmatic SEO. Harch equivalent (honest, existing-asset-based): a glossary of the *platform's own* concepts (mission, engagement, evidence record, validation gate, Model Gateway, policy evaluation, budget) — each term explained exactly as implemented in Platform R1, marked "Implemented". Grows toward the 200-page ambition without fabrication.

11. **FAQ blocks directly on key pages.** CyberArk/Idira places a FAQ on the product page; Databricks places an FAQ on the homepage (with internal links per answer). Harch: FAQ on /capabilities, /technology, /company answering the honest questions ("Is production AI active?" → "Not yet; the GLM connector is disabled pending contractual clearance; missions run on a mock inference provider"). Pair with FAQPage structured data.

12. **Changelog/roadmap as navigation-level content.** Linear's changelog ("What's new") in nav, Supabase's status page, Wiz's status subdomain: cadence itself is the trust. Harch: a public "Platform status" page (roadmap entries with the three honesty labels) + a changelog fed by real engineering milestones (tests added, docs added). Never fake dates.

13. **Footer as the IA hub.** Apple's footer is effectively the site's sitemap; every benchmarked site mirrors the full tree in the footer. Harch: footer with all sections, language switcher (EN/FR), legal, and the honesty-policy line ("We only label capabilities Implemented / In development / Long-term objective").

14. **People/team page as founder-led trust.** TrustedSec's "Our Team" and Intigriti's manifesto show that for young firms, *named humans with real bios* outperform anonymous polish. Harch: /company with the founder's story (Morocco roots, international ambition) — stated as origin, not as market limitation, per the fixed context. Add `humans.txt` (observed on TrustedSec) — an engineering-culture signal that costs nothing.

---

## 4. Anti-patterns to avoid (with demonstrating sites)

1. **Crawler-hostile hero markup.** Palantir (no H1/H2 in served HTML), NVIDIA (empty headings + "enable-javascript" fallback), Anduril (headings locked in JS payloads), Tesla/SpaceX/Recorded Future/Synack (bot walls serving near-empty or `noindex` responses). Harch: every page must render semantic H1/H2 and copy in initial HTML (Next.js SSR/SSG already provides this).

2. **Unverifiable superlatives stacked in meta/H1.** Bugcrowd ("#1 Crowdsourced Cybersecurity Platform"), Wiz ("Customers rate Wiz #1… 941 Reviews"), Trend Micro ("62 global offices"), Rapid7 ("The Preemptive MDR Leader"). Harch's honesty rule already forbids this; the benchmark confirms it *also* reads as noise.

3. **Homepage as a news ticker.** Qualys runs a live CVE briefing banner ("Java4Shell… find and fix the critical flaw now") above the product story; the homepage stops selling the platform. Harch: news lives in /engineering-notes or a research feed, never above capability content.

4. **Gated trust content.** Check Point locks analyst reports behind engage-subdomain lead forms; Fortinet wraps links in Eloqua/UTM chains (`lsci=`, `utm_`). Harch: nothing behind a form before the walkthrough request; no campaign parameters on public links.

5. **Locale fragmentation.** Palo Alto (≈20 ccTLDs) and Tenable (language subdomains) split crawl authority and multiply maintenance; Stripe's country+language matrix (de-li, de-be…) explodes the URL space. Harch: exactly two locales (`/`, `/fr/`), one domain, hreflang + x-default.

6. **Legacy URL hygiene.** Trend Micro's `en_us/business.html` (underscores + .html suffix) is the benchmark's worst URL; canonical points to it, entrenching the problem. Harch: lowercase hyphenated slugs, no extensions, no underscores, trailing-slash consistency.

7. **Overbranded product naming before meaning.** CrowdStrike's Falcon-everything, Cohere's North/Compass, OpenAI's codex/dots assume vocabulary buyers don't have. Harch: keep "Platform R1" plus descriptive capability names (Mission workflow, Evidence records, Model Gateway) that explain themselves.

8. **Mega-menus as a substitute for hierarchy.** AWS and Mandiant-inside-Google-Cloud bury a product inside hundreds of links; AWS pollutes URLs with tracking parameters (`nc1=f_dr`). Harch: max ~7 top-level destinations; max 2 levels deep; clean URLs.

9. **Logo walls without outcomes.** Bishop Fox's "Trusted by Industry Leaders" carries no quantified results; HackerOne's CISO-quote wall works only because of community scale Harch lacks. Harch: never fabricate either; use evidence-based alternatives (pattern 5).

10. **Bot-protection that blocks legitimate crawlers.** SentinelOne (Vercel checkpoint), Recorded Future/Synack/SpaceX (Cloudflare challenge), NCC Group (Azure WAF), OffSec (Sucuri). These sites actively serve `noindex` to non-browser agents — self-inflicted SEO damage. Harch: no interstitials, no JS challenges for crawlers.

11. **Dual/duplicated brand architectures.** Okta+Auth0 duplicate every journey; Trend Micro ↔ trendaisecurity.com splits identity mid-transition; CyberArk → Idira shows brand-transition confusion risk. Harch: one name, one domain, subsidiaries only as footnote-level attribution to HarchCorp.

12. **Quantified-case-study theater.** AWS runs *six* quantified customer stories in sequence on one page (Nissan, Bayer, United, TUI, Siemens…) — effective at their scale, but the format becomes wallpaper. For Harch pre-customers, the honest analog is *demo-fixture walkthroughs with hash-verifiable evidence records*, clearly labeled as demonstrations — never presented as customer outcomes.

---

## 5. Ten innovation opportunities for Harch

Things nobody in the benchmark does well — openings for a development-stage, evidence-first, AI-workforce company:

1. **Product-honesty labels as first-class UI.** No benchmarked site publishes a per-capability status ("Implemented / In development / Long-term objective"). Cohere's trust center is the closest cousin (compliance per framework), but no one extends honesty to *product capability pages*. Harch can own "the security company that tells you exactly what exists today" — a label component (sky-500, Space Mono, badge with accent dot) applied to every capability claim site-wide. This converts the central commercial constraint (development stage) into the central brand asset.

2. **A live "evidence ledger" as the hero proof.** CrowdStrike sells outcomes with press releases; Wiz with review widgets; Harch can show a *demo mission's evidence chain*: each evidence record with its hash, each finding shown as **Draft → human validator decision → finalized report** — all visually rendered from the real domain model (missions, tasks, findings, validation gates). Nobody in the benchmark visualizes the actual chain of custody. This is the "evidence-based security narrative" made tangible.

3. **Human-validation-gate storytelling.** Rapid7's "AI-powered. Human-led." is words; Qualys's "Meet Agent Val" is a persona; nobody *shows* the gate. Harch's platform has real validation gates where findings stay drafts until a human decides — render this as an interactive moment in the hero diagram (pattern 3): AI output slides into a "Validation gate" and visibly does not pass until a human action. The anti-hallucination story told structurally, not adjectivally.

4. **Model Gateway transparency page.** Cohere's "Your AI. Your rules." gestures at control; no site publishes gateway mechanics. Harch's Model Gateway actually implements provider registry, policy evaluation, budgets, usage accounting — publish an explainer page (with the GLM connector honestly marked "disabled pending contractual clearance"). Trust-through-transparency about AI governance is a wide-open lane, and it is exactly what Platform R1 already contains.

5. **Publish the engineering record.** Trail of Bits's audit-publication table (client/date/effort) proves radical transparency wins research credibility; Vercel's llms.txt proves docs-as-marketing for the agentic era. Harch uniquely has 10 engineering documents + 6 ADRs + a 22-test suite from day one — an "Open engineering record" section (ADR summaries, test inventory) is unprecedented among security companies and perfectly honest by construction.

6. **Bilingual-from-day-one done properly.** Only the giants (Snyk, Wiz, Okta, Cloudflare) implement `/fr/` with real translated content; no development-stage security company in the benchmark ships EN+FR at launch. With Morocco as origin and francophone markets natural first ground, hreflang-complete French from day one is both a correctness signal and a market signal.

7. **AI-workforce narrative grounded in governance, not magic.** The market's agentic claims (CrowdStrike "agentic security workforce", Wiz "frontier AI labs rely on us") are assertion-based. Harch can tell the AI-workforce story through its actual control points: permissions enforced by infrastructure (never prompts), models as drafting workforce, humans as validation authority, budgets as policy objects, operations that pause safely rather than silently failover. A "How our AI workforce is governed" page — nobody has one.

8. **A site designed to be read by agents (llms.txt + .md).** Vercel, Supabase and Palo Alto do it; no security vendor does. For Harch it is thematically perfect: the company that runs an AI workforce should have a site an AI workforce can read — canonical markdown variants, an llms.txt index, robots.txt with the Vercel-style explicit commentary discipline. Low cost, high differentiation, compounding SEO surface.

9. **Methodology as the anchor section (the state machine published).** Bishop Fox and Praetorian sell services; CrowdStrike sells platform; nobody publishes the actual workflow semantics. Harch's mission state machine with full state transitions is a genuine artifact — an interactive state-machine diagram (hover a state → see permitted transitions, in Space Mono) doubles as technical documentation and as the cinematic centerpiece. Satisfies both the "interactive diagram" ambition and the honesty constraint.

10. **Space-grid visual discipline as identity.** The benchmark's typography lessons: CrowdStrike's custom SharpSans, Anthropic's AnthropicSans/AnthropicMono, Linear's InterVariable — the strongest sites own one type system with monospace for data. Harch's fixed Inter + Space Mono system with 16/8/4 grids, 4/8px multiples, balanced 2/4/8-element compositions and "70% zoom feeling" spacing is *already more disciplined* than most incumbents' ad-hoc layouts. Execution itself — mathematically consistent spacing — becomes the differentiator, not decoration.

---

## 6. How ambitious young companies establish trust without fake social proof

Concrete techniques observed in the benchmark, mapped to Harch:

1. **Radical transparency of the work record.** Trail of Bits lists every audit (client, date, effort) on its homepage — the work itself is the proof. Harch equivalent: the public engineering record (docs, ADRs, tests) and the demo evidence ledger. *(F)*
2. **Trust centers with verifiable artifacts, not claims.** Cohere's trust center enumerates SOC 2, ISO 27001, GDPR, and a penetration-test summary. Harch's pre-certification analog: `/trust` documenting implemented controls (scrypt sessions, RBAC, tenant isolation, audit trails, hash verification) with "Long-term objective" labels for certifications. *(F)*
3. **Research cadence and named CVEs/write-ups.** Praetorian's CVE feed, Bishop Fox's AI-agent-infrastructure research, Trail of Bits's tools (Slither). For Harch: engineering notes and methodology artifacts before commercial claims. *(F)*
4. **Public instruments that serve the community.** Scale AI's public leaderboards (labs.scale.com/leaderboard), SANS's Internet Storm Center, Snyk's vulnerability database, Cloudflare's radar. A young company earns authority by *giving away* a useful artifact. Harch's candidate: the published glossary + open ADR record; later, methodology templates. *(F)*
5. **Named humans, real biographies, manifesto.** TrustedSec's team page, Intigriti's manifesto, Cohere's shop/humans touches. For a founder-led company: founder story as origin (Morocco, HarchCorp, international ambition) with zero fabricated client history. *(F)*
6. **Earned review platforms rather than claimed logos.** Wiz's G2 widget ("941 reviews") is verifiable third-party data; Bugcrowd's peer-review quotes likewise. Harch cannot use these yet — the honest sequence is: build public artifacts first, seek verifiable reviews only when there are real engagements. *(F)*
7. **One flagship, checkable proof.** Anduril's homepage leads with a single hard fact ("U.S. Navy invests $6.6B"). When Harch lands its first verifiable milestone (contract, qualification, partnership), lead with exactly one — not a wall. *(F)*
8. **Changelog + status discipline.** Linear's changelog, Supabase/Stripe status pages: shipping cadence is credibility. Harch: real changelog entries tied to actual engineering milestones (tests added, docs published). *(F)*
9. **Separate company narrative from product claims.** Anthropic's public-benefit-corporation framing and safety-first research build trust *around*, not instead of, the product. Harch's analog: the honesty policy itself, stated as policy ("we label every capability — Implemented, In development, or Long-term objective"). *(F)*
10. **Demonstrate rather than assert.** Check Point's "Test Drive", CrowdStrike's try-falcon, Snyk's signup funnel: interactive proof beats claims. Harch: an ungated guided walkthrough of the mission workflow on the mock provider — the strongest honest demonstration available to a development-stage company. *(F)*

---

## 7. Confidence register

**Fetched and parsed (high confidence), 38 sites:** CrowdStrike, Palo Alto Networks (root + /idira + llms.txt), Zscaler, Fortinet, CyberArk→Idira, Trend Micro, Check Point, Snyk (root + /fr/), Tenable, Rapid7, Qualys, Mandiant, Okta, Wiz (root + sitemap.xml), Bishop Fox, Trail of Bits (root + R&D page), Cobalt, HackerOne, Bugcrowd, Intigriti, Praetorian, TrustedSec, SANS, Anthropic (root + news page), OpenAI, Cohere (root + trust center), Scale AI, Vercel (root + robots.txt + llms.txt), Stripe, Cloudflare, AWS, Palantir, Databricks, Supabase (root + llms.txt), Apple, NVIDIA, Linear, Anduril.

**Knowledge-based (bot-walled; medium-to-low confidence), 8 sites:** SentinelOne (Vercel security checkpoint), Sophos (connection refused), Recorded Future (Cloudflare challenge), NCC Group (Azure WAF JS challenge), Offensive Security (Sucuri block), Synack (Cloudflare challenge), Tesla (365-byte response), SpaceX (Cloudflare geo-block). Descriptions for these rely on prior knowledge and are marked (K) in the table; treat their visual/interaction details as directional.

**Additional resources directly consulted:** paloaltonetworks.com/llms.txt, vercel.com/llms.txt, supabase.com/llms.txt, wiz.io/sitemap.xml (sitemap index incl. CVE sitemap), vercel.com/robots.txt, trustcenter.cohere.com, trailofbits.com/research-and-development/, snyk.io/fr/ (French localization check), anthropic.com/news (link/font analysis).

---

## 8. Sources consulted

**Category 1 — cybersecurity:**
- https://www.crowdstrike.com/en-us/
- https://www.paloaltonetworks.com/ (+ https://www.paloaltonetworks.com/llms.txt, https://www.paloaltonetworks.com/idira)
- https://www.zscaler.com/
- https://www.fortinet.com/
- https://www.cyberark.com/ (redirects to paloaltonetworks.com/idira)
- https://www.sentinelone.com/ (bot-blocked; knowledge)
- https://www.sophos.com/en-us (bot-blocked; knowledge)
- https://www.trendmicro.com/
- https://www.checkpoint.com/
- https://www.recordedfuture.com/ (bot-blocked; knowledge)
- https://snyk.io/ (+ https://snyk.io/fr/)
- https://www.tenable.com/
- https://www.rapid7.com/
- https://www.qualys.com/
- https://cloud.google.com/security/mandiant
- https://www.okta.com/
- https://www.wiz.io/ (+ https://www.wiz.io/sitemap.xml)

**Category 2 — offensive security / MSSP:**
- https://www.nccgroup.com/ (bot-blocked; knowledge)
- https://www.bishopfox.com/
- https://www.trailofbits.com/ (+ https://www.trailofbits.com/research-and-development/)
- https://www.offsec.com/ (bot-blocked; knowledge)
- https://www.cobalt.io/
- https://www.hackerone.com/
- https://www.bugcrowd.com/
- https://www.synack.com/ (bot-blocked; knowledge)
- https://www.intigriti.com/
- https://www.praetorian.com/
- https://www.trustedsec.com/
- https://www.sans.org/

**Category 3 — AI-native:**
- https://www.anthropic.com/ (+ https://www.anthropic.com/news)
- https://openai.com/
- https://cohere.com/ (+ https://trustcenter.cohere.com/)
- https://scale.com/

**Category 4 — cloud & infrastructure:**
- https://vercel.com/ (+ https://vercel.com/llms.txt, https://vercel.com/robots.txt)
- https://stripe.com/
- https://www.cloudflare.com/
- https://aws.amazon.com/
- https://www.palantir.com/
- https://www.databricks.com/
- https://supabase.com/ (+ https://supabase.com/llms.txt)

**Category 5 — design-led:**
- https://www.apple.com/
- https://www.nvidia.com/en-us/
- https://www.tesla.com/ (bot-blocked; knowledge)
- https://linear.app/
- https://www.anduril.com/
- https://www.spacex.com/ (bot-blocked; knowledge)

---

*End of document. Prepared as research input for the Harch Security website project; contains no application source-code changes. Functional-pattern borrowing only — no copyrighted copy, imagery, logos, or trade dress proposed for reuse.*
