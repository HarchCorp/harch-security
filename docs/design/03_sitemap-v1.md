# 03 — Sitemap v1 (Site Architecture, 200-Page Ceiling)

> **Initiative:** HARCH SECURITY — world-class digital experience. Phase 0 deliverable (workstream 3 of 6).
> **Status:** research + writing only. No application source modified. No repos created, nothing pushed.
> **Inputs:** `docs/00_FOUNDER_CONTEXT.md` (single source of truth), prior research
> (`docs/research/01–08`, `data/seo/sitemap-plan.csv`), implemented platform facts only.
> **Supersedes** the EN-at-root routing convention of earlier research: this map mandates explicit
> `/en/` + `/fr/` prefixes for BOTH languages.
> **Honesty rule:** every page carries one status label — `Implemented` / `In development` /
> `Long-term objective`. No invented clients, awards, certifications, PASSI status, partnerships,
> metrics, case studies, testimonials. Founder open decisions stay open, marked `[PLACEHOLDER: …]`.

---

## 1. IA principles

| # | Principle | Enforcement |
|---|---|---|
| P1 | **One brand, many doors.** One voice, one visual system, one URL tree. Audiences and industries are entry angles into shared content, never separate microsites or cloned pages. | Single global header/footer component; audience pages *sequence* shared pages via links, they do not copy them. |
| P2 | **Every page justifies existence.** Each page has a distinct substantive purpose, a primary audience, a keyword cluster, and **at least one required interactive element** — all four recorded per row in the inventory. | A page failing any of the four fields is cut at review; the CSV is the audit instrument. |
| P3 | **No near-duplicate doorway pages.** One page per concept; capability pages must differ in workflow, scope and evidence, not adjectives. | Content review compares adjacent pages pairwise; glossary terms publish only with a substantive (200+ word) definition and cross-links. |
| P4 | **No fake geo-location pages.** No "city + service" pages, no invented local offices, no local phone numbers. Regional hubs exist only where a page can carry real local substance (Morocco = real operating base). | Regional family H limited to 5 pages; city-level pages forbidden by rule. |
| P5 | **EN/FR full parity from day one.** A page publishes in both languages or not at all (parity gate); FR is never an afterthought — for public institutions and francophone buyers it is a core signal. | Build gate: `published` requires both locales complete; hreflang 1:1 emitted per page. |
| P6 | **Explicit locale prefixes for BOTH languages.** EN lives at `/en/…`, FR at `/fr/…`. No default-locale ambiguity: the bare root `/` is a redirect, never content. | Root = 302 language-negotiated redirect; no canonical at `/`. |
| P7 | **Honesty labels are IA metadata.** Status chips (`Implemented` / `In development` / `Long-term objective`) appear on every page and in every nav card; interactive explorations are labeled *illustrative — synthetic data only*. | `StatusChip` vocabulary site-wide; a page cannot ship without a label. |
| P8 | **Depth discipline.** Max 3 segments after the locale prefix (`/{locale}/{family}/{page}` typical; `/{locale}/{family}/{section}/{page}` allowed at ceiling). No IDs, no dates, no verbs in slugs. | Breadcrumbs double as depth police: four crumbs ⇒ URL too deep ⇒ restructure. |
| P9 | **Reserved ≠ published.** Placeholder and reserved paths (wave 4) claim URLs to prevent collisions, but never appear in `sitemap.xml` until real substance exists and the blocking founder decision is resolved. | sitemap.xml generated only from published pages, both locales. |
| P10 | **Dynamic collections are not counted.** Newsroom articles, careers role pages, research notes, and glossary long tail beyond the 48 mapped terms are runtime content, not static sitemap rows — they publish only when real items exist. | Static inventory = 187 rows; ceiling respected with headroom (200 − 187 = 13). |

---

## 2. Page-family taxonomy A–J

| Code | Family | Scope | Hub | Honesty posture |
|---|---|---|---|---|
| **A** | Brand & Home | Identity, manifesto, company, careers, newsroom | A-01 | Manifesto may claim direction, never operations |
| **B** | Capabilities & Services | The service directions the platform is built to deliver (no commercial service exists yet) | B-01 | Every capability page labeled `In development` |
| **C** | Platform & Technology | The proprietary Harch Platform: architecture, AI-agent workforce, task lifecycle, model gateway, evidence engine, security architecture | C-01 | `Implemented` for what exists (22 passing tests); stages 2–3 labeled as objectives, undated |
| **D** | Industries & Audiences | Sector requirement framings + persona journey entry points | D-01 / D-12 | Requirements only — no invented references, no cloned content |
| **E** | Trust, Methods & Compliance | Methodology, evidence standards, authorization, human oversight, governance | E-01 | Mirrors implemented controls; PASSI page is a placeholder |
| **F** | Insights & Resources | Long-form articles, concept explainers, glossary, guides, documentation, FAQ, engineering log, research index | F-01 | Educational facts only; no Harch operational claims |
| **G** | Interactive Explorations | Architecture explorer, capability explorer, task-lifecycle walkthrough, evidence verifier, synthetic-data tour, gateway simulator, roles matrix | G-01 | All labeled *illustrative — synthetic fixtures only* |
| **H** | Regional Hubs | Morocco (real base), francophone Europe, reserved long-term regions | H-01 | Morocco = fact; other regions = `Long-term objective`, no fake local presence |
| **I** | Contact, Support & Onboarding | The single honest conversion path and its extensions | I-01 | No demos, no pricing, no fake availability |
| **J** | Legal & Policies | Privacy, terms, cookies, security policy, acceptable use, future DPA | J-01 | Skeletons carry a visible "in preparation" notice until verified text exists |

**Excluded by design:** pricing-claim pages, client stories, certification pages, city-level geo pages,
comparison pages against named competitors, product/catalog pages (platform stage 3 does not exist),
any page asserting launch dates or headcount. The two commerce-shaped pages in the map (B-13 pricing,
B-14 case studies) are placeholder-pending-founder-decision by explicit rule.

---

## 3. Complete page inventory (187 pages)

Conventions for this table: **slug** = path after the locale prefix (full URL = `/en` + slug or `/fr` + slug;
`/` = locale root). Tier: 1 core / 2 supporting / 3 long-tail. Wave: production batch 1–4.
Every row inherits the status-label rule (P7). Pipe-free cells throughout.

### 3.1 Family A — Brand & Home (8 pages)

| ID | EN slug | FR slug | Template | Audience | Purpose | Interactive element | Keyword cluster | Tier | Wave |
|---|---|---|---|---|---|---|---|---|---|
| A-01 | / | / | home | all | Single front door: position Harch Security honestly (AI-native cybersecurity, development stage) and route every audience. | Mission-pipeline stage selector + "I am a…" entry panel | AI-native cybersecurity | 1 | 1 |
| A-02 | /manifesto | /manifeste | manifesto | all | Why Harch exists: customers buy outcomes produced by an AI workforce inside Harch-owned software. | Scroll-anchored principles reveal with status chips | AI-native security company | 1 | 1 |
| A-03 | /about | /a-propos | hub | all | Who is building Harch Security: HarchCorp parent, Morocco base, development stage, international ambition. | Company-stage indicator with status chips | cybersecurity company Morocco | 1 | 1 |
| A-04 | /about/principles | /a-propos/principes | explainer | all | The non-negotiables: evidence, human oversight, controlled model access, client isolation. | Interactive principle cards with linked examples | security operating principles | 1 | 1 |
| A-05 | /about/technology-philosophy | /a-propos/philosophie-technologique | explainer | ciso | Why Harch-owned infrastructure and a model gateway instead of uncontrolled third-party AI. | Owned-vs-outsourced control decision tree | AI infrastructure control | 2 | 2 |
| A-06 | /about/harchcorp | /a-propos/harchcorp | explainer | all | Relationship between Harch Security and parent HarchCorp. [PLACEHOLDER: legal structure] | Structure diagram, placeholder state | HarchCorp | 3 | 4 |
| A-07 | /careers | /carrieres | hub | talent | How work is organized at an AI-native company — no invented open positions. | Role-family explorer (future directions only) | AI company careers | 2 | 2 |
| A-08 | /newsroom | /salle-de-presse | hub | media | Index of real, dated announcements only — nothing fabricated. | Chronological filter with year anchors | company newsroom | 2 | 2 |

### 3.2 Family B — Capabilities & Services (14 pages)

| ID | EN slug | FR slug | Template | Audience | Purpose | Interactive element | Keyword cluster | Tier | Wave |
|---|---|---|---|---|---|---|---|---|---|
| B-01 | /capabilities | /capacites | hub | all | Index of capability directions the platform is built to deliver, each with an honesty label. | Card filter by status and audience | cybersecurity capabilities | 1 | 1 |
| B-02 | /capabilities/security-assessments | /capacites/evaluations-de-securite | feature | ciso | How assessment missions run from intake to report with evidence-backed findings. | Mission anatomy stepper (intake to report) | security assessment services | 1 | 1 |
| B-03 | /capabilities/vulnerability-management | /capacites/gestion-des-vulnerabilites | feature | ciso | Continuous identification, triage and lifecycle tracking of exposures. | Finding lifecycle state toggler | vulnerability management process | 1 | 1 |
| B-04 | /capabilities/application-security | /capacites/securite-applicative | feature | developers | Code-level security review inside authorized, bounded scopes. | Vulnerability class tab viewer | application security services | 2 | 2 |
| B-05 | /capabilities/infrastructure-cloud-security | /capacites/securite-infrastructures-cloud | feature | it-directors | Configuration and control review for infrastructure and cloud estates. | Control checklist progress tool | infrastructure cloud security | 2 | 2 |
| B-06 | /capabilities/ai-security-posture | /capacites/posture-de-securite-ia | feature | ciso | Evaluating how an organization uses AI: risks, controls, governance. | AI posture self-assessment (8 questions) | AI security posture | 2 | 2 |
| B-07 | /capabilities/engagement-lifecycle | /capacites/cycle-de-vie-engagement | feature | executives | What an engagement looks like end-to-end: scope, authorization, execution, validation, reporting. | Engagement timeline scrubber | security engagement lifecycle | 1 | 1 |
| B-08 | /capabilities/security-awareness-training | /capacites/sensibilisation-securite | feature | all | Direction: awareness content built on the same evidence discipline. | Scenario quiz with sample cases | security awareness training | 2 | 3 |
| B-09 | /capabilities/incident-readiness | /capacites/preparation-incidents | feature | it-directors | Direction: readiness reviews and structured incident preparation. | Readiness scorecard checklist | incident readiness | 2 | 3 |
| B-10 | /capabilities/compliance-readiness | /capacites/preparation-conformite | feature | risk-compliance | Direction: preparing organizations for frameworks they face — no certification claims. | Framework-to-requirement mapper | compliance readiness | 2 | 3 |
| B-11 | /capabilities/security-architecture-review | /capacites/revue-architecture-securite | feature | ciso | Direction: reviewing an architecture against explicit security properties. | Layered diagram hover explorer | security architecture review | 2 | 3 |
| B-12 | /capabilities/roadmap | /capacites/feuille-de-route | roadmap | all | Which service directions activate as the platform matures — sequencing, no dates. [PLACEHOLDER: first commercial service] | Stage-gate viewer (1→2→3) | security services roadmap | 3 | 4 |
| B-13 | /capabilities/pricing | /capacites/tarifs | placeholder | all | Future pricing model page. [PLACEHOLDER: pricing decision — not built until founder decides] | reserved — none until unblocked | cybersecurity pricing | 3 | 4 |
| B-14 | /capabilities/case-studies | /capacites/etudes-de-cas | placeholder | all | Future client case studies. [PLACEHOLDER: no engagements exist — nothing may be invented] | reserved — none until unblocked | cybersecurity case studies | 3 | 4 |

### 3.3 Family C — Platform & Technology (14 pages)

| ID | EN slug | FR slug | Template | Audience | Purpose | Interactive element | Keyword cluster | Tier | Wave |
|---|---|---|---|---|---|---|---|---|---|
| C-01 | /platform | /plateforme | hub | all | The proprietary Harch Platform: stage-1 internal production infrastructure today, controlled customer-facing functionality later. | Subsystem card grid with status chips | Harch Platform | 1 | 1 |
| C-02 | /platform/architecture | /plateforme/architecture | feature | ciso | Modular-monolith architecture of the platform and its subsystem boundaries. | Interactive architecture diagram with hotspots | security platform architecture | 1 | 1 |
| C-03 | /platform/ai-workforce | /plateforme/effectif-ia | feature | all | Specialized AI agents as the operational workforce; permissions enforced by infrastructure, never by prompts. | Agent-role board with permission matrix | AI agent workforce | 1 | 1 |
| C-04 | /platform/task-lifecycle | /plateforme/cycle-de-vie-taches | feature | ciso | The task/mission lifecycle state machine with audited, rejected illegal transitions. | State-machine stepper (try an illegal transition) | task lifecycle state machine | 1 | 1 |
| C-05 | /platform/model-gateway | /plateforme/passerelle-modeles | feature | ciso | Harch-owned gateway: provider registry, policy precedence, budgets, mock provider today, GLM-first subject to contractual validation. | Gateway request simulator (allow or pause) | model gateway LLM governance | 1 | 1 |
| C-06 | /platform/evidence-engine | /plateforme/moteur-de-preuves | feature | ciso | Every finding carries hash-verified, traceable evidence records. | Hash verification demo on synthetic fixture | verifiable security evidence | 1 | 1 |
| C-07 | /platform/validation | /plateforme/validation | feature | all | Human validation gates: outputs stay drafts until a validator decides; separation of duties enforced. | Separation-of-duties checker demo | human validation gates | 1 | 1 |
| C-08 | /platform/reporting | /plateforme/rapports | feature | ciso | How validated findings become finalized, attributable reports. | Report anatomy section explorer | security report finalization | 1 | 1 |
| C-09 | /platform/security-architecture | /plateforme/architecture-securite | feature | it-directors | The platform's own defenses: RBAC, tenant isolation, sessions, append-only audit trail. | Role-by-object permission matrix viewer | multi-tenant security architecture | 1 | 1 |
| C-10 | /platform/tenant-isolation | /plateforme/isolation-clients | feature | it-directors | Multi-tenant client isolation as a foundational, tested property. | Isolation boundary diagram toggle | client data isolation | 2 | 2 |
| C-11 | /platform/model-governance | /plateforme/gouvernance-modeles | feature | ciso | No uncontrolled model switching, no automatic failover — operations pause safely. | Failover decision flow walk-through | AI model governance | 2 | 2 |
| C-12 | /platform/operational-infrastructure | /plateforme/infrastructure-operationnelle | feature | it-directors | Persistence, auditing and cost accounting underneath every mission. | Data-model entity graph explorer | platform engineering transparency | 2 | 2 |
| C-13 | /platform/roadmap | /plateforme/feuille-de-route | explainer | all | Platform stages 1→2→3 exactly as founder-confirmed; no dates promised. | Stage comparison tabs | platform roadmap | 2 | 2 |
| C-14 | /platform/engineering-record | /plateforme/registre-ingenierie | reference | developers | Public engineering record: 22 passing tests, 10 engineering docs, 6 ADRs — real numbers only. | Test and ADR count cards with source links | engineering transparency | 2 | 2 |

### 3.4 Family D — Industries & Audiences (19 pages)

| ID | EN slug | FR slug | Template | Audience | Purpose | Interactive element | Keyword cluster | Tier | Wave |
|---|---|---|---|---|---|---|---|---|---|
| D-01 | /industries | /secteurs | hub | all | Index of sector framings — requirements only, no invented clients or locations. | Sector card filter by regulation tag | industry cybersecurity | 1 | 1 |
| D-02 | /industries/financial-services | /secteurs/services-financiers | industry | financial | Security requirements framing for financial institutions, with DORA context links. | Regulatory context accordion | financial services cybersecurity | 2 | 2 |
| D-03 | /industries/insurance | /secteurs/assurance | industry | insurance | Framing for insurers: continuity, third-party oversight, data sensitivity. | Requirement-to-capability mapper | insurance cybersecurity | 2 | 2 |
| D-04 | /industries/industrial-ot | /secteurs/industrie-ot | industry | industrial | OT constraints: safety-first, segmentation, bounded authorization before anything touches a plant network. | IT/OT boundary diagram explorer | industrial OT security | 2 | 2 |
| D-05 | /industries/saas-technology | /secteurs/saas-technologie | industry | saas | Product security and customer assurance framing for SaaS vendors. | Trust-evidence checklist builder | SaaS application security | 2 | 2 |
| D-06 | /industries/healthcare | /secteurs/sante | industry | healthcare | Patient-data sensitivity and health-system constraints, with GDPR and HIPAA context links. | Data-flow sensitivity mapper | healthcare data security | 2 | 2 |
| D-07 | /industries/telecommunications | /secteurs/telecommunications | industry | telecom | Network-scale infrastructure criticality framing for telecom operators. | Criticality tier self-select | telecom infrastructure security | 2 | 3 |
| D-08 | /industries/public-institutions | /secteurs/institutions-publiques | industry | public-sector | Bilingual, procurement-conscious framing for public institutions, with NIS2 context. | Language-parity switch demo | public sector cybersecurity | 2 | 3 |
| D-09 | /industries/energy-utilities | /secteurs/energie-reseaux | industry | industrial | Critical-infrastructure constraints for energy and utilities. | Impact tier selector | energy utility cybersecurity | 3 | 3 |
| D-10 | /industries/logistics-transport | /secteurs/logistique-transport | industry | industrial | Interconnected-systems security framing for logistics and transport. | Attack-surface mini-map | logistics transport security | 3 | 3 |
| D-11 | /industries/retail-ecommerce | /secteurs/distribution-e-commerce | industry | other-organizations | Payment and customer-data exposure framing, with PCI DSS context link. | Exposure checklist tool | retail ecommerce security | 3 | 3 |
| D-12 | /audiences | /profils | hub | all | "I am a…" quick entry: one identity, many doors; session-only preference, no tracking. | Audience tile selector (12 doors) | security audience journeys | 1 | 1 |
| D-13 | /audiences/business-leaders | /profils/dirigeants | journey | executives | Executive journey: outcomes, oversight, accountability — sequenced links, not cloned content. | Journey stepper with next-best links | security for executives | 2 | 2 |
| D-14 | /audiences/ciso-security-professionals | /profils/rssi-professionnels-securite | journey | ciso | CISO journey: evidence model, validation gates, reporting depth. | Evidence-inspection mini widget | CISO resources | 2 | 2 |
| D-15 | /audiences/it-directors | /profils/dsi-infrastructures | journey | it-directors | IT journey: infrastructure, isolation, operational constraints. | RBAC matrix mini view | IT security team | 2 | 2 |
| D-16 | /audiences/developers-engineering | /profils/developpeurs-ingenierie | journey | developers | Developer journey: AppSec, evidence, engineering-to-engineering contact. | Follow-one-finding trace teaser | developer security | 2 | 2 |
| D-17 | /audiences/partners-integrators | /profils/partenaires-integrateurs | journey | partners | Integrator journey: where Harch software ends, future integration surfaces. | Boundary explorer link-out | security partnerships | 2 | 3 |
| D-18 | /audiences/risk-compliance-officers | /profils/risques-conformite | journey | risk-compliance | GRC journey: frameworks, evidence, audit trails as compliance artifacts. | Framework crosswalk table | GRC risk compliance | 2 | 3 |
| D-19 | /audiences/other-organizations | /profils/autres-organisations | journey | other-organizations | Default door: find the nearest journey and self-serve knowledge. | Nearest-profile matcher (3 questions) | cybersecurity for organizations | 3 | 3 |

### 3.5 Family E — Trust, Methods & Compliance (12 pages)

| ID | EN slug | FR slug | Template | Audience | Purpose | Interactive element | Keyword cluster | Tier | Wave |
|---|---|---|---|---|---|---|---|---|---|
| E-01 | /trust | /confiance | hub | all | How trust is engineered, not claimed: the trust model index. | Pillar card navigation | trust in cybersecurity | 1 | 1 |
| E-02 | /trust/methodology | /confiance/methodologie | explainer | all | The mission methodology: authorization, execution, validation, reporting. | Method phase selector with gates | security methodology | 1 | 1 |
| E-03 | /trust/evidence-standards | /confiance/normes-preuves | explainer | ciso | What qualifies as evidence: traceable, verifiable, hash-checked records. | Evidence-quality rubric self-check | evidence standards | 2 | 2 |
| E-04 | /trust/authorization | /confiance/autorisation | explainer | executives | No mission without explicit written client authorization and bounded scope. | Scope toggle demo (in and out assets) | pentest authorization scope | 1 | 1 |
| E-05 | /trust/human-oversight | /confiance/supervision-humaine | explainer | all | Humans validate every determination; separation of duties between production and validation. | Duty-separation flow diagram | human oversight AI | 1 | 1 |
| E-06 | /trust/governance | /confiance/gouvernance | explainer | ciso | Decision rights and founder authorization boundaries; pause-safe operations. | Decision-rights matrix | security governance | 2 | 2 |
| E-07 | /trust/data-protection | /confiance/protection-donnees | explainer | it-directors | Tenant isolation, audit trails, and the synthetic-data-only policy during development. | Data-handling map (what never enters) | data protection cybersecurity | 2 | 2 |
| E-08 | /trust/independent-validation | /confiance/validation-independante | explainer | ciso | Independent validation with separation of duties as the quality control. | Validator-vs-executor demo | independent validation | 2 | 2 |
| E-09 | /trust/quality-principles | /confiance/principes-qualite | explainer | ciso | Quality controls: drafts-until-validated, blocked finalization, completed only with a final report. | Gate behavior simulator | quality control security | 2 | 3 |
| E-10 | /trust/ai-governance | /confiance/gouvernance-ia | explainer | ciso | Harch's stance on governing the AI it operates: registry, policies, budgets, no silent failover. | Policy precedence ladder | AI governance policy | 2 | 3 |
| E-11 | /trust/compliance-approach | /confiance/approche-conformite | explainer | public-sector | How Harch will approach qualifications and compliance frameworks. [PLACEHOLDER: PASSI strategy] | reserved — none until unblocked | PASSI qualification | 3 | 4 |
| E-12 | /trust/transparency | /confiance/transparence | explainer | all | The honesty system itself: status labels site-wide and what Harch refuses to claim. | Label legend with live examples | transparency in cybersecurity | 2 | 3 |

### 3.6 Family F — Insights & Resources (95 pages)

| ID | EN slug | FR slug | Template | Audience | Purpose | Interactive element | Keyword cluster | Tier | Wave |
|---|---|---|---|---|---|---|---|---|---|
| F-01 | /insights | /connaissances | hub | all | The knowledge hub: articles, concepts, glossary, guides, documentation. | Section cards with counts | security knowledge hub | 1 | 1 |
| F-02 | /insights/articles | /connaissances/articles | hub | all | Index of long-form articles — evergreen editorial, no news fabrication. | Topic filter chips | security articles | 2 | 3 |
| F-03 | /insights/articles/ai-native-security-economics | /connaissances/articles/economie-securite-native-ia | article | executives | What AI-native production changes economically — analysis, not claims about Harch operations. | Reading-progress TOC | AI security economics | 3 | 3 |
| F-04 | /insights/articles/evidence-based-reporting | /connaissances/articles/rapportage-fonde-sur-preuves | article | ciso | The case for reports whose every finding is traceable to evidence. | Inline evidence-card reveals | evidence-based reporting | 2 | 3 |
| F-05 | /insights/articles/what-ai-native-means | /connaissances/articles/que-signifie-native-ia | article | all | Definitions: AI-native vs AI-assisted — what the difference commits an operator to. | Two-column comparison toggler | AI-native definition | 2 | 3 |
| F-06 | /insights/articles/human-in-the-loop-operations | /connaissances/articles/operations-humain-dans-la-boucle | article | ciso | Why human-in-the-loop is an operating constraint, not marketing. | Gate decision walk-through | human in the loop AI | 3 | 3 |
| F-07 | /insights/articles/bilingual-security-documentation | /connaissances/articles/documentation-securite-bilingue | article | public-sector | Bilingual documentation as a trust practice for francophone buyers. | Language-parity switch demo | bilingual security documentation | 3 | 3 |
| F-08 | /insights/articles/building-in-public-honestly | /connaissances/articles/construire-en-public-honnetement | article | all | How a development-stage company communicates honestly — the label system in practice. | Status-chip legend | honest development stage | 3 | 3 |
| F-09 | /insights/concepts | /connaissances/concepts | hub | all | Index of concept explainers: one concept per page, each substantive. | Alphabetical and topic filter | security concepts explained | 1 | 1 |
| F-10 | /insights/concepts/penetration-testing | /connaissances/concepts/test-intrusion | explainer | ciso | What a penetration test is, is not, and how evidence backs every finding. | 3-question self-check quiz | penetration testing explained | 1 | 2 |
| F-11 | /insights/concepts/red-teaming | /connaissances/concepts/red-teaming | explainer | ciso | Red teaming vs penetration testing and when each applies. | Scope comparison tabs | red team explained | 2 | 2 |
| F-12 | /insights/concepts/vulnerability-management | /connaissances/concepts/gestion-vulnerabilites | explainer | it-directors | Continuous discovery, triage and tracking of exposures. | Lifecycle mini stepper | vulnerability management explained | 2 | 2 |
| F-13 | /insights/concepts/threat-modeling | /connaissances/concepts/modelisation-menaces | explainer | developers | Systematic reasoning about what can go wrong and why. | Four-question mini canvas | threat modeling basics | 2 | 2 |
| F-14 | /insights/concepts/security-assessment | /connaissances/concepts/evaluation-securite | explainer | all | Structured reviews of applications, configurations and processes. | Assessment type selector | security assessment process | 2 | 2 |
| F-15 | /insights/concepts/attack-surface | /connaissances/concepts/surface-attaque | explainer | all | The sum of points where an environment can be attacked. | Interactive surface map | attack surface management | 2 | 2 |
| F-16 | /insights/concepts/zero-trust | /connaissances/concepts/zero-trust | explainer | it-directors | The zero-trust model and its practical implications. | Trust-decision flow diagram | zero trust | 2 | 2 |
| F-17 | /insights/concepts/devsecops | /connaissances/concepts/devsecops | explainer | developers | Integrating security into the development lifecycle. | Pipeline stage selector | DevSecOps | 2 | 2 |
| F-18 | /insights/concepts/application-security | /connaissances/concepts/securite-applicative | explainer | developers | Code-level security properties and how they are reviewed. | Vulnerability class tabs | application security basics | 2 | 3 |
| F-19 | /insights/concepts/cloud-security | /connaissances/concepts/securite-cloud | explainer | it-directors | Configuration, identity and control review in cloud environments. | Shared-responsibility hover map | cloud security | 2 | 3 |
| F-20 | /insights/concepts/infrastructure-security | /connaissances/concepts/securite-infrastructures | explainer | it-directors | Reviewing infrastructure-level security properties. | Layer explorer | infrastructure security | 2 | 3 |
| F-21 | /insights/concepts/ot-security | /connaissances/concepts/securite-ot | explainer | industrial | Security of operational technology and its safety constraints. | IT/OT boundary toggle | OT security | 2 | 3 |
| F-22 | /insights/concepts/ai-security | /connaissances/concepts/securite-ia | explainer | ciso | Securing systems that use AI: risks, controls, governance. | Risk and control pairing cards | AI security concepts | 2 | 3 |
| F-23 | /insights/concepts/llm-security | /connaissances/concepts/securite-llm | explainer | developers | Specific risks of large language models in production use. | Threat card deck | LLM security | 2 | 3 |
| F-24 | /insights/concepts/ai-agent-security | /connaissances/concepts/securite-agents-ia | explainer | ciso | Governing autonomous AI agents: permissions, oversight, audit. | Permission-boundary diagram | AI agent security governance | 2 | 3 |
| F-25 | /insights/concepts/incident-response | /connaissances/concepts/reponse-incidents | explainer | it-directors | Preparing for and handling security incidents. | Phase timeline scrubber | incident response | 2 | 3 |
| F-26 | /insights/concepts/risk-assessment | /connaissances/concepts/evaluation-risques | explainer | executives | Identifying, evaluating and prioritizing risks. | Likelihood-by-impact grid | risk assessment | 2 | 3 |
| F-27 | /insights/concepts/security-audit | /connaissances/concepts/audit-securite | explainer | public-sector | Independent examination against defined criteria. | Criteria checklist tool | security audit | 2 | 3 |
| F-28 | /insights/concepts/compliance | /connaissances/concepts/conformite | explainer | risk-compliance | What regulatory compliance means for security programs. | Framework overview grid | security compliance | 2 | 3 |
| F-29 | /insights/concepts/mission-orchestration | /connaissances/concepts/orchestration-missions | explainer | ciso | Harch's mission paradigm: bounded, authorized, evidence-producing units of work. | Mission anatomy tabs | mission orchestration | 2 | 3 |
| F-30 | /insights/concepts/evidence-based-reporting | /connaissances/concepts/rapports-avec-preuves | explainer | ciso | Reports whose every finding is traceable to verified evidence (concept page). | Evidence-chain mini diagram | evidence-based security reporting | 3 | 4 |
| F-31 | /insights/concepts/security-debt | /connaissances/concepts/dette-securite | explainer | developers | Accumulated, unaddressed security exposure over time. | Debt-vs-interest visual | security debt | 3 | 4 |
| F-32 | /insights/concepts/defense-in-depth | /connaissances/concepts/defense-en-profondeur | explainer | it-directors | Layered controls so one failure is not a breach. | Layer stack builder | defense in depth | 3 | 4 |
| F-33 | /insights/concepts/security-posture | /connaissances/concepts/posture-securite | explainer | executives | The overall condition of an organization's security. | Posture dimension selector | security posture | 3 | 4 |
| F-34 | /insights/glossary | /connaissances/glossaire | hub | all | A–Z glossary index linking every term page. | A–Z jump bar with live search | security terms glossary | 2 | 2 |
| F-35 | /insights/glossary/mission | /connaissances/glossaire/mission | glossary | all | Define Mission: a bounded unit of work with authorization and evidence. | A–Z jump bar and related terms | security terms glossary | 2 | 2 |
| F-36 | /insights/glossary/finding | /connaissances/glossaire/constat | glossary | all | Define Finding: a proposed security determination with evidence. | A–Z jump bar and related terms | security terms glossary | 2 | 2 |
| F-37 | /insights/glossary/evidence | /connaissances/glossaire/preuve | glossary | all | Define Evidence: a traceable, verifiable record attached to a finding. | A–Z jump bar and related terms | security terms glossary | 2 | 2 |
| F-38 | /insights/glossary/hash-verification | /connaissances/glossaire/verification-empreinte | glossary | ciso | Define Hash verification and why it makes records tamper-evident. | A–Z jump bar and related terms | hash verification | 2 | 2 |
| F-39 | /insights/glossary/validation | /connaissances/glossaire/validation | glossary | ciso | Define Validation: the human gate a draft must pass. | A–Z jump bar and related terms | validation gates | 2 | 2 |
| F-40 | /insights/glossary/human-in-the-loop | /connaissances/glossaire/humain-dans-la-boucle | glossary | all | Define Human in the loop in operating terms. | A–Z jump bar and related terms | human in the loop | 2 | 2 |
| F-41 | /insights/glossary/severity | /connaissances/glossaire/criticite | glossary | ciso | Define Severity and how it is assigned. | A–Z jump bar and related terms | vulnerability severity | 2 | 2 |
| F-42 | /insights/glossary/cvss | /connaissances/glossaire/cvss | glossary | ciso | Define CVSS and its limits. | A–Z jump bar and related terms | CVSS explained | 3 | 2 |
| F-43 | /insights/glossary/false-positive | /connaissances/glossaire/faux-positif | glossary | all | Define False positive and its cost. | A–Z jump bar and related terms | false positives | 3 | 2 |
| F-44 | /insights/glossary/remediation | /connaissances/glossaire/remediation | glossary | all | Define Remediation and who owns it. | A–Z jump bar and related terms | remediation | 3 | 2 |
| F-45 | /insights/glossary/authorization | /connaissances/glossaire/autorisation | glossary | all | Define Authorization (client scope) vs authentication. | A–Z jump bar and related terms | authorization | 2 | 2 |
| F-46 | /insights/glossary/scope | /connaissances/glossaire/perimetre | glossary | all | Define Scope: the authorized boundary of a mission. | A–Z jump bar and related terms | scope definition | 2 | 2 |
| F-47 | /insights/glossary/engagement | /connaissances/glossaire/engagement | glossary | executives | Define Engagement: the commercial container of missions. | A–Z jump bar and related terms | engagement | 2 | 2 |
| F-48 | /insights/glossary/tenant-isolation | /connaissances/glossaire/isolation-clients | glossary | it-directors | Define Tenant isolation. | A–Z jump bar and related terms | tenant isolation | 2 | 2 |
| F-49 | /insights/glossary/rbac | /connaissances/glossaire/rbac | glossary | it-directors | Define Role-based access control. | A–Z jump bar and related terms | RBAC explained | 2 | 2 |
| F-50 | /insights/glossary/audit-trail | /connaissances/glossaire/piste-audit | glossary | ciso | Define Audit trail (append-only). | A–Z jump bar and related terms | audit trail | 2 | 2 |
| F-51 | /insights/glossary/model-gateway | /connaissances/glossaire/passerelle-modeles | glossary | all | Define Model Gateway: the owned abstraction over AI providers. | A–Z jump bar and related terms | model gateway | 2 | 2 |
| F-52 | /insights/glossary/synthetic-data | /connaissances/glossaire/donnees-synthetiques | glossary | all | Define Synthetic data and why development uses it exclusively. | A–Z jump bar and related terms | synthetic data | 2 | 2 |
| F-53 | /insights/glossary/mock-provider | /connaissances/glossaire/fournisseur-simule | glossary | developers | Define Mock provider: deterministic stand-in during development. | A–Z jump bar and related terms | mock provider | 3 | 2 |
| F-54 | /insights/glossary/passi | /connaissances/glossaire/passi | glossary | public-sector | What PASSI requires and to whom it applies — Harch holds no such qualification. | A–Z jump bar and related terms | PASSI | 2 | 3 |
| F-55 | /insights/glossary/iso-27001 | /connaissances/glossaire/iso-27001 | glossary | risk-compliance | ISO/IEC 27001 explained — Harch holds no certification. | A–Z jump bar and related terms | ISO 27001 | 2 | 3 |
| F-56 | /insights/glossary/soc-2 | /connaissances/glossaire/soc-2 | glossary | saas | SOC 2 explained — Harch holds no report. | A–Z jump bar and related terms | SOC 2 | 2 | 3 |
| F-57 | /insights/glossary/nis2 | /connaissances/glossaire/nis2 | glossary | public-sector | NIS2 explained — context only, no compliance claims. | A–Z jump bar and related terms | NIS2 | 2 | 3 |
| F-58 | /insights/glossary/dora | /connaissances/glossaire/dora | glossary | financial | DORA explained — context only, no compliance claims. | A–Z jump bar and related terms | DORA | 2 | 3 |
| F-59 | /insights/glossary/gdpr | /connaissances/glossaire/rgpd | glossary | healthcare | GDPR explained — context only, no compliance claims. | A–Z jump bar and related terms | GDPR RGPD | 2 | 3 |
| F-60 | /insights/glossary/hipaa | /connaissances/glossaire/hipaa | glossary | healthcare | HIPAA explained — context only, no compliance claims. | A–Z jump bar and related terms | HIPAA | 3 | 3 |
| F-61 | /insights/glossary/pci-dss | /connaissances/glossaire/pci-dss | glossary | other-organizations | PCI DSS explained — context only, no compliance claims. | A–Z jump bar and related terms | PCI DSS | 3 | 3 |
| F-62 | /insights/glossary/threat | /connaissances/glossaire/menace | glossary | all | Define Threat. | A–Z jump bar and related terms | threat definition | 3 | 3 |
| F-63 | /insights/glossary/risk | /connaissances/glossaire/risque | glossary | all | Define Risk as threat, vulnerability and impact combined. | A–Z jump bar and related terms | risk definition | 3 | 3 |
| F-64 | /insights/glossary/control | /connaissances/glossaire/mesure-securite | glossary | all | Define Security control. | A–Z jump bar and related terms | security controls | 3 | 3 |
| F-65 | /insights/glossary/zero-day | /connaissances/glossaire/zero-day | glossary | ciso | Define Zero-day. | A–Z jump bar and related terms | zero day | 3 | 3 |
| F-66 | /insights/glossary/phishing | /connaissances/glossaire/hameconnage | glossary | all | Define Phishing. | A–Z jump bar and related terms | phishing | 3 | 3 |
| F-67 | /insights/glossary/ransomware | /connaissances/glossaire/rancongiciel | glossary | all | Define Ransomware. | A–Z jump bar and related terms | ransomware | 3 | 3 |
| F-68 | /insights/glossary/social-engineering | /connaissances/glossaire/ingenierie-sociale | glossary | all | Define Social engineering. | A–Z jump bar and related terms | social engineering | 3 | 3 |
| F-69 | /insights/glossary/encryption | /connaissances/glossaire/chiffrement | glossary | all | Define Encryption. | A–Z jump bar and related terms | encryption | 3 | 3 |
| F-70 | /insights/glossary/hashing | /connaissances/glossaire/hachage | glossary | all | Define Hashing vs encryption. | A–Z jump bar and related terms | hashing | 3 | 3 |
| F-71 | /insights/glossary/malware | /connaissances/glossaire/logiciel-malveillant | glossary | all | Define Malware. | A–Z jump bar and related terms | malware | 3 | 3 |
| F-72 | /insights/glossary/mfa | /connaissances/glossaire/authentification-multifacteur | glossary | it-directors | Define Multi-factor authentication. | A–Z jump bar and related terms | MFA | 3 | 3 |
| F-73 | /insights/glossary/sso | /connaissances/glossaire/authentification-unique | glossary | it-directors | Define Single sign-on. | A–Z jump bar and related terms | SSO | 3 | 3 |
| F-74 | /insights/glossary/api-security | /connaissances/glossaire/securite-api | glossary | developers | Define API security. | A–Z jump bar and related terms | API security | 3 | 3 |
| F-75 | /insights/glossary/data-residency | /connaissances/glossaire/localisation-donnees | glossary | public-sector | Define Data residency. | A–Z jump bar and related terms | data residency | 3 | 3 |
| F-76 | /insights/glossary/least-privilege | /connaissances/glossaire/moindre-privilege | glossary | it-directors | Define Principle of least privilege. | A–Z jump bar and related terms | least privilege | 3 | 3 |
| F-77 | /insights/glossary/network-segmentation | /connaissances/glossaire/segmentation-reseau | glossary | industrial | Define Network segmentation. | A–Z jump bar and related terms | network segmentation | 3 | 3 |
| F-78 | /insights/glossary/sql-injection | /connaissances/glossaire/injection-sql | glossary | developers | Define SQL injection. | A–Z jump bar and related terms | SQL injection | 3 | 4 |
| F-79 | /insights/glossary/xss | /connaissances/glossaire/xss | glossary | developers | Define Cross-site scripting. | A–Z jump bar and related terms | XSS | 3 | 4 |
| F-80 | /insights/glossary/csrf | /connaissances/glossaire/csrf | glossary | developers | Define Cross-site request forgery. | A–Z jump bar and related terms | CSRF | 3 | 4 |
| F-81 | /insights/glossary/secrets-management | /connaissances/glossaire/gestion-secrets | glossary | developers | Define Secrets management. | A–Z jump bar and related terms | secrets management | 3 | 4 |
| F-82 | /insights/glossary/secure-sdlc | /connaissances/glossaire/cycle-developpement-securise | glossary | developers | Define Secure SDLC. | A–Z jump bar and related terms | secure SDLC | 3 | 4 |
| F-83 | /insights/guides | /connaissances/guides | hub | all | Index of practical guides for buyers and builders. | Difficulty filter | security guides | 2 | 3 |
| F-84 | /insights/guides/reading-a-penetration-test-report | /connaissances/guides/lire-rapport-test-intrusion | guide | executives | Read a pentest report critically: severity, evidence, remediation. | Report-section walkthrough checklist | penetration test report | 2 | 3 |
| F-85 | /insights/guides/preparing-for-a-security-assessment | /connaissances/guides/preparer-evaluation-securite | guide | it-directors | Prepare scope, contacts and environment for an assessment. | Readiness checklist with progress | security assessment preparation | 2 | 3 |
| F-86 | /insights/guides/what-to-expect-vulnerability-management | /connaissances/guides/attentes-gestion-vulnerabilites | guide | it-directors | Expectations for finding lifecycles, validation and cadence. | Lifecycle expectation slider | vulnerability management expectations | 3 | 4 |
| F-87 | /insights/guides/threat-modeling-first-steps | /connaissances/guides/premiers-pas-modelisation-menaces | guide | developers | Beginner walkthrough of a first threat model. | Four-step canvas tool | threat modeling guide | 2 | 3 |
| F-88 | /insights/guides/secure-code-review-basics | /connaissances/guides/bases-revue-code-securite | guide | developers | Basics of security code review. | Annotated snippet toggler | secure code review | 2 | 4 |
| F-89 | /insights/guides/choosing-a-security-partner | /connaissances/guides/choisir-partenaire-securite | guide | executives | Honest questions to ask any security provider — including Harch. | Interactive question bank | choosing security provider | 2 | 4 |
| F-90 | /insights/guides/incident-response-basics | /connaissances/guides/bases-reponse-incidents | guide | it-directors | First steps of incident response for small teams. | Phase card sort | incident response guide | 3 | 4 |
| F-91 | /insights/guides/authorization-and-scope | /connaissances/guides/autorisation-et-perimetre | guide | risk-compliance | What clients should expect around authorization and scope. | In-scope and out-of-scope sorter | pentest authorization | 2 | 4 |
| F-92 | /insights/research | /connaissances/recherche | hub | researchers | Reserved index for research notes — publishes only when real notes exist. | reserved — none until unblocked | security research | 3 | 4 |
| F-93 | /insights/documentation | /connaissances/documentation | reference | developers | Platform concepts and the mock-provider API surface — implemented behavior only. | Searchable doc nav with anchors | platform documentation | 2 | 2 |
| F-94 | /insights/faq | /connaissances/faq | faq | all | Honest FAQ: development stage, bilingual policy, model use, data policy. | Accordion with topic filter | security FAQ | 2 | 3 |
| F-95 | /insights/engineering-log | /connaissances/journal-ingenierie | log | developers | Dated log of real engineering milestones — no roadmap dates. | Timeline scrubber | engineering log | 2 | 3 |

### 3.7 Family G — Interactive Explorations (8 pages)

All family G pages carry a persistent banner: *illustrative — synthetic data only; no client data, no
production AI provider*. Elements mirror implemented platform behavior; the data is fixtures.

| ID | EN slug | FR slug | Template | Audience | Purpose | Interactive element | Keyword cluster | Tier | Wave |
|---|---|---|---|---|---|---|---|---|---|
| G-01 | /explorations | /explorations | hub | all | Index of interactive explorations — all illustrative, synthetic data only. | Explorer card launcher | interactive security tools | 1 | 1 |
| G-02 | /explorations/architecture | /explorations/architecture | interactive | ciso | Click through the modular-monolith architecture and its subsystem boundaries — illustrative. | Architecture explorer (hotspot diagram) | security architecture explorer | 2 | 2 |
| G-03 | /explorations/capabilities | /explorations/capacites | interactive | all | Walk each capability direction through its workflow steps — illustrative. | Capability explorer (guided paths) | capability walkthrough | 2 | 2 |
| G-04 | /explorations/task-lifecycle | /explorations/cycle-taches | interactive | ciso | Step the mission state machine; illegal transitions are rejected — illustrative. | Task-lifecycle walkthrough stepper | mission lifecycle walkthrough | 2 | 2 |
| G-05 | /explorations/evidence-verifier | /explorations/verificateur-preuves | interactive | ciso | Pick a synthetic finding; watch hash and validator decision resolve — illustrative. | Evidence verifier (hash demo) | evidence verification tool | 1 | 2 |
| G-06 | /explorations/synthetic-data-tour | /explorations/visite-donnees-synthetiques | interactive | it-directors | Tour what enters the platform today — nothing real, synthetic only — illustrative. | Synthetic-data platform tour (guided) | synthetic data | 2 | 3 |
| G-07 | /explorations/gateway-simulator | /explorations/simulateur-passerelle | interactive | ciso | Submit mock requests; watch policy evaluation, budgets, pause-safe refusal — illustrative. | Model-gateway policy simulator | model gateway simulator | 2 | 3 |
| G-08 | /explorations/roles-matrix | /explorations/matrice-roles | interactive | it-directors | Role-by-object allow/deny matrix mirroring implemented RBAC — illustrative. | Roles and permission matrix filter | RBAC matrix tool | 2 | 3 |

### 3.8 Family H — Regional Hubs (5 pages)

| ID | EN slug | FR slug | Template | Audience | Purpose | Interactive element | Keyword cluster | Tier | Wave |
|---|---|---|---|---|---|---|---|---|---|
| H-01 | /regions | /regions | hub | all | Index of regional framings — Morocco today, others long-term; no doorway pages, no city pages. | Region status map | cybersecurity regions | 2 | 3 |
| H-02 | /regions/morocco | /regions/maroc | region | all | Harch Security's actual operating base: context, languages, local delivery honesty — no fake local offices. | Morocco context panel and parity switch | cybersecurity Morocco | 1 | 2 |
| H-03 | /regions/francophone-europe | /regions/europe-francophone | region | public-sector | Framing for francophone European buyers: language, regulatory context — long-term objective. | Regulatory context grid | cybersecurity francophone Europe | 2 | 3 |
| H-04 | /regions/middle-east | /regions/moyen-orient | region | all | Long-term ambition framing only — reserved. [PLACEHOLDER: market sequencing] | reserved — none until unblocked | cybersecurity Middle East | 3 | 4 |
| H-05 | /regions/north-america | /regions/amerique-nord | region | all | Long-term ambition framing only — reserved. [PLACEHOLDER: market sequencing] | reserved — none until unblocked | cybersecurity North America | 3 | 4 |

### 3.9 Family I — Contact, Support & Onboarding (5 pages)

| ID | EN slug | FR slug | Template | Audience | Purpose | Interactive element | Keyword cluster | Tier | Wave |
|---|---|---|---|---|---|---|---|---|---|
| I-01 | /contact | /contact | utility | all | The single honest conversion point: request a conversation — no demos, no pricing. | Audience-routed contact form | contact cybersecurity company | 1 | 1 |
| I-02 | /support | /assistance | feature | it-directors | How support will work for future engagements; development-stage response expectations today. | Support model accordion | security support | 2 | 2 |
| I-03 | /onboarding | /demarrage | guide | executives | What starting a first engagement would look like: scope, authorization, kickoff. | Onboarding step preview | security onboarding | 2 | 3 |
| I-04 | /disclosure | /divulgation | policy | ciso | How to responsibly disclose a security issue about Harch's own site or platform. | Disclosure-channel selector | vulnerability disclosure policy | 2 | 2 |
| I-05 | /accessibility | /accessibilite | statement | all | Accessibility commitments and conformance targets for this site. | Accessibility features toggler | web accessibility | 2 | 3 |

### 3.10 Family J — Legal & Policies (7 pages)

| ID | EN slug | FR slug | Template | Audience | Purpose | Interactive element | Keyword cluster | Tier | Wave |
|---|---|---|---|---|---|---|---|---|---|
| J-01 | /legal | /legal | hub | all | Index of legal pages. | Legal card navigation | legal | 2 | 2 |
| J-02 | /legal/privacy | /legal/confidentialite | legal | all | Privacy notice for the website — skeleton with visible in-preparation notice. [PLACEHOLDER: legal structure] | Version summary accordion | privacy notice | 1 | 1 |
| J-03 | /legal/terms | /legal/conditions-utilisation | legal | all | Terms of use for the development-stage site — skeleton with visible notice. [PLACEHOLDER: legal structure] | Version summary accordion | terms of use | 1 | 1 |
| J-04 | /legal/cookies | /legal/cookies | legal | all | Cookie usage disclosure — minimal, no trackers. | Cookie category toggles | cookie policy | 1 | 1 |
| J-05 | /legal/security | /legal/securite | legal | it-directors | How Harch secures its own platform: the implemented controls. | Control-family accordion | platform security policy | 2 | 2 |
| J-06 | /legal/data-processing-agreement | /legal/accord-traitement-donnees | placeholder | risk-compliance | Future data processing agreement. [PLACEHOLDER: enterprise contractual arrangements] | reserved — none until unblocked | data processing agreement | 3 | 4 |
| J-07 | /legal/acceptable-use | /legal/usage-acceptable | legal | all | Acceptable use of Harch services and site. | Clause jump navigation | acceptable use policy | 2 | 3 |

---

## 4. URL architecture

### 4.1 Locale prefixes — both languages explicit

| Rule | Decision |
|---|---|
| EN tree | `https://{origin}/en/{slug}` — English never served at `/` |
| FR tree | `https://{origin}/fr/{slug}` — identical structure, translated slugs |
| Root `/` | **302 redirect** via Accept-Language negotiation (fr → `/fr/`, else `/en/`); never serves content, carries no canonical, never in sitemap.xml |
| Locale roots | `/en/` and `/fr/` are the two home pages (A-01); they are the only URLs that end in `/` |
| Operator console | Authenticated app stays under `/console/*` — `noindex`, robots-disallowed, **excluded from this public map** (it is an application, not public pages) |
| Login | `/login` preserved, `noindex`, not in the public map |

### 4.2 Slug conventions

| Rule | EN | FR |
|---|---|---|
| Character set | lowercase ASCII `a–z 0–9 -` only | same — **accents stripped** (`é→e`, `è→e`, `ç→c`), apostrophes deleted (`conditions d'utilisation → conditions-utilisation`) |
| Language | English natural terms | **Translated French terms** — FR URLs must read naturally in French, never as copied English |
| Word budget | 1–4 words per segment, ≤ 30 chars per segment | same |
| Articles/prepositions | drop `the`, `a`, `of` where meaning survives | drop `le`, `la`, `les`, `l` always; keep `de`/`du` only when the compound breaks without it (`moteur-de-preuves`) |
| Content | nouns only — no verbs, no dates, no IDs, no version numbers | same |
| Depth | ≤ 3 segments after the locale prefix | same |
| Cognate exception | — | 7 documented rows where French genuinely uses the identical word: the locale roots (A-01), `/contact` (I-01), `/legal` (J-01), `/legal/cookies` (J-04), `/regions` (H-01), `/explorations` (G-01), `/explorations/architecture` (G-02). Acronym leaf segments (cvss, passi, nis2, dora, rgpd, hipaa, pci-dss, iso-27001, soc-2, rbac, xss, csrf, devsecops, red-teaming, zero-trust, zero-day) are identical by nature of the term |

### 4.3 Trailing-slash and case policy

- No URL ends in `/` except the two locale roots `/en/` and `/fr/`.
- Any trailing-slash variant (`/en/platform/`) issues **301 → clean** (`/en/platform`); same for uppercase or percent-encoded variants.
- All URLs lowercase; hyphen is the only separator; underscores forbidden.

### 4.4 Canonical and hreflang rules

| Signal | Value |
|---|---|
| Canonical (EN page) | `https://{origin}/en/{slug}` — self-referencing |
| Canonical (FR page) | `https://{origin}/fr/{slug}` — self-referencing; **never** cross-locale canonicals |
| hreflang | `en` → `/en/{slug}`, `fr` → `/fr/{slug}`, `x-default` → `/en/{slug}` |
| Parity gate | a page with no FR twin stays `noindex` until FR ships; both locales publish together |
| Parameters | locale never travels in `?lang=`; path-only |
| sitemap.xml | generated only from published pages, both locales, real `lastmod`; wave-4 reserved rows never appear |

### 4.5 Migration / legacy reconciliation

| Legacy route | Disposition | New route |
|---|---|---|
| `/` (EN content at root) | superseded by this decision | 302 → `/en/` (or `/fr/`) |
| `/fr/...` mirror-at-`/fr` pages | superseded | `/fr/` tree with translated slugs (per-page 301 map required at implementation) |
| `/technology` | 301 | `/en/platform` + `/fr/plateforme` |
| `/methodology` | 301 | `/en/trust/methodology` + `/fr/confiance/methodologie` |
| `/company`, `/contact`, `/capabilities`, `/platform/*` (public) | preserved structure, new locale prefixes | 301 to `/en/...` and `/fr/...` equivalents |

---

## 5. Hub-and-spoke internal linking model

### 5.1 Family hubs (the spokes' parents)

Every family hub (A-01, B-01, C-01, D-01, D-12, E-01, F-01, G-01, H-01, I-01→utility nav, J-01)
acts as: (a) complete index of its family's published pages with status chips; (b) the canonical
breadcrumb parent; (c) the footer column for its family (footer = crawl-equity backstop, exposing
every published page — the sitemap in HTML).

### 5.2 Cross-link rules (anti-fragmentation weave, enforced at build)

| From | Must link to |
|---|---|
| Every capability page (B) | ≥ 2 industries it serves, ≥ 2 concept explainers (F), its Trust counterpart (E), the matching exploration (G) |
| Every platform page (C) | its Trust counterpart (C-06→E-03, C-07→E-05, C-05→E-10), the architecture explorer (G-02), ≥ 1 glossary term |
| Every industry page (D) | ≥ 2 capabilities, ≥ 1 concept, ≥ 1 regulatory glossary term (financial→DORA, healthcare→GDPR/HIPAA, retail→PCI DSS, public→NIS2) |
| Every audience journey (D-13…D-19) | step-by-step links across B, C, E, F — sequences shared content, never clones it |
| Every concept explainer (F) | 3 related concepts + 2 glossary terms; glossary terms link to their canonical concept page when one exists (glossary defines, concept explains — never both) |
| Every interactive exploration (G) | the implemented platform page it illustrates + the transparency page (E-12) |
| Every regional hub (H) | relevant industries + the Morocco fact base (H-02) or its long-term-objective label |
| Every page | locale twin (language switcher preserves path), home, family hub |

### 5.3 Breadcrumb policy

- Pattern: `Home / Family / Page` (3 crumbs) as the norm; `Home / Family / Section / Page` (4 crumbs) only at the depth ceiling (section pages under capabilities, insights, glossary, guides, legal).
- Localized crumb labels (e.g. `Accueil / Plateforme / Architecture`), `BreadcrumbList` JSON-LD per locale, breadcrumbs on every page except the locale roots.
- Breadcrumbs double as depth policing: a page needing a fifth crumb is too deep and gets restructured.

### 5.4 Navigation and distance guarantees

- Primary nav: 5 mega-menu families (Capabilities, Industries, Platform, Trust, Insights) + "I am a…" audience panel; Company/Careers/Newsroom/Contact/Legal in utility bar and footer.
- Every page reachable in ≤ 3 clicks from home via mega-menus + footer.
- Build-time link audit: verifies the §5.2 minimums, breadcrumb shape, hreflang pairs, and that every published page has ≥ 1 working interactive element.

---

## 6. Page-count reconciliation

| Family | Pages | Wave 1 | Wave 2 | Wave 3 | Wave 4 |
|---|---|---|---|---|---|
| A Brand & Home | 8 | 4 | 3 | 0 | 1 |
| B Capabilities & Services | 14 | 4 | 3 | 4 | 3 |
| C Platform & Technology | 14 | 9 | 5 | 0 | 0 |
| D Industries & Audiences | 19 | 2 | 9 | 8 | 0 |
| E Trust, Methods & Compliance | 12 | 4 | 4 | 3 | 1 |
| F Insights & Resources | 95 | 2 | 29 | 49 | 15 |
| G Interactive Explorations | 8 | 1 | 4 | 3 | 0 |
| H Regional Hubs | 5 | 0 | 1 | 2 | 2 |
| I Contact, Support & Onboarding | 5 | 1 | 2 | 2 | 0 |
| J Legal & Policies | 7 | 3 | 2 | 1 | 1 |
| **Total** | **187** | **30** | **62** | **72** | **23** |

Tier distribution: **1 (core) = 33 · 2 (supporting) = 104 · 3 (long-tail) = 50** (per CSV).
Ceiling check: 187 ≤ 200 — 13 slots of headroom reserved for genuinely earned pages later; growth is
gated (parity, honesty label, cross-link audit, effort register), never date-scheduled.

---

## 7. Wave 1 "core 30" shortlist

Rationale pattern: the honest identity + the implemented platform story + the trust model + legal
basics — every page in EN+FR at parity, no placeholders.

| # | PageID | Page | Rationale (1 line) |
|---|---|---|---|
| 1 | A-01 | Home | Single front door; the one implemented interactive (pipeline selector) plus audience routing. |
| 2 | A-02 | Manifesto | The positioning document — AI workforce as operational workforce, outcomes not agent access. |
| 3 | A-03 | About | Who is building this: HarchCorp parent, Morocco base, development stage. |
| 4 | A-04 | Operating principles | The four non-negotiables in one page; anchors every later claim. |
| 5 | B-01 | Capabilities hub | Family index with honesty labels — the door for all capability pages. |
| 6 | B-02 | Security assessments | First capability direction; mirrors the implemented assessment workflow. |
| 7 | B-03 | Vulnerability management | Second direction; the finding lifecycle is implemented in code. |
| 8 | B-07 | Engagement lifecycle | What an engagement looks like end-to-end — executives' first question. |
| 9 | C-01 | Platform hub | The proprietary platform story begins here; subsystem grid with status chips. |
| 10 | C-02 | Platform architecture | Modular monolith + boundaries — implemented and tested. |
| 11 | C-03 | AI workforce | The differentiator page: agents with infrastructure-enforced permissions. |
| 12 | C-04 | Task lifecycle | The state machine — the most concrete implemented artifact. |
| 13 | C-05 | Model gateway | GLM-first, registry, budgets, mock provider — governance made visible. |
| 14 | C-06 | Evidence engine | Hash-verified evidence records — the trust backbone. |
| 15 | C-07 | Validation | Human validation gates and separation of duties. |
| 16 | C-08 | Reporting | Drafts become finalized, attributable reports. |
| 17 | C-09 | Security architecture | The platform's own defenses: RBAC, isolation, audit trail. |
| 18 | D-01 | Industries hub | Sector framing door at launch; sector pages arrive in wave 2. |
| 19 | D-12 | Audiences hub | "I am a…" — the adaptive-navigation signature, one click twelve doors. |
| 20 | E-01 | Trust hub | How trust is engineered, not claimed — index of the trust model. |
| 21 | E-02 | Methodology | Authorization, execution, validation, reporting — the mission method. |
| 22 | E-04 | Authorization | No mission without written authorization and bounded scope. |
| 23 | E-05 | Human oversight | Who is accountable: humans validate every determination. |
| 24 | F-01 | Insights hub | Knowledge hub opens with indexes; content follows in later waves. |
| 25 | F-09 | Concepts index | The explainer library index — flywheel entry point. |
| 26 | G-01 | Explorations hub | Index for the interactive family; every demo labeled illustrative. |
| 27 | I-01 | Contact | The single honest conversion point of the development stage. |
| 28 | J-02 | Privacy (skeleton) | Legally required at launch; carries a visible in-preparation notice. |
| 29 | J-03 | Terms (skeleton) | Legally required at launch; same in-preparation discipline. |
| 30 | J-04 | Cookies | Minimal disclosure; no trackers exist, so the page is honest and small. |

---

## 8. Placeholder register — pages blocked on founder open decisions

Exact decision names quote `docs/00_FOUNDER_CONTEXT.md`. Blocked pages hold reserved URLs
(prevents collisions, link rot), stay out of sitemap.xml, and carry no required interactive
element until unblocked.

| PageID | Page | Blocking founder decision | Unlock condition |
|---|---|---|---|
| A-06 | HarchCorp (about) | "Legal incorporation and ownership structure; initial capital" | Founder confirms structure facts; page publishes with real facts only |
| B-12 | Capabilities roadmap detail | "Exact first commercial service" | First service confirmed; sequencing written without dates |
| B-13 | Pricing | "Exact first commercial service and initial pricing" | Founder decides pricing; page then builds (never before) |
| B-14 | Case studies | No completed engagements exist; nothing may be invented | Real, referenceable client work exists with written consent |
| E-11 | Compliance approach | "PASSI qualification strategy" | Founder defines the strategy; no certification claims before |
| H-04 | Middle East hub | Market-entry sequencing; "final hosting and data-residency strategy" | Founder confirms priority + residency facts; long-term-objective labeling only |
| H-05 | North America hub | Market-entry sequencing; "final hosting and data-residency strategy" | Same as H-04 |
| J-06 | Data processing agreement | "Enterprise contractual arrangements" | Contract framework exists; verified legal text |
| F-92 | Research index | No real research notes exist yet | First genuine research note is written |
| J-02/J-03 | Privacy + Terms | "Legal incorporation and ownership structure" | Verified legal text replaces skeleton — pages are live but conditional (in-preparation notices mandatory) |

Dynamic collections governed by the same discipline (never fabricated): newsroom articles (A-08),
careers role pages (A-07), research notes (F-92), additional glossary long tail beyond the 48
mapped terms.

---

*End of sitemap v1. Machine-readable mirror: `docs/design/03_sitemap-v1.csv` (same 187 rows,
columns: page_id, family, slug_en, slug_fr, template, audience, purpose, interactive_element,
keyword_cluster, tier, wave).*
