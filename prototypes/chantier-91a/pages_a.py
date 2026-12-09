# -*- coding: utf-8 -*-
"""pages_a.py — Chantier 91A · Prototype A « Corporate Experience » (direction LEDGER).

Pages EN/FR : index (une du journal), platform (vue d'ensemble produits),
solutions (8 actes réels), industries (9 chaînes de menace réelles),
services (10 steppers réels). Contenu 100 % réel (proto_lib), direction
papier ivoire / encre / oxyde — l'acide est définitivement absent.
"""
import proto_lib as L

esc = L.esc


def _nav_links(loc):
    p = "platform/"
    if loc == "en":
        main = [("01", "Platform", p, _mod_subs(loc)),
                ("02", "Solutions", "solutions/", None),
                ("03", "Industries", "industries/", None),
                ("04", "Services", "services/", None),
                ("05", "Learn", L.PROD + "/en/pqc/", None),
                ("06", "Company", L.PROD + "/en/about/", None)]
    else:
        main = [("01", "Plateforme", p, _mod_subs(loc)),
                ("02", "Solutions", "solutions/", None),
                ("03", "Secteurs", "industries/", None),
                ("04", "Services", "services/", None),
                ("05", "Apprendre", L.PROD + "/fr/pqc/", None),
                ("06", "Entreprise", L.PROD + "/fr/about/", None)]
    return main


def _mod_subs(loc):
    out = []
    for mid, en, fr, _m1, _m2 in L.MODULES:
        out.append((mid, en if loc == "en" else fr, "b/%s/m%s/" % (loc, mid[1:].lower())))
    return out


def _footer_cols(loc):
    sol = [("M1 CBOM Explorer", "platform/", False), ("M2 Path Walker", "platform/", False),
           ("M3 Approval Flow", "platform/", False), ("M4 Migration Sequencer", "platform/", False),
           ("M5 Live TLS Scanner", "platform/", False),
           ("API & Integrations", L.PROD + ("/en/platform/" if loc == "en" else "/fr/platform/"), True)]
    solutions = [(s[loc]["title"], "solutions/#%s" % s["slug"], False) for s in L.SOLUTIONS]
    industries = [(i[loc]["title"], "industries/#%s" % i["slug"], False) for i in L.INDUSTRIES]
    services = [(s[loc]["title"], "services/#%s" % s["slug"], False) for s in L.SERVICES]
    if loc == "en":
        learn = [("PQC knowledge center (12)", L.PROD + "/en/pqc/", True),
                 ("Glossary (50 terms)", L.PROD + "/en/glossary/", True),
                 ("The method, five phases", L.PROD + "/en/method/", True),
                 ("Articles (8)", L.PROD + "/en/blog/", True)]
        company = [("About", L.PROD + "/en/about/", True), ("Proof — the registry", L.PROD + "/en/proof/", True),
                   ("Pricing", L.PROD + "/en/pricing/", True), ("Contact", L.PROD + "/en/contact/", True),
                   ("Advisories", L.PROD + "/en/advisories/", True)]
        ks = "Platform", "Solutions", "Industries", "Services", "Learn", "Company"
    else:
        learn = [("Centre de connaissance PQC (12)", L.PROD + "/fr/pqc/", True),
                 ("Glossaire (50 termes)", L.PROD + "/fr/glossary/", True),
                 ("La méthode, cinq phases", L.PROD + "/fr/method/", True),
                 ("Articles (8)", L.PROD + "/fr/blog/", True)]
        company = [("À propos", L.PROD + "/fr/about/", True), ("Preuve — le registre", L.PROD + "/fr/proof/", True),
                   ("Tarifs", L.PROD + "/fr/pricing/", True), ("Contact", L.PROD + "/fr/contact/", True),
                   ("Advisories", L.PROD + "/fr/advisories/", True)]
        ks = "Plateforme", "Solutions", "Secteurs", "Services", "Apprendre", "Entreprise"
    return list(zip(ks, [sol, solutions, industries, services, learn, company]))


def _chrome(loc, path, title, desc, body_html, current):
    depth = 0 if path == "index" else 1
    home = "index.html" if depth == 0 else "../index.html"
    if path == "index":
        other = "../%s/index.html" % ("fr" if loc == "en" else "en")
    else:
        other = "../../%s/%s/index.html" % ("fr" if loc == "en" else "en", path)
    head = L.header(loc, other, None, None, home)
    ov = L.overlay(loc, _nav_links(loc), L.proof_card(loc), current)
    adv = L.advisory(loc, L.PROD + ("/en/advisories/" if loc == "en" else "/fr/advisories/"))
    ftr = L.footer(loc, _footer_cols(loc), "Fraunces · Archivo · IBM Plex Mono")
    mb = L.mbar(loc, home, L.PROD + ("/en/pqc-scan/" if loc == "en" else "/fr/pqc-scan/"))
    full = adv + head + ov + body_html + ftr + mb
    return L.page(loc, title, desc, full, depth, ["base.css", "ledger.css"])


# ---------------------------------------------------------------------------
# La une — page d'accueil du journal
# ---------------------------------------------------------------------------
def _home(loc):
    if loc == "en":
        k = "Post-quantum cryptography, engineered — est. 2024"
        h1 = 'Cryptography has a <span class="accent">deadline</span>.'
        stand = ("Most estates cannot list where RSA and ECC sit in their own systems. "
                 "The schedule is public, the inventory is not — we build the instruments "
                 "that close that gap: discovery, cryptographic bill of materials, "
                 "assessment, migration, governed orchestration.")
        cta1, cta2 = "Get started", "Scan an endpoint"
        date = "Vol. I — %s" % L.TODAY
        sched_t = "The public schedule"
        sched = ["FIPS 203 · 204 · 205 — final, Aug. 2024",
                 "NIST IR 8547 — final, Oct. 2026",
                 "Deprecation of quantum-vulnerable public-key algorithms — 2030",
                 "Disallowance — 2035"]
        sec1_t, sec1_m = "The platform", "Five instruments, one chain — the transformation as a system, not a calendar."
        sec2_t, sec2_m = "Solutions", "Eight transformations, each told in three acts — situation, mechanism, deployment."
        sec3_t, sec3_m = "Industries", "Nine territories, each with its five-step threat chain, documented."
        sec4_t, sec4_m = "Services", "Ten engagements, each with its phases and deliverables, written down."
        sec5_t = "The proof, published"
        sec5_p = ("No screenshot marketing: every artifact the site cites is pinned by sha256 and "
                  "re-verified at every build. What you read is what we run.")
        closer_t = 'Start with the <em>inventory</em>.'
        closer_p = ("The first question is never the algorithm — it is where. One scan answers it "
                    "for an endpoint; one engagement answers it for an estate.")
        cta_c1, cta_c2 = "Talk to us", "Open the proof registry"
        more = "All %d →"
    else:
        k = "Cryptographie post-quantique, concrète — dep. 2024"
        h1 = 'La cryptographie a une <span class="accent">échéance</span>.'
        stand = ("La plupart des organisations ne savent pas lister où se trouvent RSA et ECC dans "
                 "leurs propres systèmes. Le calendrier est public, l'inventaire non — nous "
                 "construisons les instruments qui ferment cet écart : découverte, inventaire "
                 "cryptographique, évaluation, migration, orchestration gouvernée.")
        cta1, cta2 = "Démarrer", "Scanner un point"
        date = "Vol. I — %s" % L.TODAY
        sched_t = "Le calendrier public"
        sched = ["FIPS 203 · 204 · 205 — définitifs, août 2024",
                 "NIST IR 8547 — définitif, oct. 2026",
                 "Dépréciation des algorithmes à clé publique vulnérables — 2030",
                 "Interdiction — 2035"]
        sec1_t, sec1_m = "La plateforme", "Cinq instruments, une chaîne — la transformation comme système, pas comme calendrier."
        sec2_t, sec2_m = "Solutions", "Huit transformations, chacune en trois actes — situation, mécanisme, déploiement."
        sec3_t, sec3_m = "Secteurs", "Neuf territoires, chacun avec sa chaîne de menace en cinq étapes, documentée."
        sec4_t, sec4_m = "Services", "Dix engagements, chacun avec ses phases et livrables, par écrit."
        sec5_t = "La preuve, publiée"
        sec5_p = ("Aucun marketing par capture : chaque artefact cité par le site est épinglé par sha256 et "
                  "revérifié à chaque build. Ce que vous lisez est ce que nous exécutons.")
        closer_t = 'Commencez par l\u2019<em>inventaire</em>.'
        closer_p = ("La première question n'est jamais l'algorithme — c'est où. Un scan y répond "
                    "pour un point ; un engagement y répond pour un parc.")
        cta_c1, cta_c2 = "Parler à nous", "Ouvrir le registre de preuve"
        more = "Les %d →"

    hero = ('<section class="hero"><div class="container"><div class="hero__grid">'
            '<div><p class="kicker hero__k"><span class="rule"></span>%s</p>'
            '<h1 class="hero__title">%s</h1>'
            '<p class="hero__stand">%s</p>'
            '<div class="hero__cta">'
            '<a class="btn btn--solid" href="platform/">%s</a>'
            '<a class="lnk" href="%s">%s <span class="arr">↗</span></a>'
            "</div></div>"
            '<aside class="hero__meta"><dl>'
            '<div><dt>%s</dt><dd class="mono">%s</dd></div>'
            '<div><dt>%s</dt><dd>%s</dd></div>'
            "</dl></aside></div></div></section>") % (
        esc(k), h1, esc(stand), esc(cta1),
        esc(L.PROD + ("/en/pqc-scan/" if loc == "en" else "/fr/pqc-scan/")), esc(cta2),
        esc("Edition" if loc == "en" else "Édition"), esc(date),
        esc(sched_t), "<br>".join('<span style="white-space:nowrap">— '+ esc(s)+"</span>" for s in sched))

    chain = ('<section class="chain" aria-label="%s"><div class="container chain__in">%s</div></section>') % (
        esc("The chain" if loc == "en" else "La chaîne"),
        "".join('<div class="chain__st"><span class="chain__n">%s</span>'
                '<p class="chain__t">%s</p><p class="chain__m">%s</p>'
                '<p class="chain__mod">%s</p></div>' % (
                    esc("%02d" % (i + 1)),
                    esc(c[1] if loc == "en" else c[2]),
                    esc(c[3] if loc == "en" else c[4]),
                    esc(c[5] or ""))
                for i, c in enumerate(L.CHAIN)))

    facts = ('<section class="container" aria-label="%s"><div class="facts">%s</div></section>') % (
        esc("Measured facts" if loc == "en" else "Faits mesurés"),
        "".join('<div class="facts__c"><p class="facts__v">%s</p><p class="facts__k">%s</p></div>' % (esc(v), esc(kk))
                for v, kk in _facts(loc)))

    plat_rows = _idx_rows(loc, [
        (mid, name, metric) for mid, name, _fr, metric, _mfr in
        [(m[0], m[1], m[2], m[3], m[4]) for m in L.MODULES]], "platform/")
    sec1 = ('<section class="sect"><div class="container">'
            '<div class="sect__head"><span class="sect__no">01</span><h2 class="sect__t">%s</h2>'
            '<a class="sect__more" href="platform/">%s</a></div>'
            '<p class="sect__intro">%s</p>%s</div></section>') % (
        esc(sec1_t), esc("Open the platform →" if loc == "en" else "Ouvrir la plateforme →"),
        esc(sec1_m), plat_rows)

    # Le territoire : solutions/industries/services en une section — 3 colonnes compactes
    def terr(col_title, items, all_lbl, href):
        rows = "".join('<a href="%s#%s">%s <span class="arr">→</span></a>'
                       % (esc(href), esc(i["slug"]), esc(i[loc]["title"])) for i in items[:5])
        return ('<div class="terr"><p class="terr__k">%s <b>%d</b></p>%s'
                '<a class="terr__all" href="%s">%s</a></div>') % (
            esc(col_title), len(items), rows, esc(href), esc(all_lbl))

    if loc == "en":
        terr_t, terr_m = "The territory", "Where the transition lands — by transformation, by sector, by engagement."
        sol_l, ind_l, srv_l = "All 8 solutions →", "All 9 industries →", "All 10 services →"
    else:
        terr_t, terr_m = "Le territoire", "Où la transition atterrit — par transformation, par secteur, par engagement."
        sol_l, ind_l, srv_l = "Les 8 solutions →", "Les 9 secteurs →", "Les 10 services →"
    territory = ('<section class="sect" style="border-top:1px solid var(--line)"><div class="container">'
                 '<div class="sect__head"><span class="sect__no">02</span><h2 class="sect__t">%s</h2></div>'
                 '<p class="sect__intro">%s</p>'
                 '<div class="territory">%s%s%s</div></div></section>') % (
        esc(terr_t), esc(terr_m),
        terr("Solutions", L.SOLUTIONS, sol_l, "solutions/"),
        terr("Industries", L.INDUSTRIES, ind_l, "industries/"),
        terr("Services", L.SERVICES, srv_l, "services/"))

    sec5 = ('<section class="sect" style="border-top:1px solid var(--line)"><div class="container">'
            '<div class="sect__head"><span class="sect__no">03</span><h2 class="sect__t">%s</h2></div>'
            '<div class="split"><div class="prose"><p>%s</p>'
            '<div class="note" style="margin-top:1.4rem">%s</div></div>'
            '<aside class="split__aside"><span class="kicker">%s</span>'
            '%s</aside></div></div></section>') % (
        esc(sec5_t), esc(sec5_p),
        esc("Five artifacts, sha256-verified at every build — the registry is open: /proof." if loc == "en"
            else "Cinq artefacts, sha256 vérifiés à chaque build — le registre est ouvert : /proof."),
        esc("Colophon" if loc == "en" else "Colophon"),
        "".join("<p>— %s · <span class=\"mono\">%s…</span> · %s B</p>" % (
            esc(n.replace("__reference.json", "").replace(".json", "").replace("_", " ")),
            esc(sha[:12]), format(nb, ","))
            for n, (sha, nb) in sorted(L.PINS.items())))

    closer = ('<section class="closer"><div class="container closer__in">'
              '<div><p class="kicker" style="margin:0 0 1rem">%s</p>'
              '<h2 class="closer__t">%s</h2></div>'
              '<div class="closer__aside"><p>%s</p>'
              '<a class="btn" href="%s">%s</a>'
              '<a class="lnk" href="%s">%s <span class="arr">↗</span></a>'
              "</div></div></section>") % (
        esc("Next step" if loc == "en" else "Étape suivante"),
        closer_t, esc(closer_p),
        esc(L.PROD + ("/en/contact/" if loc == "en" else "/fr/contact/")), esc(cta_c1),
        esc(L.PROD + ("/en/proof/" if loc == "en" else "/fr/proof/")), esc(cta_c2))

    body = hero + chain + facts + sec1 + territory + sec5 + closer
    title = "Harch Security — %s" % ("Post-quantum cryptography, engineered" if loc == "en" else "Cryptographie post-quantique, concrète")
    desc = ("The instruments of the post-quantum transition: inventory, assessment, "
            "migration, orchestration — with published proof." if loc == "en" else
            "Les instruments de la transition post-quantique : inventaire, évaluation, "
            "migration, orchestration — avec preuve publiée.")
    return _chrome(loc, "index", title, desc, body, "index.html")


def _facts(loc):
    c = L.EXP_COUNTS
    if loc == "en":
        return [(str(c["cbom_assets"]), "assets in the laboratory CBOM"),
                (str(len(L.MIG["paths"])), "dependency paths walked"),
                (str(len(L.MIG["work_packages"])), "migration work packages"),
                (str(c["impacts"]), "impacts confirmed+potential"),
                (str(c["exposure_classes"]["quantum-exposed"]), "assets quantum-exposed"),
                (str(len(L.PINS)), "artifacts sha256-pinned")]
    return [(str(c["cbom_assets"]), "actifs dans le CBOM de laboratoire"),
            (str(len(L.MIG["paths"])), "chemins de dépendance parcourus"),
            (str(len(L.MIG["work_packages"])), "lots de travail de migration"),
            (str(c["impacts"]), "impacts confirmés+potentiels"),
            (str(c["exposure_classes"]["quantum-exposed"]), "actifs exposés au quantique"),
            (str(len(L.PINS)), "artefacts épinglés sha256")]


def _idx_rows(loc, items, href_prefix):
    rows = []
    for i, (slug, title, meta) in enumerate(items):
        rows.append('<a class="idx__row" href="%s#%s">'
                    '<span class="idx__n">%s</span>'
                    '<span class="idx__t">%s</span>'
                    '<span class="idx__m">%s</span>'
                    '<span class="idx__a">↗</span></a>'
                    % (esc(href_prefix), esc(slug), esc("%02d" % (i + 1)), esc(title), esc(meta)))
    return '<div class="idx">%s</div>' % "".join(rows)


def _hero_page(loc, kicker, title, sub, metas):
    return ('<section class="page-hd"><div class="container">'
            '<p class="kicker page-hd__k"><span class="rule" style="display:inline-block;width:2.2rem;height:1px;background:var(--accent);vertical-align:middle;margin-right:.7rem"></span>%s</p>'
            '<h1 class="page-hd__t">%s</h1><p class="page-hd__s">%s</p>'
            '<div class="page-hd__meta">%s</div></div></section>') % (
        esc(kicker), esc(title), esc(sub),
        "".join('<span>%s</span>' % esc(m) for m in metas))


# ---------------------------------------------------------------------------
# Platform — vue d'ensemble des instruments
# ---------------------------------------------------------------------------
def _platform(loc):
    if loc == "en":
        k = "Platform · the five instruments"
        t = "The Transformation Platform"
        sub = ("One chain — discovery, inventory, assessment, migration, orchestration — "
               "carried by five instruments. Each reads the same governed artifacts; "
               "each publishes its own fingerprints.")
        metas = ["M1–M5 · API & Integrations", "laboratory data, read-only",
                 "5 artifacts sha256-pinned"]
        chain_t = "How the chain carries"
        rows_intro = ("What each instrument does, on the record — expand a row for the "
                      "measured detail. The instrument experience itself is prototyped "
                      "separately, as Prototype B.")
        ledger_t = "The engagement record, on the table"
        ledger_p = ("Every instrument on this page reads pinned artifacts — the same five, "
                    "byte-verified at every build. This table is the abbreviated registry; "
                    "the full dossier lives at /proof.")
        closer_t = "See it run on an endpoint."
        closer_p = "M5 is the free instrument: one hostname, one handshake, published properties only."
        rows = []
        for i, (mid, name, _fr, metric, _mfr) in enumerate([(m[0], m[1], m[2], m[3], m[4]) for m in L.MODULES]):
            detail = _mod_detail(loc, mid)
            rows.append(('<div class="idx__row idx__row--expand" role="button" tabindex="0" data-idx-expand '
                         'aria-expanded="false" id="%s">'
                         '<span class="idx__n">%s</span><span class="idx__t">%s</span>'
                         '<span class="idx__m">%s</span><span class="idx__a"></span></div>'
                         '<div class="idx__body">%s</div>')
                        % (esc(mid), esc(mid), esc(name), esc(metric), detail))
        api_row = ('<a class="idx__row" href="%s"><span class="idx__n">API</span>'
                   '<span class="idx__t">%s</span><span class="idx__m">%s</span>'
                   '<span class="idx__a">↗</span></a>') % (
            esc(L.PROD + "/en/platform/"), esc("API & Integrations"),
            esc("the integration surface — documented endpoints, CBOM specs"))
    else:
        k = "Plateforme · les cinq instruments"
        t = "La plateforme de transformation"
        sub = ("Une chaîne — découverte, inventaire, évaluation, migration, orchestration — "
               "portée par cinq instruments. Chacun lit les mêmes artefacts gouvernés ; "
               "chacun publie ses propres empreintes.")
        metas = ["M1–M5 · API & Intégrations", "données de laboratoire, lecture seule",
                 "5 artefacts épinglés sha256"]
        chain_t = "Comment la chaîne se transmet"
        rows_intro = ("Ce que fait chaque instrument, sur le registre — dépliez une ligne pour le "
                      "détail mesuré. L'expérience instrument elle-même est prototypée à part, "
                      "en Prototype B.")
        ledger_t = "Le registre d'engagement, sur table"
        ledger_p = ("Chaque instrument de cette page lit des artefacts épinglés — les mêmes cinq, "
                    "vérifiés octet par octet à chaque build. Ce tableau est le registre abrégé ; "
                    "le dossier complet vit à /proof.")
        closer_t = "Voyez-le tourner sur un point."
        closer_p = "M5 est l'instrument libre : un nom d'hôte, une poignée de main, propriétés publiées."
        rows = []
        for i, (mid, _en, fr, _m1, mfr) in enumerate([(m[0], m[1], m[2], m[3], m[4]) for m in L.MODULES]):
            detail = _mod_detail(loc, mid)
            rows.append(('<div class="idx__row idx__row--expand" role="button" tabindex="0" data-idx-expand '
                         'aria-expanded="false" id="%s">'
                         '<span class="idx__n">%s</span><span class="idx__t">%s</span>'
                         '<span class="idx__m">%s</span><span class="idx__a"></span></div>'
                         '<div class="idx__body">%s</div>')
                        % (esc(mid), esc(mid), esc(fr), esc(mfr), detail))
        api_row = ('<a class="idx__row" href="%s"><span class="idx__n">API</span>'
                   '<span class="idx__t">%s</span><span class="idx__m">%s</span>'
                   '<span class="idx__a">↗</span></a>') % (
            esc(L.PROD + "/fr/platform/"), esc("API & Intégrations"),
            esc("la surface d'intégration — points d'entrée documentés, spécifications CBOM"))

    hd = _hero_page(loc, k, t, sub, metas)

    chainfig = _chain_figure(loc)

    rows_html = ('<section class="sect"><div class="container">'
                 '<div class="sect__head"><span class="sect__no">01</span>'
                 '<h2 class="sect__t">%s</h2></div><p class="sect__intro">%s</p>'
                 '<div class="idx">%s%s</div></div></section>') % (
        esc("The five instruments" if loc == "en" else "Les cinq instruments"),
        esc(rows_intro), "".join(rows), api_row)

    ledger = ('<section class="sect" style="border-top:1px solid var(--line)"><div class="container">'
              '<div class="sect__head"><span class="sect__no">02</span><h2 class="sect__t">%s</h2></div>'
              '<p class="sect__intro">%s</p>'
              '<table class="tbl"><thead><tr><th>%s</th><th>sha256</th><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table>'
              "</div></section>") % (
        esc(ledger_t), esc(ledger_p),
        esc("artifact" if loc == "en" else "artefact"),
        esc("bytes" if loc == "en" else "octets"),
        esc("recorded content" if loc == "en" else "contenu enregistré"),
        "".join("<tr><td>%s</td><td class=\"mono\">%s…</td><td>%s</td><td>%s</td></tr>" % (
            esc(n.replace("__reference.json", "").replace(".json", "").replace("_", " ")),
            esc(sha[:16]), format(nb, ","),
            esc({"cbom": "CBOM example witness", "migration": "173 paths, 37 packages",
                 "orchestration": "governed program", "assessment": "87-asset exposure set",
                 "ecnull_case": "founder case replay"}.get(
                n.split("__")[0].replace("_case", ""), "laboratory artifact")))
            for n, (sha, nb) in sorted(L.PINS.items())))

    closer = ('<section class="closer"><div class="container closer__in">'
              '<div><h2 class="closer__t">%s</h2></div>'
              '<div class="closer__aside"><p>%s</p>'
              '<a class="btn btn--solid" href="%s">%s</a></div></div></section>') % (
        closer_t, esc(closer_p),
        esc(L.PROD + ("/en/pqc-scan/" if loc == "en" else "/fr/pqc-scan/")),
        esc("Run the free scan" if loc == "en" else "Lancer le scan libre"))

    body = hd + chainfig + rows_html + ledger + closer
    return _chrome(loc, "platform",
                   "%s | Harch Security" % ("The Transformation Platform" if loc == "en" else "La plateforme de transformation"),
                   sub, body, "platform/")


def _mod_detail(loc, mid):
    """Détail réel par module — chiffres lus des artefacts épinglés."""
    c = L.EXP_COUNTS
    d = {
        "M1": {
            "en": [("What it does", "Walks the cryptographic bill of materials: every asset, every relation, and the blind spots carried with them."),
                   ("On the record", "%d lab assets classified by exposure — %d quantum-exposed, %d not assessable, %d unknowns recorded." % (c["cbom_assets"], c["exposure_classes"]["quantum-exposed"], c["exposure_classes"]["not-assessable"], c["unknown_exposure"])),
                   ("The discipline", "An inventory that hides its limits is already a lie — blind spots ship in first position.")],
            "fr": [("Ce qu'il fait", "Parcourt la nomenclature cryptographique : chaque actif, chaque relation, et les angles morts portés avec eux."),
                   ("Sur le registre", "%d actifs de labo classés par exposition — %d exposés au quantique, %d non évaluables, %d inconnus enregistrés." % (c["cbom_assets"], c["exposure_classes"]["quantum-exposed"], c["exposure_classes"]["not-assessable"], c["unknown_exposure"])),
                   ("La discipline", "Un inventaire qui cache ses limites est déjà un mensonge — les angles morts partent en première position.")],
        },
        "M2": {
            "en": [("What it does", "Follows exposure through explicit dependency paths, hop by hop, with the evidence reference on every edge."),
                   ("On the record", "173 paths over the lab estate, max depth %d — every hop carries its relation id and state." % L.MIG["max_depth"]),
                   ("Why paths matter", "Blast radius is a graph property: replacing an algorithm touches everything confirmed downstream.")],
            "fr": [("Ce qu'il fait", "Suit l'exposition à travers des chemins de dépendance explicites, saut par saut, avec la référence de preuve sur chaque arête."),
                   ("Sur le registre", "173 chemins sur le parc de labo, profondeur max %d — chaque saut porte son id de relation et son état." % L.MIG["max_depth"]),
                   ("Pourquoi les chemins", "Le rayon d'impact est une propriété de graphe : remplacer un algorithme touche tout ce qui est confirmé en aval.")],
        },
        "M3": {
            "en": [("What it does", "Turns approval into a governed, human decision — proposed, drifted, re-approved, each state recorded with its store version."),
                   ("On the record", "The founder case replayed across %d store versions: approval, drift, re-validation chain on record." % len(L.ECNULL["stages"])),
                   ("The rule", "No transformation executes on a decision nobody can reconstruct afterwards.")],
            "fr": [("Ce qu'il fait", "Fait de l'approbation une décision gouvernée et humaine — proposée, dérivée, ré-approuvée, chaque état enregistré avec sa version de store."),
                   ("Sur le registre", "Le cas fondateur rejoué sur %d versions de store : approbation, dérive, chaîne de re-validation enregistrées." % len(L.ECNULL["stages"])),
                   ("La règle", "Aucune transformation ne s'exécute sur une décision que personne ne peut reconstruire après coup.")],
        },
        "M4": {
            "en": [("What it does", "Computes the execution order: 37 work packages, blockers cited, coordination edges and cycles made visible before anything moves."),
                   ("On the record", "37 packages, 37 scenarios, %d verifications green — scope fidelity recomputed, not asserted." % len(L.ORCH["verifications"])),
                   ("The difference", "An order, never a calendar: dates are a governance decision, dependencies are a fact.")],
            "fr": [("Ce qu'il fait", "Calcule l'ordre d'exécution : 37 lots de travail, bloqueurs cités, arêtes de coordination et cycles rendus visibles avant tout mouvement."),
                   ("Sur le registre", "37 lots, 37 scénarios, %d vérifications au vert — fidélité du périmètre recalculée, pas déclarée." % len(L.ORCH["verifications"])),
                   ("La différence", "Un ordre, jamais un calendrier : les dates sont une décision de gouvernance, les dépendances un fait.")],
        },
        "M5": {
            "en": [("What it does", "One hostname, one TLS handshake per layer, published properties only — the identity layer and the transport layer, each classified against NIST IR 8547."),
                   ("On the record", "The charter is published: no probing, no implementation testing, results not stored. The verdict cites the published schedule."),
                   ("Where it runs", "The free instrument runs in production — this prototype links there rather than simulating a scan.")],
            "fr": [("Ce qu'il fait", "Un nom d'hôte, une poignée de main TLS par couche, propriétés publiées — couche identité et couche transport, chacune classée contre NIST IR 8547."),
                   ("Sur le registre", "La charte est publiée : pas de sondage, pas de test d'implémentation, résultats non conservés. Le verdict cite le calendrier publié."),
                   ("Où il tourne", "L'instrument libre tourne en production — ce prototype pointe là plutôt que de simuler un scan.")],
        },
    }
    parts = d[mid][loc]
    return ('<div class="acts" style="grid-template-columns:repeat(3,1fr)">%s</div>'
            '<p class="mono" style="font-size:10.5px;color:var(--ink-3)">%s</p>') % (
        "".join('<div class="act"><b>%s</b><span>%s</span></div>' % (esc(b), esc(s)) for b, s in parts),
        esc("Instrument experience → Prototype B « Instrument » (separate prototype)" if loc == "en"
            else "Expérience instrument → Prototype B « Instrument » (prototype séparé)"))


def _chain_figure(loc):
    """La chaîne en figure SVG — 5 phases, noms sur 2 lignes si besoin, subs sans coupe."""
    W, H = 1180, 230
    SUBS = {
        "discovery": ("estate observed", "état observé"),
        "cbom": ("assets + blind spots", "actifs + angles morts"),
        "assessment": ("classed, confirmed", "classée, confirmée"),
        "migration": ("paths + packages", "chemins + lots"),
        "orchestration": ("order, not dates", "l'ordre, pas des dates"),
    }
    parts = []
    x = 24
    for i, c in enumerate(L.CHAIN):
        w = 216
        name = c[1] if loc == "en" else c[2]
        words = name.split(" ")
        if len(words) > 2:
            l1, l2 = " ".join(words[:2]), " ".join(words[2:])
        elif len(words) == 2 and len(name) > 14:
            l1, l2 = words[0], " ".join(words[1:])
        else:
            l1, l2 = name, ""
        sub = SUBS[c[0]][0 if loc == "en" else 1]
        parts.append(('<g>'
                      '<rect x="%d" y="34" width="%d" height="128" fill="none" stroke="rgba(28,25,19,.42)" stroke-width="1"/>'
                      '<rect x="%d" y="34" width="%d" height="3" fill="#963A1E"/>'
                      '<text x="%d" y="22" font-family="IBM Plex Mono" font-size="10" letter-spacing="2" fill="rgba(28,25,19,.55)">%s</text>'
                      '<text x="%d" y="74" font-family="Fraunces" font-size="19" fill="#1C1913">%s</text>'
                      '<text x="%d" y="97" font-family="Fraunces" font-size="19" fill="#1C1913">%s</text>'
                      '<text x="%d" y="126" font-family="Archivo" font-size="11.5" fill="rgba(28,25,19,.62)">%s</text>'
                      '<text x="%d" y="148" font-family="IBM Plex Mono" font-size="10" letter-spacing="1.2" fill="#963A1E">%s</text>'
                      '</g>') % (
            x, w, x, 42, x, "%02d" % (i + 1), x + 18, esc(l1), x + 18, esc(l2),
            x + 18, esc(sub), x + 18, esc(c[5] or "")))
        if i < 4:
            parts.append('<line x1="%d" y1="98" x2="%d" y2="98" stroke="rgba(28,25,19,.42)" stroke-width="1" stroke-dasharray="3 5"/>'
                         '<path d="M%d 98 l-8 -4 v8 z" fill="rgba(28,25,19,.42)"/>' % (x + w + 4, x + w + 18, x + w + 18))
        x += w + 26
    svg = ('<svg viewBox="0 0 %d %d" role="img" aria-label="%s" style="width:100%%;height:auto;display:block">'
           "%s</svg>") % (W, H, esc("The chain, five phases" if loc == "en" else "La chaîne, cinq phases"), "".join(parts))
    return ('<section class="sect" style="padding-top:2.6rem"><div class="container">'
            '<figure class="fig--chain"><div style="padding:1.4rem 1.6rem">%s</div>'
            '<figcaption class="fig__cap" style="border-top:1px solid var(--line);padding:.65rem 1rem;display:flex;justify-content:space-between;gap:1rem">'
            "<b>%s</b><span>%s</span></figcaption></figure></div></section>") % (
        svg, esc("Fig. 01 — the chain" if loc == "en" else "Fig. 01 — la chaîne"),
        esc("five phases, terminology of the record" if loc == "en" else "cinq phases, terminologie du registre"))


# ---------------------------------------------------------------------------
# Solutions — 8 transformations en trois actes
# ---------------------------------------------------------------------------
def _solutions(loc):
    d = L.SOLUTION_ACTS
    if loc == "en":
        k = "Solutions · eight transformations"
        t = "Solutions"
        sub = "Eight transformations, each told the same way: the situation, the mechanism, the deployment. No feature lists — acts."
        metas = ["8 solutions", "three acts each", "from the recorded engagements"]
        closer_t = "Not sure which transformation you are in?"
        closer_p = "The wizard maps your environment to the controls that matter — it runs in production today."
    else:
        k = "Solutions · huit transformations"
        t = "Solutions"
        sub = "Huit transformations, racontées de la même façon : la situation, le mécanisme, le déploiement. Pas de listes de fonctionnalités — des actes."
        metas = ["8 solutions", "trois actes chacune", "issues des engagements enregistrés"]
        closer_t = "Vous ne savez pas dans quelle transformation vous êtes ?"
        closer_p = "L'assistant associe votre environnement aux contrôles qui comptent — il tourne en production."
    hd = _hero_page(loc, k, t, sub, metas)
    rows = []
    for i, s in enumerate(L.SOLUTIONS):
        acts = d[s["slug"]][loc]
        acts_html = "".join('<div class="act"><b>%s</b><span>%s</span></div>' % (esc(a[0]), a[2]) for a in acts)
        rows.append('<div class="idx__row idx__row--expand" role="button" tabindex="0" data-idx-expand '
                    'aria-expanded="false" id="%s">'
                    '<span class="idx__n">%s</span><span class="idx__t">%s</span>'
                    '<span class="idx__m">%s</span><span class="idx__a"></span></div>'
                    '<div class="idx__body"><div class="acts">%s</div></div>'
                    % (esc(s["slug"]), esc("%02d" % (i + 1)), esc(s[loc]["title"]), esc(s[loc]["claim"]), acts_html))
    body_rows = ('<section class="sect"><div class="container">'
                 '<div class="idx">%s</div></div></section>') % "".join(rows)
    closer = ('<section class="closer"><div class="container closer__in">'
              '<div><h2 class="closer__t">%s</h2></div>'
              '<div class="closer__aside"><p>%s</p>'
              '<a class="btn" href="%s">%s</a></div></div></section>') % (
        closer_t, esc(closer_p),
        esc(L.PROD + ("/en/contact/?topic=solutions" if loc == "en" else "/fr/contact/?topic=solutions")),
        esc("Open the wizard" if loc == "en" else "Ouvrir l'assistant"))
    body = hd + body_rows + closer
    return _chrome(loc, "solutions", "Solutions | Harch Security", sub, body, "solutions/")


# ---------------------------------------------------------------------------
# Industries — 9 chaînes de menace réelles
# ---------------------------------------------------------------------------
def _industries(loc):
    if loc == "en":
        k = "Industries · nine territories"
        t = "Industries"
        sub = ("Where fraud, regulation and adversaries concentrate differs by territory — "
               "so does the cryptography that carries them. Nine territories, each with its "
               "five-step threat chain, documented.")
        metas = ["9 industries", "five steps per chain", "each step cites its control"]
        step_lbl = "The chain, five steps"
        closer_t = "Your territory, on record."
        closer_p = "Every chain step cites the documented priority that keeps it shut. The full sector pages run in production."
    else:
        k = "Secteurs · neuf territoires"
        t = "Secteurs"
        sub = ("Là où fraude, régulation et adversaires se concentrent change selon le territoire — "
               "la cryptographie qui les porte aussi. Neuf territoires, chacun avec sa chaîne "
               "de menace en cinq étapes, documentée.")
        metas = ["9 secteurs", "cinq étapes par chaîne", "chaque étape cite son contrôle"]
        step_lbl = "La chaîne, cinq étapes"
        closer_t = "Votre territoire, sur le registre."
        closer_p = "Chaque étape de la chaîne cite la priorité documentée qui la garde fermée. Les pages secteur complètes tournent en production."
    hd = _hero_page(loc, k, t, sub, metas)
    rows = []
    for i, ind in enumerate(L.INDUSTRIES):
        steps = L.INDUSTRY_CHAINS[ind["slug"]][loc]
        steps_html = "".join(
            '<div class="step"><span class="no">%s</span><span class="st">%s</span><span>%s</span></div>'
            % (esc(s[0]), esc(s[1]), s[2]) for s in steps)
        rows.append('<div class="idx__row idx__row--expand" role="button" tabindex="0" data-idx-expand '
                    'aria-expanded="false" id="%s">'
                    '<span class="idx__n">%s</span><span class="idx__t">%s</span>'
                    '<span class="idx__m">%s</span><span class="idx__a"></span></div>'
                    '<div class="idx__body"><p class="mono" style="font-size:10.5px;color:var(--ink-3);margin:0 0 .6rem">%s</p>'
                    '<div class="steps">%s</div></div>'
                    % (esc(ind["slug"]), esc("%02d" % (i + 1)), esc(ind[loc]["title"]),
                       esc(ind[loc]["claim"]), esc(step_lbl), steps_html))
    body_rows = ('<section class="sect"><div class="container">'
                 '<div class="idx">%s</div></div></section>') % "".join(rows)
    closer = ('<section class="closer"><div class="container closer__in">'
              '<div><h2 class="closer__t">%s</h2></div>'
              '<div class="closer__aside"><p>%s</p>'
              '<a class="btn" href="%s">%s</a></div></div></section>') % (
        closer_t, esc(closer_p),
        esc(L.PROD + ("/en/industries/" if loc == "en" else "/fr/industries/")),
        esc("All territories ↗" if loc == "en" else "Tous les territoires ↗"))
    body = hd + body_rows + closer
    return _chrome(loc, "industries", "Industries | Harch Security", sub, body, "industries/")


# ---------------------------------------------------------------------------
# Services — 10 steppers réels
# ---------------------------------------------------------------------------
def _services(loc):
    if loc == "en":
        k = "Services · ten engagements"
        t = "Services"
        sub = ("Ten engagements, each documented as it runs: prerequisites, phases, deliverables. "
               "Published fees for assessments — the rest is scoped, not guessed.")
        metas = ["10 services", "phases and deliverables written down", "published-fee assessments"]
        phase_lbl = "Phases, as the engagement runs"
        closer_t = "The method, on record."
        closer_p = "Five phases, authorization rules, confidentiality — the method page documents how every engagement runs."
    else:
        k = "Services · dix engagements"
        t = "Services"
        sub = ("Dix engagements, documentés tels qu'ils se déroulent : prérequis, phases, livrables. "
               "Tarifs publiés pour les évaluations — le reste est cadré, pas deviné.")
        metas = ["10 services", "phases et livrables par écrit", "évaluations à tarif publié"]
        phase_lbl = "Les phases, telles que l'engagement se déroule"
        closer_t = "La méthode, sur le registre."
        closer_p = "Cinq phases, règles d'autorisation, confidentialité — la page méthode documente le déroulement de chaque engagement."
    hd = _hero_page(loc, k, t, sub, metas)
    rows = []
    for i, s in enumerate(L.SERVICES):
        phases = L.SERVICE_PHASES.get(s["slug"], {}).get(loc, [])
        steps_html = "".join(
            '<div class="step"><span class="no">%02d</span><span class="st">%s</span><span>%s</span></div>'
            % (j + 1, esc(p[1]), esc(p[2])) for j, p in enumerate(phases))
        rows.append('<div class="idx__row idx__row--expand" role="button" tabindex="0" data-idx-expand '
                    'aria-expanded="false" id="%s">'
                    '<span class="idx__n">%s</span><span class="idx__t">%s</span>'
                    '<span class="idx__m">%s</span><span class="idx__a"></span></div>'
                    '<div class="idx__body"><p class="mono" style="font-size:10.5px;color:var(--ink-3);margin:0 0 .6rem">%s</p>'
                    '<div class="steps">%s</div></div>'
                    % (esc(s["slug"]), esc("%02d" % (i + 1)), esc(s[loc]["title"]),
                       esc(s[loc]["claim"]), esc(phase_lbl), steps_html))
    body_rows = ('<section class="sect"><div class="container">'
                 '<div class="idx">%s</div></div></section>') % "".join(rows)
    closer = ('<section class="closer"><div class="container closer__in">'
              '<div><h2 class="closer__t">%s</h2></div>'
              '<div class="closer__aside"><p>%s</p>'
              '<a class="btn" href="%s">%s</a></div></div></section>') % (
        closer_t, esc(closer_p),
        esc(L.PROD + ("/en/method/" if loc == "en" else "/fr/method/")),
        esc("Read the method ↗" if loc == "en" else "Lire la méthode ↗"))
    body = hd + body_rows + closer
    return _chrome(loc, "services", "Services | Harch Security", sub, body, "services/")


def build():
    out = {}
    for loc in ("en", "fr"):
        out["%s/index" % loc] = _home(loc)
        out["%s/platform/index" % loc] = _platform(loc)
        out["%s/solutions/index" % loc] = _solutions(loc)
        out["%s/industries/index" % loc] = _industries(loc)
        out["%s/services/index" % loc] = _services(loc)
    return out
