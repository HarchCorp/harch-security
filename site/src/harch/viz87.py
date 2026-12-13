# -*- coding: utf-8 -*-
"""viz87.py — chantier 87 (WALL 2) : visualisation de données VRAIES.

Générateurs SVG déterministes et bilingues, nourris par les artefacts
épinglés (site/src/harch/data/*.json — sha256 vérifiés à chaque build par
le manifeste 85). Chaque figure porte sa provenance. Aucune valeur n'est
inventée ici : les compteurs viennent des données.

Principes (DESIGN-SYSTEM-87 §2.3, MEDIA-STRATEGY §1) :
- SVG inline (zéro requête), viewBox responsive, textes currentColor,
- bilingue par paramètre loc (labels passés par l'appelant quand le
  contenu éditorial compte ; les libellés de données restent techniques),
- couleurs via classes CSS (thèmes dark/light automatiques),
- provenance affichée SOUS la figure par l'appelant (pattern v26-figure).
"""
import json
import os

_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def load(name):
    with open(os.path.join(_DATA, name + ".json"), encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------------------
def _esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


# ---------------------------------------------------------------------------
# 1. Distribution d'exposition (assessment réel : 87 actifs / 6 classes)
# ---------------------------------------------------------------------------
def exposure_distribution(loc):
    """Barres horizontales des classes d'exposition du dataset lab épinglé.
    Chaque barre est CLIQUABLE (le générateur M1 accepte le même filtre) :
    l'attribut data-viz-filter est consommé par main.js (DistBars)."""
    a = load("assessment__reference")
    entries = a["exposure"]["entries"]
    counts = {}
    order = []
    for e in entries:
        k = e["exposure_class"]
        if k not in counts:
            counts[k] = 0
            order.append(k)
        counts[k] += 1
    total = len(entries)
    L = {
        "quantum-exposed": ("Quantum-exposed", "Exposé au quantique", "viz-qe"),
        "not-assessable": ("Not assessable", "Non évaluable", "viz-na"),
        "quantum-safe": ("Quantum-safe", "Quantum-safe", "viz-qs"),
        "legacy-deprecated": ("Legacy / deprecated", "Legacy / déprécié", "viz-lg"),
        "quantum-resistant-present": ("Quantum-resistant present", "Résistance quantique présente", "viz-qr"),
        "unclassified": ("Unclassified", "Non classé", "viz-un"),
    }
    # tri : exposés d'abord (gravité), puis par effectif
    sev = {"quantum-exposed": 0, "legacy-deprecated": 1, "unclassified": 2,
           "not-assessable": 3, "quantum-resistant-present": 4, "quantum-safe": 5}
    order.sort(key=lambda k: (sev.get(k, 9), -counts[k]))
    W = 760.0                     # 87 fix VLM : marge droite pour les compteurs
    ROW_H = 34
    H = 30 + len(order) * ROW_H + 8
    out = ['<svg class="viz viz--exposure" viewBox="0 0 %d %d" width="%d" height="%d" role="img" '
           'aria-label="%s" preserveAspectRatio="xMidYMid meet">' % (
               int(W), int(H), int(W), int(H), _esc("Exposure distribution of the %d recorded assets" % total
                                   if loc == "en" else
                                   "Distribution d'exposition des %d actifs enregistrés" % total))]
    maxn = max(counts.values())
    # v116 : bar_max resserré (430→300) — le compteur de la PLUS GRANDE barre
    # (x=222+430=652) tombait AU-DELÀ de la cellule ~655px et restait
    # invisible sans scroll horizontal (allégation VLM récurrente
    # « Quantum-exposed sans valeur »). Tous les compteurs ≤ 577px.
    bar_max = W - 460.0   # 87 fix VLM : compteur toujours dans le cadre
    y = 30
    m_rows = []   # 110 — repli mobile lisible (même information)
    for k in order:
        n = counts[k]
        # Chantier 110 : la table L porte les libellés FR depuis le 87 mais
        # le code ne lisait que l'élément EN — la home FR affichait
        # « Quantum-exposed », « Not assessable »... Les libellés changent,
        # pas la donnée (compteurs, data-viz-filter=clé enregistrée inchangé).
        l_en, l_fr, cls = L.get(k, (k, k, "viz-un"))
        label = l_en if loc == "en" else l_fr
        m_rows.append('<li><div class="viz-m-r"><span class="viz-m-l">%s</span>'
                      '<span class="viz-m-n">%d · %.0f%%</span></div>'
                      '<span class="viz-m-b"><i class="%s" style="width:%.0f%%"></i></span></li>'
                      % (_esc(label), n, 100.0 * n / total, cls, 100.0 * n / total))
        bw = max(6.0, bar_max * n / maxn)
        pct = 100.0 * n / total
        out.append(
            '<g class="viz-row viz-hit" data-viz-filter="%s">' % _esc(k))
        # 108 — role="button"/tabindex retirés : aucune page ne couple ces
        # rangées à une cible interactive (DistBars) ; des boutons inertes
        # focalisables au clavier et annoncés comme boutons étaient un mensonge d'accessibilité.
        out.append('<rect x="0" y="%d" width="%d" height="%d" fill="transparent"/>' % (y, W - 10, ROW_H - 6))
        out.append('<text class="viz-lbl" x="0" y="%d">%s</text>' % (y + 17, _esc(label)))
        out.append('<rect class="viz-bar %s" x="218" y="%d" width="%.1f" height="14" rx="1"/>'
                   % (cls, y + 4, bw))
        out.append('<text class="viz-num" x="%.1f" y="%d">%d · %.0f%%</text>'
                   % (222 + bw, y + 17, n, pct))
        out.append('</g>')
        y += ROW_H
    out.append('</svg>')
    # 110 — à 390 px le viewBox 760 rend le texte à ~2,7 px effectifs
    # (mesure) : le SVG est masqué sous 640 px (CSS #figures) et la même
    # information vit dans cette liste — le procédé du récit chaîne (92).
    out.append('<ul class="viz-m">' + "".join(m_rows) + '</ul>')
    return "".join(out), counts, total


# ---------------------------------------------------------------------------
# 2. La chaîne cryptographique (réutilisable : mini + récit complet)
# ---------------------------------------------------------------------------
_STEPS = [
    # 4e élément = description EN (la FR vit dans _FR_DESC, plus bas).
    # Chantier 110 : le récit home EN recevait la description FR — corrige
    # l'inversion loc (« desc if loc == 'en' » lisait le texte français).
    ("discovery", "Discovery", "Découverte", "Scans, inventories, adapters — the factual base."),
    ("cbom", "CBOM", "CBOM", "The registry of cryptographic assets and their relations."),
    ("assessment", "Assessment", "Évaluation", "Exposure, risk, priorities — the evaluated facts."),
    ("migration", "Migration", "Migration", "Paths, constraints, work packages — the execution order."),
    ("orchestration", "Orchestration", "Orchestration", "Governed approvals, tracking, verifications."),
]


def chain_diagram(loc, mode="full"):
    """Le squelette à 5 étapes. mode='mini' (produits/hero internes) ou
    'full' (récit home — chaque étape est un groupe interactif qui
    s'allume au scroll ; les connecteurs se dessinent).

    chantier 92 (boucle VLM, mesures terrain) :
    - AVANT : flèches h16 depuis le bord de boîte — 12 des 16 unités
      passaient SOUS la boîte suivante (rect rempli) : connecteurs
      invisibles, et « Orchestration » (97 un.) touchait les bords d'une
      boîte de 102 un.
    - géométrie : boîte 108, pas 124 (gap 16), flèche M(x+110) h10,
      entièrement visible, 4 un. de respiration avant la boîte suivante.
    - mobile (≤640px) : le strip SVG tombe à ~7px effectifs de texte à
      390px (307px rendus / viewBox 560) — illisible (VLM : « texte des 5
      items illisible ~9px »). La même information devient une liste
      index verticale « 01 Découverte → » (famille index du site),
      pilotée par CSS ; desktop inchangé."""
    ids = ["discovery", "cbom", "assessment", "migration", "orchestration"]
    if mode == "mini":
        W, H = 616.0, 86.0
        labels = [_STEPS[i][1 if loc == "en" else 2] for i in range(5)]
        out = ['<div class="chain-wrap">']
        out.append('<svg class="viz viz--chain viz--chain-mini" viewBox="0 0 %d %d" '
               'role="img" aria-label="%s">' % (int(W), int(H),
               _esc("The cryptographic chain: discovery to orchestration" if loc == "en"
                    else "La chaîne cryptographique : découverte à orchestration")))
        x = 6.0
        for i, sid in enumerate(ids):
            out.append('<g class="v26-chain-step">')
            out.append('<rect x="%.1f" y="8" width="%.1f" height="60" rx="3"/>' % (x, 108.0))
            out.append('<text class="viz-clbl" x="%.1f" y="42">%s</text>' % (x + 54, _esc(labels[i])))
            out.append('<text class="viz-cnum" x="%.1f" y="26">%d</text>' % (x + 10, i + 1))
            out.append('</g>')
            if i < 4:
                out.append('<path class="viz-link" d="M%.1f 38 h%.1f" marker-end="url(#chain-arrow)"/>' % (x + 110, 10))
            x += 124.0
        out.append('<defs><marker id="chain-arrow" viewBox="0 0 8 8" refX="7" refY="4" '
                   'markerWidth="9" markerHeight="9" orient="auto">'
                   '<path d="M0 0 L8 4 L0 8 z" class="viz-arrow"/></marker></defs>')
        out.append('</svg>')
        # variante mobile : index vertical lisible (l'information est identique)
        out.append('<ul class="chain-m">')
        for i in range(5):
            out.append('<li><span class="chain-m-n">%02d</span>'
                       '<span class="chain-m-t">%s</span>'
                       '<span class="chain-m-a" aria-hidden="true">→</span></li>'
                       % (i + 1, _esc(labels[i])))
        out.append('</ul>')
        out.append('</div>')
        return "".join(out)
    # mode full : récit vertical home (5 cartes + connecteur qui se dessine)
    steps = []
    for i, (sid, en, fr, desc) in enumerate(_STEPS):
        title = en if loc == "en" else fr
        steps.append((sid, title, desc if loc == "en" else _FR_DESC[i]))
    return steps  # le récit home compose les cards ; ce mode rend les données


_FR_DESC = [
    "Scans, inventaires, adapters — la base factuelle.",
    "Le registre des actifs cryptographiques et de leurs relations.",
    "Exposition, risque, priorités — les faits évalués.",
    "Chemins, contraintes, work packages — l'ordre d'exécution.",
    "Approbations gouvernées, suivi, vérifications.",
]


# ---------------------------------------------------------------------------
# 3. Empreinte visuelle (sha256 réel → motif déterministe)
# ---------------------------------------------------------------------------
def fingerprint_visual(fp, label, n=16, height=10):
    """Pastille : les 64 hex du sha256 deviennent n barres verticales
    (hauteur = valeur de l'octet, regroupés 2 par 2) — une signature
    VISUELLE de l'empreinte, impossible à contrefaire visuellement.
    fp = hex string (64 chars)."""
    fp = (fp or "").replace(" ", "").lower()
    if len(fp) < 2 * n:
        fp = (fp * (2 * n))[:2 * n]
    W = 14.0 * n + 6
    out = ['<svg class="viz viz--fp" viewBox="0 0 %d %d" aria-hidden="true" '
           'preserveAspectRatio="none">' % (int(W), height)]
    for i in range(n):
        byte = int(fp[2 * i:2 * i + 2], 16)
        h = max(1.5, height * byte / 255.0)
        out.append('<rect class="viz-fp-bar" x="%.1f" y="%.1f" width="9" height="%.1f" rx="1"/>'
                   % (6 + i * 14.0, height - h, h))
    out.append('</svg>')
    title = 'title="%s"' % _esc(label) if label else ""
    return '<span class="v26-fp" %s>%s<code class="v26-fp-hex">%s</code></span>' % (
        title, "".join(out), _esc((fp[:8] + "…" + fp[-6:]) if len(fp) >= 20 else fp))


# ---------------------------------------------------------------------------
# 4. Readiness des packages (orchestration réel : 37 packages)
# ---------------------------------------------------------------------------
def readiness_bars(loc):
    o = load("orchestration__reference")
    pk = o["program"]["packages"]
    counts = {}
    for p in pk:
        r = p.get("readiness") or p.get("availability") or "unknown"
        counts[r] = counts.get(r, 0) + 1
    total = len(pk)
    blocked = counts.get("blocked", 0)
    pending = counts.get("pending-approval", 0)
    W, H = 520.0, 96.0
    # barres empilées horizontales : blocked | pending (2 segments réels)
    out = ['<svg class="viz viz--readiness" viewBox="0 0 %d %d" width="%d" height="%d" role="img" '
           'aria-label="%s">' % (int(W), int(H), int(W), int(H),
           _esc("Migration packages readiness: %d blocked, %d pending approval" % (blocked, pending)
                if loc == "en" else
                "Disponibilité des packages : %d bloqués, %d en attente d'approbation" % (blocked, pending)))]
    inner = W - 24
    x = 12.0
    if blocked:
        out.append('<rect class="viz-bar viz-bl" x="%.1f" y="34" width="%.1f" height="18" rx="1"/>'
                   % (x, inner * blocked / total))
        out.append('<text class="viz-num" x="%.1f" y="30">%d blocked</text>'
                   % (x + 4, blocked) if loc == "en" else
                   '<text class="viz-num" x="%.1f" y="30">%d bloqués</text>' % (x + 4, blocked))
    x2 = x + inner * blocked / total
    if pending:
        out.append('<rect class="viz-bar viz-pd" x="%.1f" y="34" width="%.1f" height="18" rx="1"/>' % (x2, inner * pending / total))
        # v116 : le libellé « pending » vivait SOUS la barre (y=70), détaché —
        # aligné au-dessus comme « blocked » (y=30), lecture d'un seul tenant.
        out.append('<text class="viz-num" x="%.1f" y="30">%d pending</text>'
                   % (x2 + 4, pending) if loc == "en" else
                   '<text class="viz-num" x="%.1f" y="30">%d en attente</text>' % (x2 + 4, pending))
    out.append('<text class="viz-lbl" x="12" y="16">%s</text>' % _esc(
        "%d work packages · an order, never a calendar" % total if loc == "en"
        else "%d packages · un ordre, jamais un calendrier" % total))
    out.append('</svg>')
    # 110 — repli mobile lisible (viewBox 520 → ~4 px effectifs à 390 px) :
    # mêmes trois mesures que le SVG, masqué sous 640 px (CSS #figures).
    if loc == "en":
        m = [("blocked", "%d" % blocked), ("pending approval", "%d" % pending),
             ("work packages", "%d · an order, never a calendar" % total)]
    else:
        m = [("bloqués", "%d" % blocked), ("en attente d'approbation", "%d" % pending),
             ("packages", "%d · un ordre, jamais un calendrier" % total)]
    out.append('<ul class="viz-m">'
               + "".join('<li><span class="viz-m-l">%s</span>'
                          '<span class="viz-m-n">%s</span></li>' % (_esc(l), _esc(v))
                          for l, v in m)
               + '</ul>')
    return "".join(out), blocked, pending, total


# ---------------------------------------------------------------------------
# 5. Timeline des normes (jalons publics sourcés — site_data_pqc)
# ---------------------------------------------------------------------------
def standards_timeline(loc, events):
    """events = [(year, month, title, org[, href])] — rendu en rail horizontal
    scrollable (points + cartes), source visible sous chaque carte. href
    optionnel : le titre reste un texte (les sources liées vivent dans la
    section sources de la page)."""
    n = len(events)
    # 87 fix VLM : marge latérale pour les libellés deux-lignes (aucun rognage)
    W = max(760.0, n * 168.0 + 180.0)
    H = 150.0
    out = ['<svg class="viz viz--timeline" viewBox="0 0 %d %d" width="%d" height="%d" role="img" '
           'aria-label="%s">' % (int(W), int(H), int(W), int(H),
           _esc("Post-quantum standards timeline" if loc == "en"
                else "Chronologie des normes post-quantiques"))]
    out.append('<line class="viz-tl-axis" x1="8" y1="70" x2="%.0f" y2="70"/>' % (W - 8))
    for i, ev in enumerate(events):
        year, month, title, org = ev[0], ev[1], ev[2], ev[3]
        href = ev[4] if len(ev) > 4 else None
        x = 90 + i * ((W - 180) / max(1, n - 1))
        # 87 fix VLM : libellés sur DEUX lignes, coupe AUX MOTS (jamais
        # au milieu d'un mot) ; sans espace, au trait d'union ; sinon au milieu
        if len(title) > 22:
            spaces = [i for i, ch in enumerate(title) if ch == " "]
            if spaces:
                cut = min(spaces, key=lambda i: abs(i - len(title) // 2))
            elif "-" in title[:-1]:
                cut = title.rfind("-") + 1
            else:
                cut = len(title) // 2
            t1, t2 = title[:cut].strip(), title[cut:].strip()
        else:
            t1, t2 = title, ""
        out.append('<g class="viz-tl-event">')
        if href:
            out.append('<a href="%s">' % _esc(href))
        out.append('<circle class="viz-tl-dot" cx="%.1f" cy="70" r="5"/>' % x)
        out.append('<text class="viz-cnum" x="%.1f" y="52">%s</text>' % (x - 4, _esc(year)))
        out.append('<text class="viz-lbl" x="%.1f" y="96">%s</text>' % (x - 10, _esc(t1)))
        if t2:
            out.append('<text class="viz-lbl" x="%.1f" y="110">%s</text>' % (x - 10, _esc(t2)))
        out.append('<text class="viz-num" x="%.1f" y="%d">%s</text>' % (x - 10, 126 if t2 else 112, _esc(org[:24])))
        if href:
            out.append('</a>')
        out.append('</g>')
    out.append('</svg>')
    return "".join(out)


# ---------------------------------------------------------------------------
# 6. L'arbre de dépendances (mini — path sample du migration réel)
# ---------------------------------------------------------------------------
def _dep_label(hop_id):
    """asset:lab://certs/api_ecdsa_p256.key → api_ecdsa_p256.key — lisible."""
    s = str(hop_id).replace("algo:", "").replace("asset:lab://", "")
    return s.split("/")[-1] if "/" in s else s


def dependency_mini(loc, max_nodes=7):
    """Échantillon VRAI du premier chemin multi-saut du migration__reference :
    rendu en arbre horizontal compact (la version interactive complète
    vit dans M2). Preuve visuelle du multi-hop, sourcée.

    v115 (audit VLM) : hops = dicts {from,to} (pas des chaînes — str()
    produisait le repr du dict, tronqué en « api_ecdsa_p256.k » géant car
    viewBox 112 sur toute la largeur). On reconstruit la séquence réelle
    de nœuds, on choisit le premier chemin RÉELLEMENT multi-saut, et le
    svg porte width/height intrinsèques : taille de texte constante,
    zoom impossible, repli scroll horizontal sur mobile."""
    m = load("migration__reference")
    paths = m.get("paths", [])

    def _nodes(p):
        hs = p.get("hops") or p.get("nodes") or []
        seq = []
        for h in hs:
            if isinstance(h, dict):
                f, t = h.get("from"), h.get("to")
                if f and (not seq or seq[-1] != _dep_label(f)):
                    seq.append(_dep_label(f))
                if t:
                    seq.append(_dep_label(t))
            elif h:
                seq.append(_dep_label(h))
        # dédoublonne les répétitions immédiates (a→b, b→c : b une fois)
        out = []
        for x in seq:
            if not out or out[-1] != x:
                out.append(x)
        return out

    # le premier chemin VRAIMENT multi-saut dont la séquence est LINÉAIRE
    # (nœuds tous distincts — un arbre aplati revisite sa source et se lit
    # « pub.pem … pub.pem », allégation VLM « libellés répétés ») ;
    # repli : premier multi-saut, sinon paths[0].
    nodes = []
    for p in paths:
        ns = _nodes(p)
        if len(ns) >= 3 and len(set(ns)) == len(ns):
            nodes = ns
            break
    if not nodes:
        for p in paths:
            ns = _nodes(p)
            if len(ns) >= 3:
                nodes = ns
                break
    if not nodes and paths:
        nodes = _nodes(paths[0])
    nodes = nodes[:max_nodes]
    n = len(nodes)
    if not n:
        return "", 0, len(paths)
    # v115 : boîtes élargies pour le label 10px + troncature AVÉUÉE (…)
    # — la boîte 72 coupait « api_ecdsa_p256.key » en plein mot.
    BW, STEP = 140.0, 152.0
    W = STEP * n + 12.0
    H = 120.0
    out = ['<svg class="viz viz--dep" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">'
           % (int(W), int(H), int(W), int(H), _esc("A recorded %d-hop dependency path" % (n - 1) if loc == "en"
                                   else "Un chemin de dépendance enregistré à %d sauts" % (n - 1)))]
    for i, h in enumerate(nodes):
        x = 6.0 + i * STEP
        short = h[:20] + "…" if len(h) > 20 else h
        out.append('<g class="viz-dep-node">')
        out.append('<rect x="%.1f" y="44" width="%.1f" height="30" rx="2"/>' % (x, BW))
        out.append('<text class="viz-clbl" x="%.1f" y="63">%s</text>' % (x + BW / 2, _esc(short)))
        if i < n - 1:
            out.append('<path class="viz-link" d="M%.1f 59 h%.1f" marker-end="url(#chain-arrow)"/>' % (x + BW + 2, STEP - BW - 6))
        out.append('</g>')
    out.append('</svg>')
    return "".join(out), n - 1, len(paths)


def dep_arrow_defs():
    return ('<defs><marker id="chain-arrow" viewBox="0 0 8 8" refX="7" refY="4" '
            'markerWidth="9" markerHeight="9" orient="auto">'
            '<path d="M0 0 L8 4 L0 8 z" class="viz-arrow"/></marker></defs>')


# ---------------------------------------------------------------------------
# 7. Compteur de faits (bande de faits vérifiables — home)
# ---------------------------------------------------------------------------
def facts_band_data():
    """Les faits VRAIS comptés depuis les artefacts épinglés — la bande de
    faits de la home n'a le droit d'afficher AUCUN chiffre non dérivé."""
    a = load("assessment__reference")
    c = load("cbom__reference")
    m = load("migration__reference")
    o = load("orchestration__reference")
    assets = len(a["exposure"]["entries"])
    return {
        "assets": assets,
        "impacts": len(a.get("dependencies", {}).get("impacts", [])),
        "paths": len(m.get("paths", [])),
        "constraints": len(m.get("constraints", [])),
        "packages": len(o.get("program", {}).get("packages", [])),
        "relations": len(c.get("relations", [])),
    }
