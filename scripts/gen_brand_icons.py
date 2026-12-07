#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 57 — générateur du système d'icônes de la marque « Lattice-Dots H ».

Produit, depuis la géométrie approuvée (neuf points, 7 brillants = H) :
  1. favicon-16.png / favicon-32.png — fallbacks PNG du favicon SVG.
  2. apple-touch-icon-180.png — carrelage complet, 180 px.
  3. icon-192.png / icon-512.png — icônes PWA (maskable : zone sûre 80 %).
  4. apple-touch-icon-180-white.png — variante carrelage clair (fond chaud).
  5. mark-dark.svg / mark-light.svg — symbole seul, vectoriel, sans fond.
  6. lockup-dark.svg / lockup-light.svg — symbole + wordmark Figtree
     extrait en chemins SVG (autonome, aucune dépendance de police).

La géométrie vient de logo_svg() (template.py) : viewBox 32, positions
7/16/25, points H r=2.8, points pâles r=1.7 opacité .3. À 16 px, les deux
points pâles deviennent invisibles (anti-aliasing) : la variante 16 px
affiche le H seul, légèrement agrandi — c'est la règle « petite taille »
documentée §12 du doc d'identité.
"""
import os

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "site", "src", "harch", "assets")
FIGTREE = "/tmp/figtree/Figtree.ttf"   # variable, axe poids 300-900

INK = (12, 12, 12, 255)          # #0c0c0c — carrelage sombre
IVORY = (243, 241, 236, 255)     # #f3f1ec — points sur sombre
PAPER = (246, 244, 239, 255)     # #f6f4ef — carrelage clair
INKDOT = (26, 24, 21, 255)       # #1a1815 — points sur clair (contraste AA)

# positions des 9 points (viewBox 32) — même géométrie que logo_svg()
POS = [(x, y) for y in (7, 16, 25) for x in (7, 16, 25)]
H_DOTS = {(7, 7), (7, 16), (7, 25), (16, 16), (25, 7), (25, 16), (25, 25)}
R_H, R_DIM = 2.8, 1.7


def draw_tile(size, bg, fg, tile_radius_ratio=5 / 32, small_mode=False,
              dot_scale=1.0, pad=0.0):
    """Rend un carrelage complet à `size` px. small_mode=True : points H
    agrandis, points pâles omis (lisibilité < 24 px)."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    s = size / 32.0
    # fond arrondi
    d.rounded_rectangle([0, 0, size - 1, size - 1],
                        radius=tile_radius_ratio * size, fill=bg)
    # grille
    off = pad * size  # décalage pour la zone sûre maskable
    for (x, y) in POS:
        if (x, y) in H_DOTS:
            r = R_H * s * (1.18 if small_mode else 1.0) * dot_scale
            fill = fg
        else:
            if small_mode:
                continue
            r = R_DIM * s * dot_scale
            fill = fg[:3] + (int(fg[3] * 0.3),) if len(fg) > 3 else fg
        cx, cy = off + x * s, off + y * s
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    return img


def svg_symbol(fg="#f3f1ec", dim_opacity=0.3):
    """Symbole seul — neuf points, sans fond. fg="" → sans attribut fill
    (currentColor). Sur fond clair, passer l'encre (#141311)."""
    dim = []
    bright = []
    for (x, y) in POS:
        (bright if (x, y) in H_DOTS else dim).append((x, y))
    dim_s = "".join('<circle cx="%d" cy="%d" r="1.7"/>' % p for p in dim)
    bri_s = "".join('<circle cx="%d" cy="%d" r="2.8"/>' % p for p in bright)
    fill_attr = '' if fg == "" else ' fill="%s"' % fg
    return (
        '<g%s fill-opacity=".3">%s</g>'
        '<g%s>%s</g>' % (fill_attr, dim_s, fill_attr, bri_s))


def wordmark_paths(text, weight=600, target_cap=None):
    """Extrait les chemins SVG du wordmark Figtree à `weight`.
    Renvoie (liste de <path>, largeur em, cap-height em)."""
    font = TTFont(FIGTREE)
    # instance du poids (copie en mémoire, le fichier source reste intact)
    instantiateVariableFont(font, {"wght": weight})
    glyset = font.getGlyphSet()
    cmap = font.getBestCmap()
    upem = font["head"].unitsPerEm
    paths = []
    x = 0.0
    cap = font["OS/2"].sCapHeight
    for ch in text:
        gname = cmap.get(ord(ch))
        if gname is None:
            continue
        glyph = glyset[gname]
        pen = SVGPathPen(glyset)
        glyph.draw(pen)
        d = pen.getCommands()
        if d:
            paths.append('<path transform="translate(%f,0)" d="%s"/>'
                         % (x, d))
        x += glyph.width
    return paths, x, cap


def build_wordmark():
    """Wordmark complet : 'Harch' 600 + 'Security' 400, même baseline.
    Renvoie (paths Harch, paths Security, largeur Harch, largeur Security,
    cap-height) — largeurs en unités de police."""
    p1, w1, cap = wordmark_paths("Harch", 600)
    p2, w2, _ = wordmark_paths("Security", 400)
    return p1, p2, w1, w2, cap


def make_lockup(light=False):
    """Lockup horizontal : symbole 32u + espace + wordmark Figtree en
    chemins (autonome, aucune dépendance de police). Cap du texte ≈ 12.4u
    sur les 32u du symbole — la proportion optique de la navbar, sans le
    conteneur HTML."""
    p1, p2, w1, w2, cap = build_wordmark()
    cap_target = 12.4
    # coordonnées glyphe : y vers le HAUT (TrueType) ; SVG : y vers le bas.
    # → scale Y négatif + baseline : le cap doit s'étendre de y_base-cap à y_base.
    scale = cap_target / cap
    ink = "#1a1815" if light else "#f3f1ec"   # symbole ET texte : encre sur clair
    gap = 11.0                     # symbole → texte
    space = 3.2                    # Harch → Security (même baseline)
    x_text = 32 + gap
    total_w = x_text + (w1 + space + w2) * scale + 1
    y_base = 16 + cap_target / 2.0  # cap centré sur l'axe optique du symbole
    wm = (
        '<g transform="translate(%.2f,%.2f) scale(%.6f,%.6f)">'
        '<g fill="%s">%s</g>'
        '<g transform="translate(%.2f,0)" fill="%s" fill-opacity=".82">%s</g>'
        '</g>') % (x_text, y_base, scale, -scale,
                   ink, "".join(p1),
                   w1 + space, ink, "".join(p2))
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.1f 32" '
           'fill="none">%s%s</svg>'
           % (total_w, svg_symbol(fg=ink), wm))
    return svg, total_w


def main():
    os.makedirs(ASSETS, exist_ok=True)
    out = lambda n: os.path.join(ASSETS, n)

    # --- 1. PNG tiles -------------------------------------------------
    tiles = [
        # (nom, taille, fond, points, small_mode, dot_scale, pad)
        ("favicon-16.png",          16, INK,   IVORY,  True,  1.0, 0.0),
        ("favicon-32.png",          32, INK,   IVORY,  False, 1.0, 0.0),
        ("apple-touch-icon-180.png", 180, INK, IVORY,  False, 1.0, 0.0),
        ("apple-touch-icon-180-white.png", 180, PAPER, INKDOT, False, 1.0, 0.0),
        # maskable : zone sûre 80 % → dot_scale .8 + padding 10 % par côté
        ("icon-192.png",            192, INK,  IVORY,  False, 0.8, 0.0),
        ("icon-512.png",            512, INK,  IVORY,  False, 0.8, 0.0),
    ]
    for name, size, bg, fg, small, ds, pad in tiles:
        img = draw_tile(size, bg, fg, small_mode=small, dot_scale=ds, pad=pad)
        # maskable : le pad est appliqué via draw_tile(off) — reconstruire
        # proprement : draw_tile centre sur (pad..pad+1) — ici pad=0 partout
        # sauf maskables où on décale la grille entière de 10 % :
        if name.startswith("icon-"):
            img = draw_tile_maskable(size, bg, fg)
        img.save(out(name), "PNG", optimize=True)
        print("wrote", name, os.path.getsize(out(name)), "bytes")

    # --- 2. SVG symbol variants ---------------------------------------
    for name, fg in (("mark-dark.svg", "#f3f1ec"),
                     ("mark-light.svg", "#141311"),
                     ("mark-mono.svg", "")):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" '
               'fill="none">%s</svg>' % svg_symbol(fg))
        with open(out(name), "w") as f:
            f.write(svg)
        print("wrote", name)

    # --- 3. lockups -----------------------------------------------------
    for name, light in (("lockup-dark.svg", False), ("lockup-light.svg", True)):
        svg, w = make_lockup(light)
        with open(out(name), "w") as f:
            f.write(svg)
        print("wrote", name, "viewBox width %.1f" % w)


def draw_tile_maskable(size, bg, fg):
    """Icône maskable : grille entière dans la zone sûre circulaire 80 %.
    La grille 32u est mise à l'échelle .8 et centrée."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, size - 1, size - 1],
                        radius=5 / 32 * size, fill=bg)
    s = size / 32.0 * 0.8
    off = size * 0.1
    for (x, y) in POS:
        if (x, y) in H_DOTS:
            r = R_H * s
            fill = fg
        else:
            r = R_DIM * s
            fill = fg[:3] + (int(fg[3] * 0.3),)
        cx, cy = off + x * s, off + y * s
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    return img


if __name__ == "__main__":
    main()
