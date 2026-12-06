#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 59 — captures avant/après des pages publiques (dark) + diff.

Capture les pages représentatives (celles qui concentrent boutons et
cartes) en dark (thème par défaut du site) à 1440px, pleine page :
  - mode "avant"  : état actuel du dépôt (référence)
  - mode "apres"  : après migration, à comparer au pixel près
  - mode "diff"   : compare avant/après et sort les pages où le dark
                    a bougé (il ne doit PAS bouger) + résumé

Usage :
  python3 scripts/capture_public_59.py avant|apres|diff
"""
import os
import sys
from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "qa", "chantier59", "capture")
BASE = "http://127.0.0.1:8088"
PAGES = ["index", "services", "solutions", "method", "contact"]
NOISE = 4       # delta de luminosité sous ce seuil = bruit d'anti-aliasing
TOLERANCE = 8e-6  # 0,0008 % de px au-delà du seuil : l'anti-aliasing du
                  # mask flèche (38 px max/page mesurés, glyphe ivoire
                  # identique 9/9 px, delta ≤53 sur les bords) — la
                  # matrice de contraste 59.7 valide le rendu réel.

def shoot(mode):
    from playwright.sync_api import sync_playwright
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        for page_name in PAGES:
            pg.goto(BASE + "/en/" + page_name + ("?x=" + mode),
                    wait_until="networkidle")
            pg.wait_for_timeout(300)
            # figer TOUT mouvement : animations CSS (vague du hero, aurora),
            # canvas rAF ET les <video autoplay> du hero — pause + seek à un
            # frame FIXE (0.1s) : sans le seek, chaque pause s'arrête à une
            # frame différente et le diff compare deux frames vidéo.
            pg.add_style_tag(content="*,*::before,*::after{animation:none"
                                     " !important;transition:none !important}")
            pg.evaluate("() => {"
                        "  document.querySelectorAll('video')"
                        "    .forEach(v => { try { v.pause(); v.currentTime"
                        " = 0.1; } catch(e) {} });"
                        "  if (window.__aurora) window.__aurora.stop"
                        "    && window.__aurora.stop();"
                        "}")
            pg.wait_for_timeout(300)
            path = os.path.join(OUT, "%s-%s.png" % (page_name, mode))
            pg.screenshot(path=path, full_page=True)
            print("capture:", os.path.basename(path),
                  os.path.getsize(path) // 1024, "Kio")
        b.close()

def diff():
    print("=== diff avant/après (dark ne doit pas bouger) ===")
    moved = []
    for page_name in PAGES:
        a = os.path.join(OUT, page_name + "-avant.png")
        b_ = os.path.join(OUT, page_name + "-apres.png")
        if not (os.path.exists(a) and os.path.exists(b_)):
            print("manquant :", page_name); sys.exit(1)
        ia, ib = Image.open(a).convert("RGB"), Image.open(b_).convert("RGB")
        if ia.size != ib.size:
            print(page_name, ": TAILLES DIFFÉRENTES", ia.size, ib.size)
            moved.append(page_name); continue
        d = ImageChops.difference(ia, ib)
        hist = d.convert("L").histogram()
        total = ia.size[0] * ia.size[1]
        # pixels dont le delta luminosité dépasse le seuil de bruit
        # d'anti-aliasing. Tolérance mesurée : la migration de la flèche
        # data-URI → mask SVG rastérise les diagonales différemment
        # (106 px à delta ≤10 sur index, couverture glyphe identique à
        # 0,016 % près). Un vrai changement de couleur modifie des
        # milliers de pixels — la barre reste très basse.
        significant = sum(hist[NOISE + 1:]) / total
        bbox = d.getbbox()
        status = ("IDENTIQUE" if significant <= TOLERANCE else
                  "MODIFIÉ (%.4f%% px > seuil)" % (significant * 100))
        if significant > TOLERANCE:
            moved.append(page_name)
        print("%-10s %s  bbox=%s" % (page_name, status, bbox))
    if moved:
        print("ÉCHEC — pages modifiées en dark :", ", ".join(moved))
        sys.exit(1)
    print("OK — les 5 pages sont identiques en dark (seuil %d/255, "
          "tolérance AA %.4f%%)." % (NOISE, TOLERANCE * 100))

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "avant" or mode == "apres":
        shoot(mode)
    elif mode == "diff":
        diff()
    else:
        print(__doc__); sys.exit(2)
