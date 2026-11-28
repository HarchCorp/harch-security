#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Research Task 2 — Audience segmentation & journey architecture.
Harch Security brand-site redesign (pre-launch marketing site, EN + FR).

Generates: /home/z/my-project/research/02_audience_journeys.json

Integrity notes:
- Personas are ARCHETYPES (composite role descriptions), NOT real clients.
- No facts about Harch Security itself are asserted; unverified items are
  marked TBD-FROM-CLIENT.
- Mentions of public standards/regulators (GDPR/RGPD, NIS2, ISO 27001, CNIL,
  ANSSI, ENISA, NIST) describe the environment/vocabulary, never the
  certification status of Harch Security.
- No live web access in the sandbox: meta.method = EXPERT_SYNTHESIS;
  sources are public research programs cited directionally, with no
  statistics extracted or claimed.
- Interactive modules referenced for this pre-launch site use synthetic
  demo data with clear labeling, per project constraints.
"""

import json
import os

OUTPUT_PATH = "/home/z/my-project/research/02_audience_journeys.json"

REGION = "Francophone markets + international (exact geography TBD-FROM-CLIENT)"

META = {
    "task_id": 2,
    "researched_at": "2026-11-28T00:00:00Z",
    "sources": [
        "Gartner — B2B buying journey / buying-group research program — https://www.gartner.com (directional reference; no statistics extracted or cited)",
        "Forrester — B2B buyer journey and technology buying studies — https://www.forrester.com (directional reference; no statistics extracted or cited)",
        "ISACA — State of Cybersecurity survey series — https://www.isaca.org (security leadership context; directional)",
        "IAPP — privacy / DPO profession resources — https://www.iapp.org (DPO persona context; directional)",
        "CNIL — RGPD guidance and compliance resources (French data protection authority) — https://www.cnil.fr (francophone regulatory context)",
        "ANSSI — French national cybersecurity agency guidance — https://cyber.gouv.fr (francophone security context)",
        "ENISA — Threat Landscape publication series — https://www.enisa.europa.eu (threat-pressure context)",
        "NIST — Cybersecurity Framework documentation — https://www.nist.gov (framework vocabulary used descriptively)",
    ],
    "method": (
        "EXPERT_SYNTHESIS — no live web access was available in the sandbox environment, so the public "
        "research programs listed in sources were used as directional grounding only; no statistics, figures "
        "or specific findings were extracted or cited from them. All six personas are ARCHETYPES (composite, "
        "role-based descriptions of typical audience members), not real or identifiable clients of Harch "
        "Security; the journey stages describe general B2B security-services buying behavior (buying "
        "committees, evidence-first compliance behavior, SMB de-facto buyers, candidate-side employer "
        "evaluation). No facts, numbers, awards, clients, certifications, partnerships or metrics about "
        "Harch Security itself are asserted anywhere in this file; anything unverified is marked "
        "TBD-FROM-CLIENT. Mentions of public standards and regulators (GDPR/RGPD, NIS2, ISO 27001, CNIL, "
        "ANSSI, ENISA, NIST) describe the regulatory environment and shared vocabulary, not any claim about "
        "the certification status of Harch Security. Interactive modules referenced throughout use "
        "synthetic demo data with clear labeling, per project constraints for this pre-launch site."
    ),
}

# ---------------------------------------------------------------------------
# (A) PERSONAS — archetypes, not real clients
# ---------------------------------------------------------------------------

PERSONAS = [
    {
        "id": "p1",
        "name": "The Accountable Shield",
        "role": "CISO / Head of Information Security (mid-to-large enterprise)",
        "org_size": "Mid-to-large enterprise (roughly 1,000+ employees; illustrative band, TBD-FROM-CLIENT)",
        "region": REGION,
        "goals": [
            "Build and defend a security program that survives board and auditor scrutiny",
            "Reduce risk without slowing down the business or engineering teams",
            "Meet regulatory expectations (GDPR/RGPD, NIS2-style obligations, ISO 27001-style alignment) with documented evidence",
            "Improve incident response readiness before it is tested for real",
            "Stretch a lean security budget across a growing attack surface",
        ],
        "pains": [
            "Board-level pressure spikes after any incident — their own or a named peer company's",
            "Vendor fatigue: too many tools and pitches, too few verifiable outcomes",
            "Chronic security talent shortage; the internal team is overloaded and permanently on-call",
            "Risk is hard to quantify in terms the board accepts and remembers",
            "Expanding regulatory burden (GDPR/RGPD, NIS2-style rules, sector rules) landing on the same small team",
            "Incident response plans exist on paper, but confidence that they would work under pressure is low",
        ],
        "triggers": [
            "An incident at their own company or at a named peer company",
            "A painful or failed audit finding that publicly questions the program",
            "New or hardened regulation (GDPR enforcement, NIS2-style obligations)",
            "Cyber-insurance renewal demanding evidence of controls",
            "A board mandate to fix security after media coverage",
            "M&A due diligence exposing security gaps",
        ],
        "decision_role": "Buyer (primary) and user; brings a CIO/CFO-level sponsor for budget sign-off",
        "information_sources": [
            "Analyst research and vendor-neutral comparisons",
            "Peer CISO networks, professional communities and security conferences",
            "Vendor whitepapers, technical blogs and public incident post-mortems",
            "Regulator and standards-body publications (e.g., CNIL, ANSSI, ENISA, ISO, NIST vocabulary)",
        ],
        "objections": [
            "Another vendor with the same promises and no verifiable evidence",
            "Cannot verify team quality, certifications or references pre-engagement",
            "Opaque scoping and pricing that only resolves after a long sales cycle",
            "Fear of lock-in or dependency on a single smaller provider",
            "Unclear whether the provider understands their regulated industry",
        ],
        "kpis": [
            "Audit pass rate and speed of closing findings",
            "Mean time to detect / respond (MTTD/MTTR) on real incidents",
            "Security maturity trend against a recognized framework",
            "Security cost versus risk reduction (efficiency of spend)",
        ],
        "content_needs": [
            "Maturity assessment against recognizable frameworks",
            "Incident response playbook samples and tabletop methodology",
            "Board-reporting templates (risk expressed in business language)",
            "Regulatory mapping (GDPR/RGPD, NIS2-style, ISO 27001-style controls)",
            "Deep technical whitepapers that prove practitioner-level expertise",
        ],
        "first_entry_pages": [
            "Home (cinematic brand credibility in the first five seconds)",
            "Services — hub plus managed security / incident response detail pages",
            "Insights — whitepapers and case studies",
            "Tools — security maturity self-assessment module (synthetic demo data, clearly labeled)",
        ],
    },
    {
        "id": "p2",
        "name": "The Reluctant Guardian",
        "role": "IT Director / IT Manager (SMB, de-facto security buyer)",
        "org_size": "SMB, roughly 20–500 employees (illustrative band)",
        "region": REGION,
        "goals": [
            "Keep systems, email and backups secure without dedicated security staff",
            "Answer client security questionnaires without panic",
            "Meet baseline GDPR/RGPD obligations without a legal department",
            "Get security that fits an SMB budget and workload",
            "Sleep at night without being the single point of failure",
        ],
        "pains": [
            "No time, budget or specialists — security is one hat among many",
            "Vendor material is enterprise-sized, jargon-heavy and oversized for their reality",
            "Fear of being personally blamed if something gets breached",
            "Alert fatigue from tools that generate noise instead of answers",
            "Compliance asks (questionnaires, audits) arrive with deadlines and no playbook",
            "Vivid peer horror stories about ransomware hitting companies just like theirs",
        ],
        "triggers": [
            "A phishing incident or suspicious event that landed in a user's inbox",
            "Ransomware or breach news affecting a similar-sized local company",
            "A major client's security questionnaire or audit requirement",
            "Cyber-insurance renewal requiring documented controls",
            "GDPR-related complaint or supervisory-authority attention (e.g., CNIL in France)",
        ],
        "decision_role": "Buyer (practical, hands-on) and primary user; needs executive approval from the CEO/COO (p4)",
        "information_sources": [
            "Search engines and comparison content",
            "IT communities, forums and peer IT-manager word-of-mouth",
            "LinkedIn posts and short video explainers",
            "Recommendations from their MSP, IT partner or insurer",
        ],
        "objections": [
            "Too expensive for a company our size",
            "We are too small to be a target (rationalized inaction)",
            "Will this add hours to my week instead of removing them?",
            "Can I trust a smaller / pre-launch firm with something this critical?",
            "Can we keep our current stack (e.g., Microsoft 365) and existing tools?",
        ],
        "kpis": [
            "Downtime and disruption avoided",
            "Share of critical patches applied on time; phishing simulation results",
            "Passing client questionnaires and audits without escalation",
            "Cyber-insurance renewal at an acceptable premium",
        ],
        "content_needs": [
            "Plain-language SMB security guides (no unexplained jargon)",
            "A prioritized starter path: what to fix first with limited time",
            "Phishing and user-awareness content they can forward to colleagues",
            "A transparent packaging/pricing approach for budget conversations",
            "Practical hardening guides (email, backups, endpoints)",
        ],
        "first_entry_pages": [
            "Home (does this brand talk to SMBs like me?)",
            "Services — SMB packaged services (managed security, awareness, audit preparation)",
            "Tools — free interactive checklists and risk quick-scan (synthetic demo data, clearly labeled)",
            "Insights — plain-language guides and glossary",
        ],
    },
    {
        "id": "p3",
        "name": "The Evidence Keeper",
        "role": "Compliance officer / Data Protection Officer (DPO), audit-driven",
        "org_size": "Mid-to-large enterprise, or external DPO serving several SMBs",
        "region": REGION,
        "goals": [
            "Demonstrable compliance with GDPR/RGPD and sector regulation at audit time",
            "A complete, organized evidence trail produced by others, not rebuilt by them",
            "Breach-notification and response procedures that would survive supervisory-authority scrutiny",
            "Minimize personal exposure as the accountable DPO/compliance lead",
            "Keep security outputs and legal language aligned across FR and EN",
        ],
        "pains": [
            "Evidence scattered across teams, tools and inboxes",
            "Security outputs are technical; auditors and regulators want control-mapped evidence",
            "Brought in late — after decisions have already created compliance rework",
            "Constantly evolving rules (GDPR guidance, NIS2-style obligations) to track",
            "Supervisory-authority inquiries arrive with hard deadlines",
            "Being the unpopular gatekeeper between business ambition and obligation",
        ],
        "triggers": [
            "Audit calendar milestones (internal, client or certification audits)",
            "A regulator or supervisory-authority inquiry",
            "A data breach triggering the 72-hour GDPR notification clock",
            "New or updated regulation and enforcement guidance",
            "Customer due-diligence or vendor-risk questionnaires",
        ],
        "decision_role": "Gatekeeper / influencer with effective veto power; evaluator of evidence quality",
        "information_sources": [
            "Regulator guidance (e.g., CNIL and European authorities) and standards bodies",
            "Professional compliance and privacy communities (e.g., IAPP-style networks)",
            "Legal counsel and external auditors",
            "Peer DPO networks and template exchange groups",
        ],
        "objections": [
            "Vendor paperwork that does not survive a real audit",
            "Reports that do not map to my control framework or language",
            "Unverifiable claims of certification or methodology",
            "Bilingual gap: FR legal terminology versus EN technical terminology",
            "Tools that generate document volume instead of usable evidence",
        ],
        "kpis": [
            "Audit findings (number, severity, closure speed)",
            "Share of controls with current, retrievable evidence",
            "Time-to-evidence when an auditor or regulator asks",
            "Notification-deadline compliance under stress",
        ],
        "content_needs": [
            "Framework mapping matrices (service outputs mapped to GDPR/NIS2/ISO-style controls)",
            "Sample deliverables clearly labeled as synthetic demonstrations",
            "Breach-notification workflow documentation",
            "Compliance calendar and readiness checklists",
            "A rigorous glossary bridging FR legal and EN technical vocabulary",
        ],
        "first_entry_pages": [
            "Insights — whitepapers and the glossary",
            "Services — audit, compliance and data-protection services",
            "Tools — compliance readiness checklist module (synthetic demo data, clearly labeled)",
            "About — certifications and team credibility (verified content only)",
        ],
    },
    {
        "id": "p4",
        "name": "The Sleepless Sponsor",
        "role": "Executive sponsor — CEO / COO of an SMB (budget approver)",
        "org_size": "SMB, roughly 20–500 employees",
        "region": REGION,
        "goals": [
            "Business continuity — the company survives a bad week",
            "Protect revenue, customer trust and the company's reputation",
            "Satisfy insurers, major clients and contractual security clauses",
            "Understand risk in money and days, not in acronyms",
            "Avoid the personal embarrassment of a preventable incident",
        ],
        "pains": [
            "Security language is impenetrable; choices feel blind",
            "Unclear return on investment for money spent on nothing happening",
            "Ransomware business-interruption horror stories are vivid and close",
            "Time poverty — cannot attend a six-week evaluation",
            "Cannot independently judge whether a provider is competent",
        ],
        "triggers": [
            "A peer CEO's company breached — or local press coverage of an incident",
            "Cyber-insurance renewal with new security requirements or price",
            "A major client demanding security guarantees or certification evidence",
            "Board or shareholder questions about cyber risk",
        ],
        "decision_role": "Economic buyer (budget approver); relies on the IT director (p2) as the trusted interpreter",
        "information_sources": [
            "Business press and general media coverage",
            "Peer CEO and business-association networks",
            "Their IT manager (p2) — the trusted interpreter",
            "Insurer and bank relationship managers",
        ],
        "objections": [
            "What is the ROI — what do we get for the money?",
            "We already have IT people for this",
            "It will not happen to us; we are not a bank",
            "The last quote was enterprise-priced and vague",
        ],
        "kpis": [
            "Days of business interruption avoided",
            "Insurance renewal success and premium trajectory",
            "Client retention where security was a condition",
            "Total cost of security versus the cost of a bad week",
        ],
        "content_needs": [
            "One-page executive briefings in plain business language",
            "Risk framed financially (impact scenarios, not probabilities and acronyms)",
            "Anonymized / generic incident narrative walk-throughs",
            "A shareable one-page summary their IT lead can hand them",
        ],
        "first_entry_pages": [
            "Home (trust at a glance for a non-technical executive)",
            "About — story and credibility (verified content only)",
            "Insights — executive guides and glossary",
            "Contact — request an executive briefing",
        ],
    },
    {
        "id": "p5",
        "name": "The Craft-Led Builder",
        "role": "Job candidate — security engineer / consultant (careers page audience)",
        "org_size": "Individual professional evaluating a security services employer",
        "region": REGION,
        "goals": [
            "Do meaningful, hands-on security work with real client impact",
            "Grow across disciplines (offensive testing, detection, incident response, GRC)",
            "Work with experienced mentors and a serious technical culture",
            "Fair, transparent compensation and sustainable on-call (no burnout)",
            "Join a brand they can be proud of as it grows",
        ],
        "pains": [
            "SOC roles sold as exciting that turn out to be alert-churning factories",
            "Career ladders unclear; progression depends on politics",
            "Stale tooling and checkbox compliance work",
            "Burnout culture with heroic on-call and no rotation",
            "Opaque hiring processes that drag for weeks",
        ],
        "triggers": [
            "A job-board alert or recruiter / LinkedIn outreach",
            "A friend or former colleague refers them",
            "CTF, hackathon or community exposure to the team",
            "A dissatisfaction spike at their current employer (on-call overload, blocked growth)",
        ],
        "decision_role": "Candidate — the reverse buyer evaluating the employer as the product",
        "information_sources": [
            "LinkedIn and professional networks",
            "Employer-review platforms and word-of-mouth",
            "Company careers pages, engineering blogs, public tools and CTF profiles",
            "Referrals from trusted peers",
        ],
        "objections": [
            "Unknown brand with no public track record yet (pre-launch)",
            "Is compensation transparent and market-fair?",
            "What are the real on-call expectations?",
            "Will I be doing checkbox work or real security?",
        ],
        "kpis": [
            "Clarity and speed of the hiring process (respect signals)",
            "Quality of work and learning curve after joining",
            "Being able to point publicly to team craft and content",
        ],
        "content_needs": [
            "Real team and leadership introduction (verified bios only)",
            "Career ladder and role descriptions with honest expectations",
            "Technical articles and public tooling showing engineering craft",
            "A transparent, time-boxed hiring process description",
        ],
        "first_entry_pages": [
            "About — careers page and team",
            "Insights — technical articles demonstrating craft",
            "Tools — public interactive modules as a work-quality signal",
            "Home (brand pride check: is this company going somewhere?)",
        ],
    },
    {
        "id": "p6",
        "name": "The Signal Seeker",
        "role": "Journalist / industry analyst / prospective partner (non-client audience)",
        "org_size": "Media outlet, analyst firm, or prospective partner (MSP, insurer, technology vendor)",
        "region": REGION,
        "goals": [
            "Find citable, credible expert sources on security topics",
            "Benchmark and shortlist credible providers for coverage or research",
            "Find partners that complement their own services (MSP, insurer, technology)",
            "Verify claims quickly — facts before a deadline",
        ],
        "pains": [
            "Marketing fluff and unverifiable claims",
            "Thin About pages, no press kit, no named humans",
            "Pre-launch companies are especially hard to evaluate",
            "Outdated content and dead contact paths",
        ],
        "triggers": [
            "Covering a security story or market trend",
            "A client or reader asking for a vendor shortlist",
            "A service gap in their own offering (partner search)",
            "A conference or introduction creating a first touch",
        ],
        "decision_role": "Influencer and external champion; not a direct buyer but a reputation multiplier",
        "information_sources": [
            "Press releases, media and analyst briefings",
            "Industry news, newsletters and social feeds",
            "Referrals and conference conversations",
            "Company sites: About, press kit and public documentation",
        ],
        "objections": [
            "No public track record yet — is there a real story and team?",
            "Claims I cannot check (certifications, clients, numbers)",
            "Unclear differentiation from every other security firm",
            "No named, contactable human for follow-ups",
        ],
        "kpis": [
            "Completeness and accuracy of the press kit / fact sheet",
            "Citations, mentions or analyst-list inclusion",
            "Qualified partnership conversations started",
        ],
        "content_needs": [
            "A factual, checkable press kit and one-page fact sheet",
            "Founding story, leadership bios and a contactable comms contact",
            "A clear partner program outline (or honest TBD-FROM-CLIENT status)",
            "Thought-leadership content with a genuine practitioner voice",
        ],
        "first_entry_pages": [
            "About — story, team, certifications (verified only)",
            "Insights — articles and whitepapers as proof of expertise",
            "Contact — press and partnership inquiries",
            "Home (brand positioning in one view)",
        ],
    },
]

# ---------------------------------------------------------------------------
# (B) JOURNEY MAPS — full 7-stage maps for p1, p2, p3; condensed for p4–p6
# ---------------------------------------------------------------------------

JOURNEY_P1 = {
    "persona_id": "p1",
    "stages": [
        {
            "stage": "unaware",
            "actions": [
                "Runs the existing security program through daily operations",
                "Skims industry press and peer-group chatter without vendor focus",
                "Rebalances priorities around the latest incident news",
            ],
            "questions": [
                "Is our program actually enough, or just organized enough to look like it?",
                "What would I have to tell the board if a peer company were breached tomorrow?",
            ],
            "emotional_state": "Busy confidence over a background hum of unresolved risk.",
            "site_touchpoints": [
                "None yet — indirect brand impressions only (press, peers, events)",
            ],
            "content": [
                "Nothing yet; the only job at this stage is name familiarity for future recall",
            ],
            "primary_cta": "None at this stage",
            "friction_risks": [
                "Brand absent from the channels where CISOs actually form opinions (peers, technical content, events)",
                "Pre-launch anonymity means recall must be earned later through content quality",
            ],
        },
        {
            "stage": "awareness",
            "actions": [
                "Notices the brand via a peer discussion, an article or a whitepaper referral",
                "Lands on the home page from a search result or a shared link",
                "Skims the services hub to size the company up",
            ],
            "questions": [
                "Who is Harch Security and why have I not heard of them before?",
                "Do they operate at my scale and in my regulated sector?",
                "Are they services, product or both — and what is the actual angle?",
            ],
            "emotional_state": "Curious skepticism — interested but instantly testing for hype.",
            "site_touchpoints": [
                "Home",
                "Services — hub",
                "About — story",
            ],
            "content": [
                "Crisp positioning that names the audiences it serves",
                "Cinematic original imagery that signals seriousness (no cliché shortcuts)",
                "An honest who-we-serve framing that lets a CISO self-qualify in seconds",
            ],
            "primary_cta": "Explore services / read the positioning note",
            "friction_risks": [
                "Any stock-photo or cliché visual collapses trust immediately for this persona",
                "Vague positioning forces an early exit — CISOs triage fast",
            ],
        },
        {
            "stage": "research",
            "actions": [
                "Works through specific service pages (managed security, incident response, audit)",
                "Downloads or reads a technical whitepaper",
                "Tries an interactive tool such as a maturity self-assessment (synthetic demo data)",
                "Checks the glossary and insights depth for practitioner-level writing",
            ],
            "questions": [
                "How deep does this really go — enterprise-grade or repackaged basics?",
                "Do their outputs map to my frameworks (GDPR/RGPD, NIS2-style, ISO 27001-style)?",
                "What does delivery look like week to week if I sign?",
            ],
            "emotional_state": "Methodical and time-pressed; probing for substance behind the polish.",
            "site_touchpoints": [
                "Services — service detail pages",
                "Insights — whitepapers and guides",
                "Tools — maturity self-assessment",
                "Insights — glossary",
            ],
            "content": [
                "Methodology transparency on service pages",
                "Framework mappings between deliverables and known controls",
                "Clearly labeled sample deliverables built on synthetic demo data",
                "Technical writing that only practitioners could have written",
            ],
            "primary_cta": "Run the maturity self-assessment / download the whitepaper",
            "friction_risks": [
                "Generic content that could belong to any vendor fails the practitioner sniff test",
                "Demo data without clear labeling reads as fake case studies — fatal",
            ],
        },
        {
            "stage": "comparison",
            "actions": [
                "Builds a shortlist of two to four providers, including the incumbent",
                "Compares scope, methodology, evidence quality and pricing model",
                "Verifies certifications and references where possible",
                "Briefs the internal team and the executive sponsor for a sanity check",
            ],
            "questions": [
                "Why change or add this provider versus our incumbent or a big consultancy?",
                "What drives total cost — and where does it stop scaling?",
                "What hard evidence exists beyond marketing claims?",
            ],
            "emotional_state": "Cautious and accountable — my name will be attached to this choice.",
            "site_touchpoints": [
                "Insights — case studies and comparison guides",
                "About — certifications (verified only)",
                "Tools — decision-support modules",
                "Contact",
            ],
            "content": [
                "A clearly articulated differentiation (what is done differently and why)",
                "A verified-only certifications page — unverified items must be marked TBD-FROM-CLIENT, never implied",
                "A how-to-evaluate-a-security-partner checklist that empowers fair comparison",
                "Transparent scoping logic, even before exact pricing specifics",
            ],
            "primary_cta": "Request a scoping conversation",
            "friction_risks": [
                "Unverifiable claims discovered at this stage poison all earlier trust",
                "A total absence of pricing anchors makes the internal justification memo impossible",
            ],
        },
        {
            "stage": "decision",
            "actions": [
                "Runs procurement, legal and vendor-risk review",
                "Exchanges security questionnaires and contractual SLAs",
                "Negotiates scope and commercials",
                "Secures executive / CFO sign-off",
            ],
            "questions": [
                "Are contractual commitments (SLAs, liabilities, exit) sound?",
                "Can we start with a bounded pilot or assessment before full scope?",
                "What does onboarding actually look like in the first two weeks?",
            ],
            "emotional_state": "High-stakes calm; relief arrives with every point of clarity.",
            "site_touchpoints": [
                "Contact",
                "Legal — terms and engagement documentation",
                "Services — engagement model",
                "Tools — pilot-friendly module (synthetic demo)",
            ],
            "content": [
                "A published engagement model (how engagements start, run and end)",
                "Pilot or assessment-first options that de-risk the first signature",
                "Plain-language summaries of contractual documents",
                "A named, senior contact rather than a generic inbox",
            ],
            "primary_cta": "Agree the pilot / sign the engagement",
            "friction_risks": [
                "Slow or bureaucratic responses at questionnaire stage signal future pain",
                "Legal friction or lock-in terms surface here and stall momentum",
            ],
        },
        {
            "stage": "onboarding",
            "actions": [
                "Runs kickoff and aligns interfaces, escalation and reporting cadence",
                "Integrates outputs into existing risk-management and board processes",
                "Verifies early deliverables against what was promised",
                "Reports first results to the board",
            ],
            "questions": [
                "Will weeks one to four look like the pitch or like silence?",
                "How do I pull status and evidence when the board asks?",
                "Who do I call at 3 a.m., and how fast do they answer?",
            ],
            "emotional_state": "Vigilance tempered by early wins; every promise is checked.",
            "site_touchpoints": [
                "Contact — named escalation path",
                "Insights — onboarding and operating-playbook content",
                "Tools — client-relevant modules (roadmap)",
            ],
            "content": [
                "An onboarding playbook that sets expectations before day one",
                "Reporting samples so the CISO knows which artifacts to expect",
                "Escalation-path documentation",
            ],
            "primary_cta": "None — relationship phase (site role: continuity and reference content)",
            "friction_risks": [
                "Expectation mismatch between sales promises and delivery reality",
                "Radio silence in weeks two to three is where trust is actually lost",
            ],
        },
        {
            "stage": "advocacy",
            "actions": [
                "Renews and expands scope to adjacent services",
                "Refers peers in CISO networks when asked who they use",
                "Agrees to co-create a case study (post-launch, consented)",
                "Speaks on panels referencing the working relationship",
            ],
            "questions": [
                "Is the renewal demonstrably justified by the year's outcomes?",
                "Is this good enough to stake my credibility on with peers?",
                "What is on their roadmap that we should expand into?",
            ],
            "emotional_state": "Proud sponsor — the provider has become part of the program.",
            "site_touchpoints": [
                "Insights — case studies (consented)",
                "Tools — new module announcements",
                "Contact — account continuity",
            ],
            "content": [
                "Renewal and roadmap briefings",
                "A referral program that makes sharing easy",
                "Shareable one-pagers the CISO can forward internally",
            ],
            "primary_cta": "Refer a peer / co-create the case study",
            "friction_risks": [
                "The brand becomes invisible between engagements and gets forgotten",
                "No shareable artifacts means advocacy never materializes even when goodwill exists",
            ],
        },
    ],
}

JOURNEY_P2 = {
    "persona_id": "p2",
    "stages": [
        {
            "stage": "unaware",
            "actions": [
                "Runs IT operations and firefighting with a very small team",
                "Parks security tasks behind urgent tickets",
                "Half-wonders about settings buried somewhere in the cloud admin console",
            ],
            "questions": [
                "Is our email and backup setup actually secure, or just configured?",
                "If ransomware hit a company our size, what would it mean for me personally?",
            ],
            "emotional_state": "Overloaded optimism — security is a background worry.",
            "site_touchpoints": [
                "None yet",
            ],
            "content": [
                "None yet — future familiarity may come via local business networks or search",
            ],
            "primary_cta": "None at this stage",
            "friction_risks": [
                "Belief that being small means being invisible to attackers",
                "No trigger event has yet converted worry into a search",
            ],
        },
        {
            "stage": "awareness",
            "actions": [
                "Searches after a scare, a questionnaire or an insurer prompt",
                "Clicks through from an ad, a peer referral or a LinkedIn post",
                "Skims the home page to check whether this is for companies their size",
            ],
            "questions": [
                "Is this for SMBs like us, or only for big enterprises?",
                "Can I get support in French (and in plain words)?",
                "Roughly, what does something like this cost?",
            ],
            "emotional_state": "Hopeful skepticism — one good experience could open the door.",
            "site_touchpoints": [
                "Home",
                "Services — hub",
                "Insights — plain-language guides",
            ],
            "content": [
                "SMB-first messaging that names their situation explicitly",
                "Bilingual clarity (FR and EN) with a plain-language promise",
                "Signals of pricing sanity for SMB budgets",
            ],
            "primary_cta": "Read the SMB starter guide",
            "friction_risks": [
                "An enterprise-heavy tone in the first screen loses them instantly",
                "No French-language path breaks the francophone journey",
            ],
        },
        {
            "stage": "research",
            "actions": [
                "Reads the SMB security starter guide end to end",
                "Runs a free interactive checklist or quick-scan tool (synthetic demo data)",
                "Uses the glossary to decode unfamiliar terms",
                "Checks a phishing-awareness article to share with colleagues",
            ],
            "questions": [
                "What do we actually need first — and what can honestly wait?",
                "Will this add hours to my week or remove them?",
                "Can we keep our current stack and cloud subscription?",
            ],
            "emotional_state": "Cautious pragmatism — looking for a prioritized path, not a lecture.",
            "site_touchpoints": [
                "Insights — guides",
                "Tools — interactive checklists",
                "Insights — glossary",
                "Services — SMB packages",
            ],
            "content": [
                "A prioritized first-90-days path written for one busy person",
                "Interactive tools that give instant, clearly labeled synthetic feedback",
                "A glossary that translates jargon inline",
            ],
            "primary_cta": "Download the SMB security checklist",
            "friction_risks": [
                "Content that assumes a security team exists",
                "Tools that demand registration before showing any value",
            ],
        },
        {
            "stage": "comparison",
            "actions": [
                "Compares two or three options, including doing it themselves and an MSP",
                "Asks peers in IT communities and their MSP for opinions",
                "Compares packages, support hours and lock-in terms",
            ],
            "questions": [
                "Managed service, on-demand consultant or our next hire — which fits us?",
                "What happens when something breaks at 2 a.m.?",
                "What is the real all-in monthly cost?",
            ],
            "emotional_state": "Decision fatigue — options blur into acronyms.",
            "site_touchpoints": [
                "Services — packaged offering",
                "Tools — needs and cost calculator (synthetic demo data)",
                "Contact",
            ],
            "content": [
                "A comparison table of what each engagement type includes",
                "Support-hours clarity expressed in human terms",
                "Transparent packaging logic (what moves the price up or down)",
            ],
            "primary_cta": "Request a tailored quote",
            "friction_risks": [
                "Hidden-feeling pricing discovered late in the process",
                "Overwhelming choice where one recommended default path is needed",
            ],
        },
        {
            "stage": "decision",
            "actions": [
                "Assembles a one-page justification for the CEO/COO (p4)",
                "Books a call to close the remaining questions",
                "Signs a pilot or starter engagement",
            ],
            "questions": [
                "How do I justify this to my CEO in one page?",
                "Is there a pilot so we can prove value before committing?",
                "What exactly happens in the first two weeks after signing?",
            ],
            "emotional_state": "Exposed — career risk if this choice goes badly.",
            "site_touchpoints": [
                "Contact",
                "Tools — budget justification helper (synthetic demo)",
                "Services — engagement model",
            ],
            "content": [
                "A one-page business justification template ready to forward upward",
                "Pilot and phased options with defined exit points",
                "A plain answer to what happens after we sign",
            ],
            "primary_cta": "Start the pilot / sign the starter engagement",
            "friction_risks": [
                "Stalling because the internal approval step is unsupported by any artifact",
                "Feeling oversold enterprise scope for an SMB reality",
            ],
        },
        {
            "stage": "onboarding",
            "actions": [
                "Coordinates access and scheduling around IT operations",
                "Joins kickoff and learns the escalation path",
                "Runs the first phishing simulation with staff",
                "Reports first wins to management",
            ],
            "questions": [
                "Will my users actually cooperate with the awareness steps?",
                "How fast will I see something concrete to show my boss?",
                "Who is my actual, named human contact?",
            ],
            "emotional_state": "Relieved but verifying — responsiveness checked against every promise.",
            "site_touchpoints": [
                "Contact",
                "Insights — user-awareness content to forward internally",
            ],
            "content": [
                "A first-30-days outline with visible milestones",
                "Forwardable awareness content for colleagues",
                "One named contact and one escalation path",
            ],
            "primary_cta": "None — delivery phase (site role: continuity content)",
            "friction_risks": [
                "Onboarding communications full of jargon undo the plain-language promise",
                "Slow first weeks feel like paid silence",
            ],
        },
        {
            "stage": "advocacy",
            "actions": [
                "Recommends the provider to peer IT managers in forums and meetups",
                "Provides a testimonial when asked",
                "Renews and considers broader packages",
            ],
            "questions": [
                "Did this year's renewal pay for itself in avoided pain?",
                "Can I honestly recommend them to a peer with my name attached?",
            ],
            "emotional_state": "Quiet pride — the choice aged well.",
            "site_touchpoints": [
                "Insights — guides and testimonials",
                "Tools — new modules worth sharing",
                "Contact",
            ],
            "content": [
                "A renewal summary of what was done and what it prevented",
                "Shareable checklists and tools peers will thank them for",
            ],
            "primary_cta": "Give a testimonial / refer a peer",
            "friction_risks": [
                "No shareable artifact exists to make referral frictionless",
                "Value delivered is invisible at renewal time without documentation",
            ],
        },
    ],
}

JOURNEY_P3 = {
    "persona_id": "p3",
    "stages": [
        {
            "stage": "unaware",
            "actions": [
                "Runs the compliance calendar and evidence collection across teams",
                "Chases control owners for overdue artifacts",
                "Prepares for the next internal or certification audit",
            ],
            "questions": [
                "Would our evidence survive an unannounced supervisory inquiry?",
                "Are we actually compliant, or just organized enough to look compliant?",
            ],
            "emotional_state": "A load-bearing, low-grade anxiety — audit day always approaches.",
            "site_touchpoints": [
                "None yet",
            ],
            "content": [
                "None — future recall will come via regulator-adjacent content and peer DPO networks",
            ],
            "primary_cta": "None at this stage",
            "friction_risks": [
                "Compliance content rarely reaches DPO channels",
                "Technical vendors rarely speak evidence language",
            ],
        },
        {
            "stage": "awareness",
            "actions": [
                "Encounters a whitepaper or compliance-readiness guide via search, counsel or a peer",
                "Opens the site to judge seriousness",
                "Notes whether bilingual legal vocabulary is handled properly",
            ],
            "questions": [
                "Do they produce audit-ready evidence, or just technical reports?",
                "Do they understand RGPD obligations in proper French terminology?",
                "Is this written by practitioners or by a marketing department?",
            ],
            "emotional_state": "Interested but exacting — evidence vocabulary is either present or absent.",
            "site_touchpoints": [
                "Insights — whitepapers",
                "Home",
                "Insights — glossary",
            ],
            "content": [
                "Whitepapers that map security services to control frameworks",
                "Glossary entries that correctly bridge FR legal terms and EN technical terms",
                "A sober, verifiable tone without unverifiable claims",
            ],
            "primary_cta": "Read the compliance-readiness whitepaper",
            "friction_risks": [
                "A single mistranslated legal term damages credibility permanently",
                "Marketing superlatives signal documentation that will not survive an audit",
            ],
        },
        {
            "stage": "research",
            "actions": [
                "Reads framework-mapping content and sample deliverables (clearly labeled synthetic demos)",
                "Runs a compliance readiness checklist tool",
                "Checks the certifications page for verified credentials only",
            ],
            "questions": [
                "How do their outputs map to my control framework?",
                "Can I see what a deliverable looks like before engaging?",
                "Who verifies their claims of methodology or certification?",
            ],
            "emotional_state": "Methodical — building an evidence-quality profile of the provider.",
            "site_touchpoints": [
                "Insights — whitepapers and sample deliverables",
                "Tools — compliance readiness checklist",
                "About — certifications (verified only)",
                "Services — audit and compliance services",
            ],
            "content": [
                "Sample deliverables with explicit synthetic-data labeling",
                "Framework mapping matrices (GDPR/NIS2/ISO-style)",
                "A verified-only certification listing, with TBD-FROM-CLIENT honesty for pending items",
            ],
            "primary_cta": "Run the compliance readiness checklist",
            "friction_risks": [
                "Sample artifacts that look templated or shallow",
                "Certifications implied but not verifiable — instant disqualification",
            ],
        },
        {
            "stage": "comparison",
            "actions": [
                "Shortlists audit and compliance support options (specialist firm, large audit firm, freelancer)",
                "Weighs documentation quality, sector knowledge and bilingual capability",
                "Consults the CISO (p1) and IT director (p2) on practical fit",
            ],
            "questions": [
                "Will their evidence format drop cleanly into my audit file?",
                "Do they understand DPO accountability sensitivities?",
                "How do they handle the conflict between business speed and compliance duty?",
            ],
            "emotional_state": "Exacting and quietly decisive — documentation is the differentiator.",
            "site_touchpoints": [
                "Services — audit and compliance",
                "Insights — case studies",
                "About — certifications (verified only)",
                "Contact",
            ],
            "content": [
                "Side-by-side deliverable comparisons versus typical alternatives",
                "Sector-specific compliance notes where applicable",
                "A named methodology rather than generic promises",
            ],
            "primary_cta": "Request a sample engagement walkthrough",
            "friction_risks": [
                "No visible sample of actual work products",
                "English-only documentation fails francophone audit contexts",
            ],
        },
        {
            "stage": "decision",
            "actions": [
                "Aligns with the CISO and IT director on the joint decision",
                "Runs legal and data-processing terms review",
                "Specifies deliverable formats and mapping requirements contractually",
            ],
            "questions": [
                "Are deliverable formats and control mappings contractually specified?",
                "Who signs off that the compliance mapping is correct?",
                "What happens if evidence arrives late during an audit window?",
            ],
            "emotional_state": "Careful formality — this is about accountability, not enthusiasm.",
            "site_touchpoints": [
                "Contact",
                "Legal — engagement terms",
                "Services — engagement model",
            ],
            "content": [
                "Deliverable specifications stated in plain terms",
                "Data-processing and confidentiality documentation ready for review",
                "Clear ownership of mapping accuracy",
            ],
            "primary_cta": "Sign the engagement letter",
            "friction_risks": [
                "Contract language that does not match the site's clarity",
                "Missing GDPR-appropriate processing terms stalls legal review",
            ],
        },
        {
            "stage": "onboarding",
            "actions": [
                "Connects the provider's outputs into the audit file",
                "Tracks first deliverables against the compliance calendar",
                "Chases gaps to closure with control owners",
            ],
            "questions": [
                "Do reports arrive in my framework's structure and language?",
                "How are gaps tracked to closure — and how fast?",
                "Can I regenerate evidence on demand when the auditor asks?",
            ],
            "emotional_state": "Cautious satisfaction — every clean artifact lowers the anxiety.",
            "site_touchpoints": [
                "Contact",
                "Insights — compliance workflow content",
            ],
            "content": [
                "Reporting samples in audit-ready structure",
                "A gap-tracking and closure methodology description",
                "Breach-notification workflow documentation",
            ],
            "primary_cta": "None — delivery phase (site role: continuity content)",
            "friction_risks": [
                "Deliverables that need rework into audit format erode goodwill fast",
                "Language inconsistency between FR and EN versions of reports",
            ],
        },
        {
            "stage": "advocacy",
            "actions": [
                "Presents the clean audit outcome to management",
                "Refers peer DPOs and compliance leads",
                "Cites the working model in internal training",
            ],
            "questions": [
                "Can I show this working relationship as a model internally?",
                "Which peers would genuinely benefit from this approach?",
            ],
            "emotional_state": "Vindicated — the audit went well and the evidence file held.",
            "site_touchpoints": [
                "Insights — case studies (consented)",
                "Tools — compliance modules",
                "Contact",
            ],
            "content": [
                "A shareable summary of audit outcomes (consented, factual only)",
                "Templates peers can adopt",
                "Continued regulator-watch updates",
            ],
            "primary_cta": "Refer a peer DPO / co-present the model",
            "friction_risks": [
                "Outcomes that are not documented leave advocacy with no artifact",
                "Post-audit silence lets the relationship fade",
            ],
        },
    ],
}

JOURNEY_P4 = {
    "persona_id": "p4",
    "stages": [
        {
            "stage": "awareness",
            "actions": [
                "Hears about the brand via local business circles, press, an insurer nudge or their IT manager",
                "Glances at the home page and the About story",
            ],
            "questions": [
                "Could this happen to us, and what would a bad week actually cost?",
                "Who do I even trust to judge something like this?",
            ],
            "emotional_state": "Uneasy pragmatism — wants a trusted interpreter, not a pitch.",
            "site_touchpoints": [
                "Home",
                "About — story and credibility",
            ],
            "content": [
                "A one-glance brand that feels institutional-grade without jargon",
                "The About story told in human, honest terms",
            ],
            "primary_cta": "Read the one-page executive briefing",
            "friction_risks": [
                "Cinematic style without substance reads as expensive fluff",
                "Techno-jargon in the first paragraph ends the visit",
            ],
        },
        {
            "stage": "decision",
            "actions": [
                "Receives the IT manager's one-page justification",
                "Joins one short call with the IT manager present",
                "Approves a bounded pilot budget",
            ],
            "questions": [
                "What do we get for the money — in days and disruptions avoided?",
                "Does this satisfy the insurer and our biggest client?",
                "If it goes wrong, how exposed are we contractually?",
            ],
            "emotional_state": "Decisive but dependent — trusting the trusted interpreter.",
            "site_touchpoints": [
                "Insights — executive guides",
                "Contact — executive briefing request",
                "Legal — plain-language terms",
            ],
            "content": [
                "An executive briefing that frames risk financially, without fabricated numbers",
                "A shareable one-pager the IT manager can hand over",
                "Insurance and client requirement mapping where applicable",
            ],
            "primary_cta": "Approve the pilot / request the executive briefing",
            "friction_risks": [
                "Justification materials that do not exist force the IT manager to improvise",
                "Pricing opacity makes approval feel like a blank cheque",
            ],
        },
        {
            "stage": "advocacy",
            "actions": [
                "Tells peer CEOs at association meetings",
                "Renews with visible pride in disasters avoided",
                "Provides a leadership testimonial (post-launch, consented)",
            ],
            "questions": [
                "Has this paid for itself in avoided disruption?",
                "Is this worth my personal endorsement with peers?",
            ],
            "emotional_state": "Quiet pride — a governance story that went right.",
            "site_touchpoints": [
                "About — story",
                "Insights — executive guides",
                "Contact",
            ],
            "content": [
                "A renewal narrative in business terms",
                "Peer-credible testimonial opportunities",
                "Brief updates that respect their time",
            ],
            "primary_cta": "Provide a leadership testimonial / refer a peer CEO",
            "friction_risks": [
                "Nothing shareable exists for peer conversations",
                "Value stays invisible because avoided incidents are never narrated",
            ],
        },
    ],
}

JOURNEY_P5 = {
    "persona_id": "p5",
    "stages": [
        {
            "stage": "awareness",
            "actions": [
                "Sees a job alert, LinkedIn post, referral or CTF/community touchpoint",
                "Opens the careers page and reads the team and technical articles",
            ],
            "questions": [
                "What kind of security work would I actually be doing day to day?",
                "Who leads the team and what is their technical background?",
            ],
            "emotional_state": "Hopeful due diligence — separating real craft from marketing.",
            "site_touchpoints": [
                "About — careers and team",
                "Insights — technical articles",
                "Home",
            ],
            "content": [
                "Honest role descriptions with real expectations",
                "Technical articles that only practitioners write",
                "A careers page showing the actual culture (verified content only)",
            ],
            "primary_cta": "Explore open roles",
            "friction_risks": [
                "Generic rockstar-ninja job language repels serious engineers",
                "No visible technical content signals checkbox work",
            ],
        },
        {
            "stage": "decision",
            "actions": [
                "Applies via a time-boxed, transparent process",
                "Interviews and meets future teammates",
                "Weighs the offer, the on-call model and the growth path",
            ],
            "questions": [
                "Is the hiring process respectful and fast — or a black hole?",
                "Is compensation transparent and market-fair?",
                "What are the real on-call expectations?",
            ],
            "emotional_state": "Evaluating the employer as carefully as the employer evaluates them.",
            "site_touchpoints": [
                "About — careers (hiring process page)",
                "Contact — recruitment contact",
            ],
            "content": [
                "A published, time-boxed hiring process",
                "Transparent compensation bands (TBD-FROM-CLIENT where not yet set)",
                "An honest on-call and rotation description",
            ],
            "primary_cta": "Apply / talk to the team",
            "friction_risks": [
                "A slow or opaque process silently loses top candidates",
                "Compensation opacity ends negotiations early",
            ],
        },
        {
            "stage": "advocacy",
            "actions": [
                "Refers friends and former colleagues",
                "Shares the company's technical content publicly",
                "Posts honest reviews on employer platforms",
            ],
            "questions": [
                "Can I refer my best friend here without embarrassment?",
                "Does the public brand make me proud to be associated with it?",
            ],
            "emotional_state": "Proud builder — employer brand confirmed by experience.",
            "site_touchpoints": [
                "About — careers (referral program)",
                "Insights — shareable articles",
                "Home",
            ],
            "content": [
                "A functioning referral program",
                "Public technical content worth sharing",
                "A brand they can point to as work we built",
            ],
            "primary_cta": "Refer a friend / share the work",
            "friction_risks": [
                "Post-hire reality contradicting careers-page promises",
                "No referral mechanism wastes existing goodwill",
            ],
        },
    ],
}

JOURNEY_P6 = {
    "persona_id": "p6",
    "stages": [
        {
            "stage": "awareness",
            "actions": [
                "Receives a briefing, press note, LinkedIn touch or conference introduction",
                "Opens About and Insights to size up credibility",
            ],
            "questions": [
                "Is there a real story and team here — or just a landing page?",
                "Can I verify any of the claims being made?",
            ],
            "emotional_state": "Professional skepticism on deadline — facts or nothing.",
            "site_touchpoints": [
                "About — story, team, certifications (verified only)",
                "Insights — articles",
                "Home",
            ],
            "content": [
                "A factual, checkable press kit and fact sheet",
                "Named humans with bios and a contactable comms contact",
                "Honest pre-launch status instead of inflated claims",
            ],
            "primary_cta": "Download the press kit / fact sheet",
            "friction_risks": [
                "Unverifiable superlatives are quote-killers for journalists",
                "No named contact makes follow-up impossible",
            ],
        },
        {
            "stage": "decision",
            "actions": [
                "Verifies claims, certifications and team credentials",
                "Cites the brand, shortlists it, or opens partnership talks",
                "Requests a briefing call",
            ],
            "questions": [
                "Is the press kit complete, accurate and up to date?",
                "Is the differentiation real versus the rest of the market?",
                "Is there a partnership model worth exploring?",
            ],
            "emotional_state": "Due-diligence mode — one factual error ends the interest.",
            "site_touchpoints": [
                "About — certifications (verified only)",
                "Insights — whitepapers",
                "Contact — press and partner form",
            ],
            "content": [
                "A partner program outline, or an honest TBD-FROM-CLIENT status",
                "Verifiable credentials (verified-only policy)",
                "A serious, analyst-ready briefing pack",
            ],
            "primary_cta": "Request a media or partner briefing",
            "friction_risks": [
                "Pre-launch anonymity without a compensating credible story",
                "Claims that dissolve under fact-checking",
            ],
        },
        {
            "stage": "advocacy",
            "actions": [
                "Cites the brand in articles or reports",
                "Includes it in shortlists and roundups",
                "Signs or expands a partnership",
            ],
            "questions": [
                "Has the brand consistently been accurate and responsive?",
                "Is this relationship worth my professional reputation?",
            ],
            "emotional_state": "Selective endorsement — reputation is the currency.",
            "site_touchpoints": [
                "Insights — thought leadership",
                "Contact — ongoing briefings",
                "About — newsroom",
            ],
            "content": [
                "Consistent, accurate public communication",
                "Embargo-friendly processes for journalists",
                "Partner success content (post-launch, consented)",
            ],
            "primary_cta": "Cite the brand / open the partnership",
            "friction_risks": [
                "Inconsistency between EN and FR claims across the two language trees",
                "A slow comms response arriving after deadline",
            ],
        },
    ],
}

JOURNEYS = [JOURNEY_P1, JOURNEY_P2, JOURNEY_P3, JOURNEY_P4, JOURNEY_P5, JOURNEY_P6]

# ---------------------------------------------------------------------------
# (C) INSIGHTS — decision unit, content gaps, moments of truth, JTBD
# ---------------------------------------------------------------------------

INSIGHTS = {
    "decision_unit": (
        "In mid-to-large enterprises (p1's world) the purchase is committee-shaped: the CISO owns both the "
        "problem and the shortlist, security engineers and IT evaluate technical fit, the compliance/DPO "
        "function (p3) holds an effective veto over anything that fails audit-evidence standards, and a "
        "CIO/CFO-level sponsor signs the budget. The CISO acts as the integrating buyer — gathering inputs, "
        "defending the choice to the board, and insisting on verifiable proof precisely because their "
        "personal credibility is attached to it. In SMBs (p2/p4's world) the unit is a triangle: the IT "
        "director (p2) is the de-facto buyer and trusted interpreter who assembles the shortlist and writes "
        "the justification; the CEO/COO (p4) approves the money in minutes rather than weeks, based on "
        "trust in that interpreter plus insurance and client pressure; and an external DPO or compliance "
        "counsel (p3, often external to the company) gatekeeps GDPR-era evidence expectations. In both "
        "shapes the same two currencies decide: verifiable evidence and a champion armed with shareable "
        "artifacts. The website must therefore never speak to a single viewer — every high-stakes page "
        "should arm the champion (p1 or p2) with something they can forward to the approver (p4) and show "
        "the gatekeeper (p3)."
    ),
    "content_gaps": [
        "A plain-language, prioritized SMB security starter path (first 90 days) for p2 — the most-requested artifact that generic vendors never write.",
        "Framework mapping matrices connecting service deliverables to GDPR/RGPD, NIS2-style and ISO 27001-style controls — the bridge between security language and audit language.",
        "Clearly labeled synthetic sample deliverables (audit report excerpt, incident-response playbook, board report) so p1/p3 can inspect work quality pre-engagement without any fabricated client claims.",
        "An executive briefing library framing risk in business and financial terms for p4 — shareable in one page.",
        "A transparent how-we-scope-and-price explanation (approach, drivers, packaging logic) even while exact numbers remain TBD-FROM-CLIENT.",
        "A verified-only certifications and credentials policy with explicit TBD-FROM-CLIENT handling — trust architecture, not decoration.",
        "Careers content with real craft signals for p5: technical articles, honest role descriptions, and a time-boxed hiring process.",
        "A press/partner kit with a factual fact sheet, named comms contact and honest pre-launch status for p6.",
        "A bilingual glossary bridging FR legal terminology and EN technical terminology, deep-linked across all content.",
        "How-to-choose-a-security-partner comparison checklists that let every persona self-qualify and shortlist fairly — including against competitors.",
    ],
    "moments_of_truth": [
        "The first five seconds on Home: cinematic original imagery either earns attention or confirms every stereotype (clichés are instant trust collapse for p1/p2).",
        "The first interaction with any Tools module: the demo must feel crafted, fast and honestly labeled as synthetic — it is read as a preview of work quality.",
        "The sample-deliverable page for p3: evidence quality is judged in one glance; template-looking output is disqualifying.",
        "The certifications / About page: one implied-but-unverified credential destroys trust built across dozens of pages — the verified-only policy is existential.",
        "The first contact response: the speed, seniority and human tone of the first reply is read as a preview of the future relationship.",
        "The bilingual seam: EN and FR versions disagreeing on a claim, term or tone is noticed by exactly the personas (p3, p6) whose trust is hardest to win back.",
    ],
    "jtbd": [
        "When a peer company gets breached, I want to quickly sanity-check my own gaps, so I can tell my board something concrete this week.",
        "When a client sends a 200-question security questionnaire, I want evidence I can attach, so I can answer it without panic or guesswork.",
        "When the audit is eight weeks out, I want to know exactly which controls lack evidence, so I can close them before the auditor arrives.",
        "When my CEO asks what we get for the money, I want a one-page plain-language answer, so the budget is approved in one meeting.",
        "When I see another vendor page of stock padlocks and hooded hackers, I want signs of real practitioners, so I can believe the claims enough to keep reading.",
        "When I am choosing where to spend my security career, I want to see the actual team and its work, so I can choose craft over alert-churn.",
        "When I write about this market, I want checkable facts and a named human, so I can cite without risking my own credibility.",
    ],
}

# ---------------------------------------------------------------------------
# BUILD + VALIDATE
# ---------------------------------------------------------------------------

def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    doc = {
        "meta": META,
        "personas": PERSONAS,
        "journeys": JOURNEYS,
        "insights": INSIGHTS,
    }

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # Validate: parse back and assert structure.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        parsed = json.load(f)

    assert set(parsed.keys()) == {"meta", "personas", "journeys", "insights"}
    assert len(parsed["personas"]) == 6, "expected 6 personas"
    assert len(parsed["journeys"]) == 6, "expected 6 journeys"

    persona_fields = [
        "id", "name", "role", "org_size", "region", "goals", "pains",
        "triggers", "decision_role", "information_sources", "objections",
        "kpis", "content_needs", "first_entry_pages",
    ]
    for persona in parsed["personas"]:
        for field in persona_fields:
            assert field in persona, f"persona {persona.get('id')} missing {field}"
        assert 3 <= len(persona["goals"]) <= 5
        assert 4 <= len(persona["pains"]) <= 6
        assert 3 <= len(persona["objections"]) <= 5
        assert 2 <= len(persona["kpis"]) <= 4
        assert 3 <= len(persona["content_needs"]) <= 5
        assert 2 <= len(persona["first_entry_pages"]) <= 4

    stage_fields = [
        "stage", "actions", "questions", "emotional_state",
        "site_touchpoints", "content", "primary_cta", "friction_risks",
    ]
    full_ids = []
    condensed_ids = []
    for journey in parsed["journeys"]:
        for stage in journey["stages"]:
            for field in stage_fields:
                assert field in stage, f"journey {journey['persona_id']} stage missing {field}"
            assert 2 <= len(stage["questions"]) <= 4
            assert len(stage["emotional_state"]) > 0
        if len(journey["stages"]) == 7:
            full_ids.append(journey["persona_id"])
        elif len(journey["stages"]) == 3:
            condensed_ids.append(journey["persona_id"])

    assert sorted(full_ids) == ["p1", "p2", "p3"], "full journeys must be p1-p3"
    assert sorted(condensed_ids) == ["p4", "p5", "p6"], "condensed journeys must be p4-p6"

    expected_stage_order = [
        "unaware", "awareness", "research", "comparison",
        "decision", "onboarding", "advocacy",
    ]
    for journey in parsed["journeys"]:
        expected = expected_stage_order if len(journey["stages"]) == 7 else ["awareness", "decision", "advocacy"]
        assert [s["stage"] for s in journey["stages"]] == expected

    insights = parsed["insights"]
    assert 6 <= len(insights["content_gaps"]) <= 10
    assert 4 <= len(insights["moments_of_truth"]) <= 6
    assert 5 <= len(insights["jtbd"]) <= 8
    assert len(insights["decision_unit"]) > 0

    size = os.path.getsize(OUTPUT_PATH)
    print(f"OK — wrote {OUTPUT_PATH} ({size} bytes)")
    print(f"personas: {len(parsed['personas'])} | journeys: {len(parsed['journeys'])} "
          f"(full: {full_ids}, condensed: {condensed_ids})")
    print(f"content_gaps: {len(insights['content_gaps'])} | moments_of_truth: "
          f"{len(insights['moments_of_truth'])} | jtbd: {len(insights['jtbd'])}")


if __name__ == "__main__":
    main()
