# -*- coding: utf-8 -*-
"""Harch Security — HTML layout templates and shared components."""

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
import itertools
_logo_seq = itertools.count(1)

def logo_svg(cls="logo-mark"):
    """Hexagon-H monogram, cyan-to-azure gradient (v5 identity)."""
    gid = "hxg%d" % next(_logo_seq)
    return ('<svg class="%s" viewBox="0 0 32 32" fill="none" aria-hidden="true">'
            '<defs><linearGradient id="%s" x1="6" y1="4" x2="26" y2="28" gradientUnits="userSpaceOnUse">'
            '<stop stop-color="#00E0FF"/><stop offset="1" stop-color="#3D8BFF"/></linearGradient></defs>'
            '<path d="M16 2.4 27.4 9v14L16 29.6 4.6 23V9Z" fill="url(#%s)"/>'
            '<path d="M11.4 9.8v12.4M20.6 9.8v12.4M11.4 16h9.2" stroke="#05070D" stroke-width="3" stroke-linecap="square"/>'
            '</svg>' % (cls, gid, gid))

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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap">
<meta name="theme-color" content="#05070D">
<link rel="stylesheet" href="/assets/css/main.css">
</head>"""

# ---------------------------------------------------------------------------
def _topbar(loc, path):
    ui = C.UI[loc]; other = "fr" if loc == "en" else "en"
    return f"""<div class="topbar">
  <div class="container topbar-in">
    <p class="topbar-tag">{esc(ui['topbar']['tagline'])}</p>
    <div class="topbar-actions">
      <a class="topbar-link topbar-incident" href="{u(loc, '/services/incident-response')}">{esc(ui['topbar']['under_attack'])}</a>
      <span class="topbar-sep" aria-hidden="true"></span>
      <a class="lang-switch" href="{u(other, path)}" lang="{other}" hreflang="{other}">{esc(ui['lang_switch'])}</a>
    </div>
  </div>
</div>"""

def _mega_col(items, loc, prefix=""):
    # FIX: leading slash so u() yields /en/<section>/<slug> instead of /en<section>/<slug>
    return "\n".join(
        '<li><a href="%s">%s</a></li>' % (
            u(loc, ("/%s/%s" % (prefix, it)) if prefix else ("/" + it)), esc(label))
        for label, it in items)

def _nav(loc):
    ui = C.UI[loc]
    prods_by_group = {}
    for p in PRODUCTS:
        prods_by_group.setdefault(p["group"], []).append(p)
    # Products mega
    tiles = []
    for gslug, (gname_en, gname_fr) in GROUPS.items():
        gname = gname_en if loc == "en" else gname_fr
        # FIX: carry (title, slug) pairs so each capability link uses its own slug
        links = [(p[loc]["title"], p["slug"]) for p in prods_by_group[gslug]]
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

    # Solutions mega
    sol_links = [(s[loc]["title"], s["slug"]) for s in SOLUTIONS]
    ind_links = [(i[loc]["title"], i["slug"]) for i in INDUSTRIES]
    solutions_mega = (
        '<div class="mega"><div class="mega-cols">'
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

    # Resources mega
    resources_mega = (
        '<div class="mega"><div class="mega-cols">'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>'
        '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>'
        '<li><a href="%s">%s</a></li></ul></div>'
        '<div class="mega-col"><p class="mega-col-h">%s</p><ul>'
        '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>'
        '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>'
        '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li></ul></div>'
        '</div></div>') % (
        esc(ui["nav"]["resources"]),
        u(loc, "/resources"), esc(ui["nav"]["resources"]),
        u(loc, "/resources/glossary"), esc(ui["footer"]["glossary"]),
        u(loc, "/get-started"), esc(ui["topbar"]["get_started"]),
        esc(ui["footer"]["company"]),
        u(loc, "/about"), esc(ui["footer"]["about"]),
        u(loc, "/careers"), esc(ui["footer"]["careers"]),
        u(loc, "/newsroom"), esc(ui["footer"]["newsroom"]),
        u(loc, "/contact"), esc(ui["footer"]["contact"]),
        u(loc, "/privacy"), esc(ui["footer"]["privacy"]),
        u(loc, "/terms"), esc(ui["footer"]["terms"]))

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
    return f"""<header class="header">
  <div class="container header-in">
    <a class="brand" href="{u(loc)}" aria-label="Harch Security">
      {logo_svg()}
      <span class="brand-txt"><strong>HARCH</strong><em>SECURITY</em></span>
    </a>
    <button class="nav-toggle" data-nav-toggle aria-expanded="false" aria-controls="mainnav" aria-label="Menu"><span></span><span></span><span></span></button>
    <div class="nav-wrap" id="mainnav">{_nav(loc)}</div>
    <div class="header-cta"><a class="btn btn-primary" href="{u(loc, '/contact')}">{esc(C.UI[loc]['buttons']['contact'])}</a></div>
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

def hero(loc, eyebrow, title, claim, primary_href, primary_label, secondary_href=None, secondary_label=None):
    out = [f'<section class="hero"><div class="container"><div class="hero-grid">']
    out.append('<div class="hero-copy">')
    if eyebrow:
        out.append(f'<p class="eyebrow">{esc(eyebrow)}</p>')
    out.append(f'<h1>{esc(title)}</h1>')
    if claim:
        out.append(f'<p class="hero-claim">{esc(claim)}</p>')
    out.append('<div class="hero-cta"><a class="btn btn-primary" href="%s">%s</a>' % (esc(primary_href), esc(primary_label)))
    if secondary_href:
        out.append('<a class="btn btn-ghost" href="%s">%s</a>' % (esc(secondary_href), esc(secondary_label)))
    out.append('</div></div>')
    out.append(_terminal(loc))
    out.append('</div></div></section>')
    return "".join(out)

def _terminal(loc):
    """Hero side panel: SOC-style terminal window (honest preview, no invented metrics)."""
    if loc == "en":
        rows = [
            ("network", "perimeter + transport"), ("cloud", "posture + runtime"),
            ("endpoints", "XDR telemetry"), ("identities", "verified access"),
            ("AI", "governance"),
        ]
        cmd = "harch platform --coverage"
        badge, live, langs, aria = "Platform preview", "incident channel 24/7", "EN · FR", "Platform coverage preview"
    else:
        rows = [
            ("réseau", "périmètre + transport"), ("cloud", "posture + runtime"),
            ("terminaux", "télémétrie XDR"), ("identités", "accès vérifiés"),
            ("IA", "gouvernance"),
        ]
        cmd = "harch platform --couverture"
        badge, live, langs, aria = "Aperçu plateforme", "canal incidents 24/7", "EN · FR", "Aperçu couverture de la plateforme"
    lines = ['<p class="t-line t-cmd" style="--i:0"><span class="t-p">$</span>%s</p>' % esc(" " + cmd)]
    for i, (k, v) in enumerate(rows, start=1):
        lines.append('<p class="t-line" style="--i:%d"><span class="t-s">✓</span>'
                     '<span class="t-k">%s</span><span class="t-d" aria-hidden="true"></span>'
                     '<span class="t-v">%s</span></p>' % (i, esc(k), esc(v)))
    lines.append('<p class="t-line t-cmd" style="--i:%d"><span class="t-p">$</span> <span class="t-cursor">█</span></p>' % (len(rows) + 1))
    return ('<aside class="term" aria-label="%s">'
            '<div class="term-bar"><span class="term-dot r" aria-hidden="true"></span>'
            '<span class="term-dot a" aria-hidden="true"></span><span class="term-dot g" aria-hidden="true"></span>'
            '<span class="term-title">harch@platform:~</span><span class="term-badge">%s</span></div>'
            '<div class="term-body">%s</div>'
            '<div class="term-foot"><span class="t-live">%s</span><span class="t-sep" aria-hidden="true"></span><span>%s</span></div>'
            '</aside>') % (esc(aria), esc(badge), "".join(lines), esc(live), esc(langs))

def stats_band(loc):
    """Deterministic stats row — counts computed from the data modules (no invention)."""
    n_prods = len(PRODUCTS); n_ind = len(INDUSTRIES)
    if loc == "en":
        rows = [("%d+" % n_prods, "documented capabilities"),
                (str(n_ind), "industries served"),
                ("24/7", "incident channel"),
                ("EN · FR", "bilingual — 1:1 parity")]
    else:
        rows = [("%d+" % n_prods, "capacités documentées"),
                (str(n_ind), "secteurs couverts"),
                ("24/7", "canal incidents"),
                ("EN · FR", "bilingue — parité 1:1")]
    cells = "".join('<div class="stat"><span class="stat-n">%s</span><span class="stat-l">%s</span></div>' % (n, esc(l)) for n, l in rows)
    return '<section class="stats"><div class="container stats-in">%s</div></section>' % cells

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
        cells.append('<a class="card card-link" href="%s"><span class="card-ico">%s</span><h3>%s</h3><p>%s</p></a>'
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
    ui = C.UI[loc]["cta_band"]
    return ('<section class="cta-band"><div class="container"><div class="cta-in">'
            '<div><h2>%s</h2><p>%s</p></div><div class="cta-actions">'
            '<a class="btn btn-light" href="%s">%s</a>'
            '<a class="btn btn-outline" href="%s">%s</a>'
            '</div></div></div></section>') % (
            esc(ui["title"]), esc(ui["text"]),
            u(loc, "/get-started"), esc(ui["demo"]),
            u(loc, "/contact"), esc(ui["contact"]))

def _footer(loc):
    ui = C.UI[loc]; f_ = ui["footer"]
    prods_by_group = {}
    for p in PRODUCTS:
        prods_by_group.setdefault(p["group"], []).append(p)
    col_products = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/products/" + g), esc(GROUPS[g][0 if loc == "en" else 1])) for g in GROUPS)
    col_products += '<li><a href="%s">%s</a></li>' % (u(loc, "/products"), esc(f_["all_products"]))
    col_solutions = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/solutions/" + s["slug"]), esc(s[loc]["title"])) for s in SOLUTIONS[:6])
    col_solutions += '<li><a href="%s">%s</a></li>' % (u(loc, "/solutions"), esc(f_["all_solutions"]))
    col_industries = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/industries/" + i["slug"]), esc(i[loc]["title"])) for i in INDUSTRIES[:6])
    col_industries += '<li><a href="%s">%s</a></li>' % (u(loc, "/industries"), esc(f_["all_industries"]))
    col_services = "".join('<li><a href="%s">%s</a></li>' % (u(loc, "/services/" + s["slug"]), esc(s[loc]["title"])) for s in SERVICES[:6])
    col_services += '<li><a href="%s">%s</a></li>' % (u(loc, "/services"), esc(f_["all_services"]))
    col_company = ('<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>'
                   '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>'
                   '<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>') % (
                   u(loc, "/about"), esc(f_["about"]), u(loc, "/careers"), esc(f_["careers"]),
                   u(loc, "/newsroom"), esc(f_["newsroom"]), u(loc, "/contact"), esc(f_["contact"]),
                   u(loc, "/get-started"), esc(f_["get_started"]), u(loc, "/partners"), esc(f_["partners"]),
                   u(loc, "/privacy"), esc(f_["privacy"]), u(loc, "/terms"), esc(f_["terms"]))
    col_resources = ('<li><a href="%s">%s</a></li><li><a href="%s">%s</a></li>') % (
                    u(loc, "/resources"), esc(ui["nav"]["resources"]),
                    u(loc, "/resources/glossary"), esc(f_["glossary"]))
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
