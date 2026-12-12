# -*- coding: utf-8 -*-
"""Chantier 107 — « The Second Palantir Pass » : les 10 nouvelles captures de
référent fournies par le fondateur (upload/IMG_0041.png → IMG_0050.png —
palantir.com, 2026-12, spec research/palantir/analysis/second-intake/
PATTERN-SPEC.md) transcrites en modèles pour harchsecurity.tech. Copie
structurelle de la FORME ; contenu strictement Harch — données réelles du
dépôt (GROUPS/PRODUCTS, viz87.facts_band_data, adapters des artefacts
épinglés), aucune fabrication.

Patterns copiés et leur emplacement :
  IMG_0041 — H1 hero sentence-case graisse 400 (registre typographique du
           référent) + tuiles carrées loupe/menu collées (directive 6,
           markup dans template._header ; le H1 vit dans build_site::
           render_home, rotateur conservé sur le mot central).
  IMG_0042 — étiquettes-filtres sentence-case gris pâle + SEE rectangulaire
           outline (directive 8, CSS 107) sur le carrousel existant.
  IMG_0043 — flèches ‹ › rectangulaires translucides + slide plein cadre à
           carte-titre ancrée haut-gauche + frange d'aperçu (directive 1 :
           signal_carousel ci-dessous + bloc JS 107.A).
  IMG_0044 — illustration isométrique 3D de la chaîne réelle + révélation
           du titre ligne par ligne au scroll (directives 2 et 3 :
           iso_scene ci-dessous, rv-ln dans template.vision_section, JS
           107.B). La pyramide du référent devient les 5 couches Harch —
           discovery → CBOM → assessment → migration → orchestration
           (viz87._STEPS), compteurs réels de viz87.facts_band_data().
  IMG_0045 — flèches carrées + edge-peek + slides inactives estompées
           (directive 1, même carrousel) ; rayon 5–8 px sur la
           carte-titre (directive 12, override 107 uniquement).
  IMG_0046 — titre multi-lignes en fondu ligne par ligne (sig-ln sur la
           slide plein cadre, directive 1.5).
  IMG_0047 — vision statement à l'échelle héros plein viewport
           (directive 7, CSS 107 sur .vision-sec) + emphase pâle conservée.
  IMG_0048 — « Our software » : index monumental /0.1 /0.2 … des VRAIES
           familles produits (GROUPS de content/site_data_products1.py,
           même numérotation que le hub /products) : software_index
           ci-dessous, inséré après les cartes du registre.
  IMG_0049 — split 50/50 photo + carte blanche, bande page grise
           (directive 9, CSS 107 sur .c93-more existant).
  IMG_0050 — pilules sociales « stadium » empilées dans le footer
           (directive 5, markup template._footer + CSS 107) et header
           « verre flottant » (directive 4, CSS 107 sur .hdr).
Aucune de ces fonctions n'invente de chiffre : tout vient des artefacts
épinglés (viz87.facts_band_data) ou des données du dépôt (GROUPS, PRODUCTS,
_STEPS de viz87, adapters de cbom__reference.json).
"""
import template as T
from template import esc, u
import viz87 as VZ
import palantir93 as P93


# ---------------------------------------------------------------------------
# Directives 1/8/12 (captures 0042/0043/0045/0046) — « The signal » pass 107 :
# le carrousel du 93 gagne les mécaniques du référent : flèches ‹ ›
# rectangulaires translucides (radius 0), PREMIÈRE slide plein cadre
# (flex 0 0 100 %) à carte-titre ancrée haut-gauche (eyebrow gris pâle,
# titre sentence-case graisse 400, ↗ à la taille du texte), titre découpé
# en lignes .sig-ln qui fondent à l'arrivée, frange d'aperçu en fin de piste,
# slides inactives estompées (JS). Les étiquettes-filtres et le filtrage du
# 93 (data-sig) restent intacts — mêmes données réelles (signal_data).
# ---------------------------------------------------------------------------
def signal_carousel(loc):
    d = P93.signal_data(loc)
    k, s, tags, see, slides = d["k"], d["s"], d["tags"], d["see"], d["slides"]
    chips = "".join(
        '<button type="button" class="sig-tag%s" data-sig-tag="%s" '
        'aria-pressed="%s">%s</button>'
        % (" is-on" if t == "all" else "", t, "true" if t == "all" else "false", esc(l))
        for t, l in tags)

    def _slide(i, c, k2, t2, d2, href):
        # CHANTIER 113 (Wave A) — une image UNIQUE et pertinente par slide.
        # Défaut 112 corrigé : les trois slides portaient trois stills
        # quasi identiques de la même séquence fibre (dHash d=1–6) — le
        # visiteur voyait un carrousel en boucle sur lui-même. Désormais :
        # slide plein cadre = couverture WIDE dédiée de l'article NIST
        # (découpe 1920×768 de l'original 3630×3345 — QC VLM PASS), carte
        # RSA = sa propre couverture (déjà publiée), carte « register » =
        # archive B&W 1961 d'une salle machine (Warren K. Leffler, PD).
        if i == 0:
            media = ('<img src="/assets/img/blog-nist-8547-wide.jpg" '
                     'srcset="/assets/img/blog-nist-8547-wide-960.jpg 960w" '
                     'sizes="(min-width:760px) 71vw, 100vw" width="1920" height="768" '
                     'alt="%s" loading="lazy" decoding="async">') % (
                esc("Macro photograph of a quantum processor chip, gold wiring on black"
                    if loc == "en" else
                    "Macro d'une puce de processeur quantique, câblage doré sur noir"))
        elif i == 1:
            media = ('<img src="/assets/img/blog-rsa-hides.webp" '
                     'width="864" height="1152" alt="%s" '
                     'loading="lazy" decoding="async">') % (
                esc("Macro of a motherboard and electronic components" if loc == "en"
                    else "Macro d'une carte mère et de composants électroniques"))
        else:
            media = T.still_picture(
                "signal-register", "card", lazy=True, loc=loc,
                alt=("1960s computer room, operator at a teletype, tape servers in background"
                     if loc == "en" else
                     "Salle informatique des années 1960, opérateur au teletype, serveurs à bandes"))
        # capture 0046 : le titre de la slide plein cadre est découpé en
        # lignes sémantiques (.sig-ln) qui fondent ligne par ligne à l'arrivée.
        lines = _split_title(t2, loc) if i == 0 else [t2]
        t_html = "".join('<span class="sig-ln">%s</span>' % esc(x) for x in lines)
        bleed = " sig-slide--bleed" if i == 0 else ""
        return ('<a class="sig-slide%s" data-sig-cat="%s" href="%s">'
                '<div class="sig-slide-media">%s</div>'
                '<div class="sig-slide-card"><span class="sig-slide-k">%s</span>'
                '<h3 class="sig-slide-t">%s<span class="sig-slide-a" aria-hidden="true">↗</span></h3>'
                '<span class="sig-slide-d">%s</span></div></a>'
                % (bleed, c, esc(u(loc, href)), media, esc(k2), t_html, esc(d2)))

    track = "".join(
        _slide(i, c, k2, t2, d2, href)
        for i, (c, k2, t2, d2, href) in enumerate(slides))
    if loc == "fr":
        prev_a = "Slide précédente"; next_a = "Slide suivante"
    else:
        prev_a = "Previous slide"; next_a = "Next slide"
    nav = ('<div class="sig-nav">'
           '<button class="sig-arrow" data-sig-prev type="button" aria-label="%s">'
           '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" '
           'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><path d="M14.5 5 7.5 12l7 7"/></svg></button>'
           '<button class="sig-arrow" data-sig-next type="button" aria-label="%s">'
           '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" '
           'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><path d="M9.5 5l7 7-7 7"/></svg></button>'
           '</div>') % (esc(prev_a), esc(next_a))
    return ('<section class="v26-band v26-r c93-signal c107-signal" data-sig>'
            '<div class="container">'
            '<div class="section-head pqc-head"><div><h2>%s</h2>'
            '<p class="lede">%s</p></div></div>'
            '<div class="sig-tags">%s<a class="sig-see" href="%s">%s<span aria-hidden="true"> ↗</span></a></div>'
            '<div class="sig-wrap"><div class="sig-track">%s</div>%s</div>'
            '</div></section>') % (
        esc(k), esc(s), chips, esc(u(loc, "/proof")), esc(see), track, nav)


def _split_title(title, loc):
    """Capture 0046 : le titre de la slide plein cadre se découpe en lignes
    sémantiques pour le fondu ligne par ligne. Découpe aux 2/3 de la
    première coupure naturelle (deux segments du titre réel, aucun mot
    inventé)."""
    if loc == "fr":
        cuts = {"Ce que les échéances 2030 et 2035 disent vraiment":
                ["Ce que les échéances 2030", "et 2035 disent vraiment"]}
    else:
        cuts = {"What the 2030 and 2035 deadlines actually say":
                ["What the 2030 and 2035", "deadlines actually say"]}
    return cuts.get(title, [title])


# ---------------------------------------------------------------------------
# Directive 3 (capture 0044) — scène isométrique de la chaîne RÉELLE.
# La pyramide à 3 niveaux du référent (« Multimodal Data Plane ») devient
# les 5 couches Harch en perspective isométrique : discovery → CBOM →
# assessment → migration → orchestration (viz87._STEPS), chaque étage
# portant SON fait compté (viz87.facts_band_data — 87 actifs, 173 chemins,
# 37 packages… zéro chiffre non dérivé). Champ de cubes en quinconce,
# pilules-connecteurs stadium à icônes monolines portant les VRAIS
# connecteurs du registre (adapter-source-code, engine-scan v0.2.3 — lus
# dans cbom__reference.json), anneaux d'accent --acid pulsés sur les
# nœuds actifs, grille iso en --hairline, faces en --ink-*, labels en
# --mono. Repli mobile : la même information en liste index verticale
# (précédent chantier 92 — à ≤639.98 px le SVG est masqué).
# ---------------------------------------------------------------------------
def iso_scene(loc):
    fb = VZ.facts_band_data()
    steps = VZ._STEPS
    if loc == "fr":
        facts = ["scans · adapters · inventaires",
                 "%d actifs · %d relations" % (fb["assets"], fb["relations"]),
                 "%d impacts · %d chemins" % (fb["impacts"], fb["paths"]),
                 "%d contraintes · %d packages" % (fb["constraints"], fb["packages"]),
                 "gouvernance · dérive · ré-approbation"]
        aria = ("La chaîne cryptographique en isométrique : découverte, CBOM, "
                "évaluation, migration, orchestration")
        live = "scan tls · live"
    else:
        facts = ["scans · adapters · inventories",
                 "%d assets · %d relations" % (fb["assets"], fb["relations"]),
                 "%d impacts · %d paths" % (fb["impacts"], fb["paths"]),
                 "%d constraints · %d packages" % (fb["constraints"], fb["packages"]),
                 "governance · drift · re-approval"]
        aria = ("The cryptographic chain in isometric view: discovery, CBOM, "
                "assessment, migration, orchestration")
        live = "tls scan · live"

    # — projection isométrique 2:1 : ex=(24,12), ey=(-24,12) —
    OX, OY = 250.0, 236.0
    UX, UY = 24.0, 12.0

    def pt(gx, gy, z):
        return (OX + (gx - gy) * UX, OY + (gx + gy) * UY - z)

    def poly(points):
        return " ".join("%.1f,%.1f" % p for p in points)

    def box(gx0, gy0, gx1, gy1, z0, z1, cls_t, cls_l, cls_r):
        """Boîte isométrique : face supérieure + 2 faces latérales visibles."""
        a = pt(gx0, gy0, z1); b = pt(gx1, gy0, z1)
        c = pt(gx1, gy1, z1); dd = pt(gx0, gy1, z1)
        e = pt(gx1, gy0, z0); f = pt(gx1, gy1, z0); g = pt(gx0, gy1, z0)
        return ('<polygon class="%s" points="%s"/>'
                '<polygon class="%s" points="%s"/>'
                '<polygon class="%s" points="%s"/>' % (
            cls_t, poly([a, b, c, dd]),
            cls_r, poly([b, c, f, e]),
            cls_l, poly([dd, c, f, g])))

    out = []
    out.append('<div class="chain-wrap"><div class="c107-iso-wrap">')
    out.append('<svg class="viz c107-iso" viewBox="0 0 660 500" role="img" '
               'aria-label="%s" preserveAspectRatio="xMidYMid meet">' % esc(aria))
    # grille iso du sol — filets discrets (capture 0044)
    out.append('<g class="c107-iso-grid">')
    for i in range(11):
        out.append('<path d="M%.1f %.1f L%.1f %.1f"/>' % (
            pt(i, 0, 0) + pt(i, 10, 0)))
        out.append('<path d="M%.1f %.1f L%.1f %.1f"/>' % (
            pt(0, i, 0) + pt(10, i, 0)))
    out.append('</g>')
    # champ de cubes en quinconce — arrière (partiellement masqué par la
    # pyramide, comme le référent) puis devant après la pyramide
    _CUBE = 0.85
    for (cgx, cgy) in [(2, .6), (4, .6), (6, .6), (8, .6), (3, 1.5), (5, 1.5), (7, 1.5)]:
        out.append(box(cgx - _CUBE / 2, cgy - _CUBE / 2, cgx + _CUBE / 2,
                       cgy + _CUBE / 2, 0, 9, "c107-iso-ct", "c107-iso-cl", "c107-iso-cr"))
    # pyramide : 5 étages = les 5 couches réelles (bas → haut) ; pas
    # vertical 26 px — mesure QA 107 : à 20 px, les blocs-labels droits se
    # chevauchaient de 3 px (mesuré lblMinGapY=-3), à 26 px l'écart est 6 px.
    CX = CY = 5.0
    tiers = []
    for i in range(5):
        s = [3.3, 2.75, 2.2, 1.7, 1.2][i]
        z0 = 14 + i * 26
        tiers.append((CX - s, CY - s, CX + s, CY + s, z0, z0 + 16))
    for (x0, y0, x1, y1, z0, z1) in tiers:
        out.append(box(x0, y0, x1, y1, z0, z1, "c107-iso-t", "c107-iso-l", "c107-iso-r"))
    # cubes avant (les coins du champ, devant la pyramide)
    for (cgx, cgy) in [(.7, 3), (.7, 5), (.7, 7), (9.3, 3), (9.3, 5), (9.3, 7),
                       (2, 9.3), (4, 9.3), (6, 9.3), (8, 9.3)]:
        out.append(box(cgx - _CUBE / 2, cgy - _CUBE / 2, cgx + _CUBE / 2,
                       cgy + _CUBE / 2, 0, 9, "c107-iso-ct", "c107-iso-cl", "c107-iso-cr"))
    # connecteurs réels — pilules stadium à icône monoline (capture 0044) :
    # adapter-source-code et engine-scan v0.2.3 lus dans cbom__reference
    # .json (sources), chemins comptés (migration__reference), M5 live.
    def pill(x, y, icon, label, w):
        return ('<g class="c107-pill" transform="translate(%.1f %.1f)">'
                '<rect width="%.0f" height="26" rx="13"/>'
                '<g class="c107-pill-ico">%s</g>'
                '<text x="26" y="16.5">%s</text></g>' % (x, y, w, icon, esc(label)))

    _cyl = ('<svg viewBox="0 0 16 16" x="6" y="5" width="15" height="16" '
            'fill="none" stroke="currentColor" stroke-width="1.3">'
            '<ellipse cx="8" cy="3.6" rx="5" ry="2.4"/>'
            '<path d="M3 3.6v8.8c0 1.3 2.2 2.4 5 2.4s5-1.1 5-2.4V3.6"/></svg>')
    _gear = ('<svg viewBox="0 0 16 16" x="6" y="5" width="16" height="16" '
             'fill="none" stroke="currentColor" stroke-width="1.3">'
             '<circle cx="8" cy="8" r="2.6"/><path d="M8 1.6v2.2M8 12.2v2.2M1.6 8h2.2'
             'M12.2 8h2.2M3.5 3.5l1.6 1.6M10.9 10.9l1.6 1.6M12.5 3.5l-1.6 1.6'
             'M5.1 10.9l-1.6 1.6"/></svg>')
    _wav = ('<svg viewBox="0 0 16 16" x="6" y="5" width="16" height="16" '
            'fill="none" stroke="currentColor" stroke-width="1.3">'
            '<path d="M1.5 8h2l1.6-4.5 3 9 1.8-4.5h3.6"/></svg>')
    _gra = ('<svg viewBox="0 0 16 16" x="6" y="5" width="16" height="16" '
            'fill="none" stroke="currentColor" stroke-width="1.3">'
            '<circle cx="3.4" cy="12" r="1.7"/><circle cx="12.2" cy="4.2" r="1.7"/>'
            '<path d="M4.6 10.8l6.4-5.4"/></svg>')
    out.append(pill(96, 396, _cyl, "adapter-source-code", 150))
    out.append(pill(300, 448, _gear, "engine-scan · v0.2.3", 150))
    out.append(pill(470, 396, _gra, "paths · %d" % fb["paths"], 118))
    out.append(pill(196, 330, _wav, live, 128))
    # anneaux d'accent --acid pulsés (capture 0044 — nœuds actifs) :
    # paire circulaire au sommet (orchestration) + paire elliptique
    # autour de la pilule live (M5 — le rayon englobe la pilule entière,
    # mesure QA 107 : un cercle r30 coupait la pilule en son milieu).
    top = pt(CX, CY, tiers[-1][5])
    out.append('<circle class="c107-ring" cx="%.1f" cy="%.1f" r="26"/>' % top)
    out.append('<circle class="c107-ring c107-ring--b" cx="%.1f" cy="%.1f" r="36"/>' % top)
    out.append('<ellipse class="c107-ring" cx="260" cy="343" rx="80" ry="34"/>')
    out.append('<ellipse class="c107-ring c107-ring--b" cx="260" cy="343" rx="92" ry="44"/>')
    # labels des 5 couches — --mono, alignés à droite de chaque étage
    for i, (x0, y0, x1, y1, z0, z1) in enumerate(tiers):
        sid, en, fr, desc = steps[i]
        name = fr if loc == "fr" else en
        edge = pt(x1, y0, (z0 + z1) / 2.0)
        ly = edge[1]
        out.append('<path class="c107-leader" d="M%.1f %.1f H428"/>' % (edge[0] + 4, ly))
        out.append('<text class="c107-lbl" x="434" y="%.1f">%02d · %s</text>'
                   % (ly - 1, i + 1, esc(name.lower())))
        out.append('<text class="c107-lbl c107-lbl--s" x="434" y="%.1f">%s</text>'
                   % (ly + 12.5, esc(facts[i])))
    out.append('</svg></div>')
    # repli mobile (précédent 92) : la même chaîne en index vertical lisible
    labels = [steps[i][2 if loc == "fr" else 1] for i in range(5)]
    out.append('<ul class="chain-m">')
    for i in range(5):
        out.append('<li><span class="chain-m-n">%02d</span>'
                   '<span class="chain-m-t">%s</span>'
                   '<span class="chain-m-a" aria-hidden="true">%s</span></li>'
                   % (i + 1, esc(labels[i]), esc(facts[i])))
    out.append('</ul></div>')
    return "".join(out)


# ---------------------------------------------------------------------------
# Directive 11 (capture 0048) — « Our software » : l'index monumental /0.1
# /0.2 … des VRAIES familles produits. Numérotation strictement identique
# au hub /products (list(GROUPS) ordre dict, index+1) ; chaque rangée
# pointe vers SA page réelle. L'index gris pâle s'assombrit au survol et
# à l'arrivée (IO) ; hairline pleine largeur entre rangées ; nom géant en
# display graisse 400 ; la ligne de tagline compte les capacités RÉELLES
# (PRODUCTS filtré par domaine — même chiffre que le hub).
# ---------------------------------------------------------------------------
def software_index(loc):
    groups = list(T.GROUPS)
    if loc == "fr":
        k = "Nos logiciels"
        unit = "capacités — spécifiées, en ingénierie."
    else:
        k = "Our software"
        unit = "capabilities — specified, in engineering."
    rows = []
    for i, gslug in enumerate(groups):
        name = T.GROUPS[gslug][1 if loc == "fr" else 0]
        n = len([p for p in T.PRODUCTS if p.get("group") == gslug])
        rows.append(
            '<a class="c107-sw-row" href="%s">'
            '<span class="c107-sw-i" aria-hidden="true">/0.%d</span>'
            '<span class="c107-sw-n">%s</span>'
            '<span class="c107-sw-t">%d %s</span>'
            '</a>' % (esc(u(loc, "/products/" + gslug)), i + 1, esc(name), n, unit))
    return ('<section class="c107-sw" aria-label="%s"><div class="container">'
            '<p class="eyebrow">%s</p>%s</div></section>'
            % (esc(k), esc(k), "".join(rows)))
