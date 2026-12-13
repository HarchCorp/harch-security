# -*- coding: utf-8 -*-
"""Harch Security — Chantier 111-B : les pages structurelles A→Z.

Appelé depuis build_v4.py APRÈS build_pqc.build() : écrit les 10 pages
structurelles (/trust, /docs, /status, /events, /faq, /changelog, /press,
/demo, /leadership, /sitemap-page) pour les deux locales, puis remonte les
entrées sitemap au module appelant. Le contenu textuel vit dans
site_data_a2z.py ; l'index A→Z est calculé au build depuis les MÊMES modules
de données (site_data_*) qui génèrent les pages — il ne peut donc pas
diverger du site construit.

Réutilise le système de design existant (hero/section/cards/faq/link_cards)
sans toucher à template.py, main.js, main.css ou build_site.py.
"""
import os
import json

import template as T
from template import esc, u, hero, section, faq, cards, link_cards, list_block
import build_site
import site_data_a2z as DATA

import site_data_products1 as P1
import site_data_products2 as P2
import site_data_solutions as SOL
import site_data_services as SRV
import site_data_glossary as GL
import site_data_misc as M
import site_data_sections as SEC
import site_data_core as C
from build_pqc import PQC_TITLES, PQC_SLUGS, pqc_path

OUT = build_site.OUT
W = build_site.W
BRAND_TAIL = build_site.BRAND_TAIL
cut = build_site.cut

# key → route ; l'ordre est aussi l'ordre d'écriture et du sitemap.
ROUTES = [
    ("trust", "/trust"),
    ("media-credits", "/media-credits"),
    ("docs", "/docs"),
    ("status", "/status"),
    ("events", "/events"),
    ("faq", "/faq"),
    ("changelog", "/changelog"),
    ("press", "/press"),
    ("demo", "/demo"),
    ("leadership", "/leadership"),
    ("sitemap", "/sitemap-page"),
]

# Titres réels des pages v4 (lus sur les pages construites) — EN/FR.
V4_TITLES = {
    "/platform": ("Harch Transformation System", "Harch Transformation System"),
    "/products/post-quantum-scanner": ("Post-Quantum Scanner", "Scanner post-quantique"),
    "/pqc-scan": ("Post-Quantum TLS Scan", "Scan TLS post-quantique"),
    "/crypto-intelligence": ("Cryptographic Intelligence", "Intelligence cryptographique"),
    "/proof": ("Proof dossier", "Dossier de preuve"),
    "/pqc-assessment": ("Post-Quantum Exposure Assessment", "Évaluation d'exposition post-quantique"),
    "/pricing": ("Plans & pricing", "Offres et tarification"),
    "/support": ("Support", "Assistance"),
    "/compliance": ("Compliance & regulations", "Conformité et réglementations"),
    "/method": ("Method — how engagements run", "Méthode — comment se déroulent les engagements"),
    "/get-started": ("Get started", "Démarrer"),
    "/design-system": ("Design system — style guide", "Système de design — style guide"),
}

# Nombre total de pages HTML du site — comptées AVANT l'écriture des pages
# a2z (les 10 pages × 2 locales s'ajoutent par calcul, comme la racine
# index.html + 404.html). Renseigné par build().
TOTAL_PAGES = None
# Compte de pages HTML par segment de route (products, solutions, …),
# mesuré sur OUT/en au même moment — pour la table de réconciliation de
# l'index A→Z. Renseigné par build().
BUCKETS = {}

PRODUCTS = P1.PRODUCTS + P2.PRODUCTS2
GROUPS = P1.GROUPS
GLOSSARY = GL.GLOSSARY
POSTS = SEC.POSTS


# ---------------------------------------------------------------------------
# Aides de rendu
# ---------------------------------------------------------------------------
def _href(loc, h):
    """Résout un href : u() pour les routes internes, brut pour le reste."""
    if h.startswith(("http://", "https://", "mailto:", "#", "/assets")):
        return h
    return u(loc, h)


def _prose(paras):
    return '<div class="prose">%s</div>' % "".join(
        "<p>%s</p>" % esc(p) for p in paras)


def _cmd(label, code):
    lab = '<p class="pqc-cmd-k">%s</p>' % esc(label) if label else ""
    return ('<div class="pqc-cmd">%s'
            '<pre><code>%s</code></pre></div>') % (lab, esc(code))


def _table(headers, rows):
    th = "".join("<th>%s</th>" % esc(h) for h in headers)
    trs = "".join(
        "<tr>%s</tr>" % "".join("<td>%s</td>" % esc(str(c)) for c in r)
        for r in rows)
    return ('<div class="v26-table-wrap"><table class="v26-table">'
            "<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>"
            % (th, trs))


def _facts(loc, rows):
    cells = []
    for n, suffix, label in rows:
        if n is None:
            n = TOTAL_PAGES
        cells.append(
            '<span class="v26-facts__cell">'
            '<span class="v26-facts__n" data-count="%s" data-suffix="%s">%s</span>'
            '<span class="v26-facts__l">%s</span></span>'
            % (n, esc(suffix), esc(str(n)), esc(label)))
    return '<div class="v26-facts">%s</div>' % "".join(cells)


def _blocks(loc, blocks):
    out = []
    for b in blocks:
        kind, val = b[0], b[1]
        if kind == "p":
            out.append(_prose(val))
        elif kind == "list":
            out.append(list_block(val))
        elif kind == "cards":
            out.append(cards(val))
        elif kind == "links":
            out.append(link_cards([(_href(loc, h), t, d) for h, t, d in val]))
        elif kind == "table":
            headers, rows = val
            out.append(_table(headers, rows))
        elif kind == "cmd":
            out.append(_cmd(val[0], val[1]))
        elif kind == "faq":
            out.append(faq(val))
        elif kind == "facts":
            out.append(_facts(loc, val))
    return "".join(out)


def _faq_jsonld(faqs):
    if not faqs:
        return None
    return build_site._ld_jsonld([{
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}}
                       for q, a in faqs]}])


# ---------------------------------------------------------------------------
# Les 9 pages conduites par les données (site_data_a2z)
# ---------------------------------------------------------------------------
def render_a2z_page(loc, key, route):
    d = DATA.A2Z_PAGES[key][loc]
    (l1, h1), (l2, h2) = d["cta1"], d["cta2"]
    # CHANTIER 115 — ligne de preuve data-driven : la clé optionnelle
    # "proof" monte la ligne de confiance directement sous le hero (les
    # pages de conversion du parcours d'argent la portent toutes ; les
    # pages de lecture n'en ont pas besoin et ne changent pas).
    _proof = d.get("proof")
    body = hero(loc, d["eyebrow"], d["title"], d["claim"],
                _href(loc, h1), l1, _href(loc, h2), l2, proof=_proof)
    faqs = []
    for i, s in enumerate(d["sections"]):
        body += section(s["t"], _blocks(loc, s["blocks"]),
                        cls="alt" if i % 2 == 1 else "",
                        sub=s["sub"], idattr=s["id"])
        for b in s["blocks"]:
            if b[0] == "faq":
                faqs.extend(b[1])
    trail = [(lab, href) for lab, href in d["trail"]] + [(d["title"], None)]
    ld = _faq_jsonld(faqs)
    return build_site.page(loc, route, d["title"] + BRAND_TAIL[loc],
                           d["meta"], body, trail, ld=ld)


# ---------------------------------------------------------------------------
# CHANTIER 112 — /media-credits : la page d'attribution des médias réels
# ---------------------------------------------------------------------------
def render_media_credits(loc):
    """Attribution complète des photographies et vidéos sous licence libre
    (CC BY / CC0 / domaine public) intégrées au Chantier 112. Sources,
    auteurs et licences — lien vers la page de description de chaque
    fichier, exigence de la licence CC BY."""
    try:
        credits = json.load(open(os.path.join(build_site.BASE, "data", "media_credits.json"), encoding="utf-8"))
    except Exception:
        credits = {"images": [], "videos": []}
    if loc == "fr":
        eyebrow = "Crédits des médias"
        title = "Crédits des médias"
        claim = ("L'attribution complète des photographies et vidéos utilisées "
                 "sur ce site : source, auteur et licence de chaque média, "
                 "conformément aux exigences des licences Creative Commons.")
        t_int = "Vidéos et boucles"
        t_img = "Photographies"
        h_file = "Média"
        h_title = "Fichier d'origine"
        h_artist = "Auteur"
        h_lic = "Licence"
        h_src = "Source"
        note = ("Chaque photographie est hébergée localement (aucune liaison "
                "chaude externe) ; les fichiers d'origine restent disponibles "
                "aux adresses ci-dessus. Les variantes servant ce site "
                "(recadrage, redimensionnement, conversion WebP) sont des "
                "dérivés déclarés des fichiers d'origine.")
        cta1 = ("Voir le centre de confiance", "/trust")
        cta2 = ("Accueil", "/")
    else:
        eyebrow = "Media credits"
        title = "Media credits"
        claim = ("Full attribution for the photography and video used on this "
                 "site: each medium's source, author and licence, as required "
                 "by the Creative Commons licence terms.")
        t_int = "Video loops"
        t_img = "Photographs"
        h_file = "Medium"
        h_title = "Source file"
        h_artist = "Author"
        h_lic = "Licence"
        h_src = "Origin"
        note = ("Every photograph is hosted locally (no external hotlinking); "
                "the origin files remain available at the addresses above. "
                "The variants this site serves (crop, resize, WebP "
                "conversion) are declared derivatives of the origin files.")
        cta1 = ("See the trust center", "/trust")
        cta2 = ("Home", "/")

    def _row(kind, c):
        return ('<tr><td class="mc-file"><code>%s</code></td>'
                '<td>%s</td><td>%s</td><td>%s</td>'
                '<td><a href="%s" rel="noopener nofollow">↗</a></td></tr>') % (
            esc(c["file"]), esc(c.get("title") or "—"), esc(c.get("artist") or "—"),
            esc(c.get("license") or "—"), esc(c.get("source") or "#"))

    head = ('<thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead>'
            % (esc(h_file), esc(h_title), esc(h_artist), esc(h_lic), esc(h_src)))
    vrows = "".join(_row("v", c) for c in credits.get("videos", []))
    irows = "".join(_row("i", c) for c in credits.get("images", []))
    body = hero(loc, eyebrow, title, claim,
                u(loc, cta1[1]), cta1[0], u(loc, cta2[1]), cta2[0])
    body += ('<section class="section" id="videos"><div class="container">'
             '<h2>%s</h2>'
             '<div class="table-wrap"><table class="mc-table">%s<tbody>%s</tbody></table></div>'
             '</div></section>') % (esc(t_int), head, vrows)
    body += ('<section class="section alt" id="photos"><div class="container">'
             '<h2>%s</h2>'
             '<div class="table-wrap"><table class="mc-table">%s<tbody>%s</tbody></table></div>'
             '</div></section>') % (esc(t_img), head, irows)
    body += ('<section class="section prose-sec"><div class="container">'
             '<div class="prose"><p>%s</p></div></div></section>' % esc(note))
    meta = ("Media credits: photography and video attribution, licences and sources — Harch Security"
            if loc == "en" else
            "Crédits des médias : attribution des photographies et vidéos, licences et sources — Harch Security")
    trail = [("Trust", "/trust"), (title, None)]
    return build_site.page(loc, "/media-credits", title + BRAND_TAIL[loc], meta, body, trail)


# ---------------------------------------------------------------------------
# L'index A→Z — calculé depuis les modules qui construisent le site
# ---------------------------------------------------------------------------
def _col(loc, title, links):
    lis = "".join('<li><a href="%s">%s</a></li>' % (_href(loc, h), esc(t))
                  for t, h in links)
    return ('<div class="footer-col"><p class="footer-h">%s</p>'
            "<ul>%s</ul></div>" % (esc(title), lis))


def _cols(loc, cols):
    return ('<div class="footer-cols footer-cols--map">%s</div>'
            % "".join(_col(loc, t, l) for t, l in cols))


def _product_links(loc):
    links = [(p[loc]["title"], "/products/" + p["slug"]) for p in PRODUCTS]
    scanner = V4_TITLES["/products/post-quantum-scanner"][0 if loc == "en" else 1]
    links.append((scanner, "/products/post-quantum-scanner"))
    return sorted(links, key=lambda x: x[0].casefold())


def render_sitemap_page(loc):
    d = DATA.A2Z_PAGES["sitemap"][loc]
    L = d["labels"]
    ui = C.UI[loc]
    (l1, h1), (l2, h2) = d["cta1"], d["cta2"]
    body = hero(loc, d["eyebrow"], d["title"], d["claim"],
                _href(loc, h1), l1, _href(loc, h2), l2)

    # — le compte, réconcilié au build : compteurs + table par section
    n_products = len(PRODUCTS) + len(GROUPS) + 1
    facts = _facts(loc, [
        (TOTAL_PAGES, "", L["pages"]),
        (2, "", L["langs"]),
        (n_products, "", L["products_n"]),
        (len(GLOSSARY), "", L["gloss_n"]),
        (1 + len(PQC_SLUGS), "", L["pqc_n"]),
        (len(POSTS), "", L["notes_n"])])
    if loc == "fr":
        tbl_h = ("Section du site", "pages EN+FR")
        bucket_l = {"products": "Produits", "solutions": "Solutions",
                   "industries": "Secteurs", "services": "Services",
                   "resources": "Ressources (glossaire)", "partners": "Partenaires",
                   "pqc": "Centre de connaissances PQC", "blog": "Blog",
                   "top": "Pages racine (structurelles incluses)"}
        root_l = "Racine — redirection de langue + 404"
        total_l = "Total"
    else:
        tbl_h = ("Section of the site", "pages EN+FR")
        bucket_l = {"products": "Products", "solutions": "Solutions",
                   "industries": "Industries", "services": "Services",
                   "resources": "Resources (glossary)", "partners": "Partners",
                   "pqc": "PQC knowledge center", "blog": "Blog",
                   "top": "Top-level pages (structural included)"}
        root_l = "Root — language redirect + 404"
        total_l = "Total"
    rows = []
    for seg in ("products", "solutions", "industries", "services",
                "resources", "partners", "pqc", "blog", "top"):
        n = BUCKETS.get(seg, 0) + (len(ROUTES) if seg == "top" else 0)
        rows.append((bucket_l[seg], 2 * n))
    rows.append((root_l, 2))
    rows.append((total_l, TOTAL_PAGES))
    body += section(L["count_t"], facts + _table(tbl_h, rows),
                    idattr="count", sub=L["count_s"])

    # — produits : hub + 7 groupes, puis les pages produit A→Z en 2 colonnes
    group_links = [(L["hub_products"], "/products")] + [
        (GROUPS[g][0 if loc == "en" else 1], "/products/" + g) for g in GROUPS]
    prods = _product_links(loc)
    half = (len(prods) + 1) // 2
    body += section(L["catalog_t"],
                    _cols(loc, [(L["col_groups"], group_links),
                                (L["col_products"], prods[:half]),
                                (L["col_products"], prods[half:])]),
                    cls="alt", idattr="catalog", sub=L["catalog_s"])

    # — solutions, secteurs, services
    sol_links = [(L["hub_solutions"], "/solutions")] + [
        (s[loc]["title"], "/solutions/" + s["slug"]) for s in SOL.SOLUTIONS]
    ind_links = [(L["hub_industries"], "/industries")] + [
        (i[loc]["title"], "/industries/" + i["slug"]) for i in SOL.INDUSTRIES]
    srv_links = [(L["hub_services"], "/services")] + [
        (s[loc]["title"], "/services/" + s["slug"]) for s in SRV.SERVICES]
    part_links = [(L["hub_partners"], "/partners")] + [
        (p[loc]["title"], "/partners/" + p["slug"]) for p in M.PARTNERS]
    body += section(L["solutions_t"],
                    _cols(loc, [(L["col_solutions"], sol_links),
                                (L["col_industries"], ind_links),
                                (L["col_services"], srv_links)]),
                    idattr="solutions", sub=L["solutions_s"])

    # — savoir : glossaire (3 colonnes), puis PQC + blog + ressources
    terms = sorted([(g[loc]["term"], "/resources/glossary/" + g["slug"])
                    for g in GLOSSARY], key=lambda x: x[0].casefold())
    t1, rest = terms[:17], terms[17:]
    t2, t3 = rest[:17], rest[17:]
    gloss_hub = (ui["footer"]["glossary"], "/resources/glossary")
    pqc_links = [(L["hub_pqc"], "/pqc")] + [
        (PQC_TITLES[s][loc], pqc_path(s)) for s in PQC_SLUGS]
    blog_links = [(L["hub_blog"], "/blog")] + [
        (p[loc]["title"], "/blog/" + p["slug"]) for p in POSTS]
    res_links = [(ui["nav"]["resources"], "/resources"), gloss_hub,
                 (ui["topbar"]["get_started"], "/get-started")]
    body += section(L["knowledge_t"],
                    _cols(loc, [(L["col_glossary"], t1), (L["col_glossary"], t2),
                                (L["col_glossary"], t3)])
                    + _cols(loc, [(L["col_pqc"], pqc_links),
                                  (L["col_notes"], blog_links),
                                  (L["col_start"], res_links)]),
                    cls="alt", idattr="knowledge", sub=L["knowledge_s"])

    # — plateforme et offres
    def _v4(path):
        return V4_TITLES[path][0 if loc == "en" else 1]
    plat_links = [(_v4("/platform"), "/platform"),
                  (_v4("/products/post-quantum-scanner"), "/products/post-quantum-scanner"),
                  (_v4("/pqc-scan"), "/pqc-scan"),
                  (_v4("/crypto-intelligence"), "/crypto-intelligence"),
                  (_v4("/proof"), "/proof")]
    fee_links = [(_v4("/pqc-assessment"), "/pqc-assessment"),
                 (_v4("/pricing"), "/pricing"),
                 (_v4("/support"), "/support"),
                 (_v4("/compliance"), "/compliance")]
    start_links = [(_v4("/get-started"), "/get-started"),
                   (_v4("/method"), "/method"),
                   (_v4("/design-system"), "/design-system")]
    body += section(L["platform_t"],
                    _cols(loc, [(L["col_platform"], plat_links),
                                (L["col_fees"], fee_links),
                                (L["col_start"], start_links)]),
                    idattr="platform", sub=L["platform_s"])

    # — entreprise, légal, partenaires
    comp_links = [(L["home"], "/")] + [
        (M.COMPANY[k][loc]["title"], "/" + k)
        for k in ("about", "careers", "newsroom", "contact")]
    comp_links.append((DATA.A2Z_PAGES["leadership"][loc]["title"], "/leadership"))
    legal_links = [(M.LEGAL[k][loc]["title"], "/" + k)
                   for k in ("privacy", "terms", "responsible-disclosure")]
    body += section(L["company_t"],
                    _cols(loc, [(L["col_company"], comp_links),
                                (L["col_legal"], legal_links),
                                (L["col_partners"], part_links)]),
                    cls="alt", idattr="company", sub=L["company_s"])

    # — les pages structurelles (celles-ci incluses) — chantier 112 :
    # media-credits n'a pas d'entrée dans A2Z_PAGES (rendu dédié) ; son
    # titre est fourni ici même.
    _mc_title = "Media credits" if loc == "en" else "Crédits des médias"
    struct_links = [(_mc_title if k == "media-credits"
                     else DATA.A2Z_PAGES[k][loc]["title"], route)
                    for k, route in ROUTES[:10]]
    struct_links.append((d["title"], "/sitemap-page"))
    body += section(L["col_structure"],
                    _cols(loc, [(L["col_structure"], struct_links)]),
                    cls="alt", idattr="structure")
    trail = [(lab, href) for lab, href in d["trail"]] + [(d["title"], None)]
    return build_site.page(loc, "/sitemap-page",
                           d["title"] + BRAND_TAIL[loc], d["meta"],
                           body, trail)


def build():
    """Écrit les 10 pages × 2 locales ; retourne les entrées (chemin, prio)."""
    global TOTAL_PAGES, BUCKETS
    # total HTML réellement présent AVANT les pages a2z : pages EN au build
    # de base (167), + les 10 pages a2z par locale, + racine + 404.
    BUCKETS = {}
    _en = os.path.join(OUT, "en")
    for _root, _dirs, files in os.walk(_en):
        for _f in files:
            if not _f.endswith(".html"):
                continue
            _rel = os.path.relpath(_root, _en)
            _seg = "top" if _rel == "." else _rel.split(os.sep)[0]
            BUCKETS[_seg] = BUCKETS.get(_seg, 0) + 1
    n_en = sum(BUCKETS.values())
    TOTAL_PAGES = 2 * (n_en + len(ROUTES)) + 2

    entries = []
    for loc in ("en", "fr"):
        for key, route in ROUTES:
            if key == "sitemap":
                W("%s/sitemap-page.html" % loc, render_sitemap_page(loc))
            elif key == "media-credits":
                W("%s%s.html" % (loc, route), render_media_credits(loc))
            else:
                W("%s%s.html" % (loc, route), render_a2z_page(loc, key, route))
            entries.append((route, DATA.A2Z_PAGES[key]["prio"] if key in DATA.A2Z_PAGES else "0.3"))
    return entries
