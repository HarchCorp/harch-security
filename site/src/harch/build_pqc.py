# -*- coding: utf-8 -*-
"""Harch Security — Chantier 54 (reconstruction, session 11) : rendu du centre
de connaissances post-quantique.

Appelé depuis build_v4.py APRÈS le build de base : écrit le hub /pqc et les
pages /pqc/<slug> pour les deux locales, puis remonte les entrées sitemap au
module appelant. Réutilise le système de design existant (hero/section/cards/
faq/link_cards) ; ajoute deux briques mineures (numéro de section, bloc
commande) stylées dans main.css.

Reconstruction 2026-12-06 : le travail original des sessions 8-10 a été détruit
par le recyclage du sandbox avant tout push. Contenu reconstruit à partir des
captures QA survivantes (OCR) et du registre publié — voir
site_data_pqc.py.
"""
import template as T
from template import esc, u, hero, list_block, faq, link_cards
import site_data_core as C
import site_data_sections as SEC
import site_data_pqc as PQC
import build_site

OUT = build_site.OUT
W = build_site.W
BRAND_TAIL = build_site.BRAND_TAIL
cut = build_site.cut

# Ordre de publication du centre — aussi l'ordre du sitemap.
PQC_SLUGS = ["standards", "timeline", "faq", "ai", "algorithms", "regulatory",
             "roadmap", "tutorial", "cloud", "finserv", "energy", "healthcare"]

# Termes du glossaire + notes de blog cités en « Aussi sur ce site » — résolus
# au rendu : rien n'est affiché si l'entrée n'existe pas (aucun lien mort).
_HUB_GLOSSARY_KEYS = ["post-quantum-cryptography", "cryptographic-agility", "nist-ir-8547"]
_HUB_POST_SLUGS = ["nist-ir-8547-what-changes", "cryptographic-inventory-where-rsa-hides"]

def _cut(text, n=140):
    """Coupe à la frontière de mot avec ellipse — jamais au milieu d'un mot."""
    if len(text) <= n:
        return text
    cut = text[:n]
    if " " in cut[20:]:
        cut = cut[:cut.rfind(" ")]
    return cut.rstrip(" ,.;—-") + "…"


# Titres/descriptions par slug (cartes voisines) — localisés.
PQC_TITLES = {"hub": {loc: PQC.PQC_HUB[loc]["title"] for loc in ("en", "fr")}}
PQC_DESCS = {"hub": {loc: _cut(PQC.PQC_HUB[loc]["claim"], 120) for loc in ("en", "fr")}}
for _s in PQC_SLUGS:
    PQC_TITLES[_s] = {loc: PQC.PQC_PAGES[_s][loc]["title"] for loc in ("en", "fr")}
    PQC_DESCS[_s] = {loc: _cut(PQC.PQC_PAGES[_s][loc]["claim"], 120) for loc in ("en", "fr")}


def pqc_path(slug):
    return "/pqc" if slug == "hub" else "/pqc/" + slug


class _Counter:
    def __init__(self):
        self.n = 0
    def next(self):
        self.n += 1
        return self.n


def _num_section(cnt, title, inner, cls="", sub=None, sources=False):
    """Section numérotée (01-0n) — le rail gauche du centre de connaissances."""
    sid = ' id="sources"' if sources else ""
    sub_html = '<p class="lede">%s</p>' % esc(sub) if sub else ""
    return ('<section class="section reveal pqc-sec %s"%s><div class="container">'
            '<div class="section-head pqc-head"><span class="pqc-n" aria-hidden="true">%02d</span>'
            '<div><h2>%s</h2>%s</div></div>%s</div></section>') % (
        cls, sid, cnt.next(), esc(title), sub_html, inner)


def _prose(paras):
    return '<div class="prose">%s</div>' % "".join('<p>%s</p>' % esc(p) for p in paras)


def _cmd_block(label, cmd):
    lab = '<p class="pqc-cmd-k">%s</p>' % esc(label) if label else ""
    return ('<div class="pqc-cmd">%s'
            '<pre><code>%s</code></pre></div>') % (lab, esc(cmd))


def _sourcing_block(loc):
    s = PQC.PQC_SHARED[loc]
    return ('<section class="section reveal pqc-src" aria-label="%s">'
            '<div class="container"><div class="pqc-src-in">'
            '<p class="pqc-src-k">%s</p><p>%s</p>'
            '<a class="text-link" href="#sources">%s</a>'
            '</div></div></section>') % (
        esc(s["sourcing_k"]), esc(s["sourcing_k"]), esc(s["sourcing"]),
        esc("Sources" if loc == "en" else "Sources"))


def _next_steps(loc, cnt):
    s = PQC.PQC_SHARED[loc]
    items = [(u(loc, href), t, d) for href, t, d in s["next_cards"]]
    return _num_section(cnt, s["next_t"], link_cards(items), sub=s["next_s"])


def _neighbors_section(loc, cnt, page):
    s = PQC.PQC_SHARED[loc]
    items = []
    for slug, title in page["neighbors"]:
        desc = PQC_DESCS.get(slug, {}).get(loc, "")
        href = u(loc, pqc_path(slug))
        items.append((href, title, desc))
    return _num_section(cnt, s["continue_t"], link_cards(items), sub=s["continue_s"])


def _sources_section(loc, cnt, page):
    s = PQC.PQC_SHARED[loc]
    cells = []
    for t, d, url in page["sources"]:
        cells.append('<a class="card card-link pqc-src-card" href="%s" target="_blank" rel="noopener">'
                     '<span class="card-ico">%s</span><h3>%s</h3><p>%s</p>'
                     '<span class="card-more" aria-hidden="true">↗</span></a>'
                     % (esc(url), T.icon(T.SECTION_ICON[len(cells) % len(T.SECTION_ICON)]),
                        esc(t), esc(d)))
    # 4 sources → grille 2×2 complète (pas de rangée orpheline) ; sinon 3 colonnes,
    # convention du site.
    grid_cls = "grid cards cards-2" if len(cells) == 4 else "grid cards"
    return _num_section(cnt, s["sources_t"], '<div class="%s">%s</div>' % (grid_cls, "".join(cells)),
                        sub=s["sources_s"], sources=True)


def _also_section(loc, cnt):
    """« Aussi sur ce site » : glossaire + notes réellement présents."""
    s = PQC.PQC_SHARED[loc]
    rel = []
    for g in _HUB_GLOSSARY_KEYS:
        gd = build_site.GBY.get(g)
        if gd:
            rel.append((u(loc, "/resources/glossary/" + g), gd[loc]["term"], gd[loc]["definition"]))
    for pslug in _HUB_POST_SLUGS:
        p = next((p for p in SEC.POSTS if p["slug"] == pslug), None)
        if p:
            rel.append((u(loc, "/blog/" + pslug), p[loc]["title"], p[loc]["claim"]))
    if not rel:
        return ""
    return _num_section(cnt, s["also_t"], link_cards(rel[:5]), cls="alt")


def _lab_section(loc, d):
    if "lab_note" not in d:
        return ""
    return ('<section class="section reveal pqc-src"><div class="container">'
            '<div class="pqc-src-in"><p class="pqc-src-k">%s</p><p>%s</p>'
            '<a class="text-link" href="%s" target="_blank" rel="noopener">harch-crypto-lab ↗</a>'
            '</div></div></section>') % (
        esc(d["lab_note_k"]), esc(d["lab_note"]),
        esc("https://github.com/HarchCorp/harch-crypto-lab"))


def render_pqc_hub(loc):
    d = PQC.PQC_HUB[loc]; s = PQC.PQC_SHARED[loc]
    body = hero(loc, d["eyebrow"], d["title"], d["claim"],
                u(loc, "/pqc-scan"), s["scan_cta"],
                u(loc, "/pqc-assessment"), s["scan_cta_2"], scene="night",
                primary_acid=True)  # v25 : la conversion du hub = le scan (ACIDE)
    cnt = _Counter()
    body += _num_section(cnt, d["what_t"], _prose([d["what_p"]]))
    body += _num_section(cnt, d["why_t"], _prose([d["why_p1"], d["why_p2"], d["why_p3"]]), cls="alt")
    for t, sub, cs in [(d["found_t"], d["found_s"], d["found_cards"]),
                       (d["prac_t"], d["prac_s"], d["prac_cards"]),
                       (d["ent_t"], d["ent_s"], d["ent_cards"])]:
        items = [(u(loc, pqc_path(slug)), t2, d2) for slug, t2, d2 in cs]
        body += _num_section(cnt, t, link_cards(items), sub=sub)
    # — calendrier publié : la liste datée + la page complète
    cal = list_block(d["cal_items"])
    cal += link_cards([(u(loc, "/pqc/timeline"), PQC_TITLES["timeline"][loc], PQC_DESCS["timeline"][loc])])
    body += _num_section(cnt, d["cal_t"], cal, sub=d["cal_s"])
    # — où les outils Harch rencontrent le sujet
    items = [(u(loc, href), t2, d2) for href, t2, d2 in d["tool_cards"]]
    body += _num_section(cnt, d["tool_t"], link_cards(items), sub=d["tool_s"])
    # — questions du centre + aussi sur ce site
    body += _num_section(cnt, d["faq_t"], faq(d["faq"]))
    body += _also_section(loc, cnt)
    _ld = [{"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}}
                           for q, a in d["faq"]]}]
    return build_site.page(loc, "/pqc", d["title"] + BRAND_TAIL[loc],
                           cut(d["claim"] + " " + d["what_p"]), body, [(d["title"], None)],
                           ld=build_site._ld_jsonld(_ld), scene="night")


def render_pqc_page(loc, slug):
    d = PQC.PQC_PAGES[slug][loc]; s = PQC.PQC_SHARED[loc]
    body = hero(loc, s["eyebrow"], d["title"], d["claim"],
                u(loc, "/pqc-scan"), s["scan_cta"],
                u(loc, "/pqc-assessment"), s["scan_cta_2"], scene="night")
    body += _sourcing_block(loc)
    cnt = _Counter()
    # — sections numérotées de contenu (s1_t..s4_t), l'ordre est la clé
    nums = sorted(int(k[1:-2]) for k in d.keys() if k.startswith("s") and k.endswith("_t"))
    for n in nums:
        t = d["s%d_t" % n]
        paras = [d[k] for k in ("s%d_p" % n, "s%d_p2" % n) if k in d]
        inner = _prose(paras)
        if slug == "timeline" and n == 4:
            inner += list_block(d["ref_items"])
        if slug == "tutorial":
            if "s%d_cmd" % n in d:
                inner += _cmd_block(None, d["s%d_cmd" % n])
            for label, cmd in d.get("s%d_cmds" % n, []):
                inner += _cmd_block(label, cmd)
        body += _num_section(cnt, t, inner, cls="alt" if n % 2 == 0 else "")
    # — page FAQ : la liste complète des questions/réponses
    if "faq" in d:
        body += _num_section(cnt, s["faq_h"], faq(d["faq"]))
    # — note laboratoire (tutoriel) : le pont vers harch-crypto-lab
    body += _lab_section(loc, d)
    # — que faire maintenant / voisins / sources / aussi sur ce site
    body += _next_steps(loc, cnt)
    body += _neighbors_section(loc, cnt, d)
    body += _sources_section(loc, cnt, d)
    body += _also_section(loc, cnt)
    trail_label = {"en": "Post-Quantum Readiness", "fr": "Préparation post-quantique"}[loc]
    _ld = [{"@context": "https://schema.org", "@type": "Article",
            "headline": d["title"],
            "description": cut(d["claim"]),
            "author": {"@type": "Organization", "name": "Harch Security",
                       "url": "https://harchsecurity.tech/"},
            "isPartOf": {"@type": "WebSite", "name": "Harch Security knowledge center",
                         "url": "https://harchsecurity.tech%s" % u(loc, "/pqc")}}]
    if slug == "faq":
        _ld.append({"@context": "https://schema.org", "@type": "FAQPage",
                    "mainEntity": [{"@type": "Question", "name": q,
                                    "acceptedAnswer": {"@type": "Answer", "text": a}}
                                   for q, a in d["faq"]]})
    return build_site.page(loc, pqc_path(slug), d["title"] + BRAND_TAIL[loc],
                            cut(d["claim"] + " " + s["sourcing"]), body,
                            [(trail_label, "/pqc"), (d["title"], None)],
                            ld=build_site._ld_jsonld(_ld), scene="night")


def build():
    """Écrit le hub + les pages ; retourne les entrées (chemin, priorité)."""
    entries = []
    for loc in ("en", "fr"):
        W("%s/pqc.html" % loc, render_pqc_hub(loc))
        entries.append(("/pqc", "0.9"))
        for slug in PQC_SLUGS:
            W("%s/pqc/%s.html" % (loc, slug), render_pqc_page(loc, slug))
            entries.append(("/pqc/" + slug, "0.8"))
    return entries
