#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""still_sharpen_112.py — Chantier 112 correctif : re-sélection des STILL
par netteté (variance du Laplacien) — la still-quantum-01 du hub blog était
floue (timelapse = motion blur intrinsèque). Pour chaque scène, sonde 24
timestamps, garde les 4 plus nettes, régénère still-NN + card/thumb webp.
"""
import os, subprocess, numpy as np
from PIL import Image, ImageFilter

V = "/home/z/my-project/harch-security/site/src/harch/assets/video"
FF = "ffmpeg"

def sharpness(mp4, t):
    out = "/tmp/_sh.jpg"
    r = subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-y",
                         "-ss", str(t), "-i", mp4, "-frames:v", "1",
                         "-vf", "crop=1152:720:(in_w-1152)/2:0,scale=576:360", "-q:v", "6", out],
                        capture_output=True)
    if r.returncode != 0 or not os.path.exists(out):
        return -1
    im = Image.open(out).convert("L")
    arr = np.asarray(im, dtype=np.float32)
    # Laplacian 3x3
    lap = (-4 * arr
           + np.roll(arr, 1, 0) + np.roll(arr, -1, 0)
           + np.roll(arr, 1, 1) + np.roll(arr, -1, 1))
    return float(lap.var())

def regenerate(scene, prefix, times):
    mp4 = os.path.join(V, "%s.mp4" % scene)
    for i, t in enumerate(times, 1):
        dst = os.path.join(V, "%s-%02d.jpg" % (prefix, i))
        subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-y",
                        "-ss", str(t), "-i", mp4, "-frames:v", "1",
                        "-vf", "crop=1152:720:(in_w-1152)/2:0", "-q:v", "5", dst], check=True)
        # variantes
        im = Image.open(dst).convert("RGB")
        w, h = im.size
        cw = int(h * 640 / 1134)
        x = (w - cw) // 2
        c = im.crop((x, 0, x + cw, h)).resize((640, 1134), Image.LANCZOS)
        c.save(os.path.join(V, "%s-%02d-card.webp" % (prefix, i)), "WEBP", quality=80, method=6)
        th = int(w * 300 / h)
        t2 = im.resize((th, 300), Image.LANCZOS)
        t2.save(os.path.join(V, "%s-%02d-thumb.webp" % (prefix, i)), "WEBP", quality=78, method=6)
    print("%-14s → stills @ %s" % (scene, times))

for scene, prefix, lo, hi in (("real-systemtwo", "still-systemtwo", 0.4, 11.4),
                              ("real-fiber", "still-fiber", 0.4, 11.4),
                              ("real-quantum", "still-quantum", 0.4, 11.4)):
    mp4 = os.path.join(V, "%s.mp4" % scene)
    cands = []
    for k in range(24):
        t = round(lo + (hi - lo) * k / 23.0, 2)
        s = sharpness(mp4, t)
        if s > 0:
            cands.append((s, t))
    cands.sort(reverse=True)
    # espace les 4 meilleures (≥0.8 s d'écart)
    picked = []
    for s, t in cands:
        if all(abs(t - p) >= 0.8 for p in picked):
            picked.append(t)
        if len(picked) == 4:
            break
    while len(picked) < 4:
        for s, t in cands:
            if t not in picked and all(abs(t - p) >= 0.5 for p in picked):
                picked.append(t); break
    picked.sort()
    print("%-14s netteté max=%.0f min=%.0f" % (scene, cands[0][0], cands[-1][0]))
    regenerate(scene, prefix, picked)
