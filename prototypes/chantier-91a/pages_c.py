# -*- coding: utf-8 -*-
"""pages_c.py — Chantier 91A · Prototype C « Knowledge Experience » (direction ATHENAEUM).

Pages EN/FR : index (/learn hub — onglets Understand/Build), standards
(page docs 3 volets sur le contenu réel), timeline (calendrier réel),
article (lecture instrumentée du vrai billet IR 8547), search (recherche
dédiée sur index construit au build), glossary (50 termes réels),
architecture (figures SVG numérotées). Contenu 100 % réel (proto_lib).
"""
import json

import proto_lib as L

esc = L.esc

PQC_TREE = L.PQC_SLUGS  # ordre de publication = ordre de l'arbre


def _mod_subs(loc):
    out = []
    for mid, en, fr, _a, _b in L.MODULES:
        out.append((mid, en if loc == "en" else fr, L.PROD + ("/en/platform/" if loc == "en" else "/fr/platform/")))
    return out


def _nav_links(loc):
    if loc == "en":
        return [("01", "Learn", "index.html", None),
                ("02", "Platform", L.PROD + "/en/platform/", _mod_subs(loc)),
                ("03", "Solutions", L.PROD + "/en/solutions/", None),
                ("04", "Industries", L.PROD + "/en/industries/", None),
                ("05", "Services", L.PROD + "/en/services/", None),
                ("06", "Company", L.PROD + "/en/about/", None)]
    return [("01", "Apprendre", "index.html", None),
            ("02", "Plateforme", L.PROD + "/fr/platform/", _mod_subs(loc)),
            ("03", "Solutions", L.PROD + "/fr/solutions/", None),
            ("04", "Secteurs", L.PROD + "/fr/industries/", None),
            ("05", "Services", L.PROD + "/fr/services/", None),
            ("06", "Entreprise", L.PROD + "/fr/about/", None)]


def _footer_cols(loc):
    if loc == "en":
        learn = [("Understand — PQC center", "index.html#understand", False),
                 ("Build — modules & specs", "index.html#build", False),
                 ("Standards", "standards/", False),
                 ("Timeline", "timeline/", False),
                 ("Glossary (50 terms)", "glossary/", False),
                 ("Search", "search/", False)]
        plat = [("Platform overview", L.PROD + "/en/platform/", True),
                ("M5 — the free scanner", L.PROD + "/en/pqc-scan/", True),
                ("Proof registry", L.PROD + "/en/proof/", True)]
        sol = [(s["en"]["title"], L.PROD + "/en/solutions/" + s["slug"] + "/", True) for s in L.SOLUTIONS[:4]]
        ind = [(i["en"]["title"], L.PROD + "/en/industries/" + i["slug"] + "/", True) for i in L.INDUSTRIES[:4]]
        srv = [(s["en"]["title"], L.PROD + "/en/services/" + s["slug"] + "/", True) for s in L.SERVICES[:4]]
        company = [("About", L.PROD + "/en/about/", True), ("Pricing", L.PROD + "/en/pricing/", True),
                   ("Contact", L.PROD + "/en/contact/", True), ("Advisories", L.PROD + "/en/advisories/", True)]
        ks = "Learn", "Platform", "Solutions", "Industries", "Services", "Company"
    else:
        learn = [("Comprendre — centre PQC", "index.html#understand", False),
                 ("Construire — modules et spécifications", "index.html#build", False),
                 ("Normes", "standards/", False),
                 ("Calendrier", "timeline/", False),
                 ("Glossaire (50 termes)", "glossary/", False),
                 ("Recherche", "search/", False)]
        plat = [("Vue de la plateforme", L.PROD + "/fr/platform/", True),
                ("M5 — le scanneur libre", L.PROD + "/fr/pqc-scan/", True),
                ("Registre de preuve", L.PROD + "/fr/proof/", True)]
        sol = [(s["fr"]["title"], L.PROD + "/fr/solutions/" + s["slug"] + "/", True) for s in L.SOLUTIONS[:4]]
        ind = [(i["fr"]["title"], L.PROD + "/fr/industries/" + i["slug"] + "/", True) for i in L.INDUSTRIES[:4]]
        srv = [(s["fr"]["title"], L.PROD + "/fr/services/" + s["slug"] + "/", True) for s in L.SERVICES[:4]]
        company = [("À propos", L.PROD + "/fr/about/", True), ("Tarifs", L.PROD + "/fr/pricing/", True),
                   ("Contact", L.PROD + "/fr/contact/", True), ("Advisories", L.PROD + "/fr/advisories/", True)]
        ks = "Apprendre", "Plateforme", "Solutions", "Secteurs", "Services", "Entreprise"
    return list(zip(ks, [learn, plat, sol, ind, srv, company]))


def _chrome(loc, path, title, desc, body_html, current):
    depth = 0 if path == "index" else 1
    home = "index.html" if depth == 0 else "../index.html"
    if depth == 0:
        other = "../%s/index.html" % ("fr" if loc == "en" else "en")
    else:
        other = "../../%s/%s/index.html" % ("fr" if loc == "en" else "en", path)
    head = L.header(loc, other, None, None, home)
    ov = L.overlay(loc, _nav_links(loc), L.proof_card(loc), current)
    adv = L.advisory(loc, L.PROD + ("/en/advisories/" if loc == "en" else "/fr/advisories/"))
    ftr = L.footer(loc, _footer_cols(loc), "Newsreader · Archivo · IBM Plex Mono")
    mb = L.mbar(loc, L.PROD + ("/en/contact/?topic=learn" if loc == "en" else "/fr/contact/?topic=learn"),
                "search/" if depth == 0 else "../search/")
    full = adv + head + ov + body_html + ftr + mb
    return L.page(loc, title, desc, full, depth, ["base.css", "athenaeum.css"])


# ---------------------------------------------------------------------------
# Sidebar arborescente (docs 3 volets) — l'arbre réel du centre PQC
# ---------------------------------------------------------------------------
def _tree(loc, here_slug=None):
    if loc == "en":
        k_lib = "Understand", "Reference", "Instruments"
        lbl_pages = "PQC knowledge center"
        lbl_gloss = "Glossary — 50 terms"
        lbl_posts = "Technical letters — 8"
        standards_lbl = "The standards, explained"
        timeline_lbl = "The calendar"
        arch_lbl = "The architecture, drawn"
        search_lbl = "Search the library"
    else:
        k_lib = "Comprendre", "Référence", "Instruments"
        lbl_pages = "Centre de connaissance PQC"
        lbl_gloss = "Glossaire — 50 termes"
        lbl_posts = "Lettres techniques — 8"
        standards_lbl = "Les normes, expliquées"
        timeline_lbl = "Le calendrier"
        arch_lbl = "L'architecture, dessinée"
        search_lbl = "Chercher dans la bibliothèque"

    def link(t, h, cur):
        return ('<li%s><a href="%s"%s>%s</a></li>' % (
            ' class="is-here"' if cur else "", esc(h),
            ' aria-current="page"' if cur else "", esc(t)))

    items = [link(standards_lbl, "standards/" if depth() else "../standards/", here_slug == "standards")]
    for s in PQC_TREE:
        if s == "standards":
            continue
        d = L.PQC_PAGES[s][loc]
        items.append(link(L.cut(d["title"], 46), (L.PROD + ("/en/pqc/%s/" % s if loc == "en" else "/fr/pqc/%s/" % s)),
                          here_slug == s))
    tree_pages = '<div class="tree__k">%s</div><ul>%s</ul>' % (esc(lbl_pages), "".join(items))
    refs = [link(timeline_lbl, "timeline/" if depth() else "../timeline/", here_slug == "timeline"),
            link(arch_lbl, "architecture/" if depth() else "../architecture/", here_slug == "architecture"),
            link(lbl_gloss, "glossary/" if depth() else "../glossary/", here_slug == "glossary"),
            link(lbl_posts, (L.PROD + ("/en/blog/" if loc == "en" else "/fr/blog/")), False)]
    tree_refs = '<div class="tree__k">%s</div><ul>%s</ul>' % (esc(k_lib[1]), "".join(refs))
    tools = [link(search_lbl, "search/" if depth() else "../search/", here_slug == "search")]
    tree_tools = '<div class="tree__k">%s</div><ul>%s</ul>' % (esc(k_lib[2]), "".join(tools))
    return tree_pages + tree_refs + tree_tools


def depth():
    return 1  # pages docs : 1 niveau sous <proto>/<loc>/


# ---------------------------------------------------------------------------
# index — le hub /learn
# ---------------------------------------------------------------------------
def _index(loc):
    hub = L.PQC_HUB[loc]
    if loc == "en":
        vol = "Vol. I · Knowledge"
        title = "The post-quantum <em>library</em>."
        stand = "The engineering reference for the cryptographic transition — every date, algorithm and deadline cited from a published source, every claim reachable from here."
        kbd = "⌘K — search the library"
        tab1, tab2 = "Understand", "Build"
        p1 = "Twelve chapters, one thread: what is standardized, what is deployed, what is scheduled — and what your organization should actually do about it."
        p2 = "The instruments, specified for those who build: the module docs, the CBOM spec, the integration surface."
        ch_t = "The chapters, in reading order"
        gl_t = "The glossary, 50 terms"
        art_t = "The technical letters"
        build_t = "The instruments, on record"
        closer_t = "One thread through it all."
        closer_p = "Twelve chapters from standards to sector practice — start anywhere, the thread holds."
    else:
        vol = "Vol. I · Connaissance"
        title = "La bibliothèque <em>post-quantique</em>."
        stand = "La référence d'ingénierie de la transition cryptographique — chaque date, algorithme et échéance cités d'une source publiée, chaque affirmation atteignable d'ici."
        kbd = "⌘K — chercher dans la bibliothèque"
        tab1, tab2 = "Comprendre", "Construire"
        p1 = "Douze chapitres, un seul fil : ce qui est normalisé, ce qui est déployé, ce qui est programmé — et ce que votre organisation doit réellement en faire."
        p2 = "Les instruments, spécifiés pour ceux qui construisent : les docs des modules, la spécification CBOM, la surface d'intégration."
        ch_t = "Les chapitres, en ordre de lecture"
        gl_t = "Le glossaire, 50 termes"
        art_t = "Les lettres techniques"
        build_t = "Les instruments, sur le registre"
        closer_t = "Un fil à travers tout."
        closer_p = "Douze chapitres des normes à la pratique sectorielle — commencez où vous voulez, le fil tient."

    chap = ('<section class="chap"><div class="container">'
            '<p class="chap__no"><span class="vol">%s</span></p>'
            '<h1 class="chap__title">%s</h1>'
            '<p class="chap__stand">%s</p>'
            '<div class="chap__foot"><span class="kbd">%s</span>'
            '<span>%s</span><span>%s</span><span>%s</span></div>'
            "</div></section>") % (
        esc(vol),
        title, esc(stand), esc(kbd),
        esc("12 chapters" if loc == "en" else "12 chapitres"),
        esc("50 terms" if loc == "en" else "50 termes"),
        esc("8 letters" if loc == "en" else "8 lettres"))

    def tab_panel(pid, active):
        return ('<div id="%s" role="tabpanel" class="tabpane"%s>' % (pid, "" if active else " hidden"))

    rows = []
    for i, s in enumerate(PQC_TREE):
        d = L.PQC_PAGES[s][loc]
        href = ("standards/" if s == "standards" else L.PROD + ("/en/pqc/%s/" % s if loc == "en" else "/fr/pqc/%s/" % s))
        ext = s != "standards"
        rows.append('<a class="idx__row" href="%s"%s>'
                    '<span class="idx__n">%s</span>'
                    '<span class="idx__t">%s</span>'
                    '<span class="idx__m">%s</span>'
                    '<span class="idx__a">%s</span></a>' % (
                        esc(href), ' data-external' if ext else "", esc(_roman(i + 1)),
                        esc(d["title"]), esc(L.cut(d["claim"], 118)),
                        "↗" if ext else "→"))
    chapters = ('<section class="shelf" id="understand"><div class="container">'
                '<div class="shelf__head"><span class="shelf__t"><span class="no">I</span>%s</span></div>'
                '<p style="font-size:15px;color:var(--ink-2);max-width:62ch;margin:-.8rem 0 1.6rem">%s</p>'
                '<div class="idx">%s</div></div></section>') % (
        esc(ch_t), esc(p1), "".join(rows))

    gl_rows = "".join('<a class="idx__row" href="glossary/#%s">'
                      '<span class="idx__n">%s</span><span class="idx__t">%s</span>'
                      '<span class="idx__m">%s</span><span class="idx__a">→</span></a>' % (
                          esc(g["slug"]), esc("%02d" % (i + 1)), esc(g[loc]["term"]),
                          esc("%s — %s" % (g[loc]["category"], L.cut(g[loc]["definition"], 72))))
                      for i, g in enumerate(L.GLOSSARY[:5]))
    gloss = ('<section class="shelf"><div class="container">'
             '<div class="shelf__head"><span class="shelf__t"><span class="no">II</span>%s</span>'
             '<a class="lnk" href="glossary/">%s</a></div>'
             '<div class="idx">%s</div></div></section>') % (
        esc(gl_t), esc("All 50 →" if loc == "en" else "Les 50 →"), gl_rows)

    art_rows = "".join('<a class="idx__row" href="article/">'
                       '<span class="idx__n">%s</span><span class="idx__t">%s</span>'
                       '<span class="idx__m">%s · %s</span><span class="idx__a">%s</span></a>' % (
                           esc("%02d" % (i + 1)), esc(L.cut(p[loc]["title"], 56)), esc(p["date"]),
                           esc(L.cut(p[loc]["claim"], 74)), "→" if p["slug"] == "nist-ir-8547-what-changes" else "↗")
                       for i, p in enumerate([x for x in L.POSTS if x["slug"] == "nist-ir-8547-what-changes"]))
    arts = ('<section class="shelf"><div class="container">'
            '<div class="shelf__head"><span class="shelf__t"><span class="no">III</span>%s</span></div>'
            '<div class="idx">%s</div></div></section>') % (esc(art_t), art_rows)

    build_rows = []
    for mid, en, fr, m_en, m_fr in L.MODULES:
        build_rows.append('<a class="idx__row" href="%s">'
                          '<span class="idx__n">%s</span><span class="idx__t">%s</span>'
                          '<span class="idx__m">%s</span><span class="idx__a">↗</span></a>' % (
                              esc(L.PROD + "/en/platform/"), esc(mid),
                              esc(en if loc == "en" else fr), esc(m_en if loc == "en" else m_fr)))
    build_sec = ('<section class="shelf" id="build"><div class="container">'
                 '<div class="shelf__head"><span class="shelf__t"><span class="no">IV</span>%s</span></div>'
                 '<p style="font-size:15px;color:var(--ink-2);max-width:62ch;margin:-.8rem 0 1.6rem">%s</p>'
                 '<div class="idx">%s</div></div></section>') % (
        esc(build_t), esc(p2), "".join(build_rows))

    tabs = ('<div class="tabs" data-tabs><div class="tabs__in">'
            '<button class="tabs__a" role="tab" aria-selected="true" data-panel="p-understand"><span class="n">01</span>%s</button>'
            '<button class="tabs__a" role="tab" aria-selected="false" data-panel="p-build" tabindex="-1"><span class="n">02</span>%s</button>'
            '</div></div>'
            '<div id="p-understand" role="tabpanel">%s%s%s</div>'
            '<div id="p-build" role="tabpanel" hidden>%s</div>') % (
        esc(tab1), esc(tab2), chapters, gloss, arts, build_sec)

    closer = ('<section class="sect" style="border-top:1px solid var(--line-strong);padding:3rem 0"><div class="container">'
              '<h2 style="font-family:var(--font-display);font-weight:400;font-size:34px;letter-spacing:-0.015em;margin:0">%s</h2>'
              '<p style="font-size:15.5px;color:var(--ink-2);max-width:56ch;margin:.8rem 0 1.6rem">%s</p>'
              '<a class="lnk" href="standards/">%s <span class="arr">→</span></a></div></section>') % (
        closer_t, esc(closer_p),
        esc("Open the first chapter →" if loc == "en" else "Ouvrir le premier chapitre →"))

    body = chap + tabs + closer
    return _chrome(loc, "index", "Learn — the post-quantum library | Harch Security", stand, body, "index.html")


_FILLERS = ("and", "the", "of", "to", "a", "in", "that", "which", "for", "with", "its", "is", "on", "as", "by", "an")


def _cut(text, n):
    """Coupe à la frontière de mot, jamais au milieu, jamais sur un mot-outil
    (défaut VLM 91A : « says, and… » — la coupe doit tomber propre)."""
    if len(text) <= n:
        return text
    cut = text[:n].rsplit(" ", 1)[0].rstrip(",;:.—")
    while True:
        w = cut.rsplit(" ", 1)[-1].lower().strip(".,;:—")
        if w in _FILLERS and " " in cut:
            cut = cut.rsplit(" ", 1)[0].rstrip(",;:.—")
        else:
            break
    return cut + "…" if cut else text[:n] + "…"


def _roman(n):
    vals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


# ---------------------------------------------------------------------------
# Gabarit docs 3 volets
# ---------------------------------------------------------------------------
def _docs_page(loc, slug, doc_k, doc_title, doc_claim, secs, sources, extra_body=""):
    """3 volets : sidebar (arbre réel) + corps + TOC droite + Copy spec."""
    d = L.PQC_PAGES[slug][loc]
    if loc == "en":
        toc_k = "Contents"
        copy_k = "Copy spec"
        copy_done = "Copied"
        refs_k = "Sources, cited"
        spec = _page_markdown(loc, doc_title, doc_claim, secs)
    else:
        toc_k = "Contenu"
        copy_k = "Copier la spécification"
        copy_done = "Copié"
        refs_k = "Sources, citées"
        spec = _page_markdown(loc, doc_title, doc_claim, secs)

    toc = "".join('<a href="#s%d">%s</a>' % (i + 1, esc(t)) for i, (t, _p, _p2) in enumerate(secs))
    body_secs = "".join(
        '<h2 id="s%d" data-toc-sec><span class="secno">%s</span>%s</h2>'
        '<p class="%s">%s</p><p>%s</p>' % (i + 1, esc(_roman(i + 1)), esc(t),
                                           "lead" if i == 0 else "", esc(p), esc(p2))
        for i, (t, p, p2) in enumerate(secs))

    refs = "".join('<li><span class="t">%s</span> — %s <a href="%s">%s</a></li>' % (
        esc(t), esc(dsc), esc(u), esc(u.replace("https://", "")[:42]))
        for t, dsc, u in sources)

    main = ('<div class="docs__main">'
            '<p class="doc__k">%s</p>'
            '<h1 class="doc__title">%s</h1><p class="doc__claim">%s</p>'
            '<div class="doc__body">%s%s</div>'
            '<button class="copyspec" type="button" data-copy-spec="pagespec" data-done-label="%s">%s</button>'
            '<div class="refs"><p class="refs__k">%s</p><ol>%s</ol></div>'
            '</div>') % (
        esc(doc_k), esc(doc_title), esc(doc_claim), body_secs, extra_body,
        esc(copy_done), esc(copy_k), esc(refs_k), refs)

    side = ('<aside class="docs__side docs-side"><div class="tree">%s</div></aside>') % _tree(loc, slug)
    tocpane = ('<aside class="docs__toc"><div class="toc"><p class="toc__k">%s</p>'
               '<ol data-toc>%s</ol></div></aside>') % (esc(toc_k), toc)
    spec_payload = ('<script type="text/plain" id="pagespec" class="u-hide">%s</script>' % esc(spec))
    return ('<main id="main"><div class="container"><div class="docs">%s%s%s</div></div></main>'
            % (side, main, tocpane)) + spec_payload


def _page_markdown(loc, title, claim, secs):
    md = "# %s\n\n%s\n\n" % (title, claim)
    for i, (t, p, p2) in enumerate(secs):
        md += "## %s. %s\n\n%s\n\n%s\n\n" % (_roman(i + 1), t, p, p2 or "")
    return md


# ---------------------------------------------------------------------------
# standards — la page docs sur le contenu réel
# ---------------------------------------------------------------------------
def _standards(loc):
    d = L.PQC_PAGES["standards"][loc]
    secs = [(d["s1_t"], d["s1_p"], d.get("s1_p2", "")), (d["s2_t"], d["s2_p"], d.get("s2_p2", "")),
            (d["s3_t"], d["s3_p"], d.get("s3_p2", "")), (d["s4_t"], d["s4_p"], d.get("s4_p2", ""))]
    doc_k = "Chapter I · Standards" if loc == "en" else "Chapitre I · Normes"
    body = _docs_page(loc, "standards", doc_k, d["title"], d["claim"], secs, d["sources"])
    return _chrome(loc, "standards", "%s | Harch Security" % d["title"], d["claim"][:150], body, "standards/")


# ---------------------------------------------------------------------------
# timeline — le calendrier réel, avec figure datée
# ---------------------------------------------------------------------------
def _timeline(loc):
    d = L.PQC_PAGES["timeline"][loc]
    secs = [(d["s1_t"], d["s1_p"], d.get("s1_p2", "")), (d["s2_t"], d["s2_p"], d.get("s2_p2", "")),
            (d["s3_t"], d["s3_p"], d.get("s3_p2", "")), (d["s4_t"], d["s4_p"], d.get("s4_p2", ""))]
    doc_k = "Reference · Timeline" if loc == "en" else "Référence · Calendrier"

    # figure : les dates réelles citées par les sources de la page
    if loc == "en":
        events = [("2024", "FIPS 203 · 204 · 205 final", "the three standards"), ("2026", "EO 14412 · Jun 22", "federal deadlines by asset class"),
                  ("2026", "NSA advisory · Dec 2", "the acceleration call"), ("2026", "NIST IR 8547 · Oct 27", "the transition report"),
                  ("2030", "Deprecation", "quantum-vulnerable public-key"), ("2035", "Disallowance", "at any key size")]
        cap = "Fig. 02 — the dates that are already fixed"
        cap2 = "read from the cited sources of this page"
    else:
        events = [("2024", "FIPS 203 · 204 · 205 définitifs", "les trois normes"), ("2026", "EO 14412 · 22 juin", "échéances fédérales par classe"),
                  ("2026", "avis NSA · 2 déc.", "l'appel à l'accélération"), ("2026", "NIST IR 8547 · 27 oct.", "le rapport de transition"),
                  ("2030", "Dépréciation", "clé publique vulnérable au quantique"), ("2035", "Interdiction", "à toute taille de clé")]
        cap = "Fig. 02 — les dates déjà fixées"
        cap2 = "lues des sources citées par cette page"

    W, H = 1120, 240
    parts = ['<line x1="40" y1="120" x2="1080" y2="120" stroke="rgba(240,234,216,.38)" stroke-width="1"/>']
    xs = [70, 250, 420, 590, 780, 950]
    for i, (year, label, sub) in enumerate(events):
        x = xs[i]
        gilt = year in ("2030", "2035")
        parts.append('<circle cx="%d" cy="120" r="4" fill="%s"/>' % (
            x, "#C4A25C" if gilt else "rgba(240,234,216,.45)"))
        up = 96 if i % 2 == 0 else 144
        ty = up - (34 if i % 2 == 0 else -34)
        parts.append('<text x="%d" y="%d" font-family="IBM Plex Mono" font-size="11" fill="#C4A25C">%s</text>' % (x - 8, 120 - 26 if i % 2 == 0 else 120 + 34, esc(year)))
        parts.append('<text x="%d" y="%d" font-family="Newsreader" font-size="13" fill="#F0EAD8">%s</text>' % (x - 8, 120 - 44 if i % 2 == 0 else 120 + 52, esc(label)))
        parts.append('<text x="%d" y="%d" font-family="IBM Plex Mono" font-size="9" fill="rgba(240,234,216,.5)">%s</text>' % (x - 8, 120 - 60 if i % 2 == 0 else 120 + 68, esc(sub[:30])))
    svg = ('<svg viewBox="0 0 %d %d" role="img" aria-label="timeline" style="width:100%%;height:auto;display:block">%s</svg>') % (W, H, "".join(parts))
    fig = ('<figure class="fig"><div class="fig__bd">%s</div>'
           '<figcaption class="fig__cap"><b>%s</b><span class="stamp">%s</span></figcaption></figure>') % (
        svg, esc(cap), esc(cap2))
    body = _docs_page(loc, "timeline", doc_k, d["title"], d["claim"], secs, d["sources"], extra_body=fig)
    return _chrome(loc, "timeline", "%s | Harch Security" % d["title"], d["claim"][:150], body, "timeline/")


# ---------------------------------------------------------------------------
# article — lecture instrumentée du vrai billet
# ---------------------------------------------------------------------------
def _article(loc):
    p = [x for x in L.POSTS if x["slug"] == "nist-ir-8547-what-changes"][0]
    d = p[loc]
    if loc == "en":
        doc_k = "Technical letter · %s" % p["date"]
        read_k = "Reading time"
        rail_secs = [s[0] for s in d["sections"]]
    else:
        doc_k = "Lettre technique · %s" % p["date"]
        read_k = "Temps de lecture"
        rail_secs = [s[0] for s in d["sections"]]

    toc = "".join('<a href="#sec%d">%s</a>' % (i + 1, esc(t)) for i, t in enumerate(rail_secs))
    body_secs = "".join(
        '<h2 id="sec%d" data-toc-sec><span class="secno">%s</span>%s</h2>'
        '<p>%s</p>' % (i + 1, esc(_roman(i + 1)), esc(sec[0]), esc(sec[1]))
        for i, sec in enumerate(d["sections"]))
    close = ('<p class="margin-note">%s</p>' % esc(d["close"]))

    main = ('<div class="docs__main reading">'
            '<p class="doc__k">%s</p>'
            '<h1 class="doc__title">%s</h1><p class="doc__claim">%s</p>'
            '<p class="art__meta"><span class="q">■</span><span>%s</span><span>%s</span></p>'
            '<div class="doc__body"><p class="lead">%s</p>%s%s</div></div>') % (
        esc(doc_k), esc(d["title"]), esc(d["claim"]),
        esc("6 min" if loc == "en" else "6 min"), esc("NIST IR 8547"),
        esc(d["intro"]), body_secs, close)

    side = ('<aside class="docs__side"><div class="tree">%s</div></aside>') % _tree(loc, "article")
    tocpane = ('<aside class="docs__toc"><div class="toc"><p class="toc__k">%s</p><ol data-toc>%s</ol></div></aside>'
               % (esc("Contents" if loc == "en" else "Contenu"), toc))
    body = '<main id="main"><div class="container"><div class="docs">%s%s%s</div></div></main>' % (side, main, tocpane)
    return _chrome(loc, "article", "%s | Harch Security" % d["title"], d["claim"][:150], body, "article/")


# ---------------------------------------------------------------------------
# search — la recherche dédiée (A3)
# ---------------------------------------------------------------------------
def _search_index(loc):
    idx = []
    for i, s in enumerate(PQC_TREE):
        d = L.PQC_PAGES[s][loc]
        u = "standards/" if s == "standards" else L.PROD + ("/en/pqc/%s/" % s if loc == "en" else "/fr/pqc/%s/" % s)
        idx.append({"g": "Chapters" if loc == "en" else "Chapitres", "t": d["title"],
                    "m": d["claim"], "u": u, "k": "PQC knowledge center"})
    for mid, en, fr, m_en, m_fr in L.MODULES:
        idx.append({"g": "Modules", "t": "%s %s" % (mid, en if loc == "en" else fr),
                    "m": m_en if loc == "en" else m_fr,
                    "u": L.PROD + "/en/platform/", "k": "instrument"})
    for g in L.GLOSSARY:
        idx.append({"g": "Glossary" if loc == "en" else "Glossaire",
                    "t": g[loc]["term"], "m": g[loc]["definition"],
                    "u": "glossary/#%s" % g["slug"], "k": g[loc]["category"]})
    for p in L.POSTS:
        idx.append({"g": "Letters" if loc == "en" else "Lettres",
                    "t": p[loc]["title"], "m": p[loc]["claim"],
                    "u": "article/" if p["slug"] == "nist-ir-8547-what-changes" else L.PROD + ("/en/blog/%s/" % p["slug"] if loc == "en" else "/fr/blog/%s/" % p["slug"]),
                    "k": p["date"]})
    return idx


def _search(loc):
    idx = _search_index(loc)
    groups_order = ("Chapters|Modules|Glossary|Letters") if loc == "en" else ("Chapitres|Modules|Glossaire|Lettres")
    if loc == "en":
        k = "Search — the whole library, in one field"
        ph = "Standards, deadlines, algorithms, terms, letters…"
        empty = "Nothing matches — try a standard name (ML-KEM), a term (zero trust) or a year (2030)."
        groups_lbl = "results of 75 indexed — 12 chapters · 5 instruments · 50 terms · 8 letters"
    else:
        k = "Recherche — toute la bibliothèque, en un champ"
        ph = "Normes, échéances, algorithmes, termes, lettres…"
        empty = "Aucune correspondance — essayez un nom de norme (ML-KEM), un terme (zero trust) ou une année (2030)."
        groups_lbl = "résultats sur 75 indexés — 12 chapitres · 5 instruments · 50 termes · 8 lettres"

    hero = ('<section class="search-hero"><div class="container">'
            '<p class="search__k">%s</p>'
            '<div class="search__field">'
            '<input type="search" data-search-input placeholder="%s" aria-label="%s" id="q">'
            '<button class="go" type="button">↵</button></div>'
            '<p class="mono" style="font-size:10.5px;color:var(--ink-3);margin:.9rem 0 0;letter-spacing:.08em">'
            '<span data-search-count>%d</span> %s</p></div></section>') % (
        esc(k), esc(ph), esc(k), len(idx), esc(groups_lbl))

    out = ('<section class="shelf"><div class="container" data-search-page data-groups="%s">'
           '<p data-search-empty class="mono" hidden style="font-size:12px;color:var(--ink-3);border:1px solid var(--line);padding:1rem">%s</p>'
           '<div data-search-out></div>'
           "</div></section>") % (groups_order, esc(empty))

    payload = ('<script type="application/json" id="search-index">%s</script>'
               % json.dumps(idx, ensure_ascii=False).replace("<", "\\u003c"))
    body = hero + out + payload
    return _chrome(loc, "search", "Search | Harch Security", k, body, "search/")


# ---------------------------------------------------------------------------
# glossary — 50 termes réels, recherche instantanée
# ---------------------------------------------------------------------------
def _glossary(loc):
    cats = {}
    for g in L.GLOSSARY:
        cats[g[loc]["category"]] = cats.get(g[loc]["category"], 0) + 1
    if loc == "en":
        k = "Glossary · 50 terms"
        ph = "Filter the terms — zero trust, CBOM, lattice…"
        cats_lbl = "categories"
    else:
        k = "Glossaire · 50 termes"
        ph = "Filtrer les termes — zero trust, CBOM, lattice…"
        cats_lbl = "catégories"

    hero = ('<section class="search-hero" style="padding-bottom:2.2rem"><div class="container">'
            '<p class="search__k">%s</p>'
            '<div class="search__field" style="max-width:40rem">'
            '<input type="search" data-search-input placeholder="%s" aria-label="%s">'
            "</div>"
            '<p class="mono" style="font-size:10.5px;color:var(--ink-3);margin:.9rem 0 0;letter-spacing:.08em">%s</p>'
            "</div></section>") % (
        esc(k), esc(ph), esc(k),
        esc(" · ".join("%s %d" % (c, n) for c, n in sorted(cats.items())[:6])))

    rows = "".join(
        '<div class="gloss" id="%s" style="display:grid">'
        '<dt class="gloss__term">%s<span class="cat">%s</span></dt>'
        "<dd class=\"gloss__def\">%s</dd></div>" % (
            esc(g["slug"]), esc(g[loc]["term"]), esc(g[loc]["category"]), esc(g[loc]["definition"]))
        for g in L.GLOSSARY)
    body = hero + ('<section class="shelf"><div class="container">%s</div></section>' % rows)
    return _chrome(loc, "glossary", "Glossary | Harch Security", k, body, "glossary/")


# ---------------------------------------------------------------------------
# architecture — les figures dessinées
# ---------------------------------------------------------------------------
def _architecture(loc):
    if loc == "en":
        k = "Reference · The architecture, drawn"
        title = "Cryptographic architecture, drawn from the artifacts"
        claim = "Three figures, each read from a pinned laboratory artifact: the CBOM structure, the chain, the schedule. Numbers on the figures are counts from the record — not illustrations."
        f1_t = "The CBOM, as the artifact structures it"
        f1_d = "Assets, relations, blind spots — the inventory ships its own limits."
        f2_t = "The chain, five phases"
        f2_d = "Discovery to orchestration, with the instruments that carry it."
        f3_t = "The estate, by exposure class"
        f3_d = "87 assets, classed by what would break them — read from the assessment."
        note = "Every count on these figures is read from the pinned artifacts at build time."
    else:
        k = "Référence · L'architecture, dessinée"
        title = "L'architecture cryptographique, dessinée depuis les artefacts"
        claim = "Trois figures, chacune lue d'un artefact de laboratoire épinglé : la structure CBOM, la chaîne, l'ordonnancement. Les chiffres des figures sont des comptes du registre — pas des illustrations."
        f1_t = "Le CBOM, tel que l'artefact le structure"
        f1_d = "Actifs, relations, angles morts — l'inventaire livre ses propres limites."
        f2_t = "La chaîne, cinq phases"
        f2_d = "De la découverte à l'orchestration, avec les instruments qui la portent."
        f3_t = "Le parc, par classe d'exposition"
        f3_d = "87 actifs, classés par ce qui les casserait — lus de l'évaluation."
        note = "Chaque compte de ces figures est lu des artefacts épinglés au build."

    # FIG 01 — structure du CBOM (couches de l'artefact)
    q = L.EXP_COUNTS
    fig1 = _fig_cbom(loc, q)
    # FIG 02 — la chaîne
    fig2 = _fig_chain(loc)
    # FIG 03 — exposition par classe (barres réelles)
    fig3 = _fig_exposure(loc, q)

    figs = "".join(
        '<figure class="fig"><div class="fig__bd">%s</div>'
        '<figcaption class="fig__cap"><b>FIG. %02d — %s</b><span>%s</span></figcaption></figure>'
        % (svg, i + 1, esc(t), esc(d))
        for i, (svg, t, d) in enumerate([(fig1, f1_t, f1_d), (fig2, f2_t, f2_d), (fig3, f3_t, f3_d)]))

    body = ('<section class="chap" style="padding-bottom:2.6rem"><div class="container">'
            '<p class="chap__no"><span class="vol">%s</span><span>figures</span></p>'
            '<h1 class="chap__title" style="font-size:clamp(36px,4.6vw,58px)">%s</h1>'
            '<p class="chap__stand">%s</p></div></section>'
            '<section class="shelf"><div class="container">%s'
            '<p class="mono" style="font-size:10.5px;color:var(--ink-3);margin-top:2rem">%s</p>'
            "</div></section>") % (esc(k), esc(title), esc(claim), figs, esc(note))
    return _chrome(loc, "architecture", "Architecture | Harch Security", claim[:150], body, "architecture/")


def _fig_cbom(loc, q):
    W, H = 1120, 300
    if loc == "en":
        layers = [
            ("assets", str(q["cbom_assets"]), "every cryptographic asset, located"),
            ("relations", "confirmed + inferred", "edges with state on each"),
            ("blind spots", str(q["unknown_exposure"]), "carried in first position"),
            ("exposure classes", "6", "quantum-exposed → unclassified"),
        ]
    else:
        layers = [
            ("actifs", str(q["cbom_assets"]), "chaque actif cryptographique, localisé"),
            ("relations", "confirmées + inférées", "arêtes avec état sur chacune"),
            ("angles morts", str(q["unknown_exposure"]), "portés en première position"),
            ("classes d'exposition", "6", "quantum-exposed → unclassified"),
        ]
    parts = []
    y = 20
    for name, val, sub in layers:
        parts.append('<rect x="60" y="%d" width="1000" height="52" fill="none" stroke="rgba(240,234,216,.38)" stroke-width="1"/>' % y)
        parts.append('<rect x="60" y="%d" width="4" height="52" fill="#C4A25C"/>' % y)
        parts.append('<text x="86" y="%d" font-family="IBM Plex Mono" font-size="10" letter-spacing="1.6" fill="rgba(240,234,216,.5)">%s</text>' % (y + 31, esc(name.upper())))
        parts.append('<text x="270" y="%d" font-family="Newsreader" font-size="21" fill="#F0EAD8">%s</text>' % (y + 33, esc(val)))
        parts.append('<text x="420" y="%d" font-family="IBM Plex Mono" font-size="10" fill="rgba(240,234,216,.55)">%s</text>' % (y + 31, esc(sub)))
        y += 66
    parts.append('<line x1="62" y1="72" x2="62" y2="%d" stroke="#C4A25C" stroke-width="1" stroke-dasharray="2 5"/>' % (y - 14))
    svg = ('<svg viewBox="0 0 %d %d" role="img" aria-label="CBOM structure" style="width:100%%;height:auto;display:block">%s</svg>'
           % (W, H, "".join(parts)))
    return svg


def _fig_chain(loc):
    W, H = 1120, 200
    names = [(c[1], c[5]) for c in L.CHAIN] if loc == "en" else [(c[2], c[5]) for c in L.CHAIN]
    svg_parts = []
    x = 60
    for i, (name, mods) in enumerate(names):
        svg_parts.append('<rect x="%d" y="60" width="160" height="70" fill="none" stroke="rgba(240,234,216,.38)" stroke-width="1"/>' % x)
        svg_parts.append('<rect x="%d" y="60" width="160" height="3" fill="#C4A25C"/>' % x)
        svg_parts.append('<text x="%d" y="90" font-family="Newsreader" font-size="15" fill="#F0EAD8">%s</text>' % (x + 16, esc(name)))
        svg_parts.append('<text x="%d" y="112" font-family="IBM Plex Mono" font-size="9.5" letter-spacing="1.2" fill="#C4A25C">%s</text>' % (x + 16, esc(mods or "")))
        if i < 4:
            svg_parts.append('<line x1="%d" y1="95" x2="%d" y2="95" stroke="rgba(240,234,216,.38)" stroke-dasharray="3 4"/>' % (x + 160, x + 178))
        x += 178
    svg = ('<svg viewBox="0 0 %d %d" role="img" aria-label="chain" style="width:100%%;height:auto;display:block">%s</svg>'
           % (W, H, "".join(svg_parts)))
    return svg


def _fig_exposure(loc, q):
    cls = q["exposure_classes"]
    order = ["quantum-exposed", "not-assessable", "quantum-safe",
             "legacy-deprecated", "unclassified", "quantum-resistant-present"]
    mx = max(cls.values())
    W, H = 1120, 260
    svg_parts = ['<line x1="60" y1="200" x2="1060" y2="200" stroke="rgba(240,234,216,.38)" stroke-width="1"/>']
    x = 60
    for c in order:
        v = cls[c]
        w = 120
        h = int(150 * v / mx)
        y0 = 200 - h
        svg_parts.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="rgba(240,234,216,.38)" stroke-width="1"/>' % (x, y0, w, h))
        svg_parts.append('<rect x="%d" y="%d" width="%d" height="3" fill="#C4A25C"/>' % (x, y0, w))
        svg_parts.append('<text x="%d" y="%d" font-family="Newsreader" font-size="22" fill="#F0EAD8">%d</text>' % (x + 8, y0 - 10, v))
        svg_parts.append('<text x="%d" y="224" font-family="IBM Plex Mono" font-size="9" letter-spacing="1" fill="rgba(240,234,216,.55)">%s</text>' % (x, esc(c.upper()[:16])))
        x += 150
    svg = ('<svg viewBox="0 0 %d %d" role="img" aria-label="exposure classes" style="width:100%%;height:auto;display:block">%s</svg>'
           % (W, H, "".join(svg_parts)))
    return svg


def build():
    out = {}
    for loc in ("en", "fr"):
        out["%s/index" % loc] = _index(loc)
        out["%s/standards/index" % loc] = _standards(loc)
        out["%s/timeline/index" % loc] = _timeline(loc)
        out["%s/article/index" % loc] = _article(loc)
        out["%s/search/index" % loc] = _search(loc)
        out["%s/glossary/index" % loc] = _glossary(loc)
        out["%s/architecture/index" % loc] = _architecture(loc)
    return out
