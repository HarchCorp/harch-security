# -*- coding: utf-8 -*-
"""Harch Security v2 — shared i18n, navigation, design tokens.
Market-parity taxonomy derived from Palo Alto Networks / CrowdStrike / Cloudflare research.
EN+FR parity is mandatory (both-or-neither)."""

SITE = "https://harchsecurity.tech"
COMPANY = "Harch Security"

LAUNCH_STATUS = {
    "avail": {"en": "Available now", "fr": "Disponible"},
    "dev":   {"en": "In active development", "fr": "En développement"},
    "road":  {"en": "Roadmap", "fr": "Feuille de route"},
}

# ---------------------------------------------------------------- navigation
NAV = {
    "en": [
        {"label": "Platform", "url": "/en/platform"},
        {"label": "Products", "url": "/en/products", "panel": "products"},
        {"label": "Solutions", "url": "/en/solutions", "panel": "solutions"},
        {"label": "Services", "url": "/en/services", "panel": "services"},
        {"label": "Resources", "url": "/en/resources", "panel": "resources"},
        {"label": "Partners", "url": "/en/partners"},
        {"label": "Pricing", "url": "/en/pricing"},
        {"label": "Company", "url": "/en/company", "panel": "company"},
    ],
    "fr": [
        {"label": "Plateforme", "url": "/fr/platform"},
        {"label": "Produits", "url": "/fr/products", "panel": "products"},
        {"label": "Solutions", "url": "/fr/solutions", "panel": "solutions"},
        {"label": "Services", "url": "/fr/services", "panel": "services"},
        {"label": "Ressources", "url": "/fr/resources", "panel": "resources"},
        {"label": "Partenaires", "url": "/fr/partners"},
        {"label": "Tarifs", "url": "/fr/pricing"},
        {"label": "Société", "url": "/fr/company", "panel": "company"},
    ],
}

CTA = {
    "en": {"primary": "Contact sales", "secondary": "Request a demo", "search_short": "Search"},
    "fr": {"primary": "Contacter l’équipe commerciale", "secondary": "Demander une démonstration", "search_short": "Rechercher"},
}

# (slug, EN label, FR label, EN blurb, FR blurb)
PRODUCT_FAMILIES = [
    ("network-security", "Network Security", "Sécurité des réseaux",
     "Firewalling, segmentation and secure connectivity for hybrid infrastructure.",
     "Pare-feu, segmentation et connectivité sécurisée pour les infrastructures hybrides."),
    ("cloud-security", "Cloud Security", "Sécurité du cloud",
     "Posture management and workload protection across your cloud estate.",
     "Gestion de la posture et protection des charges de travail dans le cloud."),
    ("endpoint-security", "Endpoint Security", "Sécurité des terminaux",
     "Detection and response across workstations, servers and mobile.",
     "Détection et réponse sur postes de travail, serveurs et mobiles."),
    ("identity-security", "Identity Security", "Sécurité des identités",
     "Zero Trust access, privileged access and identity governance.",
     "Accès Zero Trust, accès privilégiés et gouvernance des identités."),
    ("application-security", "Application & API Security", "Sécurité des applications et des API",
     "WAF, API protection and DDoS mitigation at the edge.",
     "WAF, protection des API et atténuation des DDoS en périphérie."),
    ("data-security", "Data Security", "Sécurité des données",
     "Data loss prevention, classification and protection everywhere data lives.",
     "Prévention des pertes de données, classification et protection partout."),
    ("security-operations", "Security Operations", "Opérations de sécurité",
     "SIEM, XDR and automation for a faster, calmer SOC.",
     "SIEM, XDR et automatisation pour un SOC plus rapide et plus serein."),
    ("sase-zero-trust", "SASE & Zero Trust", "SASE et Zero Trust",
     "One secure access service edge for users, branches and clouds.",
     "Un seul secure access service edge pour utilisateurs, agences et clouds."),
    ("threat-intelligence", "Threat Intelligence", "Renseignement sur les menaces",
     "Adversary intelligence that drives prioritization and response.",
     "Renseignement sur les adversaires pour prioriser et répondre."),
    ("saas-security", "SaaS Security", "Sécurité SaaS",
     "Visibility and posture management for your SaaS estate.",
     "Visibilité et gestion de la posture pour votre parc SaaS."),
]

SOLUTION_NEEDS = [
    ("zero-trust-migration", "Zero Trust migration", "Migration Zero Trust"),
    ("ransomware-resilience", "Ransomware resilience", "Résilience au ransomware"),
    ("cloud-migration-security", "Cloud migration security", "Sécurité de la migration cloud"),
    ("compliance-readiness", "Compliance readiness", "Conformité réglementaire"),
    ("soc-modernization", "SOC modernization", "Modernisation du SOC"),
    ("ai-security", "AI security", "Sécurité de l’IA"),
]

SOLUTION_INDUSTRIES = [
    ("financial-services", "Financial Services", "Services financiers"),
    ("healthcare", "Healthcare", "Santé"),
    ("public-sector", "Public Sector", "Secteur public"),
    ("retail", "Retail", "Commerce de détail"),
    ("manufacturing", "Manufacturing", "Industrie manufacturière"),
    ("technology", "Technology", "Technologie"),
]

SERVICES = [
    ("managed-detection-response", "Managed Detection & Response", "Détection et réponse gérées (MDR)"),
    ("incident-response", "Incident Response", "Réponse aux incidents"),
    ("security-assessment", "Security Assessment", "Évaluation de sécurité"),
    ("security-consulting", "Security Consulting & Architecture", "Conseil et architecture de sécurité"),
]

RESOURCES = [
    ("blog", "Blog", "Blog"),
    ("learning", "Learning Center", "Centre d’apprentissage"),
    ("docs", "Documentation", "Documentation"),
]

COMPANY_LINKS = [
    ("about", "About Harch Security", "À propos de Harch Security"),
    ("careers", "Careers", "Carrières"),
    ("newsroom", "Newsroom", "Presse"),
    ("contact-sales", "Contact sales", "Contact commercial"),
]

FOOTER = {
    "en": {
        "products": "Products", "solutions": "Solutions", "services": "Services",
        "resources": "Resources", "company": "Company", "support": "Support",
        "legal": "Legal", "tagline": "Security engineering, built with intent.",
        "rights": "All rights reserved.",
    },
    "fr": {
        "products": "Produits", "solutions": "Solutions", "services": "Services",
        "resources": "Ressources", "company": "Société", "support": "Assistance",
        "legal": "Mentions légales", "tagline": "L’ingénierie de la sécurité, construite avec intention.",
        "rights": "Tous droits réservés.",
    },
}

T = {
    "en": {
        "skip": "Skip to content", "home": "Home", "menu": "Menu", "close": "Close",
        "breadcrumb_aria": "Breadcrumb", "lang_label": "Language", "read_more": "Read more",
        "what_covers": "What this covers", "approach_h": "How Harch approaches it",
        "related_h": "Related", "faq_h": "Frequently asked questions",
        "cta_band_h": "Talk to a security engineer",
        "cta_band_p": "Tell us about your environment and your priorities. We will tell you plainly what we can deliver today, what is in development, and what we would not take on.",
        "cta_band_primary": "Contact sales", "cta_band_secondary": "Request a demo",
        "status_note": "Status", "learn_more": "Learn more",
        "search_placeholder": "Search products, solutions, resources…",
        "search_no_results": "No results. Try another term.",
        "search_hint": "Search the full site: products, solutions, services, learning center.",
        "docs_note": "Product documentation ships with each capability as it reaches general availability.",
        "founded_note": "Harch Security is a security engineering company. We do not publish claims we cannot stand behind.",
        "nav_all_products": "All products", "nav_all_solutions": "All solutions",
        "nav_all_services": "All services", "nav_all_resources": "All resources",
        "nav_by_need": "By need", "nav_by_industry": "By industry",
        "nav_training": "Training & enablement", "nav_featured": "Featured",
    },
    "fr": {
        "skip": "Aller au contenu", "home": "Accueil", "menu": "Menu", "close": "Fermer",
        "breadcrumb_aria": "Fil d’Ariane", "lang_label": "Langue", "read_more": "Lire la suite",
        "what_covers": "Ce que cela couvre", "approach_h": "L’approche de Harch",
        "related_h": "En lien", "faq_h": "Questions fréquentes",
        "cta_band_h": "Parlez à un ingénieur sécurité",
        "cta_band_p": "Décrivez-nous votre environnement et vos priorités. Nous vous dirons clairement ce que nous pouvons livrer aujourd’hui, ce qui est en développement et ce que nous ne prendrions pas.",
        "cta_band_primary": "Contacter l’équipe commerciale", "cta_band_secondary": "Demander une démonstration",
        "status_note": "Statut", "learn_more": "En savoir plus",
        "search_placeholder": "Rechercher produits, solutions, ressources…",
        "search_no_results": "Aucun résultat. Essayez un autre terme.",
        "search_hint": "Recherchez sur tout le site : produits, solutions, services, centre d’apprentissage.",
        "docs_note": "La documentation produit est publiée au fil de la mise à disposition générale de chaque capacité.",
        "founded_note": "Harch Security est une société d’ingénierie de la sécurité. Nous ne publions aucune affirmation que nous ne pouvons tenir.",
        "nav_all_products": "Tous les produits", "nav_all_solutions": "Toutes les solutions",
        "nav_all_services": "Tous les services", "nav_all_resources": "Toutes les ressources",
        "nav_by_need": "Par besoin", "nav_by_industry": "Par secteur",
        "nav_training": "Formation et accompagnement", "nav_featured": "À la une",
    },
}

CSS_TOKENS = """
:root{
  --ink:#14150f; --charcoal:#101114; --panel:#17181d; --panel-2:#1d1f26;
  --ivory:#f4f1e9; --paper:#ece8dc; --paper-2:#e2ddcf;
  --gold:#c6a15b; --gold-deep:#a9822f; --steel:#7d93a8; --muted:#6f6a5c;
  --line:#d8d2c2; --line-dark:#2a2c34;
  --s1:4px; --s2:8px; --s3:16px; --s4:24px; --s6:32px; --s8:48px; --s12:64px; --s16:96px;
  --r:2px;
  --font-ui:"Inter","Segoe UI","Helvetica Neue",Arial,sans-serif;
  --font-display:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
  --w-content:66.66%; --w-wide:80%;
}
@media(max-width:900px){:root{--w-content:75%;--w-wide:90%;}}
@media(max-width:640px){:root{--w-content:91%;--w-wide:91%;--s12:48px;--s16:64px;}}
"""
