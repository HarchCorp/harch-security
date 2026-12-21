# -*- coding: utf-8 -*-
"""Harch Security — HTML layout templates and shared components.

v21 design system “Basalte”: warm near-black #0c0c0c + bone #eee9e5 rhythm,
periwinkle var(--aur, #f3f1ec) accent with sage #71865d data tones (acid yellow retired),
Figtree + IBM Plex Mono, fixed 16px rem scale (sentence-case headlines),
■ mono eyebrows, split-cell buttons, hairline feature lists, floating pill
nav, “Prisme” gradient-orbit logo, aurora animated backdrops. No footage,
no ticker, no console chrome: editorial restraint, market-leader grade.
"""

import html as _html
import itertools
import os
import site_data_core as C
import site_data_products1 as P1
import site_data_products2 as P2
import site_data_solutions as SOL
import site_data_services as SRV
import site_data_misc as M

PRODUCTS = P1.PRODUCTS + P2.PRODUCTS2
GROUPS = P1.GROUPS
SOLUTIONS = SOL.SOLUTIONS
INDUSTRIES = SOL.INDUSTRIES
SERVICES = SRV.SERVICES
GLOSSARY = __import__("site_data_glossary").GLOSSARY

D = C.SITE["domain"]
LOC_LABEL = {"en": "English", "fr": "Français"}
OG_LOCALE = {"en": "en_US", "fr": "fr_FR"}

# ---------------------------------------------------------------------------
def esc(s):
    return _html.escape(s, quote=True)

# ---------------------------------------------------------------------------
ICONS = {
 "shield": '<path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6z"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 2.5 15.4 0 18-2.5-2.6-2.5-15.4 0-18"/>',
 "cloud": '<path d="M7 18a4 4 0 010-8 5.5 5.5 0 0110.6 1.6A3.5 3.5 0 0117 18z"/>',
 "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 4l3 3M13 7l3 3"/>',
 "monitor": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M9 20h6M12 16v4"/>',
 "radar": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 12l6-6"/>',
 "waves": '<path d="M2 10c2.7-3.4 5.3-3.4 8 0s5.3 3.4 8 0"/><path d="M2 15c2.7-3.4 5.3-3.4 8 0s5.3 3.4 8 0"/>',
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

# ---------------------------------------------------------------------------
# Brand mark — v21 “Prisme”: gradient orbit + sheared H monogram + node diamond.
# Abstract mark — no letters. Sonar waves + dashed orbit + scene-tinted node.
import itertools as _it
import math as _math

_logo_seq = _it.count(1)

def logo_svg(cls="logo-mark", dark=True, small=False):
    """« Lattice-Dots H » mark (chantier 56) — a 3×3 lattice of nine dots
    where the letter H is drawn only by light: the seven dots forming the
    two verticals and the crossbar are bright ivory, the two dots outside
    the letter (top-centre, bottom-centre) stay faint. Tailscale-style
    dot-grid language applied to the lattice geometry ML-KEM/ML-DSA
    compute over. The dots breathe in a calm wave via CSS (.sig-*)."""
    next(_logo_seq)
    return (
        '<svg class="%(c)s sig-mark" viewBox="0 0 32 32" fill="none" aria-hidden="true">'
        # faint lattice — the two dots the letter does not use
        '<g class="sig-dim" fill="currentColor">'
        '<circle cx="16" cy="7" r="1.7"/><circle cx="16" cy="25" r="1.7"/>'
        '</g>'
        # the H, written in light — order = the breathing wave:
        # left stem top→bottom, crossbar, right stem bottom→top
        '<g class="sig-h" fill="currentColor">'
        '<circle cx="7" cy="7" r="2.8"/>'
        '<circle cx="7" cy="16" r="2.8"/>'
        '<circle cx="7" cy="25" r="2.8"/>'
        '<circle cx="16" cy="16" r="2.8"/>'
        '<circle cx="25" cy="25" r="2.8"/>'
        '<circle cx="25" cy="16" r="2.8"/>'
        '<circle cx="25" cy="7" r="2.8"/>'
        '</g>'
        '</svg>') % {"c": cls}

# ---------------------------------------------------------------------------
def _clip_desc(desc, hard=165):
    """SEO : Google tronque ~155-165 chars. Coupe à la dernière frontière de
    mot sous la limite ; préserve les descriptions courtes telles quelles."""
    d = " ".join(desc.split())
    if len(d) <= hard:
        return d
    cut = d[:hard]
    # prefer cutting at sentence boundary, then word boundary
    for sep in (". ", "— ", " — ", " "):
        i = cut.rfind(sep)
        if i > hard - 60:  # only use a boundary close to the limit
            return cut[:i].rstrip(" .—-")
    return cut.rstrip()

def _head(loc, path, title, desc):
    en = page_url("en", path); fr = page_url("fr", path); cur = page_url(loc, path)
    desc = _clip_desc(desc)
    # SEO : lever la collision produit ↔ glossaire (SIEM/SOAR portent le même
    # nom) — le glossaire précise son rôle de page de définition.
    if path.startswith("/resources/glossary/") and "|" not in title:
        head_term = title.split(" — ")[0]
        tail = "definition | Harch Security" if loc == "en" else "définition | Harch Security"
        title = "%s — %s" % (head_term, tail)
    if "|" not in title:
        title = "%s | Harch Security" % title
    return f"""<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>/* CHANTIER 100 (restart) : thème persistant, AVANT le premier rendu
     (zéro flash). Défaut PAPIER (le nouveau système) ; le mode sombre est
     l'option explicite de l'utilisateur, mémorisée. */
(function(){{try{{
  if(localStorage.getItem('harch-theme')==='dark')
    document.documentElement.setAttribute('data-theme','dark');
}}catch(e){{}}}})();</script>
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
<meta property="og:image" content="{D}/assets/og-default.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Harch Security — post-quantum cryptography, engineered end to end">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:locale" content="{OG_LOCALE[loc]}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/Archivo-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/SpaceGrotesk-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<meta name="theme-color" content="#f6f4ef">
<link rel="stylesheet" href="/assets/css/main.css">
</head>"""

# ---------------------------------------------------------------------------
STRINGS = {
 "fr": {
  "topbar_support": "Assistance",
  "topbar_email": "amine@harchcorp.com",
  "cta_card1_t": "Demander une démo",
  "cta_card1_d": "Décrivez-nous votre environnement et vos priorités. Nous les traduisons en contrôles concrets.",
  "cta_card2_t": "Bénéficier d'une recommandation",
  "cta_card2_d": "Un accompagnement pour choisir les bons contrôles, sans présupposer d'outils.",
  "cta_card2_l": "Voir les solutions",
  "cta_card3_t": "Parler à un expert",
  "cta_card3_d": "Une question d'architecture ou un incident en cours ? Écrivez-nous directement.",
  "cta_card3_l": "Nous contacter",
  "promo1_b": "Guide",
  "promo1_t": "Zero Trust : cinq phases qui comptent vraiment",
  "promo1_l": "Lire l'article",
  "promo2_b": "Référence",
  "promo2_t": "Glossaire de la cybersécurité",
  "promo2_d": "44 termes de référence, définis clairement.",
  "promo2_l": "Parcourir le glossaire",
 },
 "en": {
  "topbar_support": "Support",
  "topbar_email": "amine@harchcorp.com",
  "cta_card1_t": "Request a demo",
  "cta_card1_d": "Describe your environment and priorities. We turn them into concrete controls.",
  "cta_card2_t": "Get a recommendation",
  "cta_card2_d": "Guidance to pick the right controls, without assuming any tooling.",
  "cta_card2_l": "See the solutions",
  "cta_card3_t": "Talk to an expert",
  "cta_card3_d": "An architecture question or a live incident? Write to us directly.",
  "cta_card3_l": "Contact us",
  "promo1_b": "Guide",
  "promo1_t": "Zero Trust: five phases that actually matter",
  "promo1_l": "Read the article",
  "promo2_b": "Reference",
  "promo2_t": "Cybersecurity glossary",
  "promo2_d": "44 reference terms, clearly defined.",
  "promo2_l": "Browse the glossary",
 },
}

# ---------------------------------------------------------------------------
def _mega_col(items, loc, prefix=""):
    return "\n".join(
        '<li><a href="%s">%s</a></li>' % (
            u(loc, ("/%s/%s" % (prefix, it)) if prefix else ("/" + it)), esc(label))
        for label, it in items)

_CARET = '<svg class="nav-caret" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5"/></svg>'

def _nav(loc, path=""):
    ui = C.UI[loc]
    prods_by_group = {}
    for p in PRODUCTS:
        prods_by_group.setdefault(p["group"], []).append(p)
    # Products mega — v23 pass 13 (SCR-003) : liste des domaines à gauche
    # (premier = surligné actif) + panneau descriptif à droite (intro, produits,
    # « Know more ») — anatomy du menu ouvert du référent.
    MEGA_PANEL_DESC = {
        "network-security": ("Perimeter, transport and application-layer controls.", "Contrôles de périmètre, transport et applicatifs."),
        "sase-zero-trust": ("Cloud-delivered access that follows every user and session.", "Un accès délivré depuis le cloud, pour chaque utilisateur et session."),
        "endpoint-xdr": ("Prevention and cross-layer response on every endpoint.", "Prévention et réponse multicouche sur chaque terminal."),
        "security-operations": ("Detection and response operations that are measured.", "Des opérations de détection et de réponse qui se mesurent."),
        "cloud-security": ("Posture, workloads and entitlements across cloud estates.", "Posture, charges et droits sur l'ensemble du cloud."),
        "identity-security": ("Human and machine identity as the control plane.", "Les identités humaines et machine comme plan de contrôle."),
        "ai-security": ("Governance and runtime defense for secure AI adoption.", "Gouvernance et défense à l'exécution pour l'IA."),
    }
    list_items = []
    for gi, gslug in enumerate(GROUPS):
        gname = GROUPS[gslug][0 if loc == "en" else 1]
        n = len(prods_by_group.get(gslug, []))
        list_items.append(
            '<li class="%s"><a href="%s">%s<span class="mega-n">%d</span></a></li>' % (
                " is-active" if gi == 0 else "",
                u(loc, "/products/" + gslug), esc(gname), n))
    g0 = list(GROUPS)[0]
    g0_name = GROUPS[g0][0 if loc == "en" else 1]
    g0_desc = MEGA_PANEL_DESC.get(g0, ("", ""))[0 if loc == "en" else 1]
    g0_prods = prods_by_group.get(g0, [])[:3]
    know = ("Know more" if loc == "en" else "En savoir plus")
    panel_rows = "".join(
        '<li><a href="%s">%s</a></li>' % (u(loc, "/products/" + p["slug"]), esc(p[loc]["title"]))
        for p in g0_prods)
    panel = ('<div class="mega-panel">'
             '<p class="mega-panel-h">%s</p>'
             '<p class="mega-panel-d">%s</p>'
             '<ul class="mega-panel-prods">%s</ul>'
             '<a class="mega-panel-more" href="%s">%s<span aria-hidden="true">↘</span></a>'
             '</div>') % (
        esc(g0_name), esc(g0_desc), panel_rows,
        u(loc, "/products/" + g0), esc(know))
    all_label = ui["footer"]["all_products"]
    # v25 (master §5.1a, audit §2.2.8) : Post-Quantum = l'entrée CANONIQUE de la
    # branche Cryptographic Intelligence — le mega Products n'exporte plus
    # qu'un lien « the specialized branch ↗ » vers la MÊME destination (/pqc),
    # jamais deux libellés pour la même chose ; plus de double flèche ↗↘
    # indiscernable (§2.2.9) : le bandeau garde l'A–Z à gauche, UNE action ↗ à
    # droite (§5.1d).
    if loc == "fr":
        branch_l = "La branche spécialisée"
    else:
        branch_l = "The specialized branch"
    all_row = ('<div class="mega-all"><a class="mega-all-main" href="%s">%s</a>'
               '<a href="%s">%s <span aria-hidden="true">↗</span></a></div>') % (
        u(loc, "/products"), esc(all_label),
        u(loc, "/pqc"), esc(branch_l))
    products_mega = ('<div class="mega mega-prod">'
                     '<div class="mega-split"><ul class="mega-list">%s</ul>%s</div>'
                     '%s</div>') % ("".join(list_items), panel, all_row)

    # Solutions mega — two columns + closing band
    sol_links = [(s[loc]["title"], s["slug"]) for s in SOLUTIONS]
    ind_links = [(i[loc]["title"], i["slug"]) for i in INDUSTRIES]
    sol_all = ('<div class="mega-all"><a class="mega-all-main" href="%s">%s</a>'
               '<a href="%s">%s</a></div>') % (
        u(loc, "/solutions"), esc(ui["footer"]["all_solutions"]),
        u(loc, "/industries"), esc(ui["footer"]["all_industries"]))
    solutions_mega = (
        '<div class="mega mega-two"><div class="mega-cols">'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s<li><a href="%s">%s</a></li></ul></div>'
        '</div>%s</div>') % (
        esc(ui["nav"]["solutions"]), _mega_col(sol_links, loc, "solutions"),
        esc(ui["nav"]["industries"]), _mega_col(ind_links, loc, "industries"),
        u(loc, "/industries"), esc(ui["buttons"]["see_all_industries"]),
        sol_all)

    # Services mega — chantier 69 (B2, DIRECTION-68 §4) : Services réintègre le
    # header en 4e position (l'entrée avait été retirée au 55, laissant /services
    # orpheline de navigation — bloquant B2 de l'audit 67). Une seule profondeur,
    # ≤ 6 + 1 liens : les modèles d'engagement réels.
    if loc == "fr":
        s1h = "Modèles d'engagement"
        s1 = [("Les dix modèles, l'objet de chacun", "services"), ("Évaluation PQC — tarifs publiés", "pqc-assessment"), ("Scan TLS gratuit", "pqc-scan"), ("Audit et conformité", "compliance")]
        s2h = "Travailler avec nous"
        s2 = [("La méthode d'intervention", "method"), ("Demander un contact", "contact")]
        s_all = "Tous les services"
    else:
        s1h = "Engagement models"
        s1 = [("The ten models, what each is for", "services"), ("PQC assessment — published fees", "pqc-assessment"), ("Free TLS scan", "pqc-scan"), ("Audit and compliance", "compliance")]
        s2h = "Working with us"
        s2 = [("The engagement method", "method"), ("Request a conversation", "contact")]
        s_all = "All services"
    services_mega = (
        '<div class="mega mega-two"><div class="mega-cols">'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '</div><div class="mega-all"><a class="mega-all-main" href="%s">%s</a></div></div>') % (
        esc(s1h), "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/" + p), esc(l)) for l, p in s1),
        esc(s2h), "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/" + p), esc(l)) for l, p in s2),
        u(loc, "/services"), esc(s_all))
    # Resources mega
    if loc == "fr":
        r1h = "Apprendre"; r1 = [("Ressources", "resources"), ("Glossaire de la cybersécurité", "resources/glossary"), ("Préparation post-quantique — le centre", "pqc"), ("Blog", "blog"), ("Intelligence cryptographique", "crypto-intelligence")]
        r2h = "Offres & entreprise"
        r2 = [("Services", "services"), ("Offres et modèles d'engagement", "pricing"), ("Évaluation PQC — tarifs publiés", "pqc-assessment"), ("Scan TLS gratuit", "pqc-scan"), ("Méthode d'intervention", "method"), ("Assistance", "support"), ("Conformité", "compliance"), ("Démarrer", "get-started")]
    else:
        r1h = "Learn"; r1 = [("Resources", "resources"), ("Cybersecurity glossary", "resources/glossary"), ("Post-quantum readiness — the center", "pqc"), ("Blog", "blog"), ("Cryptographic Intelligence", "crypto-intelligence")]
        r2h = "Plans & company"
        r2 = [("Services", "services"), ("Pricing and engagement models", "pricing"), ("PQC assessment — published fees", "pqc-assessment"), ("Free TLS scan", "pqc-scan"), ("Engagement method", "method"), ("Support", "support"), ("Compliance", "compliance"), ("Get started", "get-started")]
    resources_mega = (
        '<div class="mega mega-two"><div class="mega-cols">'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '</div></div>') % (
        esc(r1h), "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/" + p), esc(l)) for l, p in r1),
        esc(r2h), "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/" + p), esc(l)) for l, p in r2))

    # Post-quantum mega — chantier 55 : la branche passe en tête de navigation.
    # Deux colonnes (Apprendre / Agir) + bande de fermeture vers le centre et
    # la branche, sur le modèle des autres méga (SCR-003).
    if loc == "fr":
        q1h = "Apprendre"
        q1 = [("Normes NIST — FIPS 203, 204, 205", "pqc/standards"), ("Calendrier de la migration", "pqc/timeline"), ("Les algorithmes, en détail", "pqc/algorithms"), ("Cryptanalyse par IA — ce qui a changé", "pqc/ai"), ("Réglementation et échéances", "pqc/regulatory"), ("Questions fréquentes", "pqc/faq")]
        q2h = "Agir"
        q2 = [("Scan TLS gratuit", "pqc-scan"), ("Évaluation PQC — tarifs publiés", "pqc-assessment"), ("Feuille de route de migration", "pqc/roadmap"), ("Laboratoire TLS pas à pas", "pqc/tutorial"), ("Cloud, comparés", "pqc/cloud")]
        q_all = "Le centre de connaissances"; q_sec = "Intelligence cryptographique"
    else:
        q1h = "Learn"
        q1 = [("NIST standards — FIPS 203, 204, 205", "pqc/standards"), ("The migration timeline", "pqc/timeline"), ("Inside the algorithms", "pqc/algorithms"), ("AI cryptanalysis — what changed", "pqc/ai"), ("Regulation and deadlines", "pqc/regulatory"), ("Frequently asked questions", "pqc/faq")]
        q2h = "Act"
        q2 = [("Free TLS scan", "pqc-scan"), ("PQC assessment — published fees", "pqc-assessment"), ("Migration roadmap", "pqc/roadmap"), ("A TLS lab, step by step", "pqc/tutorial"), ("Clouds, compared", "pqc/cloud")]
        q_all = "The knowledge center"; q_sec = "Cryptographic Intelligence"
    # v25 (§5.1a/d) : Post-Quantum est l'entrée canonique de la branche — le
    # bandeau du mega PQC porte l'action UNIQUE du centre (plus de second
    # lien ↗ vers /crypto-intelligence : deux sémantiques pour la même
    # entrée, l'incohérence mesurée à l'audit §2.2.8).
    q_band = ('<div class="mega-all"><a class="mega-all-main" href="%s">%s</a></div>') % (
        u(loc, "/pqc"), esc(q_all))
    pqc_mega = (
        '<div class="mega mega-two"><div class="mega-cols">'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '</div>%s</div>') % (
        esc(q1h), "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/" + p), esc(l)) for l, p in q1),
        esc(q2h), "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/" + p), esc(l)) for l, p in q2),
        q_band)

    # Partners mega
    part_links = [(p[loc]["title"], p["slug"]) for p in M.PARTNERS]
    partners_mega = '<div class="mega"><div class="mega-cols"><div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div></div></div>' % (
        esc(ui["nav"]["partners"]), _mega_col(part_links, loc, "partners"))

    # Company mega — reference IA: company visible in the main nav
    # Chantier 111 — les pages structurelles A→Z entrent dans la navigation :
    # Trust center, Leadership et Press kit dans la colonne Entreprise.
    f = ui["footer"]
    if loc == "fr":
        _trust_l, _lead_l, _press_l = "Centre de confiance", "Direction", "Salle de presse & kit"
    else:
        _trust_l, _lead_l, _press_l = "Trust center", "Leadership", "Press & press kit"
    comp_links = [(f["about"], "about"), (_lead_l, "leadership"), (f["careers"], "careers"),
                 (_trust_l, "trust"), (f["newsroom"], "newsroom"), (_press_l, "press"),
                 (f["contact"], "contact")]
    comp_mega = (
        '<div class="mega mega-two"><div class="mega-cols">'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '</div></div>') % (
        esc(f["company"]),
        "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/" + p), esc(l)) for l, p in comp_links),
        ("Plans & company" if loc == "en" else "Offres & entreprise"),
        "".join('<li><a href="%s">%s</a></li>' % (
            u(loc, "/" + p), esc(l)) for l, p in (
            [("Get started" if loc == "en" else "Démarrer", "get-started"),
             (("Pricing" if loc == "en" else "Tarifs"), "pricing"),
             (("Support" if loc == "en" else "Assistance"), "support"),
             (("FAQ" if loc == "en" else "FAQ"), "faq"),
             (("Documentation" if loc == "en" else "Documentation"), "docs"),
             (("Changelog" if loc == "en" else "Changelog"), "changelog"),
             (f["privacy"], "privacy"), (f["terms"], "terms")])))

    # v23 pass 9 (SCR-004/006) : navbar référence = liens simples.
    # Chantier 55 : Post-quantum en tête — la branche est le sujet du site.
    # v25 (chantier 84, master §5.1) : chaque onglet ouvrable porte son rôle
    # explicite (une ligne en tête du mega) ; le drawer mobile affiche un
    # sous-indice par entrée (.nav-sub, masqué sur desktop).
    def item(label, href, mega, current=False, open_rest=False, sub=None, role=None):
        cur = ' is-current' if current else ''
        op = ' open' if open_rest else ''
        sub_html = ('<span class="nav-sub">%s</span>' % esc(sub)) if sub else ''
        role_html = ('<p class="mega-role">%s</p>' % esc(role)) if role else ''
        if role_html and mega:
            if 'mega-cols">' in mega:
                mega = mega.replace('<div class="mega-cols">', role_html + '<div class="mega-cols">', 1)
            elif 'mega-split">' in mega:
                mega = mega.replace('<div class="mega-split">', role_html + '<div class="mega-split">', 1)
        return ('<details class="nav-item%s"%s data-nav><summary><a href="%s">%s%s%s</a></summary>%s</details>'
                % (cur, op, esc(href), esc(label), sub_html, _CARET, mega))

    def _cur(prefix):
        p = path or ""
        return p == prefix or p.startswith(prefix + "/")

    # Chantier 73 : lien direct vers le manifeste de la plateforme
    # (page /platform — les 7 modules et leurs maturités réelles).
    # v25 : PAS de caret — lien simple ; l'affordance chevron ▾ reste
    # réservée aux onglets ouvrables (master §5.1c). Sous-indice drawer.
    platform_link = ('<details class="nav-item%s" data-nav><summary>'
                     '<a href="%s">%s<span class="nav-sub">%s</span></a></summary></details>'
                     % (' is-current' if _cur("/platform") else '',
                        u(loc, "/platform"), esc(ui["nav"]["platform"]),
                        esc("the 77–81 machine" if loc == "en" else "la machine 77–81")))
    if loc == "fr":
        _r_pqc = "La branche spécialisée — centre de connaissances, normes, scan gratuit"
        _r_prods = "Sept domaines de sécurité — en développement, aucun en exploitation commerciale"
        _r_sol = "Huit scénarios cartographiés sur votre situation"
        _r_svc = "Évaluer, transformer, opérer — la méthode d'engagement"
        _r_res = "Glossaire, blog, documentation"
    else:
        _r_pqc = "The specialized branch — knowledge center, standards, free scan"
        _r_prods = "Seven security domains — in development, none in commercial operation"
        _r_sol = "Eight scenario packages mapped to your situation"
        _r_svc = "Assess, transform, operate — the engagement method"
        _r_res = "Glossary, blog, documentation"
    return ('<nav class="nav" aria-label="Main">' +
            item(ui["nav"]["post_quantum"], u(loc, "/pqc"), pqc_mega,
                 current=_cur("/pqc") or path == "/crypto-intelligence",
                 sub="13 pages — EN/FR", role=_r_pqc) +
            platform_link +
            item(ui["nav"]["products"], u(loc, "/products"), products_mega,
                 current=_cur("/products"),
                 sub=("7 domains" if loc == "en" else "7 domaines"), role=_r_prods) +
            item(ui["nav"]["solutions"], u(loc, "/solutions"), solutions_mega, current=_cur("/solutions"),
                 sub=("8 scenarios + 9 industries" if loc == "en" else "8 scénarios + 9 secteurs"), role=_r_sol) +
            item(ui["nav"]["services"], u(loc, "/services"), services_mega, current=_cur("/services"),
                 sub=("10 services" if loc == "en" else "10 services"), role=_r_svc) +
            item(ui["nav"]["resources"], u(loc, "/resources"), resources_mega, current=_cur("/resources"),
                 sub=("glossary · blog · docs" if loc == "en" else "glossaire · blog · docs"), role=_r_res) +
            '</nav>')

# ---------------------------------------------------------------------------
# CHANTIER 91 — A5 : bandeau advisory détachable. Le canal « push » unique,
# réservé à ce qui compte : l'échéance réglementaire réelle (contenu sourcé
# du centre PQC). Fermable, mémorisé (localStorage).
def _advisory(loc):
    # CHANTIER 119 (lentille CISO) : la phrase finit par un POINT et le lien
    # vit derrière un filet séparateur (CSS) — plus de « 2035read the
    # standards » collés (audit VLM live : « one cramped run-on »).
    if loc == "fr":
        k = "Conseil"
        t = ("IR 8547 du NIST final — RSA et ECC dépréciées après 2030, "
             "interdites après 2035.")
        a = "lire les normes"
        x = "Fermer le conseil"
    else:
        k = "Advisory"
        t = ("NIST IR 8547 final — RSA and ECC deprecated after 2030, "
             "disallowed after 2035.")
        a = "read the standards"
        x = "Dismiss advisory"
    return f"""<aside class="advisory" data-advisory>
 <div class="advisory-in container">
  <span class="advisory-k">{esc(k)}</span>
  <p class="advisory-t"><a href="{u(loc, '/pqc/standards')}">{esc(t)} <span class="advisory-a">{esc(a)} ↗</span></a></p>
  <button class="advisory-x" data-advisory-close type="button" aria-label="{esc(x)}" title="{esc(x)}"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
 </div>
</aside>"""

# ---------------------------------------------------------------------------
# CHANTIER 91 — A1 : header au repos = marque + 3 contrôles (Get started,
# Search, Menu). Le menu à onglets disparaît : le contenu commence au-dessus
# de la ligne de flottaison. La navigation globale vit dans l'overlay « The
# Chain » (A2). Langue et thème restent des outils de première classe.
def _header(loc, path=""):
    ui = C.UI[loc]
    other = "fr" if loc == "en" else "en"
    other_label = "FR" if other == "fr" else "EN"
    if loc == "fr":
        search_l = "Recherche"; menu_l = "Menu"
        meta = "cryptographie post-quantique, conçue de bout en bout"
    else:
        search_l = "Search"; menu_l = "Menu"
        meta = "post-quantum cryptography, engineered end to end"
    # CHANTIER 107 (captures 0041/0043/0045/0050 — directive 6) : les boutons
    # texte Search/Menu deviennent deux TUILES CARRÉES collées bord à bord
    # (2.35rem, radius 0, une seule bordure partagée — la tuile droite n'a
    # pas de bordure gauche) — le marqueur d'identité du référent. Le label
    # texte passe en aria-label, les glyphes loupe/hamburger sont inline.
    return f"""<header class="hdr">
 <div class="hdr-in container">
  <a class="hdr-brand" href="{u(loc)}" aria-label="Harch Security — {esc(ui['home'])}">
    {logo_svg(dark=True, small=True)}
    <span class="hdr-brand-txt">Harch <em>Security</em><span class="hdr-meta">{esc(meta)}</span></span>
  </a>
  <div class="hdr-ctl">
   <a class="hdr-lang lang-switch" href="{u(other, path)}" lang="{other}" hreflang="{other}" aria-label="{esc(ui['lang_switch_aria'])}">{esc(other_label)}</a>
   <button class="theme-toggle" data-theme-toggle type="button" aria-pressed="false" aria-label="{esc(ui.get('theme_toggle_aria', 'Toggle light theme'))}" title="{esc(ui.get('theme_toggle_aria', 'Toggle light theme'))}"><svg class="theme-toggle-ico theme-toggle-sun" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.4"/><path d="M12 2.5v2.6M12 18.9v2.6M2.5 12h2.6M18.9 12h2.6M4.9 4.9l1.9 1.9M17.2 17.2l1.9 1.9M19.1 4.9l-1.9 1.9M6.8 17.2l-1.9 1.9"/></svg><svg class="theme-toggle-ico theme-toggle-moon" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.2 14.2A8.3 8.3 0 0 1 9.8 3.8a8.3 8.3 0 1 0 10.4 10.4z"/></svg></button>
   <a class="hdr-btn hdr-btn--solid" href="{u(loc, '/get-started')}"><span>{esc(ui['topbar']['get_started'])}</span></a>
   <div class="hdr-tiles">
   <button class="hdr-tile" data-search-open type="button" aria-label="{esc(search_l)}" title="{esc(search_l)}"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.3 15.3 20 20"/></svg></button>
   <button class="hdr-tile hdr-tile--menu" data-open-nav aria-expanded="false" aria-controls="navov" type="button" aria-label="{esc(menu_l)}" title="{esc(menu_l)}"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
   </div>
  </div>
 </div>
</header>"""

# ---------------------------------------------------------------------------
# CHANTIER 91 — A2 : l'overlay « The Chain ». La navigation globale devient
# un moment éditorial plein écran : 3 colonnes (items échelle display avec
# sous-listes ↳ / preuve vivante du registre / quick links) + bandeau de
# gouvernance. Toutes les entrées pointent vers des pages construites —
# données réelles du dépôt (GROUPS/SOLUTIONS/INDUSTRIES/SERVICES, ancres
# M1–M4, compteurs /proof). ESC ferme, focus géré au clavier (main.js).
def _nav_overlay(loc, path=""):
    ui = C.UI[loc]; f_ = ui["footer"]
    other = "fr" if loc == "en" else "en"
    other_label = "FR" if other == "fr" else "EN"
    L = loc == "fr"

    def _cur(prefix):
        p = path or ""
        return p == prefix or p.startswith(prefix + "/")

    def _sub_li(label, href):
        return '<li><a href="%s"><span class="n" aria-hidden="true">⌐</span>%s</a></li>' % (
            esc(u(loc, href)), esc(label))

    def _item(n, t, href, sub_items, cur=False):
        cur_a = ' aria-current="true"' if cur else ""
        subs = ""
        if sub_items:
            subs = '<ul class="nav-ov-sub">%s</ul>' % "".join(
                _sub_li(st, h) for st, h in sub_items)
        return (
            '<li class="nav-ov-it%s">'
            '<a class="nav-ov-a" href="%s"%s>'
            '<span class="nav-ov-n" aria-hidden="true">%s</span>'
            '<span class="nav-ov-t">%s</span></a>%s</li>'
        ) % (" is-cur" if cur else "", esc(u(loc, href)), cur_a, n, esc(t), subs)

    # — sous-listes : données réelles du dépôt —
    pqc_sub = [("The knowledge center", "Le centre de connaissances"),
               ("Standards — FIPS 203/204/205", "Normes — FIPS 203/204/205"),
               ("The migration timeline", "Le calendrier de la migration"),
               ("Inside the algorithms", "Les algorithmes, en détail"),
               ("AI cryptanalysis", "Cryptanalyse par IA"),
               ("Regulation and deadlines", "Réglementation et échéances"),
               ("Migration roadmap", "Feuille de route de migration"),
               ("A TLS lab, step by step", "Laboratoire TLS pas à pas"),
               ("Clouds, compared", "Clouds, comparés"),
               ("FAQ", "FAQ")]
    pqc_sub = [(v[1 if L else 0], "/pqc" if i == 0 else "/pqc/" + s)
               for i, (v, s) in enumerate(zip(pqc_sub,
                 ("", "standards", "timeline", "algorithms", "ai", "regulatory",
                  "roadmap", "tutorial", "cloud", "faq")))]
    plat_sub = [(v[1 if L else 0], h) for v, h in (
        (("The transformation system", "Le système de transformation"), "/platform"),
        (("M1 — CBOM Explorer", "M1 — Explorateur CBOM"), "/platform#m1"),
        (("M2 — Dependency Path Walker", "M2 — Marcheur de chemins"), "/platform#m2"),
        (("M3 — Governed Approval Flow", "M3 — Flux d'approbation gouverné"), "/platform#m3"),
        (("M4 — Migration Sequencer", "M4 — Séquenceur de migration"), "/platform#m4"),
        (("M5 — Live TLS Scanner", "M5 — Scanneur TLS en direct"), "/pqc-scan"),
        (("Proof registry /proof", "Registre d'empreintes /proof"), "/proof"))]
    prod_sub = [((("All products" if not L else "Tous les produits"), "/products"))] + [
        (g[0 if not L else 1], "/products/" + slug) for slug, g in GROUPS.items()]
    sol_sub = [((("All solutions" if not L else "Toutes les solutions"), "/solutions"))] + [
        (s[loc]["title"], "/solutions/" + s["slug"]) for s in SOLUTIONS]
    ind_sub = [((("All industries" if not L else "Tous les secteurs"), "/industries"))] + [
        (i[loc]["title"], "/industries/" + i["slug"]) for i in INDUSTRIES]
    svc_sub = [((("All services" if not L else "Tous les services"), "/services"))] + [
        (s[loc]["title"], "/services/" + s["slug"]) for s in SERVICES]
    learn_sub = [(v[1 if L else 0], h) for v, h in (
        (("Glossary — %d terms" % len(GLOSSARY), "Glossaire — %d termes" % len(GLOSSARY)), "/resources/glossary"),
        (("Blog", "Blog"), "/blog"),
        (("Resources", "Ressources"), "/resources"),
        (("Cryptographic Intelligence", "Intelligence cryptographique"), "/crypto-intelligence"),
        (("The engagement method", "La méthode d'intervention"), "/method"))]
    comp_sub = [(v[1 if L else 0], h) for v, h in (
        (("About", "À propos"), "/about"),
        (("Proof registry", "Registre d'empreintes"), "/proof"),
        (("Pricing", "Tarifs"), "/pricing"),
        (("Partners", "Partenaires"), "/partners"),
        (("Newsroom", "Salle de presse"), "/newsroom"),
        (("Careers", "Carrières"), "/careers"),
        (("Contact", "Contact"), "/contact"),
        (("Get started", "Démarrer"), "/get-started"))]

    t_pqc = "Post-quantum" if not L else "Post-quantique"
    t_plat = "Platform" if not L else "Plateforme"
    t_learn = "Learn" if not L else "Apprendre"
    t_comp = "Company" if not L else "Entreprise"

    items = (
        _item("01", t_pqc, "/pqc", pqc_sub, _cur("/pqc") or path == "/crypto-intelligence" or path == "/pqc-assessment" or path == "/pqc-scan") +
        _item("02", t_plat, "/platform", plat_sub, _cur("/platform")) +
        _item("03", ui["nav"]["products"], "/products", prod_sub, _cur("/products")) +
        _item("04", ui["nav"]["solutions"], "/solutions", sol_sub, _cur("/solutions")) +
        _item("05", ui["nav"]["industries"], "/industries", ind_sub, _cur("/industries")) +
        _item("06", ui["nav"]["services"], "/services", svc_sub, _cur("/services")) +
        _item("07", t_learn, "/resources", learn_sub, _cur("/resources") or path == "/blog" or path == "/method") +
        _item("08", t_comp, "/about", comp_sub, _cur("/about") or _cur("/partners") or _cur("/newsroom") or _cur("/careers") or path == "/contact" or path == "/get-started"))

    # — preuve vivante : compteurs réels des artefacts épinglés (viz87) —
    proof_html = ""
    try:
        import viz87 as VZ
        fb = VZ.facts_band_data()
        if L:
            pf_k = "Offres — preuve en direct"
            pf_rows = [("actifs", fb["assets"]), ("relations", fb["relations"]),
                       ("impacts", fb["impacts"]), ("chemins", fb["paths"]),
                       ("contraintes", fb["constraints"]), ("packages", fb["packages"])]
            pf_v = "Vérifier chaque artefact"
            pf_scan = "Lancer le scan TLS gratuit"
            pf_src = "comptés sur les artefacts sha256 épinglés"
        else:
            pf_k = "Offerings — live register"
            pf_rows = [("assets", fb["assets"]), ("relations", fb["relations"]),
                       ("impacts", fb["impacts"]), ("paths", fb["paths"]),
                       ("constraints", fb["constraints"]), ("packages", fb["packages"])]
            pf_v = "Verify every artifact"
            pf_scan = "Run the free TLS scan"
            pf_src = "counted off the sha256-pinned artifacts"
        dl = "".join('<div class="nav-ov-proof-n"><b>%s</b><span>%s</span></div>' % (n, l)
                     for l, n in pf_rows)
        proof_html = (
            '<p class="nav-ov-k">%s</p>'
            '<div class="nav-ov-proof-box">%s'
            '<p class="nav-ov-proof-src">%s</p>'
            '<a class="nav-ov-proof-cta" href="%s">%s ↗</a>'
            '<a class="nav-ov-proof-cta nav-ov-proof-cta--scan" href="%s">%s ↗</a>'
            '</div>') % (esc(pf_k), dl, esc(pf_src),
                         esc(u(loc, "/proof")), esc(pf_v),
                         esc(u(loc, "/pqc-scan")), esc(pf_scan))
    except Exception:
        proof_html = ""

    # — quick links + CHANTIER 93 (pattern 9, capture 9) : la 3e colonne
    # du référent est « LATEST NEWS » avec kicker-date, titre, corps et lien
    # ↳. La colonne devient « Latest notes » : les 3 notes les plus
    # récentes du DÉPÔT (données réelles — aucune publication inventée),
    # le lien « ALL NOTES ↗ » fermant la colonne comme « NEWSROOM ↗ ».
    news_html = ""
    try:
        import palantir93 as P93
        import site_data_sections as _SEC
        _posts = sorted(_SEC.POSTS, key=lambda p: p["date"], reverse=True)
        news_html = P93.nav_news_col(loc, _posts, n=3)
    except Exception:
        news_html = ""
    if L:
        ql_k = "Liens rapides"
        ql = [("Méthode", "/method"), ("Preuve", "/proof"), ("Tarifs", "/pricing"),
              ("Glossaire", "/resources/glossary"), ("Blog", "/blog"),
              ("Scan TLS gratuit", "/pqc-scan"), ("Contact", "/contact")]
        gov_tag = "Harch Security — cryptographie post-quantique, conçue de bout en bout"
        close_l = "Fermer"
    else:
        ql_k = "Quick links"
        ql = [("Method", "/method"), ("Proof", "/proof"), ("Pricing", "/pricing"),
              ("Glossary", "/resources/glossary"), ("Blog", "/blog"),
              ("Free TLS scan", "/pqc-scan"), ("Contact", "/contact")]
        gov_tag = "Harch Security — post-quantum cryptography, engineered end to end"
        close_l = "Close"

    return f"""<div class="nav-ov nav-ov--104" id="navov" role="dialog" aria-modal="true" aria-label="Menu — The Chain" aria-hidden="true">
 <div class="nav-ov-bar">
  <div class="nav-ov-in container">
   <span class="nav-ov-brand">{logo_svg(dark=True, small=True)}<span class="nav-ov-brand-t">Harch <em>Security</em></span></span>
   <button class="nav-ov-close" data-close-nav type="button">{esc(close_l)}<span aria-hidden="true">×</span></button>
  </div>
 </div>
 <div class="nav-ov-grid container">
  <div class="nav-ov-main">
   <p class="nav-ov-k">{'Navigation' if not L else 'Navigation'}</p>
   <ul class="nav-ov-items">{items}</ul>
  </div>
  <div class="nav-ov-proof">{proof_html}</div>
  <div class="nav-ov-news-col">
   {news_html if news_html else '<p class="nav-ov-k">' + esc(ql_k) + '</p><ul class="nav-ov-ql">' + ''.join('<li><a href="%s">%s</a></li>' % (esc(u(loc, h)), esc(t)) for t, h in ql) + '<li><a class="lang-switch" href="%s" lang="%s" hreflang="%s">%s</a></li>' % (u(other, path), other, other, esc(other_label)) + '</ul>'}
  </div>
 </div>
 <div class="nav-ov-gov">
  <div class="nav-ov-gov-in container">
   <span>{esc(gov_tag)}</span>
   <a href="{u(loc, '/privacy')}">{esc(f_['privacy'])}</a>
   <a href="{u(loc, '/terms')}">{esc(f_['terms'])}</a>
  </div>
 </div>
</div>"""

# ---------------------------------------------------------------------------
def breadcrumb(loc, trail):
    ui = C.UI[loc]
    # Chantier 91 phase 3 : quand le fil ne fait QU'UN cran (Home → Titre),
    # il répète le h1 du hero sous le header — le VLM baseline comptait
    # « four ways of saying you are here ». Le JSON-LD reste émis (page()) ;
    # le fil visible ne garde que les pages réellement traversées.
    if len(trail) <= 1:
        return ""
    items = ['<li><a href="%s">%s</a></li>' % (u(loc), esc(ui["home"]))]
    for i, (label, href) in enumerate(trail):
        cls = ' aria-current="page"' if i == len(trail) - 1 else ""
        a = ('<a href="%s">%s</a>' % (esc(u(loc, href)), esc(label))) if href else esc(label)
        items.append('<li%s>%s</li>' % (cls, a))
    return ('<nav class="breadcrumb" aria-label="%s"><div class="container"><ol>%s</ol></div></nav>'
            % (esc(ui["breadcrumb_aria"]), "".join(items)))

def _h1(title):
    if "|" in title:
        left, right = title.split("|", 1)
        return '%s <span class="h-accent">%s</span>' % (esc(left), esc(right))
    return esc(title)

# ---------------------------------------------------------------------------
# Aurora field — animated gradient backdrop (v21). Pure CSS motion,
# reduced-motion aware. Replaces the v19/v20 footage layer.
# Deux étages : blobs dérivants + anneau orbital en line-work (mouvement lent,
# sans gimmick) pour habiter la moitié droite du hero.
def ambient_video(scene="sahara", sources=None, cls=""):
    """CHANTIER 104 (capture 1 — « No, copy all of this. Go go go. ») :
    la vidéo d'ambiance REVIENT après le restart papier. Plein viewport,
    autoplay muted loop playsinline, poster immédiat ; reduced-motion :
    figée sur son poster (CSS, pas d'autoplay JS non plus) ; no-js : le
    poster reste visible. Le <video> est aria-hidden : décoration pure,
    le contenu équivalent vit dans le hero-copy."""
    poster = "/assets/video/poster-%s.jpg" % scene
    # Chantier 106 (reprise) : les scènes réelles v23 (real-sandstorm,
    # real-dunes, real-dust-phoenix) vivent dans real-<scene>.mp4 — sorties
    # des JOBS de fetch_footage.py. Le préfixe « ambient- » systématique
    # produisait /assets/video/ambient-real-*.mp4 → 404 réel sur le live
    # (confirmé par curl sur harchsecurity.tech) : le hero retombait sur le
    # poster statique. On résout le nom réel du fichier par scène.
    if scene.startswith("real-"):
        mp4 = "/assets/video/%s.mp4" % scene
    else:
        mp4 = "/assets/video/ambient-%s.mp4" % scene
    return ('<video class="ambient-video %s" data-ambient muted loop playsinline '
            'preload="metadata" poster="%s" aria-hidden="true">'
            '<source src="%s" type="video/mp4">'
            '</video>') % (cls, poster, mp4)

# ---------------------------------------------------------------------------
def hero_terminal(loc):
    """Chantier 70 — panneau terminal du hero home (maquette 68, §2.1) :
    la PREUVE TECHNIQUE dans le premier écran. Simulation honnête du scan
    (l'outil réel vit sur /pqc-scan) : chaque ligne du rapport est le format
    réel produit par l'outil. aria-hidden : pure démonstration, le contenu
    équivalent est annoncé par le hero-sub (pas d'info uniquement ici)."""
    if loc == "fr":
        # Vigilance 70 : la barre annonce une DÉMONSTRATION REPRÉSENTATIVE du
        # format de rapport — jamais un scan réellement exécuté sur le visiteur.
        titres = ("démonstration", "représentative", "scan public")
        lignes = [
            ("cmd", "harch scan tls exemple.com"),
            ("ok", "résolu 93.184.216.34 · poignée TLS 89 ms"),
            ("dim", "protocole", "TLS 1.3"),
            ("ko", "échange de clé", "X25519 — vulnérable au quantique"),
            ("ko", "signature", "RSA-2048 — vulnérable au quantique"),
            ("no", "hybride", "X25519MLKEM768 — non proposé"),
            ("verdict", "verdict : à migrer avant 2030 · NIST IR 8547"),
        ]
        cta = "Scanner votre point de terminaison"
    else:
        # Vigilance 70: representative demonstration, not a live scan.
        titres = ("representative", "demonstration", "public scan")
        lignes = [
            ("cmd", "harch scan tls example.com"),
            ("ok", "resolved 93.184.216.34 · TLS handshake 89 ms"),
            ("dim", "protocol", "TLS 1.3"),
            ("ko", "key exchange", "X25519 — quantum-vulnerable"),
            ("ko", "signature", "RSA-2048 — quantum-vulnerable"),
            ("no", "hybrid", "X25519MLKEM768 — not offered"),
            ("verdict", "verdict: migrate before 2030 · NIST IR 8547"),
        ]
        cta = "Scan your endpoint"
    rows = []
    for ln in lignes:
        if ln[0] == "cmd":
            rows.append('<p class="ht-line ht-cmd"><span class="ht-p" aria-hidden="true">$</span>%s</p>' % esc(ln[1]))
        elif ln[0] == "ok":
            rows.append('<p class="ht-line ht-ok"><span class="ht-p" aria-hidden="true">✓</span>%s</p>' % esc(ln[1]))
        elif ln[0] == "verdict":
            rows.append('<p class="ht-line ht-verdict">%s</p>' % esc(ln[1]))
        else:
            cls = {"dim": "ht-dim", "ko": "ht-ko", "no": "ht-no"}[ln[0]]
            rows.append('<p class="ht-line %s"><span class="ht-k">%s</span><span class="ht-v">%s</span></p>' % (cls, esc(ln[1]), esc(ln[2])))
    return ('<div class="hero-term" aria-hidden="true">'
            '<div class="ht-bar"><span class="dot"></span><span class="ht-t">%s · %s · %s</span></div>'
            '<div class="ht-body">%s</div>'
            '<a class="ht-cta" href="%s"><span>%s</span><span aria-hidden="true">↗</span></a>'
            '</div>') % (
        esc(titres[0]), esc(titres[1]), esc(titres[2]),
        "".join(rows), u(loc, "/pqc-scan"), esc(cta))

# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# CHANTIER 87 — le terminal du hero devient VIVANT (TerminalPlayer, main.js
# 87.B) : machine à états idle → frappe → lignes enregistrées → verdict.
# Honnêteté inchangée (70) : c'est une DÉMONSTRATION REPRÉSENTATIVE du
# format de rapport réel, affichée comme telle — l'outil réel vit sur
# /pqc-scan. Le replay est explicite ; prefers-reduced-motion rend tout
# immédiatement.
def terminal_v26(loc):
    if loc == "fr":
        titre_bar = ("démonstration", "représentative", "scan public")
        typing = [{"t": "harch scan tls exemple.com", "c": "in"}]
        lignes = [
            {"t": "résolu 93.184.216.34 · poignée TLS 89 ms", "c": "ok"},
            {"t": "protocole        TLS 1.3", "c": "dim"},
            {"t": "échange de clé   X25519 — vulnérable au quantique", "c": "warn"},
            {"t": "signature        RSA-2048 — vulnérable au quantique", "c": "warn"},
            {"t": "hybride          X25519MLKEM768 — non proposé", "c": "dim"},
            {"t": "verdict : à migrer avant 2030 · NIST IR 8547", "c": "in"},
        ]
        replay = "rejouer"
        # chantier 92 : note raccourcie — à 557px le pied repliait sur 3
        # rangées clairsemées (164px, lue « zone vide » par le VLM) ; la
        # mention d'honnêteté essentielle (exécution enregistrée) reste.
        note = "exécution enregistrée · format du rapport réel"
        cta = "Scanner votre point de terminaison"
    else:
        titre_bar = ("representative", "demonstration", "public scan")
        typing = [{"t": "harch scan tls example.com", "c": "in"}]
        lignes = [
            {"t": "resolved 93.184.216.34 · TLS handshake 89 ms", "c": "ok"},
            {"t": "protocol         TLS 1.3", "c": "dim"},
            {"t": "key exchange     X25519 — quantum-vulnerable", "c": "warn"},
            {"t": "signature        RSA-2048 — quantum-vulnerable", "c": "warn"},
            {"t": "hybrid           X25519MLKEM768 — not offered", "c": "dim"},
            {"t": "verdict: migrate before 2030 · NIST IR 8547", "c": "in"},
        ]
        replay = "replay"
        # chantier 92 : idem EN — le pied tient sur UNE rangée
        note = "recorded run · real report format"
        cta = "Scan your endpoint"
    import json as _json
    # v115 (audit VLM) : le corps du terminal partait VIDE (l'animation JS ne
    # joue qu'à l'intersection) — capture pleine page et sans-JS = boîte noire
    # vide, allégation VLM « zone noire sans contenu ». Rendu statique
    # progressif : les lignes enregistrées vivent dans le HTML ; main.js les
    # efface (textContent="") puis rejoue la frappe à l'intersection.
    static_lines = [(typing[0]["t"], typing[0]["c"])] + [(l["t"], l["c"]) for l in lignes]
    static_html = "".join('<span class="v26-term__l v26-term__l--%s">%s</span>' % (c, esc(t))
                          for t, c in static_lines)
    return ('<div class="v26-term" data-v26-term aria-label="%s">'
            '<div class="v26-term__bar"><span class="v26-term__dots" aria-hidden="true">'
            '<i></i><i></i><i></i></span><b>%s · %s · %s</b></div>'
            '<div class="v26-term__body" data-v26-lines="%s" data-v26-typing="%s">%s</div>'
            '<div class="v26-term__foot">'
            '<button class="v26-term__replay" data-v26-replay type="button">%s ↻</button>'
            '<span>%s</span>'
            '<a class="btn btn-acid btn-sm" href="%s"><span>%s</span><span aria-hidden="true">↗</span></a>'
            '</div></div>') % (
        esc("%s %s %s" % titre_bar), esc(titre_bar[0]), esc(titre_bar[1]), esc(titre_bar[2]),
        esc(_json.dumps(lignes, ensure_ascii=False)), esc(_json.dumps(typing, ensure_ascii=False)),
        static_html,
        esc(replay), esc(note), u(loc, "/pqc-scan"), esc(cta))


def scan_report_demo(loc):
    """Chantier 71 — console de démonstration du format de rapport (page
    produit scanner). Fidèle au rendu réel de /pqc-scan (scan-host + tableau
    surface/valeur/verdict + badges, build_site badgeFor) avec des données
    D'EXEMPLE — l'appelant DOIT la présenter comme « démonstration
    représentative » (vigilance 70 : jamais laisser croire qu'un scan réel
    vient d'être exécuté)."""
    if loc == "fr":
        host_h = "Hôte scanné"
        th = ("Surface", "Valeur observée", "Verdict")
        verdict_k = "VERDICT"
        verdict_t = "Non prêt pour le post-quantique"
        verdict_d = "Cet exemple montre le format du rapport : chaque constat porte sa surface, la valeur vue pendant la poignée TLS, et le verdict daté."
        rows = [
            ("Protocole (transport)", "TLS 1.3", False, ""),
            ("Groupe d'échange de clé (transport)", "X25519", True, "déprécié après 2030 (NIST IR 8547)"),
            ("Algorithme de signature", "RSA-2048", True, "déprécié après 2030 (NIST IR 8547)"),
            ("Groupe d'échange de clé hybride", "X25519MLKEM768", False, "post-quantique (FIPS 203)"),
            ("Chaîne de certificats — clé feuille", "ECDSA P-256", True, "déprécié après 2030 (NIST IR 8547)"),
        ]
        badge_qv = "vulnérable au quantique"
        badge_ok = "aucune pression de migration"
    else:
        host_h = "Scanned host"
        th = ("Surface", "Observed value", "Verdict")
        verdict_k = "VERDICT"
        verdict_t = "Not post-quantum ready"
        verdict_d = "This example shows the report format: every finding carries its surface, the value seen during the TLS handshake, and the dated verdict."
        rows = [
            ("Protocol (transport)", "TLS 1.3", False, ""),
            ("Key-exchange group (transport)", "X25519", True, "deprecated after 2030 (NIST IR 8547)"),
            ("Signature algorithm", "RSA-2048", True, "deprecated after 2030 (NIST IR 8547)"),
            ("Hybrid key-exchange group", "X25519MLKEM768", False, "post-quantum (FIPS 203)"),
            ("Certificate chain — leaf key", "ECDSA P-256", True, "deprecated after 2030 (NIST IR 8547)"),
        ]
        badge_qv = "quantum-vulnerable"
        badge_ok = "no migration pressure"
    trs = "".join(
        '<tr><td>%s</td><td><code>%s</code></td><td>'
        '<span class="scan-badge scan-badge--%s">%s</span> <span class="scan-note-txt">%s</span>'
        '</td></tr>' % (
            esc(surf), esc(val), "qv" if qv else "ok",
            esc(badge_qv if qv else badge_ok), esc(note))
        for surf, val, qv, note in rows)
    return ('<div class="scan-demo">'
            '<div class="scan-host">'
            '<h3 class="scan-host-h">%s <code>exemple.com</code>'
            '<span class="scan-host-qp scan-host-qp--qv">%s</span></h3>'
            '<table class="scan-table"><thead><tr><th>%s</th><th>%s</th><th>%s</th></tr></thead>'
            '<tbody>%s</tbody></table>'
            '<div class="scan-verdict scan-verdict--qv"><span class="scan-vk">%s</span>'
            '<h3 class="scan-vt">%s</h3><p class="scan-vd">%s</p></div>'
            '</div></div>') % (
        esc(host_h), esc(verdict_t), esc(th[0]), esc(th[1]), esc(th[2]), trs,
        esc(verdict_k), esc(verdict_t), esc(verdict_d))


STILL_ALT = {
    "still-fiber": ("Close-up of optical fiber tips", "Extrémités de fibres optiques en gros plan"),
    "still-systemtwo": ("Quantum computer laboratory, IBM Quantum System Two", "Laboratoire du calculateur quantique IBM Quantum System Two"),
    "still-quantum": ("Assembly of a quantum computer", "Assemblage d'un calculateur quantique"),
}


def still_alt(name, loc="en"):
    """Chantier 112 : alt bilingue des stills extraits des 3 clips réels."""
    for k, v in STILL_ALT.items():
        if name.startswith(k):
            return v[0 if loc == "en" else 1]
    return ""


def still_picture(name, kind, cls_img="", lazy=True, sizes=None, alt=None, loc="en"):
    """Chantier 64 : <picture> pour les stills — variante -thumb (480×300) ou
    -card (640×1134, crop cover portrait) en WebP avec fallback JPEG de même
    dimension. L'image originale 1152×720 reste servie aux navigateurs sans
    WebP ET reste la référence qualitative (aucun octet ré-encodé).
    Chantier 112 : alt descriptif bilingue (plus d'alt vide)."""
    base = "/assets/video/%s-%s" % (name, kind)
    base_jpg = "/assets/video/%s" % name  # 108 : le fallback JPEG pointe sur le still d'origine
    lazy_attr = ' loading="lazy" decoding="async"' if lazy else ' decoding="async"'
    srcset = ' srcset="%s.webp 1x, %s.webp 2x" sizes="%s"' % (base, base, sizes) if sizes else ''
    alt = alt if alt is not None else still_alt(name, loc)
    return ('<picture><source type="image/webp" srcset="%s.webp">'
            '<img src="%s.jpg" alt="%s"%s%s></picture>') % (base, base_jpg, esc(alt), lazy_attr, srcset)


def aurora():
    orbit = ("<svg class='aurora-orbit' viewBox='0 0 800 800' aria-hidden='true' preserveAspectRatio='xMidYMid meet'>"
             "<g class='orb-spin orb-1'>"
             "<circle cx='400' cy='400' r='372' fill='none' stroke='var(--aur, #f3f1ec)' stroke-opacity='.28' stroke-width='1' stroke-dasharray='3 9'/></g>"
             "<g class='orb-spin orb-2'>"
             "<circle cx='400' cy='400' r='296' fill='none' stroke='var(--aur, #f3f1ec)' stroke-opacity='.3' stroke-width='1' stroke-dasharray='2 12'/></g>"
             "<g class='orb-spin orb-3'>"
             "<circle cx='400' cy='400' r='218' fill='none' stroke='var(--aur, #f3f1ec)' stroke-opacity='.26' stroke-width='1' stroke-dasharray='1 10'/></g>"
             "<circle cx='400' cy='400' r='140' fill='none' stroke='var(--aur, #f3f1ec)' stroke-opacity='.34' stroke-width='1.1'/></g>"
             "<g class='orb-spin orb-3'>"
             "<path d='M400 60 A340 340 0 0 1 740 400' fill='none' stroke='var(--aur, #f3f1ec)' stroke-opacity='.4' stroke-width='1.3'/></g>"
             "<g class='orb-spin orb-2'>"
             "<path d='M400 132 A268 268 0 0 0 132 400' fill='none' stroke='var(--aur, #f3f1ec)' stroke-opacity='.42' stroke-width='1.3'/></g>"
             "<g fill='#f3f1ec' fill-opacity='.55'>"
             "<rect x='396' y='24' width='8' height='8' transform='rotate(45 400 28)'/></g>"
             "<g fill='var(--aur, #f3f1ec)' fill-opacity='.7'>"
             "<rect x='528' y='268' width='9' height='9' transform='rotate(45 532 272)'/></g>"
             "<g fill='var(--aur, #f3f1ec)' fill-opacity='.55'>"
             "<rect x='260' y='510' width='8' height='8' transform='rotate(45 264 514)'/></g>"
             "<g stroke='#f3f1ec' stroke-opacity='.16' stroke-dasharray='2 7'>"
             "<path d='M528 272 L740 400'/><path d='M264 514 L132 400'/></g>"
             "</svg>")
    return ('<div class="aurora" aria-hidden="true">'
            '<div class="aurora-blob a1"></div>'
            '<div class="aurora-blob a2"></div>'
            '<div class="aurora-blob a3"></div>'
            '<div class="aurora-blob a4"></div>'
            '%s'
            '<div class="aurora-veil"></div>'
            '</div>') % orbit

# ---------------------------------------------------------------------------
def hero_home(loc, lines, sub, proof, primary_href, primary_label, secondary_href, secondary_label, news=None, scene=None, art=None, rotor=None):
    """Homepage hero — v23 « Harmattan » : titre 3 lignes UPPERCASE 5rem lh .7,
    caret clignotant, flèche acide inline (SCR-004), sous-titre mono,
    widget blog flottant bas-droite, index de domaines.
    Chantier 70 (§2.1) : art = panneau terminal à droite (preuve technique
    dans le premier écran, maquette 68).
    Chantier 93 (référent capture 1) : rotor — la 2e ligne peut cycler entre
    plusieurs états (data-hero-rotor, JS cyclique 4 s, reduced-motion
    statique). L'accessibilité : un seul aria-live OFF (décoration) — le H1
    reste lisible mot pour mot en sans-JS."""
    sc = scene or "real-systemtwo"
    # CHANTIER 104 : hero PLEIN ÉCRAN (capture 1) — vidéo en fond absolu,
    # scrim de lisibilité, contenu CLAIR centré, scroll cue bas-centre,
    # pause bas-droite. Le rotor (chantier 93) et le lexique mesuré du H1
    # ne changent pas — seul l'habit change.
    out = ['<section class="hero hero-home hero--cin">'
           '<div class="hero-media">%s</div>'
           '<div class="hero-scrim" aria-hidden="true"></div>' % ambient_video(sc)]
    out.append('<div class="container hero-cin-in"><div class="hero-copy hero-copy--cin">')
    out.append('<h1>')
    for ln in lines:
        if "|" in ln:
            left, right = ln.split("|", 1)
            out.append('<span class="hl"><i class="caret" aria-hidden="true"></i>%s <span class="hl-arrow" aria-hidden="true"><svg viewBox="0 0 12 12" fill="currentColor"><path d="M0.235174 0.234252C0.547824 -0.0774933 1.05498 -0.0770466 1.36701 0.235229L9.20367 8.09053C9.64441 8.53232 10.3992 8.22018 10.3992 7.59615V2.83093C10.3992 2.38922 10.7574 2.03131 11.199 2.03113C11.6408 2.03115 11.9988 2.38912 11.9988 2.83093V11.2999C11.9988 11.6865 11.6854 11.9999 11.2988 11.9999H2.8299C2.38823 11.9997 2.0301 11.6408 2.0301 11.1991C2.03035 10.7576 2.38839 10.3995 2.8299 10.3993H7.55796C8.18117 10.3993 8.49368 9.64616 8.05355 9.20493L0.234197 1.36609C-0.0774526 1.05331 -0.0773738 0.546188 0.235174 0.234252Z"/></svg></span>%s</span>' % (esc(left), esc(right)))
        elif rotor and ln.startswith(rotor[0]) and len(lines) > 1 and ln == lines[1]:
            # chantier 93 : la ligne rotative porte data-hero-rotor — la 2e
            # ligne du H1, mot courant en premier état (sans-JS = statique).
            # chantier 107 (sentence-case) : la ligne peut porter une
            # ponctuation de fin (virgule du registre « security, ») — elle
            # vit HORS du span cyclable .hl-txt pour survivre aux échanges.
            import json as _rj
            _suffix = esc(ln[len(rotor[0]):])
            out.append('<span class="hl hl--rotor" data-hero-rotor="%s"><i class="caret" aria-hidden="true"></i><span class="hl-txt">%s</span>%s</span>'
                       % (esc(_rj.dumps(rotor, ensure_ascii=False)), esc(rotor[0]), _suffix))
        else:
            out.append('<span class="hl"><i class="caret" aria-hidden="true"></i>%s</span>' % esc(ln))
    out.append('</h1>')
    # v25 Subhero (audit §3.3.5) : le sous-titre passe en sans-serif scannable
    # (18/28 Figtree) — le mono reste aux labels/valeurs/terminal.
    out.append('<p class="hero-sub hero-sub--subhero">%s</p>' % "".join('<span>%s</span>' % esc(x) for x in sub))
    # v25 (audit §3.2.1) : hiérarchie du hero — le CTA primaire passe ACIDE
    # (LA conversion de l'écran, unique en contenu) ; le secondaire reste
    # outline ivoire. Le blanc ne concurrence plus le terminal.
    # CHANTIER 119 (lentille CISO) : le secondaire DESCEND au format standard
    # (plus de btn-lg) — deux gros CTA de même poids se lisaient « two
    # co-equal CTAs, no primary action » (audit VLM live du hero).
    out.append('<div class="hero-cta"><a class="btn btn-acid btn-lg" href="%s"><span>%s</span></a>'
               '<a class="btn btn-outline" href="%s"><span>%s</span></a></div>' % (
        esc(primary_href), esc(primary_label), esc(secondary_href), esc(secondary_label)))
    if proof:
        out.append('<ul class="hero-proof">%s</ul>' % "".join('<li>%s</li>' % esc(x) for x in proof))
    out.append('</div>')  # /hero-copy--cin
    # CHANTIER 104 : la preuve vivante (terminal v26) descend SOUS l'écran
    # plein — capture 1 : le hero est un écran ; le terminal vit dans
    # l'écran suivant, dans .hero-rest.
    out.append('</div>')  # /hero-cin-in
    out.append('<a class="hero-scroll" data-hero-scroll href="#figures"><span class="hero-scroll-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 5v14M6 13l6 6 6-6"/></svg></span></a>')
    out.append('<button class="hero-pause" type="button" data-amb-pause aria-pressed="false" aria-label="%s"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg></button>'
               % ("Pause the background video" if loc == "en" else "Mettre en pause la vidéo de fond"))
    out.append('</section>')
    out.append('<section class="hero-rest"><div class="container hero-rest-in">')
    out.append('<div class="hero-copy hero-copy--rest">')
    # v25 (audit §3.2.2) : le widget blog vit SOUS le terminal, dans le flux
    # de la colonne — il ne chevauche plus le terminal, ni ne le concurrence
    # (« replié » : une ligne, pas une popup « banner ad »).
    widget = ''
    if news:
        n_href, n_label, n_title = news
        widget = (
            '<aside class="widget-blog widget-blog--dock" data-widget-blog>'
            '<a class="widget-blog-body" href="%s">'
            '<span class="widget-blog-k">%s</span>'
            '<span class="widget-blog-t">%s</span></a>'
            '<button class="widget-blog-x" data-widget-close aria-label="%s" type="button"></button>'
            '</aside>' % (esc(n_href), esc(n_label), esc(n_title),
                          esc("Close" if loc == "en" else "Fermer")))
    if art:
        out.append('<div class="hero-art">%s%s</div>' % (art, widget))
    out.append('</div>')  # /hero-art
    out.append('</div>')  # /hero-copy--rest
    out.append('</div></section>')  # /hero-rest-in /hero-rest
    return "".join(out)

# ---------------------------------------------------------------------------
# Inner-page hero
def hero(loc, eyebrow, title, claim, primary_href, primary_label,
         secondary_href=None, secondary_label=None, promo=None, proof=None, art=None, film=None, scene=None, hero_cls="", anchors=None, primary_acid=False):
    """v22 « Calque » — hero des pages internes : vidéo d'ambiance de la scène
    de la page (film param ignoré, conservé pour compat).
    v23 pass 9 — anchors : liens d'ancrage ↘ bas-droite (SCR-003).
    v25 (chantier 84, master §4) : primary_acid — le CTA primaire des pages
    de CONVERSION passe acide (LA conversion de l'écran, unique en contenu) ;
    les pages de lecture restent ivoire (le blanc ne cherche pas la conversion)."""
    grid = '<div class="page-hero-grid">' if art else ''
    close = '</div>' if art else ''
    # chantier 106 : on n'émet PLUS la vidéo d'ambiance des pages internes —
    # .ambient-video--page est display:none depuis un chantier antérieur
    # (CSS), donc l'élément était mort MAIS autoplayait et téléchargeait le
    # mp4 (~3.5 Mo) sur chaque page interne sans jamais s'afficher.
    # Le calque .page-hero-bg reste (calque vide, triage 100).
    out = ['<section class="page-hero bg-grid %s"><div class="page-hero-bg" aria-hidden="true"></div><div class="container">%s<div class="hero-copy">' % (hero_cls, grid)]
    if eyebrow:
        out.append('<p class="eyebrow">%s</p>' % esc(eyebrow))
    out.append('<h1 class="t-page">%s</h1>' % _h1(title))
    if claim:
        out.append('<p class="hero-claim">%s</p>' % esc(claim))
    _p = "btn-acid" if primary_acid else "btn-primary"
    out.append('<div class="hero-cta"><a class="btn %s btn-lg" href="%s"><span>%s</span></a>' % (_p, esc(primary_href), esc(primary_label)))
    if secondary_href:
        out.append('<a class="btn btn-outline btn-lg" href="%s"><span>%s</span></a>' % (esc(secondary_href), esc(secondary_label)))
    out.append('</div>')
    if proof:
        out.append('<ul class="hero-proof">%s</ul>' % "".join('<li>%s</li>' % esc(x) for x in proof))
    if anchors:
        out.append('<div class="hero-anchors">%s</div>' % "".join(
            '<a href="%s">%s<span class="hero-anchor-a" aria-hidden="true">↘</span></a>' % (esc(h), esc(t))
            for t, h in anchors))
    out.append('</div>')
    # CHANTIER 119 : la promo (bande de prix) vit HORS de .hero-copy — au
    # plein conteneur. Engoncé dans la colonne 64rem, le tableau s'arrêtait
    # ~340px avant le bord des sections suivantes et l'audit VLM lisait une
    # « coupe de tableau » (bords arrêtés, marge droite orpheline).
    if promo:
        out.append('<div class="promo-grid">%s</div>' % promo)
    if art:
        out.append('<div class="page-hero-art">%s</div>' % art)
    out.append('%s</div></section>' % close)
    return "".join(out)

# ---------------------------------------------------------------------------
# v25 « Parcours » (chantier 84) — archétype Outil : le formulaire EST le hero.
# Audit-83 §3.2.4 : le tunnel commence au viewport 1 — le bouton d'exécution
# est l'ACIDE unique de l'écran ; l'ancien CTA « Learn more » primaire devient
# lien tertiaire SOUS le formulaire.
def hero_tool(loc, eyebrow, title, claim, tool_html, secondary_href=None,
              secondary_label=None, secondary_note=None, scene=None, art=None):
    # chantier 106 : vidéo d'ambiance non émise (cf. hero() — élément mort
    # display:none qui téléchargeait le mp4 pour rien).
    # CHANTIER 119 (lentille CISO) : art — un panneau à droite du formulaire
    # (page-hero-grid 1fr/.6fr) : les pages outils ne sont plus un formulaire
    # orphelin à 34rem dans un viewport 1440 (l'audit VLM live comptait
    # ~55-60% d'espace mort à droite du scan et du compte).
    out = ['<section class="page-hero page-hero--tool bg-grid">'
           '<div class="page-hero-bg" aria-hidden="true"></div>'
           '<div class="container">%s<div class="hero-copy">'
           % ('<div class="page-hero-grid">' if art else '')]
    if eyebrow:
        out.append('<p class="eyebrow">%s</p>' % esc(eyebrow))
    out.append('<h1 class="t-page">%s</h1>' % _h1(title))
    if claim:
        out.append('<p class="hero-claim hero-claim--subhero">%s</p>' % esc(claim))
    out.append('<div class="hero-tool">%s</div>' % tool_html)
    if secondary_href:
        out.append('<div class="hero-links hero-links--tool">'
                   '<a href="%s">%s<span class="hero-anchor-a" aria-hidden="true">↘</span></a>%s</div>'
                   % (esc(secondary_href), esc(secondary_label),
                      ('<span class="hero-links-note">%s</span>' % esc(secondary_note)) if secondary_note else ""))
    out.append('</div>')
    if art:
        out.append('<div class="page-hero-art">%s</div>' % art)
    out.append('%s</div></section>' % ('</div>' if art else ''))
    return "".join(out)

# ---------------------------------------------------------------------------
# Hub hero console art — product-UI panel per hub (the market-leader pattern:
# a believable console surface instead of decorative wireframes)
def console_art(loc, title, rows, live=True):
    """v21.2 : panneau sobre — étiquette mono, lignes d'état. Zéro chrome HUD :
    plus de toggles, plus de badge LIVE, plus de sparkline décorative."""
    def _row(name, meta):
        return ('<div class="lc-row" tabindex="0"><span class="lc-dot" aria-hidden="true"></span>'
                '<span class="lc-name">%s</span><span class="lc-meta">%s</span></div>' % (
                    esc(name), esc(meta)))
    return ('<div class="lconsole lconsole-hero">'
            '<div class="lc-chrome"><span class="lc-title">%s</span></div>'
            '<div class="lc-body">%s</div></div>') % (
        esc(title), "".join(_row(a, b) for a, b in rows))

# ---------------------------------------------------------------------------
# Hub hero art — isometric line-art panels (reference: capability sections)
def families_art(loc):
    """Solutions hub: the three outcome families as a stacked slab diagram."""
    if loc == "fr":
        l1 = "ACCÈS"; l2 = "DÉFENSE"; l3 = "CLOUD & IA"
        side = ("TROIS FAMILLES", "DE RÉSULTATS")
    else:
        l1 = "ACCESS"; l2 = "DEFEND"; l3 = "CLOUD & AI"
        side = ("THREE OUTCOME", "FAMILIES")
    svg = """<svg viewBox="0 0 520 430" fill="none" aria-hidden="true">
<path d="M150 96 L260 33 L370 96 L260 159 Z" fill="#15130f" stroke="#e4ded4" stroke-width="1.5"/>
<path d="M150 96 L150 112 L260 175 L260 159 Z" fill="#1b1913" stroke="#e4ded4" stroke-opacity=".55" stroke-width="1.2"/>
<path d="M370 96 L370 112 L260 175 L260 159 Z" fill="#221f18" stroke="#e4ded4" stroke-opacity=".55" stroke-width="1.2"/>
<path d="M150 112 L260 175 L370 112" fill="none" stroke="#e4ded4" stroke-opacity=".6" stroke-width="1.3"/>
<path d="M150 208 L260 145 L370 208 L260 271 Z" fill="#17150f" stroke="var(--aur, #f3f1ec)" stroke-width="1.5"/>
<path d="M150 208 L150 224 L260 287 L260 271 Z" fill="#1d1a13" stroke="var(--aur, #f3f1ec)" stroke-opacity=".55" stroke-width="1.2"/>
<path d="M370 208 L370 224 L260 287 L260 271 Z" fill="#24211a" stroke="var(--aur, #f3f1ec)" stroke-opacity=".55" stroke-width="1.2"/>
<path d="M150 224 L260 287 L370 224" fill="none" stroke="var(--aur, #f3f1ec)" stroke-opacity=".6" stroke-width="1.3"/>
<path d="M150 320 L260 257 L370 320 L260 383 Z" fill="#191610" stroke="#c1ae99" stroke-width="1.5"/>
<path d="M150 320 L150 336 L260 399 L260 383 Z" fill="#201c15" stroke="#c1ae99" stroke-opacity=".55" stroke-width="1.2"/>
<path d="M370 320 L370 336 L260 399 L260 383 Z" fill="#262218" stroke="#c1ae99" stroke-opacity=".55" stroke-width="1.2"/>
<path d="M150 336 L260 399 L370 336" fill="none" stroke="#c1ae99" stroke-opacity=".6" stroke-width="1.3"/>
<g stroke="#f3ecdc" stroke-opacity=".5" stroke-width="1.1" stroke-dasharray="4 5">
<line x1="96" y1="150" x2="96" y2="198"/><line x1="96" y1="262" x2="96" y2="310"/>
</g>
<g stroke="#f3ecdc" stroke-opacity=".5" stroke-width="1.1" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M91 157 L96 150 L101 157"/><path d="M91 191 L96 198 L101 191"/>
<path d="M91 269 L96 262 L101 269"/><path d="M91 303 L96 310 L101 303"/>
</g>
<g font-family="'IBM Plex Mono',monospace" font-size="12" font-weight="500" letter-spacing="1.3">
<text transform="translate(160 104) rotate(-25.2)" fill="#e4ded4">%s</text>
<text transform="translate(160 216) rotate(-25.2)" fill="var(--aur, #f3f1ec)">%s</text>
<text transform="translate(160 328) rotate(-25.2)" fill="#c1ae99">%s</text>
</g>
<g font-family="'IBM Plex Mono',monospace" font-size="10.5" font-weight="500" letter-spacing="1.1" fill="#f3ecdc" fill-opacity=".85">
<text x="408" y="246">%s</text>
<text x="408" y="262">%s</text>
</g>
</svg>""" % (l1, l2, l3, side[0], side[1])
    return svg

def sectors_art(loc):
    """Industries hub: the estate platform with one dashed zone per sector."""
    if loc == "fr":
        env = "PROFIL DE MENACES PAR SECTEUR"
        side = ("9", "SECTEURS")
    else:
        env = "THREAT PROFILE BY SECTOR"
        side = ("9", "SECTORS")
    svg = """<svg viewBox="0 0 520 430" fill="none" aria-hidden="true">
<path d="M260 22 L478 152 L260 282 L42 152 Z" fill="#141311" stroke="#f3ecdc" stroke-opacity=".6" stroke-width="1.5"/>
<path d="M260 282 L260 304 M478 152 L478 174 M42 152 L42 174" stroke="#f3ecdc" stroke-opacity=".5" stroke-width="1.2"/>
<path d="M42 174 L260 304 L478 174" stroke="#f3ecdc" stroke-opacity=".55" stroke-width="1.3"/>
<!-- one dashed zone per sector (3x3 isometric tiling of the face) -->
<g stroke="var(--aur, #f3f1ec)" stroke-width="1.4" stroke-dasharray="4 5" fill="none">
<path d="M260 132 L294 152 L260 172 L226 152 Z"/>
<path d="M300 155 L334 175 L300 195 L266 175 Z"/>
<path d="M220 109 L254 129 L220 149 L186 129 Z"/>
<path d="M220 155 L254 175 L220 195 L186 175 Z"/>
<path d="M300 109 L334 129 L300 149 L266 129 Z"/>
<path d="M260 178 L294 198 L260 218 L226 198 Z"/>
<path d="M260 86 L294 106 L260 126 L226 106 Z"/>
<path d="M340 132 L374 152 L340 172 L306 152 Z"/>
<path d="M140 132 L174 152 L140 172 L106 152 Z"/>
</g>
<g fill="var(--aur, #f3f1ec)"><rect x="256" y="148" width="8" height="8"/></g>
<g font-family="'IBM Plex Mono',monospace" font-size="16" font-weight="500" letter-spacing="1.2" fill="var(--aur, #f3f1ec)">
<text x="408" y="139">%s</text>
</g>
<g font-family="'IBM Plex Mono',monospace" font-size="10.5" font-weight="500" letter-spacing="1.2" fill="#f3ecdc" fill-opacity=".85">
<text x="408" y="156">%s</text>
</g>
<g stroke="#f3ecdc" stroke-opacity=".4" stroke-width="1">
<path d="M298 156 L400 156"/>
</g>
<text transform="translate(64 112) rotate(-30.8)" font-family="'IBM Plex Mono',monospace" font-size="10.5" font-weight="500" letter-spacing="1.2" fill="#e4ded4">%s</text>
<g stroke="#f3ecdc" stroke-opacity=".4" stroke-width="1" stroke-dasharray="2 7">
<line x1="260" y1="22" x2="260" y2="2"/><line x1="42" y1="152" x2="16" y2="152"/>
</g>
</svg>""" % (side[0], side[1], env)
    return svg

def services_art(loc):
    """Services hub: the engagement journey — five stages on the platform."""
    if loc == "fr":
        env = "UN ENGAGEMENT, CINQ ÉTAPES"
        side = ("5", "ÉTAPES")
    else:
        env = "ONE ENGAGEMENT, FIVE STAGES"
        side = ("5", "STAGES")
    svg = """<svg viewBox="0 0 520 430" fill="none" aria-hidden="true">
<path d="M260 22 L478 152 L260 282 L42 152 Z" fill="#141311" stroke="#f3ecdc" stroke-opacity=".6" stroke-width="1.5"/>
<path d="M260 282 L260 304 M478 152 L478 174 M42 152 L42 174" stroke="#f3ecdc" stroke-opacity=".5" stroke-width="1.2"/>
<path d="M42 174 L260 304 L478 174" stroke="#f3ecdc" stroke-opacity=".55" stroke-width="1.3"/>
<!-- one dashed zone per journey stage (frame, assess, deploy, operate, drill) -->
<g stroke="var(--aur, #f3f1ec)" stroke-width="1.4" stroke-dasharray="4 5" fill="none">
<path d="M260 132 L294 152 L260 172 L226 152 Z"/>
<path d="M300 109 L334 129 L300 149 L266 129 Z"/>
<path d="M300 155 L334 175 L300 195 L266 175 Z"/>
<path d="M220 109 L254 129 L220 149 L186 129 Z"/>
<path d="M220 155 L254 175 L220 195 L186 175 Z"/>
</g>
<g fill="var(--aur, #f3f1ec)"><rect x="256" y="148" width="8" height="8"/></g>
<g font-family="'IBM Plex Mono',monospace" font-size="16" font-weight="500" letter-spacing="1.2" fill="var(--aur, #f3f1ec)">
<text x="408" y="139">%s</text>
</g>
<g font-family="'IBM Plex Mono',monospace" font-size="10.5" font-weight="500" letter-spacing="1.2" fill="#f3ecdc" fill-opacity=".85">
<text x="408" y="156">%s</text>
</g>
<g stroke="#f3ecdc" stroke-opacity=".4" stroke-width="1">
<path d="M298 156 L400 156"/>
</g>
<text transform="translate(64 112) rotate(-30.8)" font-family="'IBM Plex Mono',monospace" font-size="10.5" font-weight="500" letter-spacing="1.2" fill="#e4ded4">%s</text>
<g stroke="#f3ecdc" stroke-opacity=".4" stroke-width="1" stroke-dasharray="2 7">
<line x1="260" y1="22" x2="260" y2="2"/><line x1="42" y1="152" x2="16" y2="152"/>
</g>
</svg>""" % (side[0], side[1], env)
    return svg

def domain_art(loc, gslug, n=None):
    """Product pages: the domain's wireframe motif as the hero panel."""
    art = _DOMAIN_ART.get(gslug, "")
    color = "var(--aur, #f3f1ec)"
    gname = GROUPS[gslug][loc == "fr"]
    if n:
        cap = ("capabilities" if loc == "en" else "capacités")
        label = "%s · %d %s" % (gname.upper(), n, cap.upper())
    else:
        label = gname.upper()
    return """<svg viewBox="0 0 520 270" fill="none" role="img" aria-label="%s">
<g transform="translate(60 14)">%s</g>
<g stroke="%s" stroke-opacity=".4" stroke-width="1.2" stroke-dasharray="4 6">
<line x1="52" y1="80" x2="52" y2="180"/><line x1="468" y1="80" x2="468" y2="180"/>
</g>
<g font-family="'IBM Plex Mono',monospace" font-size="12" font-weight="500" letter-spacing="1.4" fill="#f3ecdc" fill-opacity=".9">
<text x="46" y="238">%s</text>
</g>
<g fill="%s"><rect x="32" y="227" width="11" height="11"/></g>
</svg>""" % (esc(gname), art, color, esc(label), color)

# ---------------------------------------------------------------------------
def promo_cards(loc):
    s = STRINGS[loc]
    if loc == "fr":
        d1 = "La trajectoire Zero Trust décrite en cinq phases, sans théorie inutile."
    else:
        d1 = "The Zero Trust journey, broken into five phases, without the theory."
    cards = [
        ('<a class="promo-card" href="%s"><span class="promo-badge">%s</span>'
         '<h3>%s</h3><p>%s</p><span class="promo-link">%s <span aria-hidden="true">↗</span></span></a>')
        % (u(loc, "/blog/zero-trust-five-phases"), esc(s["promo1_b"]), esc(s["promo1_t"]), esc(d1), esc(s["promo1_l"])),
        ('<a class="promo-card" href="%s"><span class="promo-badge">%s</span>'
         '<h3>%s</h3><p>%s</p><span class="promo-link">%s <span aria-hidden="true">↗</span></span></a>')
        % (u(loc, "/resources/glossary"), esc(s["promo2_b"]), esc(s["promo2_t"]), esc(s["promo2_d"]), esc(s["promo2_l"])),
    ]
    return "".join(cards)

def stats_band(loc, cls="", bare=False):
    n_prods = len(PRODUCTS); n_ind = len(INDUSTRIES); n_groups = len(GROUPS)
    if loc == "en":
        rows = [(n_groups, "", str(n_groups), "security domains"),
                (n_prods, "+", "%d+" % n_prods, "documented capabilities"),
                (n_ind, "", str(n_ind), "industries served"),
                (len(GLOSSARY), "", str(len(GLOSSARY)), "reference terms defined")]
    else:
        rows = [(n_groups, "", str(n_groups), "domaines de sécurité"),
                (n_prods, "+", "%d+" % n_prods, "capacités documentées"),
                (n_ind, "", str(n_ind), "secteurs couverts"),
                (len(GLOSSARY), "", str(len(GLOSSARY)), "références définies")]
    def _cell(num, suffix, shown, label):
        if num is None:
            return '<div class="stat"><span class="stat-n">%s</span><span class="stat-l">%s</span></div>' % (esc(shown), esc(label))
        return ('<div class="stat"><span class="stat-n" data-count="%d" data-suffix="%s">%s</span>'
                '<span class="stat-l">%s</span></div>') % (num, esc(suffix), esc(shown), esc(label))
    cells = "".join(_cell(n, s, sh, l) for n, s, sh, l in rows)
    if bare:
        return '<div class="stats-in">%s</div>' % cells
    return '<section class="section editorial%s"><div class="container"><div class="stats-in">%s</div></div></section>' % ((" " + cls) if cls else "", cells)

def section(title, inner, cls="", sub=None, idattr=None):
    sid = ' id="%s"' % idattr if idattr else ""
    sub_html = '<p class="lede">%s</p>' % esc(sub) if sub else ""
    h = '<h2>%s</h2>' % esc(title) if title else ""
    inner_sec = 'section--light' in cls or 'alt' in cls
    return '<section class="section reveal %s"%s><div class="container"><div class="section-head">%s%s</div>%s</div></section>' % (cls, sid, h, sub_html, inner)

def cards(items, cls="grid cards"):
    cells = []
    for i, (t, d) in enumerate(items):
        cells.append('<article class="card"><span class="card-ico">%s</span><h3>%s</h3><p>%s</p></article>'
                     % (icon(SECTION_ICON[i % len(SECTION_ICON)]), esc(t), esc(d)))
    return '<div class="%s">%s</div>' % (cls, "".join(cells))

def link_cards(items, more=None, cls=None):
    # v115 : more = libellé localisé de l'affordance (sinon flèche seule,
    # lue « glyphe orphelin » par le VLM sur les cartes non étiquetées).
    # v116 : cls — la convention « 4 cartes → 2×2 » n'était pas pilotable ici
    # (10 cartes secteurs laissaient une orpheline en 3 colonnes).
    if cls is None:
        cls = "grid cards cards-2" if len(items) in (2, 4) else "grid cards"
    tail = ('<span class="card-more" aria-hidden="true">%s</span>' % esc(more)) if more else '<span class="card-more" aria-hidden="true">↗</span>'
    cells = []
    for href, t, d in items:
        cells.append('<a class="card card-link" href="%s"><span class="card-ico">%s</span><h3>%s</h3><p>%s</p>%s</a>'
                     % (esc(href), icon(SECTION_ICON[len(cells) % len(SECTION_ICON)]), esc(t), esc(d or ""), tail))
    return '<div class="%s">%s</div>' % (cls, "".join(cells))

def list_block(items, numbered=False):
    if numbered:
        lis = "".join('<li><span class="num">%02d</span><p>%s</p></li>' % (i + 1, esc(x)) for i, x in enumerate(items))
    else:
        lis = "".join('<li><span>%s</span><p>%s</p></li>' % (icon(SECTION_ICON[i % len(SECTION_ICON)], "ico ico-sm"), esc(x)) for i, x in enumerate(items))
    return '<ol class="use-list">%s</ol>' % lis

def faq(items):
    det = "".join('<details class="faq-item"><summary><span class="faq-q">%s</span>'
                  '<span class="faq-x" aria-hidden="true"></span></summary>'
                  '<div class="faq-a"><p>%s</p></div></details>'
                  % (esc(q), esc(a)) for q, a in items)
    # Chantier 76 : < 5 questions → colonne unique recentrée (56rem) ; la
    # grille 2 colonnes ne se justifie que pour des listes longues — 3 items
    # en 2 colonnes laissaient la seconde quasi vide (retour VLM pricing).
    cls = "faq faq--single" if len(items) < 5 else "faq"
    return '<div class="%s">%s</div>' % (cls, det)

# ---------------------------------------------------------------------------
# Vision statement section (light, centered, watermark — reference signature)
def vision_section(loc, statement, num=None, emph=None):
    """Manifeste (clair, centré, filigrane — signature du référent).
    Chantier 55 : le widget pointe sur la note d'inventaire cryptographique
    (l'article opérationnel du sujet du site) au lieu de la note Zero Trust
    générique — la page d'accueil est post-quantique d'abord.
    Chantier 93 (pattern 3 du référent, capture 3 — « AI-driven » en pâle
    dans le grand titre) : emph = fragment du statement rendu en couleur
    pâle à l'intérieur du texte, copie exacte du pattern d'emphase mixte."""
    if loc == "fr":
        k = "Notre vision"
        w_label = "Blog"
        w_title = "Inventaire cryptographique : où se cache vraiment RSA"
        w_close = "Fermer"
    else:
        k = "Our vision"
        w_label = "Blog"
        w_title = "Cryptographic inventory: where RSA actually hides"
        w_close = "Close"
    mark = ('<div class="vision-mark">%s</div>' % logo_svg("vm", dark=False, small=True))
    # Chantier 70 : le widget blog compact est RETIRÉ de la section vision —
    # avec celui du hero, la home en affichait deux, effet « pops superposés »
    # (défaut VLM 70) ; la section rend le statement seul, sobre.
    # v25 (chantier 84, master §3 — audit §2.1.4) : le raccord sombre→clair
    # devient une BANDE DE JONCTION délibérée de 24 px (hairline + numéro de
    # section mono) posée sur le bord BAS de la bande média v23 — la vraie
    # collision frontale constatée était la coupe franche bande→papier.
    # La seam vit DANS la section (absolute, top = hauteur de bande) ; la
    # seam de sortie marque le retour papier→encre.
    seam_in = ('<div class="seam seam--in" aria-hidden="true">'
               '<span class="seam-num">%s</span><span class="seam-rule"></span></div>' % esc(num or "01"))
    seam_out = '<div class="seam seam--out" aria-hidden="true"><span class="seam-rule"></span><span class="seam-num">%s</span></div>' % esc(num or "01")
    # CHANTIER 107 (captures 0044/0046 — directive 2) : le statement est
    # découpé en lignes sémantiques .rv-ln (une par phrase) pour la
    # révélation ligne par ligne au scroll — la ligne courante passe à
    # l'encre pleine, les traversées restent pâles. L'emphase pâle existante
    # (pattern 3 du 93) reste DANS sa ligne. Sans JS / reduced-motion : le
    # statement rend comme avant (encre 2) — aucun contenu perdu.
    import re as _re
    _lines = [x for x in _re.split(r"(?<=[.!?])\s+", statement.strip()) if x]
    if len(_lines) < 2:
        _lines = [statement.strip()]
    _parts = []
    for _ln in _lines:
        _h = esc(_ln)
        if emph and emph in _ln:
            _h = _h.replace(esc(emph), '<em class="vision-emph">%s</em>' % esc(emph), 1)
        _parts.append('<span class="rv-ln">%s</span>' % _h)
    st_html = "".join(_parts)
    return ('<section class="vision-sec reveal">%s<div class="container">'
            '<p class="eyebrow">%s</p>'
            '<p class="vision-statement">%s</p>%s</div></section>' % (
        seam_in, esc(k), st_html, mark) + seam_out)

# ---------------------------------------------------------------------------
# Program flow — diagramme éditorial v21 (fine linéaire, zéro console mock).
# Trois mouvements + boucle fermée ; specs numérotées en ral.
def layer_diagram(loc):
    if loc == "fr":
        k = "Le programme"
        lead = "Les produits posent les contrôles ; les opérations les maintiennent vivants — et chaque incident referme la boucle."
        steps = [
            ("Poser les contrôles", "Sept domaines, des contrôles explicites — déployés, documentés, sur une seule carte."),
            ("Opérer la veille", "Surveillance continue, triage, réponse : l'équipe qui tient ses délais."),
            ("Prouver les résultats", "Détections démontrées, réponse mesurée, preuves vérifiables — le programme se lit."),
        ]
        loop_k = "Boucle fermée"
        loop = "détecter → contenir → corriger → apprendre"
        spec = [("Télémétrie partagée", "Un seul plan de signal pour tout le programme — chaque détection alimente les contrôles, chaque contrôle renvoie sa preuve.", ["1 plan de signal"]),
                ("Réponse en boucle fermée", "Détecter, contenir, corriger, apprendre — chaque incident referme la boucle sur la carte du programme.", ["détecter → apprendre"]),
                ("Un fichier programme", "Sept domaines, une seule carte : plus de tableaux disparates, une traçabilité de bout en bout.", ["7 domaines", "31+ capacités"]),
                ("Responsabilité nommée", "Une équipe désignée, joignable, qui répond de la boucle entière — pas un ticket dans le vide.", ["astreinte continue", "contact direct"])]
    else:
        k = "The program"
        lead = "Products set the controls; operations keep them alive — and every incident closes the loop."
        steps = [
            ("Set the controls", "Seven domains, explicit controls — deployed, documented, on a single map."),
            ("Operate the watch", "Continuous monitoring, triage, response: the team that holds its deadlines."),
            ("Prove the results", "Demonstrated detections, measured response, verifiable evidence — the program reads."),
        ]
        loop_k = "Closed loop"
        loop = "detect → contain → fix → learn"
        spec = [("Shared telemetry", "One signal plane for the whole program — every detection feeds the controls, every control returns its proof.", ["1 signal plane"]),
                ("Closed-loop response", "Detect, contain, fix, learn — every incident closes the loop back into the program map.", ["detect → learn"]),
                ("One program file", "Seven domains, one map: no scattered spreadsheets, end-to-end traceability.", ["7 domains", "31+ capabilities"]),
                ("Named accountability", "A named team on call, answerable for the whole loop — not a ticket into the void.", ["continuous watch", "direct line"])]
    steps_html = "".join(
        '<div class="prog-step"><span class="prog-n">%02d</span><h3>%s</h3><p>%s</p></div>' % (
            i + 1, esc(t), esc(d)) for i, (t, d) in enumerate(steps))
    loop_html = ('<p class="prog-loop"><span class="prog-loop-k">%s</span>%s</p>') % (esc(loop_k), esc(loop))
    specs = "".join(
        '<div class="lspec" tabindex="0"><div class="lspec-head"><span class="lspec-n">%02d</span><h3 class="lspec-t">%s</h3></div>'
        '<p class="lspec-d">%s</p><div class="lspec-chips">%s</div></div>' % (
            i + 1, esc(t), esc(d), "".join('<span class="chip-mini">%s</span>' % esc(c) for c in chips))
        for i, (t, d, chips) in enumerate(spec))
    return ('<section class="section layer-sec bg-grid reveal"><div class="container">'
            '<div class="section-head"><h2>%s</h2><p class="lede">%s</p></div>'
            '<div class="prog-flow">%s</div>%s'
            '<div class="layer-specs">%s</div>'
            '</div></section>') % (esc(k), esc(lead), steps_html, loop_html, specs)

# ---------------------------------------------------------------------------
# Domain rail — media cards carousel (reference signature)
# v23 : vignettes « photographiques » par domaine (gradients de scène + silhouettes),
# pas de line-art — référence SCR-005 (cartes image + texte).
_DOMAIN_ART = {
 "network-security": '<defs><linearGradient id="dn1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#232b33"/><stop offset="1" stop-color="#5c6a78"/></linearGradient></defs><rect width="400" height="192" fill="url(#dn1)"/><path d="M0 150 L80 118 L150 142 L230 108 L310 136 L400 112 V192 H0 Z" fill="#0d1015" opacity=".9"/><path d="M0 168 L90 140 L180 162 L270 132 L360 158 L400 148 V192 H0 Z" fill="#080a0d"/><circle cx="316" cy="46" r="4" fill="#fcff55"/><circle cx="352" cy="66" r="3" fill="#fcff55" opacity=".7"/><path d="M316 46 L352 66 L368 44" stroke="#fcff55" stroke-width="1.2" fill="none" opacity=".6"/>',
 "sase-zero-trust": '<defs><linearGradient id="dn2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c3138"/><stop offset="1" stop-color="#8d99a8"/></linearGradient></defs><rect width="400" height="192" fill="url(#dn2)"/><circle cx="200" cy="96" r="74" fill="none" stroke="#e4ded4" stroke-opacity=".7" stroke-width="1.6" stroke-dasharray="4 9"/><circle cx="200" cy="96" r="40" fill="none" stroke="#e4ded4" stroke-opacity=".9" stroke-width="1.6"/><circle cx="200" cy="96" r="7" fill="#fcff55"/><circle cx="274" cy="96" r="4" fill="#e4ded4"/>',
 "endpoint-xdr": '<defs><linearGradient id="dn3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2317"/><stop offset="1" stop-color="#8a734f"/></linearGradient></defs><rect width="400" height="192" fill="url(#dn3)"/><rect x="128" y="42" width="144" height="92" rx="3" fill="#0c0c0c" opacity=".55" stroke="#c1ae99" stroke-opacity=".8"/><path d="M138 60 h124 M138 78 h96 M138 96 h110 M138 114 h72" stroke="#c1ae99" stroke-opacity=".65"/><rect x="230" y="102" width="26" height="20" fill="none" stroke="#fcff55" stroke-opacity=".9"/><path d="M0 158 L70 132 L140 154 L220 124 L300 150 L400 128 V192 H0 Z" fill="#0d0b07" opacity=".9"/>',
 "security-operations": '<defs><linearGradient id="dn4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c222b"/><stop offset="1" stop-color="#4c5b6e"/></linearGradient></defs><rect width="400" height="192" fill="url(#dn4)"/><circle cx="200" cy="96" r="72" fill="none" stroke="#e4ded4" stroke-opacity=".4" stroke-width="1.5"/><circle cx="200" cy="96" r="46" fill="none" stroke="#e4ded4" stroke-opacity=".6" stroke-width="1.5"/><circle cx="200" cy="96" r="18" fill="none" stroke="#e4ded4" stroke-opacity=".9" stroke-width="1.6"/><path d="M200 96 L258 38" stroke="#fcff55" stroke-width="2"/><circle cx="258" cy="38" r="4" fill="#fcff55"/>',
 "cloud-security": '<defs><linearGradient id="dn5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26303c"/><stop offset="1" stop-color="#7f93aa"/></linearGradient></defs><rect width="400" height="192" fill="url(#dn5)"/><path d="M96 132 L200 76 L304 132 L200 188 Z" fill="#0e1319" opacity=".92"/><path d="M96 96 L200 40 L304 96 L200 152 Z" fill="#182230" opacity=".92"/><path d="M200 40 V76 M96 96 V132 M304 96 V132" stroke="#aebfce" stroke-opacity=".5"/>',
 "identity-security": '<defs><linearGradient id="dn6" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#24211b"/><stop offset="1" stop-color="#7d7462"/></linearGradient></defs><rect width="400" height="192" fill="url(#dn6)"/><circle cx="200" cy="82" r="26" fill="none" stroke="#e4ded4" stroke-width="1.8"/><path d="M152 150 a48 48 0 0 1 96 0" fill="none" stroke="#e4ded4" stroke-width="1.8"/><circle cx="200" cy="82" r="4.5" fill="#fcff55"/><path d="M200 16 V30 M200 172 V186 M120 96 H134 M266 96 H280" stroke="#e4ded4" stroke-opacity=".4"/>',
 "ai-security": '<defs><linearGradient id="dn7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f1a26"/><stop offset="1" stop-color="#6e5f85"/></linearGradient></defs><rect width="400" height="192" fill="url(#dn7)"/><rect x="140" y="48" width="120" height="84" rx="3" fill="#0c0c0c" opacity=".5" stroke="#e4ded4" stroke-opacity=".75"/><path d="M170 74 l9 20 20 9 -20 9 -9 20 -9 -20 -20 -9 20 -9 z" fill="#e4ded4" fill-opacity=".9"/><path d="M226 92 h22 M226 106 h16" stroke="#e4ded4" stroke-opacity=".7"/><circle cx="316" cy="56" r="3.5" fill="#fcff55"/><circle cx="348" cy="88" r="2.5" fill="#fcff55" opacity=".7"/><circle cx="330" cy="126" r="3" fill="#fcff55" opacity=".5"/><path d="M316 56 L348 88 L330 126" stroke="#fcff55" stroke-width="1" fill="none" opacity=".5"/>',
}

def iso_layers(loc):
    """v23 pass 16 (SCR-007) : deux plaques iso MINCES au trait clair (pas de
    faces remplies), contenues et centrées, connecteurs ancrés aux étiquettes
    (lavande référent pour l'orchestration), viewBox sans débord."""
    if loc == "fr":
        b1 = "ORCHESTRATION DES MISSIONS"; b2 = "AUTONOMIE DE LA PLATEFORME"
    else:
        b1 = "MISSION ORCHESTRATION"; b2 = "PLATFORM AUTONOMY"

    def chip(x, y, label, bg):
        w = int(8.75 * len(label)) + 44
        return ('<g transform="translate(%d %d)" font-family="\'IBM Plex Mono\',monospace" '
                'font-size="12.5" font-weight="600" letter-spacing="1.2">'
                '<rect width="%d" height="30" fill="%s"/>'
                '<rect x="11" y="11" width="8" height="8" fill="#0c0c0c"/>'
                '<text x="28" y="20" fill="#0c0c0c">%s</text></g>') % (
            x, y, w, bg, esc(label))

    c1 = chip(64, 40, b1, "#b3a6d9")   # lavande mesurée sur le référent
    c2 = chip(610, 506, b2, "#fcff55") # acide, en bas à droite (référent)
    svg = ('<svg viewBox="0 0 900 560" fill="none" role="img" '
           'aria-label="Two-layer autonomy model" class="iso-svg">'
           # -- dalle haute (MISSION ORCHESTRATION)
           '<g stroke="#f3f1ec" stroke-width="1.4">'
           '<path d="M450 120 L250 210 L450 300 L650 210 Z"/>'
           '<path d="M250 210 L250 240 L450 330 L450 300 Z" stroke-opacity=".6"/>'
           '<path d="M650 210 L650 240 L450 330 L450 300 Z" stroke-opacity=".6"/>'
           '</g>'
           # -- dalle basse (PLATFORM AUTONOMY), pile compacte dessous
           '<g stroke="#f3f1ec" stroke-width="1.4" stroke-opacity=".9">'
           '<path d="M450 330 L318 393 L450 456 L582 393 Z"/>'
           '<path d="M318 393 L318 419 L450 482 L450 456 Z" stroke-opacity=".6"/>'
           '<path d="M582 393 L582 419 L450 482 L450 456 Z" stroke-opacity=".6"/>'
           '</g>'
           # -- connecteurs COUDÉS (angles droits) + ancrages carrés
           '<g stroke="#f3f1ec" stroke-opacity=".8" stroke-width="1.3">'
           '<path d="M236 70 V174 H330"/>'
           '<path d="M600 506 V423 H582"/>'
           '</g>'
           '<g fill="#f3f1ec" fill-opacity=".95">'
           '<rect x="324" y="168" width="12" height="12"/>'
           '<rect x="576" y="417" width="12" height="12"/>'
           '</g>'
           '%s%s'
           '</svg>') % (c1, c2)
    return ('<section class="section iso-sec"><div class="container">'
            '<div class="iso-wrap">%s</div></div></section>') % svg

# ---------------------------------------------------------------------------
# Join band (careers — scrim panel over dark, reference anatomy)
def join_band(loc):
    if loc == "fr":
        k = "Rejoindre la mission"
        st = "Harch Security grandit et recrute des ingénieurs exigeants."
        d = ""
        c1 = "Carrières"; c2 = "Nous rejoindre"
    else:
        k = "Join the mission"
        st = "Harch Security is growing and hiring exacting engineers."
        d = ""
        c1 = "Careers"; c2 = "Join us"
    # CHANTIER 112 : la bande rejoint une VRAIE photographie (Commons,
    # licence libre — bureau moderne, 1920px, calage exact du ratio).
    art = ('<picture class="join-media-fallback">'
           '<img src="/assets/img/band-join.jpg" alt="%s" '
           'loading="lazy" decoding="async" width="1920" height="724"></picture>') % (
        esc("Modern office lounge, shared workspace" if loc == "en"
            else "Espace de repos d'un bureau moderne, espace partagé"))
    # v23 pass 19 (SCR-001) : photo nette plein cadre + voile brun translucide
    # droit ; label et titre en haut du panneau, CTA ancrés en bas.
    return ('<section class="join-band">'
            '<div class="join-media">%s</div>'
            '<div class="join-scrim"><div class="container join-in">'
            '<p class="eyebrow join-k">%s</p>'
            '<h2 class="join-h">%s</h2>%s'
            '<div class="join-cta"><a class="btn btn-light btn-lg" href="%s"><span>%s</span></a>'
            '<a class="join-roles" href="%s"><span>%s</span><span aria-hidden="true">↗</span></a></div>'
            '</div></div></section>') % (
        art, esc(k), esc(st), ('<p class="join-d">%s</p>' % esc(d)) if d else "",
        # chantier 70 : 1 CTA primaire (Nous rejoindre) + lien Carrières discret
        u(loc, "/get-started"), esc(c2), u(loc, "/careers"), esc(c1))

# ---------------------------------------------------------------------------
def zt_shift_diagram(loc):
    """CHANTIER 113 (Wave C) — diagramme technique original pour la page
    solution « Transformation Zero Trust » : le basculement AVANT/APRÈS
    (périmètre implicite → accès explicite vérifié), filaire monochrome,
    vocabulaire du registre. Aucune photographie : le zero trust est un
    concept spatial — un schéma le dit mieux qu'une photo (directive 113,
    « a strong technical diagram can be better than a generic photo »)."""
    if loc == "fr":
        sec_k = "Le basculement, dessiné"
        sec_s = ("de la confiance implicite de périmètre à l'accès explicite vérifié — "
                 "le même mouvement, acte par acte")
        before_k = "AVANT — périmètre implicite"
        before_n = "tout ce qui est à l'intérieur est réputé fiable"
        after_k = "APRÈS — accès explicite et vérifié"
        after_n = "chaque accès porte sa preuve"
        res = "ressource"; usr = "utilisateur"; gate = "vérifier"
        inside = "réseau = confiance"
        loop = "aucune frontière implicite — chaque chemin est vérifié"
    else:
        sec_k = "The shift, drawn"
        sec_s = ("from implicit perimeter trust to explicit verified access — "
                 "the same movement, act by act")
        before_k = "BEFORE — implicit perimeter"
        before_n = "everything inside is believed"
        after_k = "AFTER — explicit verified access"
        after_n = "every access carries its proof"
        res = "resource"; usr = "user"; gate = "verify"
        inside = "network = trust"
        loop = "no implicit boundary — every path is verified"
    # panneau AVANT : une frontière épaisse, des nœuds « dedans donc cru »
    before = """<svg viewBox="0 0 340 240" fill="none" aria-hidden="true">
<g stroke="var(--ink-3)" stroke-width="1.2" stroke-dasharray="6 5" fill="none">
<rect x="40" y="34" width="260" height="172" rx="14"/></g>
<g stroke="var(--ink-2)" stroke-width="1.4" fill="none">
<rect x="84" y="74" width="46" height="34" rx="3"/>
<rect x="204" y="64" width="46" height="34" rx="3"/>
<rect x="146" y="140" width="46" height="34" rx="3"/>
<rect x="240" y="146" width="46" height="34" rx="3"/></g>
<g stroke="var(--hairline-2)" stroke-width="1" stroke-dasharray="2 4">
<line x1="130" y1="91" x2="204" y2="81"/><line x1="107" y1="108" x2="146" y2="140"/>
<line x1="227" y1="98" x2="240" y2="146"/><line x1="169" y1="140" x2="240" y2="163"/></g>
<g font-family="'IBM Plex Mono',monospace" font-size="9.5" letter-spacing="1">
<text x="40" y="24" fill="var(--ink-3)">%s</text>
<text x="52" y="132" fill="var(--ink-3)" opacity=".85">%s</text>
<text x="90" y="66" fill="var(--ink-3)">·</text></g>
<g font-family="'IBM Plex Mono',monospace" font-size="8.5" fill="var(--ink-3)">
<text x="86" y="120">%s</text><text x="206" y="110">%s</text>
<text x="148" y="186">%s</text><text x="242" y="192">%s</text></g>
</svg>""" % (esc("AVANT" if loc == "fr" else "BEFORE"), esc(inside), esc(res), esc(res), esc(res), esc(res))
    # panneau APRÈS : plus de frontière — chaque ressource porte sa micro-
    # frontière, chaque chemin passe par un portillon vérifié (accent acide)
    after = """<svg viewBox="0 0 340 240" fill="none" aria-hidden="true">
<g stroke="var(--ink-2)" stroke-width="1.4" fill="none">
<rect x="78" y="70" width="46" height="34" rx="3"/>
<rect x="196" y="58" width="46" height="34" rx="3"/>
<rect x="136" y="138" width="46" height="34" rx="3"/>
<rect x="232" y="144" width="46" height="34" rx="3"/></g>
<g stroke="var(--ink-3)" stroke-width=".9" stroke-dasharray="3 4" fill="none">
<circle cx="101" cy="87" r="34"/><circle cx="219" cy="75" r="34"/>
<circle cx="159" cy="155" r="34"/><circle cx="255" cy="161" r="34"/></g>
<g stroke="var(--hairline-2)" stroke-width="1" stroke-dasharray="2 4">
<line x1="124" y1="84" x2="160" y2="76"/><line x1="102" y1="104" x2="140" y2="138"/>
<line x1="219" y1="92" x2="236" y2="144"/><line x1="173" y1="155" x2="232" y2="161"/></g>
<g font-family="'IBM Plex Mono',monospace" font-size="8.5" fill="var(--acid)">
<text x="118" y="80">▸ %s</text><text x="106" y="128">▸ %s</text>
<text x="222" y="122">▸ %s</text><text x="178" y="178">▸ %s</text></g>
<g font-family="'IBM Plex Mono',monospace" font-size="9.5" letter-spacing="1" fill="var(--ink-3)">
<text x="40" y="24">%s</text></g>
<g font-family="'IBM Plex Mono',monospace" font-size="8.5" fill="var(--ink-3)">
<text x="78" y="116">%s</text><text x="196" y="104">%s</text>
<text x="136" y="184">%s</text><text x="232" y="190">%s</text></g>
</svg>""" % (esc(gate), esc(gate), esc(gate), esc(gate), esc("APRÈS" if loc == "fr" else "AFTER"), esc(res), esc(res), esc(res), esc(res))
    # flèche de basculement entre les deux panneaux
    arrow = ('<div class="zt-arrow" aria-hidden="true"><span>→</span>'
             '<span class="zt-arrow-k">%s</span></div>') % (
        esc("the shift" if loc == "en" else "le basculement"))
    return ('<section class="section zt-sec"><div class="container">'
            '<div class="section-head"><h2>%s</h2><p class="lede">%s</p></div>'
            '<div class="zt-grid"><figure class="zt-pane"><figcaption class="zt-cap">'
            '<span class="zt-cap-k">%s</span><span>%s</span></figcaption>%s</figure>%s'
            '<figure class="zt-pane"><figcaption class="zt-cap">'
            '<span class="zt-cap-k">%s</span><span>%s</span></figcaption>%s</figure></div>'
            '<p class="zt-note">%s</p>'
            '</div></section>') % (
        esc(sec_k), esc(sec_s),
        esc(before_k), esc(before_n), before, arrow,
        esc(after_k), esc(after_n), after,
        esc(inside + " → " + loop if loc == "en" else inside + " → " + loop))

# ---------------------------------------------------------------------------
def mdr_line_diagram(loc):
    """CHANTIER 113 (Wave C) — diagramme technique original pour la page
    service MDR : la ligne 24/7 (télémétrie → détection → investigation →
    action) en style filaire, avec la boucle continue. Comble le défaut
    VLM (« gros blanc entre le statut et l'intro — le rythme s'effondre »)
    par un artefact de service, pas une photo d'équipe/SOC (la photo
    contredirait « sans construire un SOC »)."""
    if loc == "fr":
        k = "La ligne, 24h/24"
        s = ("ce que la ligne transporte en continu — télémétrie, détection, "
             "investigation, action — et ce qu'elle rapporte")
        st = [("TÉLÉMÉTRIE", "les flux entrent dans la ligne"),
              ("DÉTECTION", "un signal se lève, qualifié"),
              ("INVESTIGATION", "le signal devient un fait"),
              ("ACTION", "le fait devient une réponse écrite")]
        back = "la ligne ne s'arrête pas — chaque action retourne à la télémétrie"
        meas = "mesuré en minutes, pas en discours"
    else:
        k = "The line, 24/7"
        s = ("what the line carries continuously — telemetry, detection, "
             "investigation, action — and what it reports back")
        st = [("TELEMETRY", "the flows enter the line"),
              ("DETECTION", "a signal rises, qualified"),
              ("INVESTIGATION", "the signal becomes a fact"),
              ("ACTION", "the fact becomes a written response")]
        back = "the line never stops — every action returns to telemetry"
        meas = "measured in minutes, not in words"
    # stations
    glyphs = [
        # télémétrie : trois points qui affluent
        '<circle cx="0" cy="0" r="2.6" fill="var(--ink-2)"/>'
        '<circle cx="9" cy="-3" r="2.2" fill="var(--ink-2)" opacity=".7"/>'
        '<circle cx="7" cy="6" r="2" fill="var(--ink-2)" opacity=".5"/>',
        # détection : signal qui se lève
        '<path d="M-8 6 L-3 6 L0 -6 L3 6 L8 6" stroke="var(--acid)" stroke-width="1.6" fill="none"/>',
        # investigation : loupe
        '<circle cx="-1" cy="-1" r="6" stroke="var(--ink-2)" stroke-width="1.5" fill="none"/>'
        '<line x1="3.5" y1="3.5" x2="8" y2="8" stroke="var(--ink-2)" stroke-width="1.5"/>',
        # action : flèche
        '<path d="M-8 0 H6 M2 -4 L7 0 L2 4" stroke="var(--acid)" stroke-width="1.7" fill="none"/>',
    ]
    W, H = 760, 190
    xs = [80, 270, 470, 665]
    parts = ['<svg class="mdr-line-svg" viewBox="0 0 %d %d" role="img" '
            'aria-label="%s">' % (W, H,
            esc("The MDR line: telemetry, detection, investigation, action" if loc == "en"
                else "La ligne MDR : télémétrie, détection, investigation, action"))]
    # axe
    parts.append('<line x1="24" y1="96" x2="%d" y2="96" stroke="var(--ink-3)" '
                 'stroke-width="1.2" stroke-dasharray="1 5"/>' % (W - 24))
    for (label, cap), x, g in zip(st, xs, glyphs):
        parts.append('<line x1="%d" y1="88" x2="%d" y2="104" stroke="var(--ink-2)" '
                     'stroke-width="1.6"/>' % (x, x))
        parts.append('<g transform="translate(%d 62)">%s</g>' % (x, g))
        parts.append('<g font-family="\'IBM Plex Mono\',monospace" font-size="9.5" '
                     'letter-spacing="1.4" fill="var(--ink-1)">'
                     '<text x="%d" y="128" text-anchor="middle">%s</text></g>'
                     % (x, esc(label)))
        parts.append('<g font-family="\'IBM Plex Mono\',monospace" font-size="8.5" '
                     'fill="var(--ink-3)"><text x="%d" y="146" text-anchor="middle">%s</text></g>'
                     % (x, esc(cap)))
        if x != xs[-1]:
            nx = xs[xs.index(x) + 1]
            parts.append('<path d="M%d 96 H%d" stroke="var(--hairline-2)" '
                         'stroke-width="1"/>' % (x + 8, nx - 10))
            parts.append('<path d="M%d 92 L%d 96 L%d 100" stroke="var(--ink-3)" '
                         'stroke-width="1.2" fill="none"/>' % (nx - 12, nx - 6, nx - 12))
    # boucle 24/7 : retour discret sous l'axe
    parts.append('<path d="M665 112 C 620 168, 120 168, 80 112" stroke="var(--acid)" '
                 'stroke-width="1" stroke-dasharray="3 6" fill="none" opacity=".8"/>')
    parts.append('<path d="M84 116 L78 108 L88 108" stroke="var(--acid)" '
                 'stroke-width="1.2" fill="none" opacity=".8"/>')
    parts.append('<text x="380" y="178" text-anchor="middle" font-family='
                 "'IBM Plex Mono',monospace" ' font-size="8.5" letter-spacing="1.2" '
                 'fill="var(--ink-3)">%s</text>' % esc(back))
    parts.append('</svg>')
    svg = "".join(parts)
    # variante mobile : index vertical lisible (le SVG 760-wide tombe à
    # ~4,9 px de texte effectif à 390 px — même convention que chain-m)
    m_list = "".join(
        '<li><span class="mdr-m-n">%02d</span><span class="mdr-m-t">%s</span>'
        '<span class="mdr-m-c">%s</span></li>' % (i + 1, esc(l), esc(c))
        for i, (l, c) in enumerate(st))
    return ('<section class="section mdr-sec"><div class="container">'
            '<div class="section-head"><h2>%s</h2><p class="lede">%s</p></div>'
            '%s<ul class="mdr-m" aria-label="%s">%s</ul>'
            '<p class="mdr-meas">%s</p></div></section>') % (
        esc(k), esc(s), svg,
        esc("the four stations" if loc == "en" else "les quatre stations"),
        m_list, esc(meas))

# ---------------------------------------------------------------------------
def interlude_band(loc, img, w, h, eyebrow, statement, credit, alt_en, alt_fr):
    """CHANTIER 113 — Wave A : pause éditoriale pleine page entre les
    sections denses du milieu de la home. Une photographie réelle, une
    phrase, un crédit visible — pas de CTA (c'est une respiration, pas un
    panneau commercial). Variantes responsive -960/-640, dimensions
    explicites (zéro CLS), alt bilingue, lazy + async. Le traitement
    chromatique sombre est porté par le CSS (.interlude-media img filter,
    même famille que join-band) — l'original n'est jamais re-tonné."""
    base = img.rsplit(".", 1)[0]
    art = ('<picture class="interlude-media-fallback">'
           '<img src="/assets/img/%s" '
           'srcset="/assets/img/%s-960.jpg 960w, /assets/img/%s-640.jpg 640w" '
           'sizes="100vw" alt="%s" loading="lazy" decoding="async" '
           'width="%d" height="%d"></picture>') % (
        img, base, base,
        esc(alt_en if loc == "en" else alt_fr), w, h)
    return ('<section class="interlude">'
            '<div class="interlude-media">%s</div>'
            '<div class="interlude-scrim"><div class="container interlude-in">'
            '<p class="eyebrow interlude-k">%s</p>'
            '<p class="interlude-st">%s</p>'
            '<p class="interlude-credit">%s</p>'
            '</div></div></section>') % (
        art, esc(eyebrow), esc(statement), esc(credit))

# ---------------------------------------------------------------------------
def _cta_band(loc):
    """Get-in-touch band — taupe, asymmetric (reference signature)."""
    s = STRINGS[loc]
    if loc == "fr":
        k = "Nous contacter"
        st = ("Pour discuter de capacités, de partenariats ou d'exigences de sécurité précises, contactez notre équipe. "
              "Toute demande est traitée avec discrétion et priorité.")
        l1 = "Demander une démo"; l2 = "Voir les solutions"; l3 = "Contactez-nous"
        tag = "Sécurité d'entreprise — de bout en bout."
        legal = "HARCH SECURITY 2026 · TOUS DROITS RÉSERVÉS"
        sla = []
    else:
        k = "Get in touch"
        st = ("To discuss capabilities, partnerships, or specific security requirements, please contact our team. "
              "All enquiries are handled with the highest level of discretion and priority.")
        l1 = "Request a demo"; l2 = "See the solutions"; l3 = "Contact us"
        tag = "Enterprise security — end to end."
        sla = []
    sla_html = ('<ul class="cta-sla">%s</ul>' % "".join(
        '<li><b>%s</b><span>%s</span></li>' % (esc(a), esc(b)) for a, b in sla)) if sla else ""
    mark = logo_svg("cta-mark", dark=False, small=True)
    btn = ('<a class="btn btn-dark btn-lg" href="%s"><span>%s</span></a>' % (u(loc, "/contact"), esc(l3)))
    return ('<section class="cta-band">%s<div class="cta-in">'
            '<p class="eyebrow">%s</p>'
            '<div class="cta-main"><p class="cta-lede">%s</p>%s%s</div>'
            '</div></section>') % (mark, esc(k), esc(st), sla_html, btn)

# ---------------------------------------------------------------------------
# Principles stack — sticky light cards, numbered 01/02/03 (reference anatomy:
# full-viewport light cards stacked over a dark page, number top-left, title
# and body in a right-hand column)
def principles_stack(loc, items, kick):
    """items: list of (num, title, body) — 3 cards."""
    cards = []
    for i, (num, title, body) in enumerate(items):
        cards.append(
            '<article class="stack-card" style="--i:%d">'
            '<span class="stack-n">%s</span>'
            '<div class="stack-copy"><h3 class="stack-t">%s</h3><p class="stack-d">%s</p></div>'
            '</article>' % (i, esc(num), esc(title), esc(body)))
    return ('<section class="stack-sec"><div class="container">'
            '<p class="stack-k">%s</p>'
            '<div class="stack-cards">%s</div>'
            '</div></section>') % (esc(kick), "".join(cards))

# ---------------------------------------------------------------------------
# Loop strip — numbered horizontal panels, one isometric line-art scene per
# step, paragraph under the art (reference: CORE OPERATIONAL LOOP)
def loop_strip(loc, kick, steps, more=None):
    """steps: list of (num, title, body, art_key)."""
    arts = {
     "triage": """<svg viewBox="0 0 300 190" fill="none" aria-hidden="true"><g stroke="#e4ded4" stroke-width="1.4">
<path d="M60 150 L150 100 L240 150 L150 200 Z" transform="translate(0,-14)"/>
<path d="M60 136 L150 86 L240 136" stroke-opacity=".45" stroke-dasharray="3 6"/>
<path d="M150 8 L150 30 M92 44 L108 58 M208 44 L192 58" stroke-opacity=".7"/>
<path d="M96 24 L104 30 M204 24 L196 30" stroke-opacity=".7"/></g>
<g fill="#e4ded4"><rect x="146" y="26" width="8" height="8"/><circle cx="90" cy="20" r="3.5"/><circle cx="210" cy="20" r="3.5"/></g>
<path d="M90 20 L150 34 L210 20" stroke="#e4ded4" stroke-opacity=".5" stroke-dasharray="3 5"/>
<g stroke="#f3ecdc" stroke-opacity=".55" stroke-width="1.2"><path d="M70 172 h36 M70 180 h24"/></g></svg>""",
     "contain": """<svg viewBox="0 0 300 190" fill="none" aria-hidden="true"><g stroke="var(--aur, #f3f1ec)" stroke-width="1.4">
<path d="M40 120 L150 58 L260 120 L150 182 Z" stroke-opacity=".8"/>
<path d="M70 104 L150 60 L230 104" stroke-dasharray="4 5" stroke-opacity=".9"/>
<path d="M70 104 L150 148 L230 104" stroke-dasharray="4 5" stroke-opacity=".9"/></g>
<path d="M150 60 L150 148" stroke="var(--aur, #f3f1ec)" stroke-opacity=".5" stroke-dasharray="3 5"/>
<g fill="var(--aur, #f3f1ec)"><rect x="146" y="102" width="8" height="8"/></g>
<g fill="none" stroke="#f3ecdc" stroke-opacity=".6" stroke-width="1.2"><circle cx="26" cy="30" r="5"/><circle cx="274" cy="30" r="5"/><circle cx="274" cy="158" r="5"/><circle cx="26" cy="158" r="5"/></g>
<g stroke="#f3ecdc" stroke-opacity=".3" stroke-dasharray="2 6"><path d="M32 30 L142 106 M268 30 L158 106 M268 158 L158 112 M32 158 L142 112"/></g></svg>""",
     "eradicate": """<svg viewBox="0 0 300 190" fill="none" aria-hidden="true"><g stroke="#e4ded4" stroke-width="1.4">
<path d="M70 130 L150 86 L230 130 L150 174 Z"/></g>
<g stroke="#e4ded4" stroke-width="1.2"><circle cx="150" cy="130" r="26"/><path d="M150 96 V124 M150 136 V164 M116 130 H144 M156 130 H184" stroke-opacity=".85"/></g>
<g stroke="#f3ecdc" stroke-opacity=".5" stroke-width="1.1"><path d="M64 44 l8 8 M72 44 l-8 8 M236 44 l8 8 M244 44 l-8 8 M64 160 l0 0"/></g>
<path d="M40 30 h16 M244 30 h16" stroke="#f3ecdc" stroke-opacity=".4" stroke-dasharray="2 6"/>
<g stroke="#e4ded4" stroke-opacity=".4" stroke-dasharray="3 5"><path d="M110 60 L138 100 M190 60 L162 100"/></g></svg>""",
     "recover": """<svg viewBox="0 0 300 190" fill="none" aria-hidden="true"><g stroke="var(--aur, #f3f1ec)" stroke-width="1.4">
<path d="M70 128 L150 84 L230 128 L150 172 Z"/></g>
<path d="M132 122 l12 12 24 -26" stroke="var(--aur, #f3f1ec)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
<g stroke="#f3ecdc" stroke-opacity=".55" stroke-width="1.2" stroke-dasharray="3 6"><path d="M52 160 L96 128 M248 160 L204 128"/></g>
<path d="M60 44 L120 24 L180 44" stroke="#e4ded4" stroke-opacity=".55" stroke-dasharray="4 5"/>
<g fill="#e4ded4"><rect x="116" y="20" width="8" height="8"/><rect x="176" y="40" width="8" height="8"/></g></svg>""",
    }
    panels = []
    for num, title, body, key in steps:
        panels.append(
            '<div class="loop-panel"><div class="loop-head"><span class="loop-n">%s</span>'
            '<h3 class="loop-t">%s</h3></div>'
            '<div class="loop-art">%s</div><p class="loop-d">%s</p></div>' % (
                esc(num), esc(title), arts.get(key, ""), esc(body)))
    more_html = ""
    if more:
        more_html = ('<div class="loop-more"><a class="text-link" href="%s">%s <span aria-hidden="true">→</span></a></div>'
                     % (u(loc, more[1]), esc(more[0])))
    return ('<section class="loop-sec"><div class="container">'
            '<p class="loop-k"><span aria-hidden="true">▪</span> %s</p>'
            '<div class="loop-strip" data-rail>%s</div>%s</div></section>') % (
        esc(kick), "".join(panels), more_html)

# ---------------------------------------------------------------------------
# Signature section — 3-column badge+paragraph | isometric slab diagram |
# bordered spec panel (reference: autonomy page section anatomy)
def signature_section(loc, accent, badge, para, panel_title, items):
    """items: list of (title, desc). accent: hex color for the active slab."""
    dim = "#5a554c"
    svg = """<svg viewBox="0 0 420 320" fill="none" aria-hidden="true">
<path d="M96 118 L210 56 L324 118 L210 180 Z" fill="#15130f" stroke="%s" stroke-width="1.6"/>
<path d="M96 118 L96 132 L210 194 L210 180 Z" fill="#1c1a14" stroke="%s" stroke-opacity=".55" stroke-width="1.2"/>
<path d="M324 118 L324 132 L210 194 L210 180 Z" fill="#221f18" stroke="%s" stroke-opacity=".55" stroke-width="1.2"/>
<path d="M96 132 L210 194 L324 132" fill="none" stroke="%s" stroke-opacity=".6" stroke-width="1.3"/>
<g stroke="%s" stroke-width="1" stroke-dasharray="3 6" stroke-opacity=".5">
<path d="M136 112 L210 70 L284 112 L210 154 Z"/></g>
<g fill="%s"><rect x="206" y="72" width="8" height="8"/></g>
<g stroke="#f3ecdc" stroke-opacity=".38" stroke-width="1.2" stroke-dasharray="4 5">
<line x1="60" y1="176" x2="60" y2="216"/><line x1="86" y1="196" x2="86" y2="230"/></g>
<g stroke="#f3ecdc" stroke-opacity=".38" stroke-width="1.2" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M56 183 L60 176 L64 183"/><path d="M56 209 L60 216 L64 209"/>
<path d="M82 203 L86 196 L90 203"/><path d="M82 223 L86 230 L90 223"/></g>
<g stroke="%s" stroke-width="1.3">
<path d="M96 252 L210 190 L324 252 L210 314 Z" fill="#1a1812" stroke-opacity=".8"/>
</g>
<g stroke="#5a554c" stroke-width=".8" stroke-opacity=".5">
<path d="M170 230 L250 274"/><path d="M150 241 L230 285"/>
<path d="M170 274 L250 230"/><path d="M150 285 L230 241"/>
</g>
<g font-family="'IBM Plex Mono',monospace" font-size="10.5" font-weight="500" letter-spacing="1.2">
<text transform="translate(104 124) rotate(-25.2)" fill="%s">%s</text>
<text transform="translate(104 258) rotate(-25.2)" fill="#8f8b82">HARCH PROGRAM</text>
</g>
</svg>""" % (accent, accent, accent, accent, accent, accent, dim, accent, badge.upper())
    items_html = "".join(
        '<div class="sig-item"><span class="sig-item-ico" aria-hidden="true">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M9 7h8v8"/></svg></span>'
        '<h4>%s</h4><p>%s</p></div>' % (esc(t), esc(d)) for t, d in items)
    return ('<section class="sig-sec bg-grid"><div class="container">'
            '<div class="sig-grid">'
            '<div class="sig-copy"><span class="sig-badge" style="--a:%s">%s</span><p class="sig-p">%s</p></div>'
            '<div class="sig-diagram">%s</div>'
            '<aside class="sig-panel"><h3 class="sig-panel-h">%s</h3>%s</aside>'
            '</div></div></section>') % (
        accent, esc(badge.upper()), esc(para), svg, esc(panel_title), items_html)

# ---------------------------------------------------------------------------
# Estate map — full-bleed isometric org-map (reference: kalahari architecture
# diagram — platform with dashed zones, plinth workstations, rotated labels,
# dashed telemetry arcs). Harch vocabulary: sensors watch the estate zones,
# analysts coordinate, the operations console oversees the whole picture.
def estate_map(loc):
    if loc == "fr":
        kick = "CARTE DU PROGRAMME"
        k = "Le parc, en une image"
        lead = ("Les capteurs surveillent les zones du parc, les analystes coordonnent, "
                "la console d'opérations garde la vue d'ensemble — une seule image, "
                "sept domaines.")
        l_zone = ("PARC", "SURVEILLÉ")
        l_env = "VISIBILITÉ OPÉRATIONS"
        l_sensors = "CAPTEURS"
        l_analysts = "ANALYSTES"
        l_soc = "OPÉRATIONS DE SÉCURITÉ"
    else:
        kick = "PROGRAM MAP"
        k = "The estate, one picture"
        lead = ("Sensors watch the estate zones, analysts coordinate, the operations "
                "console keeps the whole picture — one image, seven domains.")
        l_zone = ("MONITORED", "ESTATE")
        l_env = "OPERATIONS VISIBILITY"
        l_sensors = "SENSORS"
        l_analysts = "ANALYSTS"
        l_soc = "SECURITY OPERATIONS"

    def laptop(x, y, color):
        return ('<g transform="translate(%d %d)"><path d="M-30 14 L0 32 L30 14 L0 -4 Z" fill="%s" fill-opacity=".14"/>'
                '<path d="M-30 14 L0 32 L30 14 L0 -4 Z" fill="none" stroke="%s" stroke-width="1.3"/>'
                '<path d="M-14 6 L0 14 L14 6" fill="none" stroke="%s" stroke-opacity=".55" stroke-width="1.1"/>'
                '<path d="M-11 -6 h22 l-3 10 h-16 z" fill="#141311" stroke="%s" stroke-width="1.4"/>'
                '<path d="M-8 -3 h13 M-8 1 h9" stroke="%s" stroke-opacity=".7" stroke-width="1"/></g>') % (
            x, y, color, color, color, color, color)

    # 2 analysts (cream) + 3 sensors (yellow) on a descending diagonal
    la1 = laptop(190, 380, "#f3ecdc")
    la2 = laptop(270, 425, "#f3ecdc")
    ls1 = laptop(350, 470, "var(--aur, #f3f1ec)")
    ls2 = laptop(430, 515, "var(--aur, #f3f1ec)")
    ls3 = laptop(510, 560, "var(--aur, #f3f1ec)")
    marks_x = ('<g stroke="#f3ecdc" stroke-opacity=".6" stroke-width="1.2">'
               '<path d="M186 342 l7 7 M193 342 l-7 7"/>'
               '<path d="M266 387 l7 7 M273 387 l-7 7"/></g>')
    arcs = ('<g stroke="var(--aur, #f3f1ec)" stroke-opacity=".75" stroke-width="1.2" fill="none">'
            '<path d="M348 430 a12 12 0 0 1 16 0 M352 424 a20 20 0 0 1 26 0"/>'
            '<path d="M428 475 a12 12 0 0 1 16 0 M432 469 a20 20 0 0 1 26 0"/>'
            '<path d="M508 520 a12 12 0 0 1 16 0 M512 514 a20 20 0 0 1 26 0"/></g>')

    # operations console — 3-screen bank on a slab (lavender)
    soc = ('<g transform="translate(105 505)">'
           '<path d="M-52 28 L0 58 L52 28 L0 -2 Z" fill="#1b1913" stroke="#e4ded4" stroke-width="1.4"/>'
           '<path d="M-52 28 L-52 36 L0 66 L0 58 M52 28 L52 36 L0 66 L0 58" fill="none" stroke="#e4ded4" stroke-opacity=".6" stroke-width="1.1"/>'
           '<g stroke="#e4ded4" stroke-width="1.5" fill="#141311">'
           '<rect x="-44" y="4" width="24" height="15"/><rect x="-12" y="4" width="24" height="15"/><rect x="20" y="4" width="24" height="15"/></g>'
           '<g stroke="#e4ded4" stroke-opacity=".7" stroke-width="1.2" fill="none">'
           '<path d="M-14 -14 a14 14 0 0 1 18 0 M-10 -20 a22 22 0 0 1 28 0"/></g></g>')

    svg = """<svg viewBox="0 0 1180 620" fill="none" role="img" aria-label="%s">
<!-- faint isometric grid -->
<g stroke="#f3ecdc" stroke-opacity=".05">
<path d="M0 310 L590 0 M0 350 L666 40 M0 390 L742 80 M0 430 L818 120 M0 470 L894 160 M0 510 L970 200 M0 550 L1046 240 M120 620 L1180 220 M240 620 L1180 306 M360 620 L1180 392 M480 620 L1180 478 M600 620 L1180 564"/>
<path d="M0 270 L514 620 M130 210 L704 620 M260 150 L894 620 M390 90 L1084 620 M520 30 L1180 540 M650 -10 L1180 380"/>
</g>
<!-- operations visibility enclosure (dashed lavender) -->
<path d="M830 6 L1136 178 L830 350 L524 178 Z" stroke="#e4ded4" stroke-opacity=".75" stroke-width="1.4" stroke-dasharray="6 7"/>
<!-- monitored estate platform -->
<path d="M830 59 L1080 202 L830 345 L580 202 Z" fill="#141311" stroke="#f3ecdc" stroke-opacity=".6" stroke-width="1.5"/>
<path d="M830 345 L830 367 M1080 202 L1080 224 M580 202 L580 224" stroke="#f3ecdc" stroke-opacity=".5" stroke-width="1.2"/>
<path d="M580 224 L830 367 L1080 224" stroke="#f3ecdc" stroke-opacity=".55" stroke-width="1.3"/>
<!-- dashed zones on the top face (yellow) -->
<g stroke="var(--aur, #f3f1ec)" stroke-width="1.3" stroke-dasharray="4 5">
<path d="M725 139 L773 167 L725 195 L677 167 Z"/>
<path d="M895 139 L943 167 L895 195 L847 167 Z"/>
<path d="M830 190 L898 229 L830 268 L762 229 Z" stroke-opacity=".9"/>
</g>
<g fill="var(--aur, #f3f1ec)"><rect x="893" y="221" width="8" height="8"/></g>
<g font-family="'IBM Plex Mono',monospace" font-size="11" font-weight="500" letter-spacing="1" fill="var(--aur, #f3f1ec)">
<text transform="translate(786 224) rotate(-25.2)">%s</text>
<text transform="translate(783 239) rotate(-25.2)">%s</text>
</g>
<!-- enclosure label (lavender, along the upper-right edge) -->
<text transform="translate(905 74) rotate(29.3)" font-family="'IBM Plex Mono',monospace" font-size="11.5" font-weight="500" letter-spacing="1.4" fill="#e4ded4">%s</text>
<!-- telemetry arcs: zones -> sensors (dashed yellow curves) -->
<g stroke="var(--aur, #f3f1ec)" stroke-opacity=".6" stroke-width="1.2" stroke-dasharray="4 6" fill="none">
<path d="M725 195 C 600 300, 420 390, 350 452"/>
<path d="M895 195 C 720 310, 500 430, 430 498"/>
<path d="M830 268 C 720 370, 580 480, 508 542"/>
</g>
<!-- analyst chain (solid) + console feed (lavender) -->
<path d="M190 396 L270 441" stroke="#f3ecdc" stroke-opacity=".55" stroke-width="1.2"/>
<path d="M270 441 L350 486" stroke="#f3ecdc" stroke-opacity=".3" stroke-width="1.1"/>
<path d="M157 470 L196 398" stroke="#e4ded4" stroke-opacity=".7" stroke-width="1.3"/>
<!-- workstations -->
%s%s%s%s%s%s%s%s
<!-- role labels (mono, rotated to the isometric axes) -->
<g font-family="'IBM Plex Mono',monospace" font-size="11" font-weight="500" letter-spacing="1.2" fill="#f3ecdc" fill-opacity=".85">
<text transform="translate(216 352) rotate(28)">%s</text>
<text transform="translate(392 452) rotate(28)">%s</text>
<text transform="translate(150 565) rotate(-25.2)" fill="#e4ded4">%s</text>
</g>
<g stroke="#f3ecdc" stroke-opacity=".5" stroke-width="1.1">
<rect x="204" y="342" width="9" height="9" transform="rotate(28 209 347)"/>
<path d="M388 440 h13 v13 h-13 z" transform="rotate(28 395 447)"/>
</g>
</svg>""" % (
        esc(lead), l_zone[0], l_zone[1], l_env,
        la1, la2, marks_x, arcs, ls1, ls2, ls3, soc,
        l_analysts, l_sensors, l_soc)
    return ('<section class="estate-sec bg-grid reveal"><div class="container">'
            '<div class="section-head"><p class="eyebrow">%s</p><h2>%s</h2>'
            '<p class="lede">%s</p></div>'
            '<div class="estate-wrap">%s</div></div></section>') % (
        esc(kick), esc(k), esc(lead), svg)

# ---------------------------------------------------------------------------
def _site_chrome(loc):
    if loc == "fr":
        top_lab = "Haut de page"
        sch_lab = "Recherche"
        sch_ph = "Rechercher un produit, une solution, un service…"
        sch_hint = "Entrée — ouvrir · ↑↓ — naviguer · Échap — fermer"
        sch_none = "Aucun résultat"
        sch_open = "Ouvrir la recherche"
        sch_close = "Fermer la recherche"
        hlp_lab = "Raccourcis clavier"
        hlp_t = "Raccourcis clavier"
        hlp_sub = "Toute la mécanique du site, sans souris."
        h_k = "Touche"
        h_d = "Action"
        hlp_rows = [("Ctrl + K", "Rechercher sur le site"), ("?", "Ouvrir cette aide"),
                    ("T", "Basculer le thème clair/sombre"), ("L", "Passer en anglais"),
                    ("C", "Copier le lien de la page"), ("P", "Imprimer la page"),
                    ("Échap", "Fermer un panneau")]
        shr_lab = "Partager cette page"
        shr_t = "Partager cette page"
        shr_copy = "Copier le lien"
        shr_mail = "Par e-mail"
        shr_x = "Sur X"
        shr_li = "Sur LinkedIn"
    else:
        top_lab = "Back to top"
        sch_lab = "Search"
        sch_ph = "Search a product, solution, service…"
        sch_hint = "Enter — open · ↑↓ — navigate · Esc — close"
        sch_none = "No results"
        sch_open = "Open search"
        sch_close = "Close search"
        hlp_lab = "Keyboard shortcuts"
        hlp_t = "Keyboard shortcuts"
        hlp_sub = "The whole site mechanics, mouse-free."
        h_k = "Key"
        h_d = "Action"
        hlp_rows = [("Ctrl + K", "Search the site"), ("?", "Open this help"),
                    ("T", "Toggle light/dark theme"), ("L", "Switch language"),
                    ("C", "Copy this page's link"), ("P", "Print the page"),
                    ("Esc", "Close a panel")]
        shr_lab = "Share this page"
        shr_t = "Share this page"
        shr_copy = "Copy link"
        shr_mail = "By email"
        shr_x = "On X"
        shr_li = "On LinkedIn"
    hlp_rows = "".join('<div class="v111-hrow"><kbd>%s</kbd><span>%s</span></div>' % (esc(k), esc(d)) for k, d in hlp_rows)
    shr_print = "Imprimer la page" if loc == "fr" else "Print the page"
    return f"""<div class="progress" aria-hidden="true"><i data-progress></i></div>
<button class="to-top" data-to-top aria-label="{esc(top_lab)}" title="{esc(top_lab)}" hidden>
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V6M6 12l6-6 6 6"/></svg>
</button>
<button class="v111-fab v111-fab--share" data-v111-share aria-label="{esc(shr_lab)}" title="{esc(shr_lab)}" hidden>
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3M8 7l4-4 4 4"/><path d="M5 12v7h14v-7"/></svg>
</button>
<button class="v111-fab v111-fab--help" data-v111-help aria-label="{esc(hlp_lab)}" title="{esc(hlp_lab)}" hidden>
  <span aria-hidden="true">?</span>
</button>
<div class="v111-panel" data-v111-share-panel hidden role="dialog" aria-modal="false" aria-label="{esc(shr_t)}">
  <p class="v111-panel-t">{esc(shr_t)}</p>
  <div class="v111-panel-b">
    <button class="v111-act" data-v111-share-act="copy">{esc(shr_copy)}</button>
    <button class="v111-act" data-v111-share-act="mail">{esc(shr_mail)}</button>
    <button class="v111-act" data-v111-share-act="x">{esc(shr_x)}</button>
    <button class="v111-act" data-v111-share-act="li">{esc(shr_li)}</button>
    <button class="v111-act" data-v111-share-act="print">{esc(shr_print)}</button>
  </div>
</div>
<div class="v111-panel" data-v111-help-panel hidden role="dialog" aria-modal="false" aria-label="{esc(hlp_t)}">
  <p class="v111-panel-t">{esc(hlp_t)}</p>
  <p class="v111-panel-sub">{esc(hlp_sub)}</p>
  <div class="v111-hrows">{hlp_rows}</div>
</div>
<div class="search" data-search hidden>
  <div class="search-backdrop" data-search-close></div>
  <div class="search-panel" role="dialog" aria-modal="true" aria-label="{esc(sch_lab)}">
    <div class="search-row">
      <svg class="search-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.8-3.8"/></svg>
      <input class="search-input" type="search" data-search-input placeholder="{esc(sch_ph)}" autocomplete="off" spellcheck="false" aria-label="{esc(sch_lab)}">
      <button class="search-x" data-search-close aria-label="{esc(sch_close)}" title="Esc">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
      </button>
    </div>
    <ul class="search-results" data-search-results role="listbox" aria-label="{esc(sch_lab)}"></ul>
    <p class="search-none" data-search-none hidden>{esc(sch_none)}</p>
    <p class="search-foot">{esc(sch_hint)} · <kbd>Ctrl</kbd>+<kbd>K</kbd></p>
  </div>
</div>"""

# ---------------------------------------------------------------------------
def _footer(loc, path=""):
    ui = C.UI[loc]; f_ = ui["footer"]; s = STRINGS[loc]
    other = "fr" if loc == "en" else "en"
    # CHANTIER 91 — A4 : le footer devient la CARTE RÉELLE du site (référence
    # Palantir ~71 liens / 4 colonnes). Chaque entrée pointe vers une page
    # construite — l'intégrité est vérifiée par test_build.sh. La barre
    # d'actions mobile (A6, chantier 69) et la signature sha256 du build sont
    # conservées : le site se prouve en continu.
    if loc == "fr":
        m_scan = "Scan TLS gratuit"
        tag = "Sécurité d'entreprise — de bout en bout."
        legal = "HARCH SECURITY 2026 · TOUS DROITS RÉSERVÉS"
        credits = ("MÉDIAS : PHOTOGRAPHIES WIKIMÉDIA COMMONS — CC BY/CC0/PD · VIDÉOS IBM RESEARCH ET JEFFREY BEACH — CC BY 3.0 · CRÉDITS COMPLETS : /media-credits")
        follow = "Suivre"
        c1_h = "Post-quantique"
        c1 = [("Le centre de connaissances", "/pqc"), ("Normes — FIPS 203/204/205", "/pqc/standards"),
              ("Le calendrier de la migration", "/pqc/timeline"), ("Les algorithmes, en détail", "/pqc/algorithms"),
              ("Cryptanalyse par IA", "/pqc/ai"), ("Réglementation et échéances", "/pqc/regulatory"),
              ("Feuille de route de migration", "/pqc/roadmap"), ("Laboratoire TLS pas à pas", "/pqc/tutorial"),
              ("Clouds, comparés", "/pqc/cloud"), ("Questions fréquentes", "/pqc/faq"),
              ("Évaluation PQC — tarifs publiés", "/pqc-assessment"), ("Scan TLS gratuit", "/pqc-scan")]
        c2_h = "Plateforme & produits"
        c2 = [("Le système de transformation", "/platform"),
              ("M1 — Explorateur CBOM", "/platform#m1"), ("M2 — Marcheur de chemins", "/platform#m2"),
              ("M3 — Flux d'approbation", "/platform#m3"), ("M4 — Séquenceur de migration", "/platform#m4"),
              ("M5 — Scanneur TLS en direct", "/pqc-scan"), ("Registre d'empreintes /proof", "/proof")] + [
             (g[1], "/products/" + slug) for slug, g in GROUPS.items()]
        c3_h = "Solutions"
        c3 = [("Toutes les solutions", "/solutions")] + [(x[loc]["title"], "/solutions/" + x["slug"]) for x in SOLUTIONS]
        c4_h = "Secteurs"
        c4 = [("Tous les secteurs", "/industries")] + [(x[loc]["title"], "/industries/" + x["slug"]) for x in INDUSTRIES]
        c5_h = "Services"
        c5 = [("Tous les services", "/services")] + [(x[loc]["title"], "/services/" + x["slug"]) for x in SERVICES] + [
             ("Assistance", "/support"), ("Conformité", "/compliance")]
        c6_h = "Entreprise"
        c6 = [("À propos", "/about"), ("Direction", "/leadership"), ("La méthode d'intervention", "/method"), ("Preuve — /proof", "/proof"),
              ("Tarifs", "/pricing"), ("Partenaires", "/partners"), ("Salle de presse", "/newsroom"), ("Kit de presse", "/press"),
              ("Carrières", "/careers"), ("Contact", "/contact"), ("Démarrer", "/get-started"), ("Demander une démo", "/demo")]
        # v115 : la colonne 23 liens se scinde — le pied redevient équilibré
        # (12/11 au lieu de 23 vs 12, allégation VLM « colonnes déséquilibrées »).
        c7_h = "Savoir & documentation"
        c7 = [("Centre de confiance", "/trust"), ("Documentation", "/docs"), ("Statut des services", "/status"), ("Changelog", "/changelog"),
              ("FAQ", "/faq"), ("Événements & webinaires", "/events"),
              ("Glossaire — %d termes" % len(GLOSSARY), "/resources/glossary"), ("Blog", "/blog"),
              ("Ressources", "/resources"), ("Index A→Z du site", "/sitemap-page"), ("Intelligence cryptographique", "/crypto-intelligence")]
    else:
        m_scan = "Free TLS scan"
        tag = "Enterprise security — end to end."
        legal = "HARCH SECURITY 2026 · ALL RIGHTS RESERVED"
        credits = ("MEDIA: PHOTOGRAPHS FROM WIKIMEDIA COMMONS — CC BY/CC0/PD · FOOTAGE BY IBM RESEARCH & JEFFREY BEACH — CC BY 3.0 · FULL CREDITS: /media-credits")
        follow = "Follow"
        c1_h = "Post-quantum"
        c1 = [("The knowledge center", "/pqc"), ("Standards — FIPS 203/204/205", "/pqc/standards"),
              ("The migration timeline", "/pqc/timeline"), ("Inside the algorithms", "/pqc/algorithms"),
              ("AI cryptanalysis", "/pqc/ai"), ("Regulation and deadlines", "/pqc/regulatory"),
              ("Migration roadmap", "/pqc/roadmap"), ("A TLS lab, step by step", "/pqc/tutorial"),
              ("Clouds, compared", "/pqc/cloud"), ("FAQ", "/pqc/faq"),
              ("PQC assessment — published fees", "/pqc-assessment"), ("Free TLS scan", "/pqc-scan")]
        c2_h = "Platform & products"
        c2 = [("The transformation system", "/platform"),
              ("M1 — CBOM Explorer", "/platform#m1"), ("M2 — Dependency Path Walker", "/platform#m2"),
              ("M3 — Governed Approval Flow", "/platform#m3"), ("M4 — Migration Sequencer", "/platform#m4"),
              ("M5 — Live TLS Scanner", "/pqc-scan"), ("Proof registry /proof", "/proof")] + [
             (g[0], "/products/" + slug) for slug, g in GROUPS.items()]
        c3_h = "Solutions"
        c3 = [("All solutions", "/solutions")] + [(x[loc]["title"], "/solutions/" + x["slug"]) for x in SOLUTIONS]
        c4_h = "Industries"
        c4 = [("All industries", "/industries")] + [(x[loc]["title"], "/industries/" + x["slug"]) for x in INDUSTRIES]
        c5_h = "Services"
        c5 = [("All services", "/services")] + [(x[loc]["title"], "/services/" + x["slug"]) for x in SERVICES] + [
             ("Support", "/support"), ("Compliance", "/compliance")]
        c6_h = "Company"
        c6 = [("About", "/about"), ("Leadership", "/leadership"), ("The engagement method", "/method"), ("Proof — /proof", "/proof"),
              ("Pricing", "/pricing"), ("Partners", "/partners"), ("Newsroom", "/newsroom"), ("Press kit", "/press"),
              ("Careers", "/careers"), ("Contact", "/contact"), ("Get started", "/get-started"), ("Request a demo", "/demo")]
        c7_h = "Knowledge & docs"
        c7 = [("Trust center", "/trust"), ("Documentation", "/docs"), ("Service status", "/status"), ("Changelog", "/changelog"),
              ("FAQ", "/faq"), ("Events & webinars", "/events"),
              ("Glossary — %d terms" % len(GLOSSARY), "/resources/glossary"), ("Blog", "/blog"),
              ("Resources", "/resources"), ("A→Z site index", "/sitemap-page"), ("Cryptographic Intelligence", "/crypto-intelligence")]
    # CHANTIER 107 (capture 0050 — directive 5) : les icônes inline 16 px
    # deviennent des PILULES « stadium » empilées, libellée uppercase en
    # préfixe d'icône — UNIQUEMENT les réseaux réellement présents dans le
    # dépôt (LinkedIn, X, GitHub — pas de STORE du référent). aria-label et
    # rel="noopener" conservés.
    def soc(net, label, d):
        href = "https://github.com/HarchCorp" if net == "github" else "https://%s.com/harchsecurity" % net
        return ('<a class="footer-soc" href="%s" target="_blank" rel="noopener" aria-label="%s">'
                '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true">%s</svg>'
                '<span class="footer-soc-l">%s</span></a>' % (href, label, d, esc(label.upper())))
    soc_row = ("<p class=\"footer-h\">%s</p><div class=\"footer-social\">%s%s%s</div>" % (
        esc(follow),
        soc("linkedin", "LinkedIn", '<path d="M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.24 8.31h4.52V23H.24zM8.34 8.31h4.33v2h.06c.6-1.14 2.08-2.34 4.28-2.34 4.58 0 5.42 3.01 5.42 6.92V23h-4.51v-7.13c0-1.7-.03-3.88-2.37-3.88-2.37 0-2.73 1.85-2.73 3.76V23H8.34z"/>'),
        soc("x", "X", '<path d="M18.9 1.15h3.68l-8.04 9.19L24 22.85h-7.4l-5.8-7.59-6.64 7.59H.47l8.6-9.83L0 1.15h7.6l5.24 6.93zm-1.29 19.5h2.04L6.49 3.24H4.3z"/>'),
        soc("github", "GitHub", '<path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.11.79-.25.79-.55v-2.15c-3.2.7-3.87-1.36-3.87-1.36-.53-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.25.73-1.54-2.55-.29-5.23-1.28-5.23-5.69 0-1.26.45-2.28 1.19-3.09-.12-.29-.51-1.45.11-3.03 0 0 .97-.31 3.18 1.18a11.06 11.06 0 0 1 5.78 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.58.23 2.74.12 3.03.74.81 1.18 1.83 1.18 3.09 0 4.42-2.69 5.39-5.25 5.68.41.35.78 1.05.78 2.11v3.13c0 .3.2.67.8.55A11.52 11.52 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"/>')))
    def col(title, links):
        return '<div class="footer-col"><p class="footer-h">%s</p><ul>%s</ul></div>' % (
            esc(title), "".join('<li><a href="%s">%s</a></li>' % (u(loc, h), esc(t)) for t, h in links))
    # Signature C : l'empreinte du BUNDLE de build — donnée réelle et
    # vérifiable (sha256 du main.css servi), déterministe par construction.
    global SITE_HASH
    try:
        SITE_HASH
    except NameError:
        import hashlib as _hl
        SITE_HASH = _hl.sha256(open(os.path.join(os.path.dirname(__file__), 'assets', 'css', 'main.css'), 'rb').read()).hexdigest()[:16]
    sig_label = 'build main.css — signature du bundle servi' if loc == 'fr' else 'build main.css — served bundle signature'
    gs = esc(ui['topbar']['get_started'])
    return f"""<footer class="footer footer--map">
 <div class="container">
  <div class="footer-grid">
   <div class="footer-brand">{logo_svg(dark=True)}<p class="footer-brand-name">Harch <span>Security</span></p><p class="footer-tag">{esc(tag)}</p><p class="footer-mail"><a href="mailto:{esc(s['topbar_email'])}">{esc(s['topbar_email'])}</a></p><div class="footer-soc-block">{soc_row}</div></div>
   <div class="footer-cols footer-cols--map">
   {col(c1_h, c1)}
   {col(c2_h, c2)}
   {col(c3_h, c3)}
   {col(c4_h, c4)}
   {col(c5_h, c5)}
   {col(c6_h, c6)}
   {col(c7_h, c7)}
   </div>
  </div>
  <div class="footer-legal">
   <p>{esc(legal)}</p>
   <div class="footer-legal-links">
    <a href="{u(loc, '/privacy')}">{esc(f_['privacy'])}</a>
    <a href="{u(loc, '/terms')}">{esc(f_['terms'])}</a>
    <a class="lang-switch" href="{u(other, path)}" lang="{other}" hreflang="{other}">{esc(ui['lang_switch'])}</a>
   </div>
  </div>
  <p class="footer-credits">{esc(credits)}</p>
 </div>
 <div class="footer-sig" aria-hidden="true"><span class="footer-sig-h">{sig_label} · sha256:{SITE_HASH}</span></div>
</footer>
<div class="mobile-actionbar" data-mobile-actionbar>
 <a class="mobile-actionbar-b mobile-actionbar-primary" href="{u(loc, '/pqc-scan')}"><span>{esc(m_scan)}</span></a>
 <a class="mobile-actionbar-b mobile-actionbar-secondary" href="{u(loc, '/get-started')}"><span>{gs}</span></a>
</div>"""







# ---------------------------------------------------------------------------
LD_ORG = ('{"@context":"https://schema.org","@type":"Organization","name":"Harch Security",'
          '"url":"https://harchsecurity.tech/","description":"Enterprise security across network, cloud, endpoint, identity and AI."}')

# ---------------------------------------------------------------------------
# Scènes d'ambiance par route (protocole v22 « Calque ») : la page définit
# son ambiance, jamais une couleur de marque globale.
_SCENE_BY_PREFIX = [
    ("", "sahara"), ("/products", "earth"), ("/solutions", "sky"),
    ("/crypto-intelligence", "night"), ("/pqc-assessment", "sahara"),
    ("/pqc", "night"),
    ("/services", "dusk"), ("/industries", "terra"), ("/resources", "night"),
    ("/blog", "night"), ("/partners", "earth"), ("/pricing", "sahara"),
    ("/support", "dusk"), ("/compliance", "earth"), ("/contact", "void"),
    ("/get-started", "void"), ("/company", "dusk"), ("/about", "dusk"),
    ("/legal", "void"), ("/privacy", "void"), ("/terms", "void"),
]

def scene_for(path, override=None):
    if override:
        return override
    p = path or ""
    best, best_len = "void", -1
    for prefix, sc in _SCENE_BY_PREFIX:
        if p == prefix or p.startswith(prefix + "/"):
            if len(prefix) > best_len:
                best, best_len = sc, len(prefix)
    return best

def page(loc, path, title, desc, body, trail, is_home=False, ld=None, scene=None, extra_script=None):
    head = _head(loc, path, title, desc)
    if is_home:
        head = head.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % LD_ORG)
    # Chantier 24 (Axe 5) : ld= peut porter des objets JSON-LD additionnels
    # (Service, FAQPage) — injectés tels quels avant </head>.
    if ld:
        if isinstance(ld, str):
            head = head.replace("</head>", ld + "\n</head>")
        else:
            for obj in ld:
                head = head.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % obj)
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
    ui = C.UI[loc]
    # CHANTIER 100 (restart) : plus de data-scene, plus de substitution de
    # vidéos d'ambiance — le système papier n'utilise aucun média de fond.
    return f"""<!DOCTYPE html>
<html lang="{loc}">
{head}
<body class="v23 f88 f91 c93 c107{' home-hero' if is_home else ''}{' pg-blog' if path == '/blog' else ''}">
<a class="skip" href="#main">{esc(ui['skip'])}</a>
{_advisory(loc)}
{_header(loc, path)}
{_nav_overlay(loc, path)}
<main id="main" tabindex="-1">
{breadcrumb(loc, trail) if trail else ''}
{body}
</main>
{_cta_band(loc)}
{_footer(loc, path)}
{_site_chrome(loc)}
<script src="/assets/js/main.js" defer></script>
{('<script>' + extra_script + '</script>') if extra_script else ''}
</body>
</html>"""
