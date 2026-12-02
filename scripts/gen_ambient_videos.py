#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gen_ambient_videos.py — vidéos d'ambiance par scène (protocole v22 « Calque »).

Génère avec ffmpeg des boucles d'ambiance abstraites, ultra-lentes, sans
objet reconnaissable : uniquement des champs de couleur dérivants (mode
« Sahara / terre / ciel / nuit » comme les références). Chaque scène a ses
maths propres (périodes, teintes, amplitudes). Sortie : MP4 H.264 960×540,
~6 s, loop parfait (déphasage périodique), < 80 Ko, + poster JPG.

Run:  python3 scripts/gen_ambient_videos.py
"""
import subprocess, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "site", "src", "harch", "assets", "video")
os.makedirs(OUT, exist_ok=True)

DUR = 6.0  # secondes — boucle courte, mouvement imperceptiblement lent

# Chaque scène : (r_base, g_base, b_base, amplitudes, fréquences spatiales,
# périodes temporelles). Les teintes sont sourdes, jamais saturées : le fond
# doit rester un fond, pas un aplat publicitaire.
SCENES = {
    # dunes au crépuscule — ocre chaud sombre
    "sahara": dict(
        base=(74, 58, 40),
        amp=(26, 22, 16), freq=(0.011, 0.014, 0.008),
        per=(23.0, 31.0, 41.0), diag=1),
    # strates minérales — brun-gris profond
    "earth": dict(
        base=(52, 46, 42),
        amp=(20, 18, 16), freq=(0.016, 0.010, 0.013),
        per=(29.0, 37.0, 19.0), diag=-1),
    # couche nuageuse haute — bleu-gris froid
    "sky": dict(
        base=(46, 56, 68),
        amp=(18, 20, 24), freq=(0.009, 0.012, 0.010),
        per=(27.0, 33.0, 43.0), diag=1),
    # sable rosé après le coucher — chaud éteint
    "dusk": dict(
        base=(64, 52, 46),
        amp=(22, 18, 16), freq=(0.012, 0.010, 0.014),
        per=(31.0, 25.0, 37.0), diag=-1),
    # nuit sans lune — gris-bleu très sombre
    "night": dict(
        base=(30, 32, 36),
        amp=(14, 15, 17), freq=(0.013, 0.009, 0.011),
        per=(41.0, 47.0, 35.0), diag=1),
    # latérite — brun rougeâtre profond
    "terra": dict(
        base=(58, 44, 38),
        amp=(24, 18, 14), freq=(0.010, 0.013, 0.016),
        per=(33.0, 27.0, 39.0), diag=-1),
    # vide neutre — quasi monochrome, à peine un souffle
    "void": dict(
        base=(34, 34, 34),
        amp=(12, 12, 12), freq=(0.012, 0.012, 0.012),
        per=(53.0, 53.0, 53.0), diag=1),
}

def geq_expr(s):
    """Construit les expressions geq r/g/b : 3 ondes sinusoïdales croisées par
    canal, périodes temporelles non commensurables pour un drift organique,
    + diag pour la direction générale de dérive."""
    r, g, b = s["base"]
    ar, ag, ab = s["amp"]
    fx, fy, fd = s["freq"]
    p1, p2, p3 = s["per"]
    w = 2 * 3.14159265
    k = s["diag"]
    return (
        "geq=r='"
        f"{r}+{ar}*sin({fx}*X+{w/p1:.5f}*T)+{ar*0.6:.2f}*sin({fy}*Y-{w/p2:.5f}*T)+{ar*0.35:.2f}*sin({fd:.4f}*({k}*X+Y)+{w/p3:.5f}*T)"
        "':g='"
        f"{g}+{ag}*sin({fy}*X-{w/p2:.5f}*T+2.1)+{ag*0.6:.2f}*sin({fd:.4f}*({k}*X+Y)+{w/p3:.5f}*T)+{ag*0.35:.2f}*sin({fx}*Y+{w/p1:.5f}*T)"
        "':b='"
        f"{b}+{ab}*sin({fd:.4f}*({k}*X+Y)+{w/p3:.5f}*T+4.2)+{ab*0.6:.2f}*sin({fx}*Y+{w/p1:.5f}*T)+{ab*0.35:.2f}*sin({fy}*X-{w/p2:.5f}*T)"
        "'"
    )

def main():
    for name, s in SCENES.items():
        mp4 = os.path.join(OUT, "ambient-%s.mp4" % name)
        poster = os.path.join(OUT, "poster-%s.jpg" % name)
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "lavfi", "-i", "nullsrc=s=960x540:d=%.2f" % DUR,
            "-vf", ",".join([
                geq_expr(s),
                "boxblur=36:2",
                "noise=alls=4:allf=t+u",
                "vignette=PI/5",
            ]),
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "30",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", mp4,
        ]
        subprocess.run(cmd, check=True)
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error", "-i", mp4,
            "-ss", "3", "-frames:v", "1", "-q:v", "6", poster,
        ], check=True)
        size = os.path.getsize(mp4)
        print("%-8s %6.1f Ko  %s" % (name, size / 1024, os.path.basename(mp4)))
    print("OK → %s" % OUT)

if __name__ == "__main__":
    main()
