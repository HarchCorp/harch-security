# 01 — Competitor and World-Class Benchmark Study

> Phase 0 deliverable for the "HARCH SECURITY — world-class digital experience" initiative.
> Company facts per `docs/00_FOUNDER_CONTEXT.md` (single source of truth). Open founder
> decisions are never answered here; they appear as `[PLACEHOLDER: …]`.
> **Scope rule:** functional design patterns only (IA, narrative, trust mechanics, i18n,
> SEO, interaction models). No copying of copy, imagery, logos, or trade dress.
> Observation date: **27 Nov 2026**. Live-web verification performed from this environment
> (curl, desktop UA, `Accept-Language: en`); WAF-blocked sites verified via a text-extraction
> reader proxy. Sandbox egress is in Hong Kong — geo-dependent behavior noted where observed.

---

## 1. Method

**Selection criteria — five evaluation dimensions.**

| # | Dimension | What is assessed |
|---|---|---|
| 1 | Narrative & IA | Homepage arc (hook → proof → action), H1/H2 rhetoric (two-beat, three-beat, thesis-sentence), top-level navigation model, depth, audience routing |
| 2 | Design language | Typography (custom vs system faces, mono accents), color strategy, motion level (video/Lottie/canvas signals), restraint vs decoration |
| 3 | Localization | Locales offered, URL strategy (subdir vs subdomain vs ccTLD vs geo-negotiation), hreflang completeness, translation depth |
| 4 | SEO / technical execution | Crawlability (H1/H2 in served HTML, bot-wall behavior), robots.txt discipline, sitemap architecture, URL hygiene, llms.txt/markdown variants, page weight |
| 5 | Interactivity | Signature interactive element, demo affordances, status/live modules, a11y signals (`prefers-reduced-motion`, skip links) |

**Evaluation approach.** Every URL was requested live on 27 Nov 2026. For each site:
(a) homepage HTML fetched and parsed for `<title>`, meta description, `lang`, H1/H2 sequence,
hreflang set, in-page locale links, font-family declarations; (b) technology signals counted
(`canvas`, `lottie`, `framer`, `video`, `prefers-reduced-motion`, `next`, `spline`);
(c) selected deep resources fetched (robots.txt, sitemap.xml, llms.txt, one French-locale page)
to ground localization and SEO claims; (d) bot-walled sites re-fetched through a reader proxy
(r.jina.ai) to obtain rendered text; (e) cross-checked against the internal 46-site fetch
study of Nov 2026 (`docs/research/01-competitive-benchmark.md`) — claims reused from it are
attributed as "prior internal fetch".

**Confidence grades per site:** (F) fetched-and-parsed directly; (R) fetched via reader proxy
after WAF block; (C) checkpoint-limited — only robots.txt/challenge behavior verifiable;
(prior) corroborated by internal Nov 2026 study only.

**Limitations.**
- Static HTML analysis: no rendered screenshots, Lighthouse runs, or scroll captures;
  motion judgments are signal-level (grep counts), visual "feel" is inferred from markup,
  fonts, and composition clues, not pixel inspection.
- One snapshot date; A/B tests and seasonal tiles (e.g. Apple's Black Friday event tile,
  observed live) may not represent steady state.
- 6 of 40 sites sit behind bot walls (SentinelOne, NCC Group, Orange Cyberdefense, Thales,
  ANSSI, Notion, Aesop — 7 counting Aesop); their visual detail is proxy-rendered or, for
  SentinelOne, limited to robots.txt evidence and the challenge itself, which is reported
  as a finding (crawler-hostility), never guessed around.
- Two suggested references could **not** be verified from this environment at all —
  **Aesop** (Cloudflare challenge) and **McKinsey** (connection refused/timeout, including
  via proxy) — and were substituted per the no-guessing rule: Bang & Olufsen and NASA.
- Trustwave 301-redirects to levelblue.com (verified live) — analyzed under its successor.
- Sandbox egress in Hong Kong affects geo-negotiated sites (Stripe served `/en-hk` from a
  `/en-us` request — noted as localization evidence, not treated as the US steady state).

---

## 2. Benchmark set — 40 verified sites

Per site: URL · positioning · narrative arc · nav model · design language · localization ·
signature interactive element · 2 strengths · 2 weaknesses · one imperative Harch takeaway.

### Group A — Enterprise cybersecurity vendors (14)

#### A1 · CrowdStrike — https://www.crowdstrike.com/en-us/ (F)
- **Pos:** AI-native platform vendor; outcome promise "We Stop Breaches".
- **Arc:** Hook "One unified platform to secure the agentic enterprise" → frontier-AI lab story → analyst recognition → tailored bundles → customer trust → solutions grid → demo/trial CTA.
- **Nav:** Global mega-nav (products/solutions/services/resources), language selector, subdomain ecosystem (community, support, marketplace).
- **Design:** Custom `crowdstrikeSharpSans` typeface (verified in CSS); red-on-white/dark corporate system; video-heavy (112 video tags) with moderate motion.
- **i18n:** `/en-us/` locale dirs; hreflang ar-SA, de-DE, en-GB/AU/US, es-ES/LA, fr-FR, it-IT, ja-JP, ko-KR, pt-BR, zh-TW + x-default (verified).
- **Interactive:** Adversaries/threat-research content hub (prior internal fetch).
- **+** Outcome-first promise in the title tag is the genre's clearest positioning. **+** Full hreflang + locale discipline at scale.
- **−** Falcon-brand naming sprawl (every product a "Falcon"). **−** 649 KB homepage HTML — weight discipline absent.
- **Harch:** Lead with a three-word outcome promise, never with a platform name.

#### A2 · Palo Alto Networks — https://www.paloaltonetworks.com/ (F)
- **Pos:** "Platformization" — AI-ready security infrastructure conglomerate.
- **Arc:** Hook H1 "Ask. Remediate. Optimize." (three-verb cadence) → "A new AI world is here" → platform grid ("Introducing the Platforms, powered by Precision AI") → customer transformation proof → services.
- **Nav:** Mega-nav; ccTLD-per-country strategy (~20 TLDs, prior internal fetch); Unit42 research subdomain.
- **Design:** System fonts; blue corporate; 177 video tags, 60 autoplay — motion-dense.
- **i18n:** ccTLD split fragments authority (prior internal fetch); hreflang full set on .com (verified).
- **Interactive:** Publishes `llms.txt` and `.md` page variants for AI agents — **verified live today** (llms.txt 200, 17.9 KB).
- **+** First large security vendor serving AI-agent-readable content. **+** Research-subdomain authority model (Unit42).
- **−** "Platformization" jargon assumes analyst vocabulary. **−** ccTLD architecture multiplies maintenance and splits crawl equity.
- **Harch:** Publish `llms.txt` + markdown variants from day one — no security peer in this set matches PAN, and none is a natural AI-workforce story like Harch.

#### A3 · SentinelOne — https://www.sentinelone.com/ (C)
- **Pos:** Autonomous / agentic cybersecurity platform (positioning per brand; content NOT fetchable — see below).
- **Arc:** **Not verifiable from this environment.** HTML routes serve a "Vercel Security Checkpoint" (HTTP 429) to non-browser clients — verified twice (www and bare domain).
- **Nav:** Not verifiable (challenge page).
- **Design:** Not verifiable (challenge page).
- **i18n:** Locale subdirectories proven from robots.txt (fetched 200): locale sitemaps exist at `/de/ /fr/ /es/ /it/ /ja/ /ko/`; `Disallow: /*?*`, `*.pdf$`, `/api/` — a real, parseable SEO surface, wasted behind the HTML wall.
- **Interactive:** Not verifiable; prior internal fetch also blocked (Vercel checkpoint).
- **+** robots.txt shows disciplined locale-sitemap architecture. **+** Googlebot-News rules reveal deliberate press-crawl strategy.
- **−** Bot checkpoint blocks legitimate crawlers — self-inflicted SEO damage. **−** Blocks accessibility tooling and link-preview fetchers, not just scrapers.
- **Harch:** Never let a bot checkpoint stand between a crawler and the H1 — SSR semantic HTML, no interstitials.

#### A4 · Zscaler — https://www.zscaler.com/ (F)
- **Pos:** Zero-trust cloud security leader.
- **Arc:** Thesis-sentence hook "Zero trust architecture beats AI threats." → "One platform to connect and protect everything" → scale/trust ("The scale and trust the AI era demands") → industry journeys → "Let's secure your future together" CTA.
- **Nav:** Mega-nav; language subdirs; trust.zscaler.com + threatlabz research subdomains (prior internal fetch).
- **Design:** System sans; blue corporate; 91 video tags; restrained motion.
- **i18n:** Language subdirectories with hreflang de, en, es, es-mx, fr, it, ja, ko-kr, pt-br, zh-tw + x-default (verified).
- **Interactive:** Industry-journey carousels (prior internal fetch).
- **+** The whole positioning compresses into one falsifiable sentence — best-in-class hero thesis. **+** Trust + research subdomains as separate authority anchors.
- **−** Very long homepage; repeated "largest" self-claims. **−** Abstract proof ("scale") where named cases would land harder.
- **Harch:** One-sentence thesis hero ("X beats Y") — adopt the pattern; skip the superlatives.

#### A5 · Wiz — https://www.wiz.io/ (F)
- **Pos:** Agentic cybersecurity platform for cloud + AI ("code, cloud, and runtime into one platform").
- **Arc:** Hook "Protect Everything You Build and Run" → third-party rating strip ("Customers rate Wiz #1 in cloud and AI security") → "A new operating model for AI-era security" → **"Meet the agents"** section → customer logos → "Wiz secures the AI frontier" → demo CTA.
- **Nav:** Clean platform nav; docs subdomain; locale subdirs.
- **Design:** Modern grotesk; restrained blue; Framer-motion micro-interactions (framer=7, lottie=4 in markup).
- **i18n:** hreflang de-de, en-us, es-es, fr-fr, it-it, ja-jp, ko-kr, pt-br (verified); locale subdirs.
- **Interactive:** "Meet the agents" — agentic persona showcase; sitemap index verified live today: `sitemap-1.xml`, `sitemap-1-extend.xml`, **`sitemap-cve-1.xml`** (programmatic CVE pages).
- **+** Dedicated CVE sitemap = compounding programmatic SEO asset. **+** Agent personas given a named homepage section — the market is shipping Harch's vocabulary.
- **−** "#1" superlatives + review widget crowd the hero. **−** Claims stack faster than proof.
- **Harch:** A data sitemap (glossary/evidence terms) can compound like Wiz's CVE pages — built only from concepts that verifiably exist in the Harch Platform.

#### A6 · Okta — https://www.okta.com/ (F)
- **Pos:** Identity platform for employees, customers, and AI agents.
- **Arc:** Hook "Bring agents out of the shadows" → "No one can secure the agentic future alone" → Fortune-100 proof ("Powering access for Fortune 100s, governments, global brands, & counting") → analyst strip → CTA.
- **Nav:** Dual-platform brand split (Okta + Auth0); locale subdirs /fr-fr/ /fr-ca/ etc. (verified links).
- **Design:** `Aeonik` custom typeface (verified); restrained blue/white; moderate motion.
- **i18n:** hreflang de-de, en-au/ca/gb/in/nl/se/sg/us, es-es, es-mx, fr-ca, fr-fr, ja-jp, ko-kr, pt-br + x-default (verified).
- **Interactive:** Audience-split router (enterprise vs developer journeys).
- **+** Audience routing as first-class IA. **+** Full hreflang discipline.
- **−** Dual-brand duplication doubles every journey. **−** Abstract hero copy ("out of the shadows") with no concrete mechanism.
- **Harch:** Route audiences, but keep one brand — Harch's audience journeys (parallel workstream) should split by *problem*, not by brand.

#### A7 · Snyk — https://snyk.io/ (F)
- **Pos:** AI security platform — secures the code AI writes, the agents it runs, the apps it builds.
- **Arc:** Two-beat hook "Build with AI. Secure with Snyk." → "Three problems defining AI security" (numbered problem framing) → platform grid → Forrester Wave leader badge → resources → free-start/demo CTA.
- **Nav:** Product + developer-docs split; locale dirs /de/ /es/ /fr/ /jp/ /pt-BR/.
- **Design:** Purple/green gradient system; modern grotesk; developer-friendly density.
- **i18n:** **French locale verified live today** (snyk.io/fr/, HTTP 200, fully translated title tag); hreflang de, en, es, fr, ja, pt-BR + x-default.
- **Interactive:** Public vulnerability database as community asset (prior internal fetch).
- **+** The two-beat hero is the set's best copywriting formula. **+** Public-good data asset (vuln DB) earns authority no ad could buy.
- **−** Developer-jargon register. **−** Homepage copy visibly A/B-carved.
- **Harch:** Adopt the two-beat hero grammar — an Harch candidate in this genre: "AI drafts. Humans decide." (mechanism-honest, no capability inflation).

#### A8 · Cloudflare — https://www.cloudflare.com/ (F)
- **Pos:** Connectivity cloud for the agent era.
- **Arc:** Hook "Everything we learned from powering 20% of the Internet—yours by default" → "Build without boundaries" → **"Region: Earth" globe section** → "Cloudflare powers 45% of the Fortune 500" → why-choose → "Pay only when your code runs".
- **Nav:** Mega product nav; developers.cloudflare.com as separate universe; language subdirs.
- **Design:** Orange-on-dark; system sans with `var(--font-sans)` tokens; WebGL globe (canvas=7, globe=5); `prefers-reduced-motion` present (a11y discipline, verified).
- **i18n:** hreflang de-de, es-es, fr-fr, it-it, ja-jp, ko-kr, pt-br, zh-cn, zh-tw + x-default (verified).
- **Interactive:** The WebGL "Region: Earth" globe — the set's most iconic hero interaction.
- **+** One quantified network stat carries the entire proof story. **+** Public-data SEO (radar.cloudflare.com, prior internal fetch).
- **−** Catalog breadth overloads navigation. **−** Legal/utility pages read cold.
- **Harch:** One iconic interactive beats ten carousels — Harch's candidate: the mission state machine, not a globe.

#### A9 · Fortinet — https://www.fortinet.com/ (F)
- **Pos:** Converged networking + security platform.
- **Arc:** Hook "AI-Enabled OT Security" / "Give AI Room to Run. Not Free Rein." → quantified named case ("IHG Hotels & Resorts Boosts IT Efficiency Close to 60%…") → threat-protection stats → product lanes → events.
- **Nav:** Mega-nav; language dirs; training/community subdomains.
- **Design:** **`Inter` font verified in CSS**; red/black corporate; Lottie-light, video present.
- **i18n:** hreflang de, en, en-gb, en-us, es, fr, fr-fr, it, ja-jp, ko-kr, pt-br, zh-hans-cn, zh-tw; /fr-fr/ links verified.
- **Interactive:** Cyber Glossary programmatic encyclopedia (prior internal fetch).
- **+** Quantified named-customer outcomes set the proof bar. **+** Glossary-style programmatic SEO spine.
- **−** Campaign parameters (Eloqua/UTM) pollute public links (prior internal fetch). **−** Dense, template-heavy layout.
- **Harch:** When Harch has its first quantified outcome, lead with exactly one — until then, quantified *engineering* facts (tests passing, gates enforced) are the honest analog.

#### A10 · Darktrace — https://www.darktrace.com/ (F)
- **Pos:** "The Essential AI Cybersecurity Platform" — self-learning AI defense.
- **Arc:** Hook "You can secure what AI can do" → Behavioural Defense Platform → animated "10,000" customers counter → solution-brief modules → review-logo strip ("Loved by customers of every shape and size") → CTA "Elevate your cybersecurity with Darktrace AI".
- **Nav:** Product/solutions mega-nav; language dirs /de/ /es/ /fr/ /ja/ (verified /fr/ links).
- **Design:** Dark cinematic blue/purple gradients; **Lottie×28 with `prefers-reduced-motion`×18** (motion + a11y fallback discipline, verified in markup).
- **i18n:** hreflang de, en-US, es, fr, ja + x-default (verified).
- **Interactive:** Animated AI-visual hero loops (Lottie).
- **+** AI-native narrative held consistently for a decade. **+** Motion with reduced-motion fallbacks — rare discipline.
- **−** 1.99 MB homepage HTML — heaviest in Group A. **−** "AI" claims unquantified; review logos as proof.
- **Harch:** Cinematic dark aesthetic is compatible with restraint — but every animation must ship a reduced-motion fallback (Darktrace proves it is table stakes at the top).

#### A11 · Tenable — https://www.tenable.com/ (F)
- **Pos:** Exposure management + AI security leader.
- **Arc:** Hook "AI threats can strike without warning. Tenable sets protection in motion." → "Exposure management for the AI era" → Tenable One → three-beat cadence "Unify visibility / Unify insight / Unify action" → "Close your exposure now" CTA.
- **Nav:** Platform/product tree; language locales; compliance subdomain (prior internal fetch).
- **Design:** Corporate blue; **Lottie×231 and autoplay×20 in one page — animation overload** (verified counts).
- **i18n:** hreflang ar, de, en, es, fr, it, ja, ko, pt-br, zh-hans, zh-hant + x-default (verified); /fr/ links in page.
- **Interactive:** Animated explainer sections; Hexa AI intro (prior internal fetch).
- **+** Three-beat cadence subheads — scannable rhetoric. **+** Analyst-recognition strip as compact proof.
- **−** 231 animations on one page = motion noise. **−** Exposure-management jargon.
- **Harch:** Steal the three-beat cadence ("Draft / Validate / Verify"); cap homepage animations at a small fixed budget.

#### A12 · Proofpoint — https://www.proofpoint.com/us (F)
- **Pos:** "Agentic Security for People, Data, and AI" — people-centric defense.
- **Arc:** Hook "People, Data, and AI. One Connected Defense." → capability lanes (Collaboration / Data / AI Security) → platform → use cases → industries → services → learn CTA.
- **Nav:** Locale-suffixed paths (`/us` base; `/de/ /es/ /fr/` dirs — redirect + links verified).
- **Design:** Bootstrap-based build (`var(--bs-body-font-family)` verified) — framework-generic; canvas=36; `prefers-reduced-motion`×20.
- **i18n:** hreflang de, en-au/gb/us, es, fr, it, ja, ko, pt + x-default (verified).
- **Interactive:** Platform tour modules.
- **+** Clear people-centric niche ownership. **+** Broad locale coverage with x-default.
- **−** Framework default aesthetic — zero design distinction. **−** "Agentic" retrofitted onto a legacy framing.
- **Harch:** Never bolt "agentic" onto a legacy story — Harch's narrative must be native to the AI workforce from the first sentence.

#### A13 · Rapid7 — https://www.rapid7.com/ (F)
- **Pos:** Managed detection & response leader (MDR-first).
- **Arc:** Hook "The Preemptive MDR Leader that Outpaces Attackers" → "The only endpoint to cloud, unified cybersecurity platform" → **triple analyst-badge wall** (2026 IDC MarketScape MDR; 2025 Gartner MQ SIEM; Frost Radar MDR — all verified in H2s) → "Helping 11k+ global companies" stat → research expertise → CTA.
- **Nav:** Platform/services split; /de/ /ja/ locale dirs (verified links).
- **Design:** Dark corporate; restrained.
- **i18n:** hreflang de, en, ja (verified).
- **Interactive:** Analyst-report library as gated magnet (prior internal fetch).
- **+** Analyst badges are the incumbent trust currency, densely deployed. **+** Research feed as authority.
- **−** "Leader"/"only" claims unquantified and self-asserted. **−** MDR-first buries the platform story.
- **Harch:** Badges are the incumbent's currency; Harch's currency pre-certification is the verifiable engineering record — never a claim of awards that do not exist.

#### A14 · Qualys — https://www.qualys.com/ (F)
- **Pos:** Unified cyber risk & compliance platform (25-year longevity).
- **Arc:** Hook "Unified Cybersecurity and Risk Management Platform" → **live CVE ticker above the fold ("Java4Shell Live Briefing: Find and Fix the Critical Java Flaw Now" — verified live)** → TruRisk model → Scanless Detection → "De-Risk Your AI. Prove Your AI Governance Works." → "Meet Agent Val" AI persona → trust claims.
- **Nav:** Product grid; near-zero locale coverage (en-US hreflang only, verified).
- **Design:** `Gotham` typeface (verified); corporate blue; flat, template-era feel.
- **i18n:** Essentially English-only — an outlier among Group A.
- **Interactive:** "Agent Val" AI persona pages.
- **+** "Prove Your AI Governance Works" — the closest incumbent phrasing to Harch's validation/evidence narrative; demand signal confirmed. **+** Longevity story as trust.
- **−** Homepage as live news ticker — noise above the product story. **−** No localization.
- **Harch:** "Prove your AI governance works" is the demand Harch answers with evidence — as a section, never as a homepage ticker.

### Group B — Design-elite B2B/SaaS (8)

#### B1 · Stripe — https://stripe.com/ (+ /fr-fr/ verified) (F)
- **Pos:** Global financial infrastructure for revenue growth.
- **Arc:** Hook "Financial infrastructure for global growth… one platform powered by AI" → "Flexible solutions for every business model" → "The backbone of global commerce" → logo strip → developer-stack reliability → news CTA.
- **Nav:** Docs-first; country×language locale matrix; status subdomain.
- **Design:** Reference-grade grotesk; precise spacing; gradient accents; 36 tabindex elements (a11y).
- **i18n:** **Geo-negotiation verified live:** a request to `/en-us` was served `/en-hk` from this HK egress; `/fr-fr/` returns fully translated French (200, verified); hreflang matrix of country-language combinations (100+ alternates in markup).
- **Interactive:** Code-first product demos; payment-element previews.
- **+** Typographic and spacing craft set the B2B gold standard. **+** Docs as the growth engine.
- **−** Country×language combinatorics explode the URL space (de-li, de-be…). **−** Marketing site density high.
- **Harch:** Stripe-level craft with exactly two locales — restraint over matrix; Harch ships `/` + `/fr/` only.

#### B2 · Linear — https://linear.app/ (F)
- **Pos:** Product development system for teams and agents.
- **Arc:** Hook "The product development system for teams and agents" (word-reveal animation) → "A new species of product tool" → feature rails (Intake / Planning / AI / Ship) → changelog block ("Built for the future. Available today.").
- **Nav:** Minimal top nav; status subdomain; changelog in flow.
- **Design:** InterVariable; dark-first; canvas gradients; Next.js build (next=1004 signals); video×2 — extreme motion restraint.
- **i18n:** English-only marketing surface (product app localized separately).
- **Interactive:** Word-by-word hero reveal; changelog-as-marketing.
- **+** Minimal nav discipline (≈5 destinations). **+** Changelog cadence as trust.
- **−** Abstract hero — no product surface above the fold. **−** Tiny crawlable text surface.
- **Harch:** One signature animation + a public changelog = modern trust; Harch's changelog feeds on real engineering milestones only.

#### B3 · Vercel — https://vercel.com/ (F)
- **Pos:** "Agentic Infrastructure" — the autonomous stack for apps and agents.
- **Arc:** Hook "Agentic Infrastructure" → "Build agents on infrastructure that thinks like them" → **"Recently shipped"** list → "Built by you, or your agents" stack grid → security section.
- **Nav:** Product/dev split; ecosystem subdomains.
- **Design:** Monochrome dark; mono font accents (`var(--font-mono)`); precise.
- **i18n:** English marketing surface; global CDN geo behavior.
- **Interactive:** **`llms.txt` verified live today (200, 15.1 KB): "This file indexes vercel.com for AI agents… Add `.md` to the URL"** — plus robots.txt with explicit noindex-vs-disallow commentary (prior internal fetch).
- **+** The "Recently shipped" rail = shipping cadence as homepage proof. **+** AI-agent-facing content strategy is the most complete in the set.
- **−** Developer-only register. **−** Abstract copy ("infrastructure that thinks").
- **Harch:** Harch can be the first *security* site designed for agent consumption — thematically perfect for an AI-workforce company.

#### B4 · Figma — https://www.figma.com/ (F)
- **Pos:** The collaborative canvas for design, code, and AI.
- **Arc:** Hook "Build with the full-stack creative canvas" → "What you can do in figma" product grid → use cases → roles → organizations → "Get started".
- **Nav:** Product mega-nav; **14 hreflang locales verified (de, en, es, fr, hi, id, it, ja, ko, nl, pl, pt-BR, th…)**.
- **Design:** Vibrant gradients; illustration-first; video×215, canvas×138, **Spline 3D scenes (spline signals verified)**; `prefers-reduced-motion`×5.
- **i18n:** Language subdirectories; full translation depth (prior internal fetch).
- **Interactive:** Embedded canvas demos; Spline 3D scenes.
- **+** Broadest B2B locale coverage of the set. **+** Product-embedded interactive demos.
- **−** 2.0 MB homepage payload. **−** Broad positioning ("canvas for everything").
- **Harch:** Locale breadth only when each locale is complete — Harch's two locales must be full parity, no stub pages.

#### B5 · Superhuman — https://superhuman.com/ (F)
- **Pos:** AI productivity suite (Mail, Docs, AI) — "Superpowers, everywhere you work".
- **Arc:** Hook "Superpowers, everywhere you work" → product triad → customer quote → **quantified benefit "Save 4+ hours every week on email and scheduling"** → collaborative docs → enterprise trust CTA.
- **Nav:** Minimal product nav.
- **Design:** Clean editorial; customer-quote typography; restrained.
- **i18n:** English-only.
- **Interactive:** Keyboard-speed product demos.
- **+** One quantified benefit line outperforms adjective stacks. **+** Single-product clarity.
- **−** Benefit stats are self-reported averages. **−** Narrow use-case framing.
- **Harch:** When Harch has honest numbers (e.g., evidence records per mission, gates enforced), state them once, precisely — never rounded-up marketing math.

#### B6 · Attio — https://attio.com/ (F)
- **Pos:** "The CRM for agentic revenue."
- **Arc:** Hook "Welcome to agentic revenue." → concrete agent behaviors ("The intelligent system that never sleeps. Picks up leads at 2am. Catches renewals before they slip.") → "Universal Context™" → "SDK. API. MCP." → "Trusted by 30,000+ customers" → CTA.
- **Nav:** Minimal product/company nav.
- **Design:** Modern sans; dark hero; generous whitespace; aria-live signals (a11y).
- **i18n:** English-only.
- **Interactive:** Live data-object replicas in the hero.
- **+** Agent behavior written as concrete actions ("picks up leads at 2am") — the best agentic microcopy in the set. **+** Clean 70%-zoom whitespace feel.
- **−** Trademarked abstraction ("Universal Context™"). **−** Dense H2 chain (16 on home).
- **Harch:** Describe Harch's agents by what they verifiably do (draft, flag, hand off to a validator) — never "AI-powered" adjectives.

#### B7 · Ramp — https://ramp.com/ (F)
- **Pos:** Spend management platform + agentic finance OS.
- **Arc:** Hook "Time is money. Save both." → social-proof stat ("Join 85,000 of the world's most ambitious companies growing 3.2x faster…") → "One platform for all of finance. Agents for every workflow, working 24/7." → product launch ("Introducing Stack by Ramp. The AI operating system…") → integrations → CTA.
- **Nav:** Product/company split; regional hreflang (en-us, en-ca, en-gb, en-mx + x-default, verified).
- **Design:** Editorial layout; strong typographic hierarchy; video demos (video=39).
- **i18n:** English with regional hreflang granularity.
- **Interactive:** ROI/savings calculators.
- **+** Stat-driven hero proof with verifiable framing. **+** Product launches folded into the narrative.
- **−** "Most ambitious companies" — soft superlative. **−** Metrics are platform averages.
- **Harch:** A single precise stat, honestly sourced, is a whole proof section — the discipline, not the size, is the lesson.

#### B8 · Notion — https://www.notion.com/ (R — 403 direct, reader-proxied)
- **Pos:** "A shared brain for your team and agents."
- **Arc:** Hook → Documents/Databases triad → **cinematic mock-macOS-dock hero (Finder, Safari, Notion, ChatGPT, Grok icons — verified in markup)** → "Notion knows what your agents don't." → enterprise CTA.
- **Nav:** Product / How to / Enterprise / Resources / Pricing + Try/Demo.
- **Design:** Illustration-first; friendly sans; scene-based hero.
- **i18n:** Language subdirs verified: notion.com/de /es /it /ja /ko /pt /zh.
- **Interactive:** The mock-desktop scene — product-in-context storytelling without a product screenshot.
- **+** Category-owning hero phrase. **+** Scene, not diagram, as hero visual.
- **−** **Vercel-edge 403 to non-browser bots (verified — crawler hostility).** **−** JS-dependent hero content.
- **Harch:** Cinematic scenes beat diagrams — but every scene must degrade to crawlable, meaningful HTML.

### Group C — Security services / pentest / consulting (7)

#### C1 · NCC Group — https://www.nccgroup.com/ (R — Azure WAF 403, reader-proxied)
- **Pos:** Global cyber assurance, managed services, and incident-response consultancy.
- **Arc:** **Incident hotline banner above the hero ("Under attack? Call our 24/7 Incident Response Hotline now" — verified)** → hook "People powered," → trust strip "Verified. Accredited. Certified. Trusted." → end-to-end capabilities grid → latest insights feed.
- **Nav:** Services / Solutions / Sectors / Resources / About / Investors + client portals.
- **Design:** Corporate legacy template (WordPress-class); dense text.
- **i18n:** English core; country sites exist (prior internal fetch).
- **Interactive:** Cookie-consent wall + hotline CTA.
- **+** Emergency-first routing is honest service realism. **+** Accreditation strip (CREST/CHECK lineage, prior internal fetch).
- **−** Azure-WAF JS challenge blocks crawlers (verified 403 challenge page). **−** Dated, undifferentiated design.
- **Harch:** An always-visible "what happens when you contact us" strip is the service-realism Harch can adopt — stated only when operationally true [PLACEHOLDER: first commercial service and support model not yet decided].

#### C2 · Bishop Fox — https://www.bishopfox.com/ (F)
- **Pos:** Offensive-security authority.
- **Arc:** Hook "Attack to Protect" → "SECURITY IS IN OUR DNA" → offensive services grid → logo wall ("Trusted by Industry Leaders") → Labs R&D → "Are you ready?" CTA.
- **Nav:** Flat `/services/` tree + tools + resources.
- **Design:** Bold black/red; strong display type; confident.
- **i18n:** English-only.
- **Interactive:** Open-source tools catalog; research feed (AI-agent infra research, prior internal fetch).
- **+** Memorable tagline + memorable visual register. **+** Tools-as-proof.
- **−** Logo wall without outcomes. **−** Tagline says nothing concrete about method.
- **Harch:** Publish artifacts (methodology, state machine, gateway policy model) as proof — not logos.

#### C3 · Trail of Bits — https://www.trailofbits.com/ (F)
- **Pos:** Security research, audits, and tools for software, blockchains, AI.
- **Arc:** Hook "Solving Difficult Security Problems" → **"How we made Trail of Bits AI-Native (so far)" (verified H2 — candor as narrative)** → services grid → "Explore the work" drawer (public audit table: domain, date, client, effort — prior internal fetch) → tools.
- **Nav:** Minimal nav + work-exploration drawer.
- **Design:** Engineer-first minimalism; mono accents (`var(--font-mono)` verified).
- **i18n:** English-only.
- **Interactive:** Searchable publications table with engagement effort estimates.
- **+** Radical transparency of the work record — the strongest trust mechanic for a research firm. **+** "AI-Native (so far)" — honest-arc narrative, direct Harch kin.
- **−** Engineer register; sparse persuasion. **−** Minimal visual storytelling.
- **Harch:** Adopt the "…(so far)" candor genre: "How we built Harch's AI workforce (so far)" — with per-claim status labels.

#### C4 · LevelBlue (Trustwave successor) — https://www.trustwave.com/ → https://www.levelblue.com/ (F)
- **Pos:** "Relentless defense. Global scale." — world's largest pure-play MSSP (Trustwave now 301s here — verified live).
- **Arc:** Hook → scale claim → "The most recognized cybersecurity leader by industry analysts" → elite experts strip → client futures → get-started CTA.
- **Nav:** Services/resources standard tree.
- **Design:** Corporate blue; video modules.
- **i18n:** English core.
- **Interactive:** Analyst-report hub.
- **+** Brand consolidation executed via clean 301 (no dual-site limbo). **+** MSSP service clarity.
- **−** Superlative stacking ("largest", "most recognized"). **−** Generic corporate aesthetic.
- **Harch:** When HarchCorp adds businesses later, consolidate with 301s — never duplicate identities.

#### C5 · Praetorian — https://www.praetorian.com/ (F)
- **Pos:** Continuous offensive security via an AI offensive-security engine.
- **Arc:** Hook "Find the breach point before the compromise finds you" → "An AI Offensive Security Engine" → provocative cadence "You'd Never Run an EDR 2 Weeks out of the Year" → "Stop the Bleeding / Build Immunity" progression → platform → testimonials → research feed.
- **Nav:** Services + `/category/` research taxonomy + CTF challenges.
- **Design:** Dark ops aesthetic; mono labels (Consolas verified); WordPress/Elementor build (e-global-typography vars).
- **i18n:** English-only.
- **Interactive:** CTF challenges; CVE research feed (programmatic `/category/cve/`, prior internal fetch).
- **+** Cadence-based reframing copy ("Stop the Bleeding / Build Immunity"). **+** Research feed with real CVE write-ups.
- **−** Metaphor soup (military + medical). **−** Elementor bloat (259 KB page, template vars).
- **Harch:** Provocative reframes earn attention — Harch's candidate: "You'd never ship an agent's output unreviewed. Neither does Harch." (true of the platform's gates).

#### C6 · Cobalt — https://www.cobalt.io/ (F)
- **Pos:** Continuous offensive security testing (PTaaS → continuous).
- **Arc:** Hook "Continuous Offensive Security Testing" → program framing → "AI-powered offensive security testing grounded in human expertise" → **"Humans, platform, AI, and data. All working together."** → PTaaS evolution story → trust logos → kicker "Someone will uncover your vulnerabilities. It should be you."
- **Nav:** `/services/` + `/customers/` case tree; demo center.
- **Design:** Clean modern; purple accents; restrained.
- **i18n:** English-only.
- **Interactive:** Demo-center page.
- **+** The honest role split ("Humans, platform, AI, and data") is the exact Harch triad vocabulary. **+** Kicker-line copy craft.
- **−** Case studies qualitative-only. **−** Education content dominates the conversion path.
- **Harch:** "Humans, platform, AI, and data — all working together" is the market converging on Harch's model; Harch's version must be *shown* (gates, evidence), not just said.

#### C7 · Intruder — https://www.intruder.io/ (F)
- **Pos:** Always-on exposure management for lean security teams.
- **Arc:** Hook "Always-on exposure management" → "Your security source of truth" → **time-to-value promise "One day implementation"** → "Delegate to GregAI, your virtual security analyst" → 15+ integrations → customer-review strip → research.
- **Nav:** Product/features/pricing; free-trial funnel.
- **Design:** Bright, friendly, approachable SaaS aesthetic.
- **i18n:** English-only.
- **Interactive:** GregAI — a *named* AI persona with a scoped role ("delegate to").
- **+** Time-to-value as a headline promise. **+** Named persona whose role is scoped, not magical.
- **−** SMB tone limits enterprise trust. **−** Review-quote trust model.
- **Harch:** Name the agent, scope its role — "the drafting workforce", never "your AI security genius"; persona ≠ capability claim.

### Group D — Francophone / European / Africa-relevant references (7)

#### D1 · Orange Cyberdefense — https://www.orangecyberdefense.com/ (R — Akamai 403, reader-proxied)
- **Pos:** "Build a safer digital society." — leading European security-services provider.
- **Arc:** Hook "Build a safer digital society" → "We are the leading security services provider, supporting your business globally" → "Global footprint with a European anchorage" → "Threat research and intelligence are our DNA" → **"+3,000 multi-disciplined experts close to you"** → country-office grid.
- **Nav:** Country-directory IA: /be/ /fr/ /de/ /nl/ /uk/ /es/ /se/ /za/ /cn/en/… and **/ar-ma/ "Maghreb & West Africa"** (verified in link graph).
- **Design:** Orange brand system; corporate.
- **i18n:** **Country subdirectories; the Maghreb & West Africa site serves French content under /ar-ma/ (verified live: "La cybersécurité pour les entreprises")** — francophone-first for the Maghreb market.
- **Interactive:** Country-office network selector.
- **+** Geographic proof model ("experts close to you") — proximity as trust. **+** A dedicated Maghreb locale confirms the market exists in a global leader's map.
- **−** Akamai wall blocks bots (verified Access Denied). **−** Country-first IA scatters the global narrative.
- **Harch:** The Maghreb is served by incumbents as a French-language branch office; Harch is *rooted* there — parity EN/FR plus local grounding is a structural differentiator, not a translation task.

#### D2 · Thales — https://www.thalesgroup.com/en/cybersecurity (R — Imperva wall, reader-proxied entry via /en/enterprise)
- **Pos:** Sovereign cybersecurity within a defense/digital-identity conglomerate.
- **Arc:** Audience router first (Investors / Suppliers / Journalists / Candidates / Enterprise) → division domains (Defence, Public Security, Civil Aviation, Space, Enterprise, **Cybersecurity**, Advanced Technologies) → per-domain offers.
- **Nav:** Division mega-IA; per-country `/en/` `/fr/` paths (prior internal fetch).
- **Design:** Institutional blue; formal; dense.
- **i18n:** Multilingual by country path; Imperva Incapsula challenge verified (212-byte noindex shell served to bots).
- **Interactive:** Product configurators (prior internal fetch).
- **+** Sovereignty narrative ("sovereign cybersecurity") sells to European/African buyers. **+** Audience routing discipline at entry.
- **−** Conglomerate density buries the cyber offer. **−** Incapsula wall = crawler-hostile (verified).
- **Harch:** Sovereignty is a purchase driver in Harch's target geographies; Harch's version: rooted-in-Morocco engineering with international ambition — without claiming government/defense credentials it does not have.

#### D3 · ANSSI — https://cyber.gouv.fr/ (R — Incapsula wall, reader-proxied)
- **Pos:** French national cybersecurity agency (regulator + doctrine).
- **Arc:** French a11y skip-links (Contenu / Menu / Pied de page) → incident-declaration CTA → actualités feed → "Protéger son organisation" services → **"Solutions certifiées et qualifiées" catalog** → REACTIV program.
- **Nav:** Nous connaître / Sécurisation / Offre de services / Enjeux technologiques / Réglementation / Contact.
- **Design:** French state design system; formal, utilitarian; `lang="fr"` verified.
- **i18n:** **French-only** (verified) — the state's doctrine is unilingual.
- **Interactive:** messervices.cyber.gouv.fr service portals.
- **+** The certified/qualified-solutions catalog defines the PASSI vocabulary buyers use. **+** State design discipline (skip links, structure).
- **−** Incapsula bot wall (verified). **−** Government density; no English mirror.
- **Harch:** ANSSI's qualified-solutions catalog is the future distribution vocabulary for [PLACEHOLDER: PASSI qualification strategy — undecided]; Harch trust pages should speak that vocabulary *as objectives*, never as claims.

#### D4 · Sogeti — https://www.sogeti.com/ (F)
- **Pos:** AI-enabled technology solutions (Capgemini subsidiary).
- **Arc:** Conversational hook "Got a minute?" → "Who we are" → services grid → "In good company" partner strip → book-a-call CTA.
- **Nav:** Services/industries tree; WordPress build (`wp--preset` vars verified).
- **Design:** Ubuntu typeface; corporate blue; template aesthetic.
- **i18n:** Country sites; English global entry (verified en-US).
- **Interactive:** Conversational hook animations.
- **+** Human, conversational entry tone. **+** Clear single CTA (book a call).
- **−** WordPress template genericism. **−** Capgemini-adjacent undifferentiated identity.
- **Harch:** A conversational hook is only earned by substance beneath it — Harch's restraint must come with density of real content, not a cute opener.

#### D5 · Atos → Atos AI — https://www.atos.net/ → https://www.atos.ai/ (F)
- **Pos:** "Impossible is not Atos" — agentic AI + cybersecurity + sovereignty at conglomerate scale.
- **Arc:** Hook "Impossible is not Atos" → Atos Genesis Intelligence → Digital sovereignty → Cybersecurity → "Adopt AI 2026" program → agentic AI services.
- **Nav:** Division tree; **redirect chain verified live: atos.net → atos.ai with `utm_source=atos.net&utm_medium=301`**.
- **Design:** Corporate; video modules.
- **i18n:** **Regional locale groupings verified in hreflang: en-AFRICA, fr-AFRICA, en-MIDDLEEAST, en-ASIAPACIFIC, en-NORDICS + country codes + x-default** — Africa treated as a first-class region, in English and French.
- **Interactive:** Sector journey modules.
- **+** The agentic-AI + cybersecurity + sovereignty convergence is being claimed at giant scale. **+** Africa/Middle-East locale groupings prove regional demand.
- **−** Redirect chain leaks UTM parameters into the public URL (verified — hygiene failure). **−** Conglomerate abstraction; no mechanism shown.
- **Harch:** The "AI + cyber + sovereignty" space is claimed by scale, not by evidence — Harch enters it with mechanism, traceability, and honesty labels.

#### D6 · Dataprotect — https://www.dataprotect.ma/ (F)
- **Pos:** Moroccan cybersecurity services firm (local incumbent).
- **Arc:** Philosophy hook "Tomorrow belongs to those who cyber-protect themselves early" → quote rails ("Cybersecurity is not an act; it is a habit") → "All connected, all protected" → **"DATAPROTECT in figures" with counters rendering "00"** (verified) → services.
- **Nav:** Simple corporate menu.
- **Design:** **`lang="zxx"` declared (verified — no language set, an SEO/a11y defect)**; template aesthetic; animated counters.
- **i18n:** Undeclared language; French-market site with English tagline lines.
- **Interactive:** Stat-counter animations (placeholders showing zero).
- **+** Philosophy-led local narrative (memorable locally). **+** Long-standing market presence in Morocco.
- **−** Zero-filled "figures" counters — proof theater without proof. **−** No declared language; template-grade craft.
- **Harch:** The Moroccan incumbent bar is set low on craft and proof; world-class execution + verifiable evidence makes the gap visible immediately.

#### D7 · DGSSI — https://www.dgssi.gov.ma/ (F)
- **Pos:** Morocco's national cybersecurity directorate (government doctrine body).
- **Arc:** Institutional H1 "Direction Générale de la Sécurité des Systèmes d'Information" → Événements & Actualités → Domaines d'activité → Ressources → Partenaires → Coordonnées.
- **Nav:** Government portal menu (verified labels).
- **Design:** State template; **Arial/Helvetica stack (verified)**; utilitarian.
- **i18n:** **French-only, `lang="fr"` verified** — Morocco's official cyber doctrine is francophone.
- **Interactive:** News/publishing portal modules.
- **+** Official regulatory anchor for the Moroccan market. **+** Doctrine and guidance in French.
- **−** Zero English (verified). **−** Static institutional design; no services UX.
- **Harch:** Morocco's official cyber vocabulary is French-first; Harch's EN/FR parity is itself a market differentiator at home, and normal abroad.

### Group E — Adjacent world-class craft references (4)

#### E1 · Apple — https://www.apple.com/ (F)
- **Pos:** Product-tile commerce grid — the product is the story.
- **Arc:** Tile sequence (iPhone / MacBook / **Black Friday event tile observed live** / entertainment) — each tile a self-contained visual narrative; footer as the site's full IA hub.
- **Nav:** Global store nav; enormous footer index.
- **Design:** SF type system; white-space discipline; cinematic product photography; alternating full/half/third tile grammar.
- **i18n:** Country-locale paths; **hreflang includes fr-ma (French–Morocco, verified) alongside 100+ locales**.
- **Interactive:** Scroll-linked tile reveals.
- **+** Restraint at maximal scale — nothing decorative survives. **+** Tile-grid composition grammar maps cleanly to 16/8/4 grid systems.
- **−** Seasonal commerce tiles dilute product clarity. **−** JS-dependent rendering.
- **Harch:** Tile-grid narrative (one idea per tile, cinematic imagery, extreme restraint) is the homepage grammar to adopt; fr-ma in the locale map proves Morocco belongs in world-class locale design.

#### E2 · IBM Design — https://www.ibm.com/design/ (F)
- **Pos:** Public design-philosophy showcase ("Empathy is our foundation, always.").
- **Arc:** Manifesto hook → community stories (women in design profiles) → practice areas → resources.
- **Nav:** Minimal docs-style nav.
- **Design:** **IBM Plex family (Sans / Mono / Condensed — all verified in CSS)** — type as open-source infrastructure; restrained grid.
- **i18n:** English; global IBM tree.
- **Interactive:** Type specimens; design-language documentation.
- **+** Design system published as product = proof of discipline. **+** Human-centered manifesto without commerce pressure.
- **−** Introspective content (design for designers). **−** Limited outward demonstration.
- **Harch:** A publicly documented design system (geometry, spacing, type tokens) is itself evidence of engineering discipline — Phase 0's deliverables become a trust artifact.

#### E3 · Bang & Olufsen — https://www.bang-olufsen.com/en/int (F) *(substitute for unverifiable Aesop)*
- **Pos:** High-end audio craft — "Some moments call for something extraordinary."
- **Arc:** Hook H1 = product name ("Beoplay H100") → sensory subline → exclusive services → "The House of Bang & Olufsen" heritage block.
- **Nav:** Locale map (de/es/fr/it/ja/ko dirs, en-int default — verified).
- **Design:** **Custom typefaces BeoLogue + BeoSupreme (verified in CSS)**; cinematic product photography; extreme typographic restraint.
- **i18n:** Language subdirectories; en-int global default (verified).
- **Interactive:** Product configurators; material renders.
- **+** Product-as-hero grammar (name, not slogan). **+** Custom-type investment as brand asset.
- **−** Minimal text = crawlability tradeoff. **−** Luxury register, low information density.
- **Harch:** Cinematic restraint + a custom-feeling type system is the Harch aesthetic ceiling — with more words than B&O, because security sells substance, not objects.

#### E4 · NASA — https://www.nasa.gov/ (F) *(substitute for unverifiable McKinsey)*
- **Pos:** Public space agency — news, science, live missions.
- **Arc:** **"LIVE" module ("LIVE Sunday, Nov. 29…" — verified live)** → featured news → Humans in Space → Image of the Day → topic rails.
- **Nav:** Topic sections; search-first discovery.
- **Design:** Inter + Montserrat display (verified); large type; big imagery; public-data storytelling.
- **i18n:** English-only public site.
- **Interactive:** Live countdown/stream modules; mission trackers.
- **+** A live module gives the homepage ongoing gravity without marketing noise. **+** Public-data storytelling at institutional scale.
- **−** News-portal density. **−** Mixed type stack (5 font families detected).
- **Harch:** A live "platform status" module (real build/test state) can give the Harch homepage cadence and honesty without any commercial claim.

---

## 3. Pattern synthesis

### 3.1 Transferable patterns (20)

| # | Pattern | Description | Exemplars (verified) |
|---|---|---|---|
| P1 | Two-beat hero formula | 3–7-word outcome promise + mechanism sentence, one primary CTA | snyk.io ("Build with AI. Secure with Snyk."); stripe.com; yeswehack.com ("Find what's exposed. Fix what's exploitable.") |
| P2 | Three-beat cadence subheads | Triadic subhead rhythm maps to 2/4/8-element compositions | tenable.com ("Unify visibility / insight / action"); paloaltonetworks.com ("Ask. Remediate. Optimize.") |
| P3 | One-sentence thesis hero | A single falsifiable claim carries the entire page | zscaler.com ("Zero trust architecture beats AI threats.") |
| P4 | Quantified named-customer case | First proof slot = one named customer with a hard number | fortinet.com (IHG ≈60% IT efficiency); attio.com ("growing 3.2x faster") |
| P5 | Stat-driven proof strip | Single precise stat as a section, honestly sourced | superhuman.com ("Save 4+ hours every week"); ramp.com ("85,000 companies"); darktrace.com ("10,000") |
| P6 | Analyst-badge wall | Incumbent trust currency — dense third-party recognition | rapid7.com (3 badges in H2s, verified); tenable.com; proofpoint.com |
| P7 | Trust subdomain / trust section | One addressable place for posture, compliance, disclosure | zscaler.com (trust.zscaler.com, prior internal fetch); cohere.com (trustcenter, prior internal fetch) |
| P8 | llms.txt + markdown variants | Site content indexed for AI-agent consumption | vercel.com/llms.txt (200, verified); paloaltonetworks.com/llms.txt (200, verified) |
| P9 | Programmatic data sitemap | Data pages with a dedicated sitemap compound SEO equity | wiz.io/sitemap.xml → sitemap-cve-1.xml (verified); praetorian.com (/category/cve/, prior internal fetch) |
| P10 | Language subdirectory + full hreflang | One domain, `/{locale}/` dirs, reciprocal hreflang + x-default | snyk.io/fr/ (200, verified); cloudflare.com; figma.com (14 locales) |
| P11 | Regional locale groupings | Africa/MENA treated as first-class hreflang regions | atos.ai (en-AFRICA, fr-AFRICA, en-MIDDLEEAST, verified); apple.com (fr-ma, verified) |
| P12 | Country-directory services IA | Country subsites with local content for global services firms | orangecyberdefense.com (/be/, /ar-ma/ "Maghreb & West Africa", verified) |
| P13 | One iconic interactive hero | A single signature interaction outperforms any carousel wall | cloudflare.com ("Region: Earth" globe); figma.com (Spline scenes) |
| P14 | Agentic persona with scoped role | Named agent whose role is concrete, not magical | intruder.io ("Delegate to GregAI"); qualys.com ("Meet Agent Val") |
| P15 | Honest-arc narrative | "(so far)" candor and role-split framing as content genre | trailofbits.com ("How we made Trail of Bits AI-Native (so far)", verified); cobalt.io ("Humans, platform, AI, and data.") |
| P16 | Changelog / shipping cadence | Recently-shipped rail as homepage proof | vercel.com ("Recently shipped", verified); linear.app (changelog in flow) |
| P17 | Live/status module on homepage | Ongoing operational gravity without marketing noise | nasa.gov (LIVE module, verified); qualys.com (ticker — cautionary variant) |
| P18 | Publications/work-record table | The work itself, itemized, as the trust artifact | trailofbits.com (audit table, prior internal fetch); praetorian.com (research feed) |
| P19 | Emergency/incident-first routing | Service realism: a help-now path above the fold | nccgroup.com (24/7 IR hotline banner, verified) |
| P20 | Footer as IA hub | The footer mirrors the full tree; language + legal anchors | apple.com (verified); standard across the set |

### 3.2 Anti-patterns to avoid (10)

| # | Anti-pattern | Risk (one line) |
|---|---|---|
| AP1 | Bot walls / crawler checkpoints | Self-inflicted SEO amputation — verified live on SentinelOne (429), NCC Group, Orange Cyberdefense, Thales, ANSSI, Notion |
| AP2 | Unverifiable superlatives | "#1 / largest / most recognized" reads as noise and fails scrutiny (wiz.io, rapid7.com, levelblue.com) |
| AP3 | Homepage as news ticker | Live CVE banner above the fold stops selling the platform (qualys.com, verified) |
| AP4 | Gated trust content | Analyst/report content behind forms caps authority transfer (rapid7.com; engage.* pattern, prior internal fetch) |
| AP5 | Locale fragmentation / URL explosion | ccTLD splits and country×language matrices scatter crawl equity (paloaltonetworks.com ccTLDs; stripe.com 100+ alternates) |
| AP6 | Redirect chains with UTM leakage | Public URLs polluted with campaign params (atos.net → atos.ai?utm_source=…, verified) |
| AP7 | Overbranded naming sprawl | Trademarked abstractions assume vocabulary buyers lack (crowdstrike.com Falcon-*; attio.com "Universal Context™") |
| AP8 | Animation overload | Lottie×231 on one page — motion noise defeats comprehension (tenable.com, verified counts) |
| AP9 | Logo walls / review widgets as proof | Social-proof theater without outcomes (bishopfox.com; wiz.io G2 strip in hero) |
| AP10 | Legacy URL hygiene | Underscores, `.html` suffixes, undeclared `lang` (trendmicro.com prior; dataprotect.ma `lang="zxx"`, verified) |

---

## 4. Harch-specific opportunities (12)

Each opening is tied to Harch's fixed positioning (AI-native outcomes, services-first, EN/FR,
Morocco base with international ambition, understated cinematic brand) and mapped loosely to
the page-family model (families A–J) being defined by the parallel sitemap workstream.

1. **Evidence-first hero (P1+P15).** Two-beat hero stating the outcome customers buy and the
   mechanism that guarantees it — AI workforce drafts, human validation gates, traceable
   evidence — with no capability inflation. *Family: home/entry (A).*
2. **Product-honesty labels as first-class UI.** Per-capability status labels — Implemented /
   In development / Long-term objective — applied site-wide; no benchmarked security site
   extends honesty to capability pages (P15 kin: Trail of Bits "so far"). Converts Harch's
   development stage into its central brand asset. *Families: capabilities + platform (B/C).*
3. **Publish the real mission state machine (P13).** The task lifecycle state machine rendered
   as an interactive diagram (hover a state → permitted transitions, mono labels) — static
   semantic fallback for crawlers (AP1 lesson). Doubles as methodology and cinematic
   centerpiece. *Family: platform/methodology (C).*
4. **Human-validation-gate storytelling (P15).** Show the gate: findings stay drafts until a
   human decides; separation of duties visualized structurally, not adjectivatively — the
   answer to incumbents' assertion-based agentic claims (Wiz "Meet the agents", Qualys
   "Agent Val"). *Families: home + capabilities (A/B).*
5. **Model Gateway transparency page (P8).** Publish gateway mechanics actually implemented —
   provider registry, policy evaluation, budgets, usage accounting; GLM connector honestly
   marked disabled pending contractual clearance. No site in the set publishes gateway
   mechanics; Cohere's "Your AI. Your rules." gestures at it. *Family: platform (C).*
6. **A site agents can read (P8).** llms.txt + per-page markdown variants — verified live on
   Vercel and Palo Alto, absent from every security vendor in Groups A/C/D. For an
   AI-workforce company, thematic perfection. *Family: site-wide technical (SEO) (J).*
7. **EN/FR parity from day one (P10+P11+P12).** Two locales, one domain, `/fr/` subdirs,
   reciprocal hreflang + x-default. Market evidence: Orange Cyberdefense serves the Maghreb
   in French; DGSSI/ANSSI are French-first; Apple carries fr-ma; Atos groups fr-AFRICA.
   Harch's parity is both correctness and market signal. *Families: all (site-wide).*
8. **"How we built our AI workforce (so far)" narrative (P15).** An honest-arc company story:
   Morocco origin as grounding, HarchCorp parent, engineering-first culture, international
   ambition — with [PLACEHOLDER: legal structure and initial capital — founder decision
   open] kept out of the page until decided. *Family: company/about (F).*
9. **Open engineering record as trust (P18).** The existing ADRs, engineering docs, and the
   22-test suite distilled into a public record — the Trail-of-Bits work-table genre applied
   to internal architecture decisions. Unprecedented among security firms; perfectly honest
   by construction. *Families: trust + knowledge (D/G).*
10. **Live platform-status module (P17+P16).** A status/changelog surface fed only by real
    engineering milestones (tests added, docs published, gateway policies changed) — NASA's
    LIVE-module gravity without Qualys's ticker noise. *Families: home + knowledge (A/G).*
11. **Sovereignty-rooted positioning, stated as origin (P11+P12).** For European/African
    buyers, "rooted in Morocco, built for international standards" — without inventing
    hosting claims: [PLACEHOLDER: hosting and data-residency strategy — open founder
    decision]; [PLACEHOLDER: PASSI qualification strategy — open]. Trust pages must speak
    qualification vocabulary only as long-term objectives. *Families: company + audiences +
    industries (F/H/I).*
12. **Crawl-first technical execution (AP1/AP5/AP6/AP10).** SSR semantic HTML everywhere,
    zero interstitials, clean lowercase-hyphen slugs, no UTM on public links, exactly two
    locales — the full anti-pattern list neutralized by construction. *Family: site-wide
    technical (J).*

---

## 5. Appendix — cited URLs (all requested 27 Nov 2026)

**Directly fetched and parsed (HTTP 200, grade F):**
- https://www.crowdstrike.com/en-us/
- https://www.paloaltonetworks.com/ (+ llms.txt: https://www.paloaltonetworks.com/llms.txt)
- https://www.sentinelone.com/robots.txt (routes themselves: Vercel checkpoint 429)
- https://www.zscaler.com/
- https://www.wiz.io/ (+ https://www.wiz.io/sitemap.xml → sitemap-1.xml, sitemap-1-extend.xml, sitemap-cve-1.xml)
- https://www.okta.com/
- https://snyk.io/ and https://snyk.io/fr/
- https://www.cloudflare.com/
- https://www.fortinet.com/
- https://www.darktrace.com/
- https://www.tenable.com/
- https://www.proofpoint.com/ (→ /us)
- https://www.rapid7.com/
- https://www.qualys.com/
- https://stripe.com/ (served /en-hk from HK egress) and https://stripe.com/fr-fr/ (https://stripe.com/fr → 200)
- https://linear.app/
- https://vercel.com/ (+ https://vercel.com/llms.txt)
- https://www.figma.com/
- https://www.superhuman.com/ (→ apex)
- https://attio.com/
- https://ramp.com/
- https://www.bishopfox.com/
- https://www.trailofbits.com/
- https://www.trustwave.com/ (301 → https://www.levelblue.com/)
- https://www.praetorian.com/
- https://www.cobalt.io/
- https://www.intruder.io/
- https://www.sogeti.com/
- https://www.atos.net/ (301 → https://www.atos.ai/?utm_source=atos.net&utm_medium=301)
- https://www.dataprotect.ma/
- https://www.dgssi.gov.ma/
- https://www.yeswehack.com/ (reference fetch; EN/FR hreflang verified)
- https://www.apple.com/
- https://www.ibm.com/design/
- https://www.bang-olufsen.com/en/int
- https://www.nasa.gov/

**Fetched via reader proxy after WAF block (grade R):**
- https://www.nccgroup.com/ (direct fetch: Azure WAF JS challenge, 403)
- https://www.notion.com/ (direct fetch: Vercel edge 403)
- https://orangecyberdefense.com/ (direct fetch: Akamai Access Denied; + https://www.orangecyberdefense.com/ar-ma/ — Maghreb & West Africa, French content)
- https://www.thalesgroup.com/en/worldwide-digital-identity-and-security (redirects to /en/enterprise; direct fetch: Imperva Incapsula noindex shell)
- https://cyber.gouv.fr/ (direct fetch: Imperva Incapsula noindex shell)

**Not verifiable from this environment — substituted (per no-guessing rule):**
- https://www.aesop.com/ (Cloudflare challenge, 403; proxy also blocked) → substituted by Bang & Olufsen
- https://www.mckinsey.com/ (connection refused/timeout incl. proxy) → substituted by NASA

**Internal corroboration (prior fetch study, Nov 2026, `docs/research/01-competitive-benchmark.md`):**
- Used for: adversaries hub (CrowdStrike), Unit42/threatlabz research subdomains, Trust Center
  subdomains, Trail of Bits audit table, Eloqua/UTM link pollution (Fortinet), Trend Micro
  legacy URL example, Cohere trust center, engage-subdomain gating (Check Point).
  All such claims are attributed in-line as "prior internal fetch".

---

*End of document. Research deliverable only — no source-code changes. Functional-pattern
borrowing only; no third-party copy, imagery, logos, or trade dress proposed for reuse.
Open founder decisions remain placeholders and are never answered here.*
