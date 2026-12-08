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

    body = ('<div class="mod-cols"><div>%s</div><div>%s</div></div>%s'
            % (lst, fiche, blind))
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
        note = ("Migration intelligence layer — 173 explicit paths, 69 constraints, "
                "41 multi-hop pairs over the lab dataset (87 assets). Blast radius: %s "
                "impacted pairs. Foundations, nothing run."
                % prop.get("blast_radius", "?"))
        empty = "Select a source to draw its paths."
    else:
        kicker, title = "M2 — Marcheur de chemins de dépendance", "Suivre l'exposition par chemins explicites"
        sel_h = "Source exposée (%d sources)" % len(srcs)
        hint = "Choisissez une source puis un chemin — chaque saut porte son id de relation, son état et sa base."
        legend = ("Un chemin potential reste potential — jamais confirmé par accumulation "
                  "(mur du chantier 80). Les sauts inférés sont comptés, jamais promus.")
        note = ("Couche intelligence de migration — 173 chemins explicites, 69 contraintes, "
                "41 paires multi-sauts sur le dataset lab (87 actifs). Rayon d'explosion : %s "
                "paires impactées. Fondations, rien n'est exécuté."
                % prop.get("blast_radius", "?"))
        empty = "Sélectionnez une source pour tracer ses chemins."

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
    rail = ('<div class="mod-rail" data-m2-rail><p class="mod-note">%s</p></div>' % esc(empty))
    toggle = ('<label class="mod-toggle" style="display:inline-flex;align-items:center;gap:.5rem;'
              'font-family:var(--mono);font-size:var(--fs-meta);color:var(--txt-d-2);margin-top:.6rem">'
              '<input type="checkbox" data-m2-hide-inferred> %s</label>'
              % esc("hide inferred (never removed)" if loc == "en" else "masquer inférés (jamais supprimés)"))
    legend_p = '<p class="mod-note">%s</p>' % esc(legend)
    body = ('<div class="mod-cols"><div>%s%s%s</div><div>%s%s</div></div>'
            % (sel, svg_h, toggle, rail, legend_p))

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
# M3 — Governed Approval Flow (couche 81, P2 préversion statique)
# ---------------------------------------------------------------------------
def render_m3(loc):
    art, digest = load("orchestration__reference.json")
    if loc == "en":
        kicker, title = "M3 — Governed Approval Flow", "Approval is a human, governed decision"
        note = ("Orchestration layer — 37 governed packages, readiness recomputed from "
                "preconditions (15 blocked / 22 pending-approval / 0 ready). The founder "
                "case replayed below was executed for real in chantier 81.")
        steps = [
            ("01 · proposed → approved",
             "Package gp_108e3fd1ec passes from proposed to approved by a HUMAN decision — "
             "author Vitalcheffe, date, motive and scope reference recorded in the decision "
             "log. The engine settling its own proposal: REFUSED. A settlement without a "
             "motive: REFUSED. Approval is not execution — 4 versions in store.",
             "mod-step--human"),
            ("02 · the dependency then changes — drift",
             "ec-null was approved (ready, scope fingerprint 1802cdee…) — then a service is "
             "discovered using ec-null: a new confirmed relation, a new CBOM "
             "(cbom_a3e78fcd2e), a new assessment, a new migration. The re-evaluation "
             "DETECTS THE DRIFT (scope 2→13 assets, fingerprint 1802cdee → c561c41d): the "
             "initial approval is marked stale — it no longer suffices. Readiness falls "
             "back to blocked.",
             "mod-step--stale mod-step--blocked"),
            ("03 · re-approval = a new human passage",
             "Staleness is never repaired automatically: a new request, a new settlement by "
             "Vitalcheffe against the NEW fingerprint c561c41d…, a new decision log entry. "
             "Readiness recomputed: blocked until then.",
             "mod-step--approved"),
        ]
        wall = ("The engine never settles its own proposal. The author of every decision is "
                "human and displayed. No execution vocabulary appears.")
        labels = {"who": "decision log — author Vitalcheffe · scope fingerprint bounded",
                  "stale": "approved → stale", "blocked": "readiness → blocked"}
    else:
        kicker, title = "M3 — Flux d'approbation gouverné", "L'approbation est une décision humaine gouvernée"
        note = ("Couche orchestration — 37 packages gouvernés, disponibilité recomptée depuis "
                "les préconditions (15 bloqués / 22 en attente / 0 prêt). Le cas fondateur "
                "rejoué ci-dessous a été réellement exécuté au chantier 81.")
        steps = [
            ("01 · proposed → approved",
             "Le package gp_108e3fd1ec passe de proposed à approved par une décision "
             "HUMAINE — auteur Vitalcheffe, date, motif et référence de périmètre consignés "
             "au journal de décision. Le moteur qui règle sa propre proposition : REFUSÉ. Le "
             "règlement sans motif : REFUSÉ. Une approbation n'est pas une exécution — 4 "
             "versions en store.",
             "mod-step--human"),
            ("02 · la dépendance change ensuite — la dérive",
             "ec-null était approuvé (« ready », empreinte de périmètre 1802cdee…) — puis un "
             "service est découvert utilisant ec-null : nouvelle relation confirmée, nouveau "
             "CBOM (cbom_a3e78fcd2e), nouvel assessment, nouvelle migration. La réévaluation "
             "DÉTECTE LA DÉRIVE (périmètre 2→13 actifs, empreinte 1802cdee → c561c41d) : "
             "l'approbation initiale est marquée stale — elle ne suffit plus. La "
             "disponibilité retombe à bloqué.",
             "mod-step--stale mod-step--blocked"),
            ("03 · la ré-approbation = un passage humain neuf",
             "La péremption ne se répare jamais automatiquement : nouvelle demande, nouveau "
             "règlement par Vitalcheffe contre la NOUVELLE empreinte c561c41d…, nouvelle "
             "entrée au journal. Disponibilité recomptée : bloquée jusque-là.",
             "mod-step--approved"),
        ]
        wall = ("Le moteur ne règle jamais sa propre proposition. L'auteur de chaque décision "
                "est humain et affiché. Aucun vocabulaire d'exécution n'apparaît.")
        labels = {"who": "journal de décision — auteur Vitalcheffe · borné à l'empreinte de périmètre",
                  "stale": "approved → stale", "blocked": "disponibilité → bloquée"}

    lis = "".join(
        '<li class="mod-step %s"><span class="mod-step-k">%s</span>'
        '<div class="mod-step-b"><p>%s</p></div></li>'
        % (cls, esc(k), esc(d)) for k, d, cls in steps)
    flow = ('<ol class="mod-flow">%s</ol>' % lis)
    legend = ('<p class="mod-note">%s</p>' % esc(wall))
    body = flow + legend
    return module_frame(loc, "m3", kicker, title, body,
                        _src_meta(art, digest, loc), note)


# ---------------------------------------------------------------------------
# M4 — Migration Sequencer (couche 81, P2 préversion statique)
# ---------------------------------------------------------------------------
def render_m4(loc):
    art, digest = load("orchestration__reference.json")
    prog = art["program"]
    order = prog["schedule"]["order"]
    edges = prog["schedule"]["edges"]
    pkgs = {p["id"]: p for p in prog["packages"]}
    if loc == "en":
        kicker, title = "M4 — Migration Sequencer", "An order, never a calendar"
        legend = ("An order, never a calendar — no dates, no resources, no org constraints. "
                  "37 deterministic positions on 8 hard edges; 2 coordination groups "
                  "declared (5 members, never silently broken).")
        note = ("Orchestration layer — the sequence respects every hard dependency edge; "
                "hover state below is the static 84 preversion, the side sheet arrives "
                "with chantier 85.")
        blocked_l = "blocked"
        pend_l = "pending-approval"
        pos_l = "position"
    else:
        kicker, title = "M4 — Séquenceur de migration", "Un ordre, jamais un calendrier"
        legend = ("Un ordre, jamais un calendrier — pas de dates, pas de ressources, pas de "
                  "contraintes d'organisation. 37 positions déterministes sur 8 arêtes "
                  "dures ; 2 groupes de coordination déclarés (5 membres, jamais cassés "
                  "en silence).")
        note = ("Couche orchestration — la séquence respecte chaque arête de dépendance "
                "dure ; l'état ci-dessous est la préversion statique du 84, la fiche "
                "latérale arrive avec le chantier 85.")
        blocked_l = "bloqué"
        pend_l = "en attente"
        pos_l = "position"

    cards = []
    # order = liste de positions {position, gp_id, depends_on, cycle_group}
    for entry in order:
        gp = entry.get("gp_id", "")
        pos = entry.get("position", 0)
        p = pkgs.get(gp, {})
        r = p.get("readiness", "")
        cls = "ok" if r == "ready" else ("bl" if r == "blocked" else "")
        cards.append('<div class="mod-seq-card" data-m4-card="%s"><b>%02d</b>%s<span class="%s">%s</span></div>'
                     % (esc(gp), pos, esc(gp), cls, esc(blocked_l if r == "blocked" else pend_l)))
    rail = ('<div class="mod-rail-seq" tabindex="0" aria-label="sequence">%s</div>' % "".join(cards))
    edges_p = ('<p class="mod-note">%s: %s</p>'
               % (esc("hard edges" if loc == "en" else "arêtes dures"),
                  esc("; ".join("%s → %s" % (e.get("from_gp", ""), e.get("to_gp", ""))
                                for e in edges[:8]))))
    body = rail + edges_p + ('<p class="mod-note">%s</p>' % esc(legend))
    return module_frame(loc, "m4", kicker, title, body,
                        _src_meta(art, digest, loc), note)


# ---------------------------------------------------------------------------
# La chaîne 77→81 + tableau specs (v25-pages.json /platform)
# ---------------------------------------------------------------------------
def render_chain(loc):
    if loc == "en":
        t = "The stratified chain — chantiers 77 to 81"
        d = ("Each layer consumes the previous one's recorded output and adds its own "
             "guarantee. The modules below walk the real artifacts of that chain.")
        layers = [("77", "Discovery", "authorized runs, provenance on every observation"),
                  ("78", "Cryptographic Intelligence", "the CBOM, its states and its blind spots"),
                  ("79", "Assessment", "18 impacts scored against the 2030/2035 deadlines"),
                  ("80", "Migration Intelligence", "explicit paths, constraints, work packages"),
                  ("81", "Orchestration", "governed approval, deterministic sequencing")]
    else:
        t = "La chaîne stratifiée — chantiers 77 à 81"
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
  padding:.7rem .8rem;background:var(--surface-2);display:flex;flex-direction:column;gap:.2rem;min-width:0}
.chain-n{font-family:var(--mono);font-size:var(--fs-meta);letter-spacing:.08em;color:var(--acid)}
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
