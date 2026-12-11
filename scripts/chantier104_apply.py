#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 104 — « No, copy all of this. Go go go. »

Décision de direction du fondateur (10 déc. 2026) : les 9 captures du
référent Palantir ne sont plus des suggestions — elles sont LA cible.
Le restart chantier 100 les avait écartées (papier pur, zéro média) ;
le chantier 104 les applique toutes.

Étapes :
  A. hero home plein écran vidéo (capture 1) — ambient_video vivante,
     hero--cin (vidéo fond absolu, titre clair, scrim), scroll cue +
     pause ; le terminal v26 et la preuve passent SOUS le hero cin dans
     .hero-rest (le hero redevient un écran, comme la capture 1).
  B. chips rail produit + SEE ALL (capture 2) — sig-tags déjà copés en
     93, raffiné : chips à noms de produits, état inversé sombre.
  C. hub produits : rangées bandées pleine largeur (captures 4/5/6) —
     texte gauche / nom géant droite, alternance de tons, filigrane.
  D. capture 7 — c93-more déjà conforme (photo + carte blanche) : rien.
  E. méga-menu sombre (capture 9) — connectors elbow, OFFRINGS.
"""

import io, os

ROOT = "/home/z/my-project"
TPL = os.path.join(ROOT, "site/src/harch/template.py")

def patch(path, old, new, label):
    s = io.open(path, encoding="utf-8").read()
    if new in s and old not in s:
        print("  [skip] %s — déjà appliqué" % label)
        return
    if old not in s:
        raise SystemExit("ÉCHEC : bloc introuvable pour %s" % label)
    io.open(path, "w", encoding="utf-8").write(s.replace(old, new, 1))
    print("  [ok] %s" % label)

print("A — hero plein écran (capture 1)")

# A.1 — ambient_video revit
patch(TPL, '''def ambient_video(scene="sahara", sources=None, cls=""):
    """CHANTIER 100 (restart) : les vidéos d'ambiance sont RETIRÉES — le
    système papier n'a aucun média de fond. La fonction reste (API stable
    des générateurs) mais rend une couche vide : heroes = papier pur."""
    return ""
''', '''def ambient_video(scene="sahara", sources=None, cls=""):
    """CHANTIER 104 (capture 1 — « No, copy all of this. Go go go. ») :
    la vidéo d'ambiance REVIENT après le restart papier. Plein viewport,
    autoplay muted loop playsinline, poster immédiat ; reduced-motion :
    figée sur son poster (CSS, pas d'autoplay JS non plus) ; no-js : le
    poster reste visible. Le <video> est aria-hidden : décoration pure,
    le contenu équivalent vit dans le hero-copy."""
    poster = "/assets/video/poster-%s.jpg" % scene
    mp4 = "/assets/video/ambient-%s.mp4" % scene
    return ('<video class="ambient-video %s" data-ambient muted loop playsinline '
            'preload="metadata" poster="%s" aria-hidden="true">'
            '<source src="%s" type="video/mp4">'
            '</video>') % (cls, poster, mp4)
''', "A.1 ambient_video vivante")

# A.2 — hero_home : structure cin
patch(TPL, '''    sc = scene or "real-sandstorm"
    out = ['<section class="hero hero-home"><div class="hero-media">%s</div>' % ambient_video(sc)]
    out.append('<div class="container"><div class="hero-copy">')
''', '''    sc = scene or "real-sandstorm"
    # CHANTIER 104 : hero PLEIN ÉCRAN (capture 1) — vidéo en fond absolu,
    # scrim de lisibilité, contenu CLAIR centré, scroll cue bas-centre,
    # pause bas-droite. Le rotor (chantier 93) et le lexique mesuré du H1
    # ne changent pas — seul l'habit change.
    out = ['<section class="hero hero-home hero--cin">'
           '<div class="hero-media">%s</div>'
           '<div class="hero-scrim" aria-hidden="true"></div>' % ambient_video(sc)]
    out.append('<div class="container hero-cin-in"><div class="hero-copy hero-copy--cin">')
''', "A.2 hero--cin structure")

# A.3 — fermeture : le terminal/proof/CTA passent dans .hero-rest
patch(TPL, '''    out.append('</div>')
    # chantier 70 : panneau terminal à droite (grid hero-home-grid)
''', '''    out.append('</div>')  # /hero-copy--cin
    # CHANTIER 104 : la preuve vivante (terminal v26) descend SOUS l'écran
    # plein — capture 1 : le hero est un écran ; le terminal vit dans
    # l'écran suivant, dans .hero-rest.
    out.append('</div>')  # /hero-cin-in
    out.append('<a class="hero-scroll" data-hero-scroll href="#facts"><span class="hero-scroll-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 5v14M6 13l6 6 6-6"/></svg></span></a>')
    out.append('<button class="hero-pause" type="button" data-amb-pause aria-pressed="false" aria-label="%s"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg></button>'
               % ("Pause the background video" if loc == "en" else "Mettre en pause la vidéo de fond"))
    out.append('</section>')
    out.append('<section class="hero-rest"><div class="container hero-rest-in">')
    out.append('<div class="hero-copy hero-copy--rest">')
''', "A.3 scroll cue + pause + hero-rest")

# A.4 — fermer .hero-rest après le terminal/widget
patch(TPL, '''    if art:
        out.append('<div class="hero-art">%s%s</div>' % (art, widget))
    out.append('</div>')
    # v23 : CTA/proof/panneau latéral masqués en CSS desktop (référence SCR-004) ;
    # le widget blog docké sous le terminal reste le seul élément latéral.
    out.append('</section>')
    return "".join(out)
''', '''    if art:
        out.append('<div class="hero-art">%s%s</div>' % (art, widget))
    out.append('</div>')  # /hero-art
    out.append('</div>')  # /hero-copy--rest
    out.append('</div></section>')  # /hero-rest-in /hero-rest
    return "".join(out)
''', "A.4 fermeture hero-rest")

# A.5 — les CTA/proof restent DANS l'écran cin (ils sont la conversion) :
# le bloc hero-cta + hero-proof précèdent la fermeture de hero-copy--cin.
# (structure déjà correcte : proof et CTA émis avant A.3) — vérif :
s = io.open(TPL, encoding="utf-8").read()
i1 = s.find("hero-copy--cin")
i2 = s.find("hero-copy--rest")
i3 = s.find("hero-cta")
assert i1 < i3 < i2, "A.5 : CTA doit rester dans l'écran cin (ordre)"
print("  [ok] A.5 ordre CTA dans l'écran vérifié")

print("A terminé — template.py")
print("Suite : 104_css.py (règles), 104_hub.py (bandes géantes), 104_menu.py (méga-menu sombre)")
