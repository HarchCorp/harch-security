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
# Chantier 106 (reprise post-reset) : les 14 modules de contenu canonique vivent
# dans content/ (relocalisés verbatim par le reset 2026-12-11). On les importe
# depuis là — aucune duplication des sources de contenu.
CONTENT = os.path.abspath(os.path.join(BASE, "..", "..", "..", "content"))
sys.path.insert(0, CONTENT)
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
from template import (esc, u, page, hero, hero_tool, section, cards,
                      list_block, faq, link_cards, icon)
import site_data_core as C
import site_data_sections as SEC
import site_data_crypto as CR
import site_data_offers as OFF
import site_data_scan as SCAN
import build_pqc  # Chantier 54 (reconstruction) — centre de connaissances PQC
import build_modules as MODULES  # Chantier 84 — modules M1–M4 (v25-modules.md)
import build_a2z  # Chantier 111-B — pages structurelles A→Z (trust, docs, status…)
import build_account as ACCOUNT   # Chantier 118 — le Compte Recensement (A→Z du cycle de vie)
import build_pqc_index as PQCIDX  # Chantier 118 — l'Index PQC mesuré + profils d'hôtes
import build_compare as COMPARE   # Chantier 120 — les 3 comparaisons programmatiques (EN/FR)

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
    # ---- scan form (no-JS fallback: plain POST to the API endpoint)
    # Chantier 41 : mode « parc » — jusqu'à 5 hôtes scannés séquentiellement
    # côté client, synthèse agrégée + export CSV + rapport de parc.
    # Chantier 84 (v25 Outil, audit §3.2.4) : le formulaire remonte DANS le
    # hero — le tunnel commence au viewport 1 ; « Scan » = ACIDE primaire,
    # « Learn more » devient lien tertiaire sous le formulaire.
    form = (
        '<form class="scan-form" method="GET" action="/api/scan" data-scan-form>'
        '<div class="scan-mode" role="group">'
        '<button type="button" class="scan-mode-btn is-on" data-scan-mode="single">%s</button>'
        '<button type="button" class="scan-mode-btn" data-scan-mode="multi">%s</button>'
        '</div>'
        '<label class="scan-label" for="scan-host">%s</label>'
        '<div class="scan-row">'
        '<input id="scan-host" name="host" type="text" inputmode="url" autocomplete="off" '
        'spellcheck="false" placeholder="%s" required pattern="[A-Za-z0-9.\\-]+[A-Za-z0-9]" '
        'title="%s" aria-describedby="scan-note">'
        '<button class="btn btn-acid btn-lg" type="submit" data-scan-btn><span>%s</span></button>'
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
    # v25 Outil : le formulaire vit DANS le hero (viewport 1), les résultats
    # s'affichent sous lui — l'ancienne section #scan séparée disparaît.
    # CHANTIER 123 : la mémoire courte du scanner — le conteneur des scans
    # récents de CE navigateur (rempli par le JS, caché quand vide). Il vit
    # sous les résultats : le retour anonyme retrouve ses mesures passées.
    tool = ('<div class="scan-wrap scan-wrap--hero">%s'
            '<div class="scan-results" data-scan-results hidden></div>'
            '<div class="scan-recent" data-scan-recent hidden></div></div>') % form
    # CHANTIER 119 (lentille CISO) — la charte du scan remplit la moitié
    # droite du hero : l'audit VLM live comptait ~55% d'espace mort et
    # « zero trust scaffolding » à côté du formulaire. Chaque ligne est
    # VRAIE et vérifiable : la charte figure déjà sur cette page (section
    # « What this scan is — and is not »), la fonction de scan est dans le
    # dépôt public (api/scan.py : log_message supprimé, Cache-Control
    # no-store), et l'absence de compte est le produit lui-même.
    if loc == "fr":
        ch_t = "Ce qui arrive à votre nom d'hôte"
        ch_rows = [
            ("Une seule poignée de main TLS", "le certificat et les paramètres que votre point de terminaison annonce déjà"),
            ("Aucun sondage, aucun test", "aucune tentative d'affaiblir un mécanisme"),
            ("Rien n'est stocké ni journalisé", "le code de la fonction de scan est public, et il ne garde rien"),
            ("Aucun compte requis", "sauver votre parc est facultatif, gratuit — et reste dans votre navigateur"),
        ]
        ch_f = "La charte complète figure sur cette page — le code du scan vit dans notre dépôt public."
    else:
        ch_t = "What happens to your hostname"
        ch_rows = [
            ("One TLS handshake", "the certificate and parameters your endpoint already announces"),
            ("No probing, no testing", "no attempt to weaken any cryptographic mechanism"),
            ("Nothing stored, nothing logged", "the scan function's code is public — and it keeps nothing"),
            ("No account required", "saving your estate is optional, free — and stays in your browser"),
        ]
        ch_f = "The full charter is on this page — the scan code lives in our public repository."
    _rows = "".join(
        '<div class="ch-row"><span class="ch-dot" aria-hidden="true"></span>'
        '<span class="ch-name">%s</span><span class="ch-meta">%s</span></div>' % (
            esc(n_), esc(m_)) for n_, m_ in ch_rows)
    charter = ('<div class="scan-charter"><div class="ch-chrome">'
               '<span class="ch-title">%s</span></div>'
               '<div class="ch-body">%s</div>'
               '<p class="ch-foot">%s</p></div>') % (esc(ch_t), _rows, esc(ch_f))
    body = hero_tool(loc, d["eyebrow"], d["title"], d["claim"], tool,
                     u(loc, "/products/post-quantum-scanner"),
                     ("How this scanner works" if loc == "en" else "Comment ce scanner fonctionne"),
                     scene="sahara", art=charter)
    # CHANTIER 87 — pédagogie des verdicts : chaque badge du rapport
    # s'explique DANS la page (v26-verdict, dépliable), et le scan dit ce
    # qu'il ne voit pas → les instruments M1/M5 comblent. Conversion par
    # la confiance, pas par la peur.
    if loc == "fr":
        ped_t = "Lire un verdict"
        ped_s = "les trois badges du rapport, expliqués — cliquez"
        verdicts = [
            ("quantum-vulnerable",
             "La couche annoncée utilise un mécanisme à clé publique que NIST IR 8547 déprécie après 2030 et interdit après 2035. « Harvest now, decrypt later » s'applique à chaque poignée enregistrée depuis aujourd'hui — la fuite serait rétroactive.",
             "scan-badge scan-badge--qv"),
            ("no migration pressure",
             "Pour CETTE couche du point scanné, aucun mécanisme vulnérable au quantique identifié. Une surface, pas un patrimoine : le code, les clés SSH, les services internes et la chaîne de certification restent à inventorier.",
             "scan-badge scan-badge--ok"),
            ("no verdict",
             "Aucun algorithme observé sur cette couche — le scan ne devine pas : aucune classification n'est émise au lieu d'une affirmation approximative.",
             "scan-badge scan-badge--na"),
        ]
        unseen_t = "Ce que ce scan ne voit pas"
        unseen_d = ("Une poignée TLS n'est qu'une surface. Le code embarqué, les clés SSH, "
                    "les services internes, les dépendances tierces, le firmware — "
                    "l'inventaire complet vit dans le CBOM. L'explorateur M1 en montre un, "
                    "sur les données réelles du laboratoire.")
        unseen_b = "Ouvrir l'explorateur CBOM"
        teach_l = "Comprendre les verdicts avant de scanner"
    else:
        ped_t = "Reading a verdict"
        ped_s = "the three report badges, explained — click to open"
        verdicts = [
            ("quantum-vulnerable",
             "The announced layer uses a public-key mechanism that NIST IR 8547 deprecates after 2030 and disallows after 2035. Harvest-now-decrypt-later applies to every recorded handshake from today — the leak would be retroactive.",
             "scan-badge scan-badge--qv"),
            ("no migration pressure",
             "For THIS layer of the scanned endpoint, no quantum-vulnerable mechanism identified. One surface, not an estate: code, SSH keys, internal services and the CA chain still need inventorying.",
             "scan-badge scan-badge--ok"),
            ("no verdict",
             "No algorithm observed on this layer — the scan does not guess: no classification is issued rather than an approximate claim.",
             "scan-badge scan-badge--na"),
        ]
        unseen_t = "What this scan does not see"
        unseen_d = ("A TLS handshake is one surface. Embedded code, SSH keys, internal "
                    "services, third-party dependencies, firmware — the full inventory "
                    "lives in the CBOM. The M1 explorer shows one, on the real "
                    "laboratory data.")
        unseen_b = "Open the CBOM explorer"
        teach_l = "Understand the verdicts before you scan"
    ped_html = ('<section class="section reveal v26-r"><div class="container">'
                '<div class="section-head"><h2>%s</h2><p class="lede">%s</p></div>'
                '<div class="grid cards">%s</div></div></section>') % (
        esc(ped_t), esc(ped_s),
        "".join('<div class="v26-verdict"><div class="v26-verdict__head">'
                '<span class="%s">%s</span>'
                '<p class="v26-verdict__q">%s</p>'
                '<button class="v26-verdict__tgl" type="button" aria-expanded="false" '
                'aria-label="%s"></button></div>'
                '<div class="v26-verdict__body">%s</div></div>' % (
                    badge, esc(badge_l),
                    esc(("Why this classification?" if loc == "en"
                         else "Pourquoi cette classification ?")),
                    esc(badge_l if loc == "en" else badge_l),
                    esc(desc))
                for badge_l, desc, badge in verdicts))
    body += ped_html
    # — l'honnêteté comme conversion : ce que le scan NE voit pas → M1
    unseen_html = ('<section class="section reveal alt"><div class="container">'
                   '<div class="v26-aside"><h3>%s</h3><p>%s</p>'
                   '<a class="btn btn-outline btn-sm" href="%s"><span>%s</span></a>'
                   '</div></div></section>') % (
        esc(unseen_t), esc(unseen_d), u(loc, "/platform"), esc(unseen_b))
    body += unseen_html
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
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
    # Chantier 71 : croisement outil ↔ produit — la page outil pointe vers la
    # page produit (fonctionnement, données, limites de CE scanner).
    prod_l = "How this scanner works" if loc == "en" else "Comment ce scanner fonctionne"
    cta += ('<div class="offer-strip offer-strip--sub"><div>'
            '<p class="offer-d">%s</p></div>'
            '<a class="btn btn-outline" href="%s"><span>%s</span></a></div>') % (
        esc("What this tool is, for whom, its data policy and its limits — the product page."
            if loc == "en" else
            "Ce qu'est cet outil, pour qui, sa politique de données et ses limites — la page produit."),
        u(loc, "/products/post-quantum-scanner"), esc(prod_l))
    # CHANTIER 120 — liens croisés vers les comparaisons (maillage interne : la
    # page outil à forte autorité injecte de l'équité vers les pages comparaison).
    if loc == "en":
        cmp_d = ("Comparing TLS checkers? We published the matrix — one documented fact per "
                 "cell, sources linked:")
        cmp_l = [("SSL Labs alternatives", "/compare/ssl-labs-alternatives"),
                 ("Post-quantum readiness checkers", "/compare/pqc-readiness-checkers"),
                 ("TLS and SSL checkers compared", "/compare/tls-ssl-checkers")]
    else:
        cmp_d = ("Vous comparez les vérificateurs TLS ? Nous avons publié la matrice — un fait "
                 "documenté par cellule, sources liées :")
        # CHANTIER 122 (fix audit) : les pages comparaison sont publiées aux
        # slugs EN dans les DEUX locales (build_compare.py — sitemap, canoniques
        # et fichiers s'accordent) ; les libellés restent français, seules les
        # cibles passent aux URLs réellement servies (3 liens morts en FR).
        cmp_l = [("Alternatives à SSL Labs", "/compare/ssl-labs-alternatives"),
                 ("Contrôles de préparation post-quantique", "/compare/pqc-readiness-checkers"),
                 ("Vérificateurs TLS et SSL comparés", "/compare/tls-ssl-checkers")]
    cmp_html = ('<div class="offer-strip offer-strip--sub"><div>'
                '<p class="offer-d">%s %s</p></div></div>') % (
        esc(cmp_d), " · ".join('<a class="text-link" href="%s">%s</a>' % (u(loc, h), esc(l)) for l, h in cmp_l))
    cta += cmp_html
    body += ('<section class="section reveal"><div class="container">%s</div></section>') % cta
    # ---- FAQ + JSON-LD
    body += section(ui["sections"]["faq"], faq(d["faq"]), cls="alt")
    _ld = [{"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}}
                           for q, a in d["faq"]]}]
    # ---- the scan client script, page-scoped (inline, tiny, no dependencies)
    scan_js = build_site._scan_client_js(loc)
    # CHANTIER 118 — SEO/GEO : titre + description branchés sur les requêtes
    # prioritaires (harch-seo/03 : « tls scanner », « scanner tls gratuit »),
    # + SoftwareApplication (price 0 — ce que les assistants extraient).
    if loc == "en":
        seo_title = "Free TLS scanner — post-quantum readiness check" + BRAND_TAIL[loc]
        seo_desc = ("Free no-signup TLS scanner: check any public host's certificate "
                    "expiry, algorithms and post-quantum readiness against the NIST "
                    "IR 8547 schedule — live, one handshake, nothing stored.")
    else:
        seo_title = "Scanner TLS gratuit — vérification post-quantique" + BRAND_TAIL[loc]
        seo_desc = ("Scanner TLS gratuit sans inscription : vérifiez l'expiration du "
                    "certificat de n'importe quel hôte public, ses algorithmes et sa "
                    "préparation post-quantique au calendrier NIST IR 8547 — en direct, "
                    "une poignée, rien n'est stocké.")
    _ld_sw = {"@context": "https://schema.org", "@type": "SoftwareApplication",
              "name": ("Harch Security Post-Quantum TLS Scanner" if loc == "en" else
                       "Scanner TLS post-quantique Harch Security"),
              "applicationCategory": "SecurityApplication", "operatingSystem": "Web",
              "url": "https://harchsecurity.tech%s" % u(loc, "/pqc-scan"),
              "description": seo_desc,
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
              "isAccessibleForFree": True,
              "publisher": {"@type": "Organization", "name": "Harch Security",
                            "url": "https://harchsecurity.tech"}}
    _ld.append(_ld_sw)
    # CHANTIER 118 — fil d'Ariane corrigé : « Home / Post-quantique / Scan »
    # (l'ancien « Home / Pricing » sur une page gratuite : contradiction lue
    # par l'audit VLM du 2026-12-21).
    return page(loc, "/pqc-scan", seo_title,
                cut(seo_desc),
                body, [(C.UI[loc]["nav"]["post_quantum"], "/pqc"), (d["title"], None)],
                ld=build_site._ld_jsonld(_ld), scene="sahara",
                extra_script=scan_js)

def render_pricing(loc):
    d = SEC.PRICING[loc]; ui = C.UI[loc]
    eyebrow = "How to engage with us" if loc == "en" else "Comment travailler avec nous"
    models_title = "Engagement models" if loc == "en" else "Modèles d'engagement"
    # v25 (chantier 84) : la conversion des tarifs = Book the Baseline tier
    # (ACIDE) — l'offre payante, pas la démo.
    book_b = "Book the Baseline tier" if loc == "en" else "Réserver le niveau Baseline"
    # CHANTIER 115 — le premier écran d'argent : la ligne de preuve du hero
    # (l'audit VLM du parcours d'argent : un CISO ne voit AUCUN signal de
    # confiance dans le premier viewport de la page tarifs — les pages de
    # conversion de référence en affichent toutes une sous le CTA).
    _proof = (["Published fixed fees", "NIST IR 8547 · FIPS 203/204/205",
               "Reply within 1 business day", "No sales call"] if loc == "en" else
              ["Tarifs fixes publiés", "NIST IR 8547 · FIPS 203/204/205",
               "Réponse sous 1 jour ouvré", "Sans appel commercial"])
    # CHANTIER 118 — LE PREMIER VIEWPORT PRouve LES PRIX (audit VLM 2026-12-21 :
    # « PUBLISHED FIXED FEES » sans aucun chiffre au premier écran — le hero
    # plein ecran cachait la grille). La bande de prix vit DANS le hero.
    cen = OFF.CENSUS[loc]
    _baseline_price = OFF.PQC_ASSESS[loc]["tiers"][0][1]  # « €1,900 » / « 1 900 € »
    if loc == "en":
        _strip = [
            ("Scanner", "€0", "no signup, no limits — free forever"),
            ("Census account", "€0 → €9/month", "per block of 25 monitored hosts — first 5 free"),
            ("Baseline assessment", _baseline_price, "fixed fee, 3 weeks, retest included"),
        ]
    else:
        _strip = [
            ("Scanner", "0 €", "sans inscription, sans limite — gratuit pour toujours"),
            ("Compte Recensement", "0 € → 9 €/mois", "par bloc de 25 hôtes surveillés — les 5 premiers gratuits"),
            ("Évaluation Baseline", _baseline_price, "tarif fixe, 3 semaines, retest inclus"),
        ]
    _promo = ('<div class="price-strip">%s</div>' % "".join(
        '<div class="price-strip-cell"><p class="price-strip-k">%s</p>'
        '<p class="price-strip-n">%s</p><p class="price-strip-d">%s</p></div>'
        % (esc(k), esc(n), esc(x)) for k, n, x in _strip))
    # CHANTIER 119 (r2) : UN SEUL CTA au hero — « Book the Baseline tier ».
    # L'audit VLM live tenait « Request a demo » pour un co-égal qui réintroduit
    # la friction que « No sales call » promet d'absenter. La démo reste
    # disponible plus bas (estimateur + contact), pas au premier écran.
    body = hero(loc, eyebrow, d["title"], d["claim"],
                u(loc, "/contact") + "?topic=audit", book_b,
                film="1085656", primary_acid=True, proof=_proof, promo=_promo)
    # CHANTIER 115 — les trois niveaux à tarif publié montent DANS le
    # premier écran de /pricing : avant, le prix vivait dans un bandeau
    # texte sous le premier repli (audit VLM : « zero prices and zero plan
    # names in the first viewport — buyer must scroll »). Version compacte
    # de la grille de /pqc-assessment : nom, prix, périmètre, durée, CTA —
    # le détail complet (inclusions/exclusions, FAQ) reste sur la page de
    # l'offre, lié depuis chaque carte.
    tiers_t = "Published fees — pick a scope" if loc == "en" else "Tarifs publiés — choisissez un périmètre"
    tiers_s = OFF.PQC_ASSESS[loc]["vat_note"]
    tier_cells = []
    for name, price, scope, blurb, (dur, items) in OFF.PQC_ASSESS[loc]["tiers"]:
        tier_cells.append(
            '<article class="card tier-card">'
            '<p class="tier-name">%s</p>'
            '<p class="tier-price"><span>%s</span></p>'
            '<p class="tier-scope">%s</p>'
            '<p class="tier-dur">%s</p>'
            '<a class="btn btn-primary" href="%s"><span>%s</span></a>'
            '<a class="text-link" href="%s">%s</a>'
            '</article>' % (
                esc(name), esc(price), esc(scope), esc(dur),
                u(loc, "/contact") + "?topic=audit",
                esc("Book this tier" if loc == "en" else "Réserver ce niveau"),
                u(loc, "/pqc-assessment"),
                esc("Full scope and terms ↗" if loc == "en" else "Périmètre complet et modalités ↗")))
    tier_grid = '<div class="grid cards tier-grid">%s</div>' % "".join(tier_cells)
    body += section(tiers_t, tier_grid, sub=tiers_s, idattr="tiers")
    # CHANTIER 118 — LE Compte Recensement : section dédiée, ancre #census
    # (c'est ici que pointe le mur du 6e hôte — le chemin, étape 7). Prix
    # publié, privacy dite sans détour, CTA création de compte 60 s.
    cen_create_b = ("Create my Census account — 60 seconds, no credit card"
                    if loc == "en" else
                    "Créer mon Compte Recensement — 60 secondes, sans carte")
    cen_open_b = ("Open the estate dashboard" if loc == "en"
                  else "Ouvrir le tableau de bord du parc")
    inc_html = "".join('<li><b>%s</b><span>%s</span></li>' % (esc(t), esc(x))
                       for t, x in cen["includes"])
    census_html = (
        '<div class="census-band">'
        '<div class="census-left">'
        '<p class="offer-k">%s</p>'
        '<h3 class="offer-t">%s</h3>'
        '<p class="census-price">%s</p>'
        '<ul class="census-list">%s</ul>'
        '<div class="census-cta"><a class="btn btn-acid" href="%s"><span>%s</span></a>'
        '<a class="text-link" href="%s">%s</a></div>'
        '</div>'
        '<div class="census-right">'
        '<h4>%s</h4><p>%s</p>'
        '<div class="census-wall"><h4>%s</h4><p>%s</p></div>'
        '</div></div>') % (
        esc(cen["eyebrow"]), esc(cen["name"]), esc(cen["price_line"]),
        inc_html,
        u(loc, "/account"), esc(cen_create_b),
        u(loc, "/account/estate"), esc(cen_open_b),
        esc(cen["privacy_t"]), esc(cen["privacy_d"]),
        esc(cen["wall_t"]), esc(cen["wall_d"]))
    body += section(cen["name"], census_html, sub=cen["claim"], idattr="census")
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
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
def render_platform(loc):
    """Chantier 73 — manifeste de la plateforme Harch Transformation System.

    La page publique qui dit CE QUI EST en construction et CE QUI EXISTE
    aujourd'hui, module par module, avec les vraies maturités (oracle :
    le registre de transformation TSF, registry/transformation.json).
    Vérité du fondateur : jamais créer une impression de maturité
    supérieure à la réalité. Les preuves citées sont vérifiables."""
    ui = C.UI[loc]
    if loc == "en":
        eyebrow = "The platform"
        title = "Harch Transformation System"
        claim = ("One system for the whole cryptographic transformation: "
                 "discovery, inventory, risk, migration and governance — "
                 "built module by module, each labeled with what it "
                 "actually does today.")
        cta_primary = "See the assessment offer"
        cta_secondary = "Run the free scan"
        intro = ("This page is the honest manifest of our platform "
                 "program, written for the people who carry a cryptographic "
                 "migration: CIOs and CISOs of regulated enterprises, "
                 "security engineers who run the estates, and the auditors "
                 "who must verify them. Seven modules follow the lifecycle "
                 "of a real transformation engagement — from the first "
                 "authorized discovery run to continuous governance. Each "
                 "module below states what exists today, with verifiable "
                 "evidence, and what remains to build.")
        mod_t = "The seven modules"
        mods = [
            ("Harch Discovery", "Live component · in extension",
             "Finds cryptographic assets: certificates, keys, SSH, TLS endpoints — within an explicitly authorized scope only.",
             "the engine's collectors are tested end-to-end on our reference estate (19 assets); the public TLS scanner is live on this site. In engineering: source-code discovery, multi-source adapters.",
             "live"),
            ("Harch Inventory", "Live component · in extension",
             "The versioned, evidence-backed inventory — every observation carries its source, method and validation state.",
             "the engine produces inventories with provenance and a business-context register, tested end-to-end. The common data foundation now persists them: versioned, tenant-isolated, evidence-hashed — the platform's stores verified by a loss-free round-trip (19 assets, 43 dependencies) and adversarial isolation tests. In engineering: the client-facing API.",
             "live"),
            ("Harch CBOM", "In engineering",
             "The Cryptographic Bill of Materials and the dependency graph: what depends on which algorithm, and what a deprecation breaks.",
             "the dependency graph contract is frozen and tested (10 deprecation-impact chains on the reference estate); the CryptoMap application renders it. In engineering: standardized CBOM interoperability.",
             "dev"),
            ("Harch Risk Intelligence", "Live component · in extension",
             "Transparent scoring against the NIST IR 8547 deadlines — every verdict explainable, every score inspectable.",
             "the risk engine is tested end-to-end (37-entry knowledge base, parity-tested TypeScript port); it powers the scanner and the assessment offer on this site. In engineering: readiness and business-context models.",
             "live"),
            ("Harch Migration Architect", "Designed",
             "Target-state design, crypto-agility analysis, migration sequencing and program orchestration.",
             "the architecture and data contracts are defined (this program). Not yet built — no migration tooling exists yet, and we say so.",
             "designed"),
            ("Harch Governance", "Designed",
             "Continuous posture management: drift detection, exceptions, risk evolution, evidence freshness.",
             "designed. The first continuous capability is the scheduled intelligence ingestion of our research branch; cryptographic posture monitoring is not built yet.",
             "designed"),
            ("Harch Workspace", "In engineering",
             "The client and operator environment: engagements, authorizations, deliverables and approvals — the audit trail of every mission.",
             "the engagement contract (scope, authorization, deliverables) is defined and validated on our reference engagement. The workspace application is being built.",
             "dev"),
        ]
        proof_t = "How we keep this page honest"
        proof_items = [
            "Every module label on this page maps to a machine-readable registry entry with its evidence pointers — designed means designed, live means live.",
            "The public scanner and this site's QA suites (109 end-to-end checks) run against the same knowledge base as our engine — a claim you can test in 30 seconds, free, no account.",
            "What we cannot prove yet, we label as such — the five services below the platform carry their real status, not marketing maturity.",
        ]
        svc_t = "What the platform delivers"
        svc_d = "The platform serves five service offerings — the engagement lifecycle, not a tool catalog."
        services = [
            ("PQC Exposure & Discovery", "Discover and document your cryptographic exposure within an authorized scope.", "/pqc-assessment"),
            ("PQC Readiness Assessment", "Evaluate what your estate means against the 2030/2035 deadlines — scored, ranked, justified.", "/pqc-assessment"),
            ("PQC Migration Architecture", "Design the target state and the dependency-aware roadmap. In program.", "/services"),
            ("PQC Migration Program", "Execute an authorized migration with controlled work packages and validation evidence. In program.", "/services"),
            ("Cryptographic Posture Management", "Keep visibility after the first engagement: drift, exceptions, risk evolution. In program.", "/services"),
        ]
        eng_t = "The engagement lifecycle"
        eng_steps = [
            "Engagement and written authorization — scope first, always.",
            "Discovery runs within the authorized scope, each source declaring its limits.",
            "Evidence preserved; inventory built with provenance on every observation.",
            "Risk assessed transparently; business context attached; priorities ranked.",
            "Target architecture and roadmap designed; decisions recorded.",
            "Migration program executed with approvals and validation evidence.",
            "Governance continues — posture, drift, exceptions, risk evolution.",
        ]
        honest_t = "Status of this program"
        honest_d = ("The Transformation System program is in active "
                    "engineering. The modules labeled live are running and "
                    "tested today; the others are being built in a public, "
                    "traceable program. We do not sell what does not exist.")
        meta_d = ("The Harch Transformation System: seven modules for "
                  "cryptographic discovery, inventory, CBOM, risk, migration "
                  "and governance — each labeled with its real maturity.")
    else:
        eyebrow = "La plateforme"
        title = "Harch Transformation System"
        claim = ("Un seul système pour toute la transformation "
                 "cryptographique : découverte, inventaire, risque, "
                 "migration et gouvernance — construit module par module, "
                 "chacun étiqueté avec ce qu'il fait réellement aujourd'hui.")
        cta_primary = "Voir l'offre d'évaluation"
        cta_secondary = "Lancer le scan gratuit"
        intro = ("Cette page est le manifeste honnête de notre programme de "
                 "plateforme, écrite pour celles et ceux qui portent une "
                 "migration cryptographique : DSI et RSSI d'entreprises "
                 "régulées, ingénieurs sécurité qui opèrent les patrimoines, "
                 "et auditeurs qui doivent les vérifier. Sept modules suivent "
                 "le cycle de vie d'une véritable mission de transformation — "
                 "de la première découverte autorisée à la gouvernance "
                 "continue. Chaque module indique ce qui existe aujourd'hui, "
                 "preuve vérifiable à l'appui, et ce qui reste à construire.")
        mod_t = "Les sept modules"
        mods = [
            ("Harch Discovery", "Composant en ligne · en extension",
             "Trouve les actifs cryptographiques : certificats, clés, SSH, points TLS — dans un périmètre explicitement autorisé seulement.",
             "les collecteurs du moteur sont testés de bout en bout sur notre patrimoine de référence (19 actifs) ; le scanner TLS public est en ligne sur ce site. En ingénierie : découverte de code source, adaptateurs multi-sources.",
             "live"),
            ("Harch Inventory", "Composant en ligne · en extension",
             "L'inventaire versionné et prouvé — chaque observation porte sa source, sa méthode et son état de validation.",
             "le moteur produit des inventaires avec provenance et un registre de contexte métier, testés de bout en bout. La fondation de données commune les persiste désormais : versionnés, isolés par organisation, preuves hachées — vérifié par un aller-retour sans perte (19 actifs, 43 dépendances) et des tests d'isolation adversariaux. En ingénierie : l'API côté client.",
             "live"),
            ("Harch CBOM", "En ingénierie",
             "La CBOM et le graphe de dépendances : ce qui dépend de quel algorithme, et ce qu'une dépréciation casse.",
             "le contrat du graphe de dépendances est gelé et testé (10 chaînes d'impact de dépréciation sur le patrimoine de référence) ; l'application CryptoMap le rend visible. En ingénierie : interopérabilité CBOM standardisée.",
             "dev"),
            ("Harch Risk Intelligence", "Composant en ligne · en extension",
             "La notation transparente contre les échéances NIST IR 8547 — chaque verdict explicable, chaque score inspectable.",
             "le moteur de risque est testé de bout en bout (base de connaissance de 37 entrées, port TypeScript testé en parité) ; il alimente le scanner et l'offre d'évaluation de ce site. En ingénierie : modèles de préparation et de contexte métier.",
             "live"),
            ("Harch Migration Architect", "Conçu",
             "Architecture cible, analyse de crypto-agilité, séquençage de migration et orchestration des programmes.",
             "l'architecture et les contrats de données sont définis (ce programme). Pas encore construit — aucun outil de migration n'existe à ce jour, et nous le disons.",
             "designed"),
            ("Harch Governance", "Conçu",
             "La gestion continue de la posture : dérive, exceptions, évolution du risque, fraîcheur des preuves.",
             "conçu. La première capacité continue est l'ingestion planifiée de notre branche de recherche ; la surveillance de posture cryptographique n'est pas construite.",
             "designed"),
            ("Harch Workspace", "En ingénierie",
             "L'environnement client et opérateur : missions, autorisations, livrables et approbations — la piste d'audit de chaque engagement.",
             "le contrat d'engagement (périmètre, autorisation, livrables) est défini et validé sur notre engagement de référence. L'application workspace est en construction.",
             "dev"),
        ]
        proof_t = "Comment cette page reste honnête"
        proof_items = [
            "Chaque étiquette de module renvoie à une entrée de registre lisible par machine avec ses preuves — conçu signifie conçu, en ligne signifie en ligne.",
            "Le scanner public et les suites QA de ce site (109 vérifications de bout en bout) tournent sur la même base de connaissance que notre moteur — une affirmation testable en 30 secondes, gratuitement, sans compte.",
            "Ce que nous ne pouvons pas encore prouver est étiqueté comme tel — les cinq services sous la plateforme portent leur statut réel, pas une maturité marketing.",
        ]
        svc_t = "Ce que la plateforme délivre"
        svc_d = "La plateforme sert cinq offres — le cycle de vie de la mission, pas un catalogue d'outils."
        services = [
            ("Exposition & découverte PQC", "Découvrir et documenter votre exposition cryptographique dans un périmètre autorisé.", "/pqc-assessment"),
            ("Évaluation de préparation PQC", "Évaluer ce que votre patrimoine signifie face aux échéances 2030/2035 — noté, classé, justifié.", "/pqc-assessment"),
            ("Architecture de migration PQC", "Concevoir l'état cible et la feuille de route dépendance-aware. En programme.", "/services"),
            ("Programme de migration PQC", "Exécuter une migration autorisée avec lots de travail contrôlés et preuves de validation. En programme.", "/services"),
            ("Gestion de posture cryptographique", "Conserver la visibilité après la première mission : dérive, exceptions, évolution du risque. En programme.", "/services"),
        ]
        eng_t = "Le cycle de vie d'une mission"
        eng_steps = [
            "Engagement et autorisation écrite — le périmètre d'abord, toujours.",
            "La découverte s'exécute dans le périmètre autorisé, chaque source déclarant ses limites.",
            "Preuves conservées ; inventaire construit avec provenance sur chaque observation.",
            "Risque évalué transparentement ; contexte métier attaché ; priorités classées.",
            "Architecture cible et feuille de route conçues ; décisions consignées.",
            "Programme de migration exécuté avec approbations et preuves de validation.",
            "La gouvernance continue — posture, dérive, exceptions, évolution du risque.",
        ]
        honest_t = "Statut de ce programme"
        honest_d = ("Le programme Transformation System est en ingénierie "
                    "active. Les modules étiquetés en ligne tournent et sont "
                    "testés aujourd'hui ; les autres se construisent dans un "
                    "programme public et traçable. Nous ne vendons pas ce "
                    "qui n'existe pas.")
        meta_d = ("Le Harch Transformation System : sept modules pour la "
                  "découverte, l'inventaire, la CBOM, le risque, la migration "
                  "et la gouvernance cryptographiques — chacun étiqueté de sa "
                  "maturité réelle.")
    # hero
    body = hero(loc, eyebrow, title, claim,
                u(loc, "/pqc-assessment"), cta_primary,
                u(loc, "/pqc-scan"), cta_secondary, scene="void",
                art=build_site.media_plate("platform-hero.jpg", ratio="8/4.6", loc=loc),
                primary_acid=True)  # v25 : la vitrine plateforme convertit vers l'assessment (ACIDE)
    body += ('<section class="section prose-sec"><div class="container">'
             '<div class="prose"><p>%s</p></div></div></section>' % esc(intro))
    # les 7 modules — RANGÉES (chantier 76 : « une liste de modules = un tableau
    # à lignes » — v24/direction-68 ; ferme la dette « 7e carte orpheline +
    # monotonie de grille » du 75 §7). Contenu strictement inchangé.
    # CHANTIER 91 PHASE 4 — la rangée index « /0.1 » (référence Palantir
    # « Our Software » : photos fondateur 4–6) : chaque module devient une
    # bande filet-1px numérotée en mono, nom display géant, badge de maturité
    # réelle, corps sous le nom. Interactions : la bande est un <button>
    # dépliable (l'état « Today » se replie, clavier + ARIA complet), sans
    # JS la rangée reste lisible en replié-ouvert (détails HTML natif).
    badges = {"live": ("Live now" if loc == "en" else "En ligne", "badge-live"),
              "dev": ("In engineering" if loc == "en" else "En ingénierie", "badge-dev"),
              "designed": ("Designed" if loc == "en" else "Conçu", "badge-designed")}
    if loc == "en":
        idx_lbl = "Module"
        today_lbl = "Today:"
    else:
        idx_lbl = "Module"
        today_lbl = "Aujourd'hui :"
    mod_rows = []
    for i, (name, status, what, today, st) in enumerate(mods):
        b = badges[st]
        mod_rows.append(
            '<details class="pmod-row" data-pmod-row>'
            '<summary class="pmod-row-sum">'
            '<span class="pmod-idx" aria-hidden="true">/%d.%d</span>' % (0, i + 1) +
            '<span class="pmod-main">'
            '<span class="pmod-name">%s</span>' % esc(name) +
            '<span class="pmod-what">%s</span>' % esc(what) +
            '</span>'
            '<span class="pmod-side">'
            '<span class="platform-badge %s">%s</span>' % (b[1], esc(b[0])) +
            '<span class="pmod-state" data-pmod-open>%s</span>'
            '<span class="pmod-state" data-pmod-closed>%s</span>' % (
                esc("−" if loc == "en" else "−"), esc("+" if loc == "en" else "+")) +
            '</span>'
            '</summary>'
            '<div class="pmod-body">'
            '<p class="platform-today"><b>%s</b> %s</p>' % (esc(today_lbl), esc(today)) +
            '</div></details>')
    mod_rows_str = "".join(mod_rows)
    body += section(mod_t, '<div class="platform-modules">%s</div>' % mod_rows_str)
    # — v25 (chantier 84) : la chaîne stratifiée 77→81 + les modules M1–M4
    # ancrés sur les ARTEFACTS RÉELS harch-tsf figés à la build (empreintes
    # sha256 vérifiées par build_modules.load — un écart d'octet refuse le
    # build). M1/M2 interactifs (P1), M3/M4 préversions statiques (P2).
    chain_t = ("The stratified chain — 77 to 81" if loc == "en"
               else "La chaîne stratifiée — 77 à 81")
    modules_t = ("The modules — walk the real artifacts" if loc == "en"
                 else "Les modules — parcourir les artefacts réels")
    specs_t = ("The lab dataset — dated, sourced" if loc == "en"
               else "Le dataset de laboratoire — daté, sourcé")
    body += section(chain_t, MODULES.render_chain(loc), cls="alt")
    body += section(modules_t,
                    MODULES.render_m1(loc) + MODULES.render_m2(loc)
                    + MODULES.render_m3(loc) + MODULES.render_m4(loc))
    body += section(specs_t, MODULES.render_specs(loc), cls="alt")
    # cycle de vie de la mission
    body += section(eng_t, list_block(eng_steps, numbered=True), cls="alt")
    # Chantier 76 : CTA intermédiaire — le scan gratuit (l'unique chemin d'argent
    # du site) au milieu d'une page de ~6 écrans (retour VLM : trou de conversion).
    if loc == "en":
        cta_mid_k = "Free · no account"
        cta_mid_t = "Test the engine on a real endpoint"
        cta_mid_d = ("The public TLS scanner runs on the same knowledge base as the "
                     "modules above — one handshake, two layers judged, a report you keep.")
        cta_mid_b = "Run the free scan"
    else:
        cta_mid_k = "Gratuit · sans compte"
        cta_mid_t = "Testez le moteur sur un point de terminaison réel"
        cta_mid_d = ("Le scanner TLS public tourne sur la même base de connaissance que "
                     "les modules ci-dessus — une poignée de main, deux couches évaluées, "
                     "un rapport qui vous appartient.")
        cta_mid_b = "Lancer le scan gratuit"
    body += ('<section class="section reveal"><div class="container">'
             '<div class="offer-strip"><div><p class="offer-k">%s</p>'
             '<h3 class="offer-t">%s</h3><p class="offer-d">%s</p></div>'
             '<a class="btn btn-primary" href="%s"><span>%s</span></a></div></section>') % (
        esc(cta_mid_k), esc(cta_mid_t), esc(cta_mid_d),
        u(loc, "/pqc-scan"), esc(cta_mid_b))
    # les 5 offres — rangées liées (même motif v24 ; une liste = des lignes)
    # CHANTIER 91 PHASE 4c — les offres rejoignent la famille « /0.1 » :
    # index mono épinglé, le reste de la rangée inchangé (lien + flèche ↗).
    svc_rows = "".join(
        '<a class="psvc-row" href="%s"><span class="psvc-idx" aria-hidden="true">/%d.%d</span>' % (
            u(loc, h), 0, i + 1) +
        '<span class="psvc-main"><h3>%s</h3><p>%s</p></span>' % (esc(t), esc(d)) +
        '<span class="row-arrow" aria-hidden="true">↗</span></a>'
        for i, (t, d, h) in enumerate(services))
    body += section(svc_t, '<div class="psvc-list">%s</div>' % svc_rows, sub=svc_d)
    # honnêteté
    body += section(proof_t, list_block(proof_items))
    body += ('<section class="section status-band" aria-label="%s">'
             '<div class="container"><div class="status-in">'
             '<span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div>'
             '</div></div></section>') % (
        esc(honest_t), esc("Program" if loc == "en" else "Programme"),
        esc(honest_t), esc(honest_d))
    _ld = [{"@context": "https://schema.org", "@type": "WebPage",
            "name": title, "description": cut(claim),
            "isPartOf": {"@type": "WebSite",
                         "name": "Harch Security",
                         "url": "https://harchsecurity.tech/"}}]
    return page(loc, "/platform", title,
                meta_d, body, [("Platform", "/platform")],
                ld=build_site._ld_jsonld(_ld))

def render_pqc_offer(loc):
    d = OFF.PQC_ASSESS[loc]; ui = C.UI[loc]
    eyebrow = d["eyebrow"]
    if loc == "en":
        scan_cta = "Scan one endpoint free"
        # Chantier 71 : l'offre vend un RÉSULTAT — le claim le nomme dans le fold.
        res_t = "The result you leave with"
        res_s = ("An audit-ready cryptographic inventory of your exposure — every "
                 "RSA and ECC dependency mapped, scored against the 2030/2035 "
                 "deadlines, ready to hand to your auditors.")
    else:
        scan_cta = "Scanner un point de terminaison"
        res_t = "Le résultat dont vous repartez"
        res_s = ("Un inventaire cryptographique prêt pour l'audit — chaque "
                 "dépendance RSA et ECC cartographiée, notée contre les échéances "
                 "2030/2035, prêt à remettre à vos auditeurs.")
    # v25 (chantier 84, audit §3.2.3) : hiérarchie inversée SUR CETTE PAGE —
    # l'offre est payante : « Book the Baseline tier » (→ contact?topic=audit)
    # devient le CTA ACIDE primaire du hero ; le scan gratuit passe secondaire
    # (outline) ; une ancre ↘ « View the three tiers » pointe la table des
    # niveaux. Le tunnel payant a enfin son entrée au viewport 1.
    book_cta = "Book the Baseline tier" if loc == "en" else "Réserver le niveau Baseline"
    tiers_lbl = "View the three tiers" if loc == "en" else "Voir les trois niveaux"
    body = hero(loc, eyebrow, d["title"], d["claim"],
                u(loc, "/contact") + "?topic=audit", book_cta,
                u(loc, "/pqc-scan"), scan_cta,
                anchors=[(tiers_lbl, "#tiers")], primary_acid=True)
    # — CHANTIER 71 : le RÉSULTAT dans le premier écran (mur A : vendre un
    # résultat, pas une technologie) — bandeau immédiatement sous le hero,
    # AVANT le statut et l'intro.
    body += ('<section class="section status-band result-band" aria-label="%s">'
             '<div class="container"><div class="status-in">'
             '<span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div>'
             '</div></div></section>') % (
        esc(res_t if loc == "en" else res_t),
        esc("Result" if loc == "en" else "Résultat"),
        esc(res_t), esc(res_s))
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
    # — CHANTIER 71 : la MÉTHODE avant les prix (parcours propre : le lecteur
    # doit savoir COMMENT avant de voir COMBIEN). Numérotation 01-03.
    if loc == "en":
        meth_t = "How the three weeks unfold"
        meth_items = [
            "Week 1 — Discovery: authorized scan windows, TLS endpoints, cipher suites, key sizes, certificate chains, and the repositories where keys live.",
            "Week 2 — Analysis: every finding scored against NIST IR 8547 deprecation and disallowance dates, risk ranked by exposure and by migration effort.",
            "Week 3 — Restitution: the inventory, the scored findings, the migration sequence — presented to your team, signed report delivered.",
        ]
        scope_t = "What is covered — and what is not"
        scope_in = ("Covered: TLS endpoints and cipher suites, certificate chains and "
                    "their issuers, key sizes and algorithms, code-signing chains where "
                    "accessible, and the published regulatory deadlines that apply to each finding.")
        scope_out = ("Not covered by this offer: on-site remediation and implementation, "
                     "key management infrastructure changes, embedded firmware extraction "
                     "beyond what your team provides, and continuous monitoring — those are "
                     "separate engagements, and we say so rather than upsell mid-course.")
        deliv_t = "What you receive"
        deliv_items = [
            ("Cryptographic inventory", "Every inventoried endpoint, algorithm, key size and certificate — the document your supervisor or auditor asks for first."),
            ("Scored findings report (signed)", "Each finding scored against the 2030/2035 dates, risk-ranked, with the evidence trail behind every score."),
            ("Migration sequence", "The ordered plan: what to migrate first, why that order, and what it takes — sequenced by risk reduced per unit of effort."),
        ]
        proof_t = "Why you can check every claim"
        proof_items = [
            "The knowledge base behind every score is the published NIST IR 8547 — the same one our free scanner uses, so a sample finding is one click away.",
            "Fees are published on this page and on /pricing — fixed, with the scope in writing before you sign anything.",
            "No invented clients, no courtesy logos: our track record section says what exists and what does not.",
        ]
        start_t = "Start with the evidence"
        start_d = "Run the free scan on one endpoint, or book the tier that matches your scope — both paths lead to the same standard of proof."
        start_b1 = "Run the free scan"
        start_b2 = "Book the Baseline tier"
    else:
        meth_t = "Comment se déroulent les trois semaines"
        meth_items = [
            "Semaine 1 — Découverte : fenêtres de scan autorisées, points TLS, suites de chiffrement, tailles de clé, chaînes de certificats, et les dépôts où vivent les clés.",
            "Semaine 2 — Analyse : chaque constat noté contre les dates de dépréciation et d'interdiction de NIST IR 8547, classé par exposition puis par effort de migration.",
            "Semaine 3 — Restitution : l'inventaire, les constats notés, la séquence de migration — présentés à votre équipe, rapport signé remis.",
        ]
        scope_t = "Ce qui est couvert — et ce qui ne l'est pas"
        scope_in = ("Couvert : points TLS et suites de chiffrement, chaînes de certificats et "
                    "leurs émetteurs, tailles de clé et algorithmes, chaînes de signature de code "
                    "accessibles, et les échéances réglementaires publiées qui s'appliquent à chaque constat.")
        scope_out = ("Non couvert par cette offre : la remédiation et l'implémentation sur site, "
                     "les changements d'infrastructure de gestion de clés, l'extraction de firmware "
                     "embarqué au-delà de ce que votre équipe fournit, et la surveillance continue — "
                     "ce sont des engagements distincts, et nous le disons plutôt que de vendre en cours de route.")
        deliv_t = "Ce que vous recevez"
        deliv_items = [
            ("Inventaire cryptographique", "Chaque point, algorithme, taille de clé et certificat inventorié — le document que votre superviseur ou auditeur demande en premier."),
            ("Rapport de constats notés (signé)", "Chaque constat noté contre les dates 2030/2035, classé par risque, avec la piste de preuve derrière chaque note."),
            ("Séquence de migration", "Le plan ordonné : quoi migrer d'abord, pourquoi cet ordre, et ce que cela demande — séquencé par risque réduit par unité d'effort."),
        ]
        proof_t = "Pourquoi vérifier chaque affirmation"
        proof_items = [
            "La base de connaissance derrière chaque note est le NIST IR 8547 publié — la même que notre scanner gratuit, un constat d'exemple est à un clic.",
            "Les tarifs sont publiés sur cette page et sur /pricing — fixes, avec le périmètre par écrit avant de signer quoi que ce soit.",
            "Aucun client inventé, aucun logo de complaisance : notre section passé dit ce qui existe et ce qui n'existe pas.",
        ]
        start_t = "Commencer par la preuve"
        start_d = "Lancez le scan gratuit sur un point de terminaison, ou réservez le niveau qui correspond à votre périmètre — les deux chemins mènent à la même exigence de preuve."
        start_b1 = "Lancer le scan gratuit"
        start_b2 = "Réserver le niveau Baseline"
    body += section(meth_t, list_block(meth_items, numbered=True))
    # périmètre : couvert / non couvert en deux cartes honnêtes
    scope_cards = ('<div class="grid cards cards-2">'
                   '<article class="card"><h3>%s</h3><p>%s</p></article>'
                   '<article class="card card--muted"><h3>%s</h3><p>%s</p></article>'
                   '</div>') % (
        esc("Covered" if loc == "en" else "Couvert"), esc(scope_in),
        esc("Not covered" if loc == "en" else "Non couvert"), esc(scope_out))
    body += section(scope_t, scope_cards, cls="alt")
    # livrables : 3 cartes nommées (ce que le client REÇOIT)
    deliv_cards = ('<div class="grid cards">%s</div>' % "".join(
        '<article class="card"><h3>%s</h3><p>%s</p></article>' % (esc(t), esc(x)) for t, x in deliv_items))
    body += section(deliv_t, deliv_cards)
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
    # v25 : id="tiers" — l'ancre ↘ du hero (« View the three tiers ») vise
    # CETTE table (audit §2.3.11 : « pas d'ancre vers les tiers »).
    body += section(tiers_t, tier_grid, sub=tiers_s, idattr="tiers")
    # — preuves vérifiables (mur A bloc 6)
    body += section(proof_t, list_block(proof_items), cls="alt")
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
    # — CHANTIER 71 : conversion finale unique (mur A bloc 7) — un seul
    # chemin d'argent terminal : le scan (entrée gratuite), l'offre en
    # secondaire discret.
    body += ('<section class="section reveal cta-final">'
             '<div class="container cta-final-in">'
             '<p class="eyebrow">%s</p>'
             '<h2 class="cta-final-t">%s</h2>'
             '<p class="cta-final-d">%s</p>'
             '<a class="btn btn-primary btn-lg cta-final-b" href="%s"><span>%s</span></a>'
             '</div></section>') % (
        esc("Free · 30 seconds · no account" if loc == "en" else "Gratuit · 30 secondes · sans compte"),
        esc(start_t), esc(start_d), u(loc, "/pqc-scan"), esc(start_b1))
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

def render_product_scanner(loc):
    """Chantier 71 — page PRODUIT pilote : le scanner PQC (l'outil réel du
    site, api/scan.py). Distincte des pages services (mur B : ≥3 titres
    propres) et de la home PQC : ici on parle de l'OUTIL — ce qu'il fait,
    pour qui, comment il marche, quelles données, ses limites, sa démo.
    Convention d'honnêteté (vigilance 70) : la console de la page est une
    DÉMONSTRATION REPRÉSENTATIVE du format de rapport — le scan réel se
    lance sur /pqc-scan, un hôte à la fois, avec autorisation implicite du
    propriétaire (une seule poignée TLS, aucun probing)."""
    ui = C.UI[loc]
    if loc == "en":
        eyebrow = "Product"
        title = "Post-Quantum Scanner"
        claim = ("The free TLS crypto-exposure scanner behind this site: one "
                 "handshake, every algorithm classified against the NIST IR 8547 "
                 "deadlines, a report you keep.")
        cta_try = "Run a real scan"
        cta_demo = "See the report format"
        intro = ("The scanner performs one live TLS handshake against a host you "
                 "name, reads the properties that host already announces — protocol, "
                 "key exchange, signature, hybrid offer — and classifies each one "
                 "against the published retirement dates. No probing, no breaking, "
                 "no account.")
        feat_t = "What the scanner does"
        feats = [
            ("One-handshake TLS scan", "Protocol version, key exchange, signature algorithms, certificate chain and key sizes — everything the handshake announces, inventoried."),
            ("Classification against NIST IR 8547", "Each algorithm marked quantum-vulnerable, deprecated-after-2030, disallowed-after-2035, or post-quantum — with the date that matters."),
            ("A report you keep", "Every finding with its evidence: the exact properties seen during the handshake, the rule that classifies them, and the verdict."),
        ]
        who_t = "Who it is for"
        whos = [
            ("Security engineers", "The fastest first look at a perimeter's post-quantum readiness — before any procurement conversation."),
            ("CISOs of regulated estates", "The dated, citable finding to bring to a risk committee: this endpoint still offers X25519, disallowed after 2035."),
            ("Auditors and assessors", "A reproducible, evidence-backed check you can re-run yourself on any endpoint you are authorized to scan."),
        ]
        how_t = "How it works"
        how_items = [
            "You name one host: the scanner opens a single TLS handshake against port 443 — the same connection a browser would make, nothing more.",
            "The handshake's announced properties are matched against a vendored knowledge base (harch-crypto-engine v0.2.0, 2026-12-04) built from published NIST IR 8547 dates.",
            "The verdict is assembled — protocol by protocol, algorithm by algorithm — and returned as a report, with the KB version that produced it.",
        ]
        data_t = "What goes in, what comes out, what is kept"
        data_items = [
            "In: one hostname, supplied by you. Out: the scan report (JSON or rendered), yours to keep.",
            "Kept by us: nothing. The scan runs in memory, one host at a time, and the report is not stored — refresh the page and it is gone.",
            "The scan is defensive by design: it reads what the server already announces. It never attempts to break, stress or weaken any mechanism.",
        ]
        lim_t = "What it does not do"
        lims = [
            ("One host at a time", "Deliberately: one scan, one hostname. Estate-wide inventory is the paid assessment, not the free tool."),
            ("External view only", "It sees what the handshake announces. Certificates in code, embedded firmware keys and internal PKI need the assessment's discovery phase."),
            ("No remediation", "The report tells you what is vulnerable and by when. Migrating it is the follow-up engagement — scope in writing, published fees."),
        ]
        demo_t = "See the report format"
        demo_note = ("Representative demonstration — this console shows the report "
                     "format with sample data. The real scan runs on the scan page, "
                     "one endpoint at a time.")
        demo_cta = "Run a real scan on your endpoint"
        honesty_t = "Status"
        honesty_d = ("The public scanner is live and free — this is a working tool, "
                     "not a mockup. Estate-wide discovery, scoring and migration "
                     "sequencing are part of the paid assessment.")
        related_t = "Where this tool fits"
        related = [
            (u(loc, "/pqc-scan"), "Run the scan", "The live tool — one host, one handshake, no account."),
            (u(loc, "/pqc-assessment"), "The assessment", "When one endpoint is not enough: the full estate, scored, in three weeks."),
            (u(loc, "/pqc"), "Knowledge center", "The published basis behind every classification the scanner makes."),
        ]
        meta_d = ("Free TLS post-quantum readiness scanner: one handshake, NIST IR 8547 "
                  "classification, a report you keep. A Harch Security product.")
    else:
        eyebrow = "Produit"
        title = "Scanner post-quantique"
        claim = ("Le scanner TLS d'exposition cryptographique gratuit de ce site : "
                 "une poignée de main, chaque algorithme classé contre les échéances "
                 "NIST IR 8547, un rapport qui reste à vous.")
        cta_try = "Lancer un scan réel"
        cta_demo = "Voir le format de rapport"
        intro = ("Le scanner ouvre une seule poignée TLS contre un hôte que vous "
                 "nommez, lit les propriétés que cet hôte annonce déjà — protocole, "
                 "échange de clé, signature, offre hybride — et classe chacune contre "
                 "les dates de retrait publiées. Aucun probing, aucune casse, aucun compte.")
        feat_t = "Ce que le scanner fait"
        feats = [
            ("Scan TLS en une poignée", "Version de protocole, échange de clé, algorithmes de signature, chaîne de certificats et tailles de clé — tout ce que la poignée annonce, inventorié."),
            ("Classification contre NIST IR 8547", "Chaque algorithme marqué vulnérable-au-quantique, déprécié-après-2030, interdit-après-2035 ou post-quantique — avec la date qui compte."),
            ("Un rapport qui reste à vous", "Chaque constat avec sa preuve : les propriétés exactes vues pendant la poignée, la règle qui les classe, et le verdict."),
        ]
        who_t = "À qui il sert"
        whos = [
            ("Ingénieurs sécurité", "Le premier regard le plus rapide sur la préparation post-quantique d'un périmètre — avant toute conversation d'achat."),
            ("RSSI de patrimoines régulés", "Le constat daté et citable à porter en comité des risques : ce point propose encore X25519, interdit après 2035."),
            ("Auditeurs et évaluateurs", "Un contrôle reproductible et prouvé, que vous pouvez relancer vous-même sur tout point que vous êtes autorisé à scanner."),
        ]
        how_t = "Comment il fonctionne"
        how_items = [
            "Vous nommez un hôte : le scanner ouvre une seule poignée TLS contre le port 443 — la même connexion qu'un navigateur, rien de plus.",
            "Les propriétés annoncées par la poignée sont confrontées à une base de connaissance vendored (harch-crypto-engine v0.2.0, 04-12-2026) construite sur les dates publiées de NIST IR 8547.",
            "Le verdict est assemblé — protocole par protocole, algorithme par algorithme — et rendu en rapport, avec la version de la base qui l'a produit.",
        ]
        data_t = "Ce qui entre, ce qui sort, ce qui est gardé"
        data_items = [
            "Entre : un nom d'hôte, fourni par vous. Sort : le rapport de scan (JSON ou rendu), à vous.",
            "Gardé par nous : rien. Le scan tourne en mémoire, un hôte à la fois, et le rapport n'est pas stocké — actualisez la page, il a disparu.",
            "Le scan est défensif par conception : il lit ce que le serveur annonce déjà. Il ne tente jamais de casser, éprouver ni affaiblir un mécanisme.",
        ]
        lim_t = "Ce qu'il ne fait pas"
        lims = [
            ("Un hôte à la fois", "Délibérément : un scan, un hôte. L'inventaire de patrimoine complet, c'est l'évaluation payante, pas l'outil gratuit."),
            ("Vue externe seulement", "Il voit ce que la poignée annonce. Les certificats dans le code, les clés de firmware embarqué et la PKI interne exigent la phase de découverte de l'évaluation."),
            ("Aucune remédiation", "Le rapport dit ce qui est vulnérable et pour quand. La migration est l'engagement qui suit — périmètre par écrit, tarifs publiés."),
        ]
        demo_t = "Voir le format de rapport"
        demo_note = ("Démonstration représentative — cette console montre le format "
                     "de rapport avec des données d'exemple. Le scan réel se lance "
                     "sur la page scan, un point à la fois.")
        demo_cta = "Lancer un scan réel sur votre point"
        honesty_t = "Statut"
        honesty_d = ("Le scanner public est en ligne et gratuit — un outil qui "
                     "fonctionne, pas une maquette. La découverte de patrimoine, la "
                     "notation et le séquençage de migration font partie de "
                     "l'évaluation payante.")
        related_t = "Où cet outil s'inscrit"
        related = [
            (u(loc, "/pqc-scan"), "Lancer le scan", "L'outil en direct — un hôte, une poignée, sans compte."),
            (u(loc, "/pqc-assessment"), "L'évaluation", "Quand un point ne suffit pas : le patrimoine complet, noté, en trois semaines."),
            (u(loc, "/pqc"), "Centre de connaissances", "La base publiée derrière chaque classification du scanner."),
        ]
        meta_d = ("Scanner TLS de préparation post-quantique gratuit : une poignée, "
                  "classification NIST IR 8547, un rapport à vous. Un produit Harch Security.")
    # — hero produit : CTAs = démo (ancre) + scan réel
    body = hero(loc, eyebrow, title, claim,
                u(loc, "/pqc-scan"), cta_try,
                "#report-demo", cta_demo, scene="void")
    # — console de démonstration (REPRÉSENTATIVE, marquée) : reprend le format
    # réel du rapport de scan tel que /pqc-scan le rend.
    demo_console = T.scan_report_demo(loc)
    body += ('<section class="section" id="report-demo">'
             '<div class="container"><div class="section-head">'
             '<h2>%s</h2><p class="lede">%s</p></div>%s'
             '<div class="demo-cta-row"><a class="btn btn-primary btn-lg" href="%s"><span>%s</span></a></div>'
             '</div></section>') % (
        esc(demo_t), esc(demo_note), demo_console, u(loc, "/pqc-scan"), esc(demo_cta))
    # — 1 fonctionnalités
    body += section(feat_t, cards(feats))
    # — 2 utilisateurs
    body += section(who_t, cards(whos), cls="alt")
    # — 3 fonctionnement (numéroté)
    body += section(how_t, list_block(how_items, numbered=True))
    # — 4 données (la transparence totale : in/out/gardé)
    body += section(data_t, list_block(data_items), cls="alt")
    # — 5 limites (cartes honnêtes — étiquettes du programme)
    body += section(lim_t, cards(lims))
    # — statut honnête (convention produit)
    body += ('<section class="section status-band" aria-label="%s">'
             '<div class="container"><div class="status-in">'
             '<span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div>'
             '</div></div></section>') % (
        esc(honesty_t), esc(honesty_t),
        esc("A working, live tool" if loc == "en" else "Un outil réel, en ligne"),
        esc(honesty_d))
    # — où cet outil s'inscrit (liens internes, distinction offre/outil/savoir)
    rel_cards = ('<div class="grid cards cards-3">%s</div>' % "".join(
        '<article class="card"><h3><a href="%s">%s</a></h3><p>%s</p></article>'
        % (esc(h), esc(t), esc(x)) for h, t, x in related))
    body += section(related_t, rel_cards, cls="alt")
    _ld = [{"@context": "https://schema.org", "@type": "SoftwareApplication",
            "name": title, "applicationCategory": "SecurityApplication",
            "operatingSystem": "Web", "description": cut(claim),
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": {"@type": "Organization", "name": "Harch Security"}}]
    return page(loc, "/products/post-quantum-scanner", title,
                meta_d, body, [("Products", "/products"), (title, None)],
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
    # CHANTIER 111 — illustrations dédiées par article (générées 864×1152,
    # WebP, direction Basalte : quasi-noir, sable, sauge). Fini le motif
    # cyclique dunes→sand→cnc réutilisé partout (l'audit 111 : « 165 pages
    # sans aucune photo »).
    "zero-trust-five-phases": "/assets/img/blog-zero-trust.webp",
    "ransomware-defense-fundamentals": "/assets/img/blog-ransomware.webp",
    "law-05-20-vital-operator-proof": "/assets/img/blog-law-proof.webp",
    "passi-how-to-verify-a-security-provider": "/assets/img/blog-passi-verify.webp",
    "nist-ir-8547-what-changes": "/assets/img/blog-nist-8547.webp",
    "cryptographic-inventory-where-rsa-hides": "/assets/img/blog-rsa-hides.webp",
    "morocco-09-08-personal-data-security": "/assets/img/blog-morocco-data.webp",
    "morocco-outsourcing-article-12-controls": "/assets/img/blog-outsourcing.webp",
}
BLOG_IMG_CAT = {
    "architecture": "/assets/video/still-fiber-02.jpg",
    "operations": "/assets/video/still-systemtwo-03.jpg",
    "compliance": "/assets/video/still-quantum-03.jpg",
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
        img = BLOG_IMG.get(p["slug"], BLOG_IMG_CAT.get(cat, "/assets/video/still-fiber-01.jpg"))
        if "/assets/img/" in img:
            _base = img.rsplit("/", 1)[-1].rsplit(".", 1)[0]
            art = ('<picture class="blog-art-img">'
                   '<source type="image/webp" srcset="%s 1x, /assets/img/%s-1152.webp 1.5x">'
                   '<img src="%s" alt="%s" loading="lazy" '
                   'decoding="async" width="864" height="1152"></picture>') % (
                img, _base, img, esc(build_site.ALT_IMG.get(_base + ".webp", ("", ""))[0 if loc == "en" else 1]))
        else:
            art = T.still_picture(img.rsplit("/", 1)[-1].rsplit(".", 1)[0], "card", lazy=True, loc=loc)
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
    # v115 : libellé localisé de l'affordance (fini le ↘ orphelin lu « artefact »)
    _dark_more = esc("Lire ↘" if loc == "fr" else "Read ↘")
    cards.append(
        '<article class="card blog-card blog-card--dark" data-cat="all" data-q="%s">'
        '<a href="%s" aria-label="%s">'
        '<span class="blog-art--darkbg" aria-hidden="true">%s</span>'
        '<span class="blog-meta"><span class="blog-cat blog-cat--all">%s</span>'
        '<span class="blog-cat blog-cat--co">%s</span></span>'
        '<h3>%s</h3>'
        '<p>%s</p>'
        '<span class="card-more" aria-hidden="true">%s</span>'
        '</a></article>' % (
            esc((C.UI[loc]["footer"]["glossary"] + " reference definitions").lower()),
            u(loc, "/resources/glossary"), esc(C.UI[loc]["footer"]["glossary"]), T.still_picture("still-quantum-01", "card", lazy=True, loc=loc), esc(cat_labels["all"]), esc(tag_company),
            C.UI[loc]["footer"]["glossary"],
            esc("%d reference terms, clearly defined." % len(T.GLOSSARY) if loc == "en"
                else "%d termes de référence, définis clairement." % len(T.GLOSSARY)),
            _dark_more))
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
    # marker for v23 CSS: compact hero layout applies to .page-hero:has(.hero-copy) + blog tools
    about = ("Educational notes from the Harch Security team — architecture and operations, written to be useful without being shouted." if loc == "en"
             else "Des notes éducatives de l'équipe Harch Security — architecture et opérations, écrites pour être utiles sans être hurlées.")
    if loc == "fr":
        latest_h = "Les derniers articles"
        line_h = "La ligne éditoriale"
        faq_b_h = "Questions sur le blog"
        bfq = [("Qui écrit ces notes ?", "L'équipe d'ingénierie et de sécurité elle-même — pas une rédaction externe. Ce qui est publié a été travaillé en premier lieu pour nos propres engagements."),
               ("Quelle est la ligne éditoriale ?", about),
               ("Peut-on réutiliser ces notes ?", "Les notes sont écrites pour servir : citez la source et l'auteur de l'analyse reste responsable de sa propre lecture d'un texte normatif ou légal.")]
    else:
        latest_h = "The latest articles"
        line_h = "The editorial line"
        faq_b_h = "Questions about the blog"
        bfq = [("Who writes these notes?", "The engineering and security team itself — not an outside newsroom. What gets published was worked on first for our own engagements."),
               ("What is the editorial line?", about),
               ("Can we reuse these notes?", "The notes are written to be useful: cite the source — and the reader of a standard or legal text stays responsible for their own reading.")]
    body += section(latest_h, blog_inner, cls="tight", idattr="latest")
    body += section(line_h, '<div class="prose"><p>%s</p></div>' % esc(about), idattr="line", cls="alt")
    body += section(faq_b_h, faq(bfq), idattr="faq")
    desc = ("Harch Security blog: Zero Trust, ransomware defense, security architecture and operations." if loc == "en"
            else "Blog Harch Security : Zero Trust, défense contre le ransomware, architecture et opérations de sécurité.")
    return page(loc, "/blog", h["title"] + BRAND_TAIL[loc], desc,
                body, [])  # v23 pass 10 : pas de fil d'Ariane (SCR-009)

def _f88_glossary_link(text, loc):
    """CHANTIER 88 — le texte de l'article reçoit ses liens de glossaire :
    première occurrence de chaque terme défini (déterministe, une seule
    fois par terme, jamais à l'intérieur d'un mot). Les deux lexiques sont
    essayés (les articles FR emploient souvent l'anglicisme — « ransomware »
    plutôt que « rançongiciel »), le lien renvoie toujours vers l'entrée
    de la langue courante."""
    import re as _re
    out = text
    for g in T.GLOSSARY:
        target = u(loc, "/resources/glossary/" + g["slug"])
        if target in out:
            continue
        for term in (g[loc]["term"], g["en"]["term"]):
            if len(term) < 4:
                continue
            pat = _re.compile(r"\b%s\b" % _re.escape(term), _re.IGNORECASE)
            m = pat.search(out)
            if m:
                out = (out[:m.start()] +
                       '<a class="f88-term" href="%s">%s</a>' % (target, m.group(0)) +
                       out[m.end():])
                break
    return out


def render_blog_post(loc, p):
    ui = C.UI[loc]; d = p[loc]
    import build_site as BS
    date_label = ("29 November 2026" if loc == "en" else "29 novembre 2026") + " — Harch Security"
    words = len((d["intro"] + " " + " ".join(x for _, x in d["sections"]) + " " + d["close"]).split())
    mins = max(2, int(round(words / 200.0)))
    read_l = ("%d min de lecture" if loc == "fr" else "%d min read") % mins
    if loc == "fr":
        toc_k = "Dans cet article"
        prev_l = "Article précédent"
        next_l = "Article suivant"
        rel_k = "À lire aussi"
    else:
        toc_k = "In this article"
        prev_l = "Previous article"
        next_l = "Next article"
        rel_k = "Related"
    # CHANTIER 112 — l'article porte sa couverture réelle au hero (photo
    # Commons licence libre ; les 8 slugs couverts, les autres restent sobres).
    _cover = BLOG_IMG.get(p["slug"])
    _c_art = build_site.media_plate(_cover.rsplit("/", 1)[-1], ratio="3/4", loc=loc) if _cover else None
    body = hero(loc, "Blog" if loc == "en" else "Blog", d["title"], d["claim"],
                u(loc, "/blog"), ui["buttons"]["view_all"], film="2278095", art=_c_art)
    body += ('<section class="post-meta-sec"><div class="container">'
             '<p class="post-meta"><span>%s</span><i class="post-meta-dot" aria-hidden="true"></i>'
             '<span class="post-meta-read">%s</span></p></div></section>') % (
        esc(date_label), esc(read_l))
    # CHANTIER 88 (WALL 3) — l'article devient un instrument de lecture :
    # sommaire sticky (scrollspy), rail de progression, sections avec
    # ancres, termes du glossaire liés à leur définition. no-JS : TOC =
    # liens statiques, texte intégral inchangé.
    inner = ['<p>%s</p>' % _f88_glossary_link(esc(d["intro"]), loc)]
    toc = []
    for si, (t, x) in enumerate(d["sections"], 1):
        sid = "s%d" % si
        inner.append('<h2 id="%s">%s</h2><p>%s</p>' % (
            sid, esc(t), _f88_glossary_link(esc(x), loc)))
        toc.append('<li><a href="#%s">%s</a></li>' % (sid, esc(t)))
    inner.append('<p>%s</p>' % _f88_glossary_link(esc(d["close"]), loc))
    toc_html = ('<nav class="f88-toc" data-f88-toc aria-label="%s">'
                '<p class="f88-toc-k">%s</p><ol>%s</ol></nav>') % (
        esc(toc_k), esc(toc_k), "".join(toc))
    progress = ('<div class="f88-progress" data-f88-progress aria-hidden="true">'
                '<i></i></div>')
    postgrid = ('<div class="f88-postgrid">%s<div class="prose f88-postbody">%s</div></div>'
                % (toc_html, "".join(inner)))
    body += '<section class="section prose-sec"><div class="container">%s</div></section>' % postgrid
    # CHANTIER 88 — navigation d'article déterministe : ordre = l'ordre réel
    # de publication des articles (le même ordre que le hub).
    posts = list(SEC.POSTS)
    idx = next((i for i, q in enumerate(posts) if q["slug"] == p["slug"]), None)
    nav = []
    if idx is not None:
        if idx > 0:
            q = posts[idx - 1]
            nav.append('<a class="btn btn-outline" href="%s"><span>%s</span></a>'
                       % (u(loc, "/blog/" + q["slug"]), esc(q[loc]["title"])))
        if idx < len(posts) - 1:
            q = posts[idx + 1]
            nav.append('<a class="btn btn-outline" href="%s"><span>%s</span></a>'
                       % (u(loc, "/blog/" + q["slug"]), esc(q[loc]["title"])))
    if nav:
        body += section(prev_l + " / " + next_l,
                        '<div class="grid cards nav-cards">%s</div>' % "".join(nav), cls="tight")
    rel = []
    for path, t_en, t_fr, d_en, d_fr in SEC.POST_RELATED[p["slug"]]:
        rel.append((u(loc, path), t_en if loc == "en" else t_fr, d_en if loc == "en" else d_fr))
    body += section(rel_k, link_cards(rel), cls="alt")
    # le rail de progression vit en haut du viewport (position fixed)
    body += progress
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
                u(loc, "/contact"), ui["buttons"]["contact"], scene="night",
                art=build_site.media_plate("crypto-hero.jpg", ratio="8/4.6", loc=loc))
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
            '<span class="card-more" aria-hidden="true">%s</span></a>'
            % (esc(href), T.icon(T.SECTION_ICON[len(eco_cells) % len(T.SECTION_ICON)]),
               esc(name), esc(role), esc(st_class), esc(status), esc("Ouvrir ↗" if loc == "fr" else "Open ↗")))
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
# ---------------------------------------------------------------------------
# CHANTIER 87 — /proof : le dossier public de preuve. Page conçue pour
# l'évaluateur : tout ce qui est vérifiable, avec empreinte, sans compte ni
# appel commercial. Rien d'inventé : chaque ligne cite sa source.
# ---------------------------------------------------------------------------
import build_modules as _BM  # PINS réelles (sha256 vérifiés à CHAQUE build)
import viz87 as _VZ


def render_proof(loc):
    if loc == "fr":
        eyebrow = "Dossier de preuve"
        title = "Ce qui est vérifiable — et comment le vérifier"
        claim = ("Le site ne demande pas d'être cru : il demande d'être contrôlé. "
                 "Artefacts épinglés, empreintes, commandes de batterie, frontières "
                 "honnêtes — l'évaluateur autonome n'a besoin de personne.")
        sec1_t = "Les cinq artefacts épinglés"
        sec1_s = ("chaque module M1–M4 du site rend depuis ces enregistrements réels du "
                  "laboratoire ; un octet qui bouge = build refusé")
        sec2_t = "Le scan réel, en production"
        sec3_t = "Les batteries, rejouables"
        sec4_t = "Les frontières (ce que ce site n'est pas)"
        pin_hdr = ("artefact", "sha256 (vérifié à chaque build)", "octets", "contenu enregistré")
        pins_desc = {
            "cbom__reference.json": "CBOM du dataset lab : actifs, relations, angles morts, sources.",
            "migration__reference.json": "173 chemins multi-sauts, 69 contraintes, 37 scénarios — l'analyse de migration complète.",
            "orchestration__reference.json": "37 packages de migration, préconditions, vérifications, plan d'exécution.",
            "assessment__reference.json": "Évaluation du dataset lab : 87 actifs classés par exposition, impacts.",
            "ecnull_case.json": "Le cas fondateur ec-null : 6 étapes enregistrées du store réel, dérive d'empreinte comprise.",
        }
        live_rows = [
            ("Le scan TLS", "une vraie poignée TLS par scan, exécutée côté serveur — aucun résultat pré-écrit", "/pqc-scan"),
            ("Les modules M1–M4", "rendus depuis les artefacts épinglés ci-dessus, vérifiables ligne à ligne sur /platform", "/platform"),
            ("Cette page elle-même", "régénérée à chaque build depuis les mêmes données — les compteurs se réconcilient", "#pinned"),
        ]
        bat_rows = [
            ("python3 site/src/harch/build_v4.py", "le site entier se régénère — 330 pages, EN/FR, zéro CMS"),
            ("bash scripts/test_build.sh", "intégrité statique : parité, sitemap, 13/13 URLs"),
            ("python3 scripts/e2e_chantier30.py", "109 vérifications E2E sur le site servi"),
            ("python3 -m pytest tests/ -q", "la batterie du moteur (harch-tsf) — 18/18 à la clôture 86"),
        ]
        boundary_items = [
            "Aucun client, aucune certification, aucun partenariat inventé — le statut de chaque capacité est étiqueté sur sa page.",
            "Le laboratoire n'est pas un environnement client : les modules portent la mention lab et la provenance de chaque donnée.",
            "La plateforme applicative (chantier 86) vit sur un dépôt séparé avec ses propres batteries ; aucune revendication de production n'y est faite.",
            "Les nombres de cette page se recalculent depuis les artefacts : ils peuvent bouger entre builds — c'est le comportement attendu d'un registre vivant.",
        ]
        copy_lbl = "copier"
        copied = "copié ✓"
        back = "Retour aux instruments"
    else:
        eyebrow = "Proof dossier"
        title = "What is verifiable — and how to verify it"
        claim = ("The site does not ask to be believed: it asks to be checked. Pinned "
                 "artifacts, fingerprints, replayable batteries, honest boundaries — "
                 "an independent evaluator needs nobody's call.")
        sec1_t = "The five pinned artifacts"
        sec1_s = ("every M1–M4 module on this site renders from these real laboratory "
                  "recordings; one byte that drifts = the build refuses")
        sec2_t = "The live scan, in production"
        sec3_t = "The batteries, replayable"
        sec4_t = "The boundaries (what this site is not)"
        pin_hdr = ("artifact", "sha256 (verified at every build)", "bytes", "recorded content")
        pins_desc = {
            "cbom__reference.json": "The lab dataset CBOM: assets, relations, blind spots, sources.",
            "migration__reference.json": "173 multi-hop paths, 69 constraints, 37 scenarios — the full migration analysis.",
            "orchestration__reference.json": "37 migration packages, preconditions, verifications, execution plan.",
            "assessment__reference.json": "The lab dataset assessment: 87 assets classed by exposure, impacts.",
            "ecnull_case.json": "The ec-null founder case: 6 recorded store stages, fingerprint drift included.",
        }
        live_rows = [
            ("The TLS scan", "one real TLS handshake per scan, executed server-side — no pre-written result", "/pqc-scan"),
            ("The M1–M4 modules", "rendered from the pinned artifacts above, verifiable line by line on /platform", "/platform"),
            ("This page itself", "regenerated at every build from the same data — the counters reconcile", "#pinned"),
        ]
        bat_rows = [
            ("python3 site/src/harch/build_v4.py", "the entire site regenerates — 330 pages, EN/FR, zero CMS"),
            ("bash scripts/test_build.sh", "static integrity: parity, sitemap, 13/13 URLs"),
            ("python3 scripts/e2e_chantier30.py", "109 E2E checks on the served site"),
            ("python3 -m pytest tests/ -q", "the engine battery (harch-tsf) — 18/18 at the 86 closure"),
        ]
        boundary_items = [
            "No client, certification or partnership is invented — every capability's status is labeled on its own page.",
            "The laboratory is not a customer environment: modules carry the lab label and per-datum provenance.",
            "The application platform (chantier 86) lives in a separate repository with its own batteries; no production claim is made there.",
            "The numbers on this page recompute from the artifacts: they may move between builds — that is what a living register does.",
        ]
        copy_lbl = "copy"
        copied = "copied ✓"
        back = "Back to the instruments"

    fb = _VZ.facts_band_data()
    # — le ledger des artefacts épinglés (sha256 réels, lus depuis build_modules)
    pin_rows = []
    for name, (sha, nbytes) in sorted(_BM.PINS.items()):
        pin_rows.append(
            '<tr><td><code>%s</code></td>'
            '<td><span data-v26-copy="%s" data-v26-copied="%s">%s</span></td>'
            '<td data-v="%d">%s</td><td>%s</td></tr>' % (
                esc(name), esc(sha), esc(copied), esc(sha[:16] + "…" + sha[-8:]),
                nbytes, "{:,}".format(nbytes), esc(pins_desc.get(name, ""))))
    pins_tbl = ('<table class="v26-ledger" id="pinned"><thead><tr><th>%s</th><th>%s</th>'
                '<th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table>') % (
        esc(pin_hdr[0]), esc(pin_hdr[1]), esc(pin_hdr[2]), esc(pin_hdr[3]),
        "".join(pin_rows))
    # — les faits comptés (mêmes compteurs que la home — réconciliation)
    _flabels = ["assets", "impacts", "paths", "constraints", "packages", "relations"]
    facts_cells = "".join(
        '<span class="v26-facts__cell"><span class="v26-facts__n">%s</span>'
        '<span class="v26-facts__l">%s</span></span>' % (n, esc(l))
        for n, l in zip([fb["assets"], fb["impacts"], fb["paths"], fb["constraints"],
                         fb["packages"], fb["relations"]], _flabels))
    live_html = '<div class="psvc-list">%s</div>' % "".join(
        '<a class="psvc-row" href="%s"><h3>%s</h3><p>%s</p>'
        '<span class="row-arrow" aria-hidden="true">↗</span></a>'
        # f91 fix : « Cette page elle-même » doit pointer vers l'ancre
        # #pinned DE la page /proof — pas vers l'accueil. Une ancre seule
        # ne doit pas passer par u() (défaut trouvé par le vérificateur
        # d'intégrité : /en#pinned était mort).
        % (esc(href if href.startswith("#") else u(loc, href)), esc(t), esc(d)) for t, d, href in live_rows)
    bat_html = ('<table class="v26-ledger"><tbody>%s</tbody></table>') % "".join(
        '<tr><td><code>%s</code></td><td>%s</td></tr>' % (esc(c), esc(d)) for c, d in bat_rows)
    bound_html = '<ul class="use-list">%s</ul>' % "".join(
        '<li><span>%s</span><p>%s</p></li>' % (
            icon(T.SECTION_ICON[i % len(T.SECTION_ICON)], "ico ico-sm"), esc(x))
        for i, x in enumerate(boundary_items))

    body = hero(loc, eyebrow, title, claim, u(loc, "/pqc-scan"),
                "Scan one endpoint" if loc == "en" else "Scanner un point",
                secondary_href=u(loc, "/platform"),
                secondary_label="Open the modules" if loc == "en" else "Ouvrir les modules",
                primary_acid=True)
    body += section(sec1_t, pins_tbl + '<a class="v26-facts v26-hit" style="margin-top:1rem">%s</a>'
                    % facts_cells, sub=sec1_s, cls="alt")
    body += section(sec2_t, live_html, cls="")
    body += section(sec3_t, bat_html, cls="alt")
    body += section(sec4_t, bound_html)
    return page(loc, "/proof", title, claim[:155], body,
                [("Proof dossier" if loc == "en" else "Dossier de preuve", "/proof")])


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
    # Chantier 73 : manifeste de la plateforme (les 7 modules, maturités
    # réelles tirées du registre TSF).
    W("%s/platform.html" % loc, render_platform(loc))
    new_entries.append(("/platform", "0.8"))
    # Chantier 71 : page PRODUIT pilote — le scanner PQC (l'outil réel) avec
    # console de démonstration ; distincte de la page outil (/pqc-scan) et de
    # l'offre (/pqc-assessment).
    W("%s/products/post-quantum-scanner.html" % loc, render_product_scanner(loc))
    new_entries.append(("/products/post-quantum-scanner", "0.8"))
    # CHANTIER 87 — le dossier public de preuve (évaluateur autonome)
    W("%s/proof.html" % loc, render_proof(loc))
    new_entries.append(("/proof", "0.9"))

# ---------------------------------------------------------------------------
# Chantier 54 (reconstruction, session 11) : centre de connaissances
# post-quantique — hub + pages, écrit après les pages v4 de base.
# ---------------------------------------------------------------------------
new_entries += build_pqc.build()

# ---------------------------------------------------------------------------
# Chantier 111-B : les 10 pages structurelles A→Z — trust, docs, status,
# events, faq, changelog, press, demo, leadership, sitemap-page. Écrites
# APRÈS le centre PQC et AVANT la construction du search-index (qui scanne
# dist/ en fin de build) pour que les nouvelles pages y figurent.
# ---------------------------------------------------------------------------
new_entries += build_a2z.build()
# CHANTIER 118 — les deux nouvelles familles : le Compte Recensement
# (/account + /account/estate — noindex, zéro entrée sitemap assumée) et
# l'Index PQC mesuré (+ 80 profils d'hôtes /tls/<hostname>/ — indexés, hreflang
# via le mécanisme v4 existant).
new_entries += ACCOUNT.build()
new_entries += PQCIDX.build()
# CHANTIER 120 — la surface programmatique comparaisons : 3 pages EN/FR
# (ssl-labs-alternatives, pqc-readiness-checkers, tls-ssl-checkers) —
# indexables, sourcées, hreflang via le mécanisme v4.
new_entries += COMPARE.build()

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
# Chantier 111 : index des termes du glossaire pour les infobulles v111 —
# term + définition + slug par locale, sérialisé pour main.js (module 111.I).
# ---------------------------------------------------------------------------
import site_data_glossary as _GL
_v111_terms = [{"s": g["slug"],
                "e": g["en"]["term"], "f": g["fr"]["term"],
                "de": g["en"]["definition"], "df": g["fr"]["definition"]}
               for g in _GL.GLOSSARY]
with open(os.path.join(OUT, "assets", "js", "glossary-terms.json"), "w", encoding="utf-8") as f:
    json.dump(_v111_terms, f, ensure_ascii=False, separators=(",", ":"))
print("Glossary terms index (chantier 111): %d terms" % len(_v111_terms))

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
