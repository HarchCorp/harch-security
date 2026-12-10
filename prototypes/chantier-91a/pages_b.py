# -*- coding: utf-8 -*-
"""pages_b.py — Chantier 91A · Prototype B « Product Experience » (direction INSTRUMENT).

Pages EN/FR : index (vue plateforme), m1 (CBOM Explorer sur l'artefact
assessment — 87 actifs réels), m2 (Path Walker — 173 chemins réels),
m3 (Approval Flow — cas fondateur ec-null en 6 versions de store),
m4 (Migration Sequencer — 37 lots réels + vérifications), m5 (scanneur TLS —
charte et taxonomie, l'outil réel pointé, jamais simulé).
Toutes les données viennent des artefacts épinglés (proto_lib).
"""
import proto_lib as L

esc = L.esc

CLS_ORDER = ["quantum-exposed", "quantum-safe", "quantum-resistant-present",
             "legacy-deprecated", "not-assessable", "unclassified"]


def legend_short(loc, legend):
    """Légende raccourcie — une ligne lisible, la classe complète reste dans la table."""
    if loc == "en":
        return ("quantum-exposed = breaks against a quantum adversary · quantum-safe = resistant · "
                "legacy-deprecated = weak today · not-assessable = no algorithm observed, nothing claimed · "
                "resistant-present = already present · unclassified = recorded, not yet classed")
    return ("quantum-exposed = casse face à un adversaire quantique · quantum-safe = résistant · "
            "legacy-deprecated = faible aujourd'hui · not-assessable = aucun algorithme observé, rien affirmé · "
            "resistant-present = déjà présent · unclassified = enregistré, pas encore classé")


def _telem(loc):
    o = L.ORCH
    m = L.MIG
    a = L.ASSESS
    c = L.CBOM
    if loc == "en":
        pairs = [("engagement", o["engagement_id"]), ("cbom", c["id"]), ("assessment", a["id"]),
                 ("migration", m["id"]), ("orchestration", o["id"])]
        tag = "sha256 verified at build"
    else:
        pairs = [("engagement", o["engagement_id"]), ("cbom", c["id"]), ("assessment", a["id"]),
                 ("migration", m["id"]), ("orchestration", o["id"])]
        tag = "sha256 vérifié au build"
    inner = "".join('<span class="telem__b"><span class="tick">·</span>%s <b>%s</b></span>' % (esc(k), esc(v))
                    for k, v in pairs)
    return ('<div class="telem"><div class="telem__in">%s<span class="telem__b telem__ok">%s</span></div></div>'
            % (inner, esc(tag)))


def _rail(loc, current):
    if loc == "en":
        items = [("Overview", "index.html")] + [(m[0] + " " + m[1], "m%s/index.html" % m[0][1:].lower()) for m in L.MODULES]
        hint = 'modules <kbd>1</kbd>–<kbd>6</kbd> · data read-only'
    else:
        items = [("Vue d'ensemble", "index.html")] + [(m[0] + " " + m[2], "m%s/index.html" % m[0][1:].lower()) for m in L.MODULES]
        hint = 'modules <kbd>1</kbd>–<kbd>6</kbd> · données en lecture seule'
    links = "".join('<a class="modrail__a" href="%s"%s><span class="n">%s</span></a>' % (
        esc(href), ' aria-current="page"' if href == current else "", esc(t))
        for t, href in items)
    return ('<div class="modrail"><div class="modrail__in">%s<span class="modrail__hint">%s</span></div></div>'
            % (links, hint))


def _nav_links(loc):
    if loc == "en":
        return [("01", "Platform", "index.html", _mod_subs(loc)),
                ("02", "Solutions", L.PROD + "/en/solutions/", None),
                ("03", "Industries", L.PROD + "/en/industries/", None),
                ("04", "Services", L.PROD + "/en/services/", None),
                ("05", "Learn", L.PROD + "/en/pqc/", None),
                ("06", "Company", L.PROD + "/en/about/", None)]
    return [("01", "Plateforme", "index.html", _mod_subs(loc)),
            ("02", "Solutions", L.PROD + "/fr/solutions/", None),
            ("03", "Secteurs", L.PROD + "/fr/industries/", None),
            ("04", "Services", L.PROD + "/fr/services/", None),
            ("05", "Apprendre", L.PROD + "/fr/pqc/", None),
            ("06", "Entreprise", L.PROD + "/fr/about/", None)]


def _mod_subs(loc):
    out = []
    for mid, en, fr, _a, _b in L.MODULES:
        out.append((mid, en if loc == "en" else fr, "m%s/index.html" % mid[1:].lower()))
    return out


def _footer_cols(loc):
    plat = [("Overview", "index.html", False)] + [
        (m[0] + " " + (m[1] if loc == "en" else m[2]), "m%s/index.html" % m[0][1:].lower(), False)
        for m in L.MODULES]
    if loc == "en":
        sol = [(s["en"]["title"], L.PROD + "/en/solutions/" + s["slug"] + "/", True) for s in L.SOLUTIONS[:4]]
        ind = [(i["en"]["title"], L.PROD + "/en/industries/" + i["slug"] + "/", True) for i in L.INDUSTRIES[:4]]
        srv = [(s["en"]["title"], L.PROD + "/en/services/" + s["slug"] + "/", True) for s in L.SERVICES[:4]]
        learn = [("PQC knowledge center", L.PROD + "/en/pqc/", True), ("Glossary", L.PROD + "/en/glossary/", True),
                 ("Method", L.PROD + "/en/method/", True), ("Proof", L.PROD + "/en/proof/", True)]
        company = [("About", L.PROD + "/en/about/", True), ("Pricing", L.PROD + "/en/pricing/", True),
                   ("Contact", L.PROD + "/en/contact/", True), ("Advisories", L.PROD + "/en/advisories/", True)]
        ks = "Platform", "Solutions", "Industries", "Services", "Learn", "Company"
    else:
        sol = [(s["fr"]["title"], L.PROD + "/fr/solutions/" + s["slug"] + "/", True) for s in L.SOLUTIONS[:4]]
        ind = [(i["fr"]["title"], L.PROD + "/fr/industries/" + i["slug"] + "/", True) for i in L.INDUSTRIES[:4]]
        srv = [(s["fr"]["title"], L.PROD + "/fr/services/" + s["slug"] + "/", True) for s in L.SERVICES[:4]]
        learn = [("Centre PQC", L.PROD + "/fr/pqc/", True), ("Glossaire", L.PROD + "/fr/glossary/", True),
                 ("Méthode", L.PROD + "/fr/method/", True), ("Preuve", L.PROD + "/fr/proof/", True)]
        company = [("À propos", L.PROD + "/fr/about/", True), ("Tarifs", L.PROD + "/fr/pricing/", True),
                   ("Contact", L.PROD + "/fr/contact/", True), ("Advisories", L.PROD + "/fr/advisories/", True)]
        ks = "Plateforme", "Solutions", "Secteurs", "Services", "Apprendre", "Entreprise"
    return list(zip(ks, [plat, sol, ind, srv, learn, company]))


def _chrome(loc, path, title, desc, body_html, current, no_mbar=False):
    depth = 0 if path == "index" else 1
    home = "index.html" if depth == 0 else "../index.html"
    if depth == 0:
        other = "../%s/index.html" % ("fr" if loc == "en" else "en")
    else:
        other = "../../%s/%s/index.html" % ("fr" if loc == "en" else "en", path)
    head = L.header(loc, other, None, None, home)
    ov = L.overlay(loc, _nav_links(loc), L.proof_card(loc), current)
    adv = L.advisory(loc, L.PROD + ("/en/advisories/" if loc == "en" else "/fr/advisories/"))
    ftr = L.footer(loc, _footer_cols(loc), "Space Grotesk · IBM Plex Mono")
    mb = "" if no_mbar else L.mbar(loc, home, L.PROD + ("/en/pqc-scan/" if loc == "en" else "/fr/pqc-scan/"))
    rail = _rail(loc, current)
    full = adv + head + rail + ov + body_html + ftr + mb
    return L.page(loc, title, desc, full, depth, ["base.css", "instrument.css"],
                  body_attr=' data-no-mbar' if no_mbar else "")


# ---------------------------------------------------------------------------
# index — vue plateforme
# ---------------------------------------------------------------------------
def _index(loc):
    if loc == "en":
        k = "Harch Transformation Platform"
        t = 'The migration is a <span class="accent">system</span>, not a calendar.'
        sub = ("Five instruments over one governed chain — discovery, cryptographic inventory, "
               "assessment, migration, orchestration. Each reads the same pinned artifacts; "
               "the numbers below are read from them, not asserted.")
        ctas = "Open the instruments", "Read the charter"
        panel_k = "Engagement record"
        live = "read-only"
        mods_t = "The five instruments"
        mods_m = "Each module reads a pinned laboratory artifact — click through to the instrument experience."
        rec_t = "The engagement, in figures"
        note = ("Recorded run · demonstration — laboratory data, read-only. "
                "The platform engine never runs on this page.")
        fig_k = "How exposure propagates — the chain, read from the artifacts"
    else:
        k = "Plateforme de transformation Harch"
        t = 'La migration est un <span class="accent">système</span>, pas un calendrier.'
        sub = ("Cinq instruments sur une chaîne gouvernée — découverte, inventaire cryptographique, "
               "évaluation, migration, orchestration. Chacun lit les mêmes artefacts épinglés ; "
               "les chiffres ci-dessous sont lus dessus, pas déclarés.")
        ctas = "Ouvrir les instruments", "Lire la charte"
        panel_k = "Registre d'engagement"
        live = "lecture seule"
        mods_t = "Les cinq instruments"
        mods_m = "Chaque module lit un artefact de laboratoire épinglé — entrez dans l'expérience instrument."
        rec_t = "L'engagement, en chiffres"
        note = ("Run enregistré · démonstration — données de laboratoire, lecture seule. "
                "Le moteur de la plateforme ne tourne jamais ici.")
        fig_k = "Comment l'exposition se propage — la chaîne, lue des artefacts"

    qc = L.ORCH["quality"]["counts"]
    if loc == "en":
        rec_rows = [("CBOM assets, exposure-classed", L.EXP_COUNTS["cbom_assets"]),
                    ("Dependency paths", len(L.MIG["paths"])),
                    ("Work packages governed", qc["packages"]),
                    ("Impacts (confirmed+potential)", L.EXP_COUNTS["impacts"]),
                    ("Blocking reasons cited", qc["blocking_reasons"]),
                    ("Schedule cycles declared", qc["schedule_cycles"])]
    else:
        rec_rows = [("Actifs CBOM, classés", L.EXP_COUNTS["cbom_assets"]),
                    ("Chemins de dépendance", len(L.MIG["paths"])),
                    ("Lots gouvernés", qc["packages"]),
                    ("Impacts (confirmés+potentiels)", L.EXP_COUNTS["impacts"]),
                    ("Bloqueurs cités", qc["blocking_reasons"]),
                    ("Cycles déclarés", qc["schedule_cycles"])]

    hero = ('<section class="hero"><div class="container"><div class="hero__grid">'
            '<div><p class="kicker hero__k">%s</p><h1 class="hero__title">%s</h1>'
            '<p class="hero__sub">%s</p><div class="hero__cta">'
            '<a class="btn btn--solid" href="m1/index.html">%s</a>'
            '<a class="lnk" href="m5/index.html">%s <span class="arr">→</span></a>'
            "</div></div>"
            '<aside class="hero__panel"><div class="hero__panel-hd"><span>%s</span><span class="live">%s</span></div>'
            '<div class="hero__panel-bd">%s<div class="pins">%s</div></div></aside></div></div></section>') % (
        esc(k), t, esc(sub), esc(ctas[0]), esc(ctas[1]), esc(panel_k), esc(live),
        "".join('<div class="row"><span>%s</span><b>%s</b></div>' % (esc(kk), esc(str(v))) for kk, v in rec_rows),
        "".join('<div class="row"><span>%s</span><b>%s…</b></div>' % (esc(n.replace("__reference.json", "").replace(".json", "").replace("_", " ")), esc(sha[:10]))
                for n, (sha, nb) in sorted(L.PINS.items())))

    mods = ('<section class="sect"><div class="container">'
            '<div class="sect__head"><span class="kicker">%s</span><h2 class="sec__h">%s</h2></div>'
            '<p class="sect__intro" style="font-size:14px;color:var(--ink-2);max-width:60ch;margin:-.8rem 0 1.6rem">%s</p>'
            '<div class="mods">%s</div></div></section>') % (
        esc("M1–M5" if loc == "en" else "M1–M5"), esc(mods_t), esc(mods_m),
        "".join('<a class="mod" href="m%s/index.html"><span class="mod__badge">%s</span>'
                '<h3 class="mod__t">%s</h3><p class="mod__m">%s</p>'
                '<span class="mod__d"><span class="st">%s</span></span></a>' % (
                    m[0][1:].lower(), esc(m[0]), esc(m[1] if loc == "en" else m[2]),
                    esc(m[3] if loc == "en" else m[4]),
                    esc("instrument →" if loc == "en" else "instrument →"))
                for m in L.MODULES))

    chainfig = _chain_figure(loc)
    notesec = ('<section class="sect" style="border-top:1px solid var(--line)"><div class="container">'
               '<div class="lab"><div class="lab__hd"><span class="lab__k">%s</span>'
               '<span class="lab__src">%s <b>%s</b> · %s</span></div>'
               '<div class="lab__bd"><div class="readout">%s</div></div>'
               '<div class="lab__note">%s</div></div></div></section>') % (
        esc(rec_t), esc("engagement"), esc(L.ORCH["engagement_id"]),
        esc(L.ORCH["generated_at"][:10]),
        "".join('<div><span class="k">%s</span><span class="v">%s</span></div>' % (esc(kk), esc(str(v)))
                for kk, v in rec_rows),
        esc(note))
    body = hero + mods + chainfig + notesec
    title = "Harch Transformation Platform | Harch Security"
    return _chrome(loc, "index", title, sub, body, "index.html")


def _chain_figure(loc):
    m = L.MIG
    qc = L.EXP_COUNTS
    W, H = 1180, 210
    steps = [
        ("assets", str(qc["cbom_assets"]), "assessment exposure" if loc == "en" else "exposition assessment"),
        ("relations", str(qc["exposure_classes"]["quantum-exposed"] + qc["exposure_classes"]["legacy-deprecated"] + qc["exposure_classes"]["not-assessable"] + qc["exposure_classes"]["quantum-safe"] + qc["exposure_classes"]["quantum-resistant-present"] + qc["exposure_classes"]["unclassified"]), "classified" if loc == "en" else "classifiées"),
        ("impacts", str(qc["impacts"]), "confirmed + potential" if loc == "en" else "confirmés + potentiels"),
        ("paths", str(len(m["paths"])), "dependency edges walked" if loc == "en" else "arêtes de dépendance"),
        ("packages", str(len(m["work_packages"])), "governed scope" if loc == "en" else "périmètre gouverné"),
    ]
    x = 30
    parts = []
    for i, (name, val, sub) in enumerate(steps):
        w = 200
        parts.append(('<g>'
                      '<rect x="%d" y="34" width="%d" height="108" fill="none" stroke="rgba(234,229,215,.34)" stroke-width="1"/>'
                      '<rect x="%d" y="34" width="4" height="108" fill="#C29A55"/>'
                      '<text x="%d" y="22" font-family="IBM Plex Mono" font-size="9.5" letter-spacing="1.6" fill="rgba(234,229,215,.45)">%s</text>'
                      '<text x="%d" y="86" font-family="Space Grotesk" font-size="30" fill="#EAE5D7">%s</text>'
                      '<text x="%d" y="112" font-family="IBM Plex Mono" font-size="9.5" fill="rgba(234,229,215,.6)">%s</text>'
                      '</g>') % (
            x, w, x, x + 18, name.upper(), x + 18, esc(val), x + 18, esc(sub[:30])))
        if i < 4:
            parts.append('<line x1="%d" y1="88" x2="%d" y2="88" stroke="rgba(234,229,215,.34)" stroke-width="1" stroke-dasharray="3 4"/>'
                         '<path d="M%d 88 l-7 -4 v8 z" fill="rgba(234,229,215,.45)"/>' % (x + w + 8, x + w + 40, x + w + 40))
        x += w + 48
    svg = ('<svg viewBox="0 0 %d %d" role="img" aria-label="%s" style="width:100%%;height:auto;display:block">'
           '<rect x="8" y="0" width="4" height="%d" fill="rgba(234,229,215,.13)"/>%s</svg>') % (
        W, H, esc("The chain, read from the artifacts" if loc == "en" else "La chaîne, lue des artefacts"), H, "".join(parts))
    return ('<section class="sect"><div class="container"><figure class="fig">%s'
            '<figcaption class="fig__cap"><b>%s</b><span>%s</span></figcaption></figure></div></section>') % (
        svg, esc("Fig. 01 — propagation of exposure" if loc == "en" else "Fig. 01 — propagation de l'exposition"),
        esc("counts read from the pinned artifacts at build" if loc == "en" else "comptes lus des artefacts épinglés au build"))


# ---------------------------------------------------------------------------
# M1 — CBOM Explorer
# ---------------------------------------------------------------------------
def _m1(loc):
    a = L.ASSESS
    c = L.CBOM
    q = L.EXP_COUNTS
    if loc == "en":
        k = "M1 · CBOM Explorer"
        t = "Walk the cryptographic bill of materials"
        sub = ("Eighty-seven laboratory assets, each classified by what would break it — "
               "the exposure class carries its recorded basis, every row. Filter by class, "
               "or search an id; select a row for the recorded detail.")
        meta = ["assessment %s" % a["id"], "%s" % a["generated_at"][:10], "sha256 %s…" % L.ASSESS_SHA[:12]]
        chips_lbl = "Filter by exposure class"
        tbl_lbl = "The lab dataset behind the layer"
        cnt_lbl = "rows"
        rec_lbl = "Asset record"
        rec_hint = "Select a row — the recorded fields follow."
        blind_t = "What this CBOM does not see"
        blind_p = ("The discipline, rendered visible: the inventory ships its own blind spots "
                   "in first position. %d unknown exposures are recorded in the artifact — "
                   "an inventory that hides its limits is already a lie." % q["unknown_exposure"])
        cols = ("id · kind", "algorithm · family", "exposure class", "basis (why this class)")
        legend = ("classes — quantum-exposed: breaks against a quantum adversary · quantum-safe: resistant · "
                  "legacy-deprecated: weak today, independently of quantum · not-assessable: no algorithm "
                  "observed, nothing claimed · quantum-resistant-present: a resistant primitive already present · "
                  "unclassified: recorded, not classified yet")
        cols_hdr = ["asset", "kind", "algorithm", "family", "class", "basis"]
        closer_t = "From inventory to impact"
        closer_p = "The same data, walked as dependency paths — that is M2."
        note = "Recorded run · demonstration — laboratory data, read-only. The platform engine never runs on this page."
    else:
        k = "M1 · Explorateur CBOM"
        t = "Parcourir la nomenclature cryptographique"
        sub = ("Quatre-vingt-sept actifs de laboratoire, chacun classé par ce qui le casserait — "
               "la classe d'exposition porte sa base enregistrée, ligne par ligne. Filtrez par classe "
               "ou cherchez un id ; sélectionnez une ligne pour le détail enregistré.")
        meta = ["assessment %s" % a["id"], "%s" % a["generated_at"][:10], "sha256 %s…" % L.ASSESS_SHA[:12]]
        chips_lbl = "Filtrer par classe d'exposition"
        tbl_lbl = "Le jeu de données de laboratoire derrière la couche"
        cnt_lbl = "lignes"
        rec_lbl = "Fiche actif"
        rec_hint = "Sélectionnez une ligne — les champs enregistrés suivent."
        blind_t = "Ce que ce CBOM ne voit pas"
        blind_p = ("La discipline, rendue visible : l'inventaire livre ses angles morts en première position. "
                   "%d expositions inconnues sont enregistrées dans l'artefact — un inventaire qui cache "
                   "ses limites est déjà un mensonge." % q["unknown_exposure"])
        cols = ("id · nature", "algorithme · famille", "classe d'exposition", "base (pourquoi cette classe)")
        legend = ("classes — quantum-exposed : casse face à un adversaire quantique · quantum-safe : résistant · "
                  "legacy-deprecated : faible aujourd'hui, indépendamment du quantique · not-assessable : "
                  "aucun algorithme observé, rien affirmé · quantum-resistant-present : primitive résistante "
                  "déjà présente · unclassified : enregistré, pas encore classé")
        cols_hdr = ["actif", "nature", "algorithme", "famille", "classe", "base"]
        closer_t = "De l'inventaire à l'impact"
        closer_p = "Les mêmes données, parcourues comme chemins de dépendance — c'est M2."
        note = "Run enregistré · démonstration — données de laboratoire, lecture seule. Le moteur de la plateforme ne tourne jamais ici."

    hd = ('<section class="page-hd"><div class="container">'
          '<p class="kicker page-hd__k">%s</p><h1 class="page-hd__t">%s</h1>'
          '<p class="page-hd__s">%s</p><div class="page-hd__meta">%s</div></div></section>') % (
        esc(k), esc(t), esc(sub), "".join("<span>%s</span>" % esc(x) for x in meta))

    # chips
    chips = [("all %d" % q["cbom_assets"], "all")] + [
        ("%s %d" % (cl.replace("-", " "), q["exposure_classes"][cl]), cl) for cl in CLS_ORDER]
    chips_html = "".join('<button class="chip" type="button" aria-pressed="true" data-value="%s">%s</button>' % (
        esc(v), esc(lbl.replace("quantum-exposed", "quantum-exposed").replace("quantum-safe", "quantum-safe")))
        for lbl, v in chips)

    # table body — 87 rows réelles
    rows = []
    for e in L.EXPOSURE_ENTRIES:
        asset = e["asset_id"].split(":")[-1]
        rows.append('<tr data-id="%s" data-class="%s">'
                     '<td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
                        esc(asset), esc(e["exposure_class"]),
                        esc(asset), esc(e.get("kind", "—")), esc(e.get("algorithm", "—")),
                        esc(e.get("family", "—")), esc(e["exposure_class"]), esc(L.cut(e.get("basis", "—"), 44))))
    table = ('<div class="lab"><div class="lab__hd"><span class="lab__k">%s</span>'
             '<span class="lab__src">assessment <b>%s</b> · %s</span></div>'
             '<div class="lab__bd">'
             '<div class="fld" style="margin-bottom:.8rem"><label>%s</label>'
             '<input type="search" data-table-search placeholder="rsa · ec · tls · auth…"></div>'
             '<div class="chips" data-filter-table="#m1table">%s</div>'
             '<p class="mono" style="font-size:10px;color:var(--ink-3);margin:.7rem 0 .5rem;letter-spacing:.06em">%s</p>'
             '</div>'
             '<div class="lab__bd" style="padding-top:0;overflow-x:auto">'
             '<table class="tbl" id="m1table" data-asset-table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>'
             '<p class="mono" style="font-size:10.5px;color:var(--ink-3);margin:.6rem 0 0">'
             '<span data-row-count>87</span> %s</p></div>'
             '<div class="lab__note">%s</div></div>') % (
        esc(tbl_lbl), esc(a["id"]), esc(a["generated_at"][:10]),
        esc("Search an id — e.g. rsa" if loc == "en" else "Chercher un id — ex. rsa"),
        chips_html, esc(legend_short(loc, legend)),
        "".join("<th>%s</th>" % esc(h) for h in cols_hdr), "".join(rows),
        esc(cnt_lbl), esc(note))

    # asset records (JSON payloads cachés)
    payloads = []
    for e in L.EXPOSURE_ENTRIES[:87]:
        aid = e["asset_id"].split(":")[-1]
        safe_id = "".join(ch if (ch.isalnum() or ch in "-_") else "-" for ch in aid)
        dl = "".join("<dt>%s</dt><dd>%s</dd>" % (esc(kk), esc(str(vv)))
                     for kk, vv in [("asset id", e["asset_id"]), ("kind", e.get("kind", "—")),
                                    ("algorithm", e.get("algorithm", "—")), ("family", e.get("family", "—")),
                                    ("exposure class", e["exposure_class"]), ("basis", e.get("basis", "—"))])
        payloads.append('<script type="text/plain" id="asset-%s" class="u-hide"><dl class="rec__r">%s</dl></script>'
                        % (safe_id, dl))

    record = ('<div class="rec"><div class="rec__hd"><span>%s</span><span class="mono">%s</span></div>'
              '<div class="rec__bd"><p data-record-hint style="font-size:13.5px;color:var(--ink-3);margin:0">%s</p>'
              '<div data-asset-record></div></div></div>') % (
        esc(rec_lbl), esc(a["id"]), esc(rec_hint))

    blind = ('<section class="sect"><div class="container">'
             '<div class="verdict"><p class="verdict__k">%s</p>'
             '<p class="verdict__t">%s</p><p class="verdict__d">%s</p></div></div></section>') % (
        esc("Blind spots" if loc == "en" else "Angles morts"), esc(blind_t), esc(blind_p))

    closer = ('<section class="sect"><div class="container closer__in" style="display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:2rem;align-items:end">'
              '<div><h2 class="closer-t" style="font-family:var(--font-display);font-size:40px;font-weight:400;letter-spacing:-0.02em;margin:0">%s</h2></div>'
              '<div style="text-align:right"><p style="font-size:14px;color:var(--ink-2);margin:0 0 1rem">%s</p>'
              '<a class="btn" href="../m2/index.html">%s</a></div></div></section>') % (
        closer_t, esc(closer_p),
        esc("Open M2 →" if loc == "en" else "Ouvrir M2 →"))

    layout = ('<section class="sect"><div class="container grid2">%s%s</div></section>') % (table, record)
    body = hd + layout + blind + closer + "".join(payloads)
    return _chrome(loc, "m1", "M1 CBOM Explorer | Harch Security", sub, body, "m1/index.html")


# ---------------------------------------------------------------------------
# M2 — Dependency Path Walker
# ---------------------------------------------------------------------------
def _m2(loc):
    m = L.MIG
    if loc == "en":
        k = "M2 · Dependency Path Walker"
        t = "Follow exposure through explicit paths"
        sub = ("173 dependency paths over the lab estate — every hop carries its relation id, "
               "its state and its evidence reference. Filter by state or depth, search an asset; "
               "select a row to walk it hop by hop.")
        meta = ["migration %s" % m["id"], "max depth %d" % m["max_depth"], "sha256 %s…" % L.MIG_SHA[:12]]
        tbl_lbl = "The paths, on the record"
        cols_hdr = ["path", "depth", "hops", "state", "source → reached"]
        rec_lbl = "Path record — the hops"
        rec_hint = "Select a row — its hops follow, with evidence on every edge."
        cons_lbl = "The constraints that govern sequencing"
        closer_t = "From paths to packages"
        closer_p = "Propagation becomes plan: work packages are drafted from these paths — that is M4."
        note = "Recorded run · demonstration — laboratory data, read-only."
    else:
        k = "M2 · Parcours de dépendances"
        t = "Suivre l'exposition à travers des chemins explicites"
        sub = ("173 chemins de dépendance sur le parc de laboratoire — chaque saut porte son id de "
               "relation, son état et sa référence de preuve. Filtrez par état ou profondeur, "
               "cherchez un actif ; sélectionnez une ligne pour la parcourir saut par saut.")
        meta = ["migration %s" % m["id"], "profondeur max %d" % m["max_depth"], "sha256 %s…" % L.MIG_SHA[:12]]
        tbl_lbl = "Les chemins, sur le registre"
        cols_hdr = ["chemin", "profondeur", "sauts", "état", "source → atteint"]
        rec_lbl = "Fiche chemin — les sauts"
        rec_hint = "Sélectionnez une ligne — ses sauts suivent, avec la preuve sur chaque arête."
        cons_lbl = "Les contraintes qui gouvernent le séquençage"
        closer_t = "Des chemins aux lots"
        closer_p = "La propagation devient plan : les lots sont rédigés depuis ces chemins — c'est M4."
        note = "Run enregistré · démonstration — données de laboratoire, lecture seule."

    hd = ('<section class="page-hd"><div class="container">'
          '<p class="kicker page-hd__k">%s</p><h1 class="page-hd__t">%s</h1>'
          '<p class="page-hd__s">%s</p><div class="page-hd__meta">%s</div></div></section>') % (
        esc(k), esc(t), esc(sub), "".join("<span>%s</span>" % esc(x) for x in meta))

    rows = []
    for p in m["paths"]:
        pid = p["id"]
        hops = len(p["hops"])
        st = p["state"]
        cls = "ok" if st == "confirmed" else "warn"
        rows.append('<tr data-id="%s" data-class="%s">'
                    '<td>%s</td><td>%d</td><td>%d</td><td class="%s">%s</td><td>%s → %s</td></tr>' % (
                        esc(pid), esc(st), esc(pid), p["depth"], hops,
                        esc(cls), esc(st),
                        esc(p["source_asset_id"].split(":")[-1][:22]),
                        esc(p["reached_id"].split(":")[-1][:22])))
    table = ('<div class="lab"><div class="lab__hd"><span class="lab__k">%s</span>'
             '<span class="lab__src">migration <b>%s</b> · %s</span></div>'
             '<div class="lab__bd">'
             '<div class="fld" style="margin-bottom:.8rem"><label>%s</label>'
             '<input type="search" data-table-search placeholder="ec-256 · certs · tokens…"></div>'
             '<div class="chips" data-filter-table="#m2table">'
             '<button class="chip" type="button" aria-pressed="true" data-value="confirmed">confirmed 172</button>'
             '<button class="chip" type="button" aria-pressed="true" data-value="potential">potential 1</button>'
             '</div></div>'
             '<div class="lab__bd" style="padding-top:0;overflow-x:auto">'
             '<table class="tbl" id="m2table" data-asset-table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>'
             '<p class="mono" style="font-size:10.5px;color:var(--ink-3);margin:.6rem 0 0"><span data-row-count>173</span> rows</p></div>'
             '<div class="lab__note">%s</div></div>') % (
        esc(tbl_lbl), esc(m["id"]), esc(m["generated_at"][:10]),
        esc("Search an asset — e.g. ec-256" if loc == "en" else "Chercher un actif — ex. ec-256"),
        "".join("<th>%s</th>" % esc(h) for h in cols_hdr), "".join(rows), esc(note))

    # payloads de fiche chemin (8 premiers, profondeur max — représentatifs et légers)
    payloads = []
    for p in m["paths"][:8]:
        pid = p["id"]
        hops_dl = "".join("<dt>%s</dt><dd>%s</dd>" % (esc("hop %d" % (i + 1)),
                                                      esc("%s → %s · %s · %s" % (
                                                          h["from"].split(":")[-1][:24],
                                                          h["to"].split(":")[-1][:24],
                                                          h.get("state", "—"), h.get("relation_id", "—"))))
                          for i, h in enumerate(p["hops"]))
        payloads.append('<script type="text/plain" id="asset-%s" class="u-hide">'
                        '<dl class="rec__r"><dt>path</dt><dd>%s</dd>'
                        '<dt>depth</dt><dd>%d</dd><dt>state</dt><dd>%s</dd>%s</dl></script>'
                        % (pid, esc(pid), p["depth"], esc(p["state"]), hops_dl))

    record = ('<div class="rec"><div class="rec__hd"><span>%s</span><span class="mono">%s</span></div>'
              '<div class="rec__bd"><p data-record-hint style="font-size:13.5px;color:var(--ink-3);margin:0">%s</p>'
              '<div data-asset-record></div></div></div>') % (
        esc(rec_lbl), esc(m["id"]), esc(rec_hint))

    cons = m["constraints"][:6]
    cons_rows = "".join('<div class="readout"><span class="k">%s</span><span class="v">%s</span></div>' % (
        esc(c["code"]), esc(c["detail"])) for c in cons)
    cons_html = ('<section class="sect"><div class="container">'
                 '<div class="lab"><div class="lab__hd"><span class="lab__k">%s</span>'
                 '<span class="lab__src">%s <b>69</b></span></div>'
                 '<div class="lab__bd">%s</div>'
                 '<div class="lab__note">%s</div></div></div></section>') % (
        esc(cons_lbl), esc("constraints cited" if loc == "en" else "contraintes citées"),
        cons_rows,
        esc("69 constraints identified, each carrying its observed fact and basis — nothing invented. "
            "Six shown; the rest live in the artifact." if loc == "en" else
            "69 contraintes identifiées, chacune portant son fait observé et sa base — rien d'inventé. "
            "Six montrées ; le reste vit dans l'artefact."))

    closer = ('<section class="sect"><div class="container closer__in" style="display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:2rem;align-items:end">'
              '<div><h2 style="font-family:var(--font-display);font-size:40px;font-weight:400;letter-spacing:-0.02em;margin:0">%s</h2></div>'
              '<div style="text-align:right"><p style="font-size:14px;color:var(--ink-2);margin:0 0 1rem">%s</p>'
              '<a class="btn" href="../m4/index.html">%s</a></div></div></section>') % (
        closer_t, esc(closer_p), esc("Open M4 →" if loc == "en" else "Ouvrir M4 →"))

    layout = ('<section class="sect"><div class="container grid2">%s%s</div></section>') % (table, record)
    body = hd + layout + cons_html + closer + "".join(payloads)
    return _chrome(loc, "m2", "M2 Dependency Path Walker | Harch Security", sub, body, "m2/index.html")


# ---------------------------------------------------------------------------
# M3 — Governed Approval Flow
# ---------------------------------------------------------------------------
def _m3(loc):
    ec = L.ECNULL
    if loc == "en":
        k = "M3 · Governed Approval Flow"
        t = "Approval is a human, governed decision"
        sub = ("The founder case replayed from the recorded store versions: a package proposed, "
               "its decision drifting, its re-approval under a re-validated chain. Six store "
               "versions, each state recorded — governance you can reconstruct.")
        meta = ["case %s" % ec["case"][:38] + "…", "engine %s" % ec["engine"], "sha256 %s…" % L.ECNULL_SHA[:12]]
        stages_lbl = "The replay, stage by stage"
        chains_lbl = "The two chains, on record"
        stages = []
        for i, st in enumerate(ec["stages"]):
            gp = st["package"]
            stages.append((
                "Stage %d · store v%d" % (i + 1, st["store_version"]),
                "%s · %s" % (gp.get("governance_status", "—"), gp.get("readiness", "—")),
                "decision %s · %s" % (gp.get("decision_validity", "—"),
                                      "logged: %d" % len(gp.get("decision_log", []))),
                gp.get("scope_fingerprint", "—")))
        chains = [("initial chain", ec["initial_chain"]), ("revalidation chain", ec["revalidation_chain"])]
        closer_t = "From approval to order"
        closer_p = "Every approved package enters the sequence — dependency-aware, cycle-visible. That is M4."
        note = "Recorded run · demonstration — the store replay is recorded, not live."
    else:
        k = "M3 · Flux d'approbation gouverné"
        t = "L'approbation est une décision humaine, gouvernée"
        sub = ("Le cas fondateur rejoué depuis les versions enregistrées du store : un lot proposé, "
               "sa décision qui dérive, sa ré-approbation sous une chaîne re-validée. Six versions "
               "de store, chaque état enregistré — une gouvernance reconstructible.")
        meta = ["cas %s…" % ec["case"][:38], "moteur %s" % ec["engine"], "sha256 %s…" % L.ECNULL_SHA[:12]]
        stages_lbl = "Le replay, étape par étape"
        chains_lbl = "Les deux chaînes, sur le registre"
        stages = []
        for i, st in enumerate(ec["stages"]):
            gp = st["package"]
            stages.append((
                "Étape %d · store v%d" % (i + 1, st["store_version"]),
                "%s · %s" % (gp.get("governance_status", "—"), gp.get("readiness", "—")),
                "décision %s · %s" % (gp.get("decision_validity", "—"),
                                      "journalisées : %d" % len(gp.get("decision_log", []))),
                gp.get("scope_fingerprint", "—")))
        chains = [("chaîne initiale", ec["initial_chain"]), ("chaîne de re-validation", ec["revalidation_chain"])]
        closer_t = "De l'approbation à l'ordre"
        closer_p = "Chaque lot approuvé entre dans la séquence — sensible aux dépendances, cycles visibles. C'est M4."
        note = "Run enregistré · démonstration — le replay du store est enregistré, pas vivant."

    hd = ('<section class="page-hd"><div class="container">'
          '<p class="kicker page-hd__k">%s</p><h1 class="page-hd__t">%s</h1>'
          '<p class="page-hd__s">%s</p><div class="page-hd__meta">%s</div></div></section>') % (
        esc(k), esc(t), esc(sub), "".join("<span>%s</span>" % esc(x) for x in meta))

    stage_rows = "".join(
        '<div class="idx__row idx__row--expand" role="button" tabindex="0" data-idx-expand aria-expanded="false">'
        '<span class="idx__n">%02d</span><span class="idx__t" style="font-family:var(--font-mono);font-size:15px">%s</span>'
        '<span class="idx__m">%s</span><span class="idx__a"></span></div>'
        '<div class="idx__body"><dl class="rec__r">'
        '<dt>governance</dt><dd>%s</dd>'
        '<dt>readiness</dt><dd>%s</dd>'
        '<dt>scope fingerprint</dt><dd class="mono">%s</dd>'
        "</dl></div>" % (
            i + 1, esc(a), esc(c), esc(b.split(" · ")[0]),
            esc(b.split(" · ")[1] if " · " in b else "—"), esc(d))
        for i, (a, b, c, d) in enumerate(stages))

    stages_html = ('<section class="sect"><div class="container">'
                   '<div class="sect__head"><span class="kicker">%s</span>'
                   '<h2 class="sec__h">%s</h2></div>'
                   '<div class="idx">%s</div></div></section>') % (
        esc("store versions" if loc == "en" else "versions de store"), esc(stages_lbl), stage_rows)

    chain_rows = ""
    for name, ch in chains:
        chain_rows += ('<div class="readout"><span class="k">%s</span><span class="v">%s</span></div>' % (
            esc(name), esc(" · ".join("%s %s" % (kk, vv) for kk, vv in ch.items()))))
    chains_html = ('<section class="sect"><div class="container">'
                   '<div class="lab"><div class="lab__hd"><span class="lab__k">%s</span>'
                   '<span class="lab__src">ec-null · governed approval</span></div>'
                   '<div class="lab__bd">%s</div><div class="lab__note">%s</div></div>'
                   '</div></section>') % (esc(chains_lbl), chain_rows, esc(note))

    closer = ('<section class="sect"><div class="container closer__in" style="display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:2rem;align-items:end">'
              '<div><h2 style="font-family:var(--font-display);font-size:40px;font-weight:400;letter-spacing:-0.02em;margin:0">%s</h2></div>'
              '<div style="text-align:right"><p style="font-size:14px;color:var(--ink-2);margin:0 0 1rem">%s</p>'
              '<a class="btn" href="../m4/index.html">%s</a></div></div></section>') % (
        closer_t, esc(closer_p), esc("Open M4 →" if loc == "en" else "Ouvrir M4 →"))

    body = hd + stages_html + chains_html + closer
    return _chrome(loc, "m3", "M3 Governed Approval Flow | Harch Security", sub, body, "m3/index.html")


# ---------------------------------------------------------------------------
# M4 — Migration Sequencer
# ---------------------------------------------------------------------------
def _m4(loc):
    m = L.MIG
    o = L.ORCH
    qc = o["quality"]["counts"]
    if loc == "en":
        k = "M4 · Migration Sequencer"
        t = "An order, never a calendar"
        sub = ("Thirty-seven governed work packages over the dependency-aware schedule: "
               "8 hard edges, 2 coordination groups declared, blocking reasons cited per "
               "package. Dates are a governance decision — dependencies are a fact.")
        meta = ["orchestration %s" % o["id"], "37 packages", "sha256 %s…" % L.ORCH_SHA[:12]]
        tbl_lbl = "The packages, with their cited blockers"
        cols_hdr = ["package", "title", "status", "scope", "state"]
        ver_lbl = "The five verifications, green"
        sched_lbl = "The schedule, on the record"
        closer_t = "The sequence, executable"
        closer_p = "The orchestration program carries this order with its preconditions — see the report artifact."
        note = "Recorded run · demonstration — laboratory data, read-only."
    else:
        k = "M4 · Séquenceur de migration"
        t = "Un ordre, jamais un calendrier"
        sub = ("Trente-sept lots de travail gouvernés sur l'ordonnancement sensible aux "
               "dépendances : 8 arêtes dures, 2 groupes de coordination déclarés, bloqueurs "
               "cités par lot. Les dates sont une décision de gouvernance — les dépendances, un fait.")
        meta = ["orchestration %s" % o["id"], "37 lots", "sha256 %s…" % L.ORCH_SHA[:12]]
        tbl_lbl = "Les lots, avec leurs bloqueurs cités"
        cols_hdr = ["lot", "intitulé", "statut", "périmètre", "état"]
        ver_lbl = "Les cinq vérifications, au vert"
        sched_lbl = "L'ordonnancement, sur le registre"
        closer_t = "La séquence, exécutable"
        closer_p = "Le programme d'orchestration porte cet ordre avec ses préconditions — voir l'artefact report."
        note = "Run enregistré · démonstration — données de laboratoire, lecture seule."

    hd = ('<section class="page-hd"><div class="container">'
          '<p class="kicker page-hd__k">%s</p><h1 class="page-hd__t">%s</h1>'
          '<p class="page-hd__s">%s</p><div class="page-hd__meta">%s</div></div></section>') % (
        esc(k), esc(t), esc(sub), "".join("<span>%s</span>" % esc(x) for x in meta))

    rows = []
    for wp in m["work_packages"]:
        st = wp.get("status", "—")
        cls = "warn" if "blocked" in str(st) or "pending" in str(st) else "ok"
        rows.append('<tr><td>%s</td><td>%s</td><td class="%s">%s</td><td>%d + %d</td><td>%s</td></tr>' % (
            esc(wp["id"]), esc(wp.get("title", "—")[:44]), esc(cls), esc(st),
            len(wp.get("scope_confirmed", [])), len(wp.get("scope_uncertain", [])),
            esc(wp.get("scenario_id", "—"))))
    table = ('<div class="lab"><div class="lab__hd"><span class="lab__k">%s</span>'
             '<span class="lab__src">migration <b>%s</b> · %s</span></div>'
             '<div class="lab__bd" style="overflow-x:auto">'
             '<table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>'
             '</div><div class="lab__note">%s</div></div>') % (
        esc(tbl_lbl), esc(m["id"]), esc(m["generated_at"][:10]),
        "".join("<th>%s</th>" % esc(h) for h in cols_hdr), "".join(rows), esc(note))

    ver_rows = "".join('<div class="readout"><span class="k">%s</span><span class="v ok">%s</span></div>' % (
        esc(v["code"]), esc(v["declared"])) for v in o["verifications"])
    ver_html = ('<section class="sect"><div class="container">'
                '<div class="lab"><div class="lab__hd"><span class="lab__k">%s</span>'
                '<span class="lab__src">5/5 <b>ok</b></span></div>'
                '<div class="lab__bd">%s</div></div></div></section>') % (esc(ver_lbl), ver_rows)

    sched = o["program"]["schedule"]
    qc_pairs = [("packages", qc["packages"]), ("schedule edges", qc["schedule_edges"]),
                ("coordination groups", qc["schedule_cycles"]), ("cycle members", qc["schedule_cycle_members"]),
                ("blocked", qc["packages_by_readiness"]["blocked"]),
                ("pending-approval", qc["packages_by_readiness"]["pending-approval"])]
    sched_rows = "".join('<div class="readout"><span class="k">%s</span><span class="v">%s</span></div>'
                         % (esc(kk), esc(str(vv))) for kk, vv in qc_pairs)
    cyc = "".join('<div class="readout"><span class="k">cycle %d</span><span class="v">%s</span></div>' % (
        i + 1, esc(" → ".join(set(e["from_gp"] for e in c["edges"] if e) ) [:80]))
        for i, c in enumerate(sched.get("cycles", [])))
    sched_html = ('<section class="sect"><div class="container">'
                  '<div class="lab"><div class="lab__hd"><span class="lab__k">%s</span>'
                  '<span class="lab__src">orchestration <b>%s</b></span></div>'
                  '<div class="lab__bd">%s%s</div></div></div></section>') % (
        esc(sched_lbl), esc(o["id"]), sched_rows, cyc)

    closer = ('<section class="sect"><div class="container closer__in" style="display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:2rem;align-items:end">'
              '<div><h2 style="font-family:var(--font-display);font-size:40px;font-weight:400;letter-spacing:-0.02em;margin:0">%s</h2></div>'
              '<div style="text-align:right"><p style="font-size:14px;color:var(--ink-2);margin:0 0 1rem">%s</p>'
              '<a class="btn" href="../m5/index.html">%s</a></div></div></section>') % (
        closer_t, esc(closer_p), esc("Open M5 →" if loc == "en" else "Ouvrir M5 →"))

    body = hd + ('<section class="sect"><div class="container">%s</div></section>' % table) + ver_html + sched_html + closer
    return _chrome(loc, "m4", "M4 Migration Sequencer | Harch Security", sub, body, "m4/index.html")


# ---------------------------------------------------------------------------
# M5 — Live TLS Scanner (charte + taxonomie ; jamais simulé)
# ---------------------------------------------------------------------------
def _m5(loc):
    if loc == "en":
        k = "M5 · Live TLS Scanner"
        t = "One hostname, one handshake, published properties only"
        sub = ("The free instrument: enter a hostname, read what its endpoint already announces — "
               "certificate signature, public-key family and size, negotiated suite, TLS version — "
               "each classified against NIST IR 8547. This page shows the charter; the live tool "
               "runs in production and is linked, never simulated here.")
        meta = ["runs in production", "no signup", "results not stored"]
        charter_t = "The charter, published"
        charter = [("What it is", "One TLS handshake per layer against the hostname you enter — the identity layer and the transport layer, each classified against the published schedule."),
                   ("What it is not", "No probing, no testing of implementations, no attempt to break, stress or weaken any cryptographic mechanism."),
                   ("What leaves your machine", "The scan sends your hostname and nothing else. Results are not stored, logged, or retained.")]
        verdicts_t = "The two verdicts, verbatim"
        v1 = ("Quantum-vulnerable public-key cryptography in use",
              "The certificate on this endpoint carries public-key mechanisms that NIST IR 8547 deprecates after 2030 and disallows after 2035. Harvest-now-decrypt-later applies to every recorded handshake from today.")
        v2 = ("No quantum-vulnerable finding on this surface",
              "For the one endpoint scanned, no quantum-vulnerable finding on either layer. This is one surface, not an estate — code, SSH keys, internal services and the CA chain can still carry RSA/ECC.")
        run_t = "Run it for real"
        run_p = "The live instrument runs in production — this prototype deliberately does not simulate a scan."
        run_b = "Open the live scanner"
        closer_t = "From one endpoint to an estate"
        closer_p = "The scan answers one surface; the platform inventories the estate. Start with the inventory — M1."
    else:
        k = "M5 · Scanneur TLS en direct"
        t = "Un nom d'hôte, une poignée de main, propriétés publiées"
        sub = ("L'instrument libre : entrez un nom d'hôte, lisez ce que son point annonce déjà — "
               "signature du certificat, famille et taille de clé publique, suite négociée, "
               "version TLS — chacun classé contre NIST IR 8547. Cette page donne la charte ; "
               "l'outil vivant tourne en production et y est lié, jamais simulé ici.")
        meta = ["tourne en production", "sans inscription", "résultats non conservés"]
        charter_t = "La charte, publiée"
        charter = [("Ce que c'est", "Une poignée de main TLS par couche sur le nom d'hôte saisi — couche identité et couche transport, chacune classée contre le calendrier publié."),
                   ("Ce que ce n'est pas", "Aucune sonde, aucun test d'implémentation, aucune tentative de casser, stresser ou affaiblir un mécanisme cryptographique."),
                   ("Ce qui quitte votre machine", "Le scan envoie votre nom d'hôte et rien d'autre. Les résultats ne sont ni stockés, ni journalisés, ni conservés.")]
        verdicts_t = "Les deux verdicts, verbatim"
        v1 = ("Cryptographie à clé publique vulnérable au quantique en usage",
              "Le certificat de ce point porte des mécanismes à clé publique que NIST IR 8547 déprécie après 2030 et interdit après 2035. « Moissonner maintenant, déchiffrer plus tard » s'applique à chaque poignée de main enregistrée dès aujourd'hui.")
        v2 = ("Aucune constatation vulnérable au quantique sur cette surface",
              "Pour ce point scanné, aucune constatation vulnérable au quantique sur aucune couche. C'est une surface, pas un parc — code, clés SSH, services internes et chaîne de CA peuvent encore porter RSA/ECC.")
        run_t = "Lancez-le pour de vrai"
        run_p = "L'instrument vivant tourne en production — ce prototype ne simule volontairement aucun scan."
        run_b = "Ouvrir le scanneur vivant"
        closer_t = "D'un point à un parc"
        closer_p = "Le scan répond pour une surface ; la plateforme inventorie le parc. Commencez par l'inventaire — M1."

    hd = ('<section class="page-hd"><div class="container">'
          '<p class="kicker page-hd__k">%s</p><h1 class="page-hd__t">%s</h1>'
          '<p class="page-hd__s">%s</p><div class="page-hd__meta">%s</div></div></section>') % (
        esc(k), esc(t), esc(sub), "".join("<span>%s</span>" % esc(x) for x in meta))

    charter_html = ('<section class="sect"><div class="container">'
                    '<div class="sect__head"><span class="kicker">%s</span></div>'
                    '<div class="grid2" style="grid-template-columns:1fr">'
                    '%s</div></div></section>') % (
        esc(charter_t),
        "".join('<div class="lab__note" style="border:1px solid var(--line);border-left:3px solid var(--st-warn);padding:1rem 1.1rem;background:var(--surface-1);margin-bottom:.8rem">'
                '<p class="verdict__k">%s</p><p style="font-size:14px;color:var(--ink-2);line-height:1.55;margin:.4rem 0 0">%s</p></div>'
                % (esc(a), esc(b)) for a, b in charter))

    verdicts = ('<section class="sect"><div class="container">'
                '<div class="sect__head"><span class="kicker">%s</span></div>'
                '<div class="grid2">'
                '<div class="verdict verdict--bad"><p class="verdict__k">VERDICT</p>'
                '<p class="verdict__t">%s</p><p class="verdict__d">%s</p></div>'
                '<div class="verdict verdict--ok"><p class="verdict__k">VERDICT</p>'
                '<p class="verdict__t">%s</p><p class="verdict__d">%s</p></div>'
                '</div></div></section>') % (esc(verdicts_t), esc(v1[0]), esc(v1[1]), esc(v2[0]), esc(v2[1]))

    run = ('<section class="sect" style="padding:1.8rem 0 2.2rem"><div class="container">'
           '<div class="lab"><div class="lab__bd" style="display:flex;flex-wrap:wrap;gap:1.2rem;align-items:center;justify-content:space-between">'
           '<p style="font-size:14px;color:var(--ink-2);margin:0;max-width:52ch">%s</p>'
           '<a class="btn btn--solid" href="%s">%s <span class="arr">↗</span></a>'
           "</div></div></div></section>") % (
        esc(run_p),
        esc(L.PROD + ("/en/pqc-scan/" if loc == "en" else "/fr/pqc-scan/")), esc(run_b))

    closer = ('<section class="sect"><div class="container closer__in" style="display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:2rem;align-items:end">'
              '<div><h2 style="font-family:var(--font-display);font-size:40px;font-weight:400;letter-spacing:-0.02em;margin:0">%s</h2></div>'
              '<div style="text-align:right"><p style="font-size:14px;color:var(--ink-2);margin:0 0 1rem">%s</p>'
              '<a class="btn" href="../m1/index.html">%s</a></div></div></section>') % (
        closer_t, esc(closer_p), esc("Open M1 →" if loc == "en" else "Ouvrir M1 →"))

    body = hd + run + verdicts + charter_html + closer
    return _chrome(loc, "m5", "M5 Live TLS Scanner | Harch Security", sub, body, "m5/index.html")


def build():
    out = {}
    for loc in ("en", "fr"):
        out["%s/index" % loc] = _index(loc)
        for mid in ("1", "2", "3", "4", "5"):
            out["%s/m%s/index" % (loc, mid)] = globals()["_m%s" % mid](loc)
    return out
