# -*- coding: utf-8 -*-
"""Harch Security — v4 build wrapper.

Runs the base build (build_site.py) then adds the v4 section pages
(pricing, support, compliance, blog hub + posts) and updates the sitemap.
Kept separate from build_site.py so the base build remains untouched.

Run: HARCH_OUT=dist python3 site/src/harch/build_v4.py
"""
import json, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
os.environ.setdefault("HARCH_OUT", "dist")

# ---------------------------------------------------------------------------
# v23 (passes 9-15) : les médias réels (3 clips + posters + 12 clichés) sont
# générés au build depuis les sources Wikimedia documentées — aucun binaire
# dans le dépôt. Localement, les fichiers existants court-circuitent chaque
# étape (idempotent).
# ---------------------------------------------------------------------------
try:
    import fetch_footage
    fetch_footage.ensure_real_footage()
    fetch_footage.ensure_stills()
except Exception as _fe:
    print("footage pipeline skipped: %s" % _fe)

# ---------------------------------------------------------------------------
# Run the base build first (generates all base pages + sitemap to OUT)
# ---------------------------------------------------------------------------
import build_site
build_site.main()

# Re-import what we need for the v4 additions
import template as T
from template import esc, u, page, hero, section, cards, list_block, faq, link_cards
import site_data_core as C
import site_data_sections as SEC
import site_data_crypto as CR
import site_data_offers as OFF
import site_data_scan as SCAN
import build_pqc  # Chantier 54 (reconstruction) — centre de connaissances PQC
import build_pqc  # Chantier 54 (reconstruction) — centre de connaissances PQC

OUT = build_site.OUT
W = build_site.W
BRAND_TAIL = build_site.BRAND_TAIL
cut = build_site.cut

# ---------------------------------------------------------------------------
# Chantier 36 : scan TLS gratuit — page + UI branchée sur /api/scan.
# Progressive enhancement : le formulaire POSTe vers l'API (fonctionne sans
# JS) ; avec JS, résultats rendus en place. Aucune donnée stockée.
# ---------------------------------------------------------------------------
def render_pqc_scan(loc):
    d = SCAN.SCAN_PAGE[loc]; ui = C.UI[loc]
    if loc == "en":
        legal_h = "What this scan is — and is not"
        no_js = "Results open as JSON from the scan API in a JavaScript-free browser."
    else:
        legal_h = "Ce que ce scan est — et n'est pas"
        no_js = "Sans JavaScript, le résultat s'ouvre en JSON depuis l'API de scan."
    body = hero(loc, d["eyebrow"], d["title"], d["claim"],
                u(loc, "/pqc-assessment"), ui["buttons"]["learn_more"],
                u(loc, "/services/pqc-readiness"), ui["buttons"]["contact"])
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    # ---- scan form (no-JS fallback: plain POST to the API endpoint)
    # Chantier 41 : mode « parc » — jusqu'à 5 hôtes scannés séquentiellement
    # côté client, synthèse agrégée + export CSV + rapport de parc.
    form = (
        '<form class="scan-form" method="GET" action="/api/scan" data-scan-form>'
        '<div class="scan-mode" role="group">'
        '<button type="button" class="scan-mode-btn is-on" data-scan-mode="single">%s</button>'
        '<button type="button" class="scan-mode-btn" data-scan-mode="multi">%s</button>'
        '</div>'
        '<label class="scan-label" for="scan-host">%s</label>'
        '<div class="scan-row">'
        '<input id="scan-host" name="host" type="text" inputmode="url" autocomplete="off" '
        'spellcheck="false" placeholder="%s" required pattern="[A-Za-z0-9.\-]+[A-Za-z0-9]" '
        'title="%s" aria-describedby="scan-note">'
        '<button class="btn btn-primary btn-lg" type="submit" data-scan-btn><span>%s</span></button>'
        '</div>'
        '<label class="scan-label" for="scan-hosts" data-scan-label-multi hidden>%s</label>'
        '<textarea class="scan-area" id="scan-hosts" data-scan-hosts hidden rows="5" '
        'spellcheck="false" autocomplete="off" placeholder="%s" '
        'aria-describedby="scan-note"></textarea>'
        '<p class="scan-note" id="scan-note">%s</p>'
        '<p class="scan-nojs">%s</p>'
        '</form>'
    ) % (esc(d["estate_single"]), esc(d["estate_multi"]),
         esc(d["form_host_label"]), esc(d["form_placeholder"]), esc(d["err_invalid"]),
         esc(d["form_button"]),
         esc(d["estate_label"]), esc(d["estate_ph"]),
         esc(d["form_note"]), esc(no_js))
    body += ('<section class="section reveal" id="scan"><div class="container">'
             '<div class="scan-wrap">%s'
             '<div class="scan-results" data-scan-results hidden></div>'
             '</div></div></section>') % form
    # ---- what this is / is not (defensive charter, privacy)
    body += ('<section class="section reveal prose-sec"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>'
             '<div class="prose"><p>%s</p></div></div></section>') % (
        esc(legal_h), esc(d["legal"]))
    # ---- CTA toward the paid offer
    cta = ('<div class="offer-strip"><div><p class="offer-k">%s</p>'
           '<h3 class="offer-t">%s</h3><p class="offer-d">%s</p></div>'
           '<a class="btn btn-primary" href="%s"><span>%s</span></a></div>') % (
        esc(d["eyebrow"]), esc(d["cta_t"]), esc(d["cta_d"]),
        u(loc, "/pqc-assessment"), esc(d["cta_b"]))
    body += ('<section class="section reveal"><div class="container">%s</div></section>') % cta
    # ---- FAQ + JSON-LD
    body += section(ui["sections"]["faq"], faq(d["faq"]), cls="alt")
    _ld = [{"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}}
                           for q, a in d["faq"]]}]
    # ---- the scan client script, page-scoped (inline, tiny, no dependencies)
    scan_js = build_site._scan_client_js(loc)
    return page(loc, "/pqc-scan", d["title"] + BRAND_TAIL[loc],
                cut(d["claim"] + " " + d["intro"]),
                body, [("Pricing", "/pricing"), (d["title"], None)],
                ld=build_site._ld_jsonld(_ld), scene="sahara",
                extra_script=scan_js)

def render_pricing(loc):
    d = SEC.PRICING[loc]; ui = C.UI[loc]
    eyebrow = "How to engage with us" if loc == "en" else "Comment travailler avec nous"
    models_title = "Engagement models" if loc == "en" else "Modèles d'engagement"
    body = hero(loc, eyebrow, d["title"], d["claim"],
                u(loc, "/get-started"), ui["buttons"]["demo"],
                u(loc, "/contact"), ui["buttons"]["contact"], film="1085656")
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    # Chantier 35 : premier tarif publié — l'évaluation PQC à tarif fixe,
    # mise en avant depuis la page tarifs (les deux langues).
    if loc == "fr":
        _of_k = "Premier tarif publié"
        _of_t = "Évaluation d'exposition post-quantique — trois niveaux à tarif fixe (1 900 / 4 900 / 12 500 € HT)"
        _of_d = ("Chaque niveau : un périmètre défini, un rapport écrit, un tarif publié — la forme d'engagement la plus simple "
                 "à décider. Voir l'offre complète — périmètres, livrables et modalités.")
        _of_l = "Voir l'offre"
    else:
        _of_k = "First published fee"
        _of_t = "Post-Quantum Exposure Assessment — three fixed-fee tiers (€1,900 / €4,900 / €12,500 ex. VAT)"
        _of_d = ("Each tier: one defined scope, one written report, one published fee — the simplest engagement to decide on. "
                 "See the full offer — scopes, deliverables and terms.")
        _of_l = "See the offer"
    body += ('<section class="section reveal"><div class="container">'
             '<div class="offer-strip"><div><p class="offer-k">%s</p>'
             '<h3 class="offer-t">%s</h3><p class="offer-d">%s</p></div>'
             '<a class="btn btn-primary" href="%s"><span>%s</span></a></div></div></section>') % (
        esc(_of_k), esc(_of_t), esc(_of_d), u(loc, "/pqc-assessment"), esc(_of_l))
    # ---- Interactive engagement estimator: three chip groups -> recommended model
    if loc == "fr":
        est_t = "Estimateur d'engagement"; est_s = "Trois questions, une orientation — le modèle d'engagement qui correspond à votre besoin."
        q1 = "Votre environnement"; a1 = ["Un site, un cloud", "Multi-sites, multi-cloud", "Régulé, multi-régions"]
        q2 = "La couverture"; a2 = ["Heures ouvrées", "Horaires étendus", "24/7"]
        q3 = "Votre priorité"; a3 = ["Évaluer et corriger", "Nous opérer la sécurité", "Être prêt à répondre"]
        rec_k = "Recommandation"; rec_hint = "Sélectionnez une réponse par question pour voir l'orientation."
        m_p = ("Projet — périmètre fixe", "Un périmètre défini, des livrables datés : évaluation, test, programme de préparation. Point de départ honnête pour tout le reste.")
        m_m = ("Service géré — récurrent", "Une capacité opérée en continu : MDR, surveillance, gestion des vulnérabilités — avec les actions de réponse convenues.")
        m_r = ("Retainer — disponible", "Un accès pré-convenu à la réponse aux incidents et au conseil, sans recontracter en pleine crise.")
        m_mr = ("Géré + retainer", "Une base continue (service géré) doublée d'une capacité de crise pré-agrée (retainer) — la combinaison retenue par la plupart des environnements régulés.")
        rec_note = "Orientation indicative — la conversation de cadrage reste la première étape, et chaque proposition reste auditable ligne par ligne."
        est_cta = "Parler du bon modèle"; est_reset = "Réinitialiser"
    else:
        est_t = "Engagement estimator"; est_s = "Three questions, one direction — the engagement model that matches your need."
        q1 = "Your estate"; a1 = ["One site, one cloud", "Multi-site, multi-cloud", "Regulated, multi-region"]
        q2 = "Coverage window"; a2 = ["Business hours", "Extended hours", "24/7"]
        q3 = "Your priority"; a3 = ["Assess and fix", "Operate security for us", "Be ready to respond"]
        rec_k = "Direction"; rec_hint = "Pick one answer per question to see the recommended direction."
        m_p = ("Project — fixed scope", "A defined scope with dated deliverables: assessment, testing, readiness program. The honest starting point for everything else.")
        m_m = ("Managed service — recurring", "An operating capability in continuous service: MDR, monitoring, vulnerability management — with agreed response actions.")
        m_r = ("Retainer — on-call", "Pre-agreed access to incident response and advisory capacity, without re-contracting mid-crisis.")
        m_mr = ("Managed + retainer", "A continuous base (managed service) plus a pre-agreed crisis capacity (retainer) — the combination most regulated estates settle on.")
        rec_note = "Indicative direction — the scoping conversation stays the first step, and every proposal remains auditable line by line."
        est_cta = "Talk through the right model"; est_reset = "Reset"
    def _grp(gi, label, opts):
        chips = "".join('<button type="button" class="chip" data-est-q="%d" data-est-v="%d" aria-pressed="false">%s</button>'
                        % (gi, oi, esc(o)) for oi, o in enumerate(opts))
        return '<div class="est-grp"><p class="est-grp-k">%s</p><div class="chips">%s</div></div>' % (esc(label), chips)
    import json as _json
    est_data = _json.dumps({"p": m_p, "m": m_m, "r": m_r, "mr": m_mr}, ensure_ascii=False)
    est_inner = (
        '<div class="est" data-est=\'%s\'>'
        '<div class="est-grps">%s%s%s</div>'
        '<aside class="est-rec" data-est-rec>'
        '<p class="est-rec-k">%s</p><p class="est-rec-hint" data-est-hint>%s</p>'
        '<div class="est-rec-out" data-est-out hidden>'
        '<h3 class="est-rec-model" data-est-model></h3><p class="est-rec-d" data-est-desc></p></div>'
        '<p class="est-rec-note">%s</p>'
        '<div class="est-rec-cta"><a class="btn btn-outline" href="%s"><span>%s</span></a>'
        '<button type="button" class="text-link" data-est-reset>%s</button></div>'
        '</aside></div>') % (
        est_data.replace("'", "&#39;"),
        _grp(0, q1, a1), _grp(1, q2, a2), _grp(2, q3, a3),
        esc(rec_k), esc(rec_hint), esc(rec_note),
        u(loc, "/contact"), esc(est_cta), esc(est_reset))
    body += section(est_t, est_inner, sub=est_s)
    body += section(models_title, cards(d["models"]))
    body += section(d["drivers_title"], list_block(d["drivers"]), cls="alt")
    body += section(d["steps_title"], list_block(d["steps"], numbered=True))
    body += section(ui["sections"]["faq"], faq(d["faq"]), cls="alt")
    return page(loc, "/pricing", d["title"] + BRAND_TAIL[loc],
                cut(d["claim"] + " " + d["intro"]),
                body, [(d["title"], None)])

# ---------------------------------------------------------------------------
# Chantier 35 : offre commerciale — évaluation PQC à tarif fixe.
# Première page avec tarifs publiés (politique : tarifs fixes publiés pour
# des engagements à périmètre défini, hors TVA, honnêteté sur le statut).
# ---------------------------------------------------------------------------
def render_pqc_offer(loc):
    d = OFF.PQC_ASSESS[loc]; ui = C.UI[loc]
    eyebrow = d["eyebrow"]
    if loc == "en":
        scan_cta = "Scan one endpoint free"
    else:
        scan_cta = "Scanner un point de terminaison"
    # CTA primaire : le scan gratuit d'abord (funnel), l'offre en secondaire.
    body = hero(loc, eyebrow, d["title"], d["claim"],
                u(loc, "/pqc-scan"), scan_cta,
                u(loc, "/contact") + "?topic=audit",
                "Book the Baseline tier" if loc == "en" else "Réserver le niveau Baseline")
    # — statut honnête (convention du site : bandeau sous le hero)
    body += ('<section class="section status-band" aria-label="%s">'
             '<div class="container"><div class="status-in">'
             '<span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div>'
             '</div></div></section>') % (
        esc("Status" if loc == "en" else "Statut"),
        esc("Status" if loc == "en" else "Statut"),
        esc(d["status_t"]), esc(d["status_d"]))
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    # — les trois niveaux à tarif publié : cartes avec prix en avant
    tiers_t = "Published fees — pick a scope" if loc == "en" else "Tarifs publiés — choisissez un périmètre"
    tiers_s = d["vat_note"]
    tier_cells = []
    for name, price, scope, blurb, (dur, items) in d["tiers"]:
        lis = "".join('<li><span aria-hidden="true">✓</span>%s</li>' % esc(x) for x in items)
        tier_cells.append(
            '<article class="card tier-card">'
            '<p class="tier-name">%s</p>'
            '<p class="tier-price"><span>%s</span></p>'
            '<p class="tier-scope">%s</p>'
            '<p class="tier-blurb">%s</p>'
            '<p class="tier-dur">%s</p>'
            '<ul class="tier-list">%s</ul>'
            '<a class="btn btn-primary" href="%s"><span>%s</span></a>'
            '</article>' % (
                esc(name), esc(price), esc(scope), esc(blurb), esc(dur), lis,
                u(loc, "/contact") + "?topic=audit",
                esc("Book this tier" if loc == "en" else "Réserver ce niveau")))
    tier_grid = '<div class="grid cards tier-grid">%s</div>' % "".join(tier_cells)
    body += section(tiers_t, tier_grid, sub=tiers_s)
    # — note de crédibilité : pourquoi moins cher que les grands cabinets
    body += ('<section class="section reveal prose-sec"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>'
             '<div class="prose"><p>%s</p></div></div></section>') % (
        esc("Why these fees" if loc == "en" else "Pourquoi ces tarifs"),
        esc(d["cred_note"]))
    # — comment se passe un tarif fixe (liste numérotée 01-04)
    body += section(d["engage_t"], list_block(d["engage"], numbered=True), cls="alt")
    # — comparaison de marché (recherche datée, sources publiques)
    body += section(d["benchmarks_t"], list_block(d["benchmarks"]), cls="alt" if loc == "fr" else "")
    # — FAQ + JSON-LD (Service + FAQPage, convention Chantier 24 Axe 5)
    body += section(ui["sections"]["faq"], faq(d["faq"]), cls="alt")
    _ld = [{"@context": "https://schema.org", "@type": "Service",
            "name": d["title"], "description": cut(d["claim"] + " " + d["intro"]),
            "provider": {"@type": "Organization", "name": "Harch Security", "url": "https://harchsecurity.tech/"},
            "areaServed": ["MA", "FR", "Global"],
            "serviceType": "Cybersecurity professional service"}]
    _ld.append({"@context": "https://schema.org", "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": q,
                                "acceptedAnswer": {"@type": "Answer", "text": a}}
                               for q, a in d["faq"]]})
    return page(loc, "/pqc-assessment", d["title"] + BRAND_TAIL[loc],
                cut(d["claim"] + " " + d["intro"]),
                body, [("Pricing", "/pricing"), (d["title"], None)],
                ld=build_site._ld_jsonld(_ld))

def render_support(loc):
    d = SEC.SUPPORT[loc]; ui = C.UI[loc]
    eyebrow = "How to reach us" if loc == "en" else "Comment nous joindre"
    channels = "Channels" if loc == "en" else "Canaux"
    body = hero(loc, eyebrow, d["title"], d["claim"],
                u(loc, "/contact"), ui["buttons"]["contact"],
                u(loc, "/services/incident-response"), ui["topbar"]["incident"], film="38779108")
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    body += section(channels, cards(d["cards"], cls="grid cards cards-2"))
    body += section(d["list_title"], list_block(d["items"]), cls="alt")
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    return page(loc, "/support", d["title"] + BRAND_TAIL[loc],
                cut(d["claim"] + " " + d["intro"]),
                body, [(d["title"], None)])

def render_compliance(loc):
    d = SEC.COMPLIANCE[loc]; ui = C.UI[loc]
    eyebrow = "Frameworks & controls" if loc == "en" else "Cadres & contrôles"
    frameworks_title = "Frameworks" if loc == "en" else "Référentiels"
    body = hero(loc, eyebrow, d["title"], d["claim"],
                u(loc, "/get-started"), ui["buttons"]["demo"],
                u(loc, "/contact"), ui["buttons"]["contact"], film="6754824")
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    body += section(frameworks_title, cards(d["frameworks"]))
    body += section(d["help_title"], list_block(d["help"]), cls="alt")
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    return page(loc, "/compliance", d["title"] + BRAND_TAIL[loc],
                cut(d["claim"] + " " + d["intro"]),
                body, [(d["title"], None)])

# v23 pass 9 (SCR-009) : vraies photographies (registre footage v23)
# par article — dunes (PD), haboob (CC BY 3.0, crédité en pied de page), CNC (CC0).
# Chantier 30 : les deux articles de la branche cryptographique réutilisent
# le registre existant (aucun nouveau binaire).
BLOG_IMG = {
    "zero-trust-five-phases": "/assets/video/still-dunes-02.jpg",
    "ransomware-defense-fundamentals": "/assets/video/still-sand-03.jpg",
    "law-05-20-vital-operator-proof": "/assets/video/still-sand-02.jpg",
    # chantier 31 : motif cyclique dunes→sand→cnc sur la grille 3×3 — aucune
    # paire de tuiles adjacentes (horizontale ou verticale) ne partage le
    # même clip ; les clichés d'un même clip sont quasi identiques (diff
    # 0.02–0.08 vs 0.26 entre clips).
    "passi-how-to-verify-a-security-provider": "/assets/video/still-cnc-03.jpg",
    "nist-ir-8547-what-changes": "/assets/video/still-dunes-04.jpg",
    "cryptographic-inventory-where-rsa-hides": "/assets/video/still-sand-01.jpg",
    "morocco-09-08-personal-data-security": "/assets/video/still-dunes-03.jpg",
    "morocco-outsourcing-article-12-controls": "/assets/video/still-cnc-04.jpg",
}
BLOG_IMG_CAT = {
    "architecture": "/assets/video/still-dunes-02.jpg",
    "operations": "/assets/video/still-sand-03.jpg",
    "compliance": "/assets/video/still-cnc-03.jpg",
}

def render_blog_hub(loc):
    ui = C.UI[loc]; h = SEC.BLOG_HUB[loc]
    # ---- Blog filter: category chips + client-side search over the article cards
    POST_CAT = {
        "zero-trust-five-phases": "architecture",
        "ransomware-defense-fundamentals": "operations",
        "law-05-20-vital-operator-proof": "compliance",
        "passi-how-to-verify-a-security-provider": "compliance",
        "morocco-09-08-personal-data-security": "compliance",
        "morocco-outsourcing-article-12-controls": "architecture",
        "nist-ir-8547-what-changes": "compliance",
        "cryptographic-inventory-where-rsa-hides": "architecture",
    }
    if loc == "fr":
        latest = "Derniers articles"
        cats = [("all", "Tous"), ("architecture", "Architecture"), ("operations", "Opérations"), ("compliance", "Conformité")]
        cats_aria = "Catégories"
        search_ph = "Filtrer les articles…"
        n_all = "%d articles"
        empty = "Aucun article ne correspond."
        reset = "Réinitialiser"
    else:
        latest = "Latest articles"
        cats = [("all", "All"), ("architecture", "Architecture"), ("operations", "Operations"), ("compliance", "Compliance")]
        cats_aria = "Categories"
        search_ph = "Filter articles…"
        n_all = "%d articles"
        empty = "No article matches."
        reset = "Reset"
    cat_labels = dict(cats)
    chips = "".join('<button type="button" class="chip%s" data-blog-cat="%s" aria-pressed="%s">%s</button>'
                    % (" is-on" if c == "all" else "", c, "true" if c == "all" else "false", esc(l))
                    for c, l in cats)
    # v23 pass 16 (SCR-009) : deux badges gris translucides par carte
    # (catégorie + date) sur l'image ; cartes purement imagées en vue grille.
    # v23 pass 20 (SCR-009) : logo en filigrane (pas de texte mono), deux tags
    # sans date, tuile sombre en 3e position de la rangée (référent).
    if loc == "fr":
        tag_company = "Entreprise"
    else:
        tag_company = "Company"

    def post_card(p):
        cat = POST_CAT.get(p["slug"], "architecture")
        img = BLOG_IMG.get(p["slug"], BLOG_IMG_CAT.get(cat, "/assets/video/still-dunes-01.jpg"))
        art = T.still_picture(img.rsplit("/", 1)[-1].rsplit(".", 1)[0], "card", lazy=True)
        return (
            '<article class="card blog-card" data-cat="%s" data-q="%s">'
            '<a href="%s" aria-label="%s">'
            '<span class="blog-art" aria-hidden="true">%s'
            '<span class="blog-mark">%s</span>'
            '<span class="blog-meta"><span class="blog-cat blog-cat--%s">%s</span>'
            '<span class="blog-cat blog-cat--co">%s</span></span></span>'
            '<h3>%s</h3>'
            '</a></article>' % (
                cat, esc((p[loc]["title"] + " " + p[loc]["claim"]).lower()),
                u(loc, "/blog/" + p["slug"]), esc(p[loc]["title"]), art,
                T.logo_svg("blog-mark-logo", dark=False, small=True),
                cat, esc(cat_labels.get(cat, cat)), esc(tag_company),
                esc(p[loc]["title"])))

    posts = list(SEC.POSTS)
    cards = [post_card(p) for p in posts[:2]]
    # tuile sombre : 3e position de la rangée (référence : fin de rangée sombre)
    cards.append(
        '<article class="card blog-card blog-card--dark" data-cat="all" data-q="%s">'
        '<a href="%s" aria-label="%s">'
        '<span class="blog-art--darkbg" aria-hidden="true">%s</span>'
        '<span class="blog-meta"><span class="blog-cat blog-cat--all">%s</span>'
        '<span class="blog-cat blog-cat--co">%s</span></span>'
        '<h3>%s</h3>'
        '<p>%s</p>'
        '<span class="card-more" aria-hidden="true">↘</span>'
        '</a></article>' % (
            esc((C.UI[loc]["footer"]["glossary"] + " reference definitions").lower()),
            u(loc, "/resources/glossary"), esc(C.UI[loc]["footer"]["glossary"]), T.still_picture("still-cnc-01", "card", lazy=True), esc(cat_labels["all"]), esc(tag_company),
            C.UI[loc]["footer"]["glossary"],
            esc("%d reference terms, clearly defined." % len(T.GLOSSARY) if loc == "en"
                else "%d termes de référence, définis clairement." % len(T.GLOSSARY))))
    cards += [post_card(p) for p in posts[2:]]
    # v23 pass 9 : outils de filtre SOUS la grille (référence : viewport de
    # départ = photos uniquement) ; compteur conservé pour l'accessibilité.
    blog_inner = (
        '<div class="grid cards blog-grid" data-blog-grid>%s</div>'
        '<div class="blog-tools" data-blog-tools>'
        '<div class="chips" role="group" aria-label="%s">%s</div>'
        '<div class="blog-search"><input type="search" data-blog-q placeholder="%s" '
        'aria-label="%s" autocomplete="off"></div></div>'
        '<p class="blog-n" data-blog-n>%s</p>'
        '<p class="blog-empty" data-blog-empty hidden>%s <button type="button" class="text-link" data-blog-reset>%s</button></p>'
        ) % ("".join(cards), esc(cats_aria), chips, esc(search_ph), esc(search_ph), esc(n_all % (len(SEC.POSTS) + 1)), esc(empty), esc(reset))
    if loc == "fr":
        blog_eyebrow = "Blog"; blog_title = "Découvrez nos actualités et nos notes techniques."
    else:
        blog_eyebrow = "Blog"; blog_title = "Discover our company news & tech feed."
    # v23 pass 9 : titre sentence-case court + bouton Read more à droite
    # du titre (SCR-009) pointant vers le dernier article ; pas de claim.
    body = hero(loc, blog_eyebrow, blog_title, "",
                u(loc, "/blog/nist-ir-8547-what-changes"), ("Read more" if loc == "en" else "Lire la suite"),
                u(loc, "/contact"), ui["buttons"]["contact"], scene="night", hero_cls="page-hero--compact")
    body += ('<section class="section" style="padding-top:1.2rem"><div class="container">%s</div></section>' % blog_inner)
    # marker for v23 CSS: compact hero layout applies to .page-hero:has(.hero-copy) + blog tools
    about = ("Educational notes from the Harch Security team — architecture and operations, written to be useful without being shouted." if loc == "en"
             else "Des notes éducatives de l'équipe Harch Security — architecture et opérations, écrites pour être utiles sans être hurlées.")
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(about)
    desc = ("Harch Security blog: Zero Trust, ransomware defense, security architecture and operations." if loc == "en"
            else "Blog Harch Security : Zero Trust, défense contre le ransomware, architecture et opérations de sécurité.")
    return page(loc, "/blog", h["title"] + BRAND_TAIL[loc], desc,
                body, [])  # v23 pass 10 : pas de fil d'Ariane (SCR-009)

def render_blog_post(loc, p):
    ui = C.UI[loc]; d = p[loc]
    date_label = ("29 November 2026" if loc == "en" else "29 novembre 2026") + " — Harch Security"
    words = len((d["intro"] + " " + " ".join(x for _, x in d["sections"]) + " " + d["close"]).split())
    mins = max(2, int(round(words / 200.0)))
    read_l = ("%d min de lecture" if loc == "fr" else "%d min read") % mins
    body = hero(loc, "Blog" if loc == "en" else "Blog", d["title"], d["claim"],
                u(loc, "/blog"), ui["buttons"]["view_all"], film="2278095")
    body += ('<section class="post-meta-sec"><div class="container">'
             '<p class="post-meta"><span>%s</span><i class="post-meta-dot" aria-hidden="true"></i>'
             '<span class="post-meta-read">%s</span></p></div></section>') % (
        esc(date_label), esc(read_l))
    inner = ['<p>%s</p>' % esc(d["intro"])]
    for t, x in d["sections"]:
        inner.append('<h2>%s</h2><p>%s</p>' % (esc(t), esc(x)))
    inner.append('<p>%s</p>' % esc(d["close"]))
    body += '<section class="section prose-sec"><div class="container"><div class="prose">%s</div></div></section>' % "".join(inner)
    rel = []
    for path, t_en, t_fr, d_en, d_fr in SEC.POST_RELATED[p["slug"]]:
        rel.append((u(loc, path), t_en if loc == "en" else t_fr, d_en if loc == "en" else d_fr))
    body += section("Related" if loc == "en" else "À lire aussi", link_cards(rel), cls="alt")
    return page(loc, "/blog/" + p["slug"], d["title"] + BRAND_TAIL[loc],
                cut(d["claim"] + " " + d["intro"]),
                body, [("Blog", "/blog"), (d["title"], None)])

# ---------------------------------------------------------------------------
# Chantier 30 — Harch Cryptographic Intelligence & Post-Quantum Readiness
# Hub de la branche de spécialisation : statut honnête, six chantiers,
# concept Harch CryptoMap, calendrier NIST publié, charte de séparation
# recherche/commerce, critères de réussite, FAQ. Aucun fait inventé.
# ---------------------------------------------------------------------------
def render_crypto_division(loc):
    d = CR.CRYPTO[loc]; ui = C.UI[loc]
    if loc == "fr":
        cta_review = "Demander une revue de préparation"
        scan_t = "Scan TLS post-quantique — gratuit"
        scan_d = ("Un point de terminaison, une poignée de main, un verdict NIST IR 8547 — "
                  "l'entrée de gamme du funnel : voyez où se situe votre certificat.")
        review_t = "Revue de préparation post-quantique"
        review_d = ("L'engagement à périmètre défini qui transforme le calendrier "
                    "NIST en un plan priorisé pour votre parc.")
        contact_d = "Décrivez votre environnement et vos priorités de confidentialité."
        method_t = "Comment se déroulent nos engagements"
        method_d = "Cadrage, séquençage, réalisation, preuve — les cinq phases de la méthode."
        review_l = "Lire la note" ; branch_l = "La branche"
    else:
        cta_review = "Start a readiness review"
        scan_t = "Post-Quantum TLS Scan — free"
        scan_d = ("One endpoint, one handshake, one NIST IR 8547 verdict — the top of the "
                  "funnel: see where your certificate stands.")
        review_t = "Post-Quantum Readiness Review"
        review_d = ("The scoped engagement that turns the NIST schedule into a "
                    "prioritized plan for your estate.")
        contact_d = "Tell us about your environment and your confidentiality priorities."
        method_t = "How engagements run"
        method_d = "Scoping, sequencing, delivery, proof — the five phases of the method."
        review_l = "Read the note" ; branch_l = "The branch"
    body = hero(loc, d["eyebrow"], d["title"], d["claim"],
                u(loc, "/services/pqc-readiness"), cta_review,
                u(loc, "/contact"), ui["buttons"]["contact"], scene="night")
    # — bandeau de statut honnête (convention du programme)
    body += ('<section class="section status-band" aria-label="%s">'
             '<div class="container"><div class="status-in">'
             '<span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div>'
             '</div></div></section>') % (
        esc(d["status_k"]), esc(d["status_k"]), esc(d["status_t"]), esc(d["status_d"]))
    # — pourquoi maintenant (prose) — convention du site : h2 nu, pas d'eyebrow
    body += ('<section class="section reveal prose-sec"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>'
             '<div class="prose"><p>%s</p><p>%s</p></div></div></section>') % (
        esc(d["why_t"]), esc(d["why_p1"]), esc(d["why_p2"]))
    # — les six chantiers de la branche (cartes numérotées 01-06)
    axes_cells = []
    for i, (t, x) in enumerate(d["axes"]):
        axes_cells.append(
            '<article class="card"><span class="card-ico">%s</span>'
            '<h3><span class="crypto-n" aria-hidden="true">%02d</span>%s</h3><p>%s</p></article>' % (
                T.icon(T.SECTION_ICON[i % len(T.SECTION_ICON)]), i + 1, esc(t), esc(x)))
    body += section(d["axes_t"], '<div class="grid cards">%s</div>' % "".join(axes_cells),
                    sub=d["axes_s"])
    # — Harch CryptoMap : concept produit interne
    body += ('<section class="section reveal alt"><div class="container">'
             '<div class="section-head"><h2>%s</h2>'
             '<p class="lede"><span class="badge badge--acc">%s</span></p></div>'
             '<div class="prose"><p>%s</p></div>%s</div></section>') % (
        esc(d["map_t"]), esc(d["map_s"]),
        esc(d["map_intro"]), list_block(d["map_qs"]))
    body += section(d["map_scope_t"], list_block(d["map_scope"]))
    # — l'écosystème de la branche (chantier 32) : dépôts dédiés, statuts
    # réels, liens externes. Cartes du système de design + badge d'état,
    # note d'honnêteté dans la même section (rythme alt/plain conservé).
    eco_cells = []
    for href, name, role, status, st_class in d["eco_items"]:
        eco_cells.append(
            '<a class="card card-link" href="%s" target="_blank" rel="noopener">'
            '<span class="card-ico">%s</span><h3>%s</h3><p>%s</p>'
            '<p class="eco-st-row"><span class="badge badge--acc eco-st eco-st--%s">%s</span></p>'
            '<span class="card-more" aria-hidden="true">↗</span></a>'
            % (esc(href), T.icon(T.SECTION_ICON[len(eco_cells) % len(T.SECTION_ICON)]),
               esc(name), esc(role), esc(st_class), esc(status)))
    # Chantier 33 (QA live) : 4 cartes — la grille 3 colonnes laissait la
    # rangée 2 orpheline (3+1, mesuré en production). Passage en 2×2
    # (.cards-2 existant, ≥1050px ; 1 colonne en mobile conservée) + badges
    # d'état alignés sur la même ligne de base malgré les descriptions de
    # longueurs différentes (.eco-st-row = margin-top:auto en flex column).
    body += section(d["eco_t"],
                    '<div class="grid cards cards-2">%s</div>'
                    '<p class="eco-note">%s</p>' % ("".join(eco_cells), esc(d["eco_note"])),
                    sub=d["eco_s"])
    # — calendrier publié (références publiques uniquement)
    body += section(d["tl_t"], list_block(["%s — %s" % (t, x) for t, x in d["timeline"]]),
                    cls="alt", sub=d["tl_s"])
    # — charte de séparation recherche / commerce
    body += ('<section class="section reveal prose-sec"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>'
             '<div class="prose"><p>%s</p></div>%s</div></section>') % (
        esc(d["sep_t"]), esc(d["sep_p"]), list_block(d["sep_rules"]))
    # — critères de réussite (liste numérotée 01-07, chacun avec son état
    # réel — chantier 31 : la checklist publique devient traçable)
    crit_lis = "".join(
        '<li><span class="num">%02d</span><p>'
        '<span class="badge badge--acc crit-st">%s</span>%s</p></li>'
        % (i + 1, esc(st), esc(x)) for i, (st, x) in enumerate(d["criteria"]))
    body += section(d["crit_t"], '<ol class="use-list">%s</ol>' % crit_lis, sub=d["crit_s"])
    # — engager la branche
    engage = [
        (u(loc, "/pqc-scan"), scan_t, scan_d),
        (u(loc, "/services/pqc-readiness"), review_t, review_d),
        (u(loc, "/contact"), ui["buttons"]["contact"], contact_d),
        (u(loc, "/method"), method_t, method_d),
    ]
    body += section(d["engage_t"], link_cards(engage), cls="alt", sub=d["engage_s"])
    # — FAQ + JSON-LD
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    _ld = [{"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}}
                           for q, a in d["faq"]]}]
    # — références associées : définitions du glossaire + notes de la branche
    rel = []
    for gs in ("post-quantum-cryptography", "cryptographic-agility", "nist-ir-8547"):
        g = build_site.GBY.get(gs)
        if g:
            rel.append((u(loc, "/resources/glossary/" + gs), g[loc]["term"], g[loc]["definition"]))
    for pslug in ("nist-ir-8547-what-changes", "cryptographic-inventory-where-rsa-hides"):
        p = next((p for p in SEC.POSTS if p["slug"] == pslug), None)
        if p:
            rel.append((u(loc, "/blog/" + pslug), p[loc]["title"], p[loc]["claim"]))
    body += section(d["related_t"], link_cards(rel), cls="alt")
    # JSON-LD sérialisé via le helper du build de base (str(dict) Python
    # produirait des quotes simples → JSON invalide).
    return page(loc, "/crypto-intelligence", d["title"] + BRAND_TAIL[loc],
                d["meta_desc"], body, [(d["title"], None)], ld=build_site._ld_jsonld(_ld))

# ---------------------------------------------------------------------------
# Build v4 pages
# ---------------------------------------------------------------------------
new_entries = []
for loc in ("en", "fr"):
    W("%s/pricing.html" % loc, render_pricing(loc)); new_entries.append(("/pricing", "0.9"))
    W("%s/support.html" % loc, render_support(loc)); new_entries.append(("/support", "0.8"))
    W("%s/compliance.html" % loc, render_compliance(loc)); new_entries.append(("/compliance", "0.8"))
    W("%s/blog.html" % loc, render_blog_hub(loc)); new_entries.append(("/blog", "0.8"))
    for p in SEC.POSTS:
        W("%s/blog/%s.html" % (loc, p["slug"]), render_blog_post(loc, p))
        new_entries.append(("/blog/" + p["slug"], "0.6"))
    # Chantier 30 : hub de la branche Cryptographic Intelligence
    W("%s/crypto-intelligence.html" % loc, render_crypto_division(loc))
    new_entries.append(("/crypto-intelligence", "0.8"))
    # Chantier 35 : offre d'évaluation PQC à tarif fixe
    W("%s/pqc-assessment.html" % loc, render_pqc_offer(loc))
    new_entries.append(("/pqc-assessment", "0.9"))
    # Chantier 36 : scan TLS gratuit (funnel d'entrée)
    W("%s/pqc-scan.html" % loc, render_pqc_scan(loc))
    new_entries.append(("/pqc-scan", "1.0"))

# ---------------------------------------------------------------------------
# Chantier 54 (reconstruction, session 11) : centre de connaissances
# post-quantique — hub + pages, écrit après les pages v4 de base.
# ---------------------------------------------------------------------------
new_entries += build_pqc.build()

# ---------------------------------------------------------------------------
# v8: site search index — scan built pages, extract title + description
# ---------------------------------------------------------------------------
SECTION_LABEL = {
    "fr": {"products": "Produits", "solutions": "Solutions", "services": "Services",
           "industries": "Secteurs", "resources": "Ressources", "blog": "Blog",
           "partners": "Partenaires", "company": "Entreprise", "home": "Accueil",
           "crypto-intelligence": "Intelligence cryptographique",
           "pqc-assessment": "Offre", "pqc": "Préparation post-quantique"},
    "en": {"products": "Products", "solutions": "Solutions", "services": "Services",
           "industries": "Industries", "resources": "Resources", "blog": "Blog",
           "partners": "Partners", "company": "Company", "home": "Home",
           "crypto-intelligence": "Cryptographic Intelligence",
           "pqc-assessment": "Offer", "pqc": "Post-Quantum Readiness"},
}

def _build_search_index():
    import re as _re
    items = []
    for loc in ("en", "fr"):
        base = os.path.join(OUT, loc)
        for root, _dirs, files in os.walk(base):
            for fn in files:
                if not fn.endswith(".html"):
                    continue
                full = os.path.join(root, fn)
                rel = os.path.relpath(full, base)[:-5]  # strip .html
                url = "/%s/%s" % (loc, rel) if rel != "index" else "/%s/" % loc
                try:
                    with open(full, encoding="utf-8") as f:
                        doc = f.read(30000)
                except OSError:
                    continue
                mt = _re.search(r"<title>(.*?)</title>", doc, _re.S)
                md = _re.search(r'<meta name="description" content="(.*?)"', doc, _re.S)
                import html as _html
                title = _html.unescape((mt.group(1) if mt else fn)).replace(" | Harch Security", "")
                desc = _html.unescape(md.group(1)) if md else ""
                # section key from first URL segment
                first = rel.split(os.sep)[0] if os.sep in rel else ""
                key = first if first in SECTION_LABEL[loc] else ""
                if rel == "index":
                    key = "home"
                elif not key:
                    key = "company"
                sec = SECTION_LABEL[loc].get(key, "Page")
                items.append({"t": title, "d": desc[:150], "u": url, "s": sec, "l": loc})
    return items

_search = _build_search_index()
os.makedirs(os.path.join(OUT, "assets", "js"), exist_ok=True)
with open(os.path.join(OUT, "assets", "js", "search-index.json"), "w", encoding="utf-8") as f:
    json.dump(_search, f, ensure_ascii=False, separators=(",", ":"))
print("Search index: %d entries" % len(_search))

# ---------------------------------------------------------------------------
# Update sitemap: insert new URLs before </urlset>
# Chantier 34+ (audit 2026-12-04) : la boucle d'écriture ci-dessus itère sur
# (en, fr) et enregistre chaque chemin DEUX fois (une par locale) alors que
# les chemins sont indépendants de la locale — l'émission sitemap (qui
# re-boucle sur les deux locales) doublait chaque URL v4. Déduplication par
# chemin, comme le fait build_site.main() sur ses propres entrées.
# ---------------------------------------------------------------------------
_seen = {}
for _p, _pr in new_entries:
    _seen.setdefault(_p, _pr)
new_entries = sorted(_seen.items())

sm_path = os.path.join(OUT, "sitemap.xml")
with open(sm_path, encoding="utf-8") as f:
    sm = f.read()

lines = []
for path, prio in new_entries:
    en = T.page_url("en", path); fr = T.page_url("fr", path)
    for loc in ("en", "fr"):
        lines.append(" <url>")
        lines.append("  <loc>%s</loc>" % (en if loc == "en" else fr))
        lines.append('  <xhtml:link rel="alternate" hreflang="en" href="%s"/>' % en)
        lines.append('  <xhtml:link rel="alternate" hreflang="fr" href="%s"/>' % fr)
        lines.append('  <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % en)
        lines.append("  <lastmod>%s</lastmod>" % build_site.TODAY)
        lines.append("  <changefreq>weekly</changefreq>")
        lines.append("  <priority>%s</priority>" % prio)
        lines.append(" </url>")

if lines:
    sm = sm.replace("</urlset>", "\n".join(lines) + "\n</urlset>")

with open(sm_path, "w", encoding="utf-8") as f:
    f.write(sm)

print("v4 build complete: %d new pages + sitemap updated" % (len(new_entries) * 2))
