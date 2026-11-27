#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sitemap_plan.py — Harch Security sitemap plan generator (RESEARCH ARTIFACT).

Generates:  /home/z/my-project/data/seo/sitemap-plan.csv
Scope:      ~200 planned pages across 4 build waves (28 / 50 / 60 / remaining).

Design decisions baked into this plan (see docs/research/03-information-architecture.md):
- EN at site root, FR at /fr. Path slugs are IDENTICAL in both locales
  (path_fr column mirrors path_en by policy; the column exists so a page can
  diverge later without a schema change — divergence requires a 301 on the FR
  variant and a hreflang update).
- Honesty labels on every page: Implemented / In development / Long-term
  objective. Nothing in this plan claims commercial services, customers,
  certifications, PASSI, partnerships or operational statistics.
- Legacy routes: /technology -> /platform, /methodology -> /capabilities/methodology
  (301 redirects). NOTE: the public Platform section requires migrating the
  authenticated application from /platform/* to /console/* (collision).
- Wave 4 rows are "architecture reserved": paths claimed now, published only
  when substantive content exists. No doorway pages, no fake locations.

Run:  python3 scripts/sitemap_plan.py
"""

from __future__ import annotations

import csv
import os
import sys
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(HERE)
OUT_DIR = os.path.join(PROJECT_ROOT, "data", "seo")
OUT_FILE = os.path.join(OUT_DIR, "sitemap-plan.csv")

WAVE_TARGETS = OrderedDict([(1, 28), (2, 50), (3, 60), (4, 62)])
TOTAL_TARGET = 200
ALLOWED_PRIORITIES = {"P0", "P1", "P2", "P3"}
ALLOWED_WAVES = {1, 2, 3, 4}

# Family code -> (id prefix, family label)
FAMILY_META = OrderedDict([
    ("core",         ("CORE", "core")),
    ("corporate",    ("A", "corporate")),
    ("capabilities", ("B", "capabilities")),
    ("industries",   ("C", "industries")),
    ("audiences",    ("D", "audiences")),
    ("platform",     ("E", "platform")),
    ("products",     ("F", "products")),
    ("trust",        ("G", "trust")),
    ("knowledge",    ("H", "knowledge")),
    ("resources",    ("I", "resources")),
    ("legal",        ("J", "legal")),
])


def P(path, t_en, t_fr, purpose, aud, prio, wave, notes):
    """One planned page."""
    return dict(path=path, t_en=t_en, t_fr=t_fr, purpose=purpose, aud=aud,
                prio=prio, wave=wave, notes=notes)


# ---------------------------------------------------------------------------
# CORE
# ---------------------------------------------------------------------------
CORE = [
    P("/", "Harch Security — AI-native cybersecurity company",
      "Harch Security — entreprise de cybersécurité native-IA",
      "Single front door: position the company honestly and route all audiences.",
      "all", "P0", 1,
      "Existing route preserved. EN at root, FR at /fr (same slug). Interactive mission-pipeline stage selector already implemented on this page."),
]

# ---------------------------------------------------------------------------
# A — CORPORATE
# ---------------------------------------------------------------------------
CORPORATE = [
    P("/company", "The company", "L'entreprise",
      "Who is building Harch Security: parent HarchCorp, Morocco base, development stage.",
      "all", "P0", 1,
      "Existing route preserved; becomes family index. Honesty label: In development."),
    P("/contact", "Contact", "Contact",
      "The single honest conversion point during the development stage.",
      "all", "P0", 1,
      "Existing route preserved. No sales claims; engineering-stage contact only."),
    P("/company/vision", "Vision", "Vision",
      "Long-term direction stated without operational claims.",
      "business-leaders", "P1", 2,
      "International ambition (Europe, Middle East, North America) as long-term objective only."),
    P("/company/mission", "Mission", "Mission",
      "What the company exists to produce: verifiable security outcomes.",
      "all", "P1", 2,
      "Outcomes, not agent access — mirrors confirmed founder positioning."),
    P("/company/principles", "Operating principles", "Principes opérationnels",
      "Non-negotiables: evidence, human oversight, controlled model access.",
      "all", "P1", 2,
      "Reflects implemented platform principles; no claims beyond them."),
    P("/company/technology-philosophy", "Technology philosophy",
      "Philosophie technologique",
      "Why Harch-owned infrastructure and controlled model access matter.",
      "security-professionals", "P1", 2,
      "Harch-owned gateway abstraction; no uncontrolled model switching; no silent failover."),
    P("/company/organization", "Organizational model", "Modèle organisationnel",
      "How an AI workforce plus human governance organizes delivery.",
      "all", "P2", 3,
      "HONEST: no employees yet — describes the operating model, never headcount or offices."),
    P("/company/harchcorp", "HarchCorp — parent organization",
      "HarchCorp — organisation parente",
      "Relationship between Harch Security and its parent HarchCorp.",
      "all", "P3", 4,
      "Architecture-reserved. Publish only with confirmed HarchCorp facts."),
]

# ---------------------------------------------------------------------------
# B — CAPABILITIES
# ---------------------------------------------------------------------------
HONESTY_SERVICE = "Planned commercial service — honesty label 'In development'; none offered commercially yet."

CAPABILITIES = [
    P("/capabilities", "Capabilities — planned service areas",
      "Domaines d'intervention — axes de service envisagés",
      "Index of the service areas the platform is aimed at.",
      "all", "P0", 1,
      "Existing route preserved; becomes family index. Honesty labels on every card."),
    P("/capabilities/security-assessments", "Security assessments",
      "Évaluations de sécurité",
      "How assessment missions run from intake to report with evidence-backed findings.",
      "security-professionals", "P0", 1,
      "Assessment workflow (intake, authorization, execution, validation, reporting) is implemented in the platform foundation. " + HONESTY_SERVICE),
    P("/capabilities/vulnerability-management", "Vulnerability management",
      "Gestion des vulnérabilités",
      "Continuous identification, triage and tracking of exposures with per-finding lifecycle records.",
      "security-professionals", "P0", 1,
      "Finding lifecycle proposed/validated/rejected with audited state changes is implemented. " + HONESTY_SERVICE),
    P("/capabilities/methodology", "Methodology — how missions run",
      "Méthodologie — comment les missions se déroulent",
      "The mission methodology: authorization, execution, validation, reporting.",
      "all", "P0", 1,
      "SUPERSEDES legacy /methodology (301 redirect required). Reflects implemented workflow."),
    P("/capabilities/application-security", "Application security",
      "Sécurité applicative",
      "Code-level security review inside authorized, controlled scopes.",
      "developers", "P1", 2,
      "Fixture-based analysis first. " + HONESTY_SERVICE),
    P("/capabilities/infrastructure-cloud-security", "Infrastructure & cloud security",
      "Sécurité des infrastructures et du cloud",
      "Configuration-level and cloud control review for infrastructure teams.",
      "it-directors", "P1", 2,
      HONESTY_SERVICE),
    P("/capabilities/ai-security-posture", "AI security posture",
      "Posture de sécurité de l'IA",
      "Evaluating how an organization uses AI: risks, controls, governance.",
      "security-professionals", "P1", 2,
      "Differentiator page — grounded in Harch's own gateway/validation practice. " + HONESTY_SERVICE),
    P("/capabilities/engagement-lifecycle", "The engagement lifecycle",
      "Le cycle d'un engagement",
      "What an engagement looks like end-to-end, from scope to final report.",
      "business-leaders", "P1", 2,
      "Mirror of the implemented engagement model (clients, engagements, missions). " + HONESTY_SERVICE),
]

# ---------------------------------------------------------------------------
# C — INDUSTRIES
# ---------------------------------------------------------------------------
HONESTY_INDUSTRY = ("Framing page: sector requirements only — no invented clients, "
                     "no operational claims, no fake location pages.")

INDUSTRIES = [
    P("/industries", "Industries", "Secteurs",
      "Index of sectors with specific security requirements.",
      "all", "P1", 1,
      "Family index at launch even though sector pages arrive in later waves. " + HONESTY_INDUSTRY),
    P("/industries/financial-services", "Financial services", "Services financiers",
      "Security requirements framing for financial institutions.",
      "financial", "P1", 2,
      "Regulatory context (DORA glossary term cross-link) — factual, no client claims. " + HONESTY_INDUSTRY),
    P("/industries/insurance", "Insurance", "Assurance",
      "Security requirements framing for insurers.",
      "insurance", "P1", 2, HONESTY_INDUSTRY),
    P("/industries/industrial-ot", "Industry & OT security",
      "Sécurité industrielle et OT",
      "OT environments, segmentation and safety-first constraints.",
      "industrial", "P1", 2, HONESTY_INDUSTRY),
    P("/industries/saas-technology", "SaaS & technology companies",
      "Entreprises SaaS et technologiques",
      "Product security, customer assurance and trust evidence for SaaS vendors.",
      "saas", "P1", 2, HONESTY_INDUSTRY),
    P("/industries/healthcare", "Healthcare organizations", "Organisations de santé",
      "Patient-data sensitivity and health-system constraints.",
      "healthcare", "P1", 2, HONESTY_INDUSTRY),
    P("/industries/telecommunications", "Telecommunications operators",
      "Opérateurs de télécommunications",
      "Network-scale infrastructure and criticality framing for telecom operators.",
      "telecom", "P2", 3, HONESTY_INDUSTRY),
    P("/industries/public-institutions", "Public institutions", "Institutions publiques",
      "Bilingual, procurement-conscious framing for public institutions.",
      "public-sector", "P2", 3,
      "FR/EN parity is itself the value signal here; NIS2 cross-link. " + HONESTY_INDUSTRY),
    P("/industries/energy-utilities", "Energy & utilities", "Énergie et services publics",
      "Critical-infrastructure constraints for energy and utilities.",
      "industrial", "P2", 3, HONESTY_INDUSTRY),
    P("/industries/logistics-transport", "Logistics & transport", "Logistique et transport",
      "Interconnected-systems security framing for logistics and transport.",
      "industrial", "P2", 3, HONESTY_INDUSTRY),
    P("/industries/retail-ecommerce", "Retail & e-commerce",
      "Commerce de détail et e-commerce",
      "Payment and customer-data exposure framing for retail.",
      "other-organizations", "P2", 3,
      "PCI DSS glossary term cross-link. " + HONESTY_INDUSTRY),
]

# ---------------------------------------------------------------------------
# D — AUDIENCE JOURNEYS
# ---------------------------------------------------------------------------
HONESTY_JOURNEY = ("Journey index with adaptive entry points; content truth never varies by audience; "
                   "no personalization without consent.")

AUDIENCES = [
    P("/audiences", "I am a… — choose your entry point",
      "Je suis… — choisissez votre point d'entrée",
      "Quick entry by role: the audience switcher landing page.",
      "all", "P1", 1,
      "Launches the 'I am a…' pattern used across the site. " + HONESTY_JOURNEY),
    P("/audiences/business-leaders", "For business leaders", "Pour les dirigeants",
      "Journey for executives: outcomes, oversight, cost control.",
      "business-leaders", "P1", 2, HONESTY_JOURNEY),
    P("/audiences/security-professionals", "For CISOs & security professionals",
      "Pour les RSSI et professionnels de la sécurité",
      "Journey for CISOs: evidence, validation gates, reporting depth.",
      "security-professionals", "P1", 2, HONESTY_JOURNEY),
    P("/audiences/developers-engineering", "For developers & engineering teams",
      "Pour les développeurs et équipes d'ingénierie",
      "Journey for engineering: AppSec, code review, dev-friendly evidence.",
      "developers", "P1", 2, HONESTY_JOURNEY),
    P("/audiences/it-directors", "For IT directors & infrastructure teams",
      "Pour les DSI et équipes d'infrastructure",
      "Journey for IT: infrastructure, cloud, operational constraints.",
      "it-directors", "P1", 2, HONESTY_JOURNEY),
    P("/audiences/partners-integrators", "For technology integrators & partners",
      "Pour les intégrateurs et partenaires technologiques",
      "Journey for integrators: architecture fit and future integration surfaces.",
      "partners", "P2", 3,
      "No partnership claims — future integration surfaces labeled 'Long-term objective'. " + HONESTY_JOURNEY),
]

# ---------------------------------------------------------------------------
# E — PLATFORM (describes the implemented foundation; honesty label: Implemented)
# ---------------------------------------------------------------------------
HONESTY_PLATFORM = ("Describes the implemented platform foundation — mission orchestration, "
                    "evidence with hash verification, validation gates, RBAC, tenant isolation, "
                    "audit trails (22 automated tests). Label: Implemented.")

PLATFORM = [
    P("/platform", "The Harch Platform", "La plateforme Harch",
      "Index of the proprietary platform story: one operating system for security missions.",
      "all", "P0", 1,
      "SUPERSEDES legacy /technology (301). COLLISION ALERT: authenticated /platform/* app routes must migrate to /console/* first (see research doc §4)."),
    P("/platform/architecture", "Platform architecture", "Architecture de la plateforme",
      "Modular monolith: mission orchestration core and subsystem boundaries.",
      "security-professionals", "P0", 1, HONESTY_PLATFORM),
    P("/platform/ai-workforce", "The AI workforce", "L'effectif IA",
      "Specialized AI agents as the operational workforce, permissions enforced by infrastructure.",
      "all", "P0", 1,
      "Agent permissions enforced by infrastructure, never by prompts. " + HONESTY_PLATFORM),
    P("/platform/mission-management", "Mission management", "Gestion des missions",
      "The mission state machine: intake, plan, execution, validation, finalization.",
      "security-professionals", "P0", 1, HONESTY_PLATFORM),
    P("/platform/model-gateway", "The Model Gateway", "La Model Gateway",
      "Provider registry, policy evaluation, budgets and the mock inference provider.",
      "all", "P0", 1,
      "GLM connector exists but is disabled by default; no production provider activated. " + HONESTY_PLATFORM),
    P("/platform/evidence", "The evidence system", "Le système de preuves",
      "Evidence records with hash verification attached to every finding.",
      "security-professionals", "P0", 1, HONESTY_PLATFORM),
    P("/platform/validation", "Human validation", "Validation humaine",
      "Human validation gates: model output stays draft until a validator decides.",
      "all", "P0", 1,
      "Separation of duties between production and validation. " + HONESTY_PLATFORM),
    P("/platform/reporting", "Report finalization", "Finalisation des rapports",
      "How findings become finalized, attributable reports.",
      "security-professionals", "P0", 1, HONESTY_PLATFORM),
    P("/platform/operational-infrastructure", "Operational infrastructure",
      "Infrastructure opérationnelle",
      "Tenant isolation, RBAC, audit trails and persistent storage underneath every mission.",
      "it-directors", "P0", 1, HONESTY_PLATFORM),
]

# ---------------------------------------------------------------------------
# F — PROPRIETARY TECHNOLOGY (future; honesty label: Long-term objective)
# ---------------------------------------------------------------------------
HONESTY_PRODUCTS = ("Reserved path for future products. Honesty label: 'Long-term objective'. "
                    "Publish only with substantive content; never a placeholder live page.")

PRODUCTS = [
    P("/products", "Products — long-term objective", "Produits — objectif à long terme",
      "Future proprietary commercial products index (platform stage 3).",
      "all", "P3", 4, HONESTY_PRODUCTS),
    P("/products/modules", "Security modules — long-term objective",
      "Modules de sécurité — objectif à long terme",
      "Future packaged security modules derived from the platform.",
      "security-professionals", "P3", 4, HONESTY_PRODUCTS),
    P("/products/integrations", "Integrations — long-term objective",
      "Intégrations — objectif à long terme",
      "Future integration surfaces for customers and technology partners.",
      "partners", "P3", 4, HONESTY_PRODUCTS),
]

# ---------------------------------------------------------------------------
# G — TRUST & METHODOLOGY
# ---------------------------------------------------------------------------
TRUST = [
    P("/trust", "Trust & methodology", "Confiance et méthodologie",
      "Index: how trust is engineered, not claimed.",
      "all", "P1", 1,
      "Family index at launch. Reflects implemented foundation controls."),
    P("/trust/authorization", "Client authorization", "Autorisation du client",
      "No mission runs without explicit client authorization and a bounded scope.",
      "business-leaders", "P1", 1,
      "Implemented in the engagement/authorization flow. Label: Implemented."),
    P("/trust/human-oversight", "Human oversight", "Supervision humaine",
      "Human validation gates and separation of duties on every determination.",
      "all", "P1", 1, "Implemented in the platform foundation."),
    P("/trust/governance", "Governance", "Gouvernance",
      "Decision rights, founder authorization boundaries, pause-safe operations.",
      "security-professionals", "P1", 1,
      "No purchases or public deployment without explicit founder authorization. Label: Implemented."),
    P("/trust/data-protection", "Data protection", "Protection des données",
      "Tenant isolation, audit trails, synthetic-data-only policy during development.",
      "it-directors", "P1", 1,
      "HONEST: no customer data has ever entered the platform — synthetic fixtures only. Label: Implemented."),
    P("/trust/privacy", "Privacy", "Vie privée",
      "Privacy principles for current website and future operations.",
      "all", "P2", 2,
      "Cross-links to /legal/privacy skeleton. No invented privacy certifications."),
    P("/trust/evidence", "Evidence-first security", "La sécurité fondée sur les preuves",
      "The evidence philosophy across all outputs: traceable, verifiable, hash-checked.",
      "security-professionals", "P1", 2,
      "Philosophy page; technical detail lives on /platform/evidence. Label: Implemented."),
    P("/trust/quality", "Quality principles", "Principes de qualité",
      "Independent validation and separation of duties as quality controls.",
      "security-professionals", "P2", 2,
      "Mirrors implemented validation gates. Label: Implemented."),
    P("/trust/model-governance", "Model governance", "Gouvernance des modèles",
      "How model access is governed: registry, policies, budgets, no silent failover.",
      "security-professionals", "P2", 3,
      "Mirrors implemented Model Gateway controls (mock provider today). Label: Implemented."),
]

# ---------------------------------------------------------------------------
# H — KNOWLEDGE & RESEARCH
# ---------------------------------------------------------------------------
HONESTY_EDU = ("Educational content — factual industry concepts; no Harch operational claims; "
               "EN+FR parity required before publication.")

# (slug, title_en, title_fr, purpose, audience, priority, wave)
CONCEPTS = [
    ("penetration-testing", "Penetration testing", "Test d'intrusion",
     "Explain what a penetration test is, is not, and how evidence backs every finding.",
     "security-professionals", "P1", 2),
    ("red-team", "Red teaming", "Red teaming",
     "Explain red teaming vs penetration testing and when each applies.",
     "security-professionals", "P2", 2),
    ("vulnerability-management", "Vulnerability management", "Gestion des vulnérabilités",
     "Explain continuous discovery, triage and tracking of exposures.",
     "it-directors", "P1", 2),
    ("threat-modeling", "Threat modeling", "Modélisation des menaces",
     "Explain systematic reasoning about what can go wrong and why.",
     "developers", "P1", 2),
    ("security-assessment", "Security assessment", "Évaluation de sécurité",
     "Explain structured reviews of applications, configurations and processes.",
     "all", "P1", 2),
    ("attack-surface", "Attack surface", "Surface d'attaque",
     "Explain the sum of points where an environment can be attacked.",
     "all", "P2", 2),
    ("zero-trust", "Zero trust (confiance zéro)", "Confiance zéro (zero trust)",
     "Explain the zero-trust model and its practical implications.",
     "it-directors", "P2", 2),
    ("devsecops", "DevSecOps", "DevSecOps",
     "Explain integrating security into the development lifecycle.",
     "developers", "P2", 3),
    ("application-security", "Application security (AppSec)", "Sécurité applicative (AppSec)",
     "Explain code-level security properties and how they are reviewed.",
     "developers", "P2", 3),
    ("cloud-security", "Cloud security", "Sécurité du cloud",
     "Explain configuration, identity and control review in cloud environments.",
     "it-directors", "P2", 3),
    ("infrastructure-security", "Infrastructure security", "Sécurité des infrastructures",
     "Explain reviewing infrastructure-level security properties.",
     "it-directors", "P2", 3),
    ("ot-security", "OT security", "Sécurité OT",
     "Explain security of operational technology and its safety constraints.",
     "industrial", "P2", 3),
    ("ai-security", "AI security", "Sécurité de l'IA",
     "Explain securing systems that use AI: risks, controls, governance.",
     "security-professionals", "P2", 3),
    ("llm-security", "LLM security", "Sécurité des grands modèles de langage (LLM)",
     "Explain specific risks of large language models in production use.",
     "developers", "P2", 3),
    ("agent-security", "AI agent security", "Sécurité des agents IA",
     "Explain governing autonomous AI agents: permissions, oversight, audit.",
     "security-professionals", "P2", 3),
    ("incident-response", "Incident response", "Réponse aux incidents",
     "Explain preparing for and handling security incidents.",
     "it-directors", "P2", 3),
    ("risk-assessment", "Risk assessment", "Évaluation des risques",
     "Explain identifying, evaluating and prioritizing risks.",
     "business-leaders", "P2", 3),
    ("security-audit", "Security audit", "Audit de sécurité",
     "Explain independent examination against defined criteria.",
     "public-sector", "P2", 3),
    ("compliance", "Security compliance", "Conformité en matière de sécurité",
     "Explain what regulatory compliance means for security programs.",
     "financial", "P2", 3),
    ("mission-orchestration", "Mission orchestration", "Orchestration des missions",
     "Explain Harch's mission paradigm: bounded, authorized, evidence-producing units of work.",
     "security-professionals", "P1", 3),
    ("evidence-based-reporting", "Evidence-based reporting", "Rapports fondés sur des preuves",
     "Explain reports whose every finding is traceable to verified evidence.",
     "security-professionals", "P2", 3),
]

# (slug, title_en, title_fr, purpose, audience, priority, wave)
GUIDES = [
    ("reading-a-penetration-test-report", "How to read a penetration test report",
     "Comment lire un rapport de test d'intrusion",
     "Teach executives to read a pentest report critically: severity, evidence, remediation.",
     "business-leaders", "P2", 3),
    ("preparing-for-a-security-assessment", "How to prepare for a security assessment",
     "Comment préparer une évaluation de sécurité",
     "Help teams prepare scope, contacts and environment for an assessment.",
     "it-directors", "P2", 3),
    ("what-to-expect-from-vulnerability-management", "What to expect from vulnerability management",
     "À quoi s'attendre d'une gestion des vulnérabilités",
     "Set expectations for finding lifecycles, validation and reporting cadence.",
     "it-directors", "P2", 3),
    ("threat-modeling-first-steps", "Threat modeling: first steps",
     "Modélisation des menaces : premiers pas",
     "Beginner walkthrough of a first threat model.",
     "developers", "P2", 3),
    ("secure-code-review-basics", "Secure code review: the basics",
     "Revue de code orientée sécurité : les bases",
     "Developer-oriented basics of security code review.",
     "developers", "P2", 3),
    ("choosing-a-security-partner", "Questions to ask a security partner",
     "Questions à poser à un futur partenaire de sécurité",
     "Honest checklist of questions to ask any security provider — including Harch.",
     "business-leaders", "P2", 3),
    ("incident-response-basics", "Incident response: the basics",
     "Réponse aux incidents : les bases",
     "First steps of incident response for small teams.",
     "it-directors", "P2", 3),
]

# Glossary terms: (slug, title_en, title_fr, audience, priority)
GLOSSARY_W2 = [
    ("mission", "Mission", "Mission", "all", "P1"),
    ("finding", "Finding", "Constat", "all", "P1"),
    ("hash-verification", "Hash verification", "Vérification par empreinte (hash)", "all", "P1"),
    ("validation", "Validation", "Validation", "security-professionals", "P1"),
    ("human-in-the-loop", "Human in the loop", "Humain dans la boucle (human-in-the-loop)", "all", "P1"),
    ("severity", "Severity", "Criticité (sévérité)", "security-professionals", "P2"),
    ("cvss", "CVSS", "CVSS", "security-professionals", "P2"),
    ("false-positive", "False positive", "Faux positif", "all", "P2"),
    ("remediation", "Remediation", "Remédiation", "all", "P2"),
    ("authorization", "Authorization", "Autorisation", "all", "P2"),
    ("scope", "Scope", "Périmètre", "all", "P2"),
    ("engagement", "Engagement", "Engagement", "business-leaders", "P2"),
    ("tenant-isolation", "Tenant isolation", "Isolation des clients (tenants)", "it-directors", "P2"),
    ("role-based-access-control", "Role-based access control (RBAC)",
     "Contrôle d'accès fondé sur les rôles (RBAC)", "it-directors", "P2"),
    ("audit-trail", "Audit trail", "Piste d'audit", "security-professionals", "P2"),
    ("model-gateway", "Model Gateway", "Model Gateway", "all", "P2"),
    ("provider-registry", "Provider registry", "Registre de fournisseurs", "all", "P2"),
    ("budget-enforcement", "Budget enforcement", "Application des budgets", "all", "P2"),
    ("synthetic-data", "Synthetic data", "Données synthétiques", "all", "P2"),
]

GLOSSARY_W3 = [
    ("threat", "Threat", "Menace", "all", "P2"),
    ("risk", "Risk", "Risque", "all", "P2"),
    ("control", "Security control", "Mesure de sécurité (contrôle)", "all", "P2"),
    ("exposure", "Exposure", "Exposition", "all", "P3"),
    ("exploit", "Exploit", "Exploit", "all", "P3"),
    ("patch", "Patch", "Correctif", "it-directors", "P3"),
    ("zero-day", "Zero-day", "Zero-day (jour zéro)", "security-professionals", "P2"),
    ("attack-vector", "Attack vector", "Vecteur d'attaque", "all", "P3"),
    ("social-engineering", "Social engineering", "Ingénierie sociale", "all", "P2"),
    ("phishing", "Phishing", "Phishing (hameçonnage)", "all", "P2"),
    ("ransomware", "Ransomware", "Rançongiciel (ransomware)", "all", "P2"),
    ("encryption", "Encryption", "Chiffrement", "all", "P2"),
    ("hashing", "Hashing", "Hachage", "all", "P2"),
    ("malware", "Malware", "Logiciel malveillant (malware)", "all", "P3"),
    ("mock-provider", "Mock provider", "Fournisseur simulé (mock)", "developers", "P3"),
    ("mfa", "Multi-factor authentication (MFA)", "Authentification multifacteur (MFA)", "it-directors", "P2"),
    ("sso", "Single sign-on (SSO)", "Authentification unique (SSO)", "it-directors", "P2"),
    ("siem", "SIEM", "SIEM", "security-professionals", "P3"),
    ("security-operations-center", "Security operations center (SOC)",
     "Centre d'opérations de sécurité (SOC)", "security-professionals", "P3"),
    ("api-security", "API security", "Sécurité des API", "developers", "P2"),
    ("data-residency", "Data residency", "Localisation des données", "public-sector", "P2"),
    ("passi", "PASSI", "PASSI", "public-sector", "P2"),
    ("iso-27001", "ISO/IEC 27001", "ISO/IEC 27001", "all", "P2"),
    ("soc-2", "SOC 2", "SOC 2", "saas", "P2"),
    ("nis2", "NIS2", "NIS2", "public-sector", "P2"),
    ("dora", "DORA", "DORA", "financial", "P2"),
    ("gdpr", "GDPR", "RGPD", "all", "P2"),
    ("hipaa", "HIPAA", "HIPAA", "healthcare", "P2"),
    ("pci-dss", "PCI DSS", "PCI DSS", "other-organizations", "P2"),
]

GLOSSARY_W4 = [
    ("adversary", "Adversary", "Adversaire", "all", "P3"),
    ("apt", "Advanced persistent threat (APT)", "Menace persistante avancée (APT)", "all", "P3"),
    ("backdoor", "Backdoor", "Porte dérobée (backdoor)", "all", "P3"),
    ("botnet", "Botnet", "Botnet", "all", "P3"),
    ("breach", "Data breach", "Violation de données", "all", "P3"),
    ("business-email-compromise", "Business email compromise (BEC)",
     "Compromission des e-mails professionnels (BEC)", "all", "P3"),
    ("cve", "CVE", "CVE", "all", "P3"),
    ("cwe", "CWE", "CWE", "developers", "P3"),
    ("defense-in-depth", "Defense in depth", "Défense en profondeur", "all", "P3"),
    ("denial-of-service", "Denial of service (DoS)", "Déni de service (DoS)", "all", "P3"),
    ("fuzzing", "Fuzzing", "Fuzzing", "developers", "P3"),
    ("honeypot", "Honeypot", "Leurre (honeypot)", "all", "P3"),
    ("intrusion-detection", "Intrusion detection", "Détection d'intrusion", "it-directors", "P3"),
    ("intrusion-prevention", "Intrusion prevention", "Prévention d'intrusion", "it-directors", "P3"),
    ("keylogger", "Keylogger", "Enregistreur de frappe (keylogger)", "all", "P3"),
    ("lateral-movement", "Lateral movement", "Mouvement latéral", "security-professionals", "P3"),
    ("man-in-the-middle", "Man-in-the-middle (MITM)",
     "Attaque de l'homme du milieu (MITM)", "all", "P3"),
    ("network-segmentation", "Network segmentation", "Segmentation réseau", "industrial", "P3"),
    ("least-privilege", "Principle of least privilege", "Principe du moindre privilège", "it-directors", "P3"),
    ("osint", "Open-source intelligence (OSINT)", "Renseignement en sources ouvertes (OSINT)", "all", "P3"),
    ("payload", "Payload", "Charge utile (payload)", "all", "P3"),
    ("privilege-escalation", "Privilege escalation", "Élévation de privilèges", "all", "P3"),
    ("blue-team", "Blue team", "Équipe bleue (blue team)", "security-professionals", "P3"),
    ("purple-team", "Purple team", "Équipe violette (purple team)", "security-professionals", "P3"),
    ("rootkit", "Rootkit", "Rootkit", "all", "P3"),
    ("scanning", "Vulnerability scanning", "Scan de vulnérabilités", "security-professionals", "P3"),
    ("security-debt", "Security debt", "Dette de sécurité", "developers", "P3"),
    ("security-posture", "Security posture", "Posture de sécurité", "business-leaders", "P3"),
    ("security-awareness", "Security awareness", "Sensibilisation à la sécurité", "all", "P3"),
    ("signature-detection", "Signature-based detection", "Détection par signature", "security-professionals", "P3"),
    ("spear-phishing", "Spear phishing", "Hameçonnage ciblé (spear phishing)", "all", "P3"),
    ("spoofing", "Spoofing", "Usurpation (spoofing)", "all", "P3"),
    ("sql-injection", "SQL injection", "Injection SQL", "developers", "P3"),
    ("trojan", "Trojan", "Cheval de Troie (troyen)", "all", "P3"),
    ("worm", "Worm", "Ver informatique", "all", "P3"),
    ("xss", "Cross-site scripting (XSS)", "Script inter-site (XSS)", "developers", "P3"),
    ("csrf", "Cross-site request forgery (CSRF)",
     "Falsification de requête inter-site (CSRF)", "developers", "P3"),
    ("ssrf", "Server-side request forgery (SSRF)",
     "Falsification de requête côté serveur (SSRF)", "developers", "P3"),
    ("rce", "Remote code execution (RCE)", "Exécution de code à distance (RCE)", "developers", "P3"),
    ("idor", "Insecure direct object reference (IDOR)",
     "Référence directe non sécurisée (IDOR)", "developers", "P3"),
    ("threat-actor", "Threat actor", "Acteur de menace", "all", "P3"),
    ("threat-intelligence", "Threat intelligence", "Renseignement sur les menaces", "security-professionals", "P3"),
    ("tabletop-exercise", "Tabletop exercise", "Exercice sur table (tabletop)", "security-professionals", "P3"),
    ("vulnerability-scanner", "Vulnerability scanner", "Scanner de vulnérabilités", "it-directors", "P3"),
    ("waf", "Web application firewall (WAF)", "Pare-feu applicatif web (WAF)", "it-directors", "P3"),
    ("secrets-management", "Secrets management", "Gestion des secrets", "developers", "P3"),
    ("secure-sdlc", "Secure SDLC", "Cycle de développement sécurisé (SDLC)", "developers", "P3"),
    ("shift-left", "Shift left", "Approche « shift left »", "developers", "P3"),
    ("asset-inventory", "Asset inventory", "Inventaire des actifs", "it-directors", "P3"),
    ("attack-tree", "Attack tree", "Arbre d'attaque", "all", "P3"),
    ("cyber-resilience", "Cyber resilience", "Résilience cyber", "business-leaders", "P3"),
    ("data-minimization", "Data minimization", "Minimisation des données", "healthcare", "P3"),
    ("end-to-end-encryption", "End-to-end encryption", "Chiffrement de bout en bout", "all", "P3"),
    ("key-management", "Key management", "Gestion des clés", "it-directors", "P3"),
    ("hardening", "System hardening", "Durcissement système", "it-directors", "P3"),
    ("access-control", "Access control", "Contrôle d'accès", "it-directors", "P3"),
    ("bug-bounty", "Bug bounty", "Bug bounty (chasse aux bogues)", "developers", "P3"),
]

# Regulatory glossary terms get a specific purpose; others are templated.
REGULATORY = {"passi", "iso-27001", "soc-2", "nis2", "dora", "gdpr", "hipaa", "pci-dss"}

GLOSSARY_NOTES = {
    2: "Substantive definition (EN+FR, 200+ words) + related terms; cross-links to /platform and /trust pages.",
    3: "Substantive definition (EN+FR) + related terms; linked from concept, industry and audience pages.",
    4: "Architecture-reserved long tail — publish only with a full definition; never a thin doorway.",
}


def glossary_rows():
    rows = []
    for wave, group in ((2, GLOSSARY_W2), (3, GLOSSARY_W3), (4, GLOSSARY_W4)):
        for slug, t_en, t_fr, aud, prio in group:
            if slug in REGULATORY:
                purpose = f"Explain {t_en} briefly: what it requires, whom it applies to."
                extra = " Factual framework explainer — Harch holds no certification or qualification."
            else:
                purpose = f"Define '{t_en}' in plain language with related terms and cross-links."
                extra = ""
            rows.append(P(f"/knowledge/glossary/{slug}", t_en, t_fr, purpose, aud, prio, wave,
                          GLOSSARY_NOTES[wave] + extra))
    return rows


KNOWLEDGE = [
    P("/knowledge", "Knowledge & research", "Connaissances et recherche",
      "Index of the knowledge hub: concepts, guides, glossary, research.",
      "all", "P1", 1, "Family index at launch. " + HONESTY_EDU),
    P("/knowledge/concepts", "Security concepts, explained",
      "Des concepts de sécurité, expliqués",
      "Index of concept explainers, one page per concept.",
      "all", "P1", 1, "Family index at launch; concept pages arrive in waves 2-3. " + HONESTY_EDU),
]
KNOWLEDGE += [P(f"/knowledge/concepts/{slug}", t_en, t_fr, purpose, aud, prio, wave,
                "Concept explainer: definition, when it matters, relation to Harch's method. " + HONESTY_EDU)
              for slug, t_en, t_fr, purpose, aud, prio, wave in CONCEPTS]
KNOWLEDGE += [
    P("/knowledge/glossary", "Glossary", "Glossaire",
      "A-Z glossary index with anchors to every term page.",
      "all", "P1", 2,
      "Index lists all term pages; terms publish across waves 2-4. " + HONESTY_EDU),
]
KNOWLEDGE += glossary_rows()
KNOWLEDGE += [
    P("/knowledge/guides", "Guides", "Guides",
      "Index of practical guides for security buyers and builders.",
      "all", "P2", 2, "Index at launch of wave 2; guides publish in wave 3. " + HONESTY_EDU),
]
KNOWLEDGE += [P(f"/knowledge/guides/{slug}", t_en, t_fr, purpose, aud, prio, wave,
                "Original guide content required — generic, honest best practice; no invented statistics. " + HONESTY_EDU)
              for slug, t_en, t_fr, purpose, aud, prio, wave in GUIDES]
KNOWLEDGE += [
    P("/knowledge/research", "Research notes — reserved", "Notes de recherche — réservées",
      "Future index of research and technical notes.",
      "security-professionals", "P3", 4,
      "Architecture-reserved. Publish only when real research notes exist."),
]

# ---------------------------------------------------------------------------
# I — RESOURCES
# ---------------------------------------------------------------------------
RESOURCES = [
    P("/resources", "Resources", "Ressources",
      "Index of documentation, FAQ and technical resources.",
      "all", "P1", 2, "Family index."),
    P("/resources/documentation", "Documentation", "Documentation",
      "Documentation of platform concepts and the mock-provider API surface.",
      "developers", "P1", 2,
      "Documents implemented behavior only; mock provider, not production providers."),
    P("/resources/faq", "Frequently asked questions", "Questions fréquentes",
      "Honest FAQ: development stage, bilingual policy, model use, data policy.",
      "all", "P2", 3,
      "Answers must match founder facts; no launch dates or pricing invented."),
    P("/resources/engineering-log", "Engineering log", "Journal d'ingénierie",
      "Public, dated log of real engineering milestones and test results.",
      "developers", "P2", 3,
      "Only real dated milestones (e.g. 22 automated tests passing) — no roadmap dates."),
]

# ---------------------------------------------------------------------------
# J — LEGAL (skeletons pending verified legal details)
# ---------------------------------------------------------------------------
HONESTY_LEGAL = ("SKELETON — pending verified legal details. Must carry a visible "
                 "'in preparation' notice; do not publish fabricated legal text.")

LEGAL = [
    P("/legal/privacy", "Privacy notice", "Avis de confidentialité",
      "Legal privacy notice for the website.",
      "all", "P0", 1, HONESTY_LEGAL),
    P("/legal/terms", "Terms of use", "Conditions d'utilisation",
      "Terms governing use of this development-stage website.",
      "all", "P0", 1, HONESTY_LEGAL),
    P("/legal/cookies", "Cookies", "Cookies",
      "Cookie usage disclosure.",
      "all", "P0", 1, HONESTY_LEGAL),
]

# ---------------------------------------------------------------------------
# ASSEMBLY
# ---------------------------------------------------------------------------
FAMILIES = OrderedDict([
    ("core", CORE),
    ("corporate", CORPORATE),
    ("capabilities", CAPABILITIES),
    ("industries", INDUSTRIES),
    ("audiences", AUDIENCES),
    ("platform", PLATFORM),
    ("products", PRODUCTS),
    ("trust", TRUST),
    ("knowledge", KNOWLEDGE),
    ("resources", RESOURCES),
    ("legal", LEGAL),
])


def build_rows():
    rows = []
    for family, pages in FAMILIES.items():
        prefix = FAMILY_META[family][0]
        label = FAMILY_META[family][1]
        for i, pg in enumerate(pages, start=1):
            rows.append(OrderedDict([
                ("id", f"{prefix}-{i:03d}"),
                ("family", label),
                # FR path mirrors EN path by policy (identical slugs both locales).
                ("path_en", pg["path"]),
                ("path_fr", pg["path"]),
                ("title_en", pg["t_en"]),
                ("title_fr", pg["t_fr"]),
                ("purpose_one_line", pg["purpose"]),
                ("primary_audience", pg["aud"]),
                ("priority", pg["prio"]),
                ("wave", pg["wave"]),
                ("notes", pg["notes"]),
            ]))
    return rows


def validate(rows):
    errors = []
    paths = [r["path_en"] for r in rows]
    if len(rows) != TOTAL_TARGET:
        errors.append(f"total rows {len(rows)} != {TOTAL_TARGET}")
    dupes = [p for p, n in Counter(paths).items() if n > 1]
    if dupes:
        errors.append(f"duplicate paths: {dupes}")
    for r in rows:
        if r["priority"] not in ALLOWED_PRIORITIES:
            errors.append(f"{r['id']}: bad priority {r['priority']}")
        if r["wave"] not in ALLOWED_WAVES:
            errors.append(f"{r['id']}: bad wave {r['wave']}")
        if not r["title_fr"].strip() or not r["path_fr"].strip():
            errors.append(f"{r['id']}: FR parity field empty")
        depth = r["path_en"].strip("/").count("/")
        if depth > 2:  # '/a/b/c' => depth 3 (allowed); deeper is not
            errors.append(f"{r['id']}: path deeper than 3 levels ({r['path_en']})")
    wave_counts = Counter(r["wave"] for r in rows)
    for w, target in WAVE_TARGETS.items():
        if wave_counts.get(w, 0) != target:
            errors.append(f"wave {w}: {wave_counts.get(w, 0)} pages != target {target}")
    return errors


def main():
    rows = build_rows()
    errors = validate(rows)
    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    fam_counts = Counter(r["family"] for r in rows)
    wave_counts = Counter(r["wave"] for r in rows)
    prio_counts = Counter(r["priority"] for r in rows)

    print(f"Wrote {len(rows)} rows -> {OUT_FILE}")
    print()
    print("Pages per wave:")
    for w in sorted(wave_counts):
        print(f"  wave {w}: {wave_counts[w]:3d}  (target {WAVE_TARGETS[w]})")
    print()
    print("Pages per family:")
    for label in fam_counts:
        print(f"  {label:14s} {fam_counts[label]:3d}")
    print()
    print("Pages per priority:", dict(sorted(prio_counts.items())))
    print()
    legacy = [r for r in rows if "SUPERSEDES" in r["notes"]]
    for r in legacy:
        print(f"Legacy supersede: {r['path_en']} ({r['id']})")
    print()
    print("OK: 200 pages, waves 28/50/60/62, EN+FR slugs identical, depth <= 3.")


if __name__ == "__main__":
    main()
