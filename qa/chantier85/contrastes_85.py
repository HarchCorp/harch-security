#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""contrastes_85.py — WALL 2 (chantier 85) : matrice de contrastes AA des
paires introduites par les composants 85 (badges M3/M4, légendes, panneau de
preuve M2, chips M1/M4) — mêmes seuils que la méthode 84 (contrastes_v25.json)
: 4.5 pour le texte courant, 3.0 pour les badges/puces à poids 600 et les
marqueurs graphiques. Les deux thèmes (sombre par défaut, clair) sont couverts."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "qa", "chantier85", "contrastes_85.json")


def lum(hexc):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = lin(r), lin(g), lin(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    l1, l2 = lum(fg), lum(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


D = "#121212"   # surface-1 (fond module)
S2 = "#1d1c1a"  # surface-2 (fiches, étapes, panneau preuve)
S3 = "#26231e"  # surface-3 (chips actives)
L3 = "#f4f1ea"  # surface-3 clair (fiches claires)
SA = "#eae6de"  # surface-1 clair (fond module clair)

PAIRS = [
    # ---- thème sombre (défaut) ----
    ("m3-b--blocked / m4-blk b / blk-h : danger sur surface-2 (badge/étiquette)",
     "#f87171", S2, 3.0),
    ("m3-b--blocked sur surface-1 (module, fond des tableaux)",
     "#f87171", D, 3.0),
    ("m3-b--approved / ready : scan-ok sur surface-2 (badge)",
     "#15803d", S2, 3.0),
    ("m3-b--stale : sand sur surface-2 (badge barré)",
     "#dbd6c9", S2, 3.0),
    ("m3-b--proposed / pending : taupe sur surface-2 (badge pointillé)",
     "#baae9b", S2, 3.0),
    ("m3-cap / m3-log-m : txt-d-2 sur surface-2 (texte courant)",
     "#c9c6bf", S2, 4.5),
    ("m3-state dt / m1-count : txt-d-3 sur surface-2 (méta)",
     "#8f8b82", S2, 4.5),
    ("m3-log-fp : sand sur surface-2 (empreintes, méta)",
     "#dbd6c9", S2, 4.5),
    ("m2-proof dd : txt-d-2 sur surface-2 (preuve lisible)",
     "#c9c6bf", S2, 4.5),
    ("m1-chip / m4-chip : txt-d-2 sur surface-2 (contrôle)",
     "#c9c6bf", S2, 4.5),
    ("m3-scope-add : sand sur surface-3 (marqueur dérive)",
     "#dbd6c9", S3, 3.0),
    # ---- marqueurs m1-dot (objets graphiques, fond = surface où siège la ligne)
    ("m1-dot quantum-exposed : scan-qv sur surface-2 (marqueur)",
     "#c2410c", S2, 3.0),
    ("m1-dot legacy-deprecated : warning sur surface-2 (marqueur)",
     "#d8b878", S2, 3.0),
    ("m1-dot not-assessable : taupe sur surface-2 (marqueur)",
     "#baae9b", S2, 3.0),
    ("m1-dot unclassified : txt-d-3 sur surface-1 (marqueur, ligne de table)",
     "#8f8b82", D, 3.0),
    ("m1-dot quantum-exposed sur surface-1 (ligne de table)",
     "#c2410c", D, 3.0),
    ("m1-dot legacy-deprecated sur surface-1 (ligne de table)",
     "#d8b878", D, 3.0),
    ("m1-dot quantum-safe : scan-ok sur surface-2 (marqueur)",
     "#15803d", S2, 3.0),
    # ---- thème clair ----
    ("clair — m3-b--blocked : scan-err sur surface-3 (badge)",
     "#b3261e", L3, 3.0),
    ("clair — m3-b--approved : scan-ok sur surface-3 (badge)",
     "#276b3a", L3, 3.0),
    ("clair — m3-b--stale : gibson sur surface-3 (badge barré)",
     "#655c54", L3, 3.0),
    ("clair — m3-b--proposed : taupe clair sur surface-3 (badge)",
     "#8d8474", L3, 3.0),
    ("clair — m3-cap : ink-2 sur surface-3 (texte courant)",
     "#5c5666", L3, 4.5),
    ("clair — m1-chip actif : txt-d-2 sur surface-1 clair (contrôle)",
     "#5c5666", SA, 4.5),
    ("clair — m1-dot quantum-exposed : scan-qv clair sur surface-1 (marqueur)",
     "#8a6414", SA, 3.0),
    ("clair — m1-dot quantum-safe : scan-ok clair sur surface-1 (marqueur)",
     "#276b3a", SA, 3.0),
    ("clair — m2-proof dd : ink-2 sur surface-3 (preuve lisible)",
     "#5c5666", L3, 4.5),
]

rows = []
for label, fg, bg, need in PAIRS:
    r = ratio(fg, bg)
    rows.append({"label": label, "fg": fg, "bg": bg, "ratio": r,
                 "need": need, "ok": r >= need})
    print(("  ✓" if r >= need else "  ✗") + " %-72s %.2f (≥%s)" % (label, r, need))

ok = sum(1 for r in rows if r["ok"])
with open(OUT, "w") as f:
    json.dump(rows, f, indent=1, ensure_ascii=False)
print("\n%d/%d paires OK → %s" % (ok, len(rows), OUT))
raise SystemExit(0 if ok == len(rows) else 1)
