# -*- coding: utf-8 -*-
"""Harch Security v4 extension renderer.

Replicates site/src/harch/template.py output byte-for-byte (chrome, nav with
the nav-fix applied, footer) and renders:
  - 18 new glossary term pages (en+fr)
  - updated glossary + resources hubs (44 terms)
  - pricing / support / compliance / blog hub + 2 posts (en+fr)
  - full sitemap.xml (262 URLs, hreflang alternates)
  - repo source files to push (extended site_data_glossary.py, site_data_sections.py)

Run: python3 hx_render.py  (writes ../site_v4/ and ../site_v4_src/)
"""
import html as _html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hx_data as DATA

D = "https://harchsecurity.tech"
TODAY = "2026-11-29"
TAIL = " | Harch Security"

OUT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site_v4"))
SRC = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site_v4_src"))

# ---------------------------------------------------------------------------
# UI strings (verbatim from site/src/harch/site_data_core.py)
# ---------------------------------------------------------------------------
UI = {
 "en": {
  "nav": {"products": "Products", "solutions": "Solutions", "industries": "Industries",
          "services": "Services", "resources": "Resources", "partners": "Partners"},
  "topbar": {"incident": "24/7 incident response", "under_attack": "Under attack?",
             "get_started": "Get started",
             "tagline": "Enterprise security — network, cloud, endpoint, identity and AI"},
  "home": "Home",
  "buttons": {"demo": "Request a demo", "contact": "Contact us", "expert": "Talk to an expert",
              "explore": "Explore products", "view_all": "View all", "learn_more": "Learn more",
              "see_all_products": "See all products", "see_all_glossary": "See all terms",
              "see_all_services": "See all services", "see_all_industries": "See all industries",
              "see_all_solutions": "See all solutions"},
  "sections": {"caps": "Key capabilities", "uses": "Use cases",
               "related_products": "Related products", "related_solutions": "Related solutions",
               "related_services": "Related services", "related_terms": "Related terms",
               "faq": "Frequently asked questions", "what_is": "What is {t}?",
               "why_matters": "Why it matters", "in_this_group": "In this category",
               "group_products": "{g} products"},
  "footer": {"products": "Products", "solutions": "Solutions", "industries": "Industries",
             "services": "Services", "resources": "Resources", "company": "Company",
             "all_products": "All products (A–Z)", "all_industries": "All industries",
             "all_services": "All services", "all_solutions": "All solutions",
             "about": "About", "careers": "Careers", "newsroom": "Newsroom", "contact": "Contact",
             "get_started": "Get started", "partners": "Partners",
             "privacy": "Privacy Policy", "terms": "Terms of Use",
             "glossary": "Cybersecurity glossary", "rights": "Harch Corp. All rights reserved."},
  "cta_band": {"title": "Talk to a security expert",
               "text": "Tell us about your environment and priorities. We will map them to the controls that matter — across network, cloud, endpoint, identity and AI.",
               "demo": "Request a demo", "contact": "Contact us"},
  "breadcrumb_aria": "Breadcrumb", "skip": "Skip to content",
  "lang_switch": "Français",
 },
 "fr": {
  "nav": {"products": "Produits", "solutions": "Solutions", "industries": "Secteurs",
          "services": "Services", "resources": "Ressources", "partners": "Partenaires"},
  "topbar": {"incident": "Réponse aux incidents 24h/24, 7j/7", "under_attack": "Sous attaque ?",
             "get_started": "Démarrer",
             "tagline": "Sécurité d'entreprise — réseau, cloud, terminaux, identités et IA"},
  "home": "Accueil",
  "buttons": {"demo": "Demander une démo", "contact": "Nous contacter", "expert": "Parler à un expert",
              "explore": "Explorer les produits", "view_all": "Tout voir", "learn_more": "En savoir plus",
              "see_all_products": "Voir tous les produits", "see_all_glossary": "Voir tous les termes",
              "see_all_services": "Voir tous les services", "see_all_industries": "Voir tous les secteurs",
              "see_all_solutions": "Voir toutes les solutions"},
  "sections": {"caps": "Fonctionnalités clés", "uses": "Cas d'usage",
               "related_products": "Produits associés", "related_solutions": "Solutions associées",
               "related_services": "Services associés", "related_terms": "Termes associés",
               "faq": "Questions fréquentes", "what_is": "Qu'est-ce que {t} ?",
               "why_matters": "Pourquoi c'est important", "in_this_group": "Dans cette catégorie",
               "group_products": "Produits : {g}"},
  "footer": {"products": "Produits", "solutions": "Solutions", "industries": "Secteurs",
             "services": "Services", "resources": "Ressources", "company": "Entreprise",
             "all_products": "Tous les produits (A–Z)", "all_industries": "Tous les secteurs",
             "all_services": "Tous les services", "all_solutions": "Toutes les solutions",
             "about": "À propos", "careers": "Carrières", "newsroom": "Salle de presse", "contact": "Contact",
             "get_started": "Démarrer", "partners": "Partenaires",
             "privacy": "Politique de confidentialité", "terms": "Conditions d'utilisation",
             "glossary": "Glossaire de la cybersécurité", "rights": "Harch Corp. Tous droits réservés."},
  "cta_band": {"title": "Parlez à un expert sécurité",
               "text": "Décrivez-nous votre environnement et vos priorités. Nous les traduirons en contrôles concrets — réseau, cloud, terminaux, identités et IA.",
               "demo": "Demander une démo", "contact": "Nous contacter"},
  "breadcrumb_aria": "Fil d'Ariane", "skip": "Aller au contenu",
  "lang_switch": "English",
 },
}
OG_LOCALE = {"en": "en_US", "fr": "fr_FR"}

# ---------------------------------------------------------------------------
# Navigation data (titles verbatim from the published nav chrome)
# ---------------------------------------------------------------------------
GROUPS = {
 "network-security": ("Network Security", "Sécurité réseau"),
 "sase-zero-trust": ("SASE & Zero Trust", "SASE et Zero Trust"),
 "endpoint-xdr": ("Endpoint & XDR", "Terminaux et XDR"),
 "security-operations": ("Security Operations", "Opérations de sécurité"),
 "cloud-security": ("Cloud Security", "Sécurité du cloud"),
 "identity-security": ("Identity Security", "Sécurité des identités"),
 "ai-security": ("AI Security", "Sécurité de l'IA"),
}
PRODUCTS = [
 dict(slug="ngfw", group="network-security", title="Next-Generation Firewall (NGFW)", fr_title="Pare-feu nouvelle génération (NGFW)"),
 dict(slug="waf", group="network-security", title="Web Application Firewall (WAF)", fr_title="Pare-feu applicatif (WAF)"),
 dict(slug="ddos-protection", group="network-security", title="DDoS Protection", fr_title="Protection contre les attaques DDoS"),
 dict(slug="dns-protection", group="network-security", title="Protective DNS", fr_title="DNS protectif"),
 dict(slug="api-security", group="network-security", title="API Security", fr_title="Sécurité des API"),
 dict(slug="sase", group="sase-zero-trust", title="Secure Access Service Edge (SASE)", fr_title="SASE (Secure Access Service Edge)"),
 dict(slug="ztna", group="sase-zero-trust", title="Zero Trust Network Access (ZTNA)", fr_title="Accès réseau Zero Trust (ZTNA)"),
 dict(slug="sd-wan", group="sase-zero-trust", title="SD-WAN", fr_title="SD-WAN"),
 dict(slug="casb", group="sase-zero-trust", title="Cloud Access Security Broker (CASB)", fr_title="Courtier de sécurité d'accès au cloud (CASB)"),
 dict(slug="email-security", group="sase-zero-trust", title="Email Security", fr_title="Sécurité de la messagerie"),
 dict(slug="dlp", group="sase-zero-trust", title="Data Loss Prevention (DLP)", fr_title="Prévention des fuites de données (DLP)"),
 dict(slug="epp", group="endpoint-xdr", title="Endpoint Protection Platform (EPP)", fr_title="Plateforme de protection des terminaux (EPP)"),
 dict(slug="edr", group="endpoint-xdr", title="Endpoint Detection & Response (EDR)", fr_title="Détection et réponse sur les terminaux (EDR)"),
 dict(slug="xdr", group="endpoint-xdr", title="Extended Detection & Response (XDR)", fr_title="Détection et réponse étendue (XDR)"),
 dict(slug="siem", group="security-operations", title="SIEM — Security Information & Event Management", fr_title="SIEM — gestion des informations et événements de sécurité"),
 dict(slug="soar", group="security-operations", title="SOAR — Security Orchestration, Automation & Response", fr_title="SOAR — orchestration, automatisation et réponse de sécurité"),
 dict(slug="threat-intelligence", group="security-operations", title="Threat Intelligence Platform (TIP)", fr_title="Plateforme de renseignement sur les menaces (TIP)"),
 dict(slug="vulnerability-management", group="security-operations", title="Vulnerability Management", fr_title="Gestion des vulnérabilités"),
 dict(slug="attack-surface-management", group="security-operations", title="Attack Surface Management (ASM)", fr_title="Gestion de la surface d'attaque (ASM)"),
 dict(slug="cnapp", group="cloud-security", title="Cloud-Native Application Protection Platform (CNAPP)", fr_title="Plateforme de protection des applications cloud-natives (CNAPP)"),
 dict(slug="cspm", group="cloud-security", title="Cloud Security Posture Management (CSPM)", fr_title="Gestion de la posture de sécurité du cloud (CSPM)"),
 dict(slug="cwpp", group="cloud-security", title="Cloud Workload Protection Platform (CWPP)", fr_title="Plateforme de protection des charges de travail cloud (CWPP)"),
 dict(slug="ciem", group="cloud-security", title="Cloud Infrastructure Entitlement Management (CIEM)", fr_title="Gestion des droits d'infrastructure cloud (CIEM)"),
 dict(slug="kubernetes-container-security", group="cloud-security", title="Kubernetes & Container Security", fr_title="Sécurité Kubernetes et des conteneurs"),
 dict(slug="iam", group="identity-security", title="Identity & Access Management (IAM)", fr_title="Gestion des identités et des accès (IAM)"),
 dict(slug="pam", group="identity-security", title="Privileged Access Management (PAM)", fr_title="Gestion des accès à privilèges (PAM)"),
 dict(slug="itdr", group="identity-security", title="Identity Threat Detection & Response (ITDR)", fr_title="Détection et réponse aux menaces sur les identités (ITDR)"),
 dict(slug="secrets-management", group="identity-security", title="Secrets Management", fr_title="Gestion des secrets"),
 dict(slug="ai-gateway", group="ai-security", title="AI Gateway", fr_title="Passerelle IA (AI Gateway)"),
 dict(slug="ai-runtime-security", group="ai-security", title="AI Runtime Security", fr_title="Sécurité IA à l'exécution (AI Runtime Security)"),
 dict(slug="ai-spm", group="ai-security", title="AI Security Posture Management (AI-SPM)", fr_title="Gestion de la posture de sécurité de l'IA (AI-SPM)"),
]
SOLUTIONS = [
 ("zero-trust-transformation", "Zero Trust Transformation", "Transformation Zero Trust"),
 ("sase-adoption", "SASE Adoption", "Adoption du SASE"),
 ("soc-modernization", "SOC Modernization", "Modernisation du SOC"),
 ("cloud-migration-security", "Secure Cloud Migration", "Migration cloud sécurisée"),
 ("ransomware-defense", "Ransomware Defense", "Défense contre le ransomware"),
 ("hybrid-workforce-security", "Hybrid Workforce Security", "Sécurité de la main-d'œuvre hybride"),
 ("ot-industrial-security", "OT & Industrial Security", "Sécurité OT et industrielle"),
 ("secure-ai-adoption", "Secure AI Adoption", "Adoption sécurisée de l'IA"),
]
INDUSTRIES = [
 ("financial-services", "Financial Services", "Services financiers"),
 ("healthcare", "Healthcare", "Santé"),
 ("public-sector", "Public Sector", "Secteur public"),
 ("retail-ecommerce", "Retail & E-Commerce", "Retail et e-commerce"),
 ("manufacturing", "Manufacturing", "Industrie manufacturière"),
 ("energy-utilities", "Energy & Utilities", "Énergie et services publics"),
 ("education", "Education", "Enseignement"),
 ("transportation-logistics", "Transportation & Logistics", "Transport et logistique"),
 ("small-medium-business", "Small & Medium Business", "Petites et moyennes entreprises"),
]
SERVICES = [
 ("incident-response", "Incident Response", "Réponse aux incidents"),
 ("mdr", "Managed Detection & Response (MDR)", "Détection et réponse gérées (MDR)"),
 ("penetration-testing", "Penetration Testing", "Tests d'intrusion"),
 ("red-team", "Red Team Operations", "Opérations Red Team"),
 ("tabletop-exercises", "Tabletop Exercises", "Exercices sur table (tabletop)"),
 ("compromise-assessment", "Compromise Assessment", "Évaluation de compromission"),
 ("soc-assessment", "SOC Assessment", "Évaluation du SOC"),
 ("virtual-ciso", "Virtual CISO", "RSSI virtuel (vCISO)"),
 ("security-awareness-training", "Security Awareness Training", "Sensibilisation à la sécurité"),
]
PARTNERS = [
 ("mssp", "Managed Security Service Providers", "Fournisseurs de services de sécurité gérés"),
 ("technology-alliances", "Technology Alliances", "Alliances technologiques"),
 ("resellers-distributors", "Resellers & Distributors", "Revendeurs et distributeurs"),
]
# New section links (nav Resources column + footer Resources column)
NEW_LINKS = {
 "en": [("Blog", "/blog"), ("Compliance", "/compliance"), ("Pricing", "/pricing"), ("Support", "/support")],
 "fr": [("Blog", "/blog"), ("Conformité", "/compliance"), ("Offres", "/pricing"), ("Assistance", "/support")],
}

# ---------------------------------------------------------------------------
# Template components (verbatim from site/src/harch/template.py, nav-fix applied)
# ---------------------------------------------------------------------------
def esc(s):
    return _html.escape(s, quote=True)

ICONS = {
 "shield": '<path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6z"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 2.5 15.4 0 18-2.5-2.6-2.5-15.4 0-18"/>',
 "cloud": '<path d="M7 18a4 4 0 010-8 5.5 5.5 0 0110.6 1.6A3.5 3.5 0 0117 18z"/>',
 "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 4l3 3M13 7l3 3"/>',
 "monitor": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M9 20h6M12 16v4"/>',
 "radar": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 12l6-6"/>',
 "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>',
 "doc": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h6M10 16h6"/>',
 "users": '<circle cx="9" cy="9" r="3"/><path d="M4 20c0-3 2.2-5 5-5s5 2 5 5M16 7a3 3 0 010 6M15 20c0-2 .5-3.6 1.5-4.8"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "alert": '<path d="M12 4l9 16H3z"/><path d="M12 10v4M12 17.5v.5"/>',
 "server": '<rect x="4" y="4" width="16" height="7" rx="2"/><rect x="4" y="13" width="16" height="7" rx="2"/><path d="M8 7.5v.5M8 16.5v.5"/>',
 "network": '<circle cx="12" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="M12 7v3m0 0l-6 7m6-7l6 7"/>',
 "eye": '<path d="M2 12s3.5-6 10-6 10 6 10 6-3.5 6-10 6-10-6-10-6z"/><circle cx="12" cy="12" r="3"/>',
 "bolt": '<path d="M13 3L5 14h5l-1 7 8-11h-5z"/>',
 "scale": '<path d="M12 4v16M4 8h16M6 8l-3 6h6zM18 8l-3 6h6z"/><path d="M8 20h8"/>',
}
GROUP_ICON = {
 "network-security": "network", "sase-zero-trust": "globe", "endpoint-xdr": "monitor",
 "security-operations": "radar", "cloud-security": "cloud", "identity-security": "key",
 "ai-security": "spark",
}
SECTION_ICON = ["shield", "lock", "eye", "bolt", "globe", "cloud", "radar", "key", "monitor", "users", "doc", "alert", "network", "server", "mail", "spark"]

def icon(name, cls="ico"):
    d = ICONS.get(name, ICONS["shield"])
    return ('<svg class="%s" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (cls, d))

def u(loc, path=""):
    if path in ("", "/"):
        return "/%s/" % loc
    return "/%s%s" % (loc, path)

def page_url(loc, path=""):
    if path in ("", "/"):
        return "%s/%s/" % (D, loc)
    return "%s/%s%s" % (D, loc, path)

def logo_svg(cls="logo-mark"):
    return ('<svg class="%s" viewBox="0 0 32 32" fill="none" aria-hidden="true">'
            '<path d="M16 2.5l11 4.2v8.6c0 7.2-4.6 13.2-11 15.4C12.6 28.5 5 23.5 5 15.3V6.7z" fill="#12233F"/>'
            '<path d="M16 2.5l11 4.2v8.6c0 7.2-4.6 13.2-11 15.4C12.6 28.5 5 23.5 5 15.3V6.7z" stroke="#2456E6" stroke-width="1.6"/>'
            '<path d="M11 10.5h3.2v4.2h3.6v-4.2H21v11h-3.2v-4.4h-3.6v4.4H11z" fill="#FFFFFF"/></svg>' % cls)

def _head(loc, path, title, desc):
    en = page_url("en", path); fr = page_url("fr", path); cur = page_url(loc, path)
    return f"""<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{cur}">
<link rel="alternate" hreflang="en" href="{en}">
<link rel="alternate" hreflang="fr" href="{fr}">
<link rel="alternate" hreflang="x-default" href="{en}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Harch Security">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{cur}">
<meta property="og:locale" content="{OG_LOCALE[loc]}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="/assets/css/main.css">
</head>"""

def _topbar(loc, path):
    ui = UI[loc]; other = "fr" if loc == "en" else "en"
    return f"""<div class="topbar">
  <div class="container topbar-in">
    <p class="topbar-tag">{esc(ui['topbar']['tagline'])}</p>
    <div class="topbar-actions">
      <a class="topbar-link topbar-incident" href="{u(loc, '/services/incident-response')}">{esc(ui['topbar']['under_attack'])}</a>
      <span class="topbar-sep" aria-hidden="true"></span>
      <a class="lang-switch" href="{u(other, path)}" lang="{other}" hreflang="{other}">{esc(ui['lang_switch'])}</a>
      <a class="btn btn-sm btn-primary" href="{u(loc, '/get-started')}">{esc(ui['topbar']['get_started'])}</a>
    </div>
  </div>
</div>"""

def _p_title(p, loc):
    return p["title"] if loc == "en" else p["fr_title"]

def _mega_col(items, loc, prefix=""):
    return "\n".join(
        '<li><a href="%s">%s</a></li>' % (
            u(loc, ("/%s/%s" % (prefix, it)) if prefix else ("/" + it)), esc(label))
        for label, it in items)

def _nav(loc):
    ui = UI[loc]
    prods_by_group = {}
    for p in PRODUCTS:
        prods_by_group.setdefault(p["group"], []).append(p)
    tiles = []
    for gslug, (gname_en, gname_fr) in GROUPS.items():
        gname = gname_en if loc == "en" else gname_fr
        links = [(_p_title(p, loc), p["slug"]) for p in prods_by_group[gslug]]
        tile = '<div class="mega-tile"><a class="mega-tile-h" href="%s">%s %s</a><ul>%s</ul></div>' % (
            u(loc, "/products/" + gslug), icon(GROUP_ICON[gslug], "ico ico-sm"), esc(gname),
            "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/products/" + slug), esc(t)) for t, slug in links))
        tiles.append(tile)
    all_label = ui["footer"]["all_products"]
    tiles.append('<div class="mega-tile mega-tile-all"><a class="mega-tile-h" href="%s">%s %s</a><ul><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li></ul></div>' % (
        u(loc, "/products"), icon("doc", "ico ico-sm"), all_label,
        u(loc, "/solutions"), esc(ui["nav"]["solutions"]),
        u(loc, "/services"), esc(ui["nav"]["services"]),
        u(loc, "/get-started"), esc(ui["topbar"]["get_started"])))
    products_mega = '<div class="mega"><div class="mega-grid">%s</div></div>' % "".join(tiles)

    sol_links = [(t if loc == "en" else tf, s) for s, t, tf in SOLUTIONS]
    ind_links = [(t if loc == "en" else tf, s) for s, t, tf in INDUSTRIES]
    solutions_mega = (
        '<div class="mega"><div class="mega-cols">'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s<li><a href="%s">%s</a></li></ul></div>'
        '</div></div>') % (
        esc(ui["nav"]["solutions"]), _mega_col(sol_links, loc, "solutions"),
        esc(ui["nav"]["industries"]), _mega_col(ind_links, loc, "industries"),
        u(loc, "/industries"), esc(ui["buttons"]["see_all_industries"]))

    industries_mega = '<div class="mega"><div class="mega-cols"><div class="mega-col"><p class="mega-col-h">%s</p><ul>%s<li><a href="%s">%s</a></li></ul></div></div></div>' % (
        esc(ui["nav"]["industries"]), _mega_col(ind_links, loc, "industries"),
        u(loc, "/industries"), esc(ui["buttons"]["see_all_industries"]))

    srv_links = [(t if loc == "en" else tf, s) for s, t, tf in SERVICES]
    services_mega = '<div class="mega"><div class="mega-cols"><div class="mega-col"><p class="mega-col-h">%s</p><ul>%s<li><a href="%s">%s</a></li></ul></div></div></div>' % (
        esc(ui["nav"]["services"]), _mega_col(srv_links, loc, "services"),
        u(loc, "/services"), esc(ui["buttons"]["see_all_services"]))

    new_links = NEW_LINKS[loc]
    resources_mega = (
        '<div class="mega"><div class="mega-cols">'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>'
        '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>%s'
        '<li><a href="%s">%s</a></li></ul></div>'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>'
        '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>'
        '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>'
        '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li></ul></div>'
        '</div></div>') % (
        esc(ui["nav"]["resources"]),
        u(loc, "/resources"), esc(ui["nav"]["resources"]),
        u(loc, "/resources/glossary"), esc(ui["footer"]["glossary"]),
        "".join('<li><a href="%s">%s</a></li>' % (u(loc, h), esc(t)) for t, h in new_links),
        u(loc, "/get-started"), esc(ui["topbar"]["get_started"]),
        esc(ui["footer"]["company"]),
        u(loc, "/about"), esc(ui["footer"]["about"]),
        u(loc, "/careers"), esc(ui["footer"]["careers"]),
        u(loc, "/newsroom"), esc(ui["footer"]["newsroom"]),
        u(loc, "/contact"), esc(ui["footer"]["contact"]),
        u(loc, "/privacy"), esc(ui["footer"]["privacy"]),
        u(loc, "/terms"), esc(ui["footer"]["terms"]))

    part_links = [(t if loc == "en" else tf, s) for s, t, tf in PARTNERS]
    partners_mega = '<div class="mega"><div class="mega-cols"><div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div></div></div>' % (
        esc(ui["nav"]["partners"]), _mega_col(part_links, loc, "partners"))

    def item(label, href, mega):
        return ('<details class="nav-item" data-nav><summary><a href="%s">%s</a></summary>%s</details>'
                % (esc(href), esc(label), mega))
    return ('<nav class="nav" aria-label="Main">' +
            item(ui["nav"]["products"], u(loc, "/products"), products_mega) +
            item(ui["nav"]["solutions"], u(loc, "/solutions"), solutions_mega) +
            item(ui["nav"]["industries"], u(loc, "/industries"), industries_mega) +
            item(ui["nav"]["services"], u(loc, "/services"), services_mega) +
            item(ui["nav"]["resources"], u(loc, "/resources"), resources_mega) +
            item(ui["nav"]["partners"], u(loc, "/partners"), partners_mega) +
            '</nav>')

def _header(loc):
    return f"""<header class="header">
  <div class="container header-in">
    <a class="brand" href="{u(loc)}" aria-label="Harch Security">
      {logo_svg()}
      <span class="brand-txt"><strong>HARCH</strong><em>SECURITY</em></span>
    </a>
    <button class="nav-toggle" data-nav-toggle aria-expanded="false" aria-controls="mainnav" aria-label="Menu"><span></span><span></span><span></span></button>
    <div class="nav-wrap" id="mainnav">{_nav(loc)}</div>
    <div class="header-cta"><a class="btn btn-primary" href="{u(loc, '/contact')}">{esc(UI[loc]['buttons']['contact'])}</a></div>
  </div>
</header>"""

def breadcrumb(loc, trail):
    ui = UI[loc]
    items = ['<li><a href="%s">%s</a></li>' % (u(loc), esc(ui["home"]))]
    for i, (label, href) in enumerate(trail):
        cls = ' aria-current="page"' if i == len(trail) - 1 else ""
        a = ('<a href="%s">%s</a>' % (esc(u(loc, href)), esc(label))) if href else esc(label)
        items.append('<li%s>%s</li>' % (cls, a))
    return ('<nav class="breadcrumb" aria-label="%s"><ol>%s</ol></nav>'
            % (esc(ui["breadcrumb_aria"]), "".join(items)))

def hero(loc, eyebrow, title, claim, primary_href, primary_label, secondary_href=None, secondary_label=None):
    out = ['<section class="hero"><div class="container">']
    if eyebrow:
        out.append('<p class="eyebrow">%s</p>' % esc(eyebrow))
    out.append('<h1>%s</h1>' % esc(title))
    if claim:
        out.append('<p class="hero-claim">%s</p>' % esc(claim))
    out.append('<div class="hero-cta"><a class="btn btn-primary" href="%s">%s</a>' % (esc(primary_href), esc(primary_label)))
    if secondary_href:
        out.append('<a class="btn btn-ghost" href="%s">%s</a>' % (esc(secondary_href), esc(secondary_label)))
    out.append('</div></div></section>')
    return "".join(out)

def section(title, inner, cls="", sub=None, idattr=None):
    sid = ' id="%s"' % idattr if idattr else ""
    sub_html = '<p class="lede">%s</p>' % esc(sub) if sub else ""
    return '<section class="section %s"%s><div class="container"><div class="section-head">%s<h2>%s</h2>%s</div>%s</div></section>' % (cls, sid, "", esc(title), sub_html, inner)

def cards(items, cls="grid cards"):
    cells = []
    for i, (t, d) in enumerate(items):
        cells.append('<article class="card"><span class="card-ico">%s</span><h3>%s</h3><p>%s</p></article>'
                     % (icon(SECTION_ICON[i % len(SECTION_ICON)]), esc(t), esc(d)))
    return '<div class="%s">%s</div>' % (cls, "".join(cells))

def link_cards(items):
    cells = []
    for href, t, d in items:
        cells.append('<a class="card card-link" href="%s"><span class="card-ico">%s</span><h3>%s</h3><p>%s</p></a>'
                     % (esc(href), icon(SECTION_ICON[len(cells) % len(SECTION_ICON)]), esc(t), esc(d or "")))
    return '<div class="grid cards">%s</div>' % "".join(cells)

def list_block(items):
    lis = "".join('<li><span>%s</span><p>%s</p></li>' % (icon(SECTION_ICON[i % len(SECTION_ICON)], "ico ico-sm"), esc(x)) for i, x in enumerate(items))
    return '<ol class="use-list">%s</ol>' % lis

def faq(items):
    det = "".join('<details class="faq-item"><summary>%s</summary><div class="faq-a">%s</div></details>'
                  % (esc(q), esc(a)) for q, a in items)
    return '<div class="faq">%s</div>' % det

def _cta_band(loc):
    ui = UI[loc]["cta_band"]
    return ('<section class="cta-band"><div class="container"><div class="cta-in">'
            '<div><h2>%s</h2><p>%s</p></div><div class="cta-actions">'
            '<a class="btn btn-light" href="%s">%s</a>'
            '<a class="btn btn-outline" href="%s">%s</a>'
            '</div></div></div></section>') % (
            esc(ui["title"]), esc(ui["text"]),
            u(loc, "/get-started"), esc(ui["demo"]),
            u(loc, "/contact"), esc(ui["contact"]))

def _footer(loc):
    ui = UI[loc]; f_ = ui["footer"]
    col_products = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/products/" + g), esc(GROUPS[g][0 if loc == "en" else 1])) for g in GROUPS)
    col_products += '<li><a href="%s">%s</a></li>' % (u(loc, "/products"), esc(f_["all_products"]))
    col_solutions = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/solutions/" + s), esc(t if loc == "en" else tf)) for s, t, tf in SOLUTIONS[:6])
    col_solutions += '<li><a href="%s">%s</a></li>' % (u(loc, "/solutions"), esc(f_["all_solutions"]))
    col_industries = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/industries/" + s), esc(t if loc == "en" else tf)) for s, t, tf in INDUSTRIES[:6])
    col_industries += '<li><a href="%s">%s</a></li>' % (u(loc, "/industries"), esc(f_["all_industries"]))
    col_services = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/services/" + s), esc(t if loc == "en" else tf)) for s, t, tf in SERVICES[:6])
    col_services += '<li><a href="%s">%s</a></li>' % (u(loc, "/services"), esc(f_["all_services"]))
    col_company = ('<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>'
                   '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>'
                   '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>') % (
                   u(loc, "/about"), esc(f_["about"]), u(loc, "/careers"), esc(f_["careers"]),
                   u(loc, "/newsroom"), esc(f_["newsroom"]), u(loc, "/contact"), esc(f_["contact"]),
                   u(loc, "/get-started"), esc(f_["get_started"]), u(loc, "/partners"), esc(f_["partners"]),
                   u(loc, "/privacy"), esc(f_["privacy"]), u(loc, "/terms"), esc(f_["terms"]))
    col_resources = ('<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>%s') % (
                    u(loc, "/resources"), esc(ui["nav"]["resources"]),
                    u(loc, "/resources/glossary"), esc(f_["glossary"]),
                    "".join('<li><a href="%s">%s</a></li>' % (u(loc, h), esc(t)) for t, h in NEW_LINKS[loc]))
    other = "fr" if loc == "en" else "en"
    year = "2026"
    return f"""<footer class="footer">
 <div class="container">
  <div class="footer-grid">
   <div class="footer-brand">{logo_svg()}<p class="footer-brand-name">HARCH <span>SECURITY</span></p><p class="footer-tag">{esc(ui['topbar']['tagline'])}</p></div>
   <div class="footer-col"><p class="footer-h">{esc(f_['products'])}</p><ul>{col_products}</ul></div>
   <div class="footer-col"><p class="footer-h">{esc(f_['solutions'])}</p><ul>{col_solutions}</ul></div>
   <div class="footer-col"><p class="footer-h">{esc(f_['industries'])}</p><ul>{col_industries}</ul></div>
   <div class="footer-col"><p class="footer-h">{esc(f_['services'])}</p><ul>{col_services}</ul></div>
   <div class="footer-col"><p class="footer-h">{esc(f_['resources'])}</p><ul>{col_resources}</ul></div>
   <div class="footer-col"><p class="footer-h">{esc(f_['company'])}</p><ul>{col_company}</ul></div>
  </div>
  <div class="footer-legal">
   <p>&copy; {year} {esc(f_['rights'])}</p>
   <div class="footer-legal-links">
    <a href="{u(loc, '/privacy')}">{esc(f_['privacy'])}</a>
    <a href="{u(loc, '/terms')}">{esc(f_['terms'])}</a>
    <a class="lang-switch" href="{u(other)}" lang="{other}" hreflang="{other}">{esc(ui['lang_switch'])}</a>
   </div>
  </div>
 </div>
</footer>"""

def page(loc, path, title, desc, body, trail, is_home=False):
    head = _head(loc, path, title, desc)
    if trail:
        ld_items = []
        nm = {"en": "Home", "fr": "Accueil"}[loc]
        ld_items.append('{"@type":"ListItem","position":1,"name":"%s","item":"%s"}' % (nm, page_url(loc)))
        pos = 2
        for label, href in trail[:-1]:
            if not href:
                continue
            ld_items.append('{"@type":"ListItem","position":%d,"name":"%s","item":"%s"}' % (pos, esc(label), page_url(loc, href)))
            pos += 1
        last = trail[-1]
        ld_items.append('{"@type":"ListItem","position":%d,"name":"%s"}' % (pos, esc(last[0])))
        ldcrumb = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[%s]}</script>' % ",".join(ld_items)
        head = head.replace("</head>", ldcrumb + "\n</head>")
    ui = UI[loc]
    return f"""<!DOCTYPE html>
<html lang="{loc}">
{head}
<body>
<a class="skip" href="#main">{esc(ui['skip'])}</a>
{_topbar(loc, path)}
{_header(loc)}
<main id="main">
{breadcrumb(loc, trail) if trail else ''}
{body}
</main>
{_cta_band(loc)}
{_footer(loc)}
<script src="/assets/js/main.js" defer></script>
</body>
</html>"""

def cut(text, n=165):
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + "…"

def prose_sec(html_inner):
    return '<section class="section prose-sec"><div class="container">%s</div></section>' % html_inner

# ---------------------------------------------------------------------------
# Glossary data: existing 26 (verbatim from site_data_glossary.py) + new 18
# ---------------------------------------------------------------------------
def load_glossary():
    base_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site_data_glossary.py")
    ns = {}
    with open(base_file, encoding="utf-8") as f:
        exec(f.read(), ns)
    return ns["GLOSSARY"]

GLOSSARY = load_glossary() + DATA.NEW_TERMS
GBY = {g["slug"]: g for g in GLOSSARY}

# ---------------------------------------------------------------------------
# Renderers
# ---------------------------------------------------------------------------
def render_term(loc, g):
    d = g[loc]; ui = UI[loc]
    body = hero(loc, "Glossary" if loc == "en" else "Glossaire",
                ui["sections"]["what_is"].format(t=d["term"]), None,
                u(loc, "/get-started"), ui["buttons"]["demo"],
                u(loc, "/resources/glossary"), ui["buttons"]["see_all_glossary"])
    body += prose_sec('<div class="prose"><p>%s</p><h2>%s</h2><p>%s</p></div>' % (
        esc(d["definition"]), esc(ui["sections"]["why_matters"]), esc(d["why"])))
    rel = [(u(loc, "/resources/glossary/" + GBY[r]["slug"]), GBY[r][loc]["term"], GBY[r][loc]["category"])
           for r in g["related"] if r in GBY]
    if rel:
        body += section(ui["sections"]["related_terms"], link_cards(rel), cls="alt")
    return page(loc, "/resources/glossary/" + g["slug"], d["term"] + TAIL,
                cut(d["definition"] + " " + d["why"]),
                body, [(ui["nav"]["resources"], "/resources"), (ui["footer"]["glossary"], "/resources/glossary"), (d["term"], None)])

def render_glossary_index(loc):
    ui = UI[loc]
    body = hero(loc, ui["nav"]["resources"], ui["footer"]["glossary"],
                "Plain definitions of the terms this industry runs on." if loc == "en" else "Des définitions claires des termes sur lesquels tourne cette industrie.",
                u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/resources"), ui["nav"]["resources"])
    items = []
    for g in GLOSSARY:
        items.append('<article class="term-card"><a href="%s"><span class="badge">%s</span><h3>%s</h3><p>%s</p></a></article>' % (
            u(loc, "/resources/glossary/" + g["slug"]), esc(g[loc]["category"]), esc(g[loc]["term"]), cut(g[loc]["definition"], 110)))
    body += '<section class="section tight"><div class="container"><div class="term-grid">%s</div></div></section>' % "".join(items)
    return page(loc, "/resources/glossary", ui["footer"]["glossary"] + TAIL,
                "Cybersecurity glossary: Zero Trust, SASE, SSE, ZTNA, NGFW, WAF, EDR, XDR, SIEM, SOAR, CSPM, CNAPP and more." if loc == "en" else "Glossaire de la cybersécurité : Zero Trust, SASE, SSE, ZTNA, NGFW, WAF, EDR, XDR, SIEM, SOAR, CSPM, CNAPP et plus.",
                body, [(ui["nav"]["resources"], "/resources"), (ui["footer"]["glossary"], "/resources/glossary")])

RES_HUB = {
 "en": dict(
   claim="Reference material: the glossary the industry runs on, practical guides, and how to start.",
   desc="Security reference resources: the cybersecurity glossary, blog, pricing, support and compliance guides.",
   cards=[
     ("/resources/glossary", "Cybersecurity glossary", "Plain definitions of 44 core terms — Zero Trust, SASE, XDR, CNAPP and the rest."),
     ("/blog", "Blog", "Field notes on security that holds — architecture, operations and honest engineering."),
     ("/compliance", "Compliance", "Frameworks as security requirements — mapped, evidenced, auditable."),
     ("/pricing", "Pricing", "How engagements are shaped, what drives cost, and how buying works."),
     ("/support", "Support", "How to reach us, and how an issue moves — from first signal to closed incident."),
     ("/get-started", "Get started", "Experience the program before committing — on your terms."),
   ]),
 "fr": dict(
   claim="Matériel de référence : le glossaire sur lequel tourne cette industrie, des guides pratiques, et comment démarrer.",
   desc="Ressources de référence sécurité : le glossaire de la cybersécurité, le blog, les offres, l'assistance et la conformité.",
   cards=[
     ("/resources/glossary", "Glossaire de la cybersécurité", "Des définitions claires de 44 termes clés — Zero Trust, SASE, XDR, CNAPP et les autres."),
     ("/blog", "Blog", "Notes de terrain sur une sécurité qui tient — architecture, opérations et ingénierie honnête."),
     ("/compliance", "Conformité et réglementations", "Les référentiels comme exigences de sécurité — cartographiés, prouvés, auditables."),
     ("/pricing", "Offres et tarification", "La forme des engagements, ce qui façonne le coût, et le déroulé de l'achat."),
     ("/support", "Assistance", "Comment nous joindre, et comment une affaire avance — du premier signal à l'incident clos."),
     ("/get-started", "Démarrer", "Faites l'expérience du programme avant de vous engager — à vos conditions."),
   ]),
}

def render_resources_hub(loc):
    ui = UI[loc]; h = RES_HUB[loc]
    body = hero(loc, ui["nav"]["resources"], ui["nav"]["resources"], h["claim"],
                u(loc, "/resources/glossary"), ui["footer"]["glossary"], u(loc, "/contact"), ui["buttons"]["contact"])
    lc = [(u(loc, p), t, d) for p, t, d in h["cards"]]
    body += section("Explore" if loc == "en" else "Explorer", link_cards(lc))
    chips = ['<a class="term-chip" href="%s">%s</a>' % (u(loc, "/resources/glossary/" + g["slug"]), esc(g[loc]["term"])) for g in GLOSSARY]
    body += section(ui["footer"]["glossary"], '<div class="term-chips">%s</div>' % "".join(chips), cls="alt")
    return page(loc, "/resources", ui["nav"]["resources"] + TAIL, h["desc"],
                body, [(ui["nav"]["resources"], "/resources")])

def render_pricing(loc):
    d = DATA.PRICING[loc]; ui = UI[loc]
    eyebrow = "Pricing" if loc == "en" else "Tarification"
    models_title = "Engagement models" if loc == "en" else "Modèles d'engagement"
    body = hero(loc, eyebrow, d["title"], d["claim"], u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/contact"), ui["buttons"]["contact"])
    body += prose_sec('<div class="prose"><p>%s</p></div>' % esc(d["intro"]))
    body += section(models_title, cards(d["models"]))
    body += section(d["drivers_title"], list_block(d["drivers"]), cls="alt")
    body += section(d["steps_title"], list_block(d["steps"]))
    body += section(ui["sections"]["faq"], faq(d["faq"]), cls="alt")
    return page(loc, "/pricing", d["title"] + TAIL, cut(d["claim"] + " " + d["intro"]),
                body, [(d["title"], None)])

def render_support(loc):
    d = DATA.SUPPORT[loc]; ui = UI[loc]
    eyebrow = "Support" if loc == "en" else "Assistance"
    channels = "Channels" if loc == "en" else "Canaux"
    body = hero(loc, eyebrow, d["title"], d["claim"], u(loc, "/contact"), ui["buttons"]["contact"],
                u(loc, "/services/incident-response"), ui["topbar"]["incident"])
    body += prose_sec('<div class="prose"><p>%s</p></div>' % esc(d["intro"]))
    body += section(channels, cards(d["cards"]))
    body += section(d["list_title"], list_block(d["items"]), cls="alt")
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    return page(loc, "/support", d["title"] + TAIL, cut(d["claim"] + " " + d["intro"]),
                body, [(d["title"], None)])

def render_compliance(loc):
    d = DATA.COMPLIANCE[loc]; ui = UI[loc]
    eyebrow = "Compliance" if loc == "en" else "Conformité"
    frameworks_title = "Frameworks" if loc == "en" else "Référentiels"
    body = hero(loc, eyebrow, d["title"], d["claim"], u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/contact"), ui["buttons"]["contact"])
    body += prose_sec('<div class="prose"><p>%s</p></div>' % esc(d["intro"]))
    body += section(frameworks_title, cards(d["frameworks"]))
    body += section(d["help_title"], list_block(d["help"]), cls="alt")
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    return page(loc, "/compliance", d["title"] + TAIL, cut(d["claim"] + " " + d["intro"]),
                body, [(d["title"], None)])

def render_blog_hub(loc):
    ui = UI[loc]; h = DATA.BLOG_HUB[loc]
    eyebrow = "Blog"
    lc = [(u(loc, "/blog/" + p["slug"]), p[loc]["title"], p[loc]["claim"]) for p in DATA.POSTS]
    body = hero(loc, eyebrow, h["title"], h["claim"], u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/contact"), ui["buttons"]["contact"])
    body += section("Latest articles" if loc == "en" else "Derniers articles", link_cards(lc))
    about = ("Educational notes from the Harch Security team — architecture and operations, written to be useful without being shouted." if loc == "en"
             else "Des notes éducatives de l'équipe Harch Security — architecture et opérations, écrites pour être utiles sans être hurlées.")
    body += prose_sec('<div class="prose"><p>%s</p></div>' % esc(about))
    return page(loc, "/blog", h["title"] + TAIL,
                "Harch Security blog: Zero Trust, ransomware defense, security architecture and operations." if loc == "en" else "Blog Harch Security : Zero Trust, défense contre le ransomware, architecture et opérations de sécurité.",
                body, [(h["title"], "/blog")])

def render_blog_post(loc, p):
    ui = UI[loc]; d = p[loc]
    eyebrow = "Blog"
    date_label = ("29 November 2026" if loc == "en" else "29 novembre 2026") + " — Harch Security"
    body = hero(loc, eyebrow, d["title"], d["claim"], u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/blog"), ui["buttons"]["view_all"])
    inner = ['<p><em>%s</em></p><p>%s</p>' % (esc(date_label), esc(d["intro"]))]
    for t, x in d["sections"]:
        inner.append('<h2>%s</h2><p>%s</p>' % (esc(t), esc(x)))
    inner.append('<p>%s</p>' % esc(d["close"]))
    body += prose_sec('<div class="prose">%s</div>' % "".join(inner))
    rel = [(u(loc, path), t_en if loc == "en" else t_fr, d_en if loc == "en" else d_fr)
           for path, t_en, t_fr, d_en, d_fr in DATA.POST_RELATED[p["slug"]]]
    body += section("Related" if loc == "en" else "À lire aussi", link_cards(rel), cls="alt")
    return page(loc, "/blog/" + p["slug"], d["title"] + TAIL, cut(d["claim"] + " " + d["intro"]),
                body, [("Blog", "/blog"), (d["title"], None)])

# ---------------------------------------------------------------------------
# Sitemap + URL inventory
# ---------------------------------------------------------------------------
EXISTING_PATHS = [""] + [
 "/products",
 "/products/network-security", "/products/sase-zero-trust", "/products/endpoint-xdr",
 "/products/security-operations", "/products/cloud-security", "/products/identity-security",
 "/products/ai-security",
] + ["/products/" + p["slug"] for p in PRODUCTS] + [
 "/solutions",
] + ["/solutions/" + s for s, _, _ in SOLUTIONS] + [
 "/industries",
] + ["/industries/" + s for s, _, _ in INDUSTRIES] + [
 "/services",
] + ["/services/" + s for s, _, _ in SERVICES] + [
 "/resources", "/resources/glossary",
] + ["/resources/glossary/" + g["slug"] for g in GLOSSARY if g not in DATA.NEW_TERMS] + [
 "/partners",
] + ["/partners/" + s for s, _, _ in PARTNERS] + [
 "/about", "/careers", "/newsroom", "/contact", "/privacy", "/terms", "/get-started",
]
NEW_PATHS = ["/resources/glossary/" + g["slug"] for g in DATA.NEW_TERMS] + ["/pricing", "/support", "/compliance", "/blog"] + ["/blog/" + p["slug"] for p in DATA.POSTS]
ALL_PATHS = sorted(set(EXISTING_PATHS + NEW_PATHS))

PRIO = {"": "1.0", "/products": "0.9", "/solutions": "0.9", "/industries": "0.9",
        "/services": "0.9", "/resources": "0.9", "/get-started": "0.9", "/pricing": "0.9",
        "/blog": "0.8", "/support": "0.8", "/compliance": "0.8", "/resources/glossary": "0.8",
        "/privacy": "0.3", "/terms": "0.3"}

def prio_for(path):
    if path in PRIO:
        return PRIO[path]
    if path.startswith("/resources/glossary/"):
        return "0.7"
    if path.startswith("/blog/"):
        return "0.6"
    if path.startswith("/partners/"):
        return "0.7"
    return "0.8"

def build_sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path in ALL_PATHS:
        en = page_url("en", path); fr = page_url("fr", path)
        for loc in ("en", "fr"):
            out.append(" <url>")
            out.append("  <loc>%s</loc>" % (en if loc == "en" else fr))
            out.append('  <xhtml:link rel="alternate" hreflang="en" href="%s"/>' % en)
            out.append('  <xhtml:link rel="alternate" hreflang="fr" href="%s"/>' % fr)
            out.append('  <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % en)
            out.append("  <lastmod>%s</lastmod>" % TODAY)
            out.append("  <changefreq>weekly</changefreq>")
            out.append("  <priority>%s</priority>" % prio_for(path))
            out.append(" </url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"

# ---------------------------------------------------------------------------
# Repo source files to push
# ---------------------------------------------------------------------------
def build_repo_sources():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "hx_data.py"), encoding="utf-8") as f:
        hx_text = f.read()
    with open(os.path.join(here, "site_data_glossary.py"), encoding="utf-8") as f:
        base_text = f.read()
    m = re.search(r"NEW_TERMS = \[\n(.*?)\n\]\n", hx_text, re.S)
    terms_text = m.group(1)
    glossary_repo = base_text.rstrip()
    assert glossary_repo.endswith("]")
    glossary_repo = glossary_repo[:-1].rstrip() + "\n" + terms_text + "\n]\n"
    m2 = re.search(r"\n# -+\n# Pricing page.*", hx_text, re.S)
    sections_text = m2.group(0)
    sections_repo = ('# -*- coding: utf-8 -*-\n'
                     '"""Harch Security — v4 sections: pricing, support, compliance, blog.\n\n'
                     'Consumed by build_site.py renderers. No invented facts, prices,\n'
                     'customers or certifications anywhere in this module.\n"""\n\n'
                     + sections_text.replace("\n# " + "-" * 75 + "\n# Pricing page (no invented figures — scope-driven engagement models)\n# " + "-" * 75 + "\n",
                                              "\n# " + "-" * 75 + "\n# Pricing (scope-driven engagement models — no published figures)\n# " + "-" * 75 + "\n", 1))
    return glossary_repo, sections_repo

# ---------------------------------------------------------------------------
# Build + QA
# ---------------------------------------------------------------------------
def W(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(SRC, exist_ok=True)
    written = []
    for loc in ("en", "fr"):
        W("%s/resources/glossary.html" % loc, render_glossary_index(loc)); written.append("%s/resources/glossary.html" % loc)
        W("%s/resources.html" % loc, render_resources_hub(loc)); written.append("%s/resources.html" % loc)
        for g in DATA.NEW_TERMS:
            W("%s/resources/glossary/%s.html" % (loc, g["slug"]), render_term(loc, g)); written.append("%s/resources/glossary/%s.html" % (loc, g["slug"]))
        W("%s/pricing.html" % loc, render_pricing(loc)); written.append("%s/pricing.html" % loc)
        W("%s/support.html" % loc, render_support(loc)); written.append("%s/support.html" % loc)
        W("%s/compliance.html" % loc, render_compliance(loc)); written.append("%s/compliance.html" % loc)
        W("%s/blog.html" % loc, render_blog_hub(loc)); written.append("%s/blog.html" % loc)
        for p in DATA.POSTS:
            W("%s/blog/%s.html" % (loc, p["slug"]), render_blog_post(loc, p)); written.append("%s/blog/%s.html" % (loc, p["slug"]))
    W("sitemap.xml", build_sitemap()); written.append("sitemap.xml")

    glossary_repo, sections_repo = build_repo_sources()
    with open(os.path.join(SRC, "site_data_glossary.py"), "w", encoding="utf-8") as f:
        f.write(glossary_repo)
    with open(os.path.join(SRC, "site_data_sections.py"), "w", encoding="utf-8") as f:
        f.write(sections_repo)

    # ---- QA ----
    known = set()
    for loc in ("en", "fr"):
        for p in ALL_PATHS:
            known.add(u(loc, p))
    errors = []
    for rel in written:
        if rel == "sitemap.xml":
            continue
        with open(os.path.join(OUT, rel), encoding="utf-8") as f:
            html = f.read()
        if not html.startswith("<!DOCTYPE html>"):
            errors.append("%s: bad doctype" % rel)
        for pat in ("/ensolutions/", "/enindustries/", "/enservices/", "/enpartners/",
                    "/frsolutions/", "/frindustries/", "/frservices/", "/frpartners/"):
            if pat in html:
                errors.append("%s: legacy broken nav pattern %s" % (rel, pat))
        if 'hreflang="fr"' not in html or 'hreflang="en"' not in html:
            errors.append("%s: missing hreflang" % rel)
        for href in re.findall(r'href="(/(?:en|fr)/[^"#]*)"', html):
            if href not in known:
                errors.append("%s: unknown link %s" % (rel, href))
        # every product mega link must point to its own slug
        for m in re.finditer(r'<a href="(/(?:en|fr)/products/([^"]+))">([^<]+)</a>', html):
            href, slug, text = m.group(1), m.group(2), m.group(3)
            if slug == "ai-spm" and "AI-SPM" not in text and "AI Security Posture" not in text:
                errors.append("%s: product link collapsed to ai-spm: %s" % (rel, text))
    with open(os.path.join(OUT, "sitemap.xml"), encoding="utf-8") as f:
        sm = f.read()
    import xml.etree.ElementTree as ET
    ET.fromstring(sm)
    locs = sm.count("<loc>")
    print("pages written: %d" % len(written))
    print("glossary terms total: %d (26 existing + %d new)" % (len(GLOSSARY), len(DATA.NEW_TERMS)))
    print("sitemap URLs: %d (expect %d)" % (locs, len(ALL_PATHS) * 2))
    print("repo sources written to %s" % SRC)
    if errors:
        print("QA ERRORS (%d):" % len(errors))
        for e in errors[:40]:
            print("  -", e)
        sys.exit(1)
    print("QA: all checks passed.")

if __name__ == "__main__":
    main()
