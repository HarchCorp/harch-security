# 02 — Audience and Journey Architecture ("One Brand, Many Doors")

> **Status:** Phase 0 design deliverable — workstream 2 of 6 (audience journeys) of the
> "HARCH SECURITY — world-class digital experience" initiative. Research and writing
> only: no application source modified, nothing pushed, no repos created.
> **Sources of truth:** `docs/00_FOUNDER_CONTEXT.md` (single source of company facts);
> the implemented codebase (`src/`, `prisma/`, `tests/` — 22 automated tests passing:
> 14 unit + 8 integration, verified in repo); prior research
> (`docs/research/01-competitive-benchmark.md`, `docs/research/02-seo-strategy.md`,
> `docs/research/03-information-architecture.md`); external citations verified from
> this sandbox (register in §8.2).
> **Companion workstreams (same batch):** sitemap (defines page families A–J),
> geometry system, localization (EN/FR), SEO, competitor benchmark. This file refers
> to page families at family level; letter assignments here are provisional and must be
> reconciled with the sitemap workstream's canonical letters (see §3.2, §8.3).
> **Honesty rule applied throughout:** Harch Security is development-stage. The
> platform today is internal production infrastructure (stage 1); customer-facing
> functionality is stage 2; commercial products are stage 3. No clients, outcomes,
> certifications, PASSI status, partnerships, pricing or operational statistics exist.
> Every slot where such proof would normally sit is marked `[PLACEHOLDER: …]` — not
> filled, never fabricated.

---

## 1. Method and principles

### 1.1 How audiences were derived

| Input | What it contributed to the audience model |
|---|---|
| `docs/00_FOUNDER_CONTEXT.md` | Who the customer is: organizations buying cybersecurity **outcomes**, not tool or agent access → all journeys end in an organizational conversation, never a signup/trial. Services-first commercial model → buyers are institutional (CISO, GRC, C-suite, procurement), users are operational (SOC, IT ops, AppSec). Stage discipline (1 → 2 → 3) → every journey claim must be stage-honest. |
| Implemented codebase (`src/`, `prisma/`, `tests/`) | The honest proof vocabulary each journey may use: mission/task lifecycle state machine with audited transitions; RBAC; multi-tenant client isolation; Model Gateway (registry, policies, budgets, accounting; mock provider active, GLM connector disabled by default); hash-verified evidence records; human validation gates with separation of duties; report finalization; 22 passing tests; synthetic fixtures only. |
| Prior IA research (`03-information-architecture.md`) | The 12-audience journey map, the "I am a…" quick-entry panel concept, honesty labels (Implemented / In development / Long-term objective) as IA metadata, and the anti-doorway rules this document extends. |
| Competitor benchmark (`01-competitive-benchmark.md`, 46 sites) | What counts as proof per audience category (logo walls vs quantified cases vs published research vs evidence tables); the doorway/fragmentation anti-patterns to forbid; Trail of Bits' evidence-led publication table as the stage-honest reference pattern for a young security company without client references. |
| SEO keyword universe (`02-seo-strategy.md`, 5,000 queries) | Audience tags per keyword cluster (CISO, executive, IT director, developer, researcher, general) and geography tiers (Morocco, Casablanca, France, Belgium, Québec) — used to weight which audiences are *most valuable* to design first. |
| Founder open decisions | The placeholder discipline: first commercial service + pricing, first customer segment, legal structure, hosting/data residency, PASSI strategy, launch date, enterprise contracts are open — journeys must route around them, not invent them (register in §8.1). |

### 1.2 Principles — "one brand, many doors"

1. **One brand, many doors.** A single coherent brand — one voice, one visual
   system (owned by the geometry workstream), one honesty posture, one URL
   architecture — with multiple audience-specific entry points. The audience
   chooses the door; the company behind every door is identical.
2. **Doors are sequencers, not clones.** An audience page *orders and frames*
   shared canonical content (Platform, Trust, Knowledge, Capabilities pages); it
   never duplicates or re-writes it. Deleting any audience page must lose zero
   facts.
3. **Adaptive navigation, not adaptive truth.** Navigation may reorder and
   highlight entry points per audience (session-only preference, no tracking);
   it may never vary a fact, claim or status label per audience.
4. **Honesty labels are journey metadata.** Every content object surfaced on a
   journey carries one of three labels — **Implemented / In development /
   Long-term objective** — so a 16-door experience cannot drift into sounding
   like a 50-person consultancy.
5. **Convergence on the record.** All doors converge on the same canonical
   proof pages: the implemented platform, the trust architecture, the published
   engineering record. Audiences diverge at entry and converge at proof — that
   is what makes many doors one company.
6. **One honest conversion point today.** Every journey's decision stage ends
   at the same exit: *request a conversation* (`/contact`). No demos of
   customer-facing systems that do not exist, no pricing, no "book an
   assessment."
7. **Placeholders are strategy, not weakness.** Slots for reference clients,
   certifications, outcome metrics, pricing and sector proof are designed into
   the journey structure now and filled only when real — the architecture
   anticipates proof without fabricating it.
8. **Bilingual parity is a door.** EN/FR full parity (localization workstream)
   is itself an entry point for francophone Europe and Moroccan public
   institutions — a demonstrated commitment, not a translation afterthought.
9. **No audience micro-sites.** No audience-specific domains, subdomains or
   duplicated page trees; audience-specific *entry pages* only, inside the one
   site (enforced in §3.4).

---

## 2. Audience taxonomy

### 2.1 Primary buyer / user personas

**P1 — CISO / security leadership (CISO, security director, security manager).**

| Field | Content |
|---|---|
| Primary goal | Reduce organizational risk *defensibly*: every claim about security posture must be provable upward (board, auditor, regulator) without heroics. Stretch a small team's coverage. |
| Pains | Vendor claims that cannot be verified; alert/report noise without evidence; audit burden; scarcity and cost of senior security talent (acute in Morocco/regional market); consultant PDFs whose findings die in a drawer. |
| Triggers | Audit or regulatory pressure; incident or near-miss; board-level question; need for independent technical validation; budget cycle; team hiring failure. |
| Decision criteria | Methodology rigor; evidence verifiability per finding; authorization and isolation discipline; human accountability (who signs off); subcontracting/dependency transparency; no uncontrolled data flows. |
| Information needs | How agent operations are governed (state machine, permissions by infrastructure not prompts); what a validated finding looks like (hash, validator, report line); scope/authorization rules; what agents can and cannot do. |
| Objections | "AI-run security is unproven"; "young company, no references"; "model dependency risk"; "what happens when the model is wrong or denied". |
| Success signals (honest, today) | Requests a technical deep-dive; scrutinizes the evidence/validation pages; asks about test coverage and ADR trail; returns to the record. Not yet possible: vendor approval, reference call — [PLACEHOLDER: first reference engagement — none exists]. |

**P2 — SOC & SecOps / IT operations (SOC leads, analysts, IT operations directors).**

| Field | Content |
|---|---|
| Primary goal | Actionable, low-noise findings that survive triage; work that integrates with their tooling and escalation habits; clear accountability when something is wrong. |
| Pains | Scanner noise; findings without reproduction steps or evidence; black-box vendors; yet another dashboard; fear of being *replaced* by automation rather than augmented. |
| Triggers | Assessment or pentest cycle; tooling review; new mandate from CISO; post-incident review. |
| Decision criteria | Report usability (what a finalized report actually contains); evidence per finding; operational discipline of the provider (what happens on model denial — pause, not improvise); future console/API access (stage 2). |
| Information needs | Mission lifecycle states and transitions; reporting contents (validated findings, scope, costs, audit references); operational infrastructure (RBAC, tenant isolation, audit trail); agent permission model. |
| Objections | "AI-generated findings will drown us in false positives"; "drafts from a model are not evidence"; "no console to log into today". |
| Success signals | Follows the reporting/evidence pages in sequence; asks engineering-level questions; asks what the internal console does today (it exists — internal only, synthetic data). |

**P3 — Application security & engineering leaders (AppSec leads, dev managers, CTO-adjacent leaders).**

| Field | Content |
|---|---|
| Primary goal | Ship quickly without a security tax; findings at code level with proof; security work that fits the SDLC instead of ambushing it late-cycle. |
| Pains | Generic scanner output; pen tests delivered after the release train; findings that cannot be reproduced; security teams that do not read code. |
| Triggers | Compliance or customer security questionnaire; incident in a dependency; scale-up hiring round; SOC 2 / ISO pursuit by the company. |
| Decision criteria | Reproducible evidence per finding; DevSecOps fit; how agent access to repos/code is scoped and audited (read-only, in-scope, permissions enforced by infrastructure); engineering credibility of the provider. |
| Information needs | Application-security capability direction; agent permission keys (what agents can and cannot touch); secure code review guidance; the engineering record (ADRs, stack decisions). |
| Objections | "AI code review quality is unproven"; "our IP must not enter a third-party model" ; "no integrations exist yet". |
| Success signals | Reads the ADR trail and guides; follows the developer/engineering journey; asks where the platform boundary sits for future integration. |

**P4 — GRC / compliance officers (compliance managers, DPO-adjacent roles, internal audit).**

| Field | Content |
|---|---|
| Primary goal | Demonstrable compliance artifacts: every control assertion traceable to evidence an auditor can re-verify; regulator-ready documentation. |
| Pains | Evidence scattered across tools and inboxes; consultant assertions that cannot be re-checked; obligation-to-control mapping drudgery; AI-generated content with no provenance. |
| Triggers | Regulatory cycle (DORA, NIS2, GDPR in EU nexus; CNDP / law 09-08 in Morocco); internal audit; certification pursuit (ISO 27001); new engagement onboarding. |
| Decision criteria | Evidence chain (hash at creation, validator decision, final report line); retention and handling policy; authorization records (written scope before action); independence of validation (separation of duties). |
| Information needs | The evidence system mechanics; report finalization flow; authorization discipline; data-protection posture (what may enter the platform, what never does — today: nothing, synthetic only). |
| Objections | "Is AI-derived evidence admissible to an auditor?"; "no certifications yet"; "young company, no audit track record". |
| Success signals | Asks about evidence verifiability and retention; attempts to map the evidence chain onto their control framework; requests the methodology as an operational contract. |

**P5 — C-suite economic buyers (CEO, COO, GM of mid-market organizations; board members).**

| Field | Content |
|---|---|
| Primary goal | Cyber risk in business language; predictable external spend; no surprises (reputational, regulatory); defensible answer to "are we secure?" at the board. |
| Pains | Opaque security spend; jargon; impossible offer comparison; vendors overpromising; difficulty judging whether an AI-native young firm is genius or risk. |
| Triggers | Peer-company incident news; insurer or bank counterparty question; board mandate; digital transformation program; entering a regulated market. |
| Decision criteria | Clarity of what is being bought (an outcome, delivered as a service); accountability (a human validates; separation of duties); stage honesty (what exists vs roadmap); cost model transparency — [PLACEHOLDER: pricing model — open founder decision]. |
| Information needs | What an engagement looks like end-to-end; who is accountable; the company's stage and record; the principles (evidence, oversight, controlled model access). |
| Objections | "Young company"; "why not the established consultancy"; "Morocco-based — can they deliver to our standards"; "no references"; "AI = hype". |
| Success signals | Request framed in risk terms; reads the company stage page and principles; agrees to an exploratory conversation rather than demanding a quote. |

**P6 — Procurement / vendor management (public-sector procurement officers; private vendor-risk managers).**

| Field | Content |
|---|---|
| Primary goal | Compliant, defensible vendor onboarding: legal entity, insurance, liability, data terms, audit rights, references — the checkbox file complete. |
| Pains | Small suppliers create paperwork risk; nothing to check (no certifications, no references, no track record); unclear legal structure; data-residency questions without answers. |
| Triggers | RFP/RFQ or public *appel d'offres* listing cybersecurity services; vendor-risk assessment of a proposed supplier; contract renewal of an incumbent. |
| Decision criteria | Legal entity and ownership — [PLACEHOLDER: legal incorporation/ownership structure — open]; insurance and liability terms — [PLACEHOLDER: enterprise contractual arrangements — open]; data processing terms; audit rights; references — [PLACEHOLDER: none exist]; PASSI or equivalent status — [PLACEHOLDER: PASSI qualification strategy — open]. |
| Information needs | Company facts (HarchCorp parent, Morocco base, stage); data-protection posture; engagement lifecycle; honest statement of what is not yet available. |
| Objections | "No references, no certifications — we cannot pass you through vendor risk"; "unproven supplier"; "data residency unknown". |
| Success signals | Security questionnaire answered with accurate "in development" labels and accepted as *honest*; dialogue about scope boundaries; pre-qualification conversation requested. |

**Composite journeys (persona × vertical).** Primary personas combine with verticals into composite entry points without new pages: e.g. *financial-services CISO* enters via E·ind-FS then follows the CISO journey sequence; *public-sector IT director* enters via E·ind-public then the IT-ops sequence. Composites are a routing concern (the "I am a…" panel may ask role, then context), never a page-multiplication concern — this is the anti-doorway rule §3.4 #3 applied to personas.

### 2.2 Vertical audiences

| Vertical | Drivers & pains | Trigger events | Regulatory context (external, cited — educational only, no compliance claims) | Honest Harch entry angle (real capabilities only) | Proof gaps |
|---|---|---|---|---|---|
| Financial services (banks, insurers, fintech) | Evidence-hungry supervisors; outcome accountability; third-party/ICT risk scrutiny; low tolerance for unverifiable assertions. | Supervisory review; DORA-aligned ICT risk program; audit cycle; incident. | EU DORA — Regulation (EU) 2022/2554 (EUR-Lex, verified §8.2); Morocco: ACAPS supervision (acaps.ma, verified); Bank Al-Maghrib (bam.ma — canonical, not fetched from sandbox). | Authorization-first discipline (written scope before action); hash-verified evidence chain; separation of duties in validation; report finalization. | [PLACEHOLDER: financial-sector references, supervisory recognition — none exist] |
| Industrial / OT & manufacturing | Availability outranks elegance; plant-network caution; OT skill scarcity; fear of intrusive testing. | OT security program start; certification pressure (IEC 62443 programs); plant incident or near-miss. | IEC 62443 series (iec.ch — canonical, not fetched from sandbox). | Scope-first rules (authorization map: what is in/out before anything touches a plant network); pause-and-record posture; vulnerability lifecycle without improvisation. | [PLACEHOLDER: OT engagement references — none exist] |
| Healthcare (providers, medtech, digital health) | Patient-safety = data-safety; conservative buyers; processor obligations; small security teams. | Digital-health program launch; CNDP/GDPR data-protection cycle; certification pursuit. | EU GDPR — Regulation (EU) 2016/679 (EUR-Lex, verified); Morocco CNDP under law 09-08 (cndp.ma, verified). | Data-handling stated first: what may enter the platform, what never does (today: nothing — synthetic fixtures only); tenant isolation; evidence discipline for regulated systems. | [PLACEHOLDER: healthcare references, data-residency commitments — none/open] |
| Telecom & operators | Scale changes arithmetic; regulator scrutiny of resilience; complex estates; model-governance demands. | Network security program; NIS2-era essential-entity obligations (EU nexus); national regulator engagement. | EU NIS2 — Directive (EU) 2022/2555 (EUR-Lex, verified); Morocco ANRT (anrt.ma — canonical, not fetched from sandbox). | Architecture depth (modular monolith, layered review); Model Gateway governance (registry, policies, budgets, accounting; no silent failover — operations pause safely); RBAC/tenant isolation at scale. | [PLACEHOLDER: operator references — none exist] |
| Public sector & critical infrastructure | Procurement rules; bilingual obligations; sovereignty and data questions; long cycles. | Public *appel d'offres* for security services; national cybersecurity strategy alignment; incident mandate. | Morocco DGSSI (dgssi.gov.ma, verified); CNDP (cndp.ma, verified); France PASSI qualification scheme (cyber.gouv.fr, verified) — referenced as market context only. | Bilingual EN/FR parity demonstrated (not claimed); methodology transparency; governance (decision rights, no-failover rule); procurement-appropriate honesty about stage. | [PLACEHOLDER: PASSI strategy, public references, hosting/residency — open] |

**Regional reality — Morocco / Africa and francophone Europe (a door, not a micro-site).**

- **Confirmed facts:** initial geography = Morocco (HQ/operating base); international ambitions = Europe, Middle East, North America (long term); parent = HarchCorp. These may always be stated.
- **Morocco/Africa door:** local presence is real and differentiating (regional talent, timezone, cost, language); Morocco-regulated verticals (finance, telecom, public sector) map to real supervisory bodies (cited above). No pan-African footprint may be implied — [PLACEHOLDER: regional expansion strategy — not defined].
- **Francophone-Europe door:** FR-parity site + francophone buyer journeys serve France, Belgium, Luxembourg, francophone Switzerland, Québec audiences (per keyword universe geo tiers). No EU entity, office, or data-residency commitment may be claimed — [PLACEHOLDER: legal structure; hosting & data-residency strategy — open founder decisions].
- **Rule:** the regional reality is expressed through *entry pages and content emphasis* (E-family vertical pages, FR locale), never through separate domains or duplicated trees.

### 2.3 Lifecycle audiences

| Audience | Goal | What Harch can honestly offer today | Entry content | Success signal | Placeholder |
|---|---|---|---|---|---|
| Candidate talent (engineers, AI/agent engineers, security researchers) | Join an AI-native security builder at the foundation | Real engineering record (ADRs, published docs, tests), real stack, honest stage; no perks theater | Company page; engineering record; knowledge concepts | Reads ADRs; applies/converses via contact routed to careers intent | [PLACEHOLDER: headcount plan, hiring calendar, locations — not defined] |
| Future partners / integrators | Find an integration surface worth building on | Documented platform boundaries (where Harch software ends); Model Gateway as the future integration point with the hardest guarantees | Architecture page; gateway page; integrations direction (labeled long-term objective) | Requests boundary / API-surface discussion | [PLACEHOLDER: partnership program terms — none defined; no partnership claims anywhere] |
| Journalists / analysts | Write accurately about an AI-native security model | A fact sheet grounded in the founder context; the published record; stage-honest answers; no embargoed client news (none exists) | Company page; record; contact | Fact-checks against our published record and finds it accurate | [PLACEHOLDER: press kit, quotes, client stories — none exist] |
| Researchers / academia | Study/verify AI-agent operational security; collaborate | Methodology, ADR trail, concepts (agent security, mission orchestration); transparent validation rules | Knowledge concepts; ADR record; contact | Cites the record; proposes collaboration | [PLACEHOLDER: formal research partnerships — none] |

---

## 3. "One brand, many doors" entry-point architecture

### 3.1 Architecture rules

1. Every audience enters through **one entry page** (F-family audience journey page or E-family vertical page) that sequences canonical content; all deeper pages are shared.
2. The "I am a…" quick-entry panel (header button + dedicated hub page) is the master door: 12+ audience tiles, one click each, session-only reordering of cross-link priorities, no tracking.
3. No audience-specific domains, subdomains, or page trees; no per-locale trees beyond the EN/FR parity pair.
4. All doors converge on canonical proof pages (C-family Platform, D-family Trust, H-family company/record).
5. Every surfaced content object carries its honesty label; the door itself may never upgrade a label.

### 3.2 Page-family contract (A–J — provisional letters, stable semantics)

> **Reconciliation note:** the letters below are working labels for this document.
> The canonical A–J assignment is owned by the parallel sitemap workstream. When it
> lands, only the letter column here changes; the family *roles* are the stable
> contract between the two documents.

| Letter (provisional) | Working name | Role in journeys | Honesty constraint |
|---|---|---|---|
| A | Home / orientation hub | Master door: "I am a…" panel, stage statement, pipeline selector | Always states development-stage preview |
| B | Capabilities (service directions, methodology) | What outcomes are aimed at; how engagements run | Directions labeled In development; methodology is the operational contract |
| C | Platform (architecture, mission management, AI workforce, evidence, validation, Model Gateway, reporting, operational infrastructure) | The proof destination for technical audiences | Each page maps to implemented code; statuses verifiable |
| D | Trust (authorization, human oversight, governance, data protection, model governance, quality) | The proof destination for risk/compliance audiences | Policies stated as implemented design; no certification claims |
| E | Industries (vertical context pages) | Vertical doors; regulatory context (educational, cited) | Sector-specific substance, never boilerplate; no invented references |
| F | Audiences (journey / door pages) | Persona doors that sequence B–H content | Sequencers only; zero duplicated facts (§3.4) |
| G | Knowledge (concepts, guides, glossary) | Organic-landing doors (SEO workstream) and education layer | Substantive definitions only; regulatory terms are context, never compliance claims |
| H | Company / corporate (identity, principles, record, stage) | Convergence page for all journeys; the honest "who is building this" | Only founder-confirmed facts |
| I | Resources (careers intent, press, partner direction, research, docs direction) | Lifecycle-audience doors | Labeled honestly; no openings/press/partners claimed until real |
| J | Contact & legal (conversion + legal skeletons) | The single honest conversion point; legal skeleton pages | Conversation-only CTAs; legal pages marked *in preparation* until verified text |

### 3.3 Audience × stage entry matrix (family-level)

Legend: cells list primary door → secondary door (family letters from §3.2; page types: `hub`, `journey`, `vertical`, `direction`, `concept`, `record`, `contact`).

| Audience | Awareness door | Education door | Evaluation door | Decision door |
|---|---|---|---|---|
| CISO / security leadership | G·concept (AI-native security) | F·journey → C·platform | C·plat-evidence + C·plat-validation + D·trust | J·contact (technical deep-dive) |
| SOC & SecOps / IT ops | G·concept (findings/evidence) | F·journey → C·plat-reporting + C·plat-infra | C·plat-mission + D·trust-oversight | J·contact (technical) |
| AppSec & engineering leaders | G·concept (devsecops) | F·journey → B·cap-appsec + C·plat-workforce | C·plat-architecture + H·record (ADRs) | J·contact (engineering-to-engineering) |
| GRC / compliance officers | G·glossary (DORA/NIS2/GDPR context) | F·journey → D·trust + C·plat-evidence | C·plat-validation + C·plat-reporting | J·contact (compliance-conscious) |
| C-suite economic buyers | G·concept (risk language) | F·journey → B·cap-lifecycle + H·corp-principles | D·trust-oversight + H·corp-stage | J·contact (risk conversation) |
| Procurement | E·vertical or H·corp | H·corp (facts, structure) | D·trust-data + B·cap-methodology | J·contact (pre-qualification) |
| Financial services | E·vertical-FS | F·journey → D·trust-authorization | C·plat-evidence + C·plat-reporting | J·contact |
| Industrial / OT | G·concept (OT security) | E·vertical-OT → D·trust-authorization | B·cap-vuln-mgmt | J·contact (scope-first) |
| Healthcare | E·vertical-health | D·trust-data → F·journey | B·cap-assessments | J·contact (data-handling-first) |
| Telecom & operators | E·vertical-telecom | C·plat-architecture | C·plat-gateway + C·plat-infra | J·contact (architecture) |
| Public sector & critical infra | E·vertical-public | H·corp + D·trust-governance | B·cap-methodology + C·plat-validation | J·contact (procurement-appropriate) |
| Morocco-based organizations | E·vertical pages (regional emphasis) | H·corp (Morocco base, stage) | C·platform + D·trust | J·contact |
| Francophone Europe buyers | A·hub (FR locale) | F·journey (FR) → C/D/G (FR parity) | B·cap-methodology + D·trust | J·contact (FR) |
| Candidate talent | H·corp (who is building this) | H·record (ADRs, docs) | C·plat-architecture + G·concepts | J·contact (careers-intent routing) |
| Future partners | C·plat-architecture | C·plat-gateway | I·res-partners (direction, labeled) | J·contact (partnership-intent) |
| Journalists / analysts | H·corp | H·record | B·cap-methodology | J·contact (press fact-check) |
| Researchers | G·concepts | H·record (ADRs) | D·trust (validation model) | J·contact (collaboration) |

### 3.4 Rules to prevent doorway-page duplication

1. **One fact, one home.** Every fact, capability statement and status label lives on exactly one canonical page (B/C/D/G/H families). Audience and vertical pages may only *link and frame*, never restate verbatim or paraphrase-duplicate.
2. **The deletion test.** An F-family page must pass: deleting it removes no facts from the site — only a sequencing. Vertical (E) pages must contain *sector-specific substance* (drivers, triggers, regulatory context) that exists nowhere else, else they are cut.
3. **No combinatorial doors.** No audience × industry × geography page products (no "pentest for banks in Casablanca" page); routing to combinations is handled by the "I am a…" panel + E-family pages, not URL explosion.
4. **No city+service pages.** Geography appears in content and SEO metadata, not as page multipliers; no fabricated local presence anywhere.
5. **EN/FR is the only permitted pair.** No locale beyond the parity pair; hreflang 1:1; a page without its twin does not publish (parity gate).
6. **Glossary terms must be substantive** (definition + cross-links) or are not published; concept pages explain, glossary entries define — never both.
7. **Cross-link convergence is mandatory** at build time (link-audit): every capability page links ≥2 industries, ≥2 concepts, its Trust counterpart; every vertical page links ≥2 capabilities, ≥1 concept, ≥1 glossary term; every audience page links step-by-step across families.
8. **Labels travel with links.** Honesty status chips render in nav cards, journey steps and footer links — a visitor cannot meet an unlabeled claim anywhere.
9. **Reserved ≠ published.** Future page paths may be reserved by the sitemap workstream but never emitted to sitemap.xml until real content exists.
10. **Duplication audit is a gate.** Each wave closes only after a duplicate-content audit (near-duplicate detection across F/E pages) passes; doorway pages found are cut, and the cut is recorded.

---

## 4. Journey blueprints — the 6 most valuable audiences

**Selection rationale.** Chosen for near-term value under Morocco-first, services-first, development-stage reality: (1) CISO — the technical champion every service sale needs; (2) GRC/compliance officer — the gatekeeper in the regulated verticals most likely to engage an evidence-first newcomer; (3) C-suite economic buyer — the services-first model's decision authority; (4) SOC & SecOps lead — the future consumer of delivered outcomes; (5) financial-services security leadership — the most evidence-demanding vertical; (6) public-sector/critical-infrastructure decision-maker — the Morocco procurement + francophone reality. AppSec/engineering and procurement journeys are specified in §2/§3/§7 and are next in line for full blueprints.

**Global stage-honesty baseline (applies to every blueprint).** Today: no commercial services in operation; the platform is internal production infrastructure; the Model Gateway runs a controlled mock provider in development (GLM connector disabled by default pending contractual validation); all interactive modules use clearly-labeled **synthetic data**; every proof slot for clients/outcomes/certifications is `[PLACEHOLDER]`; onboarding and advocacy stages describe *design intent* labeled In development / Long-term objective — never current capability.

**Stage definitions (development-stage semantics).** The seven stages are used consistently across all blueprints; in a development-stage context their meaning shifts deliberately:

| Stage | Normal meaning | Development-stage meaning used here |
|---|---|---|
| Awareness | Discover the vendor | Discover the *model* (AI-agent security operations with human validation) via concepts and the record |
| Education | Learn the offer | Learn the architecture: state machine, permissions, evidence, validation — all implemented |
| Evaluation | Compare vendors | Compare *operating models*: evidence-first vs PDF-first, gateway governance vs black-box AI |
| Validation | Check references/certs | Inspect the verifiable substitute: published record, tests, ADRs, honest labels |
| Decision | Purchase | Request a conversation — the only honest conversion that exists today |
| Onboarding | Deployment | Stage-2 design intent, labeled In development; describes what onboarding is *designed* to be |
| Advocacy / expansion | References, upsell | Honest expansion of scrutiny: invited inspection of the record; proof slots held open as placeholders |

### 4.1 CISO / security leadership

| Stage | Content required | Interactive module | Proof artifact | Conversion action | Stage-honesty note |
|---|---|---|---|---|---|
| Awareness | Concepts: AI-native security operations, mission orchestration, agent security (G·concept); POV: "security claims you can verify" | "I am a…" panel (A·hub) | Published engineering record (H·record: docs + ADRs) | Enter the CISO journey (F) | Implemented record exists; no outcome claims |
| Education | C·plat-mission (state machine), C·plat-workforce (permissions by infrastructure), C·plat-validation (gates) | Pipeline stage selector on A·hub (implemented) | 22 automated tests (14 unit + 8 integration) as engineering discipline signal | Read the evidence system page | All claims map to implemented code |
| Evaluation | B·cap-methodology (six phases with enforcement); capability directions with labels | Evidence hash-verification explorer (proposed, synthetic data) | ADR-005 model-gateway decision trail | Compare vs incumbent practice via G·concepts | "In development" labels on capability directions |
| Validation | D·trust-oversight + D·trust-governance; validation rules (separation of duties in code) | "Follow one finding" trace: observation → evidence → hash → validator → report line (proposed, synthetic) | Test inventory + ADR trail | Request technical deep-dive (J·contact) | Validation model is implemented (internal); no external audits yet |
| Decision | B·cap-lifecycle (what an engagement looks like); D·trust-authorization | — (contract-level clarity, no gimmick) | [PLACEHOLDER: first reference engagement — none exists] | Request a conversation (J·contact) — the only honest CTA today | No pricing, no SOWs, no demo bookings [PLACEHOLDER: first commercial service + pricing] |
| Onboarding | (Stage 2 design intent) mission setup with written scope; tenant provisioning; evidence-stream access — labeled In development | Mock mission-setup walkthrough (proposed, synthetic) | [PLACEHOLDER: enterprise contractual arrangements — open] | Pre-engagement dialogue; scope-boundary discussion | No customer-facing functionality exists today |
| Advocacy / expansion | H·record updates; G·knowledge contributions | — | [PLACEHOLDER: reference call, case study — none] | Invite scrutiny of the published record | No testimonials/case studies until real engagements exist |

### 4.2 GRC / compliance officer

| Stage | Content required | Interactive module | Proof artifact | Conversion action | Stage-honesty note |
|---|---|---|---|---|---|
| Awareness | G·glossary: DORA (Reg. (EU) 2022/2554), NIS2 (Dir. (EU) 2022/2555), GDPR (Reg. (EU) 2016/679) — educational context only; Morocco: CNDP/law 09-08, DGSSI (cited §8.2) | — | Citations to primary sources (EUR-Lex, regulator sites) | Enter the GRC journey (F) | Regulatory content is context, never "we are compliant/DORA-ready" claims |
| Education | C·plat-evidence (hash at creation), C·plat-reporting (finalization flow), D·trust-authorization (written scope before action) | Report anatomy walkthrough: hover a finalized report section, see the evidence behind each finding (proposed, synthetic) | Report finalization flow documented (implemented internally) | Read the evidence system page | Report contents = implemented behavior of the internal system |
| Evaluation | D·trust-data (what may enter, what never does — today nothing real; synthetic only); evidence chain mapping to control frameworks | Chain-of-custody viewer: evidence → hash → validator → final report (proposed, synthetic) | Methodology as operational contract (B·cap-methodology) | Map the evidence chain onto their framework | No ISO/SOC 2 certifications [PLACEHOLDER: certification strategy — open] |
| Validation | C·plat-validation (separation of duties); D·trust-governance (decision rights) | — | Validation rules published as code-enforced rules | Request compliance-conscious conversation (J·contact) | Independent validation is a design principle; no external attestation yet |
| Decision | Engagement lifecycle + authorization records as auditable artifacts | — | [PLACEHOLDER: audit-reference engagement — none] | Request a conversation (J·contact) | No compliance outcome promises |
| Onboarding | (Stage 2 design intent) evidence export, retention policy, audit access — labeled In development | — | [PLACEHOLDER: retention/hosting/data-residency strategy — open founder decision] | Pre-engagement dialogue | Data-residency cannot be promised today |
| Advocacy / expansion | Co-published methodology notes; G·knowledge | — | [PLACEHOLDER: named compliance reference — none] | — | Advocacy = transparency, not claims |

### 4.3 C-suite economic buyer

| Stage | Content required | Interactive module | Proof artifact | Conversion action | Stage-honesty note |
|---|---|---|---|---|---|
| Awareness | G·concepts in risk language (attack surface, cyber risk quantification); peers' incident economics | Pipeline stage selector (A·hub, implemented) | The honest stage statement itself (rare in market) | Enter the business-leaders journey (F) | Stage honesty doubles as a differentiator and a filter for the right buyers |
| Education | B·cap-lifecycle (engagement end-to-end); H·corp-principles (non-negotiables); H·corp-stage | — | H·record (published decisions) | Read the principles | No invented team size, offices or funding facts |
| Evaluation | What an outcome costs — [PLACEHOLDER: pricing model — open]; what is NOT for sale today (products = stage 3) | — | Services-first commercial model stated plainly | Compare on honesty axis via G·concepts | No pricing anywhere [PLACEHOLDER: first commercial service + pricing] |
| Validation | D·trust-oversight (who is accountable: humans validate); D·trust-governance | — | Separation-of-duties validation model (implemented design) | Ask the accountability question and find the answer published | Accountability story is real; track record is not |
| Decision | J·contact framing: risk conversation, not sales cycle | — | [PLACEHOLDER: reference clients — none] | Request a conversation about future engagements | The only honest decision action today |
| Onboarding | (Stage 2 design intent) engagement governance, reporting cadence — labeled In development | — | [PLACEHOLDER: enterprise contractual arrangements — open] | — | No SLAs may be quoted |
| Advocacy / expansion | — | — | [PLACEHOLDER: outcome metrics, case study — none] | — | Advocacy not yet claimable |

### 4.4 SOC & SecOps / IT operations lead

| Stage | Content required | Interactive module | Proof artifact | Conversion action | Stage-honesty note |
|---|---|---|---|---|---|
| Awareness | G·concepts: findings without evidence; report graveyards; alert noise | "I am a…" panel | — | Enter the SecOps journey (F) | Empathy content only; no product claims |
| Education | C·plat-mission (lifecycle states + audited transitions); C·plat-reporting (what a finalized report contains); C·plat-infra (RBAC, tenant isolation, audit trail) | Report anatomy walkthrough (proposed, synthetic) | Console exists internally (mission/gateway/audit views) — stated as internal, synthetic data | Read reporting page | Internal console ≠ customer-facing functionality |
| Evaluation | Evidence per finding; triage-grade reproduction discipline | "Follow one finding" trace (proposed, synthetic) | Evidence records hashed at creation (implemented) | Compare vs scanner-output habits (G·concepts) | No claims about volume/MTTR — none measured [PLACEHOLDER: operational statistics] |
| Validation | C·plat-gateway (mock provider active): policy evaluation, budget check, denial → operations pause safely | Model Gateway policy evaluator with mock provider (proposed, synthetic) | Gateway behavior = implemented code (mock provider) | Request technical conversation (J·contact) | "Runs on GLM in production" is NOT claimable; connector disabled by default pending contractual validation |
| Decision | What the future service consumption looks like (stage 2 console/API direction) | — | [PLACEHOLDER: SLA/EBN — none exist] | Request a conversation | No SLAs, no uptime claims |
| Onboarding | (Stage 2 design intent) finding triage access, evidence links, escalation paths — labeled In development | Mock finding-triage console view (proposed, synthetic) | — | Pre-engagement dialogue | Clearly labeled synthetic data in every module |
| Advocacy / expansion | I·res engineering log readership; G·guides (secure code review basics) | — | — | — | Honest advocacy = engaging with the engineering record |

### 4.5 Financial-services security & resilience leadership

| Stage | Content required | Interactive module | Proof artifact | Conversion action | Stage-honesty note |
|---|---|---|---|---|---|
| Awareness | E·vertical-FS: sector drivers, supervisory context (DORA/NIS2/ACAPS cited — educational) | — | Primary-source citations (§8.2) | Enter FS journey (F or E·vertical) | No "DORA-ready/NIS2-ready" claims — compliance is the client's obligation; we provide evidence discipline |
| Education | D·trust-authorization (no mission without written authorization & scope); C·plat-evidence; B·cap-methodology | Chain-of-custody viewer (proposed, synthetic) | Evidence system design (implemented internally) | Read authorization page | Authorization discipline = implemented design principle |
| Evaluation | Mapping the evidence chain to ICT-risk/third-party-risk artifacts | Authorization scope map: toggle assets in/out of authorized scope (proposed, synthetic) | — | Compare via G·glossary context | No financial clients [PLACEHOLDER: FS references — none] |
| Validation | C·plat-validation + C·plat-reporting; regulatory-context table (educational) | Evidence hash-verification explorer (proposed, synthetic) | 22-test engineering discipline; ADR trail | Request compliance-conscious conversation (J·contact) | No supervisory recognition exists or is implied |
| Decision | Engagement shape for regulated environments | — | [PLACEHOLDER: FS reference engagement — none] | Request a conversation | — |
| Onboarding | (Stage 2 design intent) evidence retention, audit access, isolation guarantees in contractual form | — | [PLACEHOLDER: enterprise contractual arrangements; data-residency strategy — open] | Pre-engagement dialogue | Residency/SLAs cannot be promised [PLACEHOLDER] |
| Advocacy / expansion | — | — | [PLACEHOLDER: named FS reference — none] | — | — |

### 4.6 Public-sector / critical-infrastructure decision-maker

| Stage | Content required | Interactive module | Proof artifact | Conversion action | Stage-honesty note |
|---|---|---|---|---|---|
| Awareness | E·vertical-public: procurement-appropriate expectations; DGSSI/CNDP/PASSI context (cited, educational) | Bilingual parity switch (proposed): flip EN↔FR mid-page, zero content gap — the commitment demonstrated, not claimed | Cited regulator sources (§8.2) | Enter the public-sector journey (E·vertical) | PASSI is *market context*, never a claim [PLACEHOLDER: PASSI qualification strategy — open] |
| Education | D·trust-governance (decision rights, no-failover rule); B·cap-methodology; H·corp (Morocco base, HarchCorp parent, stage) | — | FR parity as demonstrated artifact | Read the methodology | Founder-confirmed facts only |
| Evaluation | Authorization scope map (proposed, synthetic); procurement-compatible engagement framing | Model Gateway policy evaluator (mock, synthetic): watch denial → pause safely | No-failover rule = implemented design policy | Compare on transparency of stage | — |
| Validation | C·plat-validation (separation of duties); C·plat-evidence | — | Engineering record | Request procurement-appropriate contact (J·contact) | No certifications, no public references exist |
| Decision | J·contact framing: honest first step for public buyers | — | [PLACEHOLDER: public-sector references — none] | Request a conversation | No invented local offices beyond Morocco base |
| Onboarding | (Stage 2 design intent) public-procurement-compatible engagement | — | [PLACEHOLDER: legal structure; enterprise contracts — open] | Pre-qualification dialogue | — |
| Advocacy / expansion | Transparent record as public good (published docs, ADRs) | — | — | — | — |

---

**Honest journey measurement (constraints for the analytics/SEO workstreams).** Journeys are measured without surveillance, consistent with the no-tracking adaptivity rule (§1.2 #3): aggregate, cookieless analytics only; no per-visitor profiling; session-only audience preference is never persisted. Honest KPI set per stage — awareness: organic entries to G-family doors by audience tag; education: module engagement (interactions per visit, e.g. pipeline selector, hash explorer); evaluation: cross-family convergence (F → C/D page-pair completion); validation: record-page depth (ADR/evidence page reads per journey); decision: `/contact` conversations requested *with declared audience intent* (a routing field on the contact form — the single permitted personal data point, volunteered); onboarding/advocacy: not measurable yet — placeholder slots, no vanity metrics, no invented funnel numbers. Funnel reporting may only describe observed aggregate behavior, never projected conversion rates [PLACEHOLDER: baseline metrics — none exist until traffic exists].

---

## 5. Messaging angle library

### 5.1 Positioning hooks by persona (working copy — every hook anchored to a real capability)

| Persona | Working hook | Real-capability anchor | Honesty guard |
|---|---|---|---|
| CISO | "Security claims you can check: every finding hashed at creation, validated by a human gate — or it does not ship." | Hash-verified evidence records; human validation gates; separation of duties | No outcome metrics; validation is internal today |
| CISO | "Our AI workforce has permission keys, not prompt promises — infrastructure decides what an agent may do." | Agent permissions enforced by infrastructure, never by prompts; RBAC | — |
| SOC & SecOps | "Findings that survive triage: evidence, scope, and audit references attached to every line of a finalized report." | Report finalization flow; evidence chain; mission lifecycle states | No MTTR/volume claims [PLACEHOLDER: operational statistics] |
| SOC & SecOps | "When the model is denied, we do not improvise: operations pause safely." | Model Gateway: policies, budgets, accounting; no automatic failover | Mock provider in development; no production GLM calls |
| AppSec & engineering | "Agents that read your code in scope, read-only, and leave an evidence trail — the ADRs that prove we think this way are public." | Scoped agent access; evidence records; published ADR trail | No integrations yet (stage 2/3) |
| GRC / compliance | "Evidence your auditor can re-verify: created hashed, attributed, finalized — an evidence chain, not a PDF." | Evidence system; report finalization; authorization records | No certification claims [PLACEHOLDER: certification strategy] |
| C-suite | "You buy an outcome, delivered as a service, validated by humans who sign their names." | Services-first commercial model; human validation; separation of duties | No pricing [PLACEHOLDER: first service + pricing] |
| C-suite | "We publish what does not exist yet. That is the cheapest risk decision you will make this year." | Stage discipline: labels Implemented / In development / Long-term objective | Stage honesty framed as filter, not apology |
| Procurement | "Ask us the hard questions — our answers carry status labels, including 'not yet'." | Honesty labels; published record; engagement lifecycle | Legal/insurance terms [PLACEHOLDER: legal structure; enterprise contracts] |
| Financial services | "Written scope before any action; every finding traceable to a hash; every report finalized through a validation gate." | Authorization discipline; evidence system; validation | No DORA/NIS2 compliance claims — context only |
| Industrial / OT | "Boundaries drawn before anything touches your plant network — in-scope, out-of-scope, in writing." | Authorization/scope model; pause-and-record posture | No OT references exist |
| Healthcare | "State what never enters the platform: today, no real data at all — synthetic fixtures only, by design." | Synthetic-only data policy; tenant isolation; data-protection posture | No HIPAA/GDPR compliance claims |
| Telecom & operators | "One road to any model: a Harch-owned gateway with registry, policies, budgets — and no silent failover." | Model Gateway governance; RBAC; multi-tenant isolation | GLM connector disabled by default pending contractual validation |
| Public sector | "One record, two languages: full EN/FR parity — because procurement-grade trust starts with parity." | Bilingual parity (localization workstream); governance transparency | PASSI: context only [PLACEHOLDER: qualification strategy] |
| Morocco-based orgs | "A security workforce built in Morocco, for organizations that answer to Moroccan and international standards alike." | Confirmed Morocco base; real regional talent; founder-confirmed ambition | No pan-African footprint implied |
| Francophone Europe | "La même rigueur, en français — un enregistrement honnête, bilingue par construction." | FR parity; same honest record | No EU entity claimed [PLACEHOLDER: legal structure] |
| Candidate talent | "Build agent infrastructure where the agents' permissions are enforced by the platform, not the prompt." | Real stack (Prisma ORM, gateway, state machine, 22 tests); ADRs | [PLACEHOLDER: hiring plan] |
| Future partners | "Study the boundary before the partnership: where Harch software ends is documented." | Architecture pages; gateway as future integration point | No partnership claims anywhere |
| Journalists / analysts | "The facts, with status labels — including what does not exist yet." | Published record; founder context | No press-kit fabrications |

### 5.2 Banned-claims list (absolute — enforced at content review)

1. No named or anonymous **clients, references, case studies, testimonials, or "trusted by" statements** — none exist.
2. No **outcome metrics** (risk reduced by X%, MTTR, findings counts, coverage stats) — nothing measured commercially.
3. No **certifications or attestations** (ISO 27001, SOC 2, PASSI, CREST, anything) — none held; PASSI is open strategy.
4. No **partnerships or integrations** (model providers, clouds, GSIs) — none exist; GLM-first is *subject to contractual validation*.
5. No **pricing, packaging, "starting at" figures, or ROI calculators** — first commercial service and pricing are open founder decisions.
6. No **production AI activation claims** — development environment uses a controlled mock provider; GLM connector disabled by default.
7. No **failover/availability claims** beyond the implemented policy: *no automatic failover; operations pause safely*.
8. No **data-residency or hosting commitments** — strategy is an open founder decision.
9. No **team-size, headcount, office-network, funding or revenue claims** — not defined in the founder context.
10. No **compliance-readiness claims** ("DORA-ready", "NIS2-ready", "GDPR-compliant") — regulatory references are educational context only.
11. No **product availability claims** — commercial products are stage 3; customer-facing functionality is stage 2 (both labeled).
12. No **agentic-autonomy theater** ("fully autonomous", "self-driving SOC") — model outputs are drafts until human validation.
13. No **launch-date or availability-date statements** — commercial launch date is open.
14. No **fabricated local presence** — Morocco base is the only confirmed geography.
15. No **comparative disparagement** of named competitors — benchmark insights inform design, never public claims.

### 5.3 Approved capability vocabulary (the only capability hooks messaging may use)

AI-agent operational workforce inside the Harch Platform (permissions enforced by infrastructure, never prompts) · task/mission lifecycle state machine with audited transitions · RBAC · multi-tenant client isolation · Model Gateway with registry, policies, budgets, accounting · GLM-first intelligence foundation through a Harch-owned gateway, subject to contractual validation (mock provider in development) · no uncontrolled model switching · no automatic failover — operations pause safely · hash-verified, traceable evidence records · human validation gates with separation of duties · report finalization flow · services-first commercial model (stage 1 internal → stage 2 customer-facing → stage 3 products) · 22 automated tests · synthetic fixtures only · EN/FR parity.

---

## 6. Objection-handling matrix

| # | Objection | Honest response pattern | Supporting content artifacts |
|---|---|---|---|
| 1 | "AI-run security is unproven" | Agree on the market, differ on the mechanism: outputs are drafts until a human gate validates; permissions are enforced by infrastructure, not prompts; the operational workforce is governed by a state machine with audited transitions. Then show the validation rules. | C·plat-validation; C·plat-workforce; D·trust-oversight; G·concept agent-security |
| 2 | "You're a young company with no reference clients" | Concede fully — no references exist; show what exists instead: the published engineering record, the implemented platform, the honesty ledger. Offer scrutiny as the substitute for references. | H·corp-stage; H·record; C·platform pages |
| 3 | "Morocco-based — can you serve us?" | State facts: initial operating geography Morocco; international ambition (Europe, Middle East, North America) is long-term and labeled as such; delivery model and hosting strategy are open decisions we will scope honestly in conversation. | H·corp; D·trust-data; [PLACEHOLDER: hosting/data-residency] |
| 4 | "AI model risk — what if the model is wrong or unavailable?" | Wrong: nothing ships without human validation (drafts by default). Unavailable: no automatic failover — operations pause safely; budgets and accounting make usage inspectable. | C·plat-validation; C·plat-gateway; D·trust-governance |
| 5 | "Model dependency / lock-in on one provider" | Controlled independence by design: a Harch-owned gateway abstraction; GLM-first subject to contractual validation; no uncontrolled switching; alternative providers explicitly not selected yet. | C·plat-gateway; H·record ADR-005 |
| 6 | "Is AI-generated evidence admissible/trustworthy?" | Evidence is not "AI output": records are hashed at creation, attributed, and finalized through a validation gate with separation of duties — a chain your auditor can re-verify. | C·plat-evidence; C·plat-reporting; G·concept evidence-chain |
| 7 | "Where does our data go?" | Today: nothing real enters the platform — synthetic fixtures only, by design. Data-handling rules (what may enter, what never does) are published; residency/retention commitments are an open decision, stated as such. | D·trust-data; [PLACEHOLDER: hosting/data-residency] |
| 8 | "Why not the established consultancy/MSSP?" | Trade: scale and references (they win) versus verifiable evidence, agent leverage, and honest stage (we offer). If you need certifications and references today, we will say so. | B·cap-methodology; H·corp-principles |
| 9 | "No certifications (PASSI/ISO/SOC 2)" | Concede: none held; strategy is an open founder decision, honestly labeled. What is verifiable today: the validation model, isolation architecture, and engineering record. | D·trust pages; H·record; [PLACEHOLDER: PASSI strategy] |
| 10 | "Nothing to buy — no product, no pricing" | Correct and deliberate: services-first model in development; first commercial service and pricing are founder decisions not yet made. The honest action today is a conversation about whether our direction fits your roadmap. | B·cap-lifecycle; H·corp-stage; J·contact |

---

## 7. Journey-to-sitemap mapping table

> Feeds the parallel sitemap workstream. Letters per §3.2 (provisional); page types
> are the suggested canonical set. Cells: `Family·page-type`. All audiences'
> decision stage lands on J·contact today; onboarding/advocacy map to stage-2/3
> families labeled In development / Long-term objective.

| Audience | Awareness | Education | Evaluation | Validation | Decision | Onboarding (stage 2) | Advocacy / expansion |
|---|---|---|---|---|---|---|---|
| CISO / security leadership | G·concept + A·hub | F·journey → C·plat-mission / plat-workforce | C·plat-evidence + C·plat-validation | D·trust-oversight + C·plat-gateway | J·contact | B·cap-lifecycle + C·plat-infra (labeled) | H·record + G·knowledge |
| SOC & SecOps / IT ops | G·concept | F·journey → C·plat-reporting / plat-infra | C·plat-mission + D·trust-oversight | C·plat-gateway (mock evaluator) | J·contact | C·plat-reporting + I·res-docs (labeled) | I·res-eng-log + G·guide |
| GRC / compliance | G·glossary (cited context) | F·journey → D·trust + C·plat-evidence | C·plat-validation + C·plat-reporting | C·plat-evidence + D·trust-governance | J·contact | D·trust-data + C·plat-reporting (labeled) | G·knowledge |
| C-suite economic buyer | G·concept (risk language) | F·journey → B·cap-lifecycle + H·corp-principles | D·trust-oversight + H·corp-stage | D·trust-governance | J·contact | B·cap-lifecycle (labeled) | H·corp-stage updates |
| Financial services | E·ind-FS | F·journey → D·trust-authorization | C·plat-evidence + C·plat-reporting | C·plat-validation + D·trust-data | J·contact | D·trust-authorization (labeled) | [reserved: E·ind-FS case slots — placeholders only] |
| Public sector / critical infra | E·ind-public | D·trust-governance + H·corp | B·cap-methodology + C·plat-validation | C·plat-evidence + H·record | J·contact | D·trust-governance (labeled) | H·record |
| AppSec & engineering leaders | G·concept (devsecops) | F·journey → B·cap-appsec + C·plat-workforce | C·plat-architecture + H·record | C·plat-evidence | J·contact | B·cap-appsec (labeled) | G·guide + I·res-docs |
| Procurement | H·corp | H·corp-record + D·trust-data | B·cap-methodology | D·trust-governance | J·contact | [reserved: contractual terms page — placeholder] | — |
| Verticals (OT, healthcare, telecom) | E·ind-{ot,health,telecom} | G·concept + D·trust | B·cap-direction + C·plat-infra | C·plat-validation | J·contact | D·trust-{authorization,data} (labeled) | [reserved] |
| Lifecycle (talent, partners, press, research) | H·corp / C·plat-architecture | H·record | C·plat-gateway / D·trust | H·record | J·contact (intent-routed) | I·res-{careers,partners} (labeled) | I·res-{press,research} |

---

## 8. Registers

### 8.1 Open placeholder register (founder decisions gating journey content)

| Placeholder | Blocks | Appears in |
|---|---|---|
| [PLACEHOLDER: first commercial service + initial pricing] | Any pricing, packaging, ROI or "buy" content | §4 all blueprints (decision), §5.2 #5 |
| [PLACEHOLDER: final first customer segment] | Segment-priority ordering of journeys; which vertical gets the first full case slots | §4 selection rationale, §7 |
| [PLACEHOLDER: legal incorporation & ownership structure] | Procurement questionnaire answers; corporate facts beyond HarchCorp parent | §2.1 P6, §4.6, §7 |
| [PLACEHOLDER: hosting & data-residency strategy] | Data-handling commitments; residency claims for EU/public buyers | §2.2, §4.2, §4.5, §6 #7 |
| [PLACEHOLDER: PASSI qualification strategy] | Any French public-market qualification content | §2.2, §4.6, §6 #9 |
| [PLACEHOLDER: commercial launch date] | Any availability dates, countdowns, "coming Q_ " statements | §5.2 #13 |
| [PLACEHOLDER: enterprise contractual arrangements (SLAs, liability, insurance)] | Onboarding-stage content depth; procurement gates | §2.1 P6, §4.1–4.6 onboarding, §6 #10 |
| [PLACEHOLDER: references / outcome metrics / certifications] | All advocacy-stage proof slots; "trusted by" anything | Every blueprint's advocacy row |

### 8.2 External citation register (fetched from this sandbox, 200/202 = reachable)

| Fact | Source | Status |
|---|---|---|
| DORA — Regulation (EU) 2022/2554 (financial-sector ICT risk; vertical context) | https://eur-lex.europa.eu/eli/reg/2022/2554/oj | reachable (202) |
| NIS2 — Directive (EU) 2022/2555 (essential entities incl. telecom; context) | https://eur-lex.europa.eu/eli/dir/2022/2555/oj | reachable (202) |
| GDPR — Regulation (EU) 2016/679 (healthcare/processing context) | https://eur-lex.europa.eu/eli/reg/2016/679/oj | reachable (202) |
| PASSI — French qualified-products-and-services scheme (market context only) | https://www.cyber.gouv.fr/en/products-and-services-qualified-passi | reachable (200) |
| Morocco DGSSI — national information-systems security directorate | https://www.dgssi.gov.ma/fr | reachable (200) |
| Morocco CNDP — data-protection commission (law 09-08) | https://www.cndp.ma | reachable (200) |
| Morocco ACAPS — insurance & social-welfare supervisory authority | https://www.acaps.ma | reachable (200) |
| Bank Al-Maghrib (Morocco central bank) | https://www.bam.ma | canonical; not reachable from sandbox (000) |
| Morocco ANRT — telecom regulator | https://www.anrt.ma | canonical; not reachable from sandbox (000) |
| HIPAA (US, long-term context only) | https://www.hhs.gov/hipaa/index.html | canonical; bot-gated (403) |
| IEC 62443 (OT/industrial security standards series) | https://www.iec.ch | canonical; bot-gated (403) |

All other facts in this document are internal (founder context + codebase) — no other external claims are made; no estimates were needed or used.

### 8.3 Reconciliation notes for parallel workstreams

- **Sitemap (Task 3):** owns the canonical A–J family letters; this document's §3.2 letters are provisional. The §7 mapping table and §3.3 matrix should be re-lettered, not re-reasoned, on reconciliation. Suggested page-type vocabulary to adopt: `hub, journey, vertical, direction, methodology, plat-*, trust-*, concept, guide, glossary, corp-*, record, res-*, contact, legal`.
- **Localization (Task 5):** FR parity is load-bearing in §4.6 (public sector) and the francophone-Europe door (§2.2); the bilingual-parity switch is a journey module, not only a site feature. Parity gate must precede any FR journey page publication.
- **SEO (Task 6):** audience tags from the keyword universe (CISO, executive, IT director, developer, researcher, general) already align with §2 taxonomy rows; the G-family concept/glossary doors are the organic-landing layer for awareness stages.
- **Geometry system (Task 4):** journey modules needing designed components: "I am a…" panel, pipeline stage selector, evidence hash explorer, gateway policy evaluator, report anatomy walkthrough, authorization scope map, chain-of-custody viewer, bilingual parity switch — all interactive modules must render a visible `SYNTHETIC DATA` state when active.
- **Competitor benchmark (Task 1):** the "what counts as proof" pattern (evidence-led vs logo-led) informs §4 proof-artifact columns; no competitive claims leak into public content (§5.2 #15).

*End of document — 02_audience-journeys.md*
