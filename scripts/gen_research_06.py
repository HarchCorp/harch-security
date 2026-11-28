#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_research_06.py — Task 06: SEO keyword architecture for the
"MAKE HARCH SECURITY UNFORGETTABLE" site redesign.

Generates /home/z/my-project/research/06_seo_keywords.json with keys:
  meta, methodology, clusters, page_mapping, expansion_plan, serp_notes.

Hard rules honored in this script:
  * Volume/competition values are ESTIMATE BANDS ONLY (high/medium/low);
    no precise search-volume or difficulty numbers are ever asserted.
  * Brand terms are placeholders (TBD-FROM-CLIENT); no facts about
    Harch Security are invented.
  * Geo clusters are CANDIDATE markets — confirm with client.
  * FR keywords are native French search phrasing, not EN translations.
  * Page mapping aligns strictly to the pinned IA:
    Home / Services / Industries / Insights / About / Tools / Contact / Legal.
"""

import concurrent.futures
import datetime
import json
import os
import urllib.request

OUT_DIR = "/home/z/my-project/research"
OUT_PATH = os.path.join(OUT_DIR, "06_seo_keywords.json")
TODAY = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
CHECK_TIMEOUT = 8

INTENTS = {"informational", "commercial", "transactional", "navigational", "branded"}
IA_SECTIONS = {"Home", "Services", "Industries", "Insights", "About", "Tools", "Contact", "Legal"}
BANDS = {"high", "medium", "low"}
PAGE_TYPES = {
    "home", "services hub", "service page", "industry page", "guide",
    "glossary term", "tool page", "careers page", "contact page",
    "legal page", "case study",
}

FAMILIES = {
    "branded": 3, "services": 19, "industries": 6, "geo_candidates": 5,
    "guides": 12, "glossary": 5, "careers": 1, "tools": 6,
    "contact_legal_cases": 3,
}

# ---------------------------------------------------------------------------
# Cluster helpers
# ---------------------------------------------------------------------------

clusters = []
KEYS = []


def C(key, family, name_en, name_fr, intent, page_type, ia, priority,
      vol, comp, ken, kfr, notes):
    assert intent in INTENTS, intent
    assert ia in IA_SECTIONS, ia
    assert page_type in PAGE_TYPES, page_type
    assert 1 <= priority <= 5, priority
    assert vol in BANDS and comp in BANDS, (vol, comp)
    assert 6 <= len(ken) <= 12, (key, "EN count", len(ken))
    assert 4 <= len(kfr) <= 8, (key, "FR count", len(kfr))
    assert len(set(ken)) == len(ken), (key, "dup EN")
    assert len(set(kfr)) == len(kfr), (key, "dup FR")
    KEYS.append(key)
    clusters.append({
        "_key": key,
        "_family": family,
        "name_en": name_en,
        "name_fr": name_fr,
        "intent": intent,
        "target_page_type": page_type,
        "ia_section": ia,
        "priority": priority,
        "est_volume_band": vol,
        "competition_band": comp,
        "keywords_en": ken,
        "keywords_fr": kfr,
        "notes": notes,
    })


# ----------------------------- FAMILY: branded -----------------------------

C("branded_company", "branded",
  "Branded — company name (placeholder)", "Marque — Harch Security (placeholder)",
  "branded", "home", "Home", 2, "low", "low",
  ["harch security", "harch security company", "harch security services",
   "harch security website", "harch security contact", "harch security reviews",
   "harch security pricing"],
  ["harch security", "harch sécurité", "harch security avis",
   "harch security contact", "harch security tarifs"],
  "Placeholder brand terms — real brand demand is TBD-FROM-CLIENT (measured via GSC after launch); "
  "volume band is an ESTIMATE placeholder, not data. Expect sitelinks on navigational SERPs once indexed (ESTIMATE).")

C("branded_r1", "branded",
  "Branded — R1 product (placeholder)", "Marque — produit R1 (placeholder)",
  "branded", "home", "Home", 4, "low", "low",
  ["harch r1", "harch security r1", "harch r1 platform", "harch r1 login",
   "harch r1 portal", "harch r1 documentation", "harch r1 pricing"],
  ["harch r1", "harch security r1", "harch r1 connexion", "harch r1 plateforme"],
  "Project context describes R1 as an internal product; public positioning, naming and page location "
  "are TBD-FROM-CLIENT. No product claims fabricated in this research.")

C("branded_careers", "branded",
  "Branded — careers & employer brand (placeholder)", "Marque — recrutement (placeholder)",
  "branded", "careers page", "About", 3, "low", "low",
  ["harch security jobs", "harch security careers", "harch security vacancies",
   "harch security recruitment", "harch security glassdoor", "harch security linkedin"],
  ["harch security recrutement", "harch security emploi", "harch security carrières",
   "harch security stage"],
  "Employer-brand queries TBD-FROM-CLIENT; job boards and review sites will intermix on these SERPs (ESTIMATE).")

# ----------------------------- FAMILY: core services -----------------------

C("cyb_company", "services",
  "Cybersecurity company / services (broad heads)", "Entreprise de cybersécurité (général)",
  "commercial", "services hub", "Services", 1, "high", "high",
  ["cybersecurity company", "cybersecurity services", "cybersecurity services company",
   "cybersecurity firm", "IT security company", "cybersecurity provider",
   "cybersecurity solutions for business", "business cybersecurity services",
   "cybersecurity consulting company"],
  ["entreprise cybersécurité", "société de cybersécurité", "prestataire cybersécurité",
   "sécurité informatique entreprise", "société sécurité informatique",
   "prestation cybersécurité", "consultant cybersécurité"],
  "Broadest commercial heads (volume high ESTIMATE, competition high ESTIMATE). Services hub is the "
  "primary owner; Home supports via internal links. FR 'sécurité informatique' heads are IT-general — "
  "keep the 'entreprise' qualifier.")

C("mssp", "services",
  "Managed security services / MSSP", "Services de sécurité managés (MSSP)",
  "commercial", "service page", "Services", 1, "medium", "medium",
  ["managed security services", "managed security service provider", "MSSP services",
   "MSSP", "managed cybersecurity services", "outsourced security services",
   "managed IT security services", "security services outsourcing"],
  ["supervision sécurité managée", "sécurité managée", "infogérance sécurité",
   "externalisation sécurité informatique", "MSSP", "services de sécurité managés",
   "prestataire MSSP"],
  "FR market phrases this as 'infogérance sécurité' / 'supervision managée' — native phrasing kept, "
  "not translated. Bands are ESTIMATES.")

C("soc", "services",
  "SOC as a Service / 24-7 monitoring", "SOC as a Service",
  "commercial", "service page", "Services", 2, "medium", "medium",
  ["SOC as a service", "managed SOC", "SOC services", "24/7 security monitoring",
   "outsourced SOC", "security operations center services", "SOC monitoring services",
   "security operations center as a service"],
  ["SOC externalisé", "SOC as a Service", "supervision sécurité 24/7", "SOC managé",
   "centre opérationnel de sécurité", "externalisation SOC"],
  "EN established category; FR mixes the anglicism (SOC as a Service) with native phrasing "
  "(supervision sécurité 24/7) — both retained.")

C("mdr", "services",
  "Managed detection & response (MDR)", "Détection et réponse managées (MDR)",
  "commercial", "service page", "Services", 2, "medium", "medium",
  ["managed detection and response", "MDR services", "MDR provider", "MDR solution",
   "managed detection and response services", "MDR cybersecurity", "24/7 detection and response"],
  ["MDR", "détection et réponse managées", "service MDR", "MDR entreprise",
   "détection de menaces managée", "offres MDR"],
  "MDR/MSSP boundary is blurry in the market; decide one vs two pages after the phase-2 "
  "SERP-overlap test (ESTIMATE). Comparison guide cluster c36 supports.")

C("ir", "services",
  "Incident response / DFIR", "Réponse aux incidents",
  "commercial", "service page", "Services", 1, "medium", "medium",
  ["incident response services", "cyber incident response", "incident response company",
   "incident response retainer", "DFIR services", "cyber incident response team",
   "data breach response services", "cyber crisis management services"],
  ["réponse incident", "réponse à incident cyber", "gestion de crise cyber",
   "assistance incident de sécurité", "cellule de crise cyber",
   "prestataire réponse incident", "équipe de réponse aux incidents"],
  "Urgent-intent demand spikes during incident waves (volatility ESTIMATE); page needs fast LCP, "
  "hotline CTA and 'what to do now' steps. FR commonly says 'gestion de crise'.")

C("pentest", "services",
  "Penetration testing services", "Tests d'intrusion",
  "commercial", "service page", "Services", 1, "high", "high",
  ["penetration testing services", "penetration testing company", "pen test services",
   "penetration testing provider", "web application penetration testing",
   "network penetration testing", "external penetration test", "internal penetration test",
   "red team services", "penetration testing for business"],
  ["test d'intrusion", "test d'intrusion entreprise", "prestation test d'intrusion",
   "test d'intrusion applicatif", "test d'intrusion externe", "pentest", "red team",
   "entreprise de test d'intrusion"],
  "Flagship cluster (volume high ESTIMATE, competition high ESTIMATE); feeds the c39 cost cluster; "
  "methodology badges only if genuinely held — TBD-FROM-CLIENT.")

C("vuln", "services",
  "Vulnerability assessment & management", "Gestion des vulnérabilités",
  "commercial", "service page", "Services", 3, "medium", "medium",
  ["vulnerability assessment services", "vulnerability scanning services",
   "vulnerability management services", "external vulnerability scanning",
   "continuous vulnerability scanning", "vulnerability management as a service",
   "network vulnerability assessment"],
  ["scan de vulnérabilités", "gestion des vulnérabilités", "analyse de vulnérabilités",
   "scan de vulnérabilités externe", "identification des vulnérabilités",
   "prestation scan de vulnérabilités"],
  "Overlaps the pentest cluster; SERP-overlap check in phase 2 decides page split/merge (ESTIMATE).")

C("risk", "services",
  "Cyber risk assessment", "Évaluation des risques cyber",
  "commercial", "service page", "Services", 2, "medium", "medium",
  ["cyber risk assessment", "cyber risk assessment services", "security risk assessment",
   "IT risk assessment services", "cybersecurity risk analysis",
   "enterprise cyber risk assessment", "risk assessment as a service"],
  ["évaluation des risques cyber", "analyse de risques cyber",
   "cartographie des risques cyber", "évaluation des risques SI", "EBIOS Risk Manager",
   "prestation analyse de risques"],
  "EBIOS Risk Manager is the ANSSI-referenced method in the FR market (cite cyber.gouv.fr) — a strong "
  "FR differentiator. Bands are ESTIMATES.")

C("audit", "services",
  "Security audit", "Audit de sécurité",
  "commercial", "service page", "Services", 1, "medium", "medium",
  ["security audit services", "IT security audit", "cybersecurity audit",
   "security audit company", "technical security audit",
   "cyber security audit services", "IT audit and security assessment"],
  ["audit de sécurité informatique", "audit cybersécurité", "audit de sécurité",
   "audit sécurité SI", "prestation audit de sécurité", "audit technique sécurité"],
  "Broad audit heads overlap compliance audits — disambiguate via internal links to the "
  "ISO/NIS2/RGPD pages. Bands are ESTIMATES.")

C("iso", "services",
  "ISO 27001 consulting & certification support", "ISO 27001",
  "commercial", "service page", "Services", 1, "medium", "medium",
  ["ISO 27001 consulting services", "ISO 27001 certification support",
   "ISO 27001 implementation services", "ISO 27001 consultants",
   "ISO 27001 gap analysis", "ISO 27001 audit services", "ISMS implementation"],
  ["accompagnement ISO 27001", "certification ISO 27001", "audit ISO 27001",
   "mise en conformité ISO 27001", "SMSI", "consultant ISO 27001",
   "obtenir la certification ISO 27001"],
  "Three-page strategy: service page (here) + guide (c43) + cost content (c39). Never promise "
  "certification itself (accredited certifiers issue certificates — keep claims accurate).")

C("nis2", "services",
  "NIS2 compliance services", "Conformité NIS2",
  "commercial", "service page", "Services", 1, "medium", "low",
  ["NIS2 compliance services", "NIS2 requirements", "NIS2 compliance",
   "NIS2 gap analysis", "NIS2 readiness assessment", "NIS2 consulting",
   "NIS2 implementation support"],
  ["conformité NIS2", "directive NIS2", "audit NIS2", "accompagnement NIS2",
   "mise en conformité NIS2", "NIS2 exigences", "NIS2 obligations"],
  "Regulatory momentum (demand rising ESTIMATE); member-state transposition status varies by "
  "market — verify current national status in phase 2 and cite the EU NIS2 page.")

C("gdpr", "services",
  "GDPR / RGPD compliance & DPO services", "Conformité RGPD / DPO",
  "commercial", "service page", "Services", 1, "high", "high",
  ["GDPR compliance services", "GDPR consulting", "GDPR audit services", "DPO services",
   "outsourced DPO", "GDPR compliance check", "data protection services", "GDPR consultant"],
  ["audit RGPD", "conformité RGPD", "DPO externalisé", "DPO à temps partagé",
   "consultant RGPD", "prestation DPO", "mise en conformité RGPD"],
  "FR market has mature native offerings phrased 'DPO externalisé' / 'DPO à temps partagé' — kept "
  "verbatim. Law-firm competition ESTIMATE high.")

C("training", "services",
  "Security awareness training & phishing simulation", "Sensibilisation et formation cybersécurité",
  "commercial", "service page", "Services", 1, "medium", "medium",
  ["security awareness training", "cybersecurity awareness training",
   "phishing simulation services", "security awareness program",
   "employee cybersecurity training", "phishing simulation for companies",
   "cyber awareness training"],
  ["formation cybersécurité", "formation sensibilisation cybersécurité",
   "simulation de phishing", "campagne de phishing",
   "sensibilisation sécurité informatique", "formation sécurité informatique employés",
   "e-learning cybersécurité"],
  "FR 'formation cybersécurité' also attracts student/course intent — qualify with "
  "entreprise/salariés modifiers; split decision after the phase-2 SERP check (ESTIMATE).")

C("cloud", "services",
  "Cloud security services", "Sécurité du cloud",
  "commercial", "service page", "Services", 2, "medium", "high",
  ["cloud security services", "cloud security consulting", "AWS security services",
   "Azure security consulting", "cloud security assessment",
   "cloud security posture management", "cloud infrastructure security services"],
  ["sécurité cloud", "audit sécurité cloud", "sécurité AWS", "sécurité Azure",
   "sécurisation environnement cloud", "posture de sécurité cloud",
   "sécurité infrastructure cloud"],
  "Hyperscaler docs and large integrators compete here (competition ESTIMATE high) — angle: "
  "vendor-neutral posture reviews.")

C("email", "services",
  "Email security services", "Sécurité de la messagerie",
  "commercial", "service page", "Services", 2, "medium", "medium",
  ["email security services", "secure email gateway services", "email security company",
   "anti phishing services", "DMARC implementation services",
   "email protection for business", "email security solutions for business",
   "SPF DKIM DMARC setup"],
  ["sécurité messagerie entreprise", "antispam entreprise", "DMARC mise en place",
   "SPF DKIM DMARC", "protection anti-hameçonnage", "sécurisation messagerie",
   "passerelle de messagerie sécurisée"],
  "DMARC/SPF/DKIM queries are technical-adjacent; the how-to guide cluster (c35) captures them.")

C("edr", "services",
  "EDR / XDR endpoint security services", "EDR / XDR",
  "commercial", "service page", "Services", 2, "medium", "high",
  ["EDR services", "EDR solutions for business", "XDR solutions", "managed EDR services",
   "EDR deployment services", "endpoint detection and response services",
   "EDR monitoring services", "endpoint security services"],
  ["EDR entreprise", "solution EDR", "EDR managé", "XDR",
   "antivirus nouvelle génération", "détection et réponse sur terminaux", "EDR prestataire"],
  "Vendor-dominated SERPs (competition ESTIMATE high) — differentiate via the managed-service "
  "angle rather than product reviews.")

C("vciso", "services",
  "vCISO / RSSI externalisé", "RSSI externalisé / vCISO",
  "commercial", "service page", "Services", 1, "medium", "low",
  ["vCISO services", "virtual CISO services", "fractional CISO", "outsourced CISO",
   "vCISO consulting", "part-time CISO services", "virtual CISO provider"],
  ["RSSI externalisé", "RSSI à temps partagé", "vCISO", "RSSI externalisé prix",
   "RSSI freelance", "direction sécurité externalisée", "CISO externalisé"],
  "Strong FR-native cluster ('RSSI à temps partagé' is an established offering pattern); pricing "
  "queries bridge to the c39 cost cluster. Bands are ESTIMATES.")

C("drbc", "services",
  "Disaster recovery & business continuity (PRA/PCA)", "Plan de reprise et continuité d'activité (PRA/PCA)",
  "commercial", "service page", "Services", 2, "medium", "low",
  ["disaster recovery services", "business continuity planning services", "DRaaS providers",
   "IT disaster recovery services", "business continuity consulting",
   "disaster recovery plan services", "DRP development services"],
  ["plan de reprise d'activité", "PRA informatique", "continuité d'activité", "PCA",
   "plan de continuité d'activité", "prestataire PRA", "gestion de crise informatique"],
  "FR uses the official acronyms PRA/PCA — keep both acronym and expanded forms; the glossary "
  "cluster c50 cross-supports.")

C("compliance_multi", "services",
  "Compliance services (multi-framework umbrella)", "Conformité multi-cadres",
  "commercial", "service page", "Services", 3, "medium", "medium",
  ["cybersecurity compliance services", "IT compliance consulting",
   "regulatory compliance services", "compliance assessment services",
   "security compliance consulting", "multi-framework compliance services"],
  ["conformité informatique", "accompagnement conformité", "audit de conformité",
   "conseil en conformité", "conformité réglementaire SI", "prestation conformité"],
  "Umbrella cluster — routes traffic to framework pages (ISO/NIS2/RGPD/DORA). Cannibalization "
  "guardrail: this page must not also target the framework heads.")

# ----------------------------- FAMILY: industries -------------------------

C("fin", "industries",
  "Industry — financial services", "Cybersécurité — finance",
  "commercial", "industry page", "Industries", 2, "medium", "high",
  ["cybersecurity for financial services", "financial services cybersecurity",
   "bank cybersecurity services", "fintech cybersecurity", "DORA compliance services",
   "financial data security services", "cybersecurity for banks"],
  ["cybersécurité finance", "cybersécurité bancaire", "sécurité informatique banque",
   "conformité DORA", "sécurité fintech", "cybersécurité secteur financier"],
  "DORA adds an EU regulatory angle (demand ESTIMATE rising); internal links to c14/c22.")

C("health", "industries",
  "Industry — healthcare", "Cybersécurité — santé",
  "commercial", "industry page", "Industries", 2, "medium", "medium",
  ["healthcare cybersecurity services", "hospital cybersecurity",
   "medical data security services", "health IT security",
   "patient data protection services", "cybersecurity for clinics",
   "medical device security services"],
  ["cybersécurité santé", "sécurité informatique hôpital", "sécurité des données de santé",
   "certification HDS", "cybersécurité médicale", "protection des données médicales"],
  "FR-specific HDS (hébergement de données de santé) query is a differentiator; EN markets "
  "reference HIPAA — regulatory scope TBD-FROM-CLIENT before asserting anything.")

C("ot", "industries",
  "Industry — manufacturing, OT & ICS", "Cybersécurité industrielle (OT)",
  "commercial", "industry page", "Industries", 2, "medium", "low",
  ["OT security services", "industrial cybersecurity services", "ICS cybersecurity",
   "SCADA security services", "OT security assessment",
   "manufacturing cybersecurity services", "industrial control system security"],
  ["cybersécurité industrielle", "sécurité OT", "sécurité des systèmes industriels",
   "sécurité SCADA", "cybersécurité usine", "sécurité des automates industriels"],
  "Specialist cluster — volumes medium ESTIMATE, competition low ESTIMATE, lead quality typically "
  "high (ESTIMATE).")

C("retail", "industries",
  "Industry — retail & e-commerce", "Cybersécurité — commerce et e-commerce",
  "commercial", "industry page", "Industries", 3, "medium", "medium",
  ["ecommerce cybersecurity services", "retail cybersecurity services",
   "PCI DSS compliance services", "online payment security services",
   "ecommerce fraud protection", "retail data breach protection", "POS security services"],
  ["cybersécurité e-commerce", "sécurité site e-commerce", "conformité PCI DSS",
   "sécurité paiement en ligne", "sécurisation boutique en ligne",
   "cybersécurité commerce de détail"],
  "PCI DSS overlaps the finance cluster — primary ownership assigned HERE to avoid duplication; "
  "conflict logged for phase-2 review.")

C("public", "industries",
  "Industry — public sector", "Cybersécurité — secteur public",
  "commercial", "industry page", "Industries", 3, "medium", "medium",
  ["government cybersecurity services", "public sector cybersecurity",
   "municipal cybersecurity services", "cybersecurity for local government",
   "public administration security services", "state and local government cybersecurity"],
  ["cybersécurité secteur public", "sécurité informatique collectivités",
   "cybersécurité collectivités territoriales", "sécurité informatique mairie",
   "cybersécurité administration", "protection des données publiques"],
  "Procurement/tender-driven demand with long sales cycles (ESTIMATE); FR 'collectivités' "
  "phrasing is authentic.")

C("legal_prof", "industries",
  "Industry — legal & professional services", "Cybersécurité — professions juridiques",
  "commercial", "industry page", "Industries", 3, "low", "low",
  ["law firm cybersecurity", "cybersecurity for law firms", "legal industry cybersecurity",
   "law firm data security services", "cybersecurity for accountants",
   "professional services cybersecurity", "client data protection for law firms"],
  ["cybersécurité cabinet d'avocats", "sécurité informatique avocats",
   "cybersécurité notaires", "cybersécurité experts-comptables",
   "protection des données clients cabinet", "sécurité SI cabinet"],
  "Volumes low-medium ESTIMATE; confidentiality/trust positioning aligns with the brand tone.")

# ----------------------------- FAMILY: geo candidates ---------------------

C("geo_fr", "geo_candidates",
  "Geo candidate — France", "Marché candidat — France",
  "commercial", "service page", "Services", 3, "medium", "high",
  ["cybersecurity companies in France", "penetration testing France",
   "penetration testing companies in France", "managed SOC France",
   "incident response France", "vCISO France", "cybersecurity services France"],
  ["société cybersécurité France", "test d'intrusion Paris", "RSSI externalisé France",
   "audit RGPD France", "prestataire cybersécurité France", "SOC externalisé France",
   "test d'intrusion Lyon"],
  "CANDIDATE market — confirm with client; do not assert company geography. City-modifier FR "
  "long-tails (Paris/Lyon) from public autocomplete signals only; bands ESTIMATE; local pack + "
  "NAP consistency required if activated.")

C("geo_ma", "geo_candidates",
  "Geo candidate — Morocco / Maghreb", "Marché candidat — Maroc / Maghreb",
  "commercial", "service page", "Services", 3, "low", "low",
  ["cybersecurity companies in Morocco", "penetration testing Morocco",
   "cybersecurity services Casablanca", "managed security services Morocco",
   "cybersecurity Morocco", "SOC services Morocco"],
  ["cybersécurité Maroc", "sécurité informatique Casablanca", "test d'intrusion Maroc",
   "audit sécurité Maroc", "RSSI Maroc", "sécurité informatique Rabat"],
  "CANDIDATE market — confirm with client. Bilingual FR/EN demand mix; local-pack visibility and "
  "local references needed (ESTIMATE).")

C("geo_be", "geo_candidates",
  "Geo candidate — Belgium", "Marché candidat — Belgique",
  "commercial", "service page", "Services", 3, "low", "medium",
  ["cybersecurity companies in Belgium", "penetration testing Belgium",
   "managed SOC Belgium", "NIS2 compliance Belgium", "cybersecurity services Brussels",
   "MDR Belgium"],
  ["cybersécurité Belgique", "sécurité informatique Bruxelles", "test d'intrusion Belgique",
   "conformité NIS2 Belgique", "SOC externalisé Belgique", "audit sécurité Belgique"],
  "CANDIDATE market — confirm with client; national NIS2 transposition creates a local angle — "
  "verify law status in phase 2.")

C("geo_ch", "geo_candidates",
  "Geo candidate — Switzerland", "Marché candidat — Suisse",
  "commercial", "service page", "Services", 3, "low", "high",
  ["cybersecurity companies in Switzerland", "penetration testing Switzerland",
   "cybersecurity services Geneva", "managed SOC Switzerland", "vCISO Switzerland",
   "ISO 27001 consulting Switzerland"],
  ["cybersécurité Suisse", "sécurité informatique Genève", "test d'intrusion Suisse",
   "RSSI externalisé Suisse", "audit sécurité Suisse", "sécurité informatique Lausanne"],
  "CANDIDATE market — confirm with client; strong incumbent consultancies (competition ESTIMATE "
  "high); multilingual SERPs (FR/DE/IT) — DE/IT out of current scope.")

C("geo_qc", "geo_candidates",
  "Geo candidate — Quebec / francophone Canada", "Marché candidat — Québec",
  "commercial", "service page", "Services", 3, "low", "medium",
  ["cybersecurity companies in Quebec", "cybersecurity services Montreal",
   "penetration testing Quebec", "managed security services Quebec",
   "SOC services Montreal", "vCISO Quebec"],
  ["cybersécurité Québec", "sécurité informatique Montréal", "test d'intrusion Québec",
   "RSSI externalisé Québec", "test d'intrusion Montréal", "sécurité TI Québec"],
  "CANDIDATE market — confirm with client. Quebec French uses 'TI' (technologies de "
  "l'information) — locale-specific phrasing kept; would require fr-CA hreflang, not generic fr.")

# ----------------------------- FAMILY: informational guides ---------------

C("what_is", "guides",
  "Guides — 'what is X' definitions", "Guides « qu'est-ce que »",
  "informational", "guide", "Insights", 2, "high", "high",
  ["what is penetration testing", "what is a SOC in cybersecurity", "what is MDR",
   "what is incident response", "what is a security audit",
   "what is vulnerability assessment", "what is managed security services",
   "what is a vCISO", "what is MSSP"],
  ["qu'est-ce qu'un test d'intrusion", "c'est quoi un test d'intrusion",
   "qu'est-ce qu'un SOC", "qu'est-ce que le MDR", "qu'est-ce qu'un audit de sécurité",
   "qu'est-ce qu'un RSSI"],
  "Featured-snippet targets (ESTIMATE); each guide links to its matching service page; FR keeps "
  "both 'qu'est-ce que' and colloquial 'c'est quoi' phrasings.")

C("how_to", "guides",
  "Guides — 'how to X' prevention & readiness", "Guides « comment »",
  "informational", "guide", "Insights", 2, "medium", "medium",
  ["how to prevent ransomware attacks", "how to prevent phishing attacks",
   "how to create an incident response plan", "how to secure remote work",
   "how to choose a cybersecurity provider", "how to secure business email",
   "how to improve security posture"],
  ["comment se protéger d'un rançongiciel", "comment sécuriser ses emails",
   "comment choisir un prestataire cybersécurité", "comment sécuriser le télétravail",
   "comment protéger son entreprise du piratage", "comment réagir à une cyberattaque"],
  "HowTo rich results are restricted by Google (see serp_notes) — target featured snippets "
  "instead; step-list and table formatting.")

C("vs", "guides",
  "Guides — 'X vs Y' comparisons", "Comparatifs « X vs Y »",
  "informational", "guide", "Insights", 2, "medium", "medium",
  ["MDR vs MSSP", "MSSP vs MDR", "EDR vs XDR", "SIEM vs XDR",
   "penetration testing vs vulnerability scanning", "vCISO vs CISO",
   "red team vs pentest", "SOC vs SIEM"],
  ["EDR vs XDR", "test d'intrusion vs scan de vulnérabilités", "MSSP vs MDR",
   "pentest vs red team", "SOC vs SIEM", "RSSI vs DPO"],
  "Comparison tables required; FR naturally uses the anglicisms; high assisted-conversion "
  "content (ESTIMATE).")

C("best", "guides",
  "Guides — 'best X' selection queries", "Sélections « meilleurs X »",
  "informational", "guide", "Insights", 3, "medium", "high",
  ["best MDR providers", "best MSSP providers", "best SIEM tools", "best EDR solutions",
   "best penetration testing companies", "best cybersecurity companies",
   "top cybersecurity companies"],
  ["meilleures solutions EDR", "meilleurs MSSP", "meilleur SIEM",
   "meilleures entreprises de cybersécurité", "meilleurs prestataires cybersécurité",
   "meilleur antivirus entreprise"],
  "Listicle SERPs dominated by review affiliates (competition ESTIMATE high) — approach as "
  "'how to evaluate a provider' criteria guides, not fabricated rankings.")

C("checklist", "guides",
  "Guides — checklists & templates", "Checklists et modèles",
  "informational", "guide", "Insights", 2, "medium", "medium",
  ["cybersecurity checklist", "cybersecurity checklist for small business",
   "incident response checklist", "ISO 27001 audit checklist",
   "GDPR compliance checklist", "NIS2 compliance checklist",
   "cloud security checklist", "vendor security checklist"],
  ["checklist cybersécurité", "checklist RGPD", "checklist NIS2",
   "checklist sécurité informatique", "checklist audit ISO 27001",
   "modèle de plan de réponse aux incidents"],
  "'checklist' is used as-is in French (real usage); downloadable assets act as lead magnets "
  "(ESTIMATE); gated vs ungated TBD-FROM-CLIENT.")

C("cost", "guides",
  "Guides — cost & pricing queries", "Coûts et tarifs",
  "commercial", "guide", "Insights", 2, "medium", "medium",
  ["penetration testing cost", "how much does a penetration test cost",
   "penetration testing pricing", "vCISO cost", "MDR pricing",
   "SOC as a service cost", "ISO 27001 certification cost", "security audit cost",
   "GDPR audit cost"],
  ["test d'intrusion prix", "coût test d'intrusion", "prix pentest",
   "RSSI externalisé tarif", "tarif audit RGPD", "coût certification ISO 27001",
   "prix SOC externalisé", "tarif formation cybersécurité"],
  "Commercial-investigation intent; publish ranges only from phase-2 market data (ESTIMATE) — "
  "never invented prices; funnel to matching service pages.")

C("incident_signs", "guides",
  "Guides — 'signs of' / urgent incident queries", "Signes d'incident / urgence",
  "informational", "guide", "Insights", 2, "medium", "medium",
  ["signs of a phishing email", "signs you have been hacked",
   "how to tell if your computer is infected", "what to do if hacked",
   "what to do after a data breach", "signs of ransomware infection",
   "how to know if you have malware"],
  ["comment savoir si on a été piraté", "que faire en cas de piratage",
   "signes d'une cyberattaque", "que faire après une fuite de données",
   "comment détecter un rançongiciel", "entreprise piratée que faire"],
  "Urgent intent — visible emergency contact above the fold; mirrors the intent served by the FR "
  "government portal cybermalveillance.gouv.fr (cite).")

C("ransomware", "guides",
  "Guides — ransomware", "Rançongiciels",
  "informational", "guide", "Insights", 2, "high", "high",
  ["what is ransomware", "how does ransomware work", "ransomware prevention",
   "ransomware recovery", "types of ransomware", "ransomware attacks explained",
   "how to prevent ransomware"],
  ["qu'est-ce qu'un rançongiciel", "rançongiciel définition",
   "comment fonctionne un rançongiciel", "se protéger des rançongiciels",
   "attaques par rançongiciel", "que faire en cas de rançongiciel"],
  "'rançongiciel' is the official FR term (ANSSI usage) and widely searched; media-heavy SERPs "
  "(competition ESTIMATE high) — differentiate with an operator/DFIR perspective.")

C("phishing", "guides",
  "Guides — phishing & email threats", "Phishing / hameçonnage",
  "informational", "guide", "Insights", 2, "high", "high",
  ["what is phishing", "types of phishing attacks", "how to spot a phishing email",
   "phishing examples", "spear phishing explained", "what is email spoofing",
   "what is BEC fraud"],
  ["qu'est-ce que le phishing", "qu'est-ce que l'hameçonnage",
   "types d'attaques de phishing", "reconnaître un mail de phishing",
   "hameçonnage bancaire", "qu'est-ce que le spear phishing"],
  "Both FR phrasings kept — the anglicism 'phishing' dominates queries; 'hameçonnage' is the "
  "institutional term (ANSSI/CNIL usage).")

C("comp_guides", "guides",
  "Guides — compliance explainers (NIS2/ISO/GDPR)", "Guides conformité (NIS2, ISO, RGPD)",
  "informational", "guide", "Insights", 2, "medium", "medium",
  ["NIS2 explained", "who does NIS2 apply to", "NIS2 vs GDPR",
   "ISO 27001 requirements explained", "how to get ISO 27001 certified",
   "GDPR requirements for businesses", "ISO 27001 vs SOC 2"],
  ["conformité NIS2 guide", "à qui s'applique la NIS2", "obligations NIS2",
   "comment obtenir la certification ISO 27001", "exigences ISO 27001",
   "obligations RGPD entreprise"],
  "E-E-A-T critical: cite primary sources (EU NIS2 page, ISO, GDPR text, CNIL) and date-stamp "
  "regulatory changes; strong whitepaper candidates.")

C("smb_remote", "guides",
  "Guides — SMB security & remote work", "Télétravail et PME",
  "informational", "guide", "Insights", 2, "medium", "medium",
  ["remote work security best practices", "securing remote workforce",
   "small business cybersecurity guide", "cybersecurity for small business",
   "how to protect small business from cyber attacks", "home office security tips"],
  ["cybersécurité PME", "cybersécurité TPE", "sécurité télétravail",
   "sécuriser le travail à distance", "protection PME cyberattaques",
   "guide sécurité PME"],
  "SMB/PME segment is the volume engine of the guide program (ESTIMATE); funnels to packaged "
  "service tiers (packaging TBD-FROM-CLIENT).")

C("threats", "guides",
  "Guides — cyber threat landscape", "Paysage des menaces",
  "informational", "guide", "Insights", 3, "high", "high",
  ["types of cyber attacks", "common cyber attacks", "cyber attack examples",
   "what is a DDoS attack", "what is malware", "supply chain attack explained",
   "zero day vulnerability explained"],
  ["types de cyberattaques", "exemples de cyberattaques",
   "qu'est-ce qu'une attaque DDoS", "qu'est-ce qu'un malware",
   "attaques par chaîne d'approvisionnement", "qu'est-ce qu'une faille zero-day"],
  "Broad TOFU queries; media/vendor competition ESTIMATE high; use as feeders into the glossary "
  "and service pages.")

# ----------------------------- FAMILY: glossary ----------------------------

C("g_secops", "glossary",
  "Glossary — security operations terms", "Glossaire — opérations de sécurité",
  "informational", "glossary term", "Insights", 3, "medium", "high",
  ["SOC meaning", "what does SOC stand for", "SIEM definition", "EDR definition",
   "XDR definition", "MDR meaning", "MSSP definition", "SOAR meaning"],
  ["définition SOC", "SIEM définition", "EDR définition", "XDR définition",
   "MDR définition", "MSSP définition", "signification SOC"],
  "One URL per term with DefinedTerm schema; short-form definitions cross-linked to long-form "
  "c34 guides (duplication guardrail); vendor docs compete (competition ESTIMATE high).")

C("g_identity", "glossary",
  "Glossary — identity & access terms", "Glossaire — identités et accès",
  "informational", "glossary term", "Insights", 3, "medium", "medium",
  ["what is IAM", "zero trust definition", "what is MFA", "what is SSO",
   "privileged access management definition", "least privilege definition",
   "identity and access management explained"],
  ["qu'est-ce que l'IAM", "définition zero trust", "qu'est-ce que le MFA",
   "authentification multifacteur définition", "définition moindre privilège",
   "PAM définition"],
  "Zero-trust interest rising (ESTIMATE); supports the cloud-security service page via internal "
  "links.")

C("g_threats", "glossary",
  "Glossary — threat & attack technique terms", "Glossaire — menaces et techniques",
  "informational", "glossary term", "Insights", 3, "medium", "medium",
  ["what is a threat actor", "threat intelligence definition", "OSINT definition",
   "brute force attack definition", "SQL injection explained",
   "social engineering definition", "what is a botnet"],
  ["qu'est-ce que l'OSINT", "ingénierie sociale définition", "injection SQL définition",
   "attaque par force brute définition", "intelligence des menaces définition",
   "qu'est-ce qu'un botnet"],
  "Reference MITRE ATT&CK for technique pages (E-E-A-T citation, attack.mitre.org).")

C("g_privacy", "glossary",
  "Glossary — data protection & privacy terms", "Glossaire — données personnelles",
  "informational", "glossary term", "Insights", 3, "medium", "medium",
  ["DPO definition", "what is a DPIA", "data minimization definition",
   "personal data definition GDPR", "pseudonymization definition",
   "breach notification definition"],
  ["définition DPO", "qu'est-ce qu'une AIPD", "définition données personnelles",
   "pseudonymisation définition", "minimisation des données définition",
   "registre des traitements"],
  "Rich native FR compliance vocabulary (AIPD, registre des traitements) supports c15; CNIL "
  "citations for E-E-A-T (cnil.fr).")

C("g_grc", "glossary",
  "Glossary — continuity, risk & GRC terms", "Glossaire — continuité et GRC",
  "informational", "glossary term", "Insights", 3, "low", "low",
  ["RTO and RPO definition", "what is a business continuity plan",
   "disaster recovery definition", "what is GRC", "risk register definition",
   "business impact analysis definition"],
  ["PRA définition", "PCA définition", "RTO RPO définition", "qu'est-ce que le GRC",
   "politique de sécurité définition", "analyse d'impact sur l'activité"],
  "Low-volume long-tail but cheap wins (competition ESTIMATE low); reinforces the c21 service "
  "page.")

# ----------------------------- FAMILY: careers -----------------------------

C("careers", "careers",
  "Careers & talent content", "Carrières en cybersécurité",
  "informational", "careers page", "About", 4, "high", "high",
  ["cybersecurity careers", "how to become a cybersecurity analyst", "cybersecurity jobs",
   "penetration tester career path", "SOC analyst career", "how to get into cybersecurity",
   "cybersecurity career path"],
  ["métiers de la cybersécurité", "devenir analyste SOC", "devenir testeur d'intrusion",
   "carrière cybersécurité", "devenir RSSI", "salaire RSSI",
   "travailler dans la cybersécurité"],
  "SERPs dominated by job boards and education sites (competition ESTIMATE high); realistic goal "
  "is employer-brand visibility; career-guide content may sit in Insights with links to the "
  "careers page (phase-2 split decision).")

# ----------------------------- FAMILY: tools -------------------------------

C("tool_password", "tools",
  "Tool — password strength & generators", "Outil — mots de passe",
  "informational", "tool page", "Tools", 3, "high", "high",
  ["password strength checker", "password strength test", "how strong is my password",
   "password generator", "secure password generator", "test my password strength"],
  ["testeur de robustesse mot de passe", "vérifier la robustesse d'un mot de passe",
   "générateur de mot de passe sécurisé", "tester mon mot de passe",
   "générateur mot de passe fort"],
  "Classic free-tool link magnet (volume ESTIMATE high, big-brand competition ESTIMATE high); "
  "client-side computation only — nothing leaves the browser (trust requirement for a security "
  "brand).")

C("tool_breach", "tools",
  "Tool — breach / leak checkers", "Outil — fuites de données",
  "informational", "tool page", "Tools", 2, "medium", "high",
  ["have I been pwned", "check if my email has been hacked", "data breach checker",
   "email breach check", "check data breaches", "password leak checker"],
  ["vérifier fuite de données", "mon email a-t-il fuité",
   "vérifier si mon email a été piraté", "fuite de mots de passe vérifier",
   "test fuite de données"],
  "Have I Been Pwned owns the EN SERPs (cite haveibeenpwned.com) — differentiate with EN+FR UI "
  "and domain-level checks for businesses; strict no-logging messaging required.")

C("tool_riskcalc", "tools",
  "Tool — risk & cost calculators", "Calculateurs de risque et de coût",
  "informational", "tool page", "Tools", 3, "medium", "low",
  ["ransomware cost calculator", "data breach cost calculator", "cyber risk calculator",
   "cybersecurity ROI calculator", "security budget calculator",
   "cost of a data breach calculator"],
  ["calculateur coût cyberattaque", "coût d'une cyberattaque calcul",
   "calculateur risque cyber", "calculateur coût violation de données",
   "simulateur budget cybersécurité"],
  "All tool outputs must be labeled ESTIMATE with a visible methodology note (transparency = "
  "trust); gated full-report option TBD-FROM-CLIENT.")

C("tool_compliance", "tools",
  "Tool — compliance self-assessments & checkers", "Diagnostic de conformité en ligne",
  "informational", "tool page", "Tools", 2, "medium", "low",
  ["GDPR compliance checklist tool", "NIS2 readiness checker",
   "NIS2 self-assessment tool", "ISO 27001 gap analysis tool", "GDPR self-assessment",
   "compliance quiz"],
  ["test de conformité RGPD", "auto-évaluation NIS2", "outil checklist RGPD",
   "diagnostic cybersécurité en ligne", "quiz conformité RGPD",
   "auto-diagnostic sécurité informatique"],
  "Diagnostic tools convert compliance-anxious buyers well (ESTIMATE); the results page "
  "deep-links to the matching service page.")

C("tool_quiz", "tools",
  "Tool — phishing & awareness quizzes", "Quiz phishing et sensibilisation",
  "informational", "tool page", "Tools", 3, "medium", "medium",
  ["phishing quiz", "can you spot a phishing email", "phishing test free",
   "cybersecurity quiz", "security awareness quiz",
   "how good are you at spotting phishing"],
  ["quiz phishing", "test anti-hameçonnage", "quiz cybersécurité",
   "test de sensibilisation au phishing", "quiz sécurité informatique",
   "reconnaître les emails frauduleux quiz"],
  "Shareable awareness tool supporting the c16 training service; an embeddable version for "
  "client campaigns is a phase-2 idea (not promised).")

C("tool_scan", "tools",
  "Tool — exposure & email security scanners", "Scanners d'exposition",
  "informational", "tool page", "Tools", 3, "medium", "medium",
  ["free vulnerability scanner online", "website security scan", "SSL checker",
   "DMARC checker", "DNS security check", "email security checker",
   "external exposure scan"],
  ["scanner de vulnérabilités gratuit", "test sécurité site web",
   "vérificateur DMARC", "test DMARC", "analyseur SSL",
   "audit en ligne sécurité site"],
  "Non-invasive external checks only (DNS/DMARC/SSL headers) — scope TBD-FROM-CLIENT; never "
  "market as a full pentest (accuracy of claims).")

# ------------------- FAMILY: contact / legal / case studies ------------------

C("contact", "contact_legal_cases",
  "Contact / quote intent", "Contact et devis",
  "transactional", "contact page", "Contact", 2, "low", "low",
  ["cybersecurity consultation", "cybersecurity quote",
   "request a penetration test quote", "cybersecurity services pricing request",
   "contact cybersecurity company", "security assessment request"],
  ["devis cybersécurité", "devis test d'intrusion", "devis audit de sécurité",
   "contact expert cybersécurité", "demander un devis cybersécurité",
   "prestation cybersécurité devis"],
  "Transactional tail; the Contact page owns generic quote queries while each service page "
  "carries its own 'devis <service>' CTA; emergency/hotline channels TBD-FROM-CLIENT.")

C("legal", "contact_legal_cases",
  "Branded legal & policy navigational", "Pages légales (marque)",
  "navigational", "legal page", "Legal", 5, "low", "low",
  ["harch security privacy policy", "harch security terms of service",
   "harch security legal notice", "harch security cookie policy",
   "cybersecurity company privacy policy", "harch security GDPR statement"],
  ["harch security politique de confidentialité", "harch security mentions légales",
   "harch security CGU", "harch security cookies"],
  "Mostly branded navigational queries to Legal pages; FR-market convention expects a "
  "'mentions légales' page (confirm exact obligations with client counsel — flagged, not legal "
  "advice); generic privacy queries are handled by the c49 glossary cluster.")

C("cases", "contact_legal_cases",
  "Case studies & client proof", "Études de cas",
  "commercial", "case study", "Insights", 4, "low", "low",
  ["cybersecurity case studies", "penetration testing case study",
   "incident response case study", "SOC implementation case study",
   "managed security case study", "cybersecurity project examples"],
  ["étude de cas cybersécurité", "étude de cas test d'intrusion",
   "retours d'expérience cybersécurité", "cas clients sécurité informatique",
   "exemples de projets cybersécurité"],
  "E-E-A-T proof layer; anonymized client stories with real outcomes only — content "
  "availability TBD-FROM-CLIENT; never invent client names or results.")

# ---------------------------------------------------------------------------
# Assign sequential ids c01..cNN
# ---------------------------------------------------------------------------
for i, c in enumerate(clusters, 1):
    c["id"] = "c%02d" % i

KEY2ID = {c["_key"]: c["id"] for c in clusters}

# ---------------------------------------------------------------------------
# Page mapping (pinned IA)
# ---------------------------------------------------------------------------
_mapping_rows = [
    ("Home", "home", ["branded_company", "branded_r1"],
     "Home owns the branded placeholder heads (TBD-FROM-CLIENT); R1 block scope depends on the "
     "product-positioning decision; sitelinks expected post-index (ESTIMATE)."),
    ("Services", "services hub", ["cyb_company", "compliance_multi"],
     "Hub owns the broad 'cybersecurity services / company' heads (volume high ESTIMATE) and "
     "the compliance umbrella that routes to the framework pages."),
    ("Services", "service page", ["mssp"],
     "Managed security services page; FR 'infogérance sécurité' phrasing featured natively."),
    ("Services", "service page", ["soc"],
     "SOC as a Service page; potential merge with MDR page decided by phase-2 SERP overlap."),
    ("Services", "service page", ["mdr"],
     "MDR page; potential merge with SOC page decided by phase-2 SERP overlap."),
    ("Services", "service page", ["ir"],
     "Incident response page; fast LCP + hotline CTA mandatory for urgent intent."),
    ("Services", "service page", ["pentest"],
     "Flagship commercial page; pricing-transparency decision TBD-FROM-CLIENT; supports the c39 cost guide."),
    ("Services", "service page", ["vuln"],
     "Vulnerability management page; split-vs-merge with pentest pending phase-2 SERP check."),
    ("Services", "service page", ["risk"],
     "Risk assessment page; FR angle: EBIOS Risk Manager (cite ANSSI)."),
    ("Services", "service page", ["audit"],
     "Security audit page; disambiguates to ISO/NIS2/RGPD pages via internal links."),
    ("Services", "service page", ["iso"],
     "ISO 27001 support page (no certification promises — accredited bodies certify)."),
    ("Services", "service page", ["nis2"],
     "NIS2 compliance page; cite EU directive page; verify per-market transposition status in phase 2."),
    ("Services", "service page", ["gdpr"],
     "RGPD/DPO page; FR-native 'DPO externalisé' / 'DPO à temps partagé' offerings featured."),
    ("Services", "service page", ["training"],
     "Awareness training & phishing simulation page."),
    ("Services", "service page", ["cloud"],
     "Cloud security page; vendor-neutral posture angle vs hyperscaler content."),
    ("Services", "service page", ["email"],
     "Email security page; DMARC/SPF/DKIM how-to guide (c35) supports."),
    ("Services", "service page", ["edr"],
     "EDR/XDR managed services page; managed-service angle, not product review."),
    ("Services", "service page", ["vciso"],
     "vCISO / RSSI externalisé page; strong FR-native demand phrasing."),
    ("Services", "service page", ["drbc"],
     "Disaster recovery / business continuity page (PRA/PCA)."),
    ("Services", "service page (geo-modified variants)",
     ["geo_fr", "geo_ma", "geo_be", "geo_ch", "geo_qc"],
     "Geo-modified service pages ONLY if the client confirms the candidate markets; hreflang/"
     "localization plan TBD; never assert company geography."),
    ("Industries", "industry page", ["fin"],
     "Financial services industry page; DORA angle; links to c14/c22."),
    ("Industries", "industry page", ["health"],
     "Healthcare industry page; FR HDS angle; EN regulatory scope TBD-FROM-CLIENT."),
    ("Industries", "industry page", ["ot"],
     "OT/ICS industry page; specialist positioning, low competition ESTIMATE."),
    ("Industries", "industry page", ["retail"],
     "Retail/e-commerce industry page; owns PCI DSS primary to avoid finance overlap."),
    ("Industries", "industry page", ["public"],
     "Public sector industry page; tender-driven demand (ESTIMATE)."),
    ("Industries", "industry page", ["legal_prof"],
     "Legal/professional services industry page; confidentiality positioning."),
    ("Insights", "guide",
     ["what_is", "how_to", "vs", "best", "checklist", "incident_signs", "ransomware",
      "phishing", "comp_guides", "smb_remote", "threats"],
     "All informational families map to guide/whitepaper formats; each guide links to its "
     "primary service page; snippet-first formatting (definition-first paragraphs, tables)."),
    ("Insights", "guide", ["cost"],
     "Cost/pricing guides: ranges only from phase-2 market data — never invented prices; "
     "commercial-investigation funnel to service pages."),
    ("Insights", "glossary term",
     ["g_secops", "g_identity", "g_threats", "g_privacy", "g_grc"],
     "One URL per term; DefinedTerm schema; short-form definitions cross-linked to long-form "
     "guides to avoid duplication; glossary index page aggregates."),
    ("Insights", "case study", ["cases"],
     "Case studies (anonymized if needed) — real outcomes only; availability "
     "TBD-FROM-CLIENT."),
    ("About", "careers page", ["branded_careers", "careers"],
     "Careers page owns branded + talent queries; long-form career guides may move to Insights "
     "after phase-2 SERP check; JobPosting schema for real openings only."),
    ("Tools", "tool page",
     ["tool_password", "tool_breach", "tool_riskcalc", "tool_compliance", "tool_quiz",
      "tool_scan"],
     "Six keyword-backed interactive modules; site plan calls for 8+ — remaining module topics "
     "TBD-FROM-CLIENT demand analysis; privacy-first implementation messaging required."),
    ("Contact", "contact page", ["contact"],
     "Transactional quote/devis queries + emergency intent; hotline visibility required "
     "(channels TBD-FROM-CLIENT)."),
    ("Legal", "legal page", ["legal"],
     "Branded legal navigational; privacy/cookie/terms pages; FR 'mentions légales' convention."),
]

page_mapping = []
for ia, pt, keys, notes in _mapping_rows:
    for k in keys:
        assert k in KEY2ID, k
    page_mapping.append({
        "ia_section": ia,
        "page_type": pt,
        "clusters": [KEY2ID[k] for k in keys],
        "notes": notes,
    })

# ---------------------------------------------------------------------------
# Methodology, expansion plan, SERP notes
# ---------------------------------------------------------------------------

methodology = [
    "Step 1 — Seed (EN+FR): 60 head-term seeds across 9 families (3 branded placeholders "
    "TBD-FROM-CLIENT, 19 core-service families, 6 industries, 5 candidate geo markets, 12 "
    "guide families, 5 glossary families, careers, 6 tool families, contact/legal/case "
    "studies). FR seeds are written as native French queries — never machine translations "
    "of EN heads (e.g. 'RSSI externalisé', 'test d'intrusion prix', 'PRA/PCA', 'HDS', "
    "'sécurité TI' for Quebec).",
    "Step 2 — Expand (phase 2, licensed tools): push the 60 heads and their FR twins through "
    "Google Ads Keyword Planner (banded volumes), Ahrefs/Semrush keyword explorers, Google "
    "autocomplete and related searches, and question-mining tools; see expansion_plan for "
    "the ≈5,000-keyword path.",
    "Step 3 — Cluster (SERP-overlap method): group keywords whose top-10 SERPs share URLs "
    "(Ahrefs/Semrush SERP-overlap clustering) rather than pure lexical similarity; resolve "
    "boundary cases (e.g. pentest vs vulnerability scanning; SOC vs MDR page split) with live "
    "SERP sampling; record intent mix per cluster.",
    "Step 4 — Map (one primary owner): each cluster maps to exactly one primary page in the "
    "pinned IA; supporting pages may link but never co-target the same primary cluster "
    "(cannibalization guardrail); page types follow the pinned IA, including the Services "
    "hub, case studies, contact and legal pages.",
    "Step 5 — EN/FR parity: every EN cluster carries an FR twin with ≥4 native FR keywords; "
    "FR-only clusters (RGPD/DPO, PRA/PCA, HDS, 'sécurité TI') are legitimate additions; "
    "hreflang pairs are maintained per page; FR phrasing validated against FR-market "
    "autocomplete and FR-language SERPs; fr-CA distinct if Quebec is confirmed.",
    "Step 6 — SERP-feature analysis: for each priority cluster, sample the top 10-20 queries "
    "in phase 2 and record features (featured snippet, People Also Ask, AI overviews, local "
    "pack, video, sitelinks); feature mix informs formats (tables for snippets, FAQ blocks "
    "for PAA). Today all SERP observations are ESTIMATE — see serp_notes.",
    "Step 7 — Volume & competition bands: current bands are ESTIMATES from public signals "
    "only (autocomplete presence, depth of competing content, relative Google Trends "
    "interest); precise numbers are forbidden and remain absent until licensed-tool and GSC "
    "data exist in phase 2.",
    "Step 8 — Governance: quarterly re-scoring; branded clusters populated from GSC after "
    "launch; candidate geo markets activated only after client confirmation; all unknowns "
    "tracked as TBD-FROM-CLIENT.",
]

expansion_plan = [
    "1. Licensed-tool seed expansion — run the 60 cluster heads (and FR twins) through Ahrefs "
    "Keyword Explorer + Semrush Keyword Magic Tool; keep every keyword with any recorded "
    "demand; est. yield ≈1,500-2,500 keywords per locale. Effort ESTIMATE: 2-3 analyst-days "
    "per locale.",
    "2. Glossary & guide long-tail generation — definitional long-tails from the planned "
    "≈150-term glossary using the patterns 'what is X', 'X definition', 'X meaning', "
    "'qu'est-ce que X', 'définition X', plus guide H2/H3 questions; est. yield ≈1,200-2,000 "
    "keywords. Effort ESTIMATE: 1-2 analyst-days.",
    "3. SERP mining — Google Suggest autocomplete (EN/FR locales), People Also Ask scraping "
    "via licensed tools, related-search expansion, and forum mining (Reddit, StackExchange "
    "and FR equivalents); est. yield ≈800-1,200 keywords. Effort ESTIMATE: 2-3 analyst-days.",
    "4. Competitor gap analysis — content-gap reports in Ahrefs/Semrush against 10-20 "
    "competitor domains (list TBD-FROM-CLIENT: incumbent agencies, MSSPs, consultancies per "
    "market); est. yield ≈500-1,000 net-new keywords. Effort ESTIMATE: 1-2 analyst-days.",
    "5. GSC after launch — harvest queries with impressions > 0 monthly for 6-12 months "
    "(especially long-tail and PAA-style questions) and feed winners into new guide/glossary "
    "briefs; est. yield ≈500-1,500 keywords. Effort ESTIMATE: 2-4 hours per month.",
    "6. Dedupe, re-cluster, re-map — rerun SERP-overlap clustering on the full set, merge/"
    "split clusters, re-assign primary pages, lock EN/FR parity per page. Effort ESTIMATE: "
    "3-5 analyst-days. Cumulative target ≈5,000 keywords across locales (ESTIMATE).",
]

serp_notes = {
    "verification_status": (
        "Live SERP sampling was not possible from this research sandbox; all SERP-feature "
        "observations are ESTIMATES to be verified in phase 2 with licensed rank trackers "
        "(Ahrefs/Semrush) and post-launch Google Search Console. The two entries marked "
        "'Documented' are grounded in Google's official documentation pages, which are cited "
        "in meta.sources and were reachable at research time."
    ),
    "observed_serp_features": [
        "ESTIMATE — 'what is X' / definition queries (c34, c41, c42, c45, c46-c50): featured "
        "snippets + People Also Ask are typical on these SERPs, and AI overviews increasingly "
        "appear on broad informational queries; format guides with definition-first paragraphs "
        "and tables to compete for snippet positions. Verify in phase 2.",
        "ESTIMATE — cost/pricing queries (c39): People Also Ask + list/comparison content is "
        "typical; users expect ranges and 'it depends' explanations; never publish invented "
        "prices.",
        "ESTIMATE — geo queries (c29-c33): local pack + map results are typical for "
        "'cybersecurity company <city>' style queries; activation requires local presence "
        "signals (NAP consistency, Google Business Profile) — only if the client confirms the "
        "market.",
        "ESTIMATE — branded queries (c01-c03): sitelinks, a knowledge panel once established, "
        "and third-party profiles (LinkedIn, Glassdoor) intermixed; GSC required post-launch "
        "to measure true brand demand (placeholder until then).",
        "ESTIMATE — tool queries (c52-c57): incumbent free tools own the top positions (e.g. "
        "Have I Been Pwned for breach checks — see haveibeenpwned.com in meta.sources); "
        "password-strength queries can surface calculator-style instant answers; plan for "
        "zero-click on a share of tool SERPs.",
        "Documented (not SERP-observed) — FAQ rich results: per Google's documentation, FAQ "
        "rich results are limited to well-known authoritative government and health websites "
        "(see developers.google.com/search/docs/appearance/structured-data/faq in "
        "meta.sources); still use FAQPage markup + on-page FAQs for People-Also-Ask targeting, "
        "but do not expect FAQ rich results for a commercial security site.",
        "Documented (not SERP-observed) — HowTo rich results: availability has been restricted "
        "by Google (see developers.google.com/search/docs/appearance/structured-data/how-to "
        "in meta.sources); treat HowTo markup as optional and re-verify its current status in "
        "phase 2.",
    ],
    "on_page_requirements": {
        "schema_types": [
            "Organization + ContactPoint (site-wide; sameAs only to verified official profiles)",
            "WebSite (+ SearchAction if site search ships)",
            "Service + Offer (service pages; audience/sector qualifiers)",
            "Article/BlogPosting with author Person (Insights guides; author credentials)",
            "DefinedTerm (glossary term pages — schema.org/DefinedTerm)",
            "BreadcrumbList (all indexable pages)",
            "FAQPage (guides carrying genuine FAQs — People-Also-Ask targeting; rich results "
            "limited per Google docs)",
            "JobPosting (careers page — real openings only, TBD-FROM-CLIENT)",
            "WebApplication or SoftwareApplication (tool pages — genuinely interactive "
            "modules only)",
        ],
        "faq_and_formats": (
            "Every service and priority guide page should carry a real FAQ block drawn from "
            "People-Also-Ask style questions with answer-first phrasing; comparison guides "
            "need HTML tables (featured-snippet candidates); incident-urgency pages need a "
            "visible emergency contact above the fold."
        ),
        "eeat_signals": [
            "Named authors with verifiable security credentials/certifications and bios; "
            "'reviewed by' second expert where possible.",
            "Cite primary authorities in content: EU NIS2 page, ISO 27001, GDPR official "
            "text, ANSSI (cyber.gouv.fr), CNIL, ENISA, NIST CSF, MITRE ATT&CK.",
            "Client case studies (anonymized if needed) with real outcomes only — "
            "availability TBD-FROM-CLIENT; never fabricate.",
            "Visible last-updated dates on all guides — freshness is critical for security "
            "topics.",
            "About page detail: real team, certifications, locations — no invented facts about "
            "Harch Security (all company specifics TBD-FROM-CLIENT).",
            "Security is a trust/YMYL-adjacent topic per Google's quality-rater guidance — "
            "avoid fear-mongering claims and unverifiable statistics; every number on the "
            "public site must carry a source or an ESTIMATE label.",
        ],
    },
}

# ---------------------------------------------------------------------------
# Sources + reachability check
# ---------------------------------------------------------------------------

SOURCES = [
    ("https://developers.google.com/search/docs/specialty/international/localized-versions",
     "hreflang guidance for EN/FR URL trees"),
    ("https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data",
     "structured data eligibility overview"),
    ("https://developers.google.com/search/docs/appearance/structured-data/faq",
     "FAQ rich-result eligibility restrictions (government/health sites)"),
    ("https://developers.google.com/search/docs/appearance/structured-data/how-to",
     "HowTo rich-result restrictions"),
    ("https://developers.google.com/search/docs/fundamentals/creating-helpful-content",
     "helpful content / E-E-A-T guidance"),
    ("https://guidelines.raterhub.org/searchqualityevaluatorsguidelines.pdf",
     "Google quality rater guidelines (YMYL/trust)"),
    ("https://support.google.com/webmasters/answer/9213767",
     "Google Search Console performance/queries report (phase-2 harvesting)"),
    ("https://support.google.com/google-ads/answer/2999774",
     "Google Ads Keyword Planner (phase-2 banded volumes)"),
    ("https://trends.google.com/",
     "relative interest signals for band estimation"),
    ("https://answerthepublic.com/",
     "question-mining reference (phase 2)"),
    ("https://ahrefs.com/keyword-explorer",
     "licensed keyword expansion + SERP-overlap clustering (phase 2)"),
    ("https://www.semrush.com/analytics/keywordmagic/",
     "licensed keyword expansion (phase 2)"),
    ("https://schema.org/Service",
     "Service schema"),
    ("https://schema.org/DefinedTerm",
     "glossary term schema"),
    ("https://schema.org/FAQPage",
     "FAQ schema"),
    ("https://schema.org/JobPosting",
     "careers schema"),
    ("https://digital-strategy.ec.europa.eu/en/policies/nis2-directive",
     "official EU NIS2 policy page (content citation + E-E-A-T)"),
    ("https://eur-lex.europa.eu/eli/reg/2016/679/oj",
     "GDPR official text"),
    ("https://www.iso.org/standard/27001",
     "ISO/IEC 27001 standard page"),
    ("https://www.cyber.gouv.fr/",
     "ANSSI — FR cybersecurity agency; EBIOS RM reference"),
    ("https://www.cnil.fr/",
     "CNIL — FR data-protection authority; RGPD vocabulary"),
    ("https://www.enisa.europa.eu/",
     "ENISA threat-landscape citations"),
    ("https://attack.mitre.org/",
     "MITRE ATT&CK — technique glossary citations"),
    ("https://www.nist.gov/cyberframework",
     "NIST Cybersecurity Framework citations"),
    ("https://haveibeenpwned.com/",
     "dominant SERP player for breach-checker tool queries (competitive reference)"),
    ("https://www.cloudflare.com/learning/",
     "reference competitor for glossary 'what is X' SERPs"),
    ("https://cybermalveillance.gouv.fr/",
     "FR government cyber-victim portal (incident-query intent reference)"),
]


def check_url(url):
    """Return HTTP status int if reachable, else None. HEAD then ranged GET."""
    headers = {"User-Agent": "Mozilla/5.0 (compatible; research-url-check/1.0)"}
    try:
        req = urllib.request.Request(url, method="HEAD", headers=headers)
        with urllib.request.urlopen(req, timeout=CHECK_TIMEOUT) as r:
            return r.status
    except Exception:
        pass
    try:
        req = urllib.request.Request(url, headers={**headers, "Range": "bytes=0-0"})
        with urllib.request.urlopen(req, timeout=CHECK_TIMEOUT) as r:
            return r.status
    except Exception:
        return None


def build_sources():
    out = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        results = dict(zip([u for u, _ in SOURCES],
                           ex.map(check_url, [u for u, _ in SOURCES])))
    for url, purpose in SOURCES:
        status = results.get(url)
        if status:
            suffix = " [reachability checked %s: HTTP %s]" % (TODAY, status)
        else:
            suffix = " [not verifiable from research sandbox]"
        out.append("%s — %s%s" % (url, purpose, suffix))
    return out


# ---------------------------------------------------------------------------
# Assemble document
# ---------------------------------------------------------------------------
meta = {
    "task_id": "06",
    "researched_at": TODAY,
    "sources": build_sources(),
    "method": (
        "Seed→expand→cluster→map pipeline with EN/FR parity. This file delivers the "
        "clustering taxonomy (60 clusters) and a representative seed keyword set; the full "
        "≈5,000-keyword expansion happens in phase 2 with licensed tools (Google Search "
        "Console, Google Ads Keyword Planner, Ahrefs, Semrush) per expansion_plan. Volumes "
        "and competition are ESTIMATE bands from public signals only; SERP-feature "
        "observations are ESTIMATES pending phase-2 verification."
    ),
    "estimate_disclaimer": (
        "ESTIMATE DISCLAIMER: all volume and competition values in this file are ESTIMATED "
        "BANDS derived from public signals only — no precise search-volume or "
        "keyword-difficulty numbers are asserted anywhere. Branded terms are placeholders "
        "(TBD-FROM-CLIENT until GSC data exists). Geo clusters are candidate markets "
        "requiring client confirmation. SERP-feature observations marked ESTIMATE pending "
        "phase-2 verification. Effort/yield figures in expansion_plan are ESTIMATES."
    ),
}

clusters_out = []
for c in clusters:
    clusters_out.append({
        "id": c["id"],
        "name_en": c["name_en"],
        "name_fr": c["name_fr"],
        "intent": c["intent"],
        "target_page_type": c["target_page_type"],
        "ia_section": c["ia_section"],
        "priority": c["priority"],
        "est_volume_band": c["est_volume_band"],
        "competition_band": c["competition_band"],
        "keywords_en": c["keywords_en"],
        "keywords_fr": c["keywords_fr"],
        "notes": c["notes"],
    })

doc = {
    "meta": meta,
    "methodology": methodology,
    "clusters": clusters_out,
    "page_mapping": page_mapping,
    "expansion_plan": expansion_plan,
    "serp_notes": serp_notes,
}

# ---------------------------------------------------------------------------
# Validations
# ---------------------------------------------------------------------------
assert 55 <= len(clusters) <= 70, "cluster count out of range: %d" % len(clusters)
ids = [c["id"] for c in clusters_out]
assert ids == ["c%02d" % i for i in range(1, len(clusters) + 1)], "ids not sequential c01..cNN"
total_en = sum(len(c["keywords_en"]) for c in clusters_out)
total_fr = sum(len(c["keywords_fr"]) for c in clusters_out)
assert total_en + total_fr >= 500, "representative keywords below 500"
for c in clusters_out:
    assert 6 <= len(c["keywords_en"]) <= 12, (c["id"], "EN range")
    assert 4 <= len(c["keywords_fr"]) <= 8, (c["id"], "FR range")
    assert c["ia_section"] in IA_SECTIONS
    assert c["intent"] in INTENTS
    assert c["est_volume_band"] in BANDS and c["competition_band"] in BANDS
mapped = [cid for row in page_mapping for cid in row["clusters"]]
assert set(mapped) == set(ids), "page_mapping does not cover all clusters"
assert len(mapped) == len(set(mapped)), "a cluster is double-mapped as primary"
for row in page_mapping:
    assert row["ia_section"] in IA_SECTIONS

os.makedirs(OUT_DIR, exist_ok=True)
with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)

# Round-trip parse check
with open(OUT_PATH, encoding="utf-8") as f:
    reloaded = json.load(f)
assert list(reloaded.keys()) == ["meta", "methodology", "clusters", "page_mapping",
                                 "expansion_plan", "serp_notes"]

# ---------------------------------------------------------------------------
# Stats
# ---------------------------------------------------------------------------
family_counts = {}
for c in clusters:
    family_counts[c["_family"]] = family_counts.get(c["_family"], 0) + 1

print("WROTE %s" % OUT_PATH)
print("json_valid: true (round-trip parsed)")
print("file_size_bytes: %d" % os.path.getsize(OUT_PATH))
print("clusters: %d" % len(clusters_out))
print("keywords_en: %d" % total_en)
print("keywords_fr: %d" % total_fr)
print("keywords_total: %d" % (total_en + total_fr))
print("page_mapping_rows: %d" % len(page_mapping))
print("family_counts: %s" % json.dumps(family_counts, ensure_ascii=False))
print("intent_counts: %s" % json.dumps(
    {i: sum(1 for c in clusters_out if c["intent"] == i) for i in sorted(INTENTS)},
    ensure_ascii=False))
verified = sum(1 for s in meta["sources"] if "HTTP " in s.split("[")[-1])
print("sources_total: %d | sources_reachable: %d" % (len(meta["sources"]), verified))
print("VALIDATION: OK")
