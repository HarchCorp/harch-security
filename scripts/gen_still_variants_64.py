#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 64 — génération des variantes d'images stills.

Principe fondateur : réduire le poids TÉLÉCHARGÉ sans dégradation
visuelle. Deux usages réels mesurés :
  - vignettes hero (home) : affiché ~110×66 → variante 480×300 (marge
    x4 pour écrans denses et resize, décoratif)
  - cartes blog : affiché 448×793 PORTRAIT → variante 640×1134 portrait
    (crop cover centré fait à la génération, x1.4 d'écart de densité)
Formats : WebP q82 (photos sable/CNC = dégradés doux, sans texte intégré)
+ JPEG de repli même dimensions pour <picture>.
Les posters vidéo (1152×720 affichés 1440×900) restent INTACTS : ils
sont le premier écran (remplacent la vidéo avant lecture) — pas de
compression au-dessus de l'existant.
"""
import glob
import os

from PIL import Image

SRC = 'site/src/harch/assets/video'   # source de build (copiés vers dist)
OUT = SRC  # variantes à côté des originaux

# cibles par usage : (suffixe, (largeur, hauteur) portrait ou paysage)
THUMB = (480, 300)    # vignette hero, paysage
CARD = (640, 1134)    # carte blog, portrait (cover centré)


def cover(im, w, h):
    """Recadrer en cover (comme object-fit) vers w×h puis sauver."""
    sw, sh = im.size
    scale = max(w / sw, h / sh)
    nw, nh = round(sw * scale), round(sh * scale)
    im2 = im.resize((nw, nh), Image.LANCZOS)
    x = (nw - w) // 2
    y = (nh - h) // 2
    return im2.crop((x, y, x + w, y + h))


def main():
    total_before = 0
    total_after = 0
    for f in sorted(glob.glob(os.path.join(SRC, 'still-*.jpg'))):
        name = os.path.splitext(os.path.basename(f))[0]
        total_before += os.path.getsize(f)
        im = Image.open(f).convert('RGB')
        # vignette (paysage 480×300) — pour le hero home
        t = cover(im, *THUMB)
        t.save(os.path.join(OUT, name + '-thumb.jpg'), quality=80, optimize=True, progressive=True)
        t.save(os.path.join(OUT, name + '-thumb.webp'), quality=82, method=6)
        # carte (portrait 640×1134) — pour les cartes blog
        c = cover(im, *CARD)
        c.save(os.path.join(OUT, name + '-card.jpg'), quality=80, optimize=True, progressive=True)
        c.save(os.path.join(OUT, name + '-card.webp'), quality=82, method=6)
        s0 = os.path.getsize(f)
        s1 = os.path.getsize(os.path.join(OUT, name + '-card.webp'))
        total_after += s1
        print('%-24s %5.1f Ko → thumb %4.1f/%4.1f Ko (jpg/webp) carte %4.1f/%4.1f Ko' % (
            os.path.basename(f), s0 / 1024,
            os.path.getsize(os.path.join(OUT, name + '-thumb.jpg')) / 1024,
            os.path.getsize(os.path.join(OUT, name + '-thumb.webp')) / 1024,
            os.path.getsize(os.path.join(OUT, name + '-card.jpg')) / 1024,
            s1 / 1024))
    print('cartes blog : %.1f Ko → %.1f Ko (%.0f%% de moins)' % (
        total_before / 1024, total_after / 1024, (1 - total_after / total_before) * 100))


if __name__ == '__main__':
    main()
