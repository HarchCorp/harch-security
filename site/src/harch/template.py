# -*- coding: utf-8 -*-
"""Harch Security — HTML layout templates and shared components.

v8 design system "Sentinel": ownable emerald-ivory identity, engineered
monospace accents, warm ivory surfaces, deep-green anchor bands — plus an
interaction layer (SOC pulse, site search, reveal, counters).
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
# Brand mark — v9 "Meridian" Slab Cloud: flat-bottom cloud with a squared
# right edge; a bold H floats in negative space, clear of every edge.
CLOUD_PATH = ("M4 26 L4 20.6 C4 16.9 6.8 13.9 10.5 13.4 "
              "C11.3 9.1 15 5.8 19.3 5.8 C23.5 5.8 27 9.2 27 13.4 L27 26 Z "
              "M11.8 12.8 L14.2 12.8 L14.2 17.2 L19.4 17.2 L19.4 12.8 "
              "L21.8 12.8 L21.8 23.6 L19.4 23.6 L19.4 19.5 L14.2 19.5 "
              "L14.2 23.6 L11.8 23.6 Z")

def _cloud_svg(cls, dark=False):
    """Slab cloud + negative-space H. Light: petrol gradient. Dark: ivory mass."""
    i = next(_logo_seq)
    if dark:
        return ('<svg class="%s" viewBox="0 0 32 32" fill="none" aria-hidden="true">'
                '<path fill="#F7F6F2" fill-rule="evenodd" d="%s"/></svg>') % (cls, CLOUD_PATH)
    return ('<svg class="%s" viewBox="0 0 32 32" fill="none" aria-hidden="true">'
            '<defs><linearGradient id="hxg%d" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#1E6D68"/><stop offset="1" stop-color="#123F47"/>'
            '</linearGradient></defs>'
            '<path fill="url(#hxg%d)" fill-rule="evenodd" d="%s"/></svg>') % (
        cls, i, i, CLOUD_PATH)

import itertools
_logo_seq = itertools.count(1)

def logo_svg(cls="logo-mark"):
    """Cloud + H monogram on the Harch petrol (v9 identity)."""
    return _cloud_svg(cls)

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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500;600&display=swap">
<meta name="theme-color" content="#101B24">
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
    # Height-balanced columns: cloud+AI / operations+identities / network+access+endpoints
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
            '<span class="mega-feat-l">%s →</span></a>'
            '<a class="mega-feat-cta" href="%s">%s</a></div>') % (
        u(loc, "/blog/zero-trust-five-phases"), esc(feat_b), esc(feat_t),
        esc(feat_d), esc(feat_l), u(loc, "/get-started"), esc(ui["buttons"]["demo"]))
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

def _header(loc, path=""):
    ui = C.UI[loc]
    if loc == "fr":
        s_lab = "Rechercher (Ctrl+K)"
    else:
        s_lab = "Search (Ctrl+K)"
    contact_html = ('<span class="cta-link cta-current" aria-current="page">%s</span>' % esc(ui["buttons"]["contact"]) if path == "/contact" else
                    '<a class="cta-link" href="%s">%s</a>' % (u(loc, "/contact"), esc(ui["buttons"]["contact"])))
    return f"""<header class="header">
  <div class="container header-in">
    <a class="brand" href="{u(loc)}" aria-label="Harch Security">
      {logo_svg()}
      <span class="brand-txt"><strong>HARCH</strong><span class="brand-sub">SECURITY</span></span>
    </a>
    <button class="nav-toggle" data-nav-toggle aria-expanded="false" aria-controls="mainnav" aria-label="Menu"><span></span><span></span><span></span></button>
    <div class="nav-wrap" id="mainnav">{_nav(loc)}<div class="drawer-cta"><a class="btn btn-primary" href="{u(loc, '/get-started')}">{esc(ui['buttons']['demo'])}</a><a class="btn btn-outline" href="{u(loc, '/contact')}">{esc(ui['buttons']['contact'])}</a></div></div>
    <button class="search-btn" data-search-open aria-label="{esc(s_lab)}" title="{esc(s_lab)}">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.8-3.8"/></svg>
    </button>
    <div class="header-cta">
      {contact_html}
      <a class="btn btn-primary" href="{u(loc, '/get-started')}">{esc(ui['buttons']['demo'])}</a>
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
         secondary_href=None, secondary_label=None, promo=None, proof=None):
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
    if proof:
        out.append('<ul class="hero-proof">%s</ul>' % "".join(
            '<li>%s</li>' % esc(x) for x in proof))
    if promo:
        out.append('<div class="promo-grid">%s</div>' % promo)
    out.append('</div>')
    out.append(_hero_visual(loc))
    out.append('</div></div></section>')
    return "".join(out)

def _hero_visual(loc):
    """Hero side: structured coverage panel — the seven domains, with honest
    per-domain counts computed from the data modules (no invented figures)."""
    n_prods = len(PRODUCTS); n_groups = len(GROUPS)
    counts = {}
    for p in PRODUCTS:
        counts[p["group"]] = counts.get(p["group"], 0) + 1
    if loc == "fr":
        title = "Couverture de la plateforme"
        sub = "%d domaines · %d capacités" % (n_groups, n_prods)
        aria = "Couverture de la plateforme Harch"
        foot = [("bolt", "24/7", "réponse aux incidents"),
                ("users", "EN · FR", "bilingue")]
    else:
        title = "Platform coverage"
        sub = "%d domains · %d capabilities" % (n_groups, n_prods)
        aria = "Harch platform coverage"
        foot = [("bolt", "24/7", "incident response"),
                ("users", "EN · FR", "bilingual")]
    rows = "".join(
        '<a class="cov-row" href="%s">%s<span class="cov-row-name">%s</span>'
        '<span class="cov-row-n" data-count="%d" data-suffix="">%d</span>'
        '<span class="cov-bar" aria-hidden="true"><i style="width:%d%%"></i></span></a>'
        % (u(loc, "/products/" + gslug), icon(GROUP_ICON[gslug], "ico ico-sm cov-row-ico"),
           esc(GROUPS[gslug][loc == "fr"]), counts.get(gslug, 0), counts.get(gslug, 0),
           round(counts.get(gslug, 0) / float(max(counts.values())) * 100))
        for gslug in GROUPS)
    foot_html = "".join(
        '<div class="cov-foot-item">%s<span class="cov-foot-txt"><strong>%s</strong><em>%s</em></span></div>'
        % (icon(k, "ico ico-sm cov-foot-ico"), esc(n), esc(l)) for k, n, l in foot)
    return (
        '<aside class="hero-visual" aria-label="%s">'
        '<div class="cov-panel">'
        '<a class="cov-head" href="%s">%s'
        '<span class="cov-head-txt"><strong>%s</strong><span>%s</span></span>'
        '<span class="cov-arrow" aria-hidden="true">→</span></a>'
        '<div class="cov-body">%s</div>'
        '<div class="cov-foot">%s</div>'
        '</div></aside>') % (
        esc(aria), u(loc, "/products"), icon("cloud", "ico cov-ico"),
        esc(title), esc(sub), rows, foot_html)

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
    """Deterministic stats row — counts computed from the data modules (no invention).
    Numeric stats carry data-count/data-suffix for the count-up animation."""
    n_prods = len(PRODUCTS); n_ind = len(INDUSTRIES); n_groups = len(GROUPS)
    if loc == "en":
        rows = [(n_prods, "+", "%d+" % n_prods, "documented capabilities"),
                (n_ind, "", str(n_ind), "industries served"),
                (24, "/7", "24/7", "incident response"),
                (None, "", "EN · FR", "bilingual — 1:1 parity")]
    else:
        rows = [(n_prods, "+", "%d+" % n_prods, "capacités documentées"),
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
    return '<section class="stats%s"><div class="container stats-in">%s</div></section>' % ((" " + cls) if cls else "", cells)

def section(title, inner, cls="", sub=None, idattr=None):
    sid = ' id="%s"' % idattr if idattr else ""
    sub_html = '<p class="lede">%s</p>' % esc(sub) if sub else ""
    h = '<h2>%s</h2>' % esc(title) if title else ""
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
    det = "".join('<details class="faq-item"><summary><span class="faq-q">%s</span>'
                  '<span class="faq-x" aria-hidden="true"></span></summary>'
                  '<div class="faq-a">%s</div></details>'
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
    return ('<section class="cta-band"><svg class="cta-mark" viewBox="0 0 32 32" aria-hidden="true">'
            '<path fill="none" stroke="#F7F6F2" stroke-width=".55" fill-rule="evenodd" d="%s"/></svg>'
            '<div class="container cta-in">'
            '<h2>%s</h2><p class="cta-lede">%s</p><div class="cta-cards">%s</div></div></section>'
            % (CLOUD_PATH, esc(k), esc(t), cards))

def _site_chrome(loc):
    """Global widgets: scroll progress, back-to-top, search overlay."""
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
