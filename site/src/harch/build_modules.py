# -*- coding: utf-8 -*-
"""Chantier 84 — modules interactifs M1–M4 de la vitrine /platform
(v25-modules.md, concepts du chantier 83).

Règle fondatrice : les modules reflètent les capacités RÉELLES des chantiers
77–81 — ils ne lisent QUE des artefacts réels de harch-tsf, figés à la build
dans data/ avec empreintes sha256 vérifiées contre v25-modules-manifest.json
(les pins sont ci-dessous, constantes contractuelles). Un écart d'octet ABORT
le build. Zéro appel réseau, zéro simulation runtime, lecture seule.

Priorités v25 : M1+M2 interactifs (P1), M3+M4 préversions statiques (P2,
l'interactivité arrive au 85). M5 = le scanner LIVE de /pqc-scan (hors de ce
fichier — l'unique exécution serveur du site).
"""
import hashlib
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# Artefacts réels — pins contractuels (v25-modules-manifest.json, chantier 83).
# Tout écart d'octet = artefact différent : le build refuse.
# ---------------------------------------------------------------------------
PINS = {
    "cbom__reference.json": ("1b45293d96885d6097e0e3a956a87254abddfaaf959eec71fc85a209e29e9272", 4419),
    "migration__reference.json": ("b53e05bd57d52bbe1f551420c91270c254f8373c66332a5e20e745d3dbc87aff", 275087),
    "orchestration__reference.json": ("7436d47f40dda3f7e811125f75d96a5108078b47735d8f8c4e26c7aed2de0e25", 65127),
    "assessment__reference.json": ("e8bbcf4f75a094eb3b3bb0a98891eaebae5a063ccf2b0f768e2d5d75c1f151ed", 69313),
    # Chantier 85 — cas fondateur ec-null : extraction DÉTERMINISTE du store
    # réel du chantier 81 (scripts/extract_ecnull_case_85.py, manifeste
    # docs/design/v25-modules-85-manifest.json). Ré-exécution = octets identiques.
    "ecnull_case.json": ("48136231ab9faf07c3863d88b4eeba107e16f759313d16fd6578cd3e3482f007", 10766),
}

_CACHE = {}


def load(name):
    """Charge un artefact figé et VÉRIFIE son empreinte (mur : jamais un
    artefact différent de celui manifesté au 83)."""
    if name in _CACHE:
        return _CACHE[name]
    path = os.path.join(BASE, "data", name)
    raw = open(path, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    pin_sha, pin_bytes = PINS[name]
    if digest != pin_sha or len(raw) != pin_bytes:
        raise SystemExit(
            "ARTEFACT NON CONFORME au manifeste v25 : %s\n"
            "  sha256 mesuré %s (%d octets)\n  pin attendu %s (%d octets)\n"
            "Le build refuse — re-manifester l'artefact avant toute écriture."
            % (name, digest, len(raw), pin_sha, pin_bytes))
    _CACHE[name] = (json.loads(raw.decode("utf-8")), digest)
    return _CACHE[name]


def _src_meta(artifact, digest, loc):
    """Méta mono affichée dans chaque module : source + id + sha256 (vérifiable)."""
    d = artifact if isinstance(artifact, dict) else {}
    art_id = d.get("id", "—")
    gen = (d.get("generated_at", ""))[:10]
    return ('<span class="mod-src">%s <b>%s</b> · %s · <span title="%s">sha256 %s…</span></span>'
            % (("example witness" if loc == "en" else "exemple témoin"),
               esc(art_id), esc(gen or "2026-12-08"), esc(digest), esc(digest[:12])))


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def _j(obj):
    """JSON inline dans <script type="application/json"> : contenu RAW (pas
    d'échappement HTML — les entités ne sont pas décodées dans un script), les
    séquences dangereuses (<, >, &) passent en escapes JSON sûrs."""
    s = json.dumps(obj, separators=(",", ":"), ensure_ascii=False)
    return s.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


# ---------------------------------------------------------------------------
# Cadre commun des modules (v25-modules §0 : contrat commun)
# ---------------------------------------------------------------------------
def module_frame(loc, mid, kicker, title, body_html, src_html, note,
                 data_block_id=None, data_obj=None):
    data = ""
    if data_block_id and data_obj is not None:
        data = ('<script type="application/json" id="%s">%s</script>'
                % (data_block_id, _j(data_obj)))
    note_l = ("recorded run · demonstration — laboratory data, read-only. "
              "The platform engine never runs on this page."
              if loc == "en" else
              "run enregistré · démonstration — données de laboratoire, "
              "lecture seule. Le moteur de la plateforme ne tourne jamais ici.")
    return (
        '<article class="mod" data-module="%s" data-source="%s" id="%s">'
        '<div class="mod-head"><span class="mod-k">%s</span>'
        '<h3 class="mod-t">%s</h3>%s</div>'
        '<div class="mod-body">%s'
        '<p class="mod-note">%s — %s</p></div>%s</article>'
    ) % (mid, esc(mid), mid, esc(kicker), esc(title), src_html, body_html,
         esc(note), esc(note_l), data)


# ---------------------------------------------------------------------------
# M1 — CBOM Explorer (couche 78, P1 interactif)
# ---------------------------------------------------------------------------
def render_m1(loc):
    art, digest = load("cbom__reference.json")
    asm, asm_digest = load("assessment__reference.json")
    q = art.get("quality", {}).get("counts", {})
    if loc == "en":
        kicker, title = "M1 — CBOM Explorer", "Walk a real cryptographic bill of materials"
        list_h = "Assets (%d)" % q.get("assets", len(art["assets"]))
        fiche_h = "Asset record"
        rels_h = "Relations (%d)" % q.get("relations", len(art["relations"]))
        blind_h = "What this CBOM does NOT see — blind spots carried in the artifact"
        blind_d = ("The discipline of chantier 78, rendered visible: the CBOM ships its own "
                   "blind spots in first position. An inventory that hides its limits is "
                   "already a lie.")
        note = ("Example witness of the CBOM layer — %d assets, %d relations "
                "(%d confirmed / %d inferred). The laboratory dataset behind the "
                "assessment layer carries 87 assets, 18 impacts (17 confirmed / "
                "1 potential) — assessment asm_be055fcfc5, 2026-12-08."
                % (q.get("assets", 2), q.get("relations", 2),
                   q.get("relations_by_state", {}).get("confirmed", 1),
                   q.get("relations_by_state", {}).get("inferred", 1)))
        f_unknown = "not assessable here"
        labels = {"kind": "kind", "location": "location", "algorithm": "algorithm",
                  "family": "family", "key size": "key size", "lifecycle": "lifecycle",
                  "observations": "observations", "states": "states",
                  "source types": "source types", "usage": "usage"}
        hint = "Select an asset — the record and its relations follow."
        blind_k = "Blind spots"
        # chantier 85 — dataset lab (87 entrées d'exposition réelles)
        intro_t = ("What you are looking at: a CBOM — the inventory of every "
                   "cryptographic asset a system uses, the map an attacker would love "
                   "to have. First the recorded example witness (2 assets, its "
                   "relations and its blind spots), then the %d-asset laboratory "
                   "dataset behind the layer, filterable by exposure class.")
        ds_h_t = "The lab dataset behind the layer — %d assets by exposure class"
        ds_intro = ("Every row below is a recorded asset of the laboratory dataset. "
                    "The exposure class answers one question — what would break this "
                    "asset — and the basis column cites why the class was assigned. "
                    "Filter by class, or search an id.")
        ds_all, ds_filter = "all", "filter by exposure class"
        ds_search = "search an id — e.g. rsa"
        ds_word = "rows"
        cls_legend = ("classes — quantum-exposed: breaks against a quantum adversary · "
                      "quantum-safe: resistant · legacy-deprecated: weak today, "
                      "independently of quantum · not-assessable: no algorithm "
                      "observed, nothing claimed · quantum-resistant-present: a "
                      "resistant primitive already present · unclassified: recorded, "
                      "not classified yet")
        ds_cols = ("id", "kind", "algorithm · family", "exposure class",
                   "basis (why this class)")
        unknown_h_t = "What the assessment layer does NOT see — %d recorded unknowns"
        unknown_d = ("The same discipline, carried by the dataset: the assessment "
                     "itself ships what it cannot see. An honest layer declares its "
                     "unknowns — these are recorded in the artifact.")
        ds_src_t = ("assessment %s · 2026-12-08 · sha256 %s… · every row carries "
                    "its recorded basis")
    else:
        kicker, title = "M1 — Explorateur CBOM", "Parcourir un véritable CBOM"
        list_h = "Actifs (%d)" % q.get("assets", len(art["assets"]))
        fiche_h = "Fiche actif"
        rels_h = "Relations (%d)" % q.get("relations", 2)
        blind_h = "Ce que ce CBOM ne voit PAS — angles morts portés par l'artefact"
        blind_d = ("La discipline du chantier 78 rendue visible : le CBOM livre ses "
                   "angles morts en première position. Un inventaire qui cache ses "
                   "limites est déjà un mensonge.")
        note = ("Exemple témoin de la couche CBOM — %d actifs, %d relations "
                "(%d confirmed / %d inferred). Le dataset de laboratoire derrière la "
                "couche assessment porte 87 actifs, 18 impacts (17 confirmed / "
                "1 potential) — assessment asm_be055fcfc5, 2026-12-08."
                % (q.get("assets", 2), q.get("relations", 2),
                   q.get("relations_by_state", {}).get("confirmed", 1),
                   q.get("relations_by_state", {}).get("inferred", 1)))
        f_unknown = "non évaluable ici"
        labels = {"kind": "nature", "location": "emplacement", "algorithm": "algorithme",
                  "family": "famille", "key size": "taille de clé", "lifecycle": "cycle",
                  "observations": "observations", "states": "états",
                  "source types": "types de source", "usage": "usage"}
        hint = "Sélectionnez un actif — la fiche et ses relations suivent."
        blind_k = "Angles morts"
        # chantier 85 — dataset lab (87 entrées d'exposition réelles)
        intro_t = ("Ce que vous regardez : un CBOM — l'inventaire des actifs "
                   "cryptographiques qu'un système utilise, la carte qu'un attaquant "
                   "adorerait avoir. D'abord l'exemple témoin enregistré (2 actifs, ses "
                   "relations et ses angles morts), puis le dataset de laboratoire de "
                   "%d actifs derrière la couche, filtrable par classe d'exposition.")
        ds_h_t = "Le dataset de laboratoire derrière la couche — %d actifs par classe d'exposition"
        ds_intro = ("Chaque ligne ci-dessous est un actif enregistré du dataset de "
                    "laboratoire. La classe d'exposition répond à une seule question — "
                    "qu'est-ce qui casserait cet actif — et la colonne base cite "
                    "pourquoi la classe a été assignée. Filtrez par classe, ou cherchez "
                    "un id.")
        ds_all, ds_filter = "tous", "filtrer par classe d'exposition"
        ds_search = "chercher un id — ex. rsa"
        ds_word = "lignes"
        cls_legend = ("classes — quantum-exposed : cassé face à un adversaire quantique · "
                      "quantum-safe : résistant · legacy-deprecated : faible dès "
                      "aujourd'hui, indépendamment du quantique · not-assessable : "
                      "aucun algorithme observé, rien d'affirmé · "
                      "quantum-resistant-present : une primitive résistante déjà "
                      "présente · unclassified : enregistré, pas encore classé")
        ds_cols = ("id", "nature", "algorithme · famille", "classe d'exposition",
                   "base (pourquoi)")
        unknown_h_t = "Ce que la couche assessment ne voit PAS — %d inconnus enregistrés"
        unknown_d = ("La même discipline, portée par le dataset : l'assessment livre "
                     "lui-même ce qu'il ne voit pas. Une couche honnête déclare ses "
                     "inconnus — ils sont enregistrés dans l'artefact.")
        ds_src_t = ("assessment %s · 2026-12-08 · sha256 %s… · chaque ligne porte "
                    "sa base enregistrée")

    def asset_li(a, i):
        return ('<li><button type="button" data-m1-asset="%d" aria-pressed="%s">'
                '<span class="ml-id">%s</span><span class="ml-kind">%s</span></button></li>'
                % (i, "true" if i == 0 else "false",
                   esc(a["id"]), esc(a.get("kind", ""))))

    lst = ('<p class="mod-lh">%s</p>'
           '<ul class="mod-list" data-m1-list>%s</ul>' % (esc(list_h),
           "".join(asset_li(a, i) for i, a in enumerate(art["assets"]))))

    # fiches PRÉ-RENDUES par la build (une par actif, la première visible) —
    # l'interaction JS ne fait que basculer la visibilité : zéro rendu
    # client, zéro dérive entre la dégradation sans JS et l'interactif.
    fiche_sets = []
    for i, a in enumerate(art["assets"]):
        fiche_sets.append(
            '<div class="mod-fiche-set" data-m1-set="%d"%s>%s%s</div>'
            % (i, "" if i == 0 else " hidden", _m1_fiche(a, labels, f_unknown, loc),
               _m1_relations(art, a, loc, rels_h)))
    fiche = ('<p class="mod-lh">%s</p><div data-m1-fiche>%s</div>'
             % (esc(fiche_h), "".join(fiche_sets)))

    blind_items = "".join(
        '<li><b>%s</b><span> — %s</span></li>' % (esc(b.get("limitation", "")), esc(b.get("detail", "")))
        for b in art.get("blind_spots", []))
    blind = ('<div class="mod-blind"><p class="mod-blind-h">%s (%d)</p><ul class="use-list" '
             'style="margin:0;padding:0;list-style:none">%s</ul><p style="margin:.5rem 0 0;'
             'font-size:var(--fs-body-s);color:var(--txt-d-2)">%s</p></div>'
             % (esc(blind_k), len(art.get("blind_spots", [])), blind_items, esc(blind_d)))

    # chantier 85 — dataset lab : les 87 entrées d'exposition RÉELLES de
    # l'assessment figé (chaque ligne porte sa base enregistrée — provenance
    # par donnée). Filtre par classe + recherche ; dégradation sans JS = la
    # table complète, équivalente en contenu.
    entries = asm["exposure"]["entries"]
    classes = asm["exposure"]["classes"]
    n_all = len(entries)
    all_chip = ('<button type="button" class="m1-chip" data-m1-cls="all" '
                'aria-pressed="true">%s <b>%d</b></button>' % (esc(ds_all), n_all))
    cls_chips = "".join(
        '<button type="button" class="m1-chip" data-m1-cls="%s" aria-pressed="false">'
        '<span class="m1-dot m1-dot--%s"></span>%s <b>%d</b></button>'
        % (esc(c), esc(c), esc(c), classes[c]) for c in classes)
    rows = []
    for e in entries:
        alg = e.get("algorithm") or "—"
        fam = e.get("family") or ""
        af = ("%s · %s" % (alg, fam)) if fam else alg
        qtxt = " ".join([e.get("asset_id", ""), e.get("kind", ""), alg, fam,
                         e.get("exposure_class", "")]).lower()
        rows.append(
            '<tr data-m1-row data-cls="%s" data-q="%s">'
            '<td><code>%s</code></td><td>%s</td><td>%s</td>'
            '<td><span class="m1-cls"><span class="m1-dot m1-dot--%s"></span>%s</span></td>'
            '<td class="m1-basis">%s</td></tr>'
            % (esc(e["exposure_class"]), esc(qtxt), esc(e["asset_id"]),
               esc(e.get("kind", "")), esc(af), esc(e["exposure_class"]),
               esc(e["exposure_class"]), esc(e.get("basis", ""))))
    dataset = (
        '<div class="m1-ds"><p class="mod-lh">%s</p>'
        '<p class="mod-intro">%s</p>'
        # provenance EN TÊTE du bloc (VLM 85 : au-dessus du fold, garantie 2)
        '<p class="mod-note">%s</p>'
        '<div class="m1-filters" role="group" aria-label="%s">%s%s'
        '<input type="search" class="m1-q" data-m1-q placeholder="%s" aria-label="%s">'
        '</div>'
        '<p class="m1-count" data-m1-count data-n="%d" data-word="%s">%d / %d %s</p>'
        '<div class="table-wrap"><table class="table-data m1-table">'
        '<thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead>'
        '<tbody>%s</tbody></table></div>'
        '<div class="v26-pager" data-m1-pager role="navigation" aria-label="dataset pages"></div>'
        '<p class="mod-note">%s</p></div>'
        % (esc(ds_h_t % n_all), esc(ds_intro),
           esc(ds_src_t % (asm.get("id", "—"), asm_digest[:12])),
           esc(ds_filter), all_chip, cls_chips,
           esc(ds_search), esc(ds_search), n_all, esc(ds_word),
           n_all, n_all, esc(ds_word),
           esc(ds_cols[0]), esc(ds_cols[1]), esc(ds_cols[2]), esc(ds_cols[3]),
           esc(ds_cols[4]), "".join(rows),
           esc(cls_legend)))

    # angles morts du DATASET (unknown_exposure — enregistré dans l'artefact)
    unknowns = asm["exposure"].get("unknown_exposure", [])
    unk_items = "".join('<li><b>%s</b><span> — %s</span></li>'
                        % (esc(u.get("origin", "")), esc(u.get("detail", "")))
                        for u in unknowns)
    unknown = ('<div class="mod-blind"><p class="mod-blind-h">%s</p><ul class="use-list" '
               'style="margin:0;padding:0;list-style:none">%s</ul><p style="margin:.5rem 0 0;'
               'font-size:var(--fs-body-s);color:var(--txt-d-2)">%s</p></div>'
               % (esc(unknown_h_t % len(unknowns)), unk_items, esc(unknown_d)))

    body = ('<p class="mod-intro">%s</p>'
            '<div class="mod-cols"><div>%s</div><div>%s</div></div>%s%s%s'
            % (esc(intro_t % n_all), lst, fiche, blind, dataset, unknown))
    hint_p = '<p class="mod-note" style="margin-top:.6rem">%s</p>' % esc(hint)
    return module_frame(loc, "m1", kicker, title, body + hint_p,
                        _src_meta(art, digest, loc), note)


def _m1_fiche(a, labels, f_unknown, loc):
    funcs = "; ".join(
        "%s=%s (%s, basis %s)" % (f.get("label"), f.get("value"), f.get("state"), f.get("basis"))
        for f in a.get("functions", []))
    prov = a.get("provenance", {})
    rows = [
        ("id", a.get("id", "")),
        (labels["kind"], a.get("kind", "")),
        (labels["location"], a.get("location", "")),
        (labels["algorithm"], "%s%s" % (a.get("algorithm", ""),
                                        (" · %s %s" % (a.get("key_size"), "bits"))
                                        if a.get("key_size") else "")),
        (labels["family"], a.get("family", "")),
        (labels["lifecycle"], "%s · %s" % (a.get("lifecycle", ""), a.get("environment", ""))),
        (labels["source types"], ", ".join(prov.get("source_types", [])) or "—"),
        (labels["usage"], funcs or "—"),
    ]
    v = a.get("validation", {})
    if v:
        rows.append((labels["observations"], "%s %s · %s: %s"
                     % (v.get("observations", "?"), ("obs" if loc == "en" else "obs."),
                        ("states" if loc == "en" else "états"),
                        ", ".join(v.get("states", [])))))
    dl = "<dl>%s</dl>" % "".join(
        "<dt>%s</dt><dd>%s</dd>" % (esc(k), esc(val)) for k, val in rows if str(val).strip())
    # exposition : RSA 2048 = quantum-vulnerable (NIST IR 8547, KB publique du site) ;
    # « cryptography » = unmapped DANS l'artefact lui-même (quality.unmapped_algorithms)
    alg = (a.get("algorithm") or "").lower()
    if alg == "rsa":
        verdict = ('<p class="verdict-qv" style="font-family:var(--mono);font-size:var(--fs-meta);'
                   'margin:.6rem 0 0">%s: RSA — quantum-vulnerable (NIST IR 8547)</p>'
                   % ("exposure" if loc == "en" else "exposition"))
    elif alg == "cryptography":
        verdict = ('<p style="font-family:var(--mono);font-size:var(--fs-meta);color:var(--txt-d-3);'
                   'margin:.6rem 0 0">%s: %s — unmapped_algorithm (quality)</p>'
                   % (("exposure" if loc == "en" else "exposition"), esc(f_unknown)))
    else:
        verdict = ""
    return "<h4>%s</h4>%s%s" % (esc(a.get("id", "")), dl, verdict)


def _m1_relations(art, a, loc, rels_h):
    rels = [r for r in art.get("relations", [])
            if r.get("from") == a.get("id") or r.get("to") == a.get("id")]
    if not rels:
        return ""
    trs = []
    for r in rels:
        st = r.get("state", "")
        cls = "st-conf" if st == "confirmed" else ("st-potential" if st == "potential" else "st-inferred")
        basis = r.get("basis") or (r.get("provenance", {}).get("method") or "")
        trs.append(
            '<tr><td><code>%s</code></td><td>%s → %s</td><td><span class="%s">%s</span></td>'
            '<td class="mod-tbasis">%s</td></tr>'
            % (esc(r.get("id", "")), esc(r.get("from", "")), esc(r.get("to", "")),
               cls, esc(st), esc((basis[:72] + "…") if len(basis) > 72 else basis)))
    return ('<p class="mod-fiche-h" style="font-family:var(--mono);font-size:var(--fs-meta);'
            'letter-spacing:.08em;text-transform:uppercase;color:var(--txt-d-3);margin:1rem 0 .4rem">'
            '%s</p><div class="table-wrap"><table class="table-data">'
            '<thead><tr><th>id</th><th>%s</th><th>%s</th><th>basis</th></tr></thead>'
            '<tbody>%s</tbody></table></div>'
            % (esc(rels_h), ("endpoints" if loc == "en" else "extrémités"),
               ("state" if loc == "en" else "état"), "".join(trs)))


# ---------------------------------------------------------------------------
# M2 — Dependency Path Walker (couche 80, P1 interactif)
# ---------------------------------------------------------------------------
def render_m2(loc):
    art, digest = load("migration__reference.json")
    notes = art.get("notes", "")
    prop = art.get("propagation", {})
    paths = art["paths"]
    # sources distinctes (mono) — l'explorateur part d'un actif EXPOSÉ
    srcs = []
    seen = set()
    for p in paths:
        s = p.get("source_asset_id", "")
        if s and s not in seen:
            seen.add(s)
            srcs.append(s)
    if loc == "en":
        kicker, title = "M2 — Dependency Path Walker", "Follow exposure through explicit paths"
        sel_h = "Exposed source (%d sources)" % len(srcs)
        hint = "Pick a source, then a path — every hop carries its relation id, its state and its basis."
        legend = ("A potential path stays potential — never confirmed by accumulation "
                  "(chantier 80 wall). Inferred hops are counted, never promoted.")
        # v116 : blast_radius est une LISTE de dicts (impacted_id, via_paths…)
        # — interpolée brute, elle vidait des centaines de lignes de JSON
        # dans la note du module (BLOQUANT VLM « dump JSON brut »). Le compte
        # suffit ; le détail vit dans l'artefact épinglé.
        _br = prop.get("blast_radius", [])
        _n_br = len(_br) if isinstance(_br, list) else _br
        note = ("Migration intelligence layer — 173 explicit paths, 69 constraints, "
                "41 multi-hop pairs over the lab dataset (87 assets). Blast radius: %s "
                "impacted pairs. Foundations, nothing run."
                % _n_br)
        empty = "Select a source to draw its paths."
        # chantier 85 — preuve au clic d'arête + intro plain-language
        intro = ("What you are looking at: when one exposed algorithm is used by "
                 "other assets, its exposure spreads along dependencies. Pick a "
                 "source, pick a path — every hop is a recorded relation with an id, "
                 "a state and a proof. Click an edge of the map to read its proof; "
                 "click a source node to restart the walk from it.")
        proof_hint = ("Edge proof — click an edge to read its relation id, endpoints, "
                      "state and evidence: the proof carried by the recorded hop.")
        p_l = {"t": "edge proof", "rel": "relation", "ep": "endpoints",
               "st": "state", "ev": "evidence", "nosrc": ("this node is not an "
               "exposed source — the walker starts from exposed sources only")}
    else:
        kicker, title = "M2 — Marcheur de chemins de dépendance", "Suivre l'exposition par chemins explicites"
        sel_h = "Source exposée (%d sources)" % len(srcs)
        hint = "Choisissez une source puis un chemin — chaque saut porte son id de relation, son état et sa base."
        legend = ("Un chemin potential reste potential — jamais confirmé par accumulation "
                  "(mur du chantier 80). Les sauts inférés sont comptés, jamais promus.")
        _br = prop.get("blast_radius", [])
        _n_br = len(_br) if isinstance(_br, list) else _br
        note = ("Couche intelligence de migration — 173 chemins explicites, 69 contraintes, "
                "41 paires multi-sauts sur le dataset lab (87 actifs). Rayon d'explosion : %s "
                "paires impactées. Fondations, rien n'est exécuté."
                % _n_br)
        empty = "Sélectionnez une source pour tracer ses chemins."
        # chantier 85 — preuve au clic d'arête + intro plain-language
        intro = ("Ce que vous regardez : quand un algorithme exposé est utilisé par "
                 "d'autres actifs, son exposition se propage le long des dépendances. "
                 "Choisissez une source puis un chemin — chaque saut est une relation "
                 "enregistrée avec un id, un état et une preuve. Cliquez une arête de "
                 "la carte pour lire sa preuve ; cliquez un nœud source pour relancer "
                 "le parcours depuis lui.")
        proof_hint = ("Preuve d'arête — cliquez une arête pour lire son id de relation, "
                      "ses extrémités, son état et son evidence : la preuve portée par "
                      "le saut enregistré.")
        p_l = {"t": "preuve d'arête", "rel": "relation", "ep": "extrémités",
               "st": "état", "ev": "evidence", "nosrc": ("ce nœud n'est pas une "
               "source exposée — le marcheur part des sources exposées uniquement")}

    opts = "".join('<option value="%d"%s>%s</option>' % (i, " selected" if i == 0 else "",
                                                         esc(s)) for i, s in enumerate(srcs))
    sel = ('<p class="mod-lh">%s</p>'
           '<select class="mod-select" data-m2-select aria-label="%s" '
           'style="font-family:var(--mono);font-size:var(--fs-data);color:var(--txt-d);'
           'background:var(--surface-2);border:1px solid var(--hairline);border-radius:var(--r-sm);'
           'padding:.5rem .6rem;width:100%%">%s</select>'
           % (esc(sel_h), esc(sel_h), opts))
    svg_h = ('<svg class="mod-svg" data-m2-svg viewBox="0 0 640 240" role="img" '
             'aria-label="dependency paths"></svg>')
    # v115 (audit VLM « pas de légende ni d'échelle ») : légende visuelle de la
    # carte — source / atteint, arêtes confirmées / potentielles / active.
    if loc == "en":
        lg_src, lg_reach = "source (exposed)", "reached asset"
        lg_pot, lg_conf, lg_on = "potential edge", "confirmed edge", "active path"
    else:
        lg_src, lg_reach = "source (exposée)", "actif atteint"
        lg_pot, lg_conf, lg_on = "arête potentielle", "arête confirmée", "chemin actif"
    legend_map = ('<p class="mod-legend"><b aria-hidden="true"></b>%s '
                  '<b class="lg-reach" aria-hidden="true"></b>%s '
                  '<i aria-hidden="true"></i>%s <i class="lg-conf" aria-hidden="true"></i>%s '
                  '<i class="lg-on" aria-hidden="true"></i>%s</p>'
                  % (esc(lg_src), esc(lg_reach), esc(lg_pot), esc(lg_conf), esc(lg_on)))
    rail = ('<div class="mod-rail" data-m2-rail><p class="mod-note">%s</p></div>' % esc(empty))
    toggle = ('<label class="mod-toggle" style="display:inline-flex;align-items:center;gap:.5rem;'
              'font-family:var(--mono);font-size:var(--fs-meta);color:var(--txt-d-2);margin-top:.6rem">'
              '<input type="checkbox" data-m2-hide-inferred> %s</label>'
              % esc("hide inferred (never removed)" if loc == "en" else "masquer inférés (jamais supprimés)"))
    legend_p = '<p class="mod-note">%s</p>' % esc(legend)
    # chantier 85 — panneau de preuve (rempli par l'agent au clic d'arête)
    proof = ('<div class="m2-proof" data-m2-proof hidden data-l-t="%s"'
             ' data-l-rel="%s" data-l-ep="%s" data-l-st="%s" data-l-ev="%s"'
             ' data-l-nosrc="%s"></div>'
             '<p class="mod-note">%s</p>'
             % (esc(p_l["t"]), esc(p_l["rel"]), esc(p_l["ep"]), esc(p_l["st"]),
                esc(p_l["ev"]), esc(p_l["nosrc"]), esc(proof_hint)))
    body = ('<p class="mod-intro">%s</p>'
            '<div class="mod-cols"><div>%s%s%s%s%s</div><div>%s%s</div></div>'
            % (esc(intro), sel, svg_h, legend_map, proof, toggle, rail, legend_p))

    # données compactes figées — compression par tables de jetons (nœuds,
    # états, preuves) : les OCTETS de l'artefact restent la source ; cette
    # sérialisation n'est qu'une forme compacte des mêmes chemins.
    nodes, evs, states = [], [], []
    _nidx, _eidx, _sidx = {}, {}, {}

    def _n(id_):
        if id_ not in _nidx:
            _nidx[id_] = len(nodes)
            nodes.append(id_)
        return _nidx[id_]

    def _e(ev):
        if ev not in _eidx:
            _eidx[ev] = len(evs)
            evs.append(ev)
        return _eidx[ev]

    def _s(st):
        if st not in _sidx:
            _sidx[st] = len(states)
            states.append(st)
        return _sidx[st]

    compact = [[_n(p.get("source_asset_id", "")), _s(p.get("state", "")), p.get("depth", 0),
                p.get("inferred_hops", 0),
                [[_n(h.get("from", "")), h.get("relation_id", ""), _s(h.get("state", "")),
                  _n(h.get("to", "")), _e(h.get("evidence_ref", ""))] for h in p.get("hops", [])]]
               for p in paths]
    data_obj = {"nodes": nodes, "states": states, "evs": evs, "srcs": [_n(s) for s in srcs],
                "paths": compact}
    return module_frame(loc, "m2", kicker, title, body,
                        _src_meta(art, digest, loc), note,
                        data_block_id="m2-data", data_obj=data_obj)


# ---------------------------------------------------------------------------
# M3 — Governed Approval Flow (couche 81 — chantier 85 : interactif)
# ---------------------------------------------------------------------------
# Le cas fondateur ec-null REJOUÉ pas à pas : six étapes RÉELLES (versions du
# store 1/5/6/7/8/9 de orc_796ace4e81, extraites vers ecnull_case.json).
# Tout est pré-rendu par la build et basculé par l'agent — zéro dérive entre
# la dégradation sans JS (les six étapes empilées) et l'interactif ; zéro
# simulation : chaque badge, entrée de journal, empreinte et raison de
# blocage vient de l'artefact figé. Reset = retour à l'étape 1.
# ---------------------------------------------------------------------------
_M3_KIND_CLS = {
    "decision-requested": "st-potential",
    "decision-settled": "st-conf",
    "scope-drift": "st-inferred",
}


def _m3_badge(val):
    cls = {
        "proposed": "m3-b--proposed", "requires-human-decision": "m3-b--human",
        "approved": "m3-b--approved", "valid": "m3-b--valid",
        "stale": "m3-b--stale", "pending-approval": "m3-b--pending",
        "ready": "m3-b--ready", "blocked": "m3-b--blocked",
    }.get(val, "m3-b--plain")
    return '<span class="m3-b %s">%s</span>' % (cls, esc(val))


def render_m3(loc):
    case, digest = load("ecnull_case.json")
    stages = case["stages"]
    if loc == "en":
        kicker, title = "M3 — Governed Approval Flow", "Approval is a human, governed decision"
        intro = ("What you are looking at: one migration package — the one that retires "
                 "algo:ec-null — walked through its recorded life. The engine proposes "
                 "and detects; only a human approves. Replay the six recorded stages: "
                 "every badge, log entry and fingerprint below is real, read-only.")
        step_k = ["01 · proposed — nothing settled",
                  "02 · a human decision is requested",
                  "03 · approved by a human",
                  "04 · the dependency changes — drift",
                  "05 · re-approval requested",
                  "06 · re-approved against the new scope"]
        captions = [
            "The starting point. The engine proposes the package that would retire "
            "algo:ec-null — and nothing is settled: the engine never approves its own "
            "proposal. Note the scope fingerprint 1802cdee… — every approval will be "
            "bound to this exact footprint of two assets.",
            "A human is asked to decide. The request itself is recorded — who asked, "
            "when, why. A settlement without a motive would be refused by the engine's "
            "gates; the engine settling its own proposal would be refused.",
            "The approval. Vitalcheffe — a human — settles the request; author, date, "
            "motive and scope reference are written to the decision log. Readiness "
            "becomes ready. This approval is bound to fingerprint 1802cdee… (2 assets) "
            "and to nothing else — it is a decision, never an execution.",
            "The dependency changes: a service is discovered using ec-null — a new "
            "confirmed relation, a new CBOM (cbom_a3e78fcd2e), a new assessment, a new "
            "migration (mig_6082ea82ba). The recomputed footprint no longer matches "
            "(1802cdee… → c561c41d…, 2 → 13 assets). The drift is detected: the old "
            "approval no longer suffices, it is marked stale, and readiness falls back "
            "to blocked. Nothing was repaired silently — the engine surfaced it.",
            "Re-approval is a fresh human passage: a new request is logged — “the scope "
            "drifted — a fresh decision is required”. Staleness is never repaired "
            "automatically: no code path can turn stale back to valid by itself.",
            "The re-approval — by Vitalcheffe, against the NEW fingerprint c561c41d…, "
            "motive recorded. The decision log now carries the whole story: request, "
            "approval, drift, new request, re-approval. The stale reason is gone; "
            "readiness is recomputed and stays blocked — for other recorded reasons "
            "(dependents not assessable, upstream unresolved). Approval is a decision; "
            "it is never execution.",
        ]
        prev_l, next_l, reset_l = "← previous", "next →", "reset"
        count_pat, ver_l = "stage %d/6", "store version %d of 9"
        lab = {"gov": "governance", "val": "decision validity", "rdy": "readiness",
               "fp": "scope fingerprint", "scope": "confirmed scope",
               "assets": "assets", "by": "by", "log": "decision log — %d entries",
               "log_empty": "empty — the engine never settles its own proposal",
               "blk": "blocking reasons (%d)", "dec": "decision: %s"}
        note = ("Founder case of chantier 81, replayed step by step from the recorded "
                "store versions 1, 5, 6, 7, 8 and 9 of orc_796ace4e81 (laboratory, "
                "2026-12-08) — read-only, resettable, reproducible. Orchestration layer: "
                "37 governed packages, readiness recomputed from preconditions.")
        src_l = "founder case · store versions 1–9"
        date_l = "2026-12-08"
        added_l = "drifted in"
    else:
        kicker, title = "M3 — Flux d'approbation gouverné", "L'approbation est une décision humaine gouvernée"
        intro = ("Ce que vous regardez : un package de migration — celui qui retirerait "
                 "algo:ec-null — suivi tout au long de sa vie enregistrée. Le moteur "
                 "propose et détecte ; seul un humain approuve. Rejouez les six étapes "
                 "enregistrées : chaque badge, entrée de journal et empreinte ci-dessous "
                 "est réel, en lecture seule.")
        step_k = ["01 · proposé — rien de réglé",
                  "02 · une décision humaine est demandée",
                  "03 · approuvé par un humain",
                  "04 · la dépendance change — dérive",
                  "05 · ré-approbation demandée",
                  "06 · ré-approuvé contre le nouveau périmètre"]
        captions = [
            "Le point de départ. Le moteur propose le package qui retirerait "
            "algo:ec-null — et rien n'est réglé : le moteur n'approuve jamais sa propre "
            "proposition. Notez l'empreinte de périmètre 1802cdee… — toute approbation "
            "sera bornée à cette empreinte exacte de deux actifs.",
            "Un humain est invité à décider. La demande elle-même est consignée — qui a "
            "demandé, quand, pourquoi. Un règlement sans motif serait refusé par les "
            "murs du moteur ; le moteur qui règle sa propre proposition serait refusé.",
            "L'approbation. Vitalcheffe — un humain — règle la demande ; auteur, date, "
            "motif et référence de périmètre sont écrits au journal. La disponibilité "
            "passe à ready. Cette approbation est bornée à l'empreinte 1802cdee… "
            "(2 actifs) et à rien d'autre — c'est une décision, jamais une exécution.",
            "La dépendance change : un service est découvert utilisant ec-null — nouvelle "
            "relation confirmée, nouveau CBOM (cbom_a3e78fcd2e), nouvel assessment, "
            "nouvelle migration (mig_6082ea82ba). L'empreinte recomptée ne correspond "
            "plus (1802cdee… → c561c41d…, 2 → 13 actifs). La dérive est détectée : "
            "l'ancienne approbation ne suffit plus, elle est marquée stale, et la "
            "disponibilité retombe à bloqué. Rien n'a été réparé en silence — le moteur "
            "l'a remonté.",
            "La ré-approbation est un passage humain neuf : une nouvelle demande est "
            "consignée — « the scope drifted — a fresh decision is required ». La "
            "péremption ne se répare jamais automatiquement : aucun chemin de code ne "
            "peut seul replacer stale en valid.",
            "La ré-approbation — par Vitalcheffe, contre la NOUVELLE empreinte "
            "c561c41d…, motif consigné. Le journal porte désormais toute l'histoire : "
            "demande, approbation, dérive, nouvelle demande, ré-approbation. Le motif "
            "stale est parti ; la disponibilité est recomptée et reste bloquée — pour "
            "d'autres raisons enregistrées (dépendants non évaluables, amont non réglé). "
            "L'approbation est une décision ; ce n'est jamais une exécution.",
        ]
        prev_l, next_l, reset_l = "← précédente", "suivante →", "reset"
        count_pat, ver_l = "étape %d/6", "version du store %d/9"
        lab = {"gov": "gouvernance", "val": "validité de décision", "rdy": "disponibilité",
               "fp": "empreinte de périmètre", "scope": "périmètre confirmé",
               "assets": "actifs", "by": "par", "log": "journal de décision — %d entrées",
               "log_empty": "vide — le moteur ne règle jamais sa propre proposition",
               "blk": "raisons de blocage (%d)", "dec": "décision : %s"}
        note = ("Cas fondateur du chantier 81, rejoué pas à pas depuis les versions du "
                "store 1, 5, 6, 7, 8 et 9 de orc_796ace4e81 (laboratoire, 2026-12-08) "
                "— lecture seule, réinitialisable, reproductible. Couche orchestration : "
                "37 packages gouvernés, disponibilité recomptée depuis les préconditions.")
        src_l = "cas fondateur · versions du store 1–9"
        date_l = "2026-12-08"
        added_l = "entré en dérive"

    # périmètre initial (étape 1) — sert à marquer les actifs AJOUTÉS par la dérive
    base_scope = set(stages[0]["package"]["scope_confirmed"])

    secs = []
    for i, st in enumerate(stages):
        p = st["package"]
        scope_now = p["scope_confirmed"]
        chips = "".join(
            '<li class="%s">%s</li>' % ("m3-scope-add" if a not in base_scope else "", esc(a))
            for a in scope_now)
        state_dl = "".join(
            "<dt>%s</dt><dd>%s</dd>" % (esc(lab[k]), v) for k, v in (
                ("gov", _m3_badge(p["governance_status"])),
                ("val", _m3_badge(p["decision_validity"])),
                ("rdy", _m3_badge(p["readiness"])),
                ("fp", '<code class="m3-fp">%s</code>' % esc(p["scope_fingerprint"])),
                ("scope", "%d %s" % (len(scope_now), esc(lab["assets"]))),
            ))
        dl = p.get("decision_log", [])
        log_html = '<p class="m3-log-empty">%s</p>' % esc(lab["log_empty"]) if not dl else ""
        if dl:
            entries = []
            for e in dl:
                kcls = _M3_KIND_CLS.get(e.get("kind", ""), "st-inferred")
                fp = e.get("scope_ref", "")
                nfp = e.get("new_scope_ref", "")
                dec = (" · " + esc(lab["dec"] % esc(e.get("decision", "")))) if e.get("decision") else ""
                fps = ('<span class="m3-log-fp">%s</span>' % esc(fp)) if fp else ""
                if nfp:
                    fps = ('<span class="m3-log-fp">%s → %s</span>' % (esc(fp), esc(nfp)))
                entries.append(
                    '<div class="m3-log-e"><span class="%s">%s</span>'
                    '<span class="m3-log-who">%s %s · %s%s</span>'
                    '<p class="m3-log-m">%s</p>%s</div>'
                    % (kcls, esc(e.get("kind", "")), esc(lab["by"]), esc(e.get("by", "")),
                       esc((e.get("at", ""))[:19].replace("T", " ")), dec,
                       esc(e.get("motive", "")), fps))
            log_html = "".join(entries)
        log_block = ('<p class="m3-log-h">%s</p><div class="m3-log">%s</div>'
                     % (esc(lab["log"] % len(dl)), log_html))
        blks = p.get("blocking_reasons", []) or []
        blk_block = ""
        if blks:
            lis = "".join('<li><b>%s</b><span> — %s</span></li>'
                          % (esc(b.get("code", "")), esc(b.get("basis", ""))) for b in blks)
            blk_block = ('<div class="m3-blk"><p class="m3-blk-h">%s</p>'
                         '<ul class="m3-blk-list">%s</ul></div>'
                         % (esc(lab["blk"] % len(blks)), lis))
        scope_hint = (" <span class=\"m3-scope-note\">%s</span>" % esc(added_l)) if i >= 3 else ""
        secs.append(
            '<section class="m3-stage" data-m3-stage="%d"%s>'
            '<header class="m3-stage-h"><span class="m3-stage-k">%s</span>'
            '<span class="m3-ver">%s</span></header>'
            '<div class="m3-grid"><dl class="m3-state">%s</dl>'
            '<div class="m3-scope"><p class="m3-scope-h">scope_confirmed (%d)%s</p>'
            '<ul class="m3-scope-list">%s</ul></div></div>'
            '%s%s<p class="m3-cap">%s</p></section>'
            % (i, "" if i == 0 else " hidden", esc(step_k[i]),
               esc(ver_l % st["store_version"]), state_dl, len(scope_now), scope_hint,
               chips, log_block, blk_block, esc(captions[i])))

    dots = "".join('<li><button type="button" class="m3-dot%s" data-m3-dot="%d"'
                    ' aria-pressed="%s">%d</button></li>'
                    % (" is-on" if i == 0 else "", i, "true" if i == 0 else "false", i + 1)
                    for i in range(len(stages)))
    nav = ('<div class="m3-nav" data-m3-nav role="group" aria-label="stages">'
           '<button type="button" class="m3-btn" data-m3-prev>%s</button>'
           '<ol class="m3-dots">%s</ol>'
           '<button type="button" class="m3-btn" data-m3-next>%s</button>'
           '<span class="m3-count" data-m3-count data-pattern="%s">%s</span>'
           '<button type="button" class="m3-btn m3-btn--reset" data-m3-reset>%s</button>'
           '</div>'
           % (esc(prev_l), dots, esc(next_l), esc(count_pat),
              esc(count_pat.replace("%d", "1")), esc(reset_l)))
    wall = ("The engine never settles its own proposal. The author of every decision is "
            "human and displayed. No execution vocabulary appears." if loc == "en" else
            "Le moteur ne règle jamais sa propre proposition. L'auteur de chaque décision "
            "est humain et affiché. Aucun vocabulaire d'exécution n'apparaît.")
    intro_p = '<p class="mod-intro">%s</p>' % esc(intro)
    wall_p = '<p class="mod-note">%s</p>' % esc(wall)
    src_html = ('<span class="mod-src">%s <b>%s</b> · %s · <span title="%s">sha256 %s…</span></span>'
                % (esc(src_l), esc(case["orchestration_id"]), esc(date_l),
                   esc(digest), esc(digest[:12])))
    body = intro_p + nav + "".join(secs) + wall_p
    return module_frame(loc, "m3", kicker, title, body, src_html, note)


# ---------------------------------------------------------------------------
# M4 — Migration Sequencer (couche 81 — chantier 85 : interactif)
# ---------------------------------------------------------------------------
# 37 cartes-boutons dans le rail ; chaque package porte sa FICHE pré-rendue
# (readiness, raisons de blocage avec base, facteurs de priorité, dépendances,
# périmètre confirmé + empreinte) — bascule de visibilité par l'agent, comme
# M1 : zéro dérive entre la dégradation sans JS et l'interactif. Filtre
# readiness (all / blocked / pending-approval). Toujours : un ordre, jamais
# un calendrier — pas de dates, pas de ressources, pas de contraintes d'org.
# ---------------------------------------------------------------------------
def render_m4(loc):
    art, digest = load("orchestration__reference.json")
    prog = art["program"]
    order = prog["schedule"]["order"]
    edges = prog["schedule"]["edges"]
    cycles = prog["schedule"]["cycles"]
    preconds = prog["preconditions"]
    pkgs = {p["id"]: p for p in prog["packages"]}
    n_blocked = sum(1 for p in pkgs.values() if p["readiness"] == "blocked")
    n_pending = sum(1 for p in pkgs.values() if p["readiness"] == "pending-approval")
    order_by_gp = {e["gp_id"]: e for e in order}
    if loc == "en":
        kicker, title = "M4 — Migration Sequencer", "An order, never a calendar"
        intro = ("What you are looking at: the migration program of the lab dataset — "
                 "37 packages, each retiring one exposed cryptographic primitive. The "
                 "order is computed from recorded dependency edges only. Click a "
                 "package for its recorded sheet; filter by readiness.")
        legend = ("An order, never a calendar — no dates, no resources, no org "
                  "constraints. 37 deterministic positions on 8 hard edges; 2 "
                  "coordination groups declared (5 members, never silently broken).")
        note = ("Orchestration layer — the sequence respects every hard dependency "
                "edge. Readiness is recomputed from six preconditions: "
                + ", ".join(p["code"] for p in preconds) + ".")
        blocked_l, pend_l, pos_l = "blocked", "pending", "position"
        all_l = "all"
        lab = {"rdy": "readiness", "gov": "governance", "pri": "priority (computed)",
               "factors": "factors", "dep": "depends on",
               "coord": "coordination group", "scope": "confirmed scope",
               "assets": "assets", "fp": "scope fingerprint", "wp": "work package",
               "scn": "scenario", "blk": "blocking reasons (%d)",
               "none": "none recorded", "constraints": "activated constraints"}
        filter_l = "filter"
        f_all = "all"
    else:
        kicker, title = "M4 — Séquenceur de migration", "Un ordre, jamais un calendrier"
        intro = ("Ce que vous regardez : le programme de migration du dataset de "
                 "laboratoire — 37 packages, chacun retirant une primitive "
                 "cryptographique exposée. L'ordre est calculé depuis les arêtes de "
                 "dépendance enregistrées uniquement. Cliquez un package pour sa fiche "
                 "enregistrée ; filtrez par disponibilité.")
        legend = ("Un ordre, jamais un calendrier — pas de dates, pas de ressources, "
                  "pas de contraintes d'organisation. 37 positions déterministes sur 8 "
                  "arêtes dures ; 2 groupes de coordination déclarés (5 membres, "
                  "jamais cassés en silence).")
        note = ("Couche orchestration — la séquence respecte chaque arête de dépendance "
                "dure. La disponibilité est recomptée depuis six préconditions : "
                + ", ".join(p["code"] for p in preconds) + ".")
        blocked_l, pend_l, pos_l = "bloqué", "en attente", "position"
        all_l = "tous"
        lab = {"rdy": "disponibilité", "gov": "gouvernance", "pri": "priorité (calculée)",
               "factors": "facteurs", "dep": "dépend de",
               "coord": "groupe de coordination", "scope": "périmètre confirmé",
               "assets": "actifs", "fp": "empreinte de périmètre", "wp": "lot de travail",
               "scn": "scénario", "blk": "raisons de blocage (%d)",
               "none": "aucune enregistrée", "constraints": "contraintes activées"}
        filter_l = "filtre"
        f_all = "tous"

    # cartes du rail — boutons (tap target 44 px) portant la classe readiness
    cards = []
    for entry in order:
        gp = entry.get("gp_id", "")
        pos = entry.get("position", 0)
        p = pkgs.get(gp, {})
        r = p.get("readiness", "")
        cls = "ok" if r == "ready" else ("bl" if r == "blocked" else "")
        st_l = blocked_l if r == "blocked" else pend_l
        cards.append(
            '<li><button type="button" class="mod-seq-card" data-m4-card="%s" '
            'data-m4-cls="%s" aria-pressed="false"><b>%02d</b><span class="sc-id">%s'
            '</span><span class="%s">%s</span></button></li>'
            % (esc(gp), esc(r), pos, esc(gp), cls, esc(st_l)))
    rail = ('<div class="mod-rail-seq" tabindex="0" aria-label="sequence">'
            '<ol class="mod-seq-list">%s</ol></div>' % "".join(cards))

    # fiches pré-rendues — UNE par package, la première visible
    sheets = []
    for i, entry in enumerate(order):
        gp = entry.get("gp_id", "")
        p = pkgs.get(gp, {})
        pos = entry.get("position", 0)
        blks = p.get("blocking_reasons", []) or []
        blk_html = ""
        if blks:
            lis = "".join(
                '<li><b>%s</b><span class="m4-blk-d"> — %s</span>'
                '<span class="m4-blk-b">base: %s</span></li>'
                % (esc(b.get("code", "")), esc(b.get("detail", "")), esc(b.get("basis", "")))
                for b in blks)
            blk_html = ('<p class="m4-blk-h">%s</p><ul class="m4-blk-list">%s</ul>'
                        % (esc(lab["blk"] % len(blks)), lis))
        else:
            blk_html = '<p class="m4-blk-h">%s</p>' % esc(lab["none"])
        pri = p.get("priority_basis", {})
        factors = ", ".join(pri.get("justification", [])) or "—"
        deps = ", ".join(entry.get("depends_on", [])) or "—"
        coord = entry.get("cycle_group")
        coord_v = (str(coord) if coord else "—")
        scope_conf = p.get("scope_confirmed", []) or []
        scope_v = "%d %s" % (len(scope_conf), lab["assets"])
        sheets.append(
            '<section class="m4-sheet-p" data-m4-sheet-for="%s"%s>'
            '<h4>%s · %s %02d</h4>'
            '<dl><dt>%s</dt><dd>%s</dd>'
            '<dt>%s</dt><dd>%s</dd>'
            '<dt>%s</dt><dd>%d · %s: %s</dd>'
            '<dt>%s</dt><dd>%s</dd>'
            '<dt>%s</dt><dd>%s</dd>'
            '<dt>%s</dt><dd>%s</dd>'
            '<dt>%s</dt><dd>%s</dd>'
            '<dt>%s</dt><dd><code>%s</code></dd>'
            '<dt>%s</dt><dd><code>%s</code></dd></dl>'
            '%s</section>'
            % (esc(gp), "" if i == 0 else " hidden",
               esc(gp), esc(pos_l), pos,
               esc(lab["rdy"]), _m3_badge(p.get("readiness", "")),
               esc(lab["gov"]), esc(p.get("governance_status", "")),
               esc(lab["pri"]), pri.get("score", 0), esc(lab["factors"]), esc(factors),
               esc(lab["dep"]), esc(deps),
               esc(lab["coord"]), esc(coord_v),
               esc(lab["scope"]), esc(scope_v),
               esc(lab["fp"]), '<code class="m3-fp">%s</code>' % esc(p.get("scope_fingerprint", "")),
               esc(lab["wp"]), esc(p.get("migration_wp_id", "—")),
               esc(lab["scn"]), esc(p.get("scenario_id", "—")),
               blk_html))

    controls = ('<div class="m4-controls" role="group" aria-label="%s">'
                '<button type="button" class="m4-chip" data-m4-filter="all" '
                'aria-pressed="true">%s <b>37</b></button>'
                '<button type="button" class="m4-chip" data-m4-filter="blocked" '
                'aria-pressed="false">%s <b>%d</b></button>'
                '<button type="button" class="m4-chip" data-m4-filter="pending-approval" '
                'aria-pressed="false">%s <b>%d</b></button></div>'
                % (esc(filter_l), esc(f_all), esc(blocked_l), n_blocked,
                   esc(pend_l), n_pending))

    edges_items = "; ".join("%s → %s" % (e.get("from_gp", ""), e.get("to_gp", ""))
                             for e in edges[:8])
    cycle_members = sorted(set(
        gp for c in cycles for e in c.get("edges", [])
        for gp in (e.get("from_gp"), e.get("to_gp")) if gp))
    cycles_note = ("%d coordination groups · %d members"
                   % (len(cycles), len(cycle_members)) if loc == "en" else
                   "%d groupes de coordination · %d membres"
                   % (len(cycles), len(cycle_members)))
    edges_p = ('<p class="mod-note">%s: %s · %s</p>'
               % (esc("hard edges" if loc == "en" else "arêtes dures"),
                  esc(edges_items), esc(cycles_note)))
    body = ('<p class="mod-intro">%s</p>%s%s<div class="m4-sheet" data-m4-sheet>%s</div>'
            '%s<p class="mod-note">%s</p>'
            % (esc(intro), controls, rail, "".join(sheets), edges_p, esc(legend)))
    return module_frame(loc, "m4", kicker, title, body,
                        _src_meta(art, digest, loc), note)


# ---------------------------------------------------------------------------
# La chaîne 77→81 + tableau specs (v25-pages.json /platform)
# ---------------------------------------------------------------------------
def render_chain(loc):
    if loc == "en":
        t = "The stratified chain — five numbered layers (77 to 81)"
        d = ("Each layer consumes the previous one's recorded output and adds its own "
             "guarantee. The modules below walk the real artifacts of that chain.")
        layers = [("77", "Discovery", "authorized runs, provenance on every observation"),
                  ("78", "Cryptographic Intelligence", "the CBOM, its states and its blind spots"),
                  ("79", "Assessment", "18 impacts scored against the 2030/2035 deadlines"),
                  ("80", "Migration Intelligence", "explicit paths, constraints, work packages"),
                  ("81", "Orchestration", "governed approval, deterministic sequencing")]
    else:
        t = "La chaîne stratifiée — cinq couches numérotées (77 à 81)"
        d = ("Chaque couche consomme la sortie enregistrée de la précédente et apporte sa "
             "propre garantie. Les modules ci-dessous parcourent les artefacts réels de "
             "cette chaîne.")
        layers = [("77", "Discovery", "runs autorisés, provenance sur chaque observation"),
                  ("78", "Intelligence cryptographique", "le CBOM, ses états et ses angles morts"),
                  ("79", "Assessment", "18 impacts notés contre les échéances 2030/2035"),
                  ("80", "Intelligence de migration", "chemins explicites, contraintes, lots"),
                  ("81", "Orchestration", "approbation gouvernée, séquençage déterministe")]
    row = "".join(
        '<div class="chain-node"><span class="chain-n">%s</span><b>%s</b><span>%s</span></div>'
        % (esc(n), esc(t2), esc(d2)) for n, t2, d2 in layers)
    return ('<div class="chain" role="img" aria-label="%s">%s</div>'
            '<p class="mod-note">%s</p>' % (esc(t), row, esc(d)))


def render_specs(loc):
    _, a_digest = load("assessment__reference.json")
    _, m_digest = load("migration__reference.json")
    o_art, o_digest = load("orchestration__reference.json")
    readiness = {"blocked": 0, "pending-approval": 0}
    for p in o_art["program"]["packages"]:
        readiness[p["readiness"]] = readiness.get(p["readiness"], 0) + 1
    if loc == "en":
        h = "The lab dataset behind these modules — dated, sourced"
        caveat = "laboratory dataset — recorded runs only, 2026-12-08"
        rows = [("assets assessed", "87"), ("impacts (confirmed/potential)", "18 (17/1)"),
                 ("explicit paths", "173"), ("multi-hop pairs", "41"),
                 ("constraints observed", "69"), ("work packages proposed", "37"),
                 ("governed packages", "37"), ("readiness (blocked/pending/ready)",
                                               "%d/%d/0" % (readiness["blocked"], readiness["pending-approval"]))]
        col1, col2 = "measure", "value (lab dataset, 2026-12-08)"
    else:
        h = "Le dataset de laboratoire derrière ces modules — daté, sourcé"
        caveat = "dataset de laboratoire — runs enregistrés uniquement, 2026-12-08"
        rows = [("actifs évalués", "87"), ("impacts (confirmed/potential)", "18 (17/1)"),
                 ("chemins explicites", "173"), ("paires multi-sauts", "41"),
                 ("contraintes observées", "69"), ("lots proposés", "37"),
                 ("packages gouvernés", "37"), ("disponibilité (bloqués/attente/prêt)",
                                                "%d/%d/0" % (readiness["blocked"], readiness["pending-approval"]))]
        col1, col2 = "mesure", "valeur (dataset lab, 2026-12-08)"
    trs = "".join('<tr><td>%s</td><td><code>%s</code></td></tr>' % (esc(k), esc(v)) for k, v in rows)
    return ('<div class="table-wrap"><table class="table-data"><thead><tr><th>%s</th><th>%s</th></tr></thead>'
            '<tbody>%s</tbody></table></div><p class="mod-note">%s — assessment %s · migration %s · orchestration %s</p>'
            % (esc(col1), esc(col2), trs, esc(caveat), esc(a_digest[:12]),
               esc(m_digest[:12]), esc(o_digest[:12])))


def chain_css():
    """CSS du schéma de chaîne (injecté une fois par page via le build)."""
    return """
.chain{display:flex;gap:.5rem;flex-wrap:wrap;align-items:stretch;margin-top:.4rem}
.chain-node{flex:1 1 10rem;border:1px solid var(--hairline);border-radius:var(--r-sm);
  padding:.7rem .8rem;background:var(--surface-2);display:flex;flex-direction:column;gap:.5rem;min-width:0}
.chain-n{font-family:var(--mono);font-size:var(--fs-meta);letter-spacing:.08em;color:var(--acid)}
/* v116 : « 77Discovery » se lisaient collés (gap .2rem) — respiration. */
.chain-node b{font-size:var(--fs-body-s);color:var(--txt-d)}
.chain-node span:last-child{font-size:var(--fs-meta);line-height:1.45;color:var(--txt-d-3)}
[data-theme="light"] .chain-node{background:var(--surface-3);border-color:var(--hairline-l)}
.table-wrap{overflow-x:auto}
.table-data{width:100%;border-collapse:collapse;font-family:var(--mono);font-size:var(--fs-data)}
.table-data th{font-family:var(--mono);font-size:var(--fs-meta);letter-spacing:var(--tracking-meta);
  text-transform:uppercase;color:var(--txt-d-3);text-align:left;padding:.5rem .8rem;border-bottom:1px solid var(--hairline)}
.table-data td{padding:.45rem .8rem;border-bottom:1px solid var(--hairline);color:var(--txt-d-2);vertical-align:top}
.table-data td code{color:var(--txt-d)}
[data-theme="light"] .table-data th,[data-theme="light"] .table-data td{border-color:var(--hairline-l)}
"""
