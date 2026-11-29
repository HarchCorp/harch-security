# -*- coding: utf-8 -*-
"""Harch Security — HTML layout templates and shared components.

v6 design system: cloud identity, Cloudflare-grade layout language —
white surfaces, single orange accent (#F6821F), full-width navigation,
separate bordered cards (no monolithic boxes), no dark-terminal styling.
"""

import html as _html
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

# ---------------------------------------------------------------------------
def u(loc, path=""):
    if path in ("", "/"):
        return "/%s/" % loc
    return "/%s%s" % (loc, path)

def page_url(loc, path=""):
    if path in ("", "/"):
        return "%s/%s/" % (D, loc)
    return "%s/%s%s" % (D, loc, path)

# ---------------------------------------------------------------------------
# Brand mark — orange cloud with a white H (cloud identity, Cloudflare-grade).
CLOUD_PATH = ("M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 "
              "2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 "
              "0-2.64-2.05-4.78-4.65-4.96z")

def _cloud_mark(hcls="hm"):
    return ('<svg viewBox="0 0 24 24" class="%s" aria-hidden="true">'
            '<path d="%s" fill="#F6821F"/>'
            '<path d="M8.6 8.2v7.6M15.4 8.2v7.6M8.6 12h6.8" stroke="#fff" '
            'stroke-width="2.1" stroke-linecap="round" fill="none"/></svg>') % (hcls, CLOUD_PATH)

import itertools
_logo_seq = itertools.count(1)

def logo_svg(cls="logo-mark"):
    """Cloud + H monogram on the Harch orange (v6 identity)."""
    return ('<svg class="%s" viewBox="0 0 24 24" fill="none" aria-hidden="true">'
            '<path d="%s" fill="#F6821F"/>'
            '<path d="M8.6 8.2v7.6M15.4 8.2v7.6M8.6 12h6.8" stroke="#FFFFFF" '
            'stroke-width="2.1" stroke-linecap="round" fill="none"/></svg>') % (cls, CLOUD_PATH)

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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap">
<meta name="theme-color" content="#FFFFFF">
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

def _topbar(loc, path):
    ui = C.UI[loc]; s = STRINGS[loc]; other = "fr" if loc == "en" else "en"
    return f"""<div class="topbar">
  <div class="container topbar-in">
    <p class="topbar-mail"><a href="mailto:{esc(s['topbar_email'])}">{esc(s['topbar_email'])}</a></p>
    <div class="topbar-actions">
      <a class="topbar-link" href="{u(loc, '/support')}">{esc(s['topbar_support'])}</a>
      <span class="topbar-sep" aria-hidden="true"></span>
      <a class="topbar-link topbar-incident" href="{u(loc, '/services/incident-response')}">{esc(ui['topbar']['under_attack'])}</a>
      <span class="topbar-sep" aria-hidden="true"></span>
      <a class="lang-switch" href="{u(other, path)}" lang="{other}" hreflang="{other}">{esc(ui['lang_switch'])}</a>
    </div>
  </div>
</div>"""

def _mega_col(items, loc, prefix=""):
    return "\n".join(
        '<li><a href="%s">%s</a></li>' % (
            u(loc, ("/%s/%s" % (prefix, it)) if prefix else ("/" + it)), esc(label))
        for label, it in items)

def _nav(loc):
    ui = C.UI[loc]
    prods_by_group = {}
    for p in PRODUCTS:
        prods_by_group.setdefault(p["group"], []).append(p)
    # Products mega — 3 compact columns of groups (Cloudflare-style panel)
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
            blocks.append('<p class="mega-col-h"><a href="%s">%s<span>%s</span></a></p><ul>%s</ul>' % (
                u(loc, "/products/" + gslug), icon(GROUP_ICON[gslug], "ico ico-sm"), esc(gname),
                "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/products/" + slug), esc(t)) for t, slug in links)))
        cols.append('<div class="mega-col">%s</div>' % "".join(blocks))
    all_label = ui["footer"]["all_products"]
    all_row = ('<div class="mega-all"><a class="mega-all-main" href="%s">%s</a>'
               '<a href="%s">%s</a><a href="%s">%s</a><a href="%s">%s</a></div>') % (
        u(loc, "/products"), esc(all_label),
        u(loc, "/solutions"), esc(ui["nav"]["solutions"]),
        u(loc, "/services"), esc(ui["nav"]["services"]),
        u(loc, "/get-started"), esc(ui["topbar"]["get_started"]))
    products_mega = '<div class="mega mega-prod"><div class="mega-cols">%s</div>%s</div>' % ("".join(cols), all_row)

    # Solutions mega
    sol_links = [(s[loc]["title"], s["slug"]) for s in SOLUTIONS]
    ind_links = [(i[loc]["title"], i["slug"]) for i in INDUSTRIES]
    solutions_mega = (
        '<div class="mega mega-two"><div class="mega-cols">'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div>'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>%s<li><a href="%s">%s</a></li></ul></div>'
        '</div></div>') % (
        esc(ui["nav"]["solutions"]), _mega_col(sol_links, loc, "solutions"),
        esc(ui["nav"]["industries"]), _mega_col(ind_links, loc, "industries"),
        u(loc, "/industries"), esc(ui["buttons"]["see_all_industries"]))

    # Industries mega
    industries_mega = '<div class="mega"><div class="mega-cols"><div class="mega-col"><p class="mega-col-h">%s</p><ul>%s<li><a href="%s">%s</a></li></ul></div></div></div>' % (
        esc(ui["nav"]["industries"]), _mega_col(ind_links, loc, "industries"),
        u(loc, "/industries"), esc(ui["buttons"]["see_all_industries"]))

    # Services mega
    srv_links = [(s[loc]["title"], s["slug"]) for s in SERVICES]
    services_mega = '<div class="mega"><div class="mega-cols"><div class="mega-col"><p class="mega-col-h">%s</p><ul>%s<li><a href="%s">%s</a></li></ul></div></div></div>' % (
        esc(ui["nav"]["services"]), _mega_col(srv_links, loc, "services"),
        u(loc, "/services"), esc(ui["buttons"]["see_all_services"]))

    # Resources mega — blog, pricing, support and compliance surfaced directly.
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
        esc(r1h), _mega_col([(l, "/" + p) for l, p in r1], loc, "") if False else "".join(
            '<li><a href="%s">%s</a></li>' % (u(loc, "/" + p), esc(l)) for l, p in r1),
        esc(r2h), "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/" + p), esc(l)) for l, p in r2))

    # Partners mega
    part_links = [(p[loc]["title"], p["slug"]) for p in M.PARTNERS]
    partners_mega = '<div class="mega"><div class="mega-cols"><div class="mega-col"><p class="mega-col-h">%s</p><ul>%s</ul></div></div></div>' % (
        esc(ui["nav"]["partners"]), _mega_col(part_links, loc, "partners"))

    def item(label, href, mega, key):
        return ('<details class="nav-item" data-nav><summary><a href="%s">%s</a></summary>%s</details>'
                % (esc(href), esc(label), mega))
    return ('<nav class="nav" aria-label="Main">' +
            item(ui["nav"]["products"], u(loc, "/products"), products_mega, "products") +
            item(ui["nav"]["solutions"], u(loc, "/solutions"), solutions_mega, "solutions") +
            item(ui["nav"]["industries"], u(loc, "/industries"), industries_mega, "industries") +
            item(ui["nav"]["services"], u(loc, "/services"), services_mega, "services") +
            item(ui["nav"]["resources"], u(loc, "/resources"), resources_mega, "resources") +
            item(ui["nav"]["partners"], u(loc, "/partners"), partners_mega, "partners") +
            '</nav>')

def _header(loc):
    ui = C.UI[loc]
    return f"""<header class="header">
  <div class="container header-in">
    <a class="brand" href="{u(loc)}" aria-label="Harch Security">
      {logo_svg()}
      <span class="brand-txt"><strong>HARCH</strong><span class="brand-sub">SECURITY</span></span>
    </a>
    <button class="nav-toggle" data-nav-toggle aria-expanded="false" aria-controls="mainnav" aria-label="Menu"><span></span><span></span><span></span></button>
    <div class="nav-wrap" id="mainnav">{_nav(loc)}</div>
    <div class="header-cta">
      <a class="btn btn-outline" href="{u(loc, '/get-started')}">{esc(ui['buttons']['demo'])}</a>
      <a class="btn btn-primary btn-incident" href="{u(loc, '/services/incident-response')}">{esc(ui['topbar']['under_attack'])}</a>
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
    """H1 with optional accent: 'Left part|accented right part'."""
    if "|" in title:
        left, right = title.split("|", 1)
        return '%s <span class="h-accent">%s</span>' % (esc(left), esc(right))
    return esc(title)

def hero(loc, eyebrow, title, claim, primary_href, primary_label,
         secondary_href=None, secondary_label=None, promo=None):
    out = ['<section class="hero"><div class="container"><div class="hero-grid">']
    out.append('<div class="hero-copy">')
    if eyebrow:
        out.append('<p class="eyebrow">%s</p>' % esc(eyebrow))
    out.append('<h1>%s</h1>' % _h1(title))
    if claim:
        out.append('<p class="hero-claim">%s</p>' % esc(claim))
    out.append('<div class="hero-cta"><a class="btn btn-primary btn-lg" href="%s">%s</a>' % (esc(primary_href), esc(primary_label)))
    if secondary_href:
        out.append('<a class="btn btn-outline btn-lg" href="%s">%s</a>' % (esc(secondary_href), esc(secondary_label)))
    out.append('</div>')
    if promo:
        out.append('<div class="promo-grid">%s</div>' % promo)
    out.append('</div>')
    out.append(_hero_visual(loc))
    out.append('</div></div></section>')
    return "".join(out)

def _hero_visual(loc):
    """Hero side: connectivity globe in the Harch orange + live coverage chips.
    Honest figures only (counts come from the data modules)."""
    n_prods = len(PRODUCTS); n_groups = len(GROUPS)
    gid = "hvg%d" % next(_logo_seq)
    if loc == "fr":
        chips = [
            ("globe", "%d+ capacités" % n_prods, "réseau, cloud, terminaux, identités, IA"),
            ("bolt", "24/7", "réponse aux incidents"),
            ("users", "EN · FR", "accompagnement bilingue"),
        ]
        aria = "Couverture de la plateforme Harch"
    else:
        chips = [
            ("globe", "%d+ capabilities" % n_prods, "network, cloud, endpoint, identity, AI"),
            ("bolt", "24/7", "incident response"),
            ("users", "EN · FR", "bilingual delivery"),
        ]
        aria = "Harch platform coverage"
    chip_html = "".join(
        '<div class="hv-chip">%s<span class="hv-chip-n">%s</span><span class="hv-chip-l">%s</span></div>'
        % (icon(k, "ico hv-ico"), esc(n), esc(l)) for k, n, l in chips)
    return (
        '<aside class="hero-visual" aria-label="%s">'
        '<svg class="hv-globe" viewBox="0 0 520 420" fill="none" aria-hidden="true">'
        '<defs><linearGradient id="%s" x1="80" y1="40" x2="440" y2="380" gradientUnits="userSpaceOnUse">'
        '<stop stop-color="#F6821F"/><stop offset="1" stop-color="#FBAD41"/></linearGradient></defs>'
        '<g stroke="url(#%s)" stroke-width="1.7" opacity=".92">'
        '<circle cx="260" cy="210" r="152"/>'
        '<ellipse cx="260" cy="210" rx="152" ry="60"/>'
        '<ellipse cx="260" cy="210" rx="152" ry="112"/>'
        '<ellipse cx="260" cy="210" rx="60" ry="152"/>'
        '<ellipse cx="260" cy="210" rx="112" ry="152"/>'
        '<path d="M108 210h304M260 58v304"/>'
        '</g>'
        '<g stroke="#F6821F" stroke-width="1.6" stroke-dasharray="3 6" opacity=".55">'
        '<path d="M108 118C160 44 360 44 412 118M108 302C160 376 360 376 412 302"/>'
        '</g>'
        '<g fill="#F6821F">'
        '<circle cx="108" cy="210" r="5"/><circle cx="412" cy="210" r="5"/>'
        '<circle cx="260" cy="58" r="5"/><circle cx="260" cy="362" r="5"/>'
        '<circle cx="163" cy="112" r="4" fill="#FBAD41"/><circle cx="357" cy="112" r="4" fill="#FBAD41"/>'
        '<circle cx="163" cy="308" r="4" fill="#FBAD41"/><circle cx="357" cy="308" r="4" fill="#FBAD41"/>'
        '</g>'
        '<g stroke="#F6821F" stroke-width="1.4" opacity=".5">'
        '<path d="M108 210L163 112M412 210L357 112M108 210L163 308M412 210L357 308"/>'
        '</g>'
        '</svg>'
        '<div class="hv-chips">%s</div>'
        '</aside>') % (esc(aria), gid, gid, chip_html)

def promo_cards(loc):
    """Two resource cards under the hero CTAs (Cloudflare-style promo row)."""
    s = STRINGS[loc]
    if loc == "fr":
        d1 = "La trajectoire Zero Trust décrite en cinq phases, sans théorie inutile."
        cta = "Découvrir les produits"
    else:
        d1 = "The Zero Trust journey, broken into five phases, without the theory."
        cta = "Explore products"
    cards = [
        ('<a class="promo-card" href="%s"><span class="promo-badge">%s</span>'
         '<h3>%s</h3><p>%s</p><span class="promo-link">%s <span aria-hidden="true">→</span></span></a>')
        % (u(loc, "/blog/zero-trust-five-phases"), esc(s["promo1_b"]), esc(s["promo1_t"]), esc(d1), esc(s["promo1_l"])),
        ('<a class="promo-card" href="%s"><span class="promo-badge">%s</span>'
         '<h3>%s</h3><p>%s</p><span class="promo-link">%s <span aria-hidden="true">→</span></span></a>')
        % (u(loc, "/resources/glossary"), esc(s["promo2_b"]), esc(s["promo2_t"]), esc(s["promo2_d"]), esc(s["promo2_l"])),
    ]
    return "".join(cards)

def stats_band(loc, cls="", bare=False):
    """Deterministic stats row — counts computed from the data modules (no invention)."""
    n_prods = len(PRODUCTS); n_ind = len(INDUSTRIES); n_groups = len(GROUPS)
    if loc == "en":
        rows = [("%d+" % n_prods, "documented capabilities"),
                (str(n_ind), "industries served"),
                ("24/7", "incident response"),
                ("EN · FR", "bilingual — 1:1 parity")]
    else:
        rows = [("%d+" % n_prods, "capacités documentées"),
                (str(n_ind), "secteurs couverts"),
                ("24/7", "réponse aux incidents"),
                ("EN · FR", "bilingue — parité 1:1")]
    cells = "".join('<div class="stat"><span class="stat-n">%s</span><span class="stat-l">%s</span></div>' % (n, esc(l)) for n, l in rows)
    if bare:
        return '<div class="stats-in">%s</div>' % cells
    return '<section class="stats%s"><div class="container stats-in">%s</div></section>' % ((" " + cls) if cls else "", cells)

def section(title, inner, cls="", sub=None, idattr=None):
    sid = ' id="%s"' % idattr if idattr else ""
    sub_html = '<p class="lede">%s</p>' % esc(sub) if sub else ""
    h = '<h2>%s</h2>' % esc(title) if title else ""
    return '<section class="section %s"%s><div class="container"><div class="section-head">%s%s</div>%s</div></section>' % (cls, sid, h, sub_html, inner)

def cards(items, cls="grid cards"):
    cells = []
    for i, (t, d) in enumerate(items):
        cells.append('<article class="card"><span class="card-ico">%s</span><h3>%s</h3><p>%s</p></article>'
                     % (icon(SECTION_ICON[i % len(SECTION_ICON)]), esc(t), esc(d)))
    return '<div class="%s">%s</div>' % (cls, "".join(cells))

def link_cards(items):
    cells = []
    for href, t, d in items:
        cells.append('<a class="card card-link" href="%s"><span class="card-ico">%s</span><h3>%s</h3><p>%s</p><span class="card-more" aria-hidden="true">→</span></a>'
                     % (esc(href), icon(SECTION_ICON[len(cells) % len(SECTION_ICON)]), esc(t), esc(d or "")))
    return '<div class="grid cards">%s</div>' % "".join(cells)

def list_block(items, numbered=False):
    if numbered:
        lis = "".join('<li><span class="num">%02d</span><p>%s</p></li>' % (i + 1, esc(x)) for i, x in enumerate(items))
    else:
        lis = "".join('<li><span>%s</span><p>%s</p></li>' % (icon(SECTION_ICON[i % len(SECTION_ICON)], "ico ico-sm"), esc(x)) for i, x in enumerate(items))
    return '<ol class="use-list">%s</ol>' % lis

def faq(items):
    det = "".join('<details class="faq-item"><summary>%s</summary><div class="faq-a">%s</div></details>'
                  % (esc(q), esc(a)) for q, a in items)
    return '<div class="faq">%s</div>' % det

def _cta_band(loc):
    """Final CTA — three separate offer cards (Cloudflare-style close)."""
    s = STRINGS[loc]; ui = C.UI[loc]
    if loc == "fr":
        k = "Commencez à sécuriser votre entreprise"
        t = "Un premier pas, puis un programme. Dites-nous où vous en êtes — nous construisons la suite avec vous."
    else:
        k = "Start securing your business"
        t = "One first step, then a program. Tell us where you stand — we build the rest with you."
    cards = (
        '<div class="cta-card"><h3>%s</h3><p>%s</p><a class="btn btn-primary" href="%s">%s</a></div>'
        '<div class="cta-card"><h3>%s</h3><p>%s</p><a class="btn btn-outline" href="%s">%s</a></div>'
        '<div class="cta-card"><h3>%s</h3><p>%s</p><a class="btn btn-outline" href="%s">%s</a></div>'
    ) % (
        esc(s["cta_card1_t"]), esc(s["cta_card1_d"]), u(loc, "/get-started"), esc(ui["buttons"]["demo"]),
        esc(s["cta_card2_t"]), esc(s["cta_card2_d"]), u(loc, "/solutions"), esc(s["cta_card2_l"]),
        esc(s["cta_card3_t"]), esc(s["cta_card3_d"]), u(loc, "/contact"), esc(s["cta_card3_l"]),
    )
    return ('<section class="cta-band"><div class="container cta-in">'
            '<h2>%s</h2><p class="cta-lede">%s</p><div class="cta-cards">%s</div></div></section>'
            % (esc(k), esc(t), cards))

def _footer(loc):
    ui = C.UI[loc]; f_ = ui["footer"]; s = STRINGS[loc]
    prods_by_group = {}
    for p in PRODUCTS:
        prods_by_group.setdefault(p["group"], []).append(p)
    col_products = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/products/" + g), esc(GROUPS[g][0 if loc == "en" else 1])) for g in GROUPS)
    col_products += '<li><a href="%s">%s</a></li>' % (u(loc, "/products"), esc(f_["all_products"]))
    col_solutions = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/solutions/" + s_["slug"]), esc(s_[loc]["title"])) for s_ in SOLUTIONS[:6])
    col_solutions += '<li><a href="%s">%s</a></li>' % (u(loc, "/solutions"), esc(f_["all_solutions"]))
    col_services = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/services/" + s_["slug"]), esc(s_[loc]["title"])) for s_ in SERVICES[:6])
    col_services += '<li><a href="%s">%s</a></li>' % (u(loc, "/services"), esc(f_["all_services"]))
    col_industries = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/industries/" + i["slug"]), esc(i[loc]["title"])) for i in INDUSTRIES[:4])
    col_industries += '<li><a href="%s">%s</a></li>' % (u(loc, "/industries"), esc(f_["all_industries"]))
    # "Get started" column (Cloudflare-style PRise en main)
    if loc == "fr":
        start_h = "Prise en main"
        col_start = ('<li><a href="%s">Demander une démo</a></li>'
                     '<li><a href="%s">Offres et engagement</a></li>'
                     '<li><a href="%s">Assistance</a></li>'
                     '<li><a href="%s">Conformité</a></li>'
                     '<li><a href="%s">Démarrer</a></li>') % (
                     u(loc, "/get-started"), u(loc, "/pricing"), u(loc, "/support"), u(loc, "/compliance"), u(loc, "/get-started"))
        res_h = f_["resources"]
        col_res = ('<li><a href="%s">Blog</a></li><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>') % (
                   u(loc, "/blog"), u(loc, "/resources/glossary"), f_["glossary"], u(loc, "/newsroom"), f_["newsroom"], u(loc, "/partners"), f_["partners"])
    else:
        start_h = "Get started"
        col_start = ('<li><a href="%s">Request a demo</a></li>'
                     '<li><a href="%s">Pricing & engagement</a></li>'
                     '<li><a href="%s">Support</a></li>'
                     '<li><a href="%s">Compliance</a></li>'
                     '<li><a href="%s">Get started</a></li>') % (
                     u(loc, "/get-started"), u(loc, "/pricing"), u(loc, "/support"), u(loc, "/compliance"), u(loc, "/get-started"))
        res_h = f_["resources"]
        col_res = ('<li><a href="%s">Blog</a></li><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>') % (
                   u(loc, "/blog"), u(loc, "/resources/glossary"), f_["glossary"], u(loc, "/newsroom"), f_["newsroom"], u(loc, "/partners"), f_["partners"])
    col_company = ('<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>'
                   '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>'
                   '<li><a href="%s">%s</a></li>') % (
                   u(loc, "/about"), esc(f_["about"]), u(loc, "/careers"), esc(f_["careers"]),
                   u(loc, "/contact"), esc(f_["contact"]), u(loc, "/get-started"), esc(f_["get_started"]),
                   u(loc, "/privacy"), esc(f_["privacy"]), u(loc, "/terms"), esc(f_["terms"]),
                   u(loc, "/support"), esc(s["topbar_support"]))
    other = "fr" if loc == "en" else "en"
    year = "2026"
    tagline = ("Sécurité d'entreprise — de bout en bout." if loc == "fr"
               else "Enterprise security — end to end.")
    return f"""<footer class="footer">
 <div class="container">
  <div class="footer-grid">
   <div class="footer-brand">{logo_svg()}<p class="footer-brand-name">HARCH <span>SECURITY</span></p><p class="footer-tag">{esc(tagline)}</p><p class="footer-mail"><a href="mailto:{esc(s['topbar_email'])}">{esc(s['topbar_email'])}</a></p></div>
   <div class="footer-col"><p class="footer-h">{esc(start_h)}</p><ul>{col_start}</ul></div>
   <div class="footer-col"><p class="footer-h">{esc(f_['products'])}</p><ul>{col_products}</ul></div>
   <div class="footer-col"><p class="footer-h">{esc(f_['solutions'])}</p><ul>{col_solutions}</ul></div>
   <div class="footer-col"><p class="footer-h">{esc(f_['services'])}</p><ul>{col_services}</ul></div>
   <div class="footer-col"><p class="footer-h">{esc(res_h)}</p><ul>{col_res}</ul></div>
   <div class="footer-col"><p class="footer-h">{esc(f_['industries'])}</p><ul>{col_industries}</ul></div>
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
