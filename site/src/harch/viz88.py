# -*- coding: utf-8 -*-
"""viz88.py — chantier 88 (WALL 2) : les instruments visuels des familles.

Générateurs déterministes bilingues pour la reconstruction des familles
84/85 (AUDIT-88 §2). Même contrat que viz87 : SVG/HTML inline, zéro
requête, couleurs via classes CSS, provenance affichée par l'appelant,
et surtout : AUCUNE donnée inventée — les nœuds, contrôles, étapes et
dépendances viennent des modules de données réels (priorities, caps,
uses, related, group) ou des artefacts épinglés.

Les instruments :
1. attack_chain(loc, stages)      — la chaîne de menace sectorielle (5
                                    étapes cliquables, contrôles par étape)
2. mechanism_flow(loc, acts)      — le mécanisme d'une solution (3 actes)
3. dep_map(loc, center, left, right) — la carte de dépendances d'une
                                    capacité (frères de groupe + solutions)
4. service_canvas(loc, pre, phases, post) — l'interface d'un service
                                    (entrées → étapes → livrables)
5. chron_timeline(loc, events)   — la timeline verticale des chantiers
                                    (about — faits réels du dépôt)
"""


def _esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


# ---------------------------------------------------------------------------
# 1. attack_chain — la menace sectorielle comme instrument cliquable
# ---------------------------------------------------------------------------
def attack_chain(loc, stages):
    """stages = [(key, label, sub, body_html, controls)]
    body_html = description de la menace à cette étape (rédigée depuis
    les faits publics du secteur — jamais de client, jamais de cas
    inventé) ; controls = [(chip_label, note)] — les contrôles attendus
    issus des priorités réelles du secteur (données)."""
    n = len(stages)
    track = []
    panels = []
    for i, (key, label, sub, body, controls) in enumerate(stages):
        on = " is-on" if i == 0 else ""
        sel = "true" if i == 0 else "false"
        track.append(
            '<li role="tab" aria-selected="%s" tabindex="%d" '
            'class="f88-node%s" data-f88-step="%s">'
            '<span class="f88-node-num">%02d</span>'
            '<span class="f88-node-lbl">%s</span>'
            '<span class="f88-node-sub">%s</span>'
            '</li>' % (sel, 0 if i == 0 else -1, on, key,
                       i + 1, _esc(label), _esc(sub)))
        chips = "".join('<li>%s</li>' % c for c in controls) if controls else ""
        ctrl_html = ('<ul class="f88-chain-ctrls">%s</ul>' % chips
                     if chips else "")
        panels.append(
            '<div class="f88-panel%s" data-f88-panel="%s" role="tabpanel"%s>'
            '<p class="f88-panel-k">%s %02d / %02d</p>'
            '<h3 class="f88-panel-h">%s</h3>'
            '<div class="f88-panel-body">%s</div>'
            '<p class="f88-ctrl-k">%s</p>%s</div>' % (
                on, key, "" if i == 0 else " hidden",
                ("Step" if loc == "en" else "Étape"), i + 1, n,
                _esc(label), body,
                _esc("Expected controls at this stage" if loc == "en"
                     else "Contrôles attendus à cette étape"), ctrl_html))
    return ('<div class="f88-chain v26-r" data-f88-flow>'
            '<ol class="f88-chain-track" role="tablist" aria-label="%s">%s'
            '<li class="f88-chain-tail" aria-hidden="true"></li></ol>'
            '<div class="f88-chain-panels">%s</div>'
            '<div class="f88-flow-nav">'
            '<button type="button" class="f88-prev" data-f88-prev aria-label="%s">%s</button>'
            '<span class="f88-flow-pos" data-f88-pos>1 / %d</span>'
            '<button type="button" class="f88-next" data-f88-next aria-label="%s">%s</button>'
            '</div></div>') % (
        _esc("Threat chain: click a stage" if loc == "en"
             else "Chaîne de menace : cliquez une étape"),
        "".join(track), "".join(panels),
        _esc("Previous stage" if loc == "en" else "Étape précédente"),
        "←" if loc == "en" else "←",
        n,
        _esc("Next stage" if loc == "en" else "Étape suivante"),
        "→")


# ---------------------------------------------------------------------------
# 2. mechanism_flow — le mécanisme d'une solution en trois actes
# ---------------------------------------------------------------------------
def mechanism_flow(loc, acts):
    """acts = [(label, sub, body_html)] — 3 actes (situation / mécanisme /
    mise en œuvre). Le corps est rédigé par le module de données ; le
    générateur n'invente rien."""
    n = len(acts)
    track = []
    panels = []
    for i, (label, sub, body) in enumerate(acts):
        on = " is-on" if i == 0 else ""
        sel = "true" if i == 0 else "false"
        roman = ["I", "II", "III", "IV", "V"][i] if i < 5 else str(i + 1)
        track.append(
            '<li role="tab" aria-selected="%s" tabindex="%d" '
            'class="f88-node f88-node--act%s" data-f88-step="act%d">'
            '<span class="f88-node-num">%s</span>'
            '<span class="f88-node-lbl">%s</span>'
            '<span class="f88-node-sub">%s</span></li>'
            % (sel, 0 if i == 0 else -1, on, i, roman,
               _esc(label), _esc(sub)))
        panels.append(
            '<div class="f88-panel%s" data-f88-panel="act%d" role="tabpanel"%s>'
            '<h3 class="f88-panel-h">%s</h3>'
            '<div class="f88-panel-body">%s</div></div>'
            % (on, i, "" if i == 0 else " hidden",
               _esc(label), body))
    return ('<div class="f88-mech v26-r" data-f88-flow>'
            '<ol class="f88-chain-track f88-mech-track" role="tablist" '
            'aria-label="%s">%s</ol>'
            '<div class="f88-chain-panels">%s</div>'
            '<div class="f88-flow-nav">'
            '<button type="button" class="f88-prev" data-f88-prev aria-label="%s">←</button>'
            '<span class="f88-flow-pos" data-f88-pos>1 / %d</span>'
            '<button type="button" class="f88-next" data-f88-next aria-label="%s">→</button>'
            '</div></div>') % (
        _esc("Solution mechanism: three acts" if loc == "en"
             else "Mécanisme de la solution : trois actes"),
        "".join(track), "".join(panels),
        _esc("Previous act" if loc == "en" else "Acte précédent"),
        n,
        _esc("Next act" if loc == "en" else "Acte suivant"))


# ---------------------------------------------------------------------------
# 3. dep_map — la carte de dépendances d'une capacité (SVG réel)
# ---------------------------------------------------------------------------
def dep_map(loc, center, left, right, cta_left=None, cta_right=None):
    """centre = (label, sub) ; left = [(label, href)] les solutions qui
    mobilisent la capacité ; right = [(label, href)] les capacités
    sœurs du même domaine. Toutes les arêtes viennent des données
    réelles (solutions_using / PRODUCTS du même groupe) — zéro lien
    décoratif."""
    W = 860.0
    LH = len(left)
    RH = len(right)
    LMAX = max(LH, RH, 3)
    H = max(300.0, 66.0 * LMAX + 120)
    cy = H / 2.0
    out = ['<svg class="viz viz--depmap" viewBox="0 0 %d %d" role="img" '
           'aria-label="%s">' % (
               int(W), int(H),
               _esc("Dependency map: solutions, capability, sibling capabilities"
                    if loc == "en" else
                    "Carte de dépendances : solutions, capacité, capacités sœurs"))]
    # colonnes : left x=90, center x=430, right x=770
    def _col(items, x, cls, align):
        els = []
        n = len(items)
        top = cy - (n - 1) * 33.0
        for i, (label, href) in enumerate(items):
            y = top + i * 66.0
            els.append('<g class="viz-depmap-node %s">' % cls)
            els.append('<a href="%s">' % _esc(href))
            els.append('<rect x="%.1f" y="%.1f" width="172" height="44" rx="3"/>'
                       % (x - 86, y - 22))
            lab = label if len(label) <= 26 else label[:23] + "…"
            els.append('<text class="viz-depmap-lbl" x="%.1f" y="%.1f">%s</text>'
                       % (x, y - 3, _esc(lab)))
            els.append('</a></g>')
        return "".join(els), top, 66.0
    l_html, l_top, step = _col(left, 96, "viz-depmap-l", "l") if left else ("", cy, 66)
    r_html, r_top, _ = _col(right, 764, "viz-depmap-r", "r") if right else ("", cy, 66)
    # nœud central (toujours cliquable vers le haut du groupe)
    out.append('<g class="viz-depmap-center">')
    out.append('<rect x="328" y="%.1f" width="204" height="60" rx="4"/>' % (cy - 30))
    clab = center if len(center) <= 30 else center[:27] + "…"
    out.append('<text class="viz-depmap-clbl" x="430" y="%.1f">%s</text>'
               % (cy - 8, _esc(clab)))
    out.append('<text class="viz-depmap-csub" x="430" y="%.1f">%s</text>'
               % (cy + 12, _esc("this capability" if loc == "en" else "cette capacité")))
    out.append('</g>')
    # arêtes réelles : left→center, center→right
    for i, (label, href) in enumerate(left):
        y = l_top + i * step
        out.append('<path class="viz-link" d="M182 %.1f C 260 %.1f, 300 %.1f, 328 %.1f"'
                   ' marker-end="url(#chain-arrow)"/>' % (y, y, cy, cy))
    for i, (label, href) in enumerate(right):
        y = r_top + i * step
        out.append('<path class="viz-link" d="M532 %.1f C 600 %.1f, 640 %.1f, 678 %.1f"'
                   ' marker-end="url(#chain-arrow)"/>' % (cy, cy, y, y))
    out.append(dep_arrow_defs())
    out.append(l_html)
    out.append(r_html)
    out.append('</svg>')
    return "".join(out)


def dep_arrow_defs():
    return ('<defs><marker id="chain-arrow" viewBox="0 0 8 8" refX="7" refY="4" '
            'markerWidth="9" markerHeight="9" orient="auto">'
            '<path d="M0 0 L8 4 L0 8 z" class="viz-arrow"/></marker></defs>')


# ---------------------------------------------------------------------------
# 4. service_canvas — l'interface d'un engagement de service
# ---------------------------------------------------------------------------
def service_canvas(loc, pre, phases, post):
    """pre = [(label)] prérequis réels (rules.prerequisites) ;
    phases = [(key, label, sub)] étapes réelles du process ;
    post = [(label)] livrables réels (deliver titles). Le canvas montre
    l'engagement comme une interface : ce qui entre, ce qui se passe,
    ce qui sort."""
    if loc == "fr":
        k_in = "CE QUI ENTRE"
        k_run = "CE QUI SE PASSE"
        k_out = "CE QUI SORT"
        in_l = "Prérequis posés par écrit"
        run_l = "Le déroulé, étape par étape"
        out_l = "Livrables écrits"
    else:
        k_in = "WHAT GOES IN"
        k_run = "WHAT RUNS"
        k_out = "WHAT COMES OUT"
        in_l = "Prerequisites agreed in writing"
        run_l = "The run, step by step"
        out_l = "Written deliverables"
    pre_lis = "".join('<li>%s</li>' % p for p in pre) or "<li>—</li>"
    post_lis = "".join('<li>%s</li>' % p for p in post) or "<li>—</li>"
    ph_lis = "".join(
        '<li class="f88-node%s" data-f88-step="%s" role="tab" '
        'aria-selected="%s" tabindex="%d">'
        '<span class="f88-node-num">%02d</span>'
        '<span class="f88-node-lbl">%s</span></li>'
        % (" is-on" if i == 0 else "", key,
           "true" if i == 0 else "false", 0 if i == 0 else -1, i + 1,
           _esc(label))
        for i, (key, label, sub) in enumerate(phases))
    ph_panels = "".join(
        '<div class="f88-panel%s" data-f88-panel="%s" role="tabpanel"%s>'
        '<h3 class="f88-panel-h">%s</h3><p class="f88-panel-sub">%s</p></div>'
        % (" is-on" if i == 0 else "", key, "" if i == 0 else " hidden",
           _esc(label), _esc(sub))
        for i, (key, label, sub) in enumerate(phases))
    return ('<div class="f88-canvas v26-r">'
            '<div class="f88-canvas-col f88-canvas-in">'
            '<p class="f88-canvas-k">%s</p><p class="f88-canvas-t">%s</p>'
            '<ul class="f88-canvas-list">%s</ul></div>'
            '<div class="f88-canvas-col f88-canvas-run" data-f88-flow>'
            '<p class="f88-canvas-k">%s</p><p class="f88-canvas-t">%s</p>'
            '<ol class="f88-canvas-steps" role="tablist">%s</ol>'
            '<div class="f88-chain-panels">%s</div>'
            '<div class="f88-flow-nav">'
            '<button type="button" class="f88-prev" data-f88-prev aria-label="%s">←</button>'
            '<span class="f88-flow-pos" data-f88-pos>1 / %d</span>'
            '<button type="button" class="f88-next" data-f88-next aria-label="%s">→</button>'
            '</div></div>'
            '<div class="f88-canvas-col f88-canvas-out">'
            '<p class="f88-canvas-k">%s</p><p class="f88-canvas-t">%s</p>'
            '<ul class="f88-canvas-list">%s</ul></div>'
            '</div>') % (
        k_in, in_l, pre_lis,
        k_run, run_l, ph_lis, ph_panels,
        "Previous step" if loc == "en" else "Étape précédente", len(phases),
        "Next step" if loc == "en" else "Étape suivante",
        k_out, out_l, post_lis)


# ---------------------------------------------------------------------------
# 5. chron_timeline — la timeline verticale (about : les chantiers réels)
# ---------------------------------------------------------------------------
def chron_timeline(loc, events):
    """events = [(num, title, sub, note)] — faits du dépôt uniquement
    (numéros de chantier, livrables réels). Rendu : rail vertical
    numéroté, chaque étape s'allume au scroll (ScrollChron pattern)."""
    lis = "".join(
        '<li class="f88-chron-step v26-r">'
        '<span class="f88-chron-num">%s</span>'
        '<div class="f88-chron-body">'
        '<h3 class="f88-chron-h">%s</h3>'
        '<p class="f88-chron-sub">%s</p>'
        '<p class="f88-chron-note">%s</p></div></li>'
        % (_esc(n), _esc(t), _esc(s), _esc(note))
        for n, t, s, note in events)
    return ('<ol class="f88-chron" data-f88-chron>%s</ol>' % lis)
