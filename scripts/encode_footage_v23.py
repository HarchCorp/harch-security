#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""encode_footage_v23.py — encode les 3 clips réels Wikimedia en boucles MP4
hero (protocole v23 §8) : 1280x720 H.264, ~12 s, warm grade léger, poster JPG.

Sources (licences vérifiées via API Commons extmetadata, 2026-12-02) :
- godzilla.webm  « Godzilla Dust Storm » 1920x1080, Public domain
  https://commons.wikimedia.org/wiki/File:Godzilla_Dust_Storm.webm
- dunes.webm     « Imperial Sand Dunes Recreation Area » 1920x1080, Public domain
  https://commons.wikimedia.org/wiki/File:Imperial_Sand_Dunes_Recreation_Area_(28999837086).webm
- cnc.ogv        « CNC Plasma Cutting » 528x304, CC0 (join band)
  https://commons.wikimedia.org/wiki/File:Phoenix_DustStorm.webm

Sorties (site/src/harch/assets/video/) :
- real-sandstorm.mp4  → hero accueil (SCR-004)
- real-dunes.mp4      → hero products/capabilities (SCR-003)
- real-dust-phoenix.mp4 → bande join (SCR-001)
+ poster-real-*.jpg

Run: python3 scripts/encode_footage_v23.py
"""
import subprocess, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = "/tmp/footage"
OUT = os.path.join(BASE, "site", "src", "harch", "assets", "video")
os.makedirs(OUT, exist_ok=True)

# (source, output name, start seconds, duration, warm grade)
JOBS = [
    # hero accueil : haboob au sol (Godzilla écarté : date satellite gravée dans l'image)
    ("phoenix.webm", "real-sandstorm", 2, 12,
     "eq=brightness=-0.04:saturation=0.88:gamma=1.03, colorbalance=rs=0.04:gs=0.01:bs=-0.04"),
    # hero produits : dunes impériales
    ("dunes.webm", "real-dunes", 4, 12,
     "eq=brightness=-0.02:saturation=0.9:gamma=1.03, colorbalance=rs=0.02:bs=-0.02"),
    # bande join : atelier CNC plasma (CC0) — ambiance industrielle
    ("cnc.ogv", "real-dust-phoenix", 6, 12,
     "eq=brightness=-0.06:saturation=0.8:gamma=1.05, colorbalance=rs=0.03:bs=-0.03"),
]

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-600:])
        sys.exit(1)

for src, name, start, dur, grade in JOBS:
    srcp = os.path.join(SRC, src)
    dst = os.path.join(OUT, name + ".mp4")
    poster = os.path.join(OUT, "poster-" + name + ".jpg")
    # strip audio, scale to 1280x720, grade, faststart, loopable cut
    run(["ffmpeg", "-y", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", srcp,
         "-an", "-vf", f"scale=1280:720:flags=bicubic,{grade}", "-r", "24",
         "-c:v", "libx264", "-preset", "medium", "-crf", "26", "-pix_fmt", "yuv420p",
         "-movflags", "+faststart", dst])
    # poster: brightest third frame of the cut (better than black first frame)
    run(["ffmpeg", "-y", "-v", "error", "-ss", str(start + 3), "-i", srcp,
         "-frames:v", "1", "-vf", f"scale=1280:720:flags=bicubic,{grade}", "-q:v", "4", poster])
    kb = os.path.getsize(dst) // 1024
    print(f"{name:20s} {kb:5d} Ko  + poster")

print("OK →", OUT)
