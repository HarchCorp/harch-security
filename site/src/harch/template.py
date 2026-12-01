# -*- coding: utf-8 -*-
"""Harch Security — HTML layout templates and shared components.

v10 design system “Chergui”: harmattan-grade visual language — warm near-black
#0c0c0c + beige #eee9e5 layering, acid #fcff55 accent, Figtree + IBM Plex Mono,
fluid 1vw rem scale, ■ mono eyebrows, split-cell buttons, tonal bands, hairline
feature lists, floating pill nav, original “Sweep” radar logo.
"""

import html as _html
import itertools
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
# Brand mark — v10 “Sweep”: three concentric radar arcs opening NE, sweep beam
# and a square terminus (ties to the ■ eyebrow system). Original geometry.
_ARC_D = [
    "M29.038 14.885A13.200 13.200 0 1 1 17.655 3.655",   # computed below is rebuilt in python at gen time
]
import math as _math
def _arc(cx, cy, r, a0, a1):
    x0 = cx + r * _math.cos(_math.radians(a0)); y0 = cy + r * _math.sin(_math.radians(a0))
    x1 = cx + r * _math.cos(_math.radians(a1)); y1 = cy + r * _math.sin(_math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return "M %.3f %.3f A %.3f %.3f 0 %d 1 %.3f %.3f" % (x0, y0, r, r, large, x1, y1)

_CX, _CY, _ROT, _GAP = 16, 16, -45, 40
_A0, _A1 = _ROT + _GAP, _ROT - _GAP + 360
_ARCS = [_arc(_CX, _CY, r, _A0, _A1) for r in (13.0, 8.8, 5.4)]
_SQ = 3.6
_BR = 14.2
_SX = _CX + _BR * _math.cos(_math.radians(_ROT)); _SY = _CY + _BR * _math.sin(_math.radians(_ROT))
_BEAM = "M %.3f %.3f L %.3f %.3f" % (_CX + 2.2 * _math.cos(_math.radians(_ROT)),
                                     _CY + 2.2 * _math.sin(_math.radians(_ROT)), _SX, _SY)
_SQD = "M %.3f %.3f h %.2f v %.2f h -%.2f Z" % (_SX - _SQ/2, _SY - _SQ/2, _SQ, _SQ, _SQ)

def _sweep(stroke, square, sw=1.8, small=False):
    arcs = _ARCS if not small else _ARCS[:2]
    return ('<g fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round">%s'
            '<path d="%s"/>'
            '<path d="%s" fill="%s" stroke="none"/></g>') % (
        stroke, sw, "".join('<path d="%s"/>' % a for a in arcs), _BEAM, _SQD, square)

_logo_seq = itertools.count(1)

def logo_svg(cls="logo-mark", dark=True, small=False):
    """Sweep mark — accent square on dark, taupe square on light."""
    stroke = "#F3F1EC" if dark else "#101008"
    square = "#fcff55" if dark else "#c1ae99"
    if small:
        square = "#fcff55" if dark else "#101008"
    return ('<svg class="%s" viewBox="0 0 32 32" fill="none" aria-hidden="true">%s</svg>'
            % (cls, _sweep(stroke, square, 1.8, small)))

# ---------------------------------------------------------------------------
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap">
<meta name="theme-color" content="#0c0c0c">
<link rel="stylesheet" href="/assets/css/main.css">
</head>"""

# ---------------------------------------------------------------------------
STRINGS = {
 "fr": {
  "topbar_support": "Assistance",
  "topbar_email": "contact@harchsecurity.tech",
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
  "topbar_email": "contact@harchsecurity.tech",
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

def _nav(loc):
    ui = C.UI[loc]
    prods_by_group = {}
    for p in PRODUCTS:
        prods_by_group.setdefault(p["group"], []).append(p)
    # Products mega — domain columns + featured + view-all band
    MEGA_COLS = [
        ["cloud-security", "ai-security"],
        ["security-operations", "identity-security"],
        ["network-security", "sase-zero-trust", "endpoint-xdr"],
    ]
    cols = []
    for glist in MEGA_COLS:
        blocks = []
        for gslug in glist:
            gname = GROUPS[gslug][0 if loc == "en" else 1]
            links = [(p[loc]["title"], p["slug"]) for p in prods_by_group[gslug][:4]]
            blocks.append('<p class="mega-col-h"><a href="%s">%s<span>%s</span><b class="mega-n">%d</b></a></p><ul>%s</ul>' % (
                u(loc, "/products/" + gslug), icon(GROUP_ICON[gslug], "ico ico-sm"), esc(gname),
                len(prods_by_group[gslug]),
                "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/products/" + slug), esc(t)) for t, slug in links)))
        cols.append('<div class="mega-col">%s</div>' % "".join(blocks))
    all_label = ui["footer"]["all_products"]
    if loc == "fr":
        feat_b = "En vedette"; feat_t = "Zero Trust : cinq phases qui comptent"
        feat_d = "La trajectoire complète, sans théorie inutile."; feat_l = "Lire le guide"
    else:
        feat_b = "Featured"; feat_t = "Zero Trust: five phases that matter"
        feat_d = "The complete journey, without the theory."; feat_l = "Read the guide"
    feat = ('<div class="mega-feat">'
            '<a class="mega-feat-a" href="%s"><span class="mega-feat-b">%s</span>'
            '<span class="mega-feat-t">%s</span><span class="mega-feat-d">%s</span>'
            '<span class="mega-feat-l">%s</span></a></div>') % (
        u(loc, "/blog/zero-trust-five-phases"), esc(feat_b), esc(feat_t),
        esc(feat_d), esc(feat_l))
    all_row = ('<div class="mega-all"><a class="mega-all-main" href="%s">%s</a>'
               '<a href="%s">%s</a><a href="%s">%s</a><a href="%s">%s</a></div>') % (
        u(loc, "/products"), esc(all_label),
        u(loc, "/solutions"), esc(ui["nav"]["solutions"]),
        u(loc, "/services"), esc(ui["nav"]["services"]),
        u(loc, "/get-started"), esc(ui["topbar"]["get_started"]))
    products_mega = '<div class="mega mega-prod"><div class="mega-cols">%s</div>%s%s</div>' % ("".join(cols), feat, all_row)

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

    # Services mega
    srv_links = [(s[loc]["title"], s["slug"]) for s in SERVICES]
    services_mega = '<div class="mega"><div class="mega-cols"><div class="mega-col"><p class="mega-col-h">%s</p><ul>%s<li><a href="%s">%s</a></li></ul></div></div></div>' % (
        esc(ui["nav"]["services"]), _mega_col(srv_links, loc, "services"),
        u(loc, "/services"), esc(ui["buttons"]["see_all_services"]))

    # Resources mega
    if loc == "fr":
        r1h = "Apprendre"; r1 = [("Ressources", "resources"), ("Glossaire de la cybersécurité", "resources/glossary"), ("Blog", "blog")]
        r2h = "Offres & entreprise"
        r2 = [("Offres et modèles d'engagement", "pricing"), ("Assistance", "support"), ("Conformité", "compliance"), ("Démarrer", "get-started")]
    else:
        r1h = "Learn"; r1 = [("Resources", "resources"), ("Cybersecurity glossary", "resources/glossary"), ("Blog", "blog")]
        r2h = "Plans & company"
        r2 = [("Pricing and engagement models", "pricing"), ("Support", "support"), ("Compliance", "compliance"), ("Get started", "get-started")]
    resources_mega = (
        '<div class="mega mega-two"><div class="mega-cols">'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '</div></div>') % (
        esc(r1h), "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/" + p), esc(l)) for l, p in r1),
        esc(r2h), "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/" + p), esc(l)) for l, p in r2))

    # Partners mega
    part_links = [(p[loc]["title"], p["slug"]) for p in M.PARTNERS]
    partners_mega = '<div class="mega"><div class="mega-cols"><div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div></div></div>' % (
        esc(ui["nav"]["partners"]), _mega_col(part_links, loc, "partners"))

    # Company mega — reference IA: company visible in the main nav
    f = ui["footer"]
    comp_links = [(f["about"], "about"), (f["careers"], "careers"),
                 (f["newsroom"], "newsroom"), (f["contact"], "contact")]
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
             (f["privacy"], "privacy"), (f["terms"], "terms")])))

    def item(label, href, mega):
        return ('<details class="nav-item" data-nav><summary><a href="%s">%s%s</a></summary>%s</details>'
                % (esc(href), esc(label), _CARET, mega))
    return ('<nav class="nav" aria-label="Main">' +
            item(ui["nav"]["products"], u(loc, "/products"), products_mega) +
            item(ui["nav"]["solutions"], u(loc, "/solutions"), solutions_mega) +
            item(ui["nav"]["services"], u(loc, "/services"), services_mega) +
            item(ui["nav"]["resources"], u(loc, "/resources"), resources_mega) +
            item(ui["nav"]["partners"], u(loc, "/partners"), partners_mega) +
            item(f["company"], u(loc, "/about"), comp_mega) +
            '</nav>')

def _header(loc, path=""):
    ui = C.UI[loc]
    if loc == "fr":
        s_lab = "Rechercher (Ctrl+K)"
    else:
        s_lab = "Search (Ctrl+K)"
    contact_html = ('<span class="cta-link cta-current" aria-current="page">%s</span>' % esc(ui["buttons"]["contact"]) if path == "/contact" else
                    '<a class="cta-link" href="%s">%s</a>' % (u(loc, "/contact"), esc(ui["buttons"]["contact"])))
    return f"""<header class="header">
  <div class="header-in">
    <a class="brand" href="{u(loc)}" aria-label="Harch Security">
      {logo_svg(dark=True, small=True)}
      <span class="brand-txt">Harch <i>Security</i></span>
    </a>
    <button class="nav-toggle" data-nav-toggle aria-expanded="false" aria-controls="mainnav" aria-label="Menu"><span></span><span></span><span></span></button>
    <div class="nav-wrap" id="mainnav">{_nav(loc)}<div class="drawer-cta"><a class="btn btn-primary" href="{u(loc, '/get-started')}"><span>{esc(ui['buttons']['demo'])}</span></a><a class="btn btn-outline" href="{u(loc, '/contact')}"><span>{esc(ui['buttons']['contact'])}</span></a></div></div>
    <button class="search-btn" data-search-open aria-label="{esc(s_lab)}" title="{esc(s_lab)}">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.8-3.8"/></svg>
    </button>
    <div class="header-cta">
      {contact_html}
      <a class="btn btn-primary" href="{u(loc, '/get-started')}"><span>{esc(ui['buttons']['demo'])}</span></a>
    </div>
  </div>
</header>"""

# ---------------------------------------------------------------------------
def breadcrumb(loc, trail):
    ui = C.UI[loc]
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
# Cinematic hero art — warm datastorm (original generative composition)
def _hero_art(loc):
    return """<svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0.7" y2="1">
<stop offset="0" stop-color="#8a6f45"/><stop offset=".38" stop-color="#6d5738"/>
<stop offset=".72" stop-color="#3a2f22"/><stop offset="1" stop-color="#171310"/>
</linearGradient>
<radialGradient id="glow" cx=".18" cy=".22" r=".55">
<stop offset="0" stop-color="#d8b878" stop-opacity=".55"/><stop offset="1" stop-color="#d8b878" stop-opacity="0"/>
</radialGradient>
<radialGradient id="vig" cx=".5" cy=".46" r=".8">
<stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/>
</radialGradient>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="matrix" values="0 0 0 0 0.85 0 0 0 0 0.75 0 0 0 0 0.6 0 0 0 .06 0"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="26"/></filter>
</defs>
<rect width="1600" height="900" fill="url(#sky)"/>
<rect width="1600" height="900" fill="url(#glow)"/>
<g filter="url(#soft)" opacity=".5">
<ellipse cx="1180" cy="240" rx="520" ry="120" fill="#c9a86b" opacity=".33"/>
<ellipse cx="1290" cy="330" rx="380" ry="90" fill="#b28e56" opacity=".28"/>
<ellipse cx="980" cy="160" rx="420" ry="80" fill="#d9bd88" opacity=".22"/>
</g>
<g stroke="#f3ecdc" stroke-opacity=".10" fill="none">
<path d="M-80 700 Q400 560 820 640 T1680 520"/>
<path d="M-80 760 Q500 640 980 700 T1680 610"/>
<path d="M-80 830 Q600 730 1200 780 T1680 720"/>
</g>
<g stroke="#f3ecdc" stroke-opacity=".07" stroke-width="1">
<path d="M0 620H1600M0 540H1600M0 460H1600M0 380H1600M0 300H1600M0 220H1600M0 140H1600"/>
<path d="M200 0V900M400 0V900M600 0V900M800 0V900M1000 0V900M1200 0V900M1400 0V900"/>
</g>
<g fill="none" stroke="#fcff55" stroke-opacity=".5" stroke-width="1.6">
<path d="M 130 760 A 320 320 0 0 1 356 534"/>
<path d="M 130 760 A 430 430 0 0 1 566 324"/>
<path d="M 130 760 A 540 540 0 0 1 566 220" stroke-dasharray="2 10"/>
</g>
<path d="M130 760 L512 378" stroke="#fcff55" stroke-opacity=".8" stroke-width="1.6"/>
<rect x="508" y="374" width="9" height="9" fill="#fcff55"/>
<g fill="#f3ecdc" fill-opacity=".65">
<rect x="352" y="530" width="7" height="7"/><rect x="560" y="318" width="7" height="7"/>
<rect x="822" y="452" width="5" height="5"/><rect x="1042" y="322" width="5" height="5"/>
<rect x="1240" y="452" width="5" height="5"/><rect x="1120" y="560" width="5" height="5"/>
</g>
<g stroke="#f3ecdc" stroke-opacity=".14" stroke-width="1" stroke-dasharray="2 8">
<path d="M567 322 L819 450 M824 455 L1044 325"/>
</g>
<rect width="1600" height="900" filter="url(#grain)" opacity=".8"/>
<rect width="1600" height="900" fill="url(#vig)"/>
</svg>"""

# ---------------------------------------------------------------------------
# FILM SYSTEM — real footage only (Pexels License), see docs/design/footage-ledger.md
FILM_CLIPS = {
    "4377018":  "aerial city dusk",      # HOME HERO, about, partners, industries hub + leaves
    "3129671":  "network topology",      # products (hub + leaves)
    "1085656":  "blue cables",           # services (dim band), pricing
    "11274341": "code close-up",         # (retired from routes — bright static web-dev shot)
    "2887463":  "monitor flashing",      # (retired from routes — replaced by defocused code editor in film strip scene 1)
    "18382358": "developer dark",        # careers
    "6754824":  "circuit board",         # home film strip scene 2 (the estate)
    "3141207":  "data grid map",         # resources, glossary, get-started (defocused)
    "3130284":  "data particles",        # (retired from routes — matrix-rain cliché flagged twice)
    "38779108": "control room action",   # home film strip scene 3 (the response), newsroom, support
    "38779098": "traffic monitoring",    # (retired from routes — visible "Connection failed" on screen)
    "6534500":  "nuclear plant aerial",   # energy-utilities leaf (contextual), partners reserve
    "9339646":  "cell tower dusk",       # (retired from routes — pastel haze, fights the palette)
    "3038486":  "building low angle",    # (retired from routes — blown white sky)
    "19217898": "dark corridor",         # contact, legal
    "2278095":  "code editor (defocused)",  # home film strip scene 1 (the code), solutions, blog
}

# clips native to 1080p ship a 1280 hi variant instead of 1920
FILM_HI = {"2887463": "1280", "2278095": "1280", "38779098": "1280", "38779108": "1280"}

def film_layer(clip, cls="film", poster=True):
    """Lazy ambient film layer — poster first, video source attached on view."""
    base = "/assets/film/%s" % clip
    hi = FILM_HI.get(clip, "1920")
    html = ('<div class="%s" data-film="%s" aria-hidden="true">' % (cls, clip))
    if poster:
        html += ('<img class="film-poster" src="%s/poster-960.jpg" '
                 'srcset="%s/poster-960.jpg 960w, %s/poster-1920.jpg 1920w" '
                 'sizes="100vw" alt="" decoding="async" fetchpriority="high">' % (base, base, base))
    html += ('<video class="film-video" muted loop playsinline preload="none" '
             'disablepictureinpicture disableremoteplayback '
             'poster="%s/poster-1920.jpg" '
             'data-film-960="%s/960.mp4" data-film-1920="%s/%s.mp4"></video>' % (base, base, base, hi))
    html += '<div class="film-grade"></div></div>'
    return html

def _hero_art_lines(loc):
    """Datastorm line-work, transparent variant — drawn over the film."""
    return """<svg class="hero-lines" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs>
<radialGradient id="vigL" cx=".5" cy=".46" r=".8">
<stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/>
</radialGradient>
<filter id="grainL"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="matrix" values="0 0 0 0 0.85 0 0 0 0 0.75 0 0 0 0 0.6 0 0 0 .05 0"/></filter>
</defs>
<g stroke="#f3ecdc" stroke-opacity=".10" fill="none">
<path d="M-80 700 Q400 560 820 640 T1680 520"/>
<path d="M-80 760 Q500 640 980 700 T1680 610"/>
<path d="M-80 830 Q600 730 1200 780 T1680 720"/>
</g>
<g stroke="#f3ecdc" stroke-opacity=".07" stroke-width="1">
<path d="M0 620H1600M0 540H1600M0 460H1600M0 380H1600M0 300H1600M0 220H1600M0 140H1600"/>
<path d="M200 0V900M400 0V900M600 0V900M800 0V900M1000 0V900M1200 0V900M1400 0V900"/>
</g>
<g fill="none" stroke="#fcff55" stroke-opacity=".5" stroke-width="1.6">
<path d="M 130 760 A 320 320 0 0 1 356 534"/>
<path d="M 130 760 A 430 430 0 0 1 566 324"/>
<path d="M 130 760 A 540 540 0 0 1 566 220" stroke-dasharray="2 10"/>
</g>
<path d="M130 760 L512 378" stroke="#fcff55" stroke-opacity=".8" stroke-width="1.6"/>
<rect x="508" y="374" width="9" height="9" fill="#fcff55"/>
<!-- trajectory continuation: sweeps the mid-right void, square terminus -->
<g fill="none" stroke="#fcff55" stroke-opacity=".5" stroke-width="1.4">
<path d="M512 378 Q900 306 1320 296"/>
</g>
<g fill="none" stroke="#fcff55" stroke-opacity=".28" stroke-width="1.3" stroke-dasharray="2 10">
<path d="M512 378 Q950 470 1378 432"/>
</g>
<rect x="1316" y="288" width="9" height="9" fill="#fcff55"/>
<g stroke="#fcff55" stroke-opacity=".35" stroke-width="1.2">
<path d="M1320 288 v-22"/><path d="M1329 292 h22"/>
</g>
<g fill="#f3ecdc" fill-opacity=".65">
<rect x="352" y="530" width="7" height="7"/><rect x="560" y="318" width="7" height="7"/>
<rect x="822" y="452" width="5" height="5"/><rect x="1042" y="322" width="5" height="5"/>
<rect x="1240" y="452" width="5" height="5"/><rect x="1120" y="560" width="5" height="5"/>
<rect x="906" y="332" width="6" height="6"/><rect x="1090" y="312" width="6" height="6"/>
<rect x="960" y="436" width="5" height="5"/><rect x="1180" y="446" width="5" height="5"/>
</g>
<g stroke="#f3ecdc" stroke-opacity=".14" stroke-width="1" stroke-dasharray="2 8">
<path d="M567 322 L819 450 M824 455 L1044 325"/>
</g>
<rect width="1600" height="900" filter="url(#grainL)" opacity=".8"/>
<rect width="1600" height="900" fill="url(#vigL)"/>
</svg>"""

FILM_STRINGS = {
 "en": {
  "pause": "Pause film", "play": "Play film",
  "strip_kicker": "Field footage", "strip_title": "The estate, filmed end to end",
  "scene1_k": "Scene 01", "scene1_t": "The code", "scene1_d": "Every line ships as attack surface. We read it the way an adversary does — before it reaches production.",
  "scene2_k": "Scene 02", "scene2_t": "The estate", "scene2_d": "Cables, racks, clouds, endpoints — one map, no orphan infrastructure.",
  "scene3_k": "Scene 03", "scene3_t": "The response", "scene3_d": "When the alert fires at 03:00, humans are already on it. That is the whole product.",
  "strip_cta": "See how we work", "strip_foot": "Real footage. Real operations. No AI-generated imagery.",
  "ticker_k": "Watchtower",
  "ticker_items": [
    "MDR — managed detection & response, 24/7, French & Arabic speaking SOC",
    "Zero Trust — five phases, ninety days, mapped to your real estate",
    "Ransomware tabletop — executive war-game, board-ready report",
    "AI gateway — guardrails on every model your teams call",
    "Incident response — first human on your bridge in under 15 minutes",
    "Cloud posture — one control plane from Casablanca to Abidjan",
  ],
 },
 "fr": {
  "pause": "Mettre le film en pause", "play": "Lire le film",
  "strip_kicker": "Images du terrain", "strip_title": "Le patrimoine, filmé de bout en bout",
  "scene1_k": "Scène 01", "scene1_t": "Le code", "scene1_d": "Chaque ligne livrée est une surface d'attaque. Nous la lisons comme un adversaire — avant la production.",
  "scene2_k": "Scène 02", "scene2_t": "Le patrimoine", "scene2_d": "Câbles, baies, clouds, terminaux — une seule carte, aucune infrastructure orpheline.",
  "scene3_k": "Scène 03", "scene3_t": "La réponse", "scene3_d": "Quand l'alerte sonne à 03:00, des humains sont déjà dessus. C'est tout le produit.",
  "strip_cta": "Voir comment nous travaillons", "strip_foot": "Images réelles. Opérations réelles. Aucune image générée par IA.",
  "ticker_k": "Vigie",
  "ticker_items": [
    "MDR — détection et réponse gérées, SOC 24/7 francophone et arabophone",
    "Zero Trust — cinq phases, quatre-vingt-dix jours, sur votre patrimoine réel",
    "Exercice rançongiciel — wargame exécutif, rapport prêt pour le conseil",
    "Passerelle IA — garde-fous sur chaque modèle appelé par vos équipes",
    "Réponse à incident — premier humain sur votre pont en moins de 15 minutes",
    "Posture cloud — un plan de contrôle de Casablanca à Abidjan",
  ],
 },
}

def film_strip(loc):
    """Home cinematic strip — three real-footage scenes, scroll crossfade + controls."""
    s = FILM_STRINGS[loc]
    scenes = [
        ("2278095", s["scene1_k"], s["scene1_t"], s["scene1_d"]),
        ("6754824", s["scene2_k"], s["scene2_t"], s["scene2_d"]),
        ("38779108", s["scene3_k"], s["scene3_t"], s["scene3_d"]),
    ]
    out = ['<section class="filmstrip-sec" data-filmstrip>']
    out.append('<div class="container">')
    out.append('<p class="eyebrow">%s</p>' % esc(s["strip_kicker"]))
    out.append('<h2 class="t-sec">%s</h2>' % esc(s["strip_title"]))
    out.append('</div>')
    out.append('<div class="filmstrip-frame">')
    out.append('<div class="filmstrip-screen">')
    for i, (clip, k, t, d) in enumerate(scenes):
        base = "/assets/film/%s" % clip
        active = ' is-active' if i == 0 else ''
        hi = FILM_HI.get(clip, "1920")
        out.append(
            '<figure class="filmstrip-scene%s" data-scene="%d">'
            '%s'
            '<figcaption class="filmstrip-cap"><span class="fs-k">%s</span>'
            '<span class="fs-t">%s</span><span class="fs-d">%s</span></figcaption>'
            '</figure>' % (
                active, i,
                ('<img class="film-poster" src="%s/poster-960.jpg" alt="" decoding="async">'
                 '<video class="film-video" muted loop playsinline preload="none" '
                 'poster="%s/poster-1920.jpg" data-film-960="%s/960.mp4" '
                 'data-film-1920="%s/%s.mp4"></video>'
                 '<div class="film-grade"></div>') % (base, base, base, base, hi),
                esc(k), esc(t), esc(d)))
    out.append('</div>')
    # controls: scene dots + play/pause + running timecode
    out.append('<div class="filmstrip-ctrl">')
    out.append('<span class="fs-dots" role="tablist" aria-label="Scènes">')
    for i, (clip, k, t, d) in enumerate(scenes):
        cur = ' aria-selected="true"' if i == 0 else ''
        out.append('<button class="fs-dot%s" data-fs-dot="%d" role="tab" aria-label="%s %s"%s></button>'
                   % (' is-on' if i == 0 else '', i, esc(k), esc(t), cur))
    out.append('</span>')
    out.append('<span class="fs-right">')
    out.append('<span class="fs-tc" data-fs-tc aria-hidden="true">00:00</span>')
    out.append('<button class="fs-play" data-fs-toggle aria-label="%s" aria-pressed="false">'
               '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
               '<path class="ic-pause" d="M9 5v14M15 5v14"/><path class="ic-play" d="M7 4l14 8-14 8z"/>'
               '</svg></button>')
    out.append('</span>')
    out.append('</div>')
    out.append('</div>')
    out.append('<div class="container filmstrip-foot">')
    out.append('<p class="fs-note">%s</p>' % esc(s["strip_foot"]))
    out.append('<a class="btn btn-outline" href="%s"><span>%s</span></a>'
               % (u(loc, "/services"), esc(s["strip_cta"])))
    out.append('</div>')
    out.append('</section>')
    return "".join(out)

def ticker_band(loc):
    """Watchtower marquee — scroll-linked intel ticker, pauses on hover."""
    s = FILM_STRINGS[loc]
    items = "".join('<li class="tk-item"><span class="tk-dot" aria-hidden="true"></span>%s</li>' % esc(x)
                    for x in s["ticker_items"])
    dup = items
    return ('<aside class="ticker" data-ticker aria-label="%s">'
            '<span class="ticker-k"><span class="tk-live" aria-hidden="true"></span>%s</span>'
            '<div class="ticker-vp"><ul class="ticker-track" data-ticker-track>%s%s</ul></div>'
            '</aside>') % (esc(s["ticker_k"]), esc(s["ticker_k"]), items, dup)

def trust_strip(loc):
    """Operating-posture proof band under heroes — the pre-client equivalent of a
    logo wall: standards, coverage and response commitments, stated honestly
    (aligned/mapped/target phrasing — no fabricated certifications)."""
    if loc == "fr":
        k = "Posture opérationnelle"
        chips = [("NIST CSF 2.0", "cadre d'exploitation"),
                 ("ISO/IEC 27001", "démarche alignée"),
                 ("ANSSI · PASSI", "référentiel suivi"),
                 ("RGPD", "protection des données"),
                 ("24/7/365", "astreinte continue"),
                 ("< 15 min", "cible de prise en charge"),
                 ("EN · FR", "parité documentaire 1:1")]
    else:
        k = "Operating posture"
        chips = [("NIST CSF 2.0", "operating framework"),
                 ("ISO/IEC 27001", "aligned program"),
                 ("ANSSI · PASSI", "mapped checklist"),
                 ("GDPR", "data protection"),
                 ("24/7/365", "continuous watch"),
                 ("< 15 min", "triage target"),
                 ("EN · FR", "1:1 documented parity")]
    lis = "".join('<li><b>%s</b><span>%s</span></li>' % (esc(a), esc(b)) for a, b in chips)
    return ('<aside class="trust-band" aria-label="%s"><div class="container trust-in">'
            '<span class="trust-k">%s</span><ul class="trust-row">%s</ul>'
            '</div></aside>') % (esc(k), esc(k), lis)

def hero_home(loc, lines, sub, proof, primary_href, primary_label, secondary_href, secondary_label, news):
    """Homepage cinematic hero — real film (Pexels aerial) under the datastorm lines."""
    ui = C.UI[loc]
    out = ['<section class="hero hero-home"><div class="hero-media">%s%s</div>' % (film_layer("4377018"), _hero_art_lines(loc))]
    if news:
        out.append(news)
    out.append('<div class="container"><div class="hero-copy">')
    out.append('<h1>')
    for i, ln in enumerate(lines):
        if "|" in ln:
            left, right = ln.split("|", 1)
            out.append('<span class="hl"><i class="caret" aria-hidden="true"></i>%s <span class="h-accent">%s</span></span>' % (esc(left), esc(right)))
        else:
            out.append('<span class="hl"><i class="caret" aria-hidden="true"></i>%s</span>' % esc(ln))
    out.append('</h1>')
    out.append('<p class="hero-sub">%s</p>' % "".join('<span>%s</span>' % esc(x) for x in sub))
    out.append('<div class="hero-cta"><a class="btn btn-primary btn-lg" href="%s"><span>%s</span></a>'
               '<a class="btn btn-outline btn-lg" href="%s"><span>%s</span></a></div>' % (
        esc(primary_href), esc(primary_label), esc(secondary_href), esc(secondary_label)))
    if proof:
        out.append('<ul class="hero-proof">%s</ul>' % "".join('<li>%s</li>' % esc(x) for x in proof))
    out.append('</div></div>')
    # bottom-right domain links (reference signature: labeled corner index)
    k = ("Seven domains" if loc == "en" else "Les sept domaines")
    links = ['<p class="hero-links-h"><span aria-hidden="true">+</span> %s</p>' % esc(k)]
    for gslug in GROUPS:
        links.append('<a href="%s">%s</a>' % (
            u(loc, "/products/" + gslug), esc(GROUPS[gslug][loc == "fr"])))
    out.append('<div class="hero-links">%s</div>' % "".join(links))
    out.append('</section>')
    return "".join(out)

def _news_card(loc):
    s = STRINGS[loc]
    if loc == "fr":
        k = "Blog"; t = "Zero Trust : cinq phases qui comptent vraiment"
        ln = "Lire l'article"
    else:
        k = "Blog"; t = "Zero Trust: five phases that actually matter"
        ln = "Read the article"
    art = ('<img src="/assets/film/38779108/poster-960.jpg" alt="" loading="lazy" decoding="async">')
    return ('<aside class="news-card" data-news>'
            '<span class="news-thumb">%s</span>'
            '<span class="news-body"><span class="news-k">%s</span>'
            '<a class="news-t" href="%s">%s</a>'
            '<a class="news-a" href="%s">%s</a></span>'
            '<button class="news-x" data-news-close aria-label="%s">'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
            '</button></aside>') % (
        art, esc(k), u(loc, "/blog/zero-trust-five-phases"), esc(t),
        u(loc, "/blog/zero-trust-five-phases"), esc(ln),
        esc("Close" if loc == "en" else "Fermer"))

# ---------------------------------------------------------------------------
# Inner-page hero
def hero(loc, eyebrow, title, claim, primary_href, primary_label,
         secondary_href=None, secondary_label=None, promo=None, proof=None, art=None, film=None):
    grid = '<div class="page-hero-grid">' if art else ''
    close = '</div>' if art else ''
    fl = film_layer(film, cls="film film-hero") if film else ''
    out = ['<section class="page-hero bg-grid%s"><div class="page-hero-bg" aria-hidden="true">%s</div><div class="container">%s<div class="hero-copy">' % (' has-film' if film else '', fl, grid)]
    if eyebrow:
        out.append('<p class="eyebrow">%s</p>' % esc(eyebrow))
    out.append('<h1 class="t-page">%s</h1>' % _h1(title))
    if claim:
        out.append('<p class="hero-claim">%s</p>' % esc(claim))
    out.append('<div class="hero-cta"><a class="btn btn-primary btn-lg" href="%s"><span>%s</span></a>' % (esc(primary_href), esc(primary_label)))
    if secondary_href:
        out.append('<a class="btn btn-outline btn-lg" href="%s"><span>%s</span></a>' % (esc(secondary_href), esc(secondary_label)))
    out.append('</div>')
    if proof:
        out.append('<ul class="hero-proof">%s</ul>' % "".join('<li>%s</li>' % esc(x) for x in proof))
    if promo:
        out.append('<div class="promo-grid">%s</div>' % promo)
    out.append('</div>')
    if art:
        out.append('<div class="page-hero-art">%s</div>' % art)
    out.append('%s</div></section>' % close)
    return "".join(out) + trust_strip(loc)

# ---------------------------------------------------------------------------
# Hub hero console art — product-UI panel per hub (the market-leader pattern:
# a believable console surface instead of decorative wireframes)
def console_art(loc, title, rows, live=True):
    """rows: list of (name, meta). Renders a compact program-console window."""
    def _row(name, meta):
        return ('<div class="lc-row" tabindex="0"><span class="lc-dot" aria-hidden="true"></span>'
                '<span class="lc-name">%s</span><span class="lc-meta">%s</span>'
                '<span class="lc-toggle is-on" role="img" aria-label="on" aria-hidden="true"><i></i></span></div>' % (
                    esc(name), esc(meta)))
    live_html = ('<span class="lc-live"><i aria-hidden="true"></i>LIVE</span>') if live else ""
    spark = ('<div class="lc-spark"><svg viewBox="0 0 520 48" preserveAspectRatio="none" aria-hidden="true">'
             '<polyline points="0,38 44,32 88,35 132,22 176,28 220,16 264,24 308,10 352,20 396,12 440,22 484,14 520,8" '
             'fill="none" stroke="#fcff55" stroke-width="2"/></svg></div>')
    return ('<div class="lconsole lconsole-hero">'
            '<div class="lc-chrome"><span class="lc-dot-r" aria-hidden="true"></span>'
            '<span class="lc-dot-y" aria-hidden="true"></span><span class="lc-dot-g" aria-hidden="true"></span>'
            '<span class="lc-title">%s</span>%s</div>'
            '<div class="lc-body">%s%s</div></div>') % (
        esc(title), live_html, "".join(_row(a, b) for a, b in rows), spark)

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
<path d="M150 208 L260 145 L370 208 L260 271 Z" fill="#17150f" stroke="#fcff55" stroke-width="1.5"/>
<path d="M150 208 L150 224 L260 287 L260 271 Z" fill="#1d1a13" stroke="#fcff55" stroke-opacity=".55" stroke-width="1.2"/>
<path d="M370 208 L370 224 L260 287 L260 271 Z" fill="#24211a" stroke="#fcff55" stroke-opacity=".55" stroke-width="1.2"/>
<path d="M150 224 L260 287 L370 224" fill="none" stroke="#fcff55" stroke-opacity=".6" stroke-width="1.3"/>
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
<text transform="translate(160 216) rotate(-25.2)" fill="#fcff55">%s</text>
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
<g stroke="#fcff55" stroke-width="1.4" stroke-dasharray="4 5" fill="none">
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
<g fill="#fcff55"><rect x="256" y="148" width="8" height="8"/></g>
<g font-family="'IBM Plex Mono',monospace" font-size="16" font-weight="500" letter-spacing="1.2" fill="#fcff55">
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
<g stroke="#fcff55" stroke-width="1.4" stroke-dasharray="4 5" fill="none">
<path d="M260 132 L294 152 L260 172 L226 152 Z"/>
<path d="M300 109 L334 129 L300 149 L266 129 Z"/>
<path d="M300 155 L334 175 L300 195 L266 175 Z"/>
<path d="M220 109 L254 129 L220 149 L186 129 Z"/>
<path d="M220 155 L254 175 L220 195 L186 175 Z"/>
</g>
<g fill="#fcff55"><rect x="256" y="148" width="8" height="8"/></g>
<g font-family="'IBM Plex Mono',monospace" font-size="16" font-weight="500" letter-spacing="1.2" fill="#fcff55">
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
    color, art = _DOMAIN_ART.get(gslug, ("#baae9b", ""))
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
                (24, "/7", "24/7", "incident response"),
                (None, "", "EN · FR", "bilingual — 1:1 parity")]
    else:
        rows = [(n_groups, "", str(n_groups), "domaines de sécurité"),
                (n_prods, "+", "%d+" % n_prods, "capacités documentées"),
                (n_ind, "", str(n_ind), "secteurs couverts"),
                (24, "/7", "24/7", "réponse aux incidents"),
                (None, "", "EN · FR", "bilingue — parité 1:1")]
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

def link_cards(items):
    cells = []
    for href, t, d in items:
        cells.append('<a class="card card-link" href="%s"><span class="card-ico">%s</span><h3>%s</h3><p>%s</p><span class="card-more" aria-hidden="true">↗</span></a>'
                     % (esc(href), icon(SECTION_ICON[len(cells) % len(SECTION_ICON)]), esc(t), esc(d or "")))
    return '<div class="grid cards">%s</div>' % "".join(cells)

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
    return '<div class="faq">%s</div>' % det

# ---------------------------------------------------------------------------
# Vision statement section (light, centered, watermark — reference signature)
def vision_section(loc, statement):
    if loc == "fr":
        k = "Notre conviction"
    else:
        k = "Our conviction"
    mark = ('<div class="vision-mark">%s</div>' % logo_svg("vm", dark=False, small=True))
    return ('<section class="vision-sec reveal"><div class="container">'
            '<p class="eyebrow">%s</p>'
            '<p class="vision-statement">%s</p>%s</div></section>') % (esc(k), esc(statement), mark)

# ---------------------------------------------------------------------------
# AI posture band — "human-led, AI-accelerated operations" (the delivery
# story; the client-facing story lives on secure-ai-adoption). Honest framing:
# VLMs draft, analysts decide; validation gates; traceable evidence.
def ai_posture_band(loc):
    if loc == "fr":
        k = "Posture IA"
        h = "Des opérations dirigées par l'humain, accélérées par l'IA."
        sub = ("Les modèles vision-langage assistent nos analystes : rédaction du triage d'alertes, "
               "lecture des pièces jointes et des captures d'écran, corrélation des preuves à vitesse machine. "
               "Chaque résultat reste un brouillon jusqu'à sa validation par un analyste autorisé. "
               "Rien n'agit seul.")
        rows = [
            ("Triage assisté par VLM",
             "Des brouillons d'alertes assemblés en secondes — la décision appartient à l'analyste."),
            ("Portes de validation humaines",
             "Chaque action automatisée passe par un point de contrôle humain nommé."),
            ("Preuves traçables",
             "Chaque décision assistée par IA est journalisée, horodatée et vérifiable."),
        ]
        cta = "Voir comment nous sécurisons votre IA"
        cta_h = u(loc, "/solutions/secure-ai-adoption")
    else:
        k = "AI posture"
        h = "Human-led, AI-accelerated operations."
        sub = ("Vision-language models assist our analysts: drafting alert triage, reading attachments "
               "and screenshots, correlating evidence at machine speed. Every output stays a draft until "
               "an authorized analyst validates it. Nothing acts alone.")
        rows = [
            ("VLM-assisted triage",
             "Alert drafts assembled in seconds — the verdict belongs to the analyst."),
            ("Human validation gates",
             "Every automated action passes a named human checkpoint."),
            ("Traceable evidence",
             "Every AI-assisted decision is logged, timestamped and verifiable."),
        ]
        cta = "See how we secure your AI"
        cta_h = u(loc, "/solutions/secure-ai-adoption")
    lis = "".join(
        '<li><span class="aip-ix" aria-hidden="true">%02d</span>'
        '<div><h3>%s</h3><p>%s</p></div></li>' % (i + 1, esc(t), esc(d))
        for i, (t, d) in enumerate(rows))
    return ('<section class="section aip-sec reveal"><div class="container">'
            '<div class="aip-grid">'
            '<div class="aip-lead"><p class="eyebrow">%s</p>'
            '<h2 class="aip-h">%s</h2><p class="aip-sub">%s</p>'
            '<a class="text-link" href="%s">%s <span aria-hidden="true">↗</span></a></div>'
            '<ol class="aip-proofs">%s</ol>'
            '</div></div></section>') % (esc(k), esc(h), esc(sub), esc(cta_h), esc(cta), lis)

# ---------------------------------------------------------------------------
# Two-layer program — console mock + spec rail (replaces floating slabs:
# product-UI density instead of wireframe emptiness)
def layer_diagram(loc):
    if loc == "fr":
        k = "Deux couches, un programme"
        lead = "Les produits posent les contrôles ; les opérations les maintiennent vivants."
        console_t = "harch://program.map"
        live = "EN DIRECT"
        layer1 = "COUCHE 01 — OPÉRATIONS DE SÉCURITÉ"
        layer2 = "COUCHE 02 — CONTRÔLES PRODUIT"
        rows1 = [("Veille détection", "24/7/365"), ("Triage & réponse", "cible < 15 min"), ("Renseignement de menace", "flux continus")]
        rows2 = [("Contrôles réseau", "12 actifs"), ("Contrôles identité", "9 actifs"), ("Contrôles cloud & IA", "10 actifs")]
        spark = "télémétrie partagée → réponse en boucle fermée"
        spec = [("Télémétrie partagée", "Un seul plan de signal pour les deux couches — chaque détection alimente les contrôles, chaque contrôle renvoie sa preuve.", ["1 plan de signal", "EN · FR"]),
                ("Réponse en boucle fermée", "Détecter, contenir, corriger, apprendre — chaque incident referme la boucle sur la carte du programme.", ["détecter → apprendre", "cible < 15 min"]),
                ("Un fichier programme", "Sept domaines, une seule carte : plus de tableaux disparates, une traçabilité de bout en bout.", ["7 domaines", "31+ capacités"]),
                ("Responsabilité nommée", "Une équipe désignée, joignable, qui répond de la boucle entière — pas un ticket dans le vide.", ["astreinte 24/7", "contact direct"])]
    else:
        k = "Two layers, one program"
        lead = "Products set the controls; operations keep them alive."
        console_t = "harch://program.map"
        live = "LIVE"
        layer1 = "LAYER 01 — SECURITY OPERATIONS"
        layer2 = "LAYER 02 — PRODUCT CONTROLS"
        rows1 = [("Detection watch", "24/7/365"), ("Triage & response", "<15 min target"), ("Threat intelligence", "continuous feeds")]
        rows2 = [("Network controls", "12 active"), ("Identity controls", "9 active"), ("Cloud & AI controls", "10 active")]
        spark = "shared telemetry → closed-loop response"
        spec = [("Shared telemetry", "One signal plane for both layers — every detection feeds the controls, every control returns its proof.", ["1 signal plane", "EN · FR"]),
                ("Closed-loop response", "Detect, contain, fix, learn — every incident closes the loop back into the program map.", ["detect → learn", "<15 min target"]),
                ("One program file", "Seven domains, one map: no scattered spreadsheets, end-to-end traceability.", ["7 domains", "31+ capabilities"]),
                ("Named accountability", "A named team on call, answerable for the whole loop — not a ticket into the void.", ["24/7 watch", "direct line"])]
    def lrow(name, meta):
        return ('<div class="lc-row" tabindex="0"><span class="lc-dot" aria-hidden="true"></span>'
                '<span class="lc-name">%s</span><span class="lc-meta">%s</span>'
                '<span class="lc-toggle is-on" role="img" aria-label="on" aria-hidden="true"><i></i></span></div>' % (esc(name), esc(meta)))
    if loc == "fr":
        log_rows = [("14:02:11", "IDENTITÉ — tentative MFA bloquée", "CONF"),
                    ("14:04:37", "RÉSEAU — scan de ports contenu au périmètre", "CONTENU"),
                    ("14:07:52", "ENDPOINT — isolement d'un poste terminé", "RÉSOLU")]
    else:
        log_rows = [("14:02:11", "IDENTITY — MFA brute-force blocked", "CONTAINED"),
                    ("14:04:37", "NETWORK — perimeter scan contained at edge", "CONTAINED"),
                    ("14:07:52", "ENDPOINT — host isolation completed", "RESOLVED")]
    log = ('<div class="lc-log">%s</div>' % "".join(
        '<div class="lc-log-row" tabindex="0"><span class="lc-log-t">%s</span>'
        '<span class="lc-log-e">%s</span><span class="lc-log-s s-ok">%s</span></div>' % (
            esc(t), esc(e), esc(s)) for t, e, s in log_rows))
    console = (
        '<div class="lconsole" data-lconsole>'
        '<div class="lc-chrome"><span class="lc-dot-r" aria-hidden="true"></span><span class="lc-dot-y" aria-hidden="true"></span><span class="lc-dot-g" aria-hidden="true"></span>'
        '<span class="lc-title">%s</span><span class="lc-live"><i aria-hidden="true"></i>%s</span></div>'
        '<div class="lc-body">'
        '<p class="lc-layer">%s</p>%s'
        '<p class="lc-layer">%s</p>%s%s'
        '<div class="lc-spark"><svg viewBox="0 0 520 64" preserveAspectRatio="none" aria-hidden="true">'
        '<polyline points="0,52 34,44 68,48 102,30 136,38 170,22 204,32 238,16 272,26 306,12 340,24 374,18 408,28 442,14 476,22 520,10" fill="none" stroke="#fcff55" stroke-width="2"/>'
        '<polyline points="0,58 34,56 68,59 102,54 136,57 170,52 204,56 238,50 272,54 306,48 340,52 374,49 408,53 442,47 476,50 520,46" fill="none" stroke="#e4ded4" stroke-width="1.4" stroke-opacity=".7"/>'
        '</svg><span>%s</span></div>'
        '</div></div>') % (
        esc(console_t), esc(live), esc(layer1), "".join(lrow(a, b) for a, b in rows1),
        esc(layer2), "".join(lrow(a, b) for a, b in rows2), log, esc(spark))
    specs = "".join(
        '<div class="lspec" tabindex="0"><div class="lspec-head"><span class="lspec-n">%02d</span><h3 class="lspec-t">%s</h3></div>'
        '<p class="lspec-d">%s</p><div class="lspec-chips">%s</div></div>' % (
            i + 1, esc(t), esc(d), "".join('<span class="chip-mini">%s</span>' % esc(c) for c in chips))
        for i, (t, d, chips) in enumerate(spec))
    return ('<section class="section layer-sec bg-grid reveal"><div class="container">'
            '<div class="section-head"><h2>%s</h2><p class="lede">%s</p></div>'
            '<div class="layer-grid"><div class="layer-console">%s</div>'
            '<div class="layer-specs">%s</div></div>'
            '</div></section>') % (esc(k), esc(lead), console, specs)

# ---------------------------------------------------------------------------
# Domain rail — media cards carousel (reference signature)
_DOMAIN_ART = {
 "network-security": ("#baae9b", '<path d="M40 96 L200 40 L360 96 L200 152 Z" fill="none" stroke="#baae9b" stroke-width="1.5"/><circle cx="40" cy="96" r="7" fill="#baae9b"/><circle cx="200" cy="40" r="7" fill="#baae9b"/><circle cx="360" cy="96" r="7" fill="#baae9b"/><circle cx="200" cy="152" r="7" fill="#baae9b"/><path d="M40 96 H360 M200 40 V152" stroke="#baae9b" stroke-opacity=".55"/>'),
 "sase-zero-trust": ("#e4ded4", '<circle cx="200" cy="96" r="80" fill="none" stroke="#e4ded4" stroke-width="1.5"/><circle cx="200" cy="96" r="52" fill="none" stroke="#e4ded4" stroke-opacity=".5" stroke-dasharray="3 8"/><circle cx="200" cy="96" r="12" fill="#e4ded4"/><path d="M200 16 L200 44 M200 148 L200 176 M120 96 H148 M252 96 H280" stroke="#e4ded4" stroke-opacity=".45"/>'),
 "endpoint-xdr": ("#c1ae99", '<rect x="120" y="48" width="160" height="96" rx="4" fill="none" stroke="#c1ae99" stroke-width="1.5"/><path d="M120 144 L200 168 L280 144" fill="none" stroke="#c1ae99" stroke-opacity=".5"/><path d="M156 76 H244 M156 94 H214 M156 112 H230" stroke="#c1ae99" stroke-opacity=".8"/><rect x="228" y="104" width="16" height="16" fill="none" stroke="#c1ae99"/>'),
 "security-operations": ("#fcff55", '<circle cx="200" cy="96" r="76" fill="none" stroke="#fcff55" stroke-opacity=".35" stroke-width="1.4"/><circle cx="200" cy="96" r="48" fill="none" stroke="#fcff55" stroke-opacity=".55" stroke-width="1.4"/><circle cx="200" cy="96" r="20" fill="none" stroke="#fcff55" stroke-width="1.4"/><path d="M200 96 L252 44" stroke="#fcff55" stroke-width="1.6"/><rect x="248" y="40" width="8" height="8" fill="#fcff55"/>'),
 "cloud-security": ("#7a8185", '<path d="M140 128 L200 96 L260 128 L200 160 Z" fill="none" stroke="#7a8185" stroke-width="1.5"/><path d="M140 100 L200 68 L260 100 L200 132 Z" fill="none" stroke="#7a8185" stroke-width="1.5"/><path d="M140 72 L200 40 L260 72 L200 104 Z" fill="none" stroke="#7a8185" stroke-opacity=".45" stroke-width="1.5"/><path d="M140 72 V128 M260 72 V128" stroke="#7a8185" stroke-opacity=".55"/>'),
 "identity-security": ("#baae9b", '<circle cx="200" cy="96" r="60" fill="none" stroke="#baae9b" stroke-width="1.5"/><circle cx="200" cy="80" r="16" fill="none" stroke="#baae9b" stroke-width="1.5"/><path d="M172 130 a28 28 0 0 1 56 0" fill="none" stroke="#baae9b" stroke-width="1.5"/><path d="M200 16 V36 M200 156 V176 M120 96 H140 M260 96 H280" stroke="#baae9b" stroke-opacity=".4"/>'),
 "ai-security": ("#e4ded4", '<rect x="140" y="56" width="120" height="80" rx="4" fill="none" stroke="#e4ded4" stroke-width="1.5"/><path d="M164 76 l8 18 18 8 -18 8 -8 18 -8 -18 -18 -8 18 -8 z" fill="#e4ded4" fill-opacity=".9"/><path d="M216 92 h28 M216 104 h20 M228 76 v-8 M228 116 v8" stroke="#e4ded4" stroke-opacity=".7"/>'),
}

def domain_rail(loc):
    prods_by_group = {}
    for p in PRODUCTS:
        prods_by_group.setdefault(p["group"], []).append(p)
    if loc == "fr":
        k = "Produits"
        t = "Multi-domaines par conception"
        lead = "Chaque domaine porte sa propre carte de capacités — parcourez-les, puis entrez dedans."
        see = "Voir le domaine"
    else:
        k = "Products"
        t = "Multi-domain by design"
        lead = "Each domain carries its own map of capabilities — browse them, then step inside."
        see = "See domain"
    cards = []
    for i, gslug in enumerate(GROUPS):
        color, art = _DOMAIN_ART.get(gslug, ("#baae9b", ""))
        svg = '<svg viewBox="0 0 400 192" fill="none" aria-hidden="true"><rect width="400" height="192" fill="#121212"/>%s</svg>' % art
        n = len(prods_by_group.get(gslug, []))
        cards.append(
            ('<a class="dcard" href="%s"><div class="dcard-art">%s</div>'
             '<div class="dcard-body"><span class="dcard-k">%02d · %d %s</span>'
             '<span class="dcard-t">%s</span><span class="dcard-d">%s</span>'
             '<span class="card-more" aria-hidden="true">↗</span></div></a>') % (
            u(loc, "/products/" + gslug), svg, i + 1, n,
            esc(("capacités" if loc == "fr" else "capabilities")),
            esc(GROUPS[gslug][loc == "fr"]),
            esc(("Voir le domaine" if loc == "fr" else "See the domain"))))
    if loc == "fr":
        end_t = "Tous les produits"; end_d = "Les 31 capacités, domaine par domaine."
    else:
        end_t = "All products"; end_d = "The 31 capabilities, domain by domain."
    cards.append(
        ('<a class="dcard dcard--end" href="%s"><div class="dcard-art dcard-art--end">'
         '<svg viewBox="0 0 400 192" fill="none" aria-hidden="true"><rect width="400" height="192" fill="#fcff55"/>'
         '<path d="M188 96 L212 72 M204 72 h8 v8" stroke="#101008" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
         '<path d="M164 132 h72 M164 144 h48" stroke="#101008" stroke-opacity=".35" stroke-width="2"/>'
         '</svg></div>'
         '<div class="dcard-body"><span class="dcard-k">A–Z</span>'
         '<span class="dcard-t">%s</span><span class="dcard-d">%s</span></div></a>') % (
        u(loc, "/products"), esc(end_t), esc(end_d)))
    arrows = ('<div class="rail-nav" data-rail-nav>'
              '<button class="rail-btn" data-rail-prev aria-label="%s"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button>'
              '<button class="rail-btn" data-rail-next aria-label="%s"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></button>'
              '</div>') % (esc("Previous" if loc == "en" else "Précédent"), esc("Next" if loc == "en" else "Suivant"))
    return ('<section class="section rail-sec reveal"><div class="container">'
            '<div class="rail-head"><div class="section-head"><p class="eyebrow">%s</p>'
            '<h2>%s</h2><p class="lede">%s</p></div>%s</div>'
            '<div class="rail" data-rail>%s</div></div></section>') % (
        esc(k), esc(t), esc(lead), arrows, "".join(cards))

# ---------------------------------------------------------------------------
# Join band (careers — scrim panel over dark, reference anatomy)
def join_band(loc):
    if loc == "fr":
        k = "Rejoindre la mission"
        st = "Harch Security grandit et recrute des ingénieurs exigeants."
        d = "Nous construisons un programme de sécurité honnête, mesurable et bilingue. Si l'exigence vous parle, parlez-nous."
        c1 = "Carrières"; c2 = "Nous écrire"
    else:
        k = "Join the mission"
        st = "Harch Security is growing and hiring exacting engineers."
        d = "We are building an honest, measurable, bilingual security program. If the rigor speaks to you, talk to us."
        c1 = "Careers"; c2 = "Join us"
    art = """<svg viewBox="0 0 1600 620" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><linearGradient id="jsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c2620"/><stop offset="1" stop-color="#121110"/></linearGradient></defs>
<rect width="1600" height="620" fill="url(#jsky)"/>
<g stroke="#f3ecdc" stroke-opacity=".07"><path d="M0 470H1600M0 380H1600M0 290H1600M0 200H1600M0 110H1600M200 0V620M600 0V620M1000 0V620M1400 0V620"/></g>
<g fill="none" stroke="#baae9b" stroke-opacity=".5" stroke-width="1.4">
<path d="M240 470 A 190 190 0 0 1 430 280"/><path d="M240 470 A 300 300 0 0 1 540 170"/>
</g>
<path d="M240 470 L470 240" stroke="#fcff55" stroke-opacity=".45" stroke-width="1.4"/>
<rect x="465" y="235" width="10" height="10" fill="#fcff55"/>
<g fill="#f3ecdc" fill-opacity=".5"><rect x="425" y="275" width="8" height="8"/><rect x="533" y="163" width="8" height="8"/></g>
<g stroke="#f3ecdc" stroke-opacity=".14" stroke-dasharray="2 8"><path d="M470 240 L1200 200"/></g>
<rect width="1600" height="620" fill="#0c0c0c" opacity=".18"/>
</svg>"""
    if loc == "fr":
        rl_k = "Nous recrutons"
        roles = [("Ingénieur sécurité offensive", "Pentest, red team, exigence"), ("Analyste SOC", "Veille, triage, réponse"), ("Ingénieur cloud & IA", "Contrôles, automatisation")]
        ops_k = "Ce que nous opérons"
        ops = ["7 domaines", "EN · FR", "astreinte 24/7"]
    else:
        rl_k = "We are hiring"
        roles = [("Offensive security engineer", "Pentest, red team, rigor"), ("SOC analyst", "Watch, triage, response"), ("Cloud & AI engineer", "Controls, automation")]
        ops_k = "What we operate"
        ops = ["7 domains", "EN · FR", "24/7 watch"]
    roles_html = ('<div class="join-rail"><p class="join-rail-k">%s</p>%s'
                   '<p class="join-rail-k join-ops-k">%s</p><div class="join-ops">%s</div></div>') % (
        esc(rl_k),
        "".join('<a class="join-role" href="%s"><b>%s</b><span>%s</span></a>' % (u(loc, "/careers"), esc(t), esc(d)) for t, d in roles),
        esc(ops_k), "".join('<span class="chip-mini">%s</span>' % esc(o) for o in ops))
    return ('<section class="join-band">'
            '<div class="join-media">%s</div>'
            '<div class="join-scrim"><div class="join-in">'
            '<div class="join-copy"><p class="eyebrow">%s</p><h2 class="join-h">%s</h2><p class="join-d">%s</p>'
            '<div class="join-cta"><a class="btn btn-light btn-lg" href="%s"><span>%s</span></a>'
            '<a class="btn btn-light btn-lg" href="%s"><span>%s</span></a></div></div>%s'
            '</div></div></section>') % (
        art, esc(k), esc(st), esc(d),
        u(loc, "/careers"), esc(c1), u(loc, "/contact"), esc(c2), roles_html)

# ---------------------------------------------------------------------------
def _cta_band(loc):
    """Get-in-touch band — taupe, asymmetric (reference signature)."""
    s = STRINGS[loc]
    if loc == "fr":
        k = "Nous contacter"
        st = "Un premier pas, puis un programme. Dites-nous où vous en êtes — nous construisons la suite avec vous."
        l1 = "Demander une démo"; l2 = "Voir les solutions"; l3 = "Nous écrire"
        tag = "Sécurité d'entreprise — de bout en bout."
        legal = "HARCH SECURITY 2026 · TOUS DROITS RÉSERVÉS"
        sla = [("cible < 15 min", "prise en charge du signalement"), ("24/7/365", "astreinte continue"), ("EN · FR", "une seule parité, zéro traduction à froid"), ("contact direct", "une équipe nommée, pas un ticket")]
    else:
        k = "Get in touch"
        st = "One first step, then a program. Tell us where you stand — we build the rest with you."
        l1 = "Request a demo"; l2 = "See the solutions"; l3 = "Contact us"
        tag = "Enterprise security — end to end."
        sla = [("<15 min target", "triage of any report"), ("24/7/365", "continuous watch"), ("EN · FR", "one parity, zero cold translation"), ("direct line", "a named team, not a ticket")]
    sla_html = ('<ul class="cta-sla">%s</ul>' % "".join(
        '<li><b>%s</b><span>%s</span></li>' % (esc(a), esc(b)) for a, b in sla))
    cards = (
        '<div class="cta-cards">'
        '<div class="cta-card"><h3>%s</h3><p>%s</p><a class="btn btn-dark" href="%s"><span>%s</span></a></div>'
        '<div class="cta-card"><h3>%s</h3><p>%s</p><a class="btn btn-dark" href="%s"><span>%s</span></a></div>'
        '<div class="cta-card"><h3>%s</h3><p>%s</p><a class="btn btn-dark" href="%s"><span>%s</span></a></div>'
        '</div>') % (
        esc(s["cta_card1_t"]), esc(s["cta_card1_d"]), u(loc, "/get-started"), esc(l1),
        esc(s["cta_card2_t"]), esc(s["cta_card2_d"]), u(loc, "/solutions"), esc(l2),
        esc(s["cta_card3_t"]), esc(s["cta_card3_d"]), u(loc, "/contact"), esc(l3))
    mark = ('<svg class="cta-mark" viewBox="0 0 32 32" aria-hidden="true">%s</svg>'
            % _sweep("#141311", "#141311", 1.1, small=True))
    return ('<section class="cta-band">%s<div class="cta-in">'
            '<p class="eyebrow">%s</p>'
            '<div class="cta-main"><h2 class="cta-h2">%s</h2><p class="cta-lede">%s</p>%s%s</div>'
            '</div></section>') % (mark, esc(k), esc(tag), esc(st), sla_html, cards)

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
     "contain": """<svg viewBox="0 0 300 190" fill="none" aria-hidden="true"><g stroke="#fcff55" stroke-width="1.4">
<path d="M40 120 L150 58 L260 120 L150 182 Z" stroke-opacity=".8"/>
<path d="M70 104 L150 60 L230 104" stroke-dasharray="4 5" stroke-opacity=".9"/>
<path d="M70 104 L150 148 L230 104" stroke-dasharray="4 5" stroke-opacity=".9"/></g>
<path d="M150 60 L150 148" stroke="#fcff55" stroke-opacity=".5" stroke-dasharray="3 5"/>
<g fill="#fcff55"><rect x="146" y="102" width="8" height="8"/></g>
<g fill="none" stroke="#f3ecdc" stroke-opacity=".6" stroke-width="1.2"><circle cx="26" cy="30" r="5"/><circle cx="274" cy="30" r="5"/><circle cx="274" cy="158" r="5"/><circle cx="26" cy="158" r="5"/></g>
<g stroke="#f3ecdc" stroke-opacity=".3" stroke-dasharray="2 6"><path d="M32 30 L142 106 M268 30 L158 106 M268 158 L158 112 M32 158 L142 112"/></g></svg>""",
     "eradicate": """<svg viewBox="0 0 300 190" fill="none" aria-hidden="true"><g stroke="#e4ded4" stroke-width="1.4">
<path d="M70 130 L150 86 L230 130 L150 174 Z"/></g>
<g stroke="#e4ded4" stroke-width="1.2"><circle cx="150" cy="130" r="26"/><path d="M150 96 V124 M150 136 V164 M116 130 H144 M156 130 H184" stroke-opacity=".85"/></g>
<g stroke="#f3ecdc" stroke-opacity=".5" stroke-width="1.1"><path d="M64 44 l8 8 M72 44 l-8 8 M236 44 l8 8 M244 44 l-8 8 M64 160 l0 0"/></g>
<path d="M40 30 h16 M244 30 h16" stroke="#f3ecdc" stroke-opacity=".4" stroke-dasharray="2 6"/>
<g stroke="#e4ded4" stroke-opacity=".4" stroke-dasharray="3 5"><path d="M110 60 L138 100 M190 60 L162 100"/></g></svg>""",
     "recover": """<svg viewBox="0 0 300 190" fill="none" aria-hidden="true"><g stroke="#baae9b" stroke-width="1.4">
<path d="M70 128 L150 84 L230 128 L150 172 Z"/></g>
<path d="M132 122 l12 12 24 -26" stroke="#fcff55" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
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
    ls1 = laptop(350, 470, "#fcff55")
    ls2 = laptop(430, 515, "#fcff55")
    ls3 = laptop(510, 560, "#fcff55")
    marks_x = ('<g stroke="#f3ecdc" stroke-opacity=".6" stroke-width="1.2">'
               '<path d="M186 342 l7 7 M193 342 l-7 7"/>'
               '<path d="M266 387 l7 7 M273 387 l-7 7"/></g>')
    arcs = ('<g stroke="#fcff55" stroke-opacity=".75" stroke-width="1.2" fill="none">'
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
<g stroke="#fcff55" stroke-width="1.3" stroke-dasharray="4 5">
<path d="M725 139 L773 167 L725 195 L677 167 Z"/>
<path d="M895 139 L943 167 L895 195 L847 167 Z"/>
<path d="M830 190 L898 229 L830 268 L762 229 Z" stroke-opacity=".9"/>
</g>
<g fill="#fcff55"><rect x="893" y="221" width="8" height="8"/></g>
<g font-family="'IBM Plex Mono',monospace" font-size="11" font-weight="500" letter-spacing="1" fill="#fcff55">
<text transform="translate(786 224) rotate(-25.2)">%s</text>
<text transform="translate(783 239) rotate(-25.2)">%s</text>
</g>
<!-- enclosure label (lavender, along the upper-right edge) -->
<text transform="translate(905 74) rotate(29.3)" font-family="'IBM Plex Mono',monospace" font-size="11.5" font-weight="500" letter-spacing="1.4" fill="#e4ded4">%s</text>
<!-- telemetry arcs: zones -> sensors (dashed yellow curves) -->
<g stroke="#fcff55" stroke-opacity=".6" stroke-width="1.2" stroke-dasharray="4 6" fill="none">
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
    else:
        top_lab = "Back to top"
        sch_lab = "Search"
        sch_ph = "Search a product, solution, service…"
        sch_hint = "Enter — open · ↑↓ — navigate · Esc — close"
        sch_none = "No results"
        sch_open = "Open search"
    return f"""<div class="progress" aria-hidden="true"><i data-progress></i></div>
<button class="to-top" data-to-top aria-label="{esc(top_lab)}" title="{esc(top_lab)}" hidden>
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V6M6 12l6-6 6 6"/></svg>
</button>
<div class="search" data-search hidden>
  <div class="search-backdrop" data-search-close></div>
  <div class="search-panel" role="dialog" aria-modal="true" aria-label="{esc(sch_lab)}">
    <div class="search-row">
      <svg class="search-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.8-3.8"/></svg>
      <input class="search-input" type="search" data-search-input placeholder="{esc(sch_ph)}" autocomplete="off" spellcheck="false" aria-label="{esc(sch_lab)}">
      <button class="search-x" data-search-close aria-label="{esc(sch_open)}" title="Esc">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
      </button>
    </div>
    <ul class="search-results" data-search-results role="listbox" aria-label="{esc(sch_lab)}"></ul>
    <p class="search-none" data-search-none hidden>{esc(sch_none)}</p>
    <p class="search-foot">{esc(sch_hint)} · <kbd>Ctrl</kbd>+<kbd>K</kbd></p>
  </div>
</div>"""

# ---------------------------------------------------------------------------
def _footer(loc):
    ui = C.UI[loc]; f_ = ui["footer"]; s = STRINGS[loc]
    other = "fr" if loc == "en" else "en"
    if loc == "fr":
        nav_h = "Naviguer"
        col_nav = [("Produits", "/products"), ("Solutions", "/solutions"), ("Services", "/services"), ("Ressources", "/resources")]
        comp_h = "Entreprise"
        col_comp = [("À propos", "/about"), ("Carrières", "/careers"), ("Actualités", "/newsroom"), ("Partenaires", "/partners"), ("Contact", "/contact")]
        ind_h = "Secteurs"
        leg_h = "Informations légales"
        support_h = "Assistance"
        col_support = [("Assistance", "/support"), ("Conformité", "/compliance"), ("Offres", "/pricing"), ("Démarrer", "/get-started")]
        tag = "Sécurité d'entreprise — de bout en bout."
        legal = "HARCH SECURITY 2026 · TOUS DROITS RÉSERVÉS"
    else:
        nav_h = "Navigate"
        col_nav = [("Products", "/products"), ("Solutions", "/solutions"), ("Services", "/services"), ("Resources", "/resources")]
        comp_h = "Company"
        col_comp = [("About", "/about"), ("Careers", "/careers"), ("Newsroom", "/newsroom"), ("Partners", "/partners"), ("Contact", "/contact")]
        ind_h = "Industries"
        leg_h = "Legals"
        support_h = "Support"
        col_support = [("Support", "/support"), ("Compliance", "/compliance"), ("Pricing", "/pricing"), ("Get started", "/get-started")]
        tag = "Enterprise security — end to end."
        legal = "HARCH SECURITY 2026 · ALL RIGHTS RESERVED"
    col_ind = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/industries/" + i["slug"]), esc(i[loc]["title"])) for i in INDUSTRIES)
    if loc == "fr":
        std_h = "Standards"
        std = "NIST CSF 2.0 · ISO/IEC 27001 (démarche alignée) · ANSSI PASSI (référentiel) · RGPD"
        follow = "Suivre"
    else:
        std_h = "Standards"
        std = "NIST CSF 2.0 · ISO/IEC 27001 (aligned program) · ANSSI PASSI (mapped) · GDPR"
        follow = "Follow"
    def soc(net, label, d):
        return ('<a class="footer-soc" href="https://%s.com/harchsecurity" target="_blank" rel="noopener" aria-label="%s">'
                '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true">%s</svg></a>' % (net, label, d))
    soc_row = ("<p class=\"footer-h\">%s</p><div class=\"footer-social\">%s%s%s</div>" % (
        esc(follow),
        soc("linkedin", "LinkedIn", '<path d="M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.24 8.31h4.52V23H.24zM8.34 8.31h4.33v2h.06c.6-1.14 2.08-2.34 4.28-2.34 4.58 0 5.42 3.01 5.42 6.92V23h-4.51v-7.13c0-1.7-.03-3.88-2.37-3.88-2.37 0-2.73 1.85-2.73 3.76V23H8.34z"/>'),
        soc("x", "X", '<path d="M18.9 1.15h3.68l-8.04 9.19L24 22.85h-7.4l-5.8-7.59-6.64 7.59H.47l8.6-9.83L0 1.15h7.6l5.24 6.93zm-1.29 19.5h2.04L6.49 3.24H4.3z"/>'),
        soc("github", "GitHub", '<path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.11.79-.25.79-.55v-2.15c-3.2.7-3.87-1.36-3.87-1.36-.53-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.25.73-1.54-2.55-.29-5.23-1.28-5.23-5.69 0-1.26.45-2.28 1.19-3.09-.12-.29-.51-1.45.11-3.03 0 0 .97-.31 3.18 1.18a11.06 11.06 0 0 1 5.78 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.58.23 2.74.12 3.03.74.81 1.18 1.83 1.18 3.09 0 4.42-2.69 5.39-5.25 5.68.41.35.78 1.05.78 2.11v3.13c0 .3.2.67.8.55A11.52 11.52 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"/>')))
    def col(title, links):
        return '<div class="footer-col"><p class="footer-h">%s</p><ul>%s</ul></div>' % (
            esc(title), "".join('<li><a href="%s">%s</a></li>' % (u(loc, h), esc(t)) for t, h in links))
    return f"""<footer class="footer">
 <div class="container">
  <div class="footer-grid">
   <div class="footer-brand">{logo_svg(dark=True)}<p class="footer-brand-name">Harch <span>Security</span></p><p class="footer-tag">{esc(tag)}</p><p class="footer-mail"><a href="mailto:{esc(s['topbar_email'])}">{esc(s['topbar_email'])}</a></p><div class="footer-soc-block">{soc_row}</div></div>
   {col(nav_h, col_nav)}
   {col(comp_h, col_comp)}
   <div class="footer-col"><p class="footer-h">{esc(ind_h)}</p><ul>{col_ind}</ul></div>
   {col(support_h, col_support)}
  </div>
  <div class="footer-standards"><span class="footer-std-k">{esc(std_h)}</span><span class="footer-std">{esc(std)}</span></div>
  <div class="footer-legal">
   <p>{esc(legal)}</p>
   <div class="footer-legal-links">
    <a href="{u(loc, '/privacy')}">{esc(f_['privacy'])}</a>
    <a href="{u(loc, '/terms')}">{esc(f_['terms'])}</a>
    <a class="lang-switch" href="{u(other)}" lang="{other}" hreflang="{other}">{esc(ui['lang_switch'])}</a>
   </div>
  </div>
 </div>
</footer>"""

# ---------------------------------------------------------------------------
LD_ORG = ('{"@context":"https://schema.org","@type":"Organization","name":"Harch Security",'
          '"url":"https://harchsecurity.tech/","description":"Enterprise security across network, cloud, endpoint, identity and AI."}')

def page(loc, path, title, desc, body, trail, is_home=False, ld=None):
    head = _head(loc, path, title, desc)
    if is_home:
        head = head.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % LD_ORG)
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
    return f"""<!DOCTYPE html>
<html lang="{loc}">
{head}
<body>
<a class="skip" href="#main">{esc(ui['skip'])}</a>
{_header(loc, path)}
<main id="main">
{breadcrumb(loc, trail) if trail else ''}
{body}
</main>
{_cta_band(loc)}
{_footer(loc)}
{_site_chrome(loc)}
<script src="/assets/js/main.js" defer></script>
</body>
</html>"""
