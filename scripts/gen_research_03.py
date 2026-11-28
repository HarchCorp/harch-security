#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_research_03.py — Research task 3/6: complete EN sitemap inventory (FR mirrored 1:1).

Project : MAKE HARCH SECURITY UNFORGETTABLE — public marketing site redesign (pre-launch).
Output  : /home/z/my-project/research/03_sitemap.json

Composition (166 EN pages; 166 FR mirrors carried on each row — no separate FR rows):
  home 1 · services 24 (hub + 10 services + 13 scope deep-dives) · industries 7 (hub + 6 sectors)
  insights 102 (hub + 4 category hubs + glossary hub + 30 articles + 12 guides + 7 whitepapers
                + 7 demo case studies + 40 glossary terms) · about 9 · tools 9 (hub + 8 modules)
  contact 3 · legal 6 · utilities 5

Locale convention (aligned with the repo's [locale] routing and prior design decisions):
  EN tree rooted at /en/…, FR tree rooted at /fr/…; the bare root / is a redirect only.
  Persona keys p1..p6 align with research/02_audience_journeys.json.

Guardrails: no fabricated facts (TBD-FROM-CLIENT markers); interactive modules and case
studies use clearly-labeled synthetic demo data; future dynamic articles are NOT counted.
"""
import json
import os
from collections import Counter

OUT_DIR = "/home/z/my-project/research"
OUT_PATH = os.path.join(OUT_DIR, "03_sitemap.json")
os.makedirs(OUT_DIR, exist_ok=True)

ALLOWED_TYPES = {"home", "hub", "service", "industry", "insight-hub", "article", "guide",
                 "whitepaper", "case-study", "glossary-term", "about", "careers", "tool",
                 "contact", "legal", "utility"}
ALLOWED_STAGES = {"awareness", "research", "comparison", "decision", "onboarding", "advocacy", "n.a."}
ALLOWED_PERSONAE = {"p1", "p2", "p3", "p4", "p5", "p6", "all"}

rows = []


def add(pen, pfr, ten, tfr, typ, parent, purpose, cta, persona, stage, cluster, prio, notes=""):
    rows.append(dict(pen=pen, pfr=pfr, ten=ten, tfr=tfr, typ=typ, parent=parent,
                     purpose=purpose, cta=cta, persona=persona, stage=stage,
                     cluster=cluster, prio=prio, notes=notes))


# ============================== HOME (1) ==============================
add("/en/", "/fr/",
    "Harch Security — Security services that stay ahead of threats",
    "Harch Security — Des services de sécurité qui gardent une longueur d'avance",
    "home", "",
    "Single cinematic brand entry that routes every persona to their fastest door: services, industries, tools or insights.",
    "Explore our services", "all", "awareness", "cybersecurity-services", 5,
    "Pre-launch homepage; hero and interactive service finder run on labeled demo data; company claims TBD-FROM-CLIENT.")

# ============================== SERVICES (24) ==============================
add("/en/services/", "/fr/services/",
    "Security services", "Services de sécurité", "hub", "",
    "Services hub orienting visitors by need (assess, test, monitor, respond, comply, lead) and routing to the right engagement.",
    "Find your service", "all", "research", "security-services", 5,
    "Aggregates 10 services + 13 scope deep-dives; every child has a distinct scope (no doorway duplicates).")

add("/en/services/security-posture-assessment/", "/fr/services/evaluation-posture-securite/",
    "Security posture assessment", "Évaluation de la posture de sécurité", "service", "/en/services/",
    "Baseline the organization's real security posture across people, process and technology and turn findings into a prioritized roadmap.",
    "Request an assessment", "p1,p2", "research", "security-posture-assessment", 5,
    "Offering outline drafted; delivery specifics and pricing TBD-FROM-CLIENT; no invented track record.")

add("/en/services/penetration-testing/", "/fr/services/tests-intrusion/",
    "Penetration testing", "Tests d'intrusion", "service", "/en/services/",
    "Simulate real attacks against applications, networks and people to find exploitable weaknesses before attackers do.",
    "Scope a pentest", "p1,p2", "research", "penetration-testing", 5,
    "Methodology anchored to public standards (OWASP, PTES); references and credentials TBD-FROM-CLIENT.")

add("/en/services/managed-detection-response/", "/fr/services/detection-reponse-geres/",
    "Managed detection & response (MDR / SOC)", "Détection et réponse gérées (MDR / SOC)", "service", "/en/services/",
    "Continuous monitoring, triage and response delivered by Harch's SOC so lean teams get enterprise-grade detection.",
    "Talk to the SOC team", "p1,p2", "comparison", "managed-detection-response", 5,
    "SOC coverage hours, SLAs and tooling stack TBD-FROM-CLIENT; embeds a live SOC demo (synthetic, labeled).")

add("/en/services/incident-response-forensics/", "/fr/services/reponse-incidents/",
    "Incident response & digital forensics", "Réponse aux incidents et investigation numérique", "service", "/en/services/",
    "Contain live breaches, investigate root cause and preserve evidence, then feed lessons back into defenses.",
    "Get IR support", "p1,p2", "decision", "incident-response", 5,
    "Emergency hotline number and retainer terms TBD-FROM-CLIENT.")

add("/en/services/vulnerability-management/", "/fr/services/gestion-vulnerabilites/",
    "Vulnerability management", "Gestion des vulnérabilités", "service", "/en/services/",
    "Continuous discovery, risk-based prioritization and remediation tracking so known weaknesses stop accumulating.",
    "Start a vulnerability program", "p1,p2", "research", "vulnerability-management", 4,
    "Scanner stack and integrations TBD-FROM-CLIENT.")

add("/en/services/security-audit-compliance/", "/fr/services/audit-conformite/",
    "Security audit & compliance (ISO 27001, NIS2, GDPR)", "Audit de sécurité et conformité (ISO 27001, NIS2, RGPD)", "service", "/en/services/",
    "Gap assessments and audit preparation across ISO 27001, NIS2 and GDPR that turn obligations into implemented controls.",
    "Book a gap assessment", "p1,p3", "research", "security-audit-compliance", 5,
    "Auditor accreditations TBD-FROM-CLIENT — publish solely verified credentials.")

add("/en/services/security-awareness-training/", "/fr/services/sensibilisation-cybersecurite/",
    "Security awareness training", "Sensibilisation à la cybersécurité", "service", "/en/services/",
    "Programs and simulations that measurably change day-to-day behavior of non-technical staff.",
    "Run a first campaign", "p2,p3", "research", "security-awareness-training", 4,
    "Curriculum and platform details TBD-FROM-CLIENT.")

add("/en/services/cloud-security/", "/fr/services/securite-cloud/",
    "Cloud security", "Sécurité du cloud", "service", "/en/services/",
    "Harden cloud workloads, identities and SaaS estates through configuration reviews, guardrails and workload protection.",
    "Review my cloud posture", "p1,p2", "research", "cloud-security", 5,
    "Platform specialization split into a Microsoft 365 / Azure deep-dive child page.")

add("/en/services/vciso/", "/fr/services/vciso/",
    "vCISO — virtual CISO", "vCISO — RSSI externalisé", "service", "/en/services/",
    "Senior security leadership on a part-time cadence: strategy, board reporting, vendor oversight and escalation cover.",
    "Meet your vCISO", "p1,p2,p4", "comparison", "vciso", 5,
    "Named vCISO profiles TBD-FROM-CLIENT (verified only).")

add("/en/services/business-continuity-disaster-recovery/", "/fr/services/continuite-activite/",
    "Business continuity & disaster recovery", "Continuité d'activité et plan de reprise", "service", "/en/services/",
    "Design, document and stress-test continuity and recovery plans so outages and attacks never become existential.",
    "Pressure-test my plan", "p1,p4", "research", "business-continuity", 4,
    "Plan templates and testing approach drafted; client references TBD-FROM-CLIENT.")

# --- service deep-dives (13) ---
add("/en/services/penetration-testing/web-application/", "/fr/services/tests-intrusion/applicatif-web/",
    "Web application penetration testing", "Test d'intrusion applicatif web", "service", "/en/services/penetration-testing/",
    "Deep-dive on web application testing scope, OWASP-aligned methodology and reporting for dev teams.",
    "Scope a web app test", "p1,p2", "research", "web-application-security", 3,
    "Scope deep-dive distinct from network and red-team pages.")

add("/en/services/penetration-testing/network-infrastructure/", "/fr/services/tests-intrusion/reseau-infrastructure/",
    "Network & infrastructure penetration testing", "Test d'intrusion réseau et infrastructure", "service", "/en/services/penetration-testing/",
    "Internal and external network testing deep-dive: segmentation gaps, lateral movement, directory weaknesses.",
    "Scope a network test", "p1,p2", "research", "network-penetration-testing", 3,
    "Distinct scope: network layer versus application layer.")

add("/en/services/penetration-testing/social-engineering/", "/fr/services/tests-intrusion/ingenierie-sociale/",
    "Social engineering testing", "Tests d'ingénierie sociale", "service", "/en/services/penetration-testing/",
    "Human-layer testing beyond email: vishing, pretexting and onsite attempts under strict rules of engagement.",
    "Plan a campaign", "p2,p3", "research", "social-engineering", 3,
    "Distinct from email-only phishing campaigns (separate awareness subpage).")

add("/en/services/penetration-testing/red-team/", "/fr/services/tests-intrusion/red-team/",
    "Red team exercises", "Exercices Red Team", "service", "/en/services/penetration-testing/",
    "Objective-based adversary emulation over weeks that tests detection and response, not just the perimeter.",
    "Design an exercise", "p1", "comparison", "red-team", 3,
    "Distinct from a pentest: objective-based emulation against detection.")

add("/en/services/security-audit-compliance/iso-27001/", "/fr/services/audit-conformite/iso-27001/",
    "ISO/IEC 27001 audit & certification support", "Audit et accompagnement ISO/IEC 27001", "service", "/en/services/security-audit-compliance/",
    "Gap analysis through certification-day support against ISO/IEC 27001 and 27002 controls.",
    "Assess my ISO gaps", "p3", "research", "iso-27001", 4,
    "Framework-specific: distinct controls and audit path versus NIS2 and GDPR pages.")

add("/en/services/security-audit-compliance/nis2/", "/fr/services/audit-conformite/nis2/",
    "NIS2 compliance readiness", "Préparation à la conformité NIS2", "service", "/en/services/security-audit-compliance/",
    "Classify the entity, close governance gaps and stand up the incident-reporting capability NIS2 demands.",
    "Check my NIS2 status", "p3", "research", "nis2", 4,
    "References the public directive text; legal review before publish.")

add("/en/services/security-audit-compliance/gdpr/", "/fr/services/audit-conformite/rgpd/",
    "GDPR security of processing", "Sécurité des traitements RGPD", "service", "/en/services/security-audit-compliance/",
    "Article-32 technical and organizational measures translated into real controls and DPO workflows.",
    "Review my GDPR posture", "p3", "research", "gdpr", 4,
    "FR uses the RGPD acronym and the /rgpd/ slug.")

add("/en/services/security-audit-compliance/pci-dss/", "/fr/services/audit-conformite/pci-dss/",
    "PCI DSS readiness", "Préparation à la conformité PCI DSS", "service", "/en/services/security-audit-compliance/",
    "Scope the cardholder data environment, gap-assess against PCI DSS and prepare attestation evidence.",
    "Scope my CDE", "p3,p4", "research", "pci-dss", 3,
    "Cross-links the finance and retail industry pages.")

add("/en/services/incident-response-forensics/tabletop-exercises/", "/fr/services/reponse-incidents/exercices-tabletop/",
    "Incident response tabletop exercises", "Exercices tabletop de gestion de crise", "service", "/en/services/incident-response-forensics/",
    "Facilitated crisis simulations that rehearse decision paths, communications and handoffs before a real incident.",
    "Book a tabletop", "p1,p3", "research", "tabletop-exercise", 3,
    "Preparedness service distinct from live response.")

add("/en/services/incident-response-forensics/response-retainer/", "/fr/services/reponse-incidents/retainer/",
    "Incident response retainer", "Retainer de réponse aux incidents", "service", "/en/services/incident-response-forensics/",
    "Pre-agreed response capacity with defined activation, scope and guaranteed engagement terms.",
    "Reserve capacity", "p1,p4", "comparison", "incident-response-retainer", 4,
    "Retainer SLAs and pricing TBD-FROM-CLIENT.")

add("/en/services/security-awareness-training/phishing-simulation/", "/fr/services/sensibilisation-cybersecurite/simulation-phishing/",
    "Phishing simulation campaigns", "Campagnes de simulation de phishing", "service", "/en/services/security-awareness-training/",
    "Scenario-driven phishing simulations with per-team metrics and just-in-time coaching moments.",
    "Launch a simulation", "p2,p3", "research", "phishing-simulation", 3,
    "Campaign mechanics distinct from the broader social-engineering testing scope.")

add("/en/services/managed-detection-response/threat-hunting/", "/fr/services/detection-reponse-geres/chasse-aux-menaces/",
    "Managed threat hunting", "Chasse aux menaces gérée", "service", "/en/services/managed-detection-response/",
    "Hypothesis-led hunts across telemetry that assume an attacker is already inside and prove otherwise.",
    "Schedule a hunt", "p1", "research", "threat-hunting", 3,
    "Proactive service tier distinct from always-on MDR monitoring.")

add("/en/services/cloud-security/microsoft-365-azure/", "/fr/services/securite-cloud/microsoft-365-azure/",
    "Microsoft 365 & Azure security", "Sécurité Microsoft 365 et Azure", "service", "/en/services/cloud-security/",
    "Hardening deep-dive for the Microsoft estate: Entra ID, tenant baseline and Azure landing zones.",
    "Audit my tenant", "p1,p2", "research", "microsoft-365-security", 3,
    "Platform-specific hardening distinct from general cloud security.")

# ============================== INDUSTRIES (7) ==============================
add("/en/industries/", "/fr/secteurs/",
    "Industries", "Secteurs d'activité", "hub", "",
    "Sector hub: enter by industry to see the threats, obligations and service bundles relevant to that world.",
    "Choose your sector", "all", "research", "security-by-industry", 4,
    "Six launch sectors; more sectors only post-launch with genuinely distinct content.")

add("/en/industries/financial-services/", "/fr/secteurs/services-financiers/",
    "Financial services security", "Sécurité des services financiers", "industry", "/en/industries/",
    "Finance framing: DORA, PCI, fraud-adjacent threats and the audit-ready evidence trails regulators expect.",
    "Talk to a sector expert", "p1,p3", "research", "financial-services-security", 4,
    "Regulatory references (DORA, PCI DSS) are public texts; client examples TBD-FROM-CLIENT.")

add("/en/industries/healthcare/", "/fr/secteurs/sante/",
    "Healthcare & health data security", "Sécurité de la santé et des données de santé", "industry", "/en/industries/",
    "Health framing: protecting patient data and connected medical devices while clinicians keep working.",
    "Talk to a sector expert", "p2,p3", "research", "healthcare-security", 4,
    "Sector framing only — no client references without verification.")

add("/en/industries/manufacturing-ot/", "/fr/secteurs/industrie-ot/",
    "Manufacturing & OT security", "Sécurité industrielle et OT", "industry", "/en/industries/",
    "Industrial framing: ICS hardening, IT/OT segmentation and detection that never stops production.",
    "Talk to a sector expert", "p1,p2", "research", "ot-security", 4,
    "Pairs with the OT hardening guide and OT glossary terms.")

add("/en/industries/retail-e-commerce/", "/fr/secteurs/commerce-vente-en-ligne/",
    "Retail & e-commerce security", "Sécurité du commerce et de la vente en ligne", "industry", "/en/industries/",
    "Retail framing: peak-season resilience, payment-path security and customer-data stewardship.",
    "Talk to a sector expert", "p2,p4", "research", "retail-security", 4,
    "Cross-links the PCI DSS readiness service page.")

add("/en/industries/public-sector/", "/fr/secteurs/secteur-public/",
    "Public sector security", "Sécurité du secteur public", "industry", "/en/industries/",
    "Public framing: administrations and essential services facing NIS2-grade scrutiny on constrained budgets.",
    "Talk to a sector expert", "p2,p3", "research", "public-sector-security", 4,
    "Pairs with the NIS2 service and guide pages.")

add("/en/industries/professional-services/", "/fr/secteurs/services-professionnels/",
    "Professional services security", "Sécurité des services professionnels", "industry", "/en/industries/",
    "Advisory framing: client-data stewardship as a trust asset for law, consulting and accounting firms.",
    "Talk to a sector expert", "p2,p4", "research", "professional-services-security", 4,
    "Client-confidentiality angle; no named clients.")

# ============================== INSIGHTS (102) ==============================
add("/en/insights/", "/fr/ressources/",
    "Insights — analysis, guides & research", "Ressources et analyses", "insight-hub", "",
    "Insights hub: one door into articles, guides, whitepapers, case studies and the glossary.",
    "Browse insights", "all", "awareness", "security-resources", 4,
    "Aggregates five content families; future dynamic articles live outside this inventory (see meta.notes).")

add("/en/insights/articles/", "/fr/ressources/articles/",
    "Security articles", "Articles sécurité", "insight-hub", "/en/insights/",
    "Filterable index of the 30 launch editorial articles by topic, sector and reading time.",
    "Read the latest articles", "p1,p2,p3", "awareness", "security-articles", 3,
    "List + filter page; article pages are planned-at-launch slots.")

ARTICLES = [
    ("what-is-security-posture", "posture-de-securite-definition",
     "What is a security posture — and how to measure it",
     "Qu'est-ce qu'une posture de sécurité — et comment la mesurer ?",
     "Defines security posture in measurable terms and shows how to baseline it honestly.",
     "p1,p2", "awareness", "security-posture", 4),
    ("nis2-explained", "directive-nis2-expliquee",
     "The NIS2 directive, explained without the legalese",
     "La directive NIS2, expliquée sans jargon juridique",
     "Explains who NIS2 covers, what it demands and when obligations bite.",
     "p3", "awareness", "nis2", 4),
    ("iso-27001-vs-soc-2", "iso-27001-vs-soc-2",
     "ISO 27001 vs SOC 2: choosing your certification path",
     "ISO 27001 ou SOC 2 : choisir son parcours de certification",
     "Compares ISO 27001 and SOC 2 on scope, geography and effort so buyers can choose.",
     "p3", "research", "iso-27001", 3),
    ("gdpr-security-measures", "rgpd-mesures-de-securite",
     "GDPR appropriate security: what it means in practice",
     "RGPD : ce que signifie une mesure de sécurité appropriée",
     "Translates the GDPR duty of appropriate security into concrete technical measures.",
     "p3", "research", "gdpr", 3),
    ("ransomware-anatomy", "anatomie-rancongiciel",
     "Ransomware anatomy: the typical attack chain",
     "Anatomie d'un rançongiciel : la chaîne d'attaque type",
     "Walks a typical ransomware chain stage by stage to show where defenses break.",
     "p1,p2", "awareness", "ransomware", 4),
    ("what-is-a-vciso", "vciso-definition",
     "What is a vCISO — and when do you need one?",
     "Le vCISO : ce que c'est et quand y recourir",
     "Explains the vCISO model, typical cadence and the signals you need one.",
     "p1,p2,p4", "awareness", "vciso", 3),
    ("mdr-vs-mssp", "securite-geree-demystifiee",
     "MDR, MSSP, SOC-as-a-service: untangling managed security",
     "MDR, MSSP, SOC-as-a-service : la sécurité gérée, démêlée",
     "Untangles managed-security service labels into genuinely comparable models.",
     "p1,p2", "research", "managed-security-services", 4),
    ("mttd-explained", "temps-moyen-de-detection",
     "Mean time to detect: the metric that matters",
     "Temps moyen de détection : l'indicateur qui compte",
     "Explains MTTD, why it dominates tool counts and how to move it.",
     "p1", "research", "security-metrics", 3),
    ("phishing-ai-era", "phishing-ere-ia",
     "Phishing in the age of generative AI",
     "Le phishing à l'ère de l'IA générative",
     "Shows how generative AI changes phishing quality and what training must absorb.",
     "p2,p3", "awareness", "phishing", 3),
    ("zero-trust-roadmap", "zero-trust-feuille-de-route",
     "A realistic Zero Trust starting roadmap",
     "Zero Trust : une feuille de route de départ réaliste",
     "Sequences a pragmatic first wave of Zero Trust controls without big-bang spend.",
     "p1,p2", "research", "zero-trust", 4),
    ("scanning-vs-managing", "scan-vs-gestion",
     "Scanning is not vulnerability management",
     "Scanner, ce n'est pas gérer les vulnérabilités",
     "Shows why one-off scans leak risk and what a managed remediation loop adds.",
     "p1,p2", "research", "vulnerability-management", 3),
    ("cloud-misconfigurations", "mauvaises-configurations-cloud",
     "Cloud misconfigurations: the quiet route to an incident",
     "Mauvaises configurations cloud : la voie silencieuse vers l'incident",
     "Explains how quiet misconfigurations become incidents and how to catch them.",
     "p1,p2", "awareness", "cloud-security", 3),
    ("ot-security-basics", "securite-ot-bases",
     "OT security basics for industrial leaders",
     "Sécurité OT : les bases pour dirigeants industriels",
     "Gives industrial leaders the OT threat and defense vocabulary they need.",
     "p1,p2", "awareness", "ot-security", 3),
    ("pentest-week-by-week", "deroule-test-intrusion",
     "What actually happens during a pentest, week by week",
     "Le déroulé réel d'un test d'intrusion, semaine par semaine",
     "Sets expectations for a pentest week by week, from scoping to debrief.",
     "p1,p2", "research", "penetration-testing", 4),
    ("incident-response-plans", "plans-reponse-incidents",
     "Incident response plans that survive contact with reality",
     "Des plans de réponse aux incidents qui tiennent face à la réalité",
     "Explains what makes IR plans hold up under real incidents versus paper ones.",
     "p1,p2", "research", "incident-response", 3),
    ("tabletop-exercises-101", "exercices-tabletop-101",
     "Tabletop exercises: rehearse the breach before it happens",
     "Exercices tabletop : répéter la crise avant qu'elle n'arrive",
     "Introduces tabletop formats and what each rehearsal should test.",
     "p1,p3", "research", "tabletop-exercise", 3),
    ("awareness-that-sticks", "sensibilisation-efficace",
     "Security awareness that actually changes behavior",
     "Sensibilisation à la sécurité : ce qui change vraiment les comportements",
     "Distills what changes employee behavior in awareness programs and what does not.",
     "p2,p3", "awareness", "security-awareness", 3),
    ("bcp-vs-dr-vs-ir", "pca-pra-ir-distinctions",
     "Continuity, disaster recovery, incident response: the differences",
     "PCA, PRA et réponse aux incidents : bien les distinguer",
     "Separates continuity, recovery and response so leaders stop conflating them.",
     "p1,p4", "research", "business-continuity", 3),
    ("reading-a-pentest-report", "lire-rapport-test-intrusion",
     "How to read a pentest report — and what to do next",
     "Lire un rapport de test d'intrusion — et quoi faire ensuite",
     "Teaches non-experts to read a pentest report and prioritize remediation.",
     "p1,p2", "research", "penetration-testing", 3),
    ("audit-questions-boards-ask", "audit-securite-direction",
     "The security audit questions boards actually ask",
     "Les questions d'audit sécurité que les directions posent vraiment",
     "Prepares leaders for the audit questions boards and insurers actually ask.",
     "p1,p4", "research", "security-audit", 3),
    ("eu-rules-nis2-dora", "nis2-dora-reglementation",
     "NIS2, DORA and the new wave of EU security rules",
     "NIS2, DORA : la nouvelle vague de règles européennes",
     "Maps the new wave of EU security rules and who each one binds.",
     "p3", "awareness", "eu-regulation", 3),
    ("encryption-plain-language", "chiffrement-en-clair",
     "Encryption at rest, in transit, in use — in plain language",
     "Chiffrement au repos, en transit et à l'usage — en clair",
     "Explains encryption states in plain language with practical selection guidance.",
     "p2,p3", "awareness", "encryption", 3),
    ("supply-chain-risk", "risque-chaine-approvisionnement",
     "Software supply chain risk: vetting your vendors",
     "Risque de la chaîne logicielle : évaluer ses fournisseurs",
     "Explains software supply-chain risk and a vendor vetting checklist.",
     "p1,p2", "awareness", "supply-chain-security", 3),
    ("identity-is-the-perimeter", "identite-nouveau-perimetre",
     "Identity is the new perimeter: access management 101",
     "L'identité, nouveau périmètre : la gestion des accès 101",
     "Introduces identity-centric security and the first access controls to deploy.",
     "p1,p2", "awareness", "identity-access", 3),
    ("security-spend-executives", "depense-securite-dirigeants",
     "Explaining security spend to executives: KPIs that land",
     "Expliquer la dépense sécurité aux dirigeants : les indicateurs qui parlent",
     "Gives executive-ready framings for security spend and risk reduction.",
     "p1,p4", "research", "security-budget", 3),
    ("build-vs-buy-soc", "soc-interne-ou-gere",
     "Build a SOC or buy managed detection?",
     "Construire son SOC ou acheter de la détection gérée ?",
     "Weighs building a SOC against buying managed detection on cost and capability.",
     "p1,p4", "comparison", "managed-security-services", 4),
    ("breach-notification-timelines", "delais-notification-violation",
     "Breach notification timelines under GDPR and NIS2",
     "Délais de notification d'une violation : RGPD et NIS2",
     "Compares GDPR and NIS2 notification clocks and how to be ready for both.",
     "p3", "research", "breach-notification", 4),
    ("email-security-beyond-spam", "securite-messagerie",
     "Email security beyond the spam filter",
     "Sécurité de la messagerie au-delà de l'antispam",
     "Covers modern email threats beyond spam: BEC, account takeover and DMARC.",
     "p2", "awareness", "email-security", 3),
    ("disaster-recovery-testing", "tests-de-pra",
     "Disaster recovery testing: from checkbox to confidence",
     "Les tests de PRA : de la case à cocher à la confiance",
     "Explains DR testing cadence and what each test tier actually proves.",
     "p1,p2", "research", "disaster-recovery", 3),
    ("security-for-lean-teams", "securite-petites-equipes",
     "Security for lean teams: where to start",
     "Sécurité pour équipes restreintes : par où commencer",
     "Prioritizes the first controls for teams with no dedicated security staff.",
     "p2", "awareness", "smb-security", 3),
]
ARTICLE_NOTE = ("Planned-at-launch editorial slot; brief defined and body in production; "
                "only public-source statistics, everything else TBD-FROM-CLIENT.")
for s_en, s_fr, ten, tfr, purpose, per, stage, cluster, prio in ARTICLES:
    add(f"/en/insights/articles/{s_en}/", f"/fr/ressources/articles/{s_fr}/",
        ten, tfr, "article", "/en/insights/articles/", purpose,
        "Read the article", per, stage, cluster, prio, ARTICLE_NOTE)

add("/en/insights/guides/", "/fr/ressources/guides/",
    "Practical security guides", "Guides pratiques de sécurité", "insight-hub", "/en/insights/",
    "Index of the 12 long-form how-to guides with step-by-step takeaways.",
    "Pick your guide", "p1,p2,p3", "research", "security-guides", 3,
    "Guides are decision-stage workhorses cross-linked from service pages.")

GUIDES = [
    ("security-posture-assessment-guide", "guide-evaluation-posture",
     "The security posture assessment guide",
     "Le guide de l'évaluation de posture de sécurité",
     "Step-by-step method to run a posture assessment and turn findings into a roadmap.",
     "p1,p2", "research", "security-posture", 4),
    ("penetration-testing-buyers-guide", "guide-achat-test-intrusion",
     "Penetration testing buyer's guide",
     "Guide d'achat du test d'intrusion",
     "Buyer's checklist for scoping, buying and evaluating a penetration test.",
     "p1,p2", "comparison", "penetration-testing", 4),
    ("incident-response-playbook-guide", "guide-plan-reponse-incidents",
     "The incident response playbook guide",
     "Le guide du plan de réponse aux incidents",
     "Template and guidance to build an IR playbook teams can actually execute.",
     "p1,p2", "research", "incident-response", 4),
    ("iso-27001-journey", "parcours-iso-27001",
     "ISO 27001: from gap analysis to certification",
     "ISO 27001 : de l'analyse d'écarts à la certification",
     "Walks the ISO 27001 path from gap analysis to certification day with realistic effort.",
     "p3", "research", "iso-27001", 4),
    ("nis2-readiness-guide", "guide-preparation-nis2",
     "NIS2 readiness guide for essential and important entities",
     "Guide de préparation NIS2 pour entités essentielles et importantes",
     "Step-by-step NIS2 readiness program from entity classification to evidence.",
     "p3", "research", "nis2", 4),
    ("gdpr-dpo-guide", "guide-rgpd-dpo",
     "The DPO's guide to GDPR security",
     "Le guide sécurité RGPD du DPO",
     "The DPO's operating guide to security of processing under GDPR.",
     "p3", "research", "gdpr", 3),
    ("cloud-hardening-guide", "guide-durcissement-cloud",
     "Cloud security hardening guide: AWS, Azure, Microsoft 365",
     "Guide de durcissement cloud : AWS, Azure, Microsoft 365",
     "Hardening checklist across AWS, Azure and Microsoft 365 tenants.",
     "p1,p2", "research", "cloud-security", 3),
    ("vulnerability-management-program", "programme-gestion-vulnerabilites",
     "Building a vulnerability management program",
     "Construire un programme de gestion des vulnérabilités",
     "How to stand up a continuous program with owners, SLAs and metrics.",
     "p1,p2", "research", "vulnerability-management", 3),
    ("awareness-program-design", "concevoir-sensibilisation",
     "Designing a security awareness program",
     "Concevoir un programme de sensibilisation à la sécurité",
     "Design framework for a year-long program with measurable behavior goals.",
     "p2,p3", "research", "security-awareness", 3),
    ("business-continuity-guide", "guide-continuite-activite",
     "The business continuity planning guide",
     "Le guide du plan de continuité d'activité",
     "End-to-end guide to writing and testing a business continuity plan.",
     "p1,p4", "research", "business-continuity", 3),
    ("ot-hardening-guide", "guide-durcissement-ot",
     "OT/ICS hardening guide for manufacturers",
     "Guide de durcissement OT/ICS pour l'industrie",
     "Practical OT and ICS hardening that never stops production.",
     "p1,p2", "research", "ot-security", 3),
    ("vciso-engagement-guide", "guide-engagement-vciso",
     "vCISO engagement guide: scope, cadence, deliverables",
     "Guide d'engagement vCISO : périmètre, rythme, livrables",
     "What a vCISO engagement includes, from scope and cadence to deliverables and exit.",
     "p1,p2,p4", "comparison", "vciso", 3),
]
GUIDE_NOTE = ("Planned-at-launch guide; structured checklist content drafted; "
              "no client data — examples are clearly-labeled synthetic.")
for s_en, s_fr, ten, tfr, purpose, per, stage, cluster, prio in GUIDES:
    add(f"/en/insights/guides/{s_en}/", f"/fr/ressources/guides/{s_fr}/",
        ten, tfr, "guide", "/en/insights/guides/", purpose,
        "Open the guide", per, stage, cluster, prio, GUIDE_NOTE)

add("/en/insights/whitepapers/", "/fr/ressources/livres-blancs/",
    "Security whitepapers", "Livres blancs sécurité", "insight-hub", "/en/insights/",
    "Index of downloadable research papers behind a light email gate.",
    "Download a whitepaper", "p1,p4", "research", "security-whitepapers", 3,
    "Gate asks only for email; full ungated summary shown on-page.")

WHITEPAPERS = [
    ("posture-benchmarks", "referentiels-posture-pme-eti",
     "Security posture benchmarks for mid-market organizations",
     "Référentiels de posture de sécurité pour PME et ETI",
     "Research paper defining posture benchmarks for mid-market security programs.",
     "p1,p2", "research", "security-posture", 4),
    ("true-cost-of-a-breach", "cout-reel-violation",
     "The true cost of a data breach: building your own estimate",
     "Le coût réel d'une violation de données : construire sa propre estimation",
     "Framework and worksheet logic for building your own breach cost estimate.",
     "p1,p4", "research", "breach-cost", 4),
    ("mdr-service-models", "modeles-service-mdr",
     "MDR service models, compared",
     "Modèles de service MDR : comparatif",
     "Comparison of MDR service models, tiers and contract structures.",
     "p1,p2", "comparison", "managed-security-services", 3),
    ("ir-retainers-explained", "retainers-reponse-incidents",
     "Incident response retainers: what to expect and demand",
     "Retainers de réponse aux incidents : à quoi s'attendre, quoi exiger",
     "What IR retainers should include, activate on and guarantee.",
     "p1,p4", "comparison", "incident-response", 3),
    ("compliance-to-resilience", "de-la-conformite-a-la-resilience",
     "From compliance to resilience: beyond checkbox security",
     "De la conformité à la résilience : au-delà des cases à cocher",
     "Argument and method for moving from checkbox compliance to measurable resilience.",
     "p1,p3", "research", "security-strategy", 3),
    ("cloud-operating-model", "modele-operationnel-cloud",
     "A cloud security operating model for regulated industries",
     "Un modèle opérationnel de sécurité cloud pour secteurs régulés",
     "Reference operating model for cloud security in regulated industries.",
     "p1,p3", "research", "cloud-security", 3),
    ("board-metrics", "indicateurs-pour-les-conseils",
     "Security metrics that boards understand",
     "Les indicateurs de sécurité que les conseils comprennent",
     "A proposed metric set that makes security legible to boards.",
     "p1,p4", "research", "security-metrics", 3),
]
WP_NOTE = ("Planned-at-launch whitepaper; any statistics TBD-FROM-CLIENT or clearly-labeled "
           "synthetic — no fabricated research claims.")
for s_en, s_fr, ten, tfr, purpose, per, stage, cluster, prio in WHITEPAPERS:
    add(f"/en/insights/whitepapers/{s_en}/", f"/fr/ressources/livres-blancs/{s_fr}/",
        ten, tfr, "whitepaper", "/en/insights/whitepapers/", purpose,
        "Download the whitepaper", per, stage, cluster, prio, WP_NOTE)

add("/en/insights/case-studies/", "/fr/ressources/etudes-de-cas/",
    "Case studies", "Études de cas", "insight-hub", "/en/insights/",
    "Index of engagement stories — clearly-labeled demo scenarios at launch.",
    "Read a case study", "p1,p2", "comparison", "security-case-studies", 3,
    "Launch items are demo scenarios; verified client stories TBD-FROM-CLIENT.")

CASES = [
    ("ransomware-manufacturing", "rancongiciel-industrie",
     "Ransomware containment in manufacturing (demo scenario)",
     "Endiguer un rançongiciel dans l'industrie (scénario de démonstration)",
     "Demo walkthrough of ransomware containment and recovery in a plant.",
     "p1,p2", "comparison", "ransomware-response", 4),
    ("iso-27001-professional-services", "iso-27001-services-professionnels",
     "ISO 27001 certification in professional services (demo scenario)",
     "Certification ISO 27001 dans les services professionnels (scénario de démonstration)",
     "Demo walkthrough of an ISO 27001 certification journey in a consulting firm.",
     "p3", "comparison", "iso-27001", 3),
    ("mdr-onboarding", "mise-en-route-mdr",
     "MDR onboarding in 30 days (demo scenario)",
     "Mise en route du MDR en 30 jours (scénario de démonstration)",
     "Demo walkthrough of a 30-day MDR onboarding with detection tuning.",
     "p1,p2", "comparison", "managed-security-services", 4),
    ("nis2-gap-public-sector", "analyse-ecarts-nis2-secteur-public",
     "NIS2 gap assessment for a public body (demo scenario)",
     "Analyse d'écarts NIS2 pour une entité publique (scénario de démonstration)",
     "Demo walkthrough of a NIS2 gap assessment inside a public-sector body.",
     "p3", "comparison", "nis2", 4),
    ("phishing-healthcare", "phishing-sante",
     "Phishing simulation program in healthcare (demo scenario)",
     "Programme de simulation de phishing en santé (scénario de démonstration)",
     "Demo walkthrough of a phishing simulation program in a hospital network.",
     "p2,p3", "comparison", "phishing-simulation", 3),
    ("cloud-posture-retail", "posture-cloud-commerce",
     "Cloud posture remediation in e-commerce (demo scenario)",
     "Remédiation de la posture cloud dans le e-commerce (scénario de démonstration)",
     "Demo walkthrough of cloud posture remediation for an e-commerce platform.",
     "p1,p2", "comparison", "cloud-security", 3),
    ("vciso-fintech", "vciso-fintech",
     "vCISO leadership for a lean fintech team (demo scenario)",
     "Un vCISO pour une équipe fintech restreinte (scénario de démonstration)",
     "Demo walkthrough of vCISO coverage for a lean fintech team.",
     "p1,p2,p4", "comparison", "vciso", 3),
]
CASE_NOTE = ("Synthetic demo scenario, labeled on-page; verified client case studies "
             "TBD-FROM-CLIENT — no fabricated clients.")
for s_en, s_fr, ten, tfr, purpose, per, stage, cluster, prio in CASES:
    add(f"/en/insights/case-studies/{s_en}/", f"/fr/ressources/etudes-de-cas/{s_fr}/",
        ten, tfr, "case-study", "/en/insights/case-studies/", purpose,
        "Read the case study", per, stage, cluster, prio, CASE_NOTE)

add("/en/insights/glossary/", "/fr/ressources/glossaire/",
    "Security glossary", "Glossaire de la sécurité", "insight-hub", "/en/insights/",
    "Glossary of the 40 launch terms that de-jargonizes the site and interlinks every content family.",
    "Look up a term", "all", "awareness", "security-glossary", 4,
    "Launch cap 40 terms; long-tail terms post-launch as dynamic entries (not counted here).")

GLOSSARY = [
    ("attack-surface", "surface-attaque", "Attack surface", "Surface d'attaque", 3),
    ("apt", "apt", "APT (advanced persistent threat)", "APT (menace persistante avancée)", 3),
    ("data-breach", "violation-de-donnees", "Data breach", "Violation de données", 4),
    ("zero-trust", "zero-trust", "Zero Trust", "Zero Trust", 4),
    ("mfa", "authentification-multifacteur", "Multi-factor authentication (MFA)", "Authentification multifacteur (MFA)", 3),
    ("edr", "edr", "EDR (endpoint detection and response)", "EDR (détection et réponse sur les terminaux)", 3),
    ("siem", "siem", "SIEM (security information and event management)", "SIEM (gestion des événements et des informations de sécurité)", 3),
    ("soc", "soc", "SOC (security operations center)", "SOC (centre d'opérations de sécurité)", 3),
    ("mdr", "mdr", "MDR (managed detection and response)", "MDR (détection et réponse gérées)", 4),
    ("ransomware", "rancongiciel", "Ransomware", "Rançongiciel", 4),
    ("phishing", "phishing", "Phishing", "Phishing (hameçonnage)", 3),
    ("vulnerability", "vulnerabilite", "Vulnerability", "Vulnérabilité", 3),
    ("exploit", "exploit", "Exploit", "Exploit", 3),
    ("patch-management", "gestion-correctifs", "Patch management", "Gestion des correctifs", 3),
    ("cve", "cve", "CVE", "CVE", 3),
    ("risk-assessment", "evaluation-des-risques", "Risk assessment", "Évaluation des risques", 3),
    ("iso-27001", "iso-27001", "ISO/IEC 27001", "ISO/IEC 27001", 4),
    ("nis2", "nis2", "NIS2 Directive", "Directive NIS2", 4),
    ("gdpr", "rgpd", "GDPR", "RGPD", 4),
    ("dpo", "dpo", "DPO (data protection officer)", "DPO (délégué à la protection des données)", 3),
    ("penetration-test", "test-intrusion", "Penetration test", "Test d'intrusion", 3),
    ("red-team", "red-team", "Red team", "Red Team", 3),
    ("blue-team", "blue-team", "Blue team", "Blue Team", 3),
    ("tabletop-exercise", "exercice-tabletop", "Tabletop exercise", "Exercice tabletop", 3),
    ("incident-response", "reponse-aux-incidents", "Incident response", "Réponse aux incidents", 3),
    ("digital-forensics", "investigation-numerique", "Digital forensics", "Investigation numérique", 3),
    ("business-impact-analysis", "analyse-impact-activite", "Business impact analysis (BIA)", "Analyse d'impact sur l'activité (BIA)", 3),
    ("rto-rpo", "rto-rpo", "RTO and RPO", "RTO et RPO", 3),
    ("business-continuity-plan", "plan-continuite-activite", "Business continuity plan (BCP)", "Plan de continuité d'activité (PCA)", 3),
    ("disaster-recovery-plan", "plan-reprise-activite", "Disaster recovery plan (DRP)", "Plan de reprise d'activité (PRA)", 3),
    ("sla", "sla", "SLA (service level agreement)", "SLA (accord de niveau de service)", 3),
    ("threat-hunting", "chasse-aux-menaces", "Threat hunting", "Chasse aux menaces (threat hunting)", 3),
    ("threat-intelligence", "renseignement-menaces", "Threat intelligence", "Renseignement sur les menaces", 3),
    ("kill-chain", "chaine-attaque", "Cyber kill chain", "Kill chain (chaîne d'attaque)", 3),
    ("soc-2", "soc-2", "SOC 2", "SOC 2", 3),
    ("dora", "dora", "DORA (Digital Operational Resilience Act)", "DORA (résilience opérationnelle numérique)", 3),
    ("vulnerability-scanning", "scan-de-vulnerabilites", "Vulnerability scanning", "Scan de vulnérabilités", 3),
    ("firewall", "pare-feu", "Firewall", "Pare-feu", 3),
    ("vpn", "vpn", "VPN (virtual private network)", "VPN (réseau privé virtuel)", 3),
    ("encryption", "chiffrement", "Encryption", "Chiffrement", 3),
]
GLOSSARY_NOTE = "Launch glossary term; auto-linked across insights and service pages."
for s_en, s_fr, ten, tfr, prio in GLOSSARY:
    add(f"/en/insights/glossary/{s_en}/", f"/fr/ressources/glossaire/{s_fr}/",
        ten, tfr, "glossary-term", "/en/insights/glossary/",
        f"Define the term in plain language and route readers to related terms and matching services.",
        "See related terms", "all", "awareness", s_en, prio, GLOSSARY_NOTE)

# ============================== ABOUT (9) ==============================
add("/en/about/", "/fr/a-propos/",
    "About Harch Security", "À propos de Harch Security", "about", "",
    "Brand anchor: who Harch Security is, how it works and what it stands for.",
    "Meet the team", "all", "research", "about-harch", 4,
    "Positioning copy drafted; all factual claims about the company TBD-FROM-CLIENT.")

add("/en/about/story/", "/fr/a-propos/notre-histoire/",
    "Our story", "Notre histoire", "about", "/en/about/",
    "Narrative of why Harch Security exists and the road that led here.",
    "Read our story", "p1,p4", "awareness", "company-story", 3,
    "Founding narrative TBD-FROM-CLIENT — no invented milestones, dates or founders.")

add("/en/about/approach/", "/fr/a-propos/notre-methode/",
    "How we work", "Notre méthode", "about", "/en/about/",
    "Engagement model: assessment first, evidence over fear-selling, with R1 supporting delivery.",
    "See how we work", "p1,p2", "research", "security-methodology", 4,
    "Method detail TBD-FROM-CLIENT; R1 described at high level only.")

add("/en/about/values/", "/fr/a-propos/nos-valeurs/",
    "Our values", "Nos valeurs", "about", "/en/about/",
    "The operating principles that govern every engagement, starting with transparency and verification.",
    "Read our values", "p1,p3", "research", "company-values", 3,
    "Draft values; final wording TBD-FROM-CLIENT sign-off.")

add("/en/about/team/", "/fr/a-propos/equipe/",
    "The team", "L'équipe", "about", "/en/about/",
    "The people behind the services, with credentials shown only when verified.",
    "Meet the team", "p1,p5", "research", "security-team", 3,
    "Team profiles publish solely with verified consent — TBD-FROM-CLIENT; no fabricated bios.")

add("/en/about/certifications/", "/fr/a-propos/certifications/",
    "Certifications & credentials", "Certifications et qualifications", "about", "/en/about/",
    "The trust ledger: company certifications, auditor accreditations and clearly-labeled credential status.",
    "Verify our credentials", "p1,p3,p4", "comparison", "certifications", 5,
    "content TBD-FROM-CLIENT — publish solely verified credentials")

add("/en/about/r1/", "/fr/a-propos/r1/",
    "Inside R1: our internal platform", "R1, notre plateforme interne", "about", "/en/about/",
    "Pre-launch teaser of R1, the internal platform behind Harch's delivery, with labeled demo visuals.",
    "See R1 in action", "p1,p2", "awareness", "r1-platform", 4,
    "R1 capabilities TBD-FROM-CLIENT; screenshots synthetic and labeled as demo.")

add("/en/about/careers/", "/fr/a-propos/carrieres/",
    "Careers at Harch Security", "Carrières à Harch Security", "careers", "/en/about/",
    "Careers hub: why join, how Harch hires and what is currently open.",
    "View open roles", "p5", "n.a.", "careers", 3,
    "Employer-brand claims TBD-FROM-CLIENT.")

add("/en/about/careers/open-roles/", "/fr/a-propos/carrieres/postes-ouverts/",
    "Open roles", "Postes ouverts", "careers", "/en/about/careers/",
    "Live list of open positions with role detail and application path.",
    "Apply now", "p5", "n.a.", "careers", 3,
    "Role list TBD-FROM-CLIENT — no fabricated openings.")

# ============================== TOOLS (9) ==============================
add("/en/tools/", "/fr/outils/",
    "Free security tools", "Outils et calculateurs de sécurité", "hub", "",
    "Tools hub: eight interactive modules that turn passive readers into participants.",
    "Pick a tool", "all", "research", "security-tools", 5,
    "All modules run on clearly-labeled synthetic demo data (pre-launch).")

add("/en/tools/security-risk-self-assessment/", "/fr/outils/auto-evaluation-risque-securite/",
    "Security risk self-assessment", "Auto-évaluation du risque de sécurité", "tool", "/en/tools/",
    "A short interactive self-assessment returning an instant risk snapshot with recommended next steps.",
    "Take the assessment", "all", "awareness", "security-risk-assessment", 5,
    "Demo scoring model, labeled; no data leaves the browser at launch.")

add("/en/tools/breach-cost-estimator/", "/fr/outils/calculateur-cout-violation/",
    "Breach cost estimator", "Calculateur du coût d'une violation", "tool", "/en/tools/",
    "User inputs produce a scenario-based estimate of response, downtime and notification costs.",
    "Estimate my exposure", "p1,p4", "comparison", "breach-cost", 5,
    "Synthetic demo model, labeled; no fabricated industry benchmarks.")

add("/en/tools/threat-landscape-timeline/", "/fr/outils/chronologie-paysage-menaces/",
    "Threat landscape timeline", "Chronologie du paysage des menaces", "tool", "/en/tools/",
    "Interactive timeline of how major threat categories evolved and how defenses answered.",
    "Explore the timeline", "all", "awareness", "threat-landscape", 4,
    "Timeline entries synthetic and demo-labeled; events described generically.")

add("/en/tools/service-scope-builder/", "/fr/outils/assistant-cadrage-mission/",
    "Service scope builder", "Assistant de cadrage de mission", "tool", "/en/tools/",
    "A few questions produce a draft service scope and the suggested first engagement.",
    "Build my scope", "p2,p4", "research", "service-scoping", 4,
    "Indicative demo output; final scope always confirmed by an engineer.")

add("/en/tools/compliance-checklist-generator/", "/fr/outils/generateur-check-lists-conformite/",
    "Compliance checklist generator", "Générateur de check-lists de conformité", "tool", "/en/tools/",
    "Generates a tailored compliance checklist for ISO 27001, NIS2 or GDPR from a short profile.",
    "Get my checklist", "p3", "research", "compliance-checklist", 4,
    "Checklist content mapped to public framework texts.")

add("/en/tools/security-maturity-benchmark/", "/fr/outils/barometre-maturite-securite/",
    "Security maturity benchmark", "Baromètre de maturité de sécurité", "tool", "/en/tools/",
    "Scores maturity across five domains and positions the result against demo benchmark bands.",
    "Benchmark my maturity", "p1,p2", "comparison", "security-maturity", 4,
    "Benchmark bands synthetic and labeled.")

add("/en/tools/incident-response-simulator/", "/fr/outils/simulateur-reponse-incidents/",
    "Incident response simulator", "Simulateur de réponse aux incidents", "tool", "/en/tools/",
    "Branching incident simulation: make the calls under time pressure and get an annotated debrief.",
    "Run the simulation", "p1,p2", "research", "incident-response-simulation", 4,
    "Scenario content synthetic and labeled.")

add("/en/tools/security-roi-calculator/", "/fr/outils/calculateur-roi-securite/",
    "Security ROI calculator", "Calculateur de ROI sécurité", "tool", "/en/tools/",
    "Models cost-of-inaction versus program investment from the user's own inputs.",
    "Calculate my ROI", "p1,p4", "comparison", "security-roi", 5,
    "Demo model, labeled; assumptions shown transparently on-page.")

# ============================== CONTACT (3) ==============================
add("/en/contact/", "/fr/contact/",
    "Contact us", "Nous contacter", "contact", "",
    "Main contact door: form, channels and a plain description of what happens after you write.",
    "Send a message", "all", "decision", "contact", 5,
    "Response times and channels TBD-FROM-CLIENT.")

add("/en/contact/consultation/", "/fr/contact/demander-consultation/",
    "Book a consultation", "Demander une consultation", "contact", "/en/contact/",
    "Scheduling page for a scoping consultation with expectations set up front.",
    "Book a slot", "p1,p2,p3,p4", "decision", "book-consultation", 4,
    "Calendar integration TBD-FROM-CLIENT; form fallback in place.")

add("/en/contact/press/", "/fr/contact/presse/",
    "Press & media", "Presse et médias", "contact", "/en/contact/",
    "Media inquiries, brand assets and interview requests.",
    "Contact the press team", "p6", "advocacy", "press-media", 2,
    "Press contacts and asset kit TBD-FROM-CLIENT.")

# ============================== LEGAL (6) ==============================
add("/en/legal/", "/fr/informations-legales/",
    "Legal", "Informations légales", "hub", "",
    "Legal hub: one door to the policies and notices required to run the site honestly in both locales.",
    "View policies", "all", "n.a.", "legal", 1,
    "Aggregates five policy pages; footer links each page directly too.")

add("/en/legal/privacy-policy/", "/fr/informations-legales/politique-de-confidentialite/",
    "Privacy policy", "Politique de confidentialité", "legal", "/en/legal/",
    "How personal data is collected and handled across this website.",
    "Read the privacy policy", "all", "n.a.", "privacy", 2,
    "GDPR/RGPD-aligned draft; counsel review TBD-FROM-CLIENT.")

add("/en/legal/terms-of-use/", "/fr/informations-legales/conditions-d-utilisation/",
    "Terms of use", "Conditions d'utilisation", "legal", "/en/legal/",
    "The rules for using this website and its interactive modules.",
    "Read the terms", "all", "n.a.", "terms-of-use", 2,
    "Counsel review TBD-FROM-CLIENT.")

add("/en/legal/cookie-policy/", "/fr/informations-legales/politique-cookies/",
    "Cookie policy", "Politique relative aux cookies", "legal", "/en/legal/",
    "What cookies the site sets and how consent is managed.",
    "Read the cookie policy", "all", "n.a.", "cookie-policy", 2,
    "Pairs with the /en/cookie-preferences/ consent pane.")

add("/en/legal/legal-notice/", "/fr/informations-legales/mentions-legales/",
    "Legal notice", "Mentions légales", "legal", "/en/legal/",
    "Publisher identification and registry details required by law (French twin: mentions légales).",
    "View the legal notice", "all", "n.a.", "legal-notice", 2,
    "Company registry details TBD-FROM-CLIENT.")

add("/en/legal/responsible-disclosure/", "/fr/informations-legales/signalement-vulnerabilites/",
    "Responsible disclosure policy", "Politique de signalement des vulnérabilités", "legal", "/en/legal/",
    "How security researchers can responsibly report vulnerabilities found on Harch systems.",
    "Report a vulnerability", "all", "n.a.", "responsible-disclosure", 3,
    "Submission channel and triage SLA TBD-FROM-CLIENT.")

# ============================== UTILITIES (5) ==============================
add("/en/404/", "/fr/404/",
    "Page not found", "Page introuvable", "utility", "",
    "Friendly recovery page that guides lost visitors back into the tree with search and top doors.",
    "Back to home", "all", "n.a.", "utility-404", 1,
    "Excluded from sitemap.xml; noindex; FR twin serves the localized template.")

add("/en/search/", "/fr/recherche/",
    "Search", "Recherche", "utility", "",
    "On-site search across services, insights, glossary and tools.",
    "Search the site", "all", "n.a.", "site-search", 1,
    "Excluded from sitemap.xml; results noindex.")

add("/en/sitemap/", "/fr/plan-du-site/",
    "HTML sitemap", "Plan du site", "utility", "",
    "Human-readable map of the top three levels of the site.",
    "Browse the map", "all", "n.a.", "html-sitemap", 1,
    "Remains indexable and listed in sitemap.xml per url_rules; linked in footer.")

add("/en/accessibility/", "/fr/accessibilite/",
    "Accessibility statement", "Déclaration d'accessibilité", "utility", "",
    "Formal accessibility statement with conformance target and a feedback channel.",
    "Report an accessibility issue", "all", "n.a.", "accessibility", 3,
    "EN references WCAG; FR references RGAA per the French obligation; conformance target TBD-FROM-CLIENT.")

add("/en/cookie-preferences/", "/fr/preferences-cookies/",
    "Cookie preferences", "Préférences de cookies", "utility", "",
    "Granular consent pane opened from the cookie banner.",
    "Save my preferences", "all", "n.a.", "cookie-consent", 1,
    "Excluded from sitemap.xml; opened from the cookie banner.")

# ============================== PRINCIPLES / URL RULES / META ==============================
PRINCIPLES = [
    "One brand, many doors: one voice, one URL tree — services, industries, tools and insights are entry angles into a single coherent narrative, never cloned microsites or near-duplicate doors.",
    "Every page justifies itself: each URL has a distinct substantive purpose, a named persona and keyword cluster, and embeds at least one interactive element (self-assessment, calculator, checklist, timeline, simulator) so engagement is structural, not bolted on.",
    "No near-duplicate doorway pages: one page per concept; subpages exist only where scope, framework or platform genuinely differs (e.g., ISO 27001 vs NIS2 vs GDPR readiness), and adjacent pages are compared pairwise at review.",
    "EN/FR parity from day one: the French tree mirrors the English tree 1:1 in count and structure, written as real French (not machine-literal), with reciprocal hreflang pairs; a page ships in both locales or not at all (permitted locale-specific legal exceptions aside).",
    "Trust is earned, never claimed: no fabricated offices, clients, awards, numbers or certifications; credential pages publish only verified facts, and anything unverified is marked TBD-FROM-CLIENT until confirmed.",
    "Journey coverage: the tree maps awareness → research → comparison → decision, with tools and insights giving value up front and consultation CTAs as the gentle gate — never paywalled basics.",
    "Pre-launch honesty: every interactive module and case study runs on clearly-labeled synthetic demo data; planned-at-launch insights slots are real pages, while future dynamic articles stay outside this inventory.",
    "Findability and depth discipline: any page is reachable within three clicks of home, at most two URL segments under a section root, and the glossary interlinks security jargon across the whole site.",
]

URL_RULES = [
    "All URLs are lowercase, ASCII-only, hyphen-separated (kebab-case); French accents are stripped (é→e) and apostrophes become hyphens (conditions d'utilisation → conditions-d-utilisation).",
    "Evergreen URLs never embed dates or version numbers; insight slugs are evergreen handles, not /YYYY/MM/ archive paths.",
    "Both locales use explicit prefixes — EN at /en/…, FR at /fr/…; the bare root / is a language-negotiated redirect only, never a content page or sitemap row.",
    "Every page is a reciprocal hreflang pair (EN ↔ FR 1:1) with x-default pointing to the EN URL; sitemap.xml entries carry hreflang annotations.",
    "Trailing slash is canonical (/en/services/penetration-testing/); non-slash requests 301-redirect to canonical and internal links always use the canonical form.",
    "French slugs are real French under /fr/ (e.g., /fr/services/tests-intrusion/, /fr/ressources/livres-blancs/); identical loanword slugs (iso-27001, zero-trust, red-team) may match across locales.",
    "Glossary slugs are singular plain terms under /en/insights/glossary/ and /fr/ressources/glossaire/ (e.g., /en/insights/glossary/zero-trust/; /fr/ressources/glossaire/rgpd/).",
    "Locale-specific legal pages are permitted (e.g., France-mandated mentions légales) but must not be force-paired in hreflang; none are planned at launch — all six legal pages are symmetric EN/FR pairs.",
    "Utility pages (/en/404/, /en/search/, /en/cookie-preferences/) are excluded from sitemap.xml and noindexed where appropriate; /en/sitemap/ (HTML) and /en/accessibility/ remain indexable.",
    "Depth discipline: at most two segments under a section root; no slug changes post-launch without a 301 map; sitemap.xml is split per locale (sitemap-en.xml, sitemap-fr.xml).",
]

META_NOTES = [
    "FR mirrors EN 1:1 (166 EN / 166 FR): every row carries path_fr + title_fr; no separate FR rows are emitted.",
    "Both locales use explicit URL prefixes (/en/…, /fr/…); the bare root / is a redirect only, per url_rules — consistent with the repo's [locale] routing and prior sitemap decisions.",
    "Articles, guides, whitepapers and case studies are planned-at-launch template slots counted as pages; future dynamic articles are NOT counted in this inventory.",
    "No fabricated facts: company story, team, certifications, offices, clients, awards, hotlines, SLAs and pricing are marked TBD-FROM-CLIENT; trust pages publish solely verified credentials.",
    "All interactive modules and all case studies run on clearly-labeled synthetic demo data (site is pre-launch).",
    "Persona keys align with research/02_audience_journeys.json: p1 CISO/head of information security · p2 IT director/manager (SMB de-facto buyer) · p3 compliance officer/DPO · p4 executive sponsor (CEO/COO, budget approver) · p5 candidate · p6 journalist/analyst/partner; 'all' = every persona.",
    "Glossary is capped at 40 launch terms; long-tail terms will be added post-launch as dynamic entries outside this inventory.",
    "Locale-specific legal pages are permitted by url_rules but none are planned: all legal pages are symmetric EN/FR pairs (FR tree rooted at /fr/informations-legales/).",
    "priority scale: 5 flagship/conversion doors · 4 decision-stage and hub content · 3 supporting content · 2 policies · 1 utilities.",
]

# ============================== BUILD ==============================
pages = []
for i, r in enumerate(rows, start=1):
    pages.append({
        "id": i,
        "path_en": r["pen"],
        "path_fr": r["pfr"],
        "title_en": r["ten"],
        "title_fr": r["tfr"],
        "type": r["typ"],
        "parent": r["parent"],
        "purpose": r["purpose"],
        "primary_cta": r["cta"],
        "persona": r["persona"],
        "journey_stage": r["stage"],
        "keyword_cluster": r["cluster"],
        "priority": r["prio"],
        "notes": r["notes"],
    })


def section_of(path_en):
    if path_en == "/en/":
        return "home"
    for slug in ("services", "industries", "insights", "about", "tools", "contact", "legal"):
        if path_en.startswith("/en/" + slug + "/"):
            return slug
    return "utilities"


SECTION_META = [
    ("Home", "home", "The brand's single cinematic entry point, routing each persona to their fastest door."),
    ("Services", "services", "Commercial core: ten services and thirteen scope-specific deep-dives, from assessment to response."),
    ("Industries", "industries", "Six sector doors translating the same services into industry threats and obligations."),
    ("Insights", "insights", "Content engine: hubs plus 30 articles, 12 guides, 7 whitepapers, 7 demo case studies and a 40-term glossary."),
    ("About", "about", "Trust layer: story, method, values, team, verified certifications, R1 and careers."),
    ("Tools", "tools", "Interactive layer: hub plus eight modules that convert reading into doing."),
    ("Contact", "contact", "Conversion doors: general contact, consultation booking and press."),
    ("Legal", "legal", "Policies and notices required to operate honestly in both locales."),
    ("Utilities", "utilities", "Cross-cutting utility pages: error recovery, search, HTML sitemap, accessibility and consent."),
]

counts = Counter(section_of(p["path_en"]) for p in pages)
sections = [{"name": name, "slug": slug, "page_count": counts[slug], "purpose": purpose}
            for name, slug, purpose in SECTION_META]

TYPE_ORDER = ["home", "hub", "service", "industry", "insight-hub", "article", "guide",
              "whitepaper", "case-study", "glossary-term", "about", "careers", "tool",
              "contact", "legal", "utility"]
by_type = {t: sum(1 for p in pages if p["type"] == t) for t in TYPE_ORDER}
by_priority = {str(k): sum(1 for p in pages if p["priority"] == k) for k in range(1, 6)}
totals = {"by_type": by_type, "by_priority": by_priority, "en_total": len(pages)}

data = {
    "meta": {
        "task_id": 3,
        "researched_at": "2026-11-28T00:00:00Z",
        "en_page_count": len(pages),
        "fr_page_count": len(pages),
        "notes": META_NOTES,
    },
    "principles": PRINCIPLES,
    "url_rules": URL_RULES,
    "sections": sections,
    "pages": pages,
    "totals": totals,
}

with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

# ============================== VALIDATION ==============================
with open(OUT_PATH, encoding="utf-8") as f:
    check = json.load(f)

n = len(check["pages"])
assert check["meta"]["en_page_count"] == n, "meta.en_page_count mismatch"
assert check["meta"]["fr_page_count"] == n, "meta.fr_page_count mismatch"
assert 160 <= n <= 200, f"page count {n} outside 160-200"
assert sum(s["page_count"] for s in check["sections"]) == n, "sections rollup mismatch"

ids = [p["id"] for p in check["pages"]]
assert ids == list(range(1, n + 1)) and len(set(ids)) == n, "ids not sequential/unique"
pens = [p["path_en"] for p in check["pages"]]
pfrs = [p["path_fr"] for p in check["pages"]]
assert len(set(pens)) == n and len(set(pfrs)) == n, "duplicate paths"
parents = {""} | set(pens)
assert all(p["parent"] in parents for p in check["pages"]), "unresolved parent"
assert all(p["type"] in ALLOWED_TYPES for p in check["pages"]), "bad type"
assert all(p["journey_stage"] in ALLOWED_STAGES for p in check["pages"]), "bad stage"
assert all(all(tok in ALLOWED_PERSONAE for tok in p["persona"].split(",")) for p in check["pages"]), "bad persona"
assert all(1 <= p["priority"] <= 5 for p in check["pages"]), "bad priority"
assert all(p["path_en"] == "/en/" or p["path_en"].startswith("/en/") for p in check["pages"]), "bad EN prefix"
assert all(p["path_fr"] == "/fr/" or p["path_fr"].startswith("/fr/") for p in check["pages"]), "bad FR prefix"
assert all(p["title_fr"] and p["purpose"] and p["primary_cta"] and p["keyword_cluster"] for p in check["pages"]), "empty required field"
assert sum(check["totals"]["by_type"].values()) == n, "by_type mismatch"
assert sum(int(k) * v for k, v in check["totals"]["by_priority"].items()) >= 0
assert sum(check["totals"]["by_priority"].values()) == n, "by_priority mismatch"

size = os.path.getsize(OUT_PATH)
print(f"JSON VALID: {OUT_PATH} ({size:,} bytes)")
print(f"en_total = {n} | fr_page_count = {check['meta']['fr_page_count']} (1:1 mirror)")
print("sections rollup:")
for s in check["sections"]:
    print(f"  {s['name']:<10} {s['page_count']:>4}")
print("by_type:", json.dumps(check["totals"]["by_type"], ensure_ascii=False))
print("by_priority:", json.dumps(check["totals"]["by_priority"]))
print("principles:", len(check["principles"]), "| url_rules:", len(check["url_rules"]),
      "| meta.notes:", len(check["meta"]["notes"]))
print("ALL VALIDATION CHECKS PASSED")
