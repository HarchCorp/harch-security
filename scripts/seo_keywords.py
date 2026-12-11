#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Harch Security — SEO keyword universe generator.

Programmatically builds a bilingual (EN/FR) keyword universe of ~5,000 rows
at /home/z/my-project/data/seo/keywords.csv from editorially curated seed
lists (entities, modifiers, sector qualifiers, geographies, comparison sets,
brand terms) combined combinatorially.

HONESTY RULES BAKED INTO THIS SCRIPT (no exceptions):
- NO fabricated search-volume numbers. We have no live keyword-tool data.
  Priority (P0..P3) is a transparent heuristic score computed from the
  editorial importance of the entity, the query pattern, the query intent
  and the geography tier. Live Search Console data will refine it later.
- Keywords that imply offerings Harch Security does NOT have today
  (public training, published pricing, local offices) are kept in the
  universe (they are real queries) but flagged in `notes` so that any page
  targeting them stays informational and honest.
- Geo rows carry a honesty note: market pages must reflect the real
  operational footprint (HQ Morocco) — never fabricated local presence.
- Priorities are a research artefact, not a ranking guarantee.

Selection policy: the full combinatorial pool is generated first (large),
deduplicated, then a balanced per-language portfolio is selected by
(priority tier, entity importance, keyword) with explicit caps per tier so
the long tail (P2/P3) remains represented. Quality over raw count.
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path

# ---------------------------------------------------------------------------
# Output configuration
# ---------------------------------------------------------------------------
BASE_DIR = Path("/home/z/my-project")
OUT_PATH = BASE_DIR / "data" / "seo" / "keywords.csv"

TARGET_TOTAL = 5000                     # ~5,000 rows (acceptable 4,500–5,500)
PER_LANG = {"en": TARGET_TOTAL // 2, "fr": TARGET_TOTAL - TARGET_TOTAL // 2}
# Per-language selection caps (P3 fills the remainder) — keeps a sane
# portfolio shape instead of letting head terms crowd out the long tail.
SELECTION_CAPS = {"P0": 350, "P1": 700, "P2": 1150}
P_RANK = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}

# ---------------------------------------------------------------------------
# SEED LISTS — editorially curated, bilingual EN/FR
# ---------------------------------------------------------------------------
# Entity tuple: (en, fr, cluster, audience, importance 1-5, service_like)
# "service_like" = the term naturally denotes a service offer (drives
# commercial intent for bare/geo forms).
ENTITIES = [
    ("cybersecurity", "cybersécurité", "Cybersecurity Fundamentals", "general", 5, False),
    ("cyber security", "sécurité informatique", "Cybersecurity Fundamentals", "general", 4, False),
    ("penetration testing", "test d'intrusion", "Penetration Testing", "ciso", 5, True),
    ("ethical hacking", "piratage éthique", "Penetration Testing", "developer", 4, True),
    ("vulnerability assessment", "évaluation des vulnérabilités", "Vulnerability Management", "ciso", 5, True),
    ("vulnerability management", "gestion des vulnérabilités", "Vulnerability Management", "ciso", 5, False),
    ("vulnerability scanning", "scan de vulnérabilités", "Vulnerability Management", "ciso", 4, True),
    ("attack surface management", "gestion de la surface d'attaque", "Vulnerability Management", "ciso", 4, False),
    ("security assessment", "évaluation de sécurité", "Security Assessment & Audit", "executive", 4, True),
    ("security audit", "audit de sécurité", "Security Assessment & Audit", "it-director", 5, True),
    ("security consulting", "conseil en cybersécurité", "Security Assessment & Audit", "executive", 4, True),
    ("application security", "sécurité des applications", "Application Security", "developer", 5, False),
    ("web application security", "sécurité des applications web", "Application Security", "developer", 4, False),
    ("API security", "sécurité des API", "API Security", "developer", 5, False),
    ("infrastructure security", "sécurité de l'infrastructure", "Cloud & Infrastructure Security", "it-director", 4, False),
    ("cloud security", "sécurité cloud", "Cloud & Infrastructure Security", "it-director", 5, False),
    ("network security", "sécurité des réseaux", "Network Security", "it-director", 4, False),
    ("container security", "sécurité des conteneurs", "Container & Supply Chain Security", "developer", 3, False),
    ("supply chain security", "sécurité de la chaîne d'approvisionnement", "Container & Supply Chain Security", "ciso", 3, False),
    ("red team", "équipe rouge", "Red, Purple & Blue Team", "ciso", 4, True),
    ("purple team", "équipe violette", "Red, Purple & Blue Team", "ciso", 3, True),
    ("blue team", "équipe bleue", "Red, Purple & Blue Team", "ciso", 3, False),
    ("SOC", "SOC", "Security Operations & SOC", "ciso", 4, False),
    ("security operations", "opérations de sécurité", "Security Operations & SOC", "ciso", 4, False),
    ("detection engineering", "ingénierie de détection", "Security Operations & SOC", "ciso", 2, False),
    ("threat hunting", "chasse aux menaces", "Security Operations & SOC", "ciso", 2, True),
    ("incident response", "réponse aux incidents", "Incident Response", "ciso", 5, True),
    ("ransomware protection", "protection contre les rançongiciels", "Incident Response", "executive", 4, False),
    ("threat modeling", "modélisation des menaces", "Threat Modeling & Risk", "developer", 4, True),
    ("risk assessment", "évaluation des risques", "Threat Modeling & Risk", "executive", 5, True),
    ("security risk management", "gestion des risques de sécurité", "Threat Modeling & Risk", "executive", 4, False),
    ("threat intelligence", "renseignement sur les menaces", "Threat Intelligence", "ciso", 3, False),
    ("compliance", "conformité", "Compliance & Frameworks", "executive", 4, False),
    ("ISO 27001", "ISO 27001", "Compliance & Frameworks", "executive", 5, False),
    ("SOC 2 compliance", "conformité SOC 2", "Compliance & Frameworks", "executive", 3, False),
    ("GDPR compliance", "conformité RGPD", "Compliance & Frameworks", "executive", 4, False),
    ("NIS2 compliance", "conformité NIS2", "Compliance & Frameworks", "executive", 3, False),
    ("PCI DSS compliance", "conformité PCI DSS", "Compliance & Frameworks", "executive", 3, False),
    ("security framework", "référentiel de sécurité", "Compliance & Frameworks", "executive", 3, False),
    ("security controls", "contrôles de sécurité", "Compliance & Frameworks", "it-director", 3, False),
    ("secure SDLC", "cycle de développement sécurisé", "Secure Development", "developer", 4, False),
    ("DevSecOps", "DevSecOps", "Secure Development", "developer", 4, False),
    ("code review", "revue de code", "Secure Development", "developer", 3, True),
    ("security engineering", "ingénierie de la sécurité", "Secure Development", "developer", 3, False),
    ("firmware security", "sécurité du firmware", "OT / ICS / SCADA Security", "researcher", 2, False),
    ("OT security", "sécurité OT", "OT / ICS / SCADA Security", "it-director", 3, False),
    ("SCADA security", "sécurité SCADA", "OT / ICS / SCADA Security", "researcher", 2, False),
    ("AI security", "sécurité de l'IA", "AI & LLM Security", "ciso", 5, False),
    ("LLM security", "sécurité des LLM", "AI & LLM Security", "researcher", 4, False),
    ("machine learning security", "sécurité du machine learning", "AI & LLM Security", "researcher", 3, False),
    ("adversarial testing", "tests adversariaux", "AI & LLM Security", "researcher", 3, True),
    ("agentic AI security", "sécurité des agents IA", "AI & LLM Security", "researcher", 3, False),
    ("AI risk management", "gestion des risques de l'IA", "AI & LLM Security", "executive", 3, False),
    ("security automation", "automatisation de la sécurité", "Security Automation", "ciso", 4, False),
    ("continuous security", "sécurité continue", "Security Automation", "developer", 3, False),
    ("security orchestration", "orchestration de la sécurité", "Security Automation", "ciso", 3, False),
    ("zero trust", "zero trust", "Identity & Zero Trust", "it-director", 4, False),
    ("privileged access", "accès privilégié", "Identity & Zero Trust", "it-director", 3, False),
    ("identity security", "sécurité des identités", "Identity & Zero Trust", "it-director", 3, False),
    ("data protection", "protection des données", "Data Protection & Privacy", "executive", 4, False),
    ("privacy engineering", "ingénierie de la vie privée", "Data Protection & Privacy", "developer", 2, False),
    ("security governance", "gouvernance de la sécurité", "Security Governance & Metrics", "executive", 3, False),
    ("security metrics", "métriques de sécurité", "Security Governance & Metrics", "ciso", 2, False),
    ("security program", "programme de sécurité", "Security Governance & Metrics", "executive", 3, False),
    ("security posture", "posture de sécurité", "Security Posture & Maturity", "ciso", 4, False),
    ("security maturity", "maturité de la cybersécurité", "Security Posture & Maturity", "executive", 3, False),
    ("security testing", "tests de sécurité", "Security Testing & Validation", "ciso", 4, True),
    ("security validation", "validation de la sécurité", "Security Testing & Validation", "ciso", 2, False),
    ("security report", "rapport de sécurité", "Reporting & Evidence", "ciso", 2, False),
    ("security evidence", "preuves de sécurité", "Reporting & Evidence", "ciso", 2, False),
    ("managed security services", "services de sécurité gérés", "Managed Security Services", "it-director", 4, False),
    ("security awareness", "sensibilisation à la sécurité", "Security Awareness", "general", 3, False),
]

# ---------------------------------------------------------------------------
# Modifiers. EN: template with {e}. FR: templates use {e} plus {de}/{en}
# placeholders that receive French elision/agreement handling below.
# kinds: svc | price | tool | edu | asset | info | qual | nav
# ---------------------------------------------------------------------------
EN_MODS = [
    ("services", "{e} services", "svc"),
    ("company", "{e} company", "svc"),
    ("firm", "{e} firm", "svc"),
    ("agency", "{e} agency", "svc"),
    ("provider", "{e} provider", "svc"),
    ("consultant", "{e} consultant", "svc"),
    ("consulting", "{e} consulting", "svc"),
    ("expert", "{e} expert", "svc"),
    ("specialist", "{e} specialist", "svc"),
    ("team", "{e} team", "svc"),
    ("solutions", "{e} solutions", "svc"),
    ("platform", "{e} platform", "tool"),
    ("tool", "{e} tool", "tool"),
    ("tools", "{e} tools", "tool"),
    ("training", "{e} training", "edu"),
    ("certification", "{e} certification", "edu"),
    ("course", "{e} course", "edu"),
    ("checklist", "{e} checklist", "asset"),
    ("assessment template", "{e} assessment template", "asset"),
    ("methodology", "{e} methodology", "qual"),
    ("process", "{e} process", "qual"),
    ("framework", "{e} framework", "qual"),
    ("approach", "{e} approach", "qual"),
    ("strategy", "{e} strategy", "qual"),
    ("policy", "{e} policy", "qual"),
    ("maturity model", "{e} maturity model", "qual"),
    ("program", "{e} program", "qual"),
    ("cost", "{e} cost", "price"),
    ("costs", "{e} costs", "price"),
    ("pricing", "{e} pricing", "price"),
    ("benefits", "{e} benefits", "info"),
    ("best practices", "{e} best practices", "info"),
    ("guide", "{e} guide", "info"),
    ("tutorial", "{e} tutorial", "info"),
    ("examples", "{e} examples", "info"),
    ("definition", "{e} definition", "info"),
    ("risks", "{e} risks", "info"),
    ("standards", "{e} standards", "info"),
    ("requirements", "{e} requirements", "info"),
    ("for beginners", "{e} for beginners", "info"),
    ("explained", "{e} explained", "info"),
    ("near me", "{e} near me", "nav"),
]

FR_ACRONYMS = {"ISO 27001", "SOC", "DevSecOps", "zero trust"}  # juxtaposition, no preposition
FR_VOWELS = "aàâeéèêiîoôuû"


def _fr_prep(entity: str, prep: str) -> str:
    """French preposition handling: elision for vowels, juxtaposition for acronyms."""
    if entity in FR_ACRONYMS:
        return ""
    if prep == "de" and entity[0].lower() in FR_VOWELS:
        return "d'"
    if prep == "de":
        return "de "
    return "en "


FR_MODS = [
    ("services", "services {de}{e}", "svc"),
    ("entreprise", "entreprise {de}{e}", "svc"),
    ("société", "société {de}{e}", "svc"),
    ("cabinet", "cabinet {de}{e}", "svc"),
    ("agence", "agence {de}{e}", "svc"),
    ("prestataire", "prestataire {de}{e}", "svc"),
    ("fournisseur", "fournisseur {de}{e}", "svc"),
    ("consultant", "consultant {en}{e}", "svc"),
    ("conseil", "conseil {en}{e}", "svc"),
    ("expert", "expert {en}{e}", "svc"),
    ("spécialiste", "spécialiste {en}{e}", "svc"),
    ("équipe", "équipe {de}{e}", "svc"),
    ("solutions", "solutions {de}{e}", "svc"),
    ("plateforme", "plateforme {de}{e}", "tool"),
    ("outil", "outil {de}{e}", "tool"),
    ("outils", "outils {de}{e}", "tool"),
    ("formation", "formation {en}{e}", "edu"),
    ("certification", "certification {e}", "edu"),
    ("cours", "cours {de}{e}", "edu"),
    ("checklist", "checklist {e}", "asset"),
    ("modèle d'évaluation", "modèle d'évaluation {e}", "asset"),
    ("méthodologie", "méthodologie {de}{e}", "qual"),
    ("processus", "processus {de}{e}", "qual"),
    ("cadre", "cadre {de}{e}", "qual"),
    ("approche", "approche {e}", "qual"),
    ("stratégie", "stratégie {e}", "qual"),
    ("politique", "politique {e}", "qual"),
    ("programme", "programme {de}{e}", "qual"),
    ("modèle de maturité", "modèle de maturité {e}", "qual"),
    ("coût", "coût {e}", "price"),
    ("prix", "prix {e}", "price"),
    ("tarifs", "tarifs {e}", "price"),
    ("avantages", "avantages {e}", "info"),
    ("meilleures pratiques", "meilleures pratiques {e}", "info"),
    ("guide", "guide {e}", "info"),
    ("tutoriel", "tutoriel {e}", "info"),
    ("exemples", "exemples {e}", "info"),
    ("définition", "définition {e}", "info"),
    ("risques", "risques {e}", "info"),
    ("normes", "normes {e}", "info"),
    ("exigences", "exigences {e}", "info"),
    ("pour débutants", "{e} pour débutants", "info"),
    ("expliqué", "{e} expliqué", "info"),
    ("près de chez moi", "{e} près de chez moi", "nav"),
]

MODS = {"en": EN_MODS, "fr": FR_MODS}

# Sector qualifiers (suffixes appended to the bare entity)
EN_SECTORS = [
    "for banks", "for financial services", "for developers", "for SaaS",
    "for insurance", "for healthcare", "for hospitals", "for telecom",
    "for industrial", "for manufacturing", "for startups", "for enterprises",
    "for SMB", "for government", "for public sector", "for energy",
    "for retail", "for logistics", "for fintech", "for e-commerce",
]
FR_SECTORS = [
    "pour les banques", "pour les services financiers", "pour les développeurs",
    "pour les éditeurs SaaS", "pour l'assurance", "pour le secteur de la santé",
    "pour les hôpitaux", "pour les télécoms", "pour l'industrie",
    "pour le manufacturier", "pour les startups", "pour les grandes entreprises",
    "pour les PME", "pour le gouvernement", "pour le secteur public",
    "pour l'énergie", "pour le commerce de détail", "pour la logistique",
    "pour la fintech", "pour l'e-commerce",
]
SECTORS = {"en": EN_SECTORS, "fr": FR_SECTORS}
DEV_SECTORS = {"for developers", "pour les développeurs"}

# Geographies (display name, tier). Tier A = core markets (real footprint /
# first expansion). B = expansion horizon. C = long tail.
EN_GEOS = [
    ("Morocco", "A"), ("Casablanca", "A"), ("Rabat", "A"), ("France", "A"),
    ("Maghreb", "B"), ("North Africa", "B"), ("West Africa", "B"), ("Africa", "B"),
    ("Tunisia", "B"), ("Algeria", "B"), ("Egypt", "B"), ("UAE", "B"),
    ("Saudi Arabia", "B"), ("Belgium", "B"), ("Switzerland", "B"),
    ("Luxembourg", "B"), ("Canada", "B"), ("Quebec", "B"), ("Europe", "B"),
    ("Tangier", "C"), ("Marrakech", "C"), ("Agadir", "C"),
    ("worldwide", "C"), ("global", "C"),
]
FR_GEOS = [
    ("Maroc", "A"), ("Casablanca", "A"), ("Rabat", "A"), ("France", "A"),
    ("Maghreb", "B"), ("Afrique du Nord", "B"), ("Afrique de l'Ouest", "B"),
    ("Afrique", "B"), ("Tunisie", "B"), ("Algérie", "B"), ("Égypte", "B"),
    ("Émirats arabes unis", "B"), ("Arabie saoudite", "B"), ("Belgique", "B"),
    ("Suisse", "B"), ("Luxembourg", "B"), ("Canada", "B"), ("Québec", "B"),
    ("Europe", "B"), ("Tanger", "C"), ("Marrakech", "C"), ("Agadir", "C"),
]
GEOS = {"en": EN_GEOS, "fr": FR_GEOS}

# Curated "how to" queries (the "how to" modifier done grammatically).
# (entity_en, howto_en, entity_fr, howto_fr, cluster, audience, importance)
HOWTO_SET = [
    ("penetration testing", "how to do a penetration test",
     "test d'intrusion", "comment réaliser un test d'intrusion",
     "Penetration Testing", "ciso", 5),
    ("vulnerability assessment", "how to perform a vulnerability assessment",
     "évaluation des vulnérabilités", "comment réaliser une évaluation des vulnérabilités",
     "Vulnerability Management", "ciso", 5),
    ("vulnerability management", "how to build a vulnerability management program",
     "gestion des vulnérabilités", "comment bâtir un programme de gestion des vulnérabilités",
     "Vulnerability Management", "ciso", 5),
    ("risk assessment", "how to conduct a risk assessment",
     "évaluation des risques", "comment mener une évaluation des risques",
     "Threat Modeling & Risk", "executive", 5),
    ("security audit", "how to prepare for a security audit",
     "audit de sécurité", "comment préparer un audit de sécurité",
     "Security Assessment & Audit", "it-director", 5),
    ("incident response", "how to prepare an incident response plan",
     "réponse aux incidents", "comment préparer un plan de réponse aux incidents",
     "Incident Response", "ciso", 5),
    ("API security", "how to secure APIs",
     "sécurité des API", "comment sécuriser les API",
     "API Security", "developer", 5),
    ("cloud security", "how to secure cloud infrastructure",
     "sécurité cloud", "comment sécuriser le cloud",
     "Cloud & Infrastructure Security", "developer", 5),
    ("application security", "how to build an application security program",
     "sécurité des applications", "comment construire un programme de sécurité des applications",
     "Application Security", "developer", 5),
    ("threat modeling", "how to do threat modeling",
     "modélisation des menaces", "comment faire de la modélisation des menaces",
     "Threat Modeling & Risk", "developer", 4),
    ("red team", "how to run a red team exercise",
     "équipe rouge", "comment organiser un exercice de red team",
     "Red, Purple & Blue Team", "ciso", 4),
    ("purple team", "how to run a purple team exercise",
     "équipe violette", "comment organiser un exercice de purple team",
     "Red, Purple & Blue Team", "ciso", 3),
    ("security assessment", "how to plan a security assessment",
     "évaluation de sécurité", "comment planifier une évaluation de sécurité",
     "Security Assessment & Audit", "executive", 4),
    ("code review", "how to do a security code review",
     "revue de code", "comment réaliser une revue de code",
     "Secure Development", "developer", 3),
    ("secure SDLC", "how to build a secure SDLC",
     "cycle de développement sécurisé", "comment construire un cycle de développement sécurisé",
     "Secure Development", "developer", 4),
    ("DevSecOps", "how to implement DevSecOps",
     "DevSecOps", "comment implémenter le DevSecOps",
     "Secure Development", "developer", 4),
    ("container security", "how to secure containers",
     "sécurité des conteneurs", "comment sécuriser les conteneurs",
     "Container & Supply Chain Security", "developer", 3),
    ("supply chain security", "how to secure the software supply chain",
     "sécurité de la chaîne d'approvisionnement", "comment sécuriser la chaîne d'approvisionnement logicielle",
     "Container & Supply Chain Security", "ciso", 3),
    ("network security", "how to secure a network",
     "sécurité des réseaux", "comment sécuriser un réseau",
     "Network Security", "it-director", 4),
    ("zero trust", "how to implement zero trust",
     "zero trust", "comment implémenter le zero trust",
     "Identity & Zero Trust", "it-director", 4),
    ("privileged access", "how to manage privileged access",
     "accès privilégié", "comment gérer les accès privilégiés",
     "Identity & Zero Trust", "it-director", 3),
    ("OT security", "how to secure OT environments",
     "sécurité OT", "comment sécuriser les environnements OT",
     "OT / ICS / SCADA Security", "it-director", 3),
    ("ISO 27001", "how to get ISO 27001 certified",
     "ISO 27001", "comment obtenir la certification ISO 27001",
     "Compliance & Frameworks", "executive", 4),
    ("GDPR compliance", "how to become GDPR compliant",
     "conformité RGPD", "comment être conforme au RGPD",
     "Compliance & Frameworks", "executive", 4),
    ("SOC 2 compliance", "how to get SOC 2 certified",
     "conformité SOC 2", "comment obtenir la certification SOC 2",
     "Compliance & Frameworks", "executive", 3),
    ("security awareness", "how to run a security awareness program",
     "sensibilisation à la sécurité", "comment lancer un programme de sensibilisation à la sécurité",
     "Security Awareness", "general", 3),
    ("AI security", "how to secure AI systems",
     "sécurité de l'IA", "comment sécuriser les systèmes d'IA",
     "AI & LLM Security", "ciso", 5),
    ("LLM security", "how to secure LLM applications",
     "sécurité des LLM", "comment sécuriser les applications LLM",
     "AI & LLM Security", "researcher", 4),
    ("data protection", "how to protect sensitive data",
     "protection des données", "comment protéger les données sensibles",
     "Data Protection & Privacy", "executive", 4),
]

# Curated comparison queries ("vs" modifier done properly).
# (en, fr, cluster, audience)
COMPARISONS = [
    ("penetration testing vs vulnerability assessment", "test d'intrusion vs évaluation des vulnérabilités", "Penetration Testing", "ciso"),
    ("penetration testing vs red team", "test d'intrusion vs red team", "Penetration Testing", "ciso"),
    ("penetration testing vs bug bounty", "test d'intrusion vs bug bounty", "Penetration Testing", "ciso"),
    ("vulnerability scanning vs penetration testing", "scan de vulnérabilités vs test d'intrusion", "Vulnerability Management", "ciso"),
    ("vulnerability assessment vs vulnerability management", "évaluation des vulnérabilités vs gestion des vulnérabilités", "Vulnerability Management", "ciso"),
    ("red team vs blue team", "red team vs blue team", "Red, Purple & Blue Team", "ciso"),
    ("red team vs purple team", "red team vs purple team", "Red, Purple & Blue Team", "ciso"),
    ("purple team vs blue team", "purple team vs blue team", "Red, Purple & Blue Team", "ciso"),
    ("cybersecurity vs information security", "cybersécurité vs sécurité informatique", "Cybersecurity Fundamentals", "general"),
    ("ISO 27001 vs SOC 2", "ISO 27001 vs SOC 2", "Compliance & Frameworks", "executive"),
    ("threat modeling vs risk assessment", "modélisation des menaces vs évaluation des risques", "Threat Modeling & Risk", "developer"),
    ("risk assessment vs security audit", "évaluation des risques vs audit de sécurité", "Security Assessment & Audit", "executive"),
    ("zero trust vs VPN", "zero trust vs VPN", "Identity & Zero Trust", "it-director"),
]

# Curated AI-native differentiator keywords (Harch's real, current direction —
# the platform exists internally as R1, development stage; notes enforce honesty).
# (en, fr, cluster, audience, priority, intent, family)
CURATED_AI = [
    ("AI penetration testing", "test d'intrusion IA", "Penetration Testing", "ciso", "P0", "commercial"),
    ("AI security platform", "plateforme de cybersécurité IA", "AI & LLM Security", "ciso", "P0", "commercial"),
    ("AI vulnerability management", "gestion des vulnérabilités par IA", "Vulnerability Management", "ciso", "P0", "commercial"),
    ("AI-assisted penetration testing", "test d'intrusion assisté par IA", "Penetration Testing", "ciso", "P1", "commercial"),
    ("automated penetration testing", "test d'intrusion automatisé", "Penetration Testing", "ciso", "P1", "commercial"),
    ("continuous penetration testing", "test d'intrusion continu", "Penetration Testing", "ciso", "P1", "commercial"),
    ("AI red teaming", "red teaming IA", "Red, Purple & Blue Team", "ciso", "P1", "commercial"),
    ("AI threat modeling", "modélisation des menaces par IA", "Threat Modeling & Risk", "developer", "P1", "commercial"),
    ("AI incident response", "réponse aux incidents assistée par IA", "Incident Response", "ciso", "P1", "commercial"),
    ("autonomous security agents", "agents de sécurité autonomes", "AI & LLM Security", "researcher", "P1", "commercial"),
    ("agentic AI security platform", "plateforme de sécurité pour IA agentique", "AI & LLM Security", "researcher", "P1", "commercial"),
    ("LLM security testing", "tests de sécurité des LLM", "AI & LLM Security", "researcher", "P1", "commercial"),
    ("AI security posture management", "gestion de la posture de sécurité IA", "AI & LLM Security", "ciso", "P1", "commercial"),
    ("AI SOC automation", "automatisation du SOC par IA", "Security Operations & SOC", "ciso", "P1", "commercial"),
    ("security automation platform", "plateforme d'automatisation de la sécurité", "Security Automation", "ciso", "P1", "commercial"),
    ("AI compliance automation", "automatisation de la conformité par IA", "Compliance & Frameworks", "executive", "P2", "commercial"),
    ("AI-assisted code review", "revue de code assistée par IA", "Secure Development", "developer", "P2", "commercial"),
    ("evidence-based security reporting", "rapport de sécurité fondé sur des preuves", "Reporting & Evidence", "ciso", "P2", "commercial"),
    ("verifiable security evidence", "preuves de sécurité vérifiables", "Reporting & Evidence", "ciso", "P2", "commercial"),
    ("human validation of AI output", "validation humaine des résultats d'IA", "Reporting & Evidence", "ciso", "P2", "informational"),
    ("multi-agent security platform", "plateforme de sécurité multi-agents", "Security Automation", "ciso", "P2", "commercial"),
    ("cybersecurity AI workforce", "main-d'œuvre IA en cybersécurité", "Security Automation", "researcher", "P2", "informational"),
]

# Brand / navigational terms (real; no invented brand extensions).
# (en, fr, priority, note)
BRAND = [
    ("harch security", "harch sécurité", "P0"),
    ("harch", "harch", "P0"),
    ("harchcorp", "harchcorp", "P0"),
    ("harch security platform", "harch security plateforme", "P1"),
    ("harch security morocco", "harch security maroc", "P1"),
    ("harch security login", "harch security connexion", "P1"),
    ("harch security r1", "harch security r1", "P1"),
    ("harch security model gateway", "harch security model gateway", "P1"),
]

PLATFORM_CLUSTERS = {"AI & LLM Security", "Security Automation", "Reporting & Evidence", "Security Posture & Maturity"}

# ---------------------------------------------------------------------------
# Heuristic functions — explicit and documented on purpose.
# ---------------------------------------------------------------------------


def base_priority(pattern, imp, mod_kind=None, geo_tier=None, money=False):
    """Heuristic priority. P0 = must-win money/nav terms; P1 = primary
    supporting; P2 = long-tail content; P3 = coverage only. Inputs: entity
    editorial importance (imp), query pattern, modifier kind, geography tier,
    and whether the modifier is a 'money' (service-demand) term."""
    if pattern == "brand":
        return 0 if imp >= 5 else 1
    if pattern == "curated":
        return None  # curated rows carry explicit priorities
    if pattern == "comparison":
        return 1  # curated high-value informational comparisons
    if pattern == "howto":
        return 1 if imp >= 4 else 2
    if pattern == "entity":
        return 1 if imp >= 5 else (2 if imp >= 3 else 3)
    if pattern == "whatis":
        return 1 if imp >= 4 else 2
    if pattern == "em":
        if mod_kind == "svc":
            return 1 if imp >= 4 else (2 if imp >= 3 else 3)
        if mod_kind == "tool":
            return 1 if imp >= 4 else 2
        if mod_kind == "price":
            return 2
        if mod_kind == "nav":
            return 3
        return 2 if imp >= 3 else 3  # info / qual / edu / asset
    if pattern == "esec":
        return 1 if imp >= 4 else (2 if imp == 3 else 3)
    if pattern == "egeo":
        if geo_tier == "A":
            return 0 if imp == 5 else (1 if imp == 4 else 2)
        if geo_tier == "B":
            return 1 if imp >= 4 else (2 if imp == 3 else 3)
        return 2 if imp >= 4 else 3  # tier C
    if pattern == "emgeo":
        if geo_tier == "A":
            if money and imp == 5:
                return 0
            return 1 if imp >= 4 else 2
        return 2 if imp >= 4 else 3
    return 3


def intent_of(pattern, mod_kind, svc_like, imp=None):
    """Search intent heuristic: prefix/guide/comparison terms → informational;
    service/provider/price/tool/near-me → commercial; training/cert/course/
    template → transactional; brand → navigational; bare service-like
    entities, geo-qualified and sector-qualified queries on top-importance
    entities (imp≥5, e.g. "AI security Morocco") → commercial (buyer
    research); other bare/geo/sector concept queries → informational."""
    if pattern == "brand":
        return "navigational"
    if mod_kind in ("svc", "price", "tool", "nav"):
        return "commercial"
    if mod_kind in ("edu", "asset"):
        return "transactional"
    if mod_kind in ("info", "qual"):
        return "informational"
    if pattern in ("whatis", "comparison", "howto"):
        return "informational"
    if pattern == "emgeo":
        return "commercial"
    if pattern in ("entity", "egeo", "esec") and svc_like:
        return "commercial"
    if pattern in ("egeo", "esec") and imp is not None and imp >= 5:
        return "commercial"
    return "informational"


def audience_of(base_aud, mod_kind, mod_name):
    """Audience heuristic: pricing/benefit/maturity/strategy terms speak to
    executives; training/certification to general learners; local 'near me'
    to a general buyer; otherwise the entity's base audience."""
    if mod_kind == "price":
        return "executive"
    if mod_kind == "qual" and mod_name in ("strategy", "policy", "program", "stratégie", "politique", "programme", "maturity model", "modèle de maturité"):
        return "executive"
    if mod_kind == "info" and mod_name in ("benefits", "avantages"):
        return "executive"
    if mod_kind in ("edu", "nav"):
        return "general"
    return base_aud


def page_family(pattern, mod_kind, cluster, intent, sector, geo):
    """Candidate page family heuristic mapped to the site's real families."""
    if pattern == "brand":
        return "Corporate"
    if mod_kind == "nav":
        return "Corporate (market coverage)"
    if sector:
        return "Audiences (engineering)" if sector in DEV_SECTORS else "Industries"
    if mod_kind == "price":
        return "Resources (buying guides)"
    if mod_kind == "edu":
        return "Knowledge (guides)"
    if mod_kind == "tool" and cluster in PLATFORM_CLUSTERS:
        return "Platform"
    if geo and intent == "commercial":
        return "Capabilities (regional market pages)"
    if intent == "commercial" and mod_kind == "svc":
        return "Capabilities"
    if mod_kind == "tool":
        return "Knowledge (guides)"
    if cluster == "Compliance & Frameworks":
        return "Trust & Methodology"
    if pattern in ("whatis", "comparison"):
        return "Knowledge (concepts)"
    if mod_kind in ("info", "qual", "asset"):
        return "Knowledge (guides)"
    return "Knowledge (concepts)"


def notes_for(pattern, mod_kind, geo, cluster, intent, explicit=None):
    """Honesty annotations. These encode the compliance constraints: no fake
    local presence, no fabricated pricing, no training we do not offer, and
    status labels for anything platform/service-flavoured."""
    notes = []
    if explicit:
        notes.append(explicit)
    if geo or pattern in ("egeo", "emgeo"):
        notes.append("regional query — page must state the real operational footprint (HQ Morocco); no fabricated local presence")
    if mod_kind == "price":
        notes.append("no fabricated pricing — honest pricing-model guidance only")
    if mod_kind == "edu":
        notes.append("no public training offering today — informational treatment only")
    if mod_kind == "nav":
        notes.append("local-intent query — never fake local pages; honest coverage content only")
    if mod_kind == "tool" and cluster in PLATFORM_CLUSTERS:
        notes.append("platform exists internally (R1, development stage) — honest status labels required")
    if intent == "commercial" and (mod_kind == "svc" or pattern in ("egeo", "emgeo")):
        notes.append("service direction page — honesty label required (Implemented / In development / Long-term objective)")
    if pattern == "comparison":
        notes.append("objective comparison content")
    if pattern == "brand":
        notes.append("brand navigational — Corporate pages")
    if pattern == "curated" and cluster in PLATFORM_CLUSTERS:
        notes.append("differentiator keyword — platform exists internally (R1, development stage)")
    return "; ".join(notes)


# ---------------------------------------------------------------------------
# Generation
# ---------------------------------------------------------------------------


# Editorial preference order WITHIN each query pattern subgroup — decides
# which keywords survive selection caps first ("which variant we most want").
# Two-level ordering: (within-kind rank, kind rank) so that every modifier
# KIND (service, tool, price, info, guide-quality, training, asset) contributes
# its best keyword before any kind contributes a second — balanced long tail.
KIND_RANK = {"svc": 0, "tool": 1, "price": 2, "info": 3, "qual": 4, "edu": 5, "asset": 6, "nav": 7}
WITHIN_PREF = {
    "en": {
        "svc": ["services", "provider", "consultant", "company", "expert", "solutions", "team", "specialist", "agency", "firm", "consulting"],
        "tool": ["platform", "tools", "tool"],
        "price": ["pricing", "cost", "costs"],
        "edu": ["training", "certification", "course"],
        "asset": ["checklist", "assessment template"],
        "info": ["guide", "best practices", "tutorial", "benefits", "examples", "definition", "risks", "standards", "requirements", "for beginners", "explained"],
        "qual": ["methodology", "maturity model", "framework", "process", "approach", "strategy", "program", "policy"],
    },
    "fr": {
        "svc": ["services", "prestataire", "consultant", "société", "expert", "solutions", "équipe", "spécialiste", "agence", "entreprise", "cabinet", "conseil", "fournisseur"],
        "tool": ["plateforme", "outils", "outil"],
        "price": ["prix", "coût", "tarifs"],
        "edu": ["formation", "certification", "cours"],
        "asset": ["checklist", "modèle d'évaluation"],
        "info": ["meilleures pratiques", "guide", "tutoriel", "avantages", "exemples", "définition", "risques", "normes", "exigences", "pour débutants", "expliqué"],
        "qual": ["méthodologie", "modèle de maturité", "cadre", "processus", "approche", "stratégie", "programme", "politique"],
    },
}


def _mod_ord(lang, kind, name):
    """Order key for modifier rows: (within-kind rank, kind rank)."""
    within = WITHIN_PREF[lang].get(kind, [])
    w = within.index(name) if name in within else 50
    return (w, KIND_RANK.get(kind, 9))


GEO_TIER_RANK = {"A": 0, "B": 1, "C": 2}


def make_row(keyword, lang, cluster, audience, priority, intent, family,
             geography, pattern, imp, mod_kind=None, mod_name=None,
             geo_tier=None, sector=None, note=None, grp=None, ord_key=None):
    if isinstance(priority, int):          # normalize 0..3 → P0..P3 labels
        priority = "P%d" % priority
    return {
        "keyword": keyword,
        "language": lang,
        "intent": intent,
        "cluster": cluster,
        "audience": audience,
        "geography": geography,
        "priority": priority,
        "candidate_page_family": family,
        "notes": note or "",
        "_imp": imp,
        "_pattern": pattern,
        "_mod_kind": mod_kind,
        "_mod_name": mod_name,
        "_geo_tier": geo_tier,
        "_sector": sector,
        "_grp": grp or pattern,   # selection group for round-robin fairness
        "_ord": tuple(ord_key) if ord_key else (0,),   # editorial in-pattern order
        "_geo": geography if geography != "global" else None,
    }


def build_pool(lang):
    """Generate the full combinatorial candidate pool for one language."""
    rows = []
    mods = MODS[lang]
    mod_by_name = {m[0]: m for m in mods}
    geos = GEOS[lang]
    tier_a = [g for g, t in geos if t == "A"]

    def entity_kw(e):
        return e[0] if lang == "en" else e[1]

    def fmt(tmpl, e):
        if lang == "fr":
            return tmpl.format(e=entity_kw(e), de=_fr_prep(entity_kw(e), "de"), en=_fr_prep(entity_kw(e), "en"))
        return tmpl.format(e=entity_kw(e))

    def services_fix(name, e, geo=None):
        """Avoid awkward doublings when the entity already contains the
        modifier's head noun:
        - 'managed security services' + services → 'managed security services services'
        - 'security maturity' + maturity model → 'security maturity maturity model'
        The modifier then collapses to the bare entity (+geo); exact duplicates
        are later removed by dedupe."""
        ent = entity_kw(e)
        low = ent.lower()
        if name == "services" and ((lang == "fr" and low.startswith("services")) or (lang == "en" and low.endswith("services"))):
            return f"{ent} {geo}" if geo else ent
        if name in ("maturity model", "modèle de maturité") and ("maturity" in low or "maturité" in low):
            return f"{ent} {geo}" if geo else ent
        return None

    # 1. Bare entities
    for i, e in enumerate(ENTITIES):
        kw = entity_kw(e)
        imp, svc = e[4], e[5]
        pr = base_priority("entity", imp)
        it = intent_of("entity", None, svc)
        rows.append(make_row(kw, lang, e[2], e[3], pr, it,
                             page_family("entity", None, e[2], it, None, None),
                             "global", "entity", imp, grp="ent:%d" % i,
                             note=notes_for("entity", None, None, e[2], it)))

    # 2. "what is" informational prefixes
    for i, e in enumerate(ENTITIES):
        kw = "what is " + entity_kw(e) if lang == "en" else "qu'est-ce que " + entity_kw(e)
        imp = e[4]
        pr = base_priority("whatis", imp)
        it = "informational"
        rows.append(make_row(kw, lang, e[2], e[3], pr, it,
                             page_family("whatis", None, e[2], it, None, None),
                             "global", "whatis", imp, grp="ent:%d" % i,
                             note=notes_for("whatis", None, None, e[2], it)))

    # 3. Curated "how to" queries
    for i, h in enumerate(HOWTO_SET):
        kw = h[1] if lang == "en" else h[3]
        imp = h[6]
        pr = base_priority("howto", imp)
        it = "informational"
        aud = h[5]
        rows.append(make_row(kw, lang, h[4], aud, pr, it,
                             "Knowledge (guides)", "global", "howto", imp,
                             grp="howto:%d" % i,
                             note=notes_for("howto", None, None, h[4], it)))

    # 4. Entity × modifier
    for i, e in enumerate(ENTITIES):
        for name, tmpl, kind in mods:
            kw = services_fix(name, e) or fmt(tmpl, e)
            imp = e[4]
            pr = base_priority("em", imp, mod_kind=kind)
            it = intent_of("em", kind, e[5])
            aud = audience_of(e[3], kind, name)
            rows.append(make_row(kw, lang, e[2], aud, pr, it,
                                 page_family("em", kind, e[2], it, None, None),
                                 "global", "em", imp, mod_kind=kind, mod_name=name,
                                 grp="ent:%d" % i,
                                 ord_key=_mod_ord(lang, kind, name),
                                 note=notes_for("em", kind, None, e[2], it)))

    # 5. Entity × sector qualifier
    for i, e in enumerate(ENTITIES):
        for s_idx, s in enumerate(SECTORS[lang]):
            kw = f"{entity_kw(e)} {s}"
            imp = e[4]
            pr = base_priority("esec", imp)
            it = intent_of("esec", None, e[5], imp)
            aud = "developer" if s in DEV_SECTORS and e[3] in ("developer", "ciso") else e[3]
            rows.append(make_row(kw, lang, e[2], aud, pr, it,
                                 page_family("esec", None, e[2], it, s, None),
                                 "global", "esec", imp,
                                 mod_kind=None, mod_name=None, sector=s,
                                 grp="ent:%d" % i, ord_key=(s_idx,),
                                 note=notes_for("esec", None, None, e[2], it)))

    # 6. Entity × geography
    for i, e in enumerate(ENTITIES):
        for g_idx, (g, tier) in enumerate(geos):
            kw = f"{entity_kw(e)} {g}"
            imp = e[4]
            pr = base_priority("egeo", imp, geo_tier=tier)
            it = intent_of("egeo", None, e[5], imp)
            rows.append(make_row(kw, lang, e[2], e[3], pr, it,
                                 page_family("egeo", None, e[2], it, None, g),
                                 g, "egeo", imp, geo_tier=tier, grp="ent:%d" % i,
                                 ord_key=(GEO_TIER_RANK[tier], g_idx),
                                 note=notes_for("egeo", None, g, e[2], it)))

    # 7. Entity (imp>=4) × service/price modifiers × tier-A geographies
    emgeo_names = ["services", "company", "provider", "consultant", "expert",
                   "platform", "cost", "pricing"] if lang == "en" else \
                  ["services", "société", "prestataire", "consultant", "expert",
                   "plateforme", "coût", "prix"]
    money_names = {"services", "provider", "consultant"} if lang == "en" else \
                  {"services", "prestataire", "consultant"}
    for i, e in enumerate(ENTITIES):
        if e[4] < 4:
            continue
        for name in emgeo_names:
            tmpl, kind = mod_by_name[name][1], mod_by_name[name][2]
            for g in tier_a:
                kw = services_fix(name, e, g) or (fmt(tmpl, e) + " " + g)
                pr = base_priority("emgeo", e[4], mod_kind=kind, geo_tier="A",
                                   money=name in money_names)
                it = "commercial"
                rows.append(make_row(kw, lang, e[2], e[3], pr, it,
                                     page_family("emgeo", kind, e[2], it, None, g),
                                     g, "emgeo", e[4], mod_kind=kind, mod_name=name,
                                     geo_tier="A", grp="ent:%d" % i,
                                     ord_key=_mod_ord(lang, kind, name),
                                     note=notes_for("emgeo", kind, g, e[2], it)))

    # 8. Curated comparisons
    for i, c in enumerate(COMPARISONS):
        kw = c[0] if lang == "en" else c[1]
        rows.append(make_row(kw, lang, c[2], c[3], 1, "informational",
                             "Knowledge (concepts)", "global", "comparison", 4,
                             grp="cmp:%d" % i,
                             note=notes_for("comparison", None, None, c[2], "informational")))

    # 9. Curated AI-native differentiators
    for i, c in enumerate(CURATED_AI):
        kw = c[0] if lang == "en" else c[1]
        cluster, aud, pr, it = c[2], c[3], c[4], c[5]
        fam = "Platform" if cluster in PLATFORM_CLUSTERS else "Capabilities"
        rows.append(make_row(kw, lang, cluster, aud, pr, it, fam, "global",
                             "curated", 5, grp="cur:%d" % i,
                             note=notes_for("curated", None, None, cluster, it)))

    # 10. Brand / navigational
    for i, b in enumerate(BRAND):
        kw = b[0] if lang == "en" else b[1]
        pr = b[2]
        rows.append(make_row(kw, lang, "Brand", "general", pr, "navigational",
                             "Corporate", "global", "brand", 5, grp="brand:%d" % i,
                             note=notes_for("brand", None, None, "Brand", "navigational")))

    return rows


# ---------------------------------------------------------------------------
# Deduplication & selection
# ---------------------------------------------------------------------------


def dedupe(pool):
    seen = set()
    out = []
    for r in pool:
        key = (r["language"], r["keyword"].lower())
        if key not in seen:
            seen.add(key)
            out.append(r)
    return out


def _fair_order(rows):
    """Round-robin ordering, two levels deep: (a) every seed entity (or
    curated set) contributes its first keyword before any seed contributes a
    second one; (b) within an entity, every query pattern (entity, what-is,
    entity×modifier, entity×sector, entity×geo, ...) contributes before any
    pattern contributes a second. This prevents alphabetical bias from
    starving sector/geo families, while tier caps never starve smaller
    clusters. Deterministic; ties inside a subgroup break alphabetically."""
    subs = defaultdict(list)
    for r in sorted(rows, key=lambda r: (r["_ord"], r["keyword"])):
        subs[(r["priority"], r["_grp"], r["_pattern"])].append(r)
    keys = sorted(subs, key=lambda k: (-subs[k][0]["_imp"], k[1], k[2]))
    out = []
    max_len = max((len(g) for g in subs.values()), default=0)
    for i in range(max_len):
        for k in keys:
            g = subs[k]
            if i < len(g):
                out.append(g[i])
    return out


def select_language(pool, quota):
    """Deterministic selection on top of the fair ordering: take per-tier
    caps; P3 fills the remainder; backfill from leftover P2/P1/P0 if a tier
    is exhausted. Keeps a balanced portfolio."""
    rows = _fair_order(pool)
    chosen = []
    remaining = quota
    for p in ("P0", "P1", "P2", "P3"):
        if remaining <= 0:
            break
        cap = SELECTION_CAPS.get(p, quota)
        grp = [r for r in rows if r["priority"] == p]
        take = grp[: min(cap, remaining)]
        chosen.extend(take)
        remaining -= len(take)
    if remaining > 0:
        chosen_ids = {id(r) for r in chosen}
        for p in ("P2", "P1", "P0", "P3"):
            leftovers = [r for r in rows if r["priority"] == p and id(r) not in chosen_ids]
            take = leftovers[:remaining]
            chosen.extend(take)
            remaining -= len(take)
            if remaining <= 0:
                break
    return chosen


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main():
    pools = {}
    for lang in ("en", "fr"):
        pool = dedupe(build_pool(lang))
        pools[lang] = pool

    final = []
    for lang in ("en", "fr"):
        final.extend(select_language(pools[lang], PER_LANG[lang]))

    final.sort(key=lambda r: (r["language"], P_RANK[r["priority"]], r["cluster"], r["keyword"]))

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fields = ["keyword", "language", "intent", "cluster", "audience", "geography",
              "priority", "candidate_page_family", "notes"]
    with OUT_PATH.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for r in final:
            writer.writerow({k: r[k] for k in fields})

    # ------------------------- Summary ---------------------------------
    n = len(final)
    by_lang = Counter(r["language"] for r in final)
    by_pri = Counter(r["priority"] for r in final)
    by_int = Counter(r["intent"] for r in final)
    by_fam = Counter(r["candidate_page_family"] for r in final)
    by_clu_p0 = defaultdict(Counter)
    by_clu_all = defaultdict(Counter)
    for r in final:
        by_clu_all[r["cluster"]][r["priority"]] += 1
        if r["priority"] == "P0":
            by_clu_p0[r["cluster"]][r["language"]] += 1

    print("=" * 72)
    print("Harch Security — SEO keyword universe (research artefact)")
    print("=" * 72)
    print(f"output file         : {OUT_PATH}")
    print(f"total rows          : {n}  (target ~{TARGET_TOTAL}; band 4,500–5,500)")
    print(f"per language        : " + ", ".join(f"{k}={v}" for k, v in sorted(by_lang.items())))
    print(f"per priority        : " + ", ".join(f"{k}={v}" for k, v in sorted(by_pri.items())))
    print(f"per intent          : " + ", ".join(f"{k}={v}" for k, v in sorted(by_int.items())))
    print(f"candidate pools     : " + ", ".join(f"{k}={len(v)}" for k, v in pools.items()))
    print(f"seeds               : entities={len(ENTITIES)}  en_mods={len(EN_MODS)}  "
          f"fr_mods={len(FR_MODS)}  sectors={len(EN_SECTORS)}/{len(FR_SECTORS)}  "
          f"geos={len(EN_GEOS)}/{len(FR_GEOS)}  howto={len(HOWTO_SET)}  "
          f"comparisons={len(COMPARISONS)}  curated_ai={len(CURATED_AI)}  brand={len(BRAND)}")
    print(f"per page family     :")
    for fam, cnt in sorted(by_fam.items(), key=lambda kv: -kv[1]):
        print(f"  {fam:<38} {cnt}")
    print()
    print("NOTE: priorities are editorial heuristics (no search-volume data).")
    print()
    print("TOP CLUSTERS by prioritized keywords (P0+P1) — with sample P0s")
    print("-" * 72)
    top_clusters = sorted(by_clu_all.items(),
                          key=lambda kv: (-(kv[1]["P0"] + kv[1]["P1"]), kv[0]))
    for clu, cnt in top_clusters[:25]:
        p0s = [r for r in final if r["cluster"] == clu and r["priority"] == "P0"]
        en_p0 = [r["keyword"] for r in p0s if r["language"] == "en"][:3]
        fr_p0 = [r["keyword"] for r in p0s if r["language"] == "fr"][:3]
        print(f"{clu}  [P0={cnt['P0']} P1={cnt['P1']} P2={cnt['P2']} P3={cnt['P3']}]")
        if en_p0:
            print(f"   EN P0: {' | '.join(en_p0)}")
        if fr_p0:
            print(f"   FR P0: {' | '.join(fr_p0)}")

    if not (4500 <= n <= 5500):
        print(f"WARNING: row count {n} outside acceptable band!", flush=True)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
