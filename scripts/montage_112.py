#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""montage_112.py — planches-contact de QC : 6 slots par image, candidats
étiquetés slot--n. Sortie qa/chantier112/research/raw/montage-<k>.jpg
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

RAW = "/home/z/my-project/harch-security/qa/chantier112/research/raw"
SLOTS = sorted({f.rsplit("--", 1)[0] for f in os.listdir(RAW)
                if "--" in f and not f.startswith("montage")})
THUMB_W = 420
try:
    FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
    FONT_S = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
except Exception:
    FONT = FONT_S = ImageFont.load_default()

groups = [SLOTS[i:i+6] for i in range(0, len(SLOTS), 6)]
for gi, group in enumerate(groups, 1):
    rows = []
    for slot in group:
        files = sorted(f for f in os.listdir(RAW) if f.startswith(slot + "--"))
        cells = []
        for f in files:
            p = os.path.join(RAW, f)
            try:
                im = Image.open(p); im.load()
                im = im.convert("RGB")
                w, h = im.size
                nw = THUMB_W; nh = int(h * THUMB_W / w)
                im = im.resize((nw, nh))
                # bandeau label
                lab = Image.new("RGB", (nw, 30), (24, 24, 24))
                d = ImageDraw.Draw(lab)
                idx = f.rsplit("--", 1)[1].split(".")[0]
                d.text((6, 5), "%s--%s" % (slot, idx), font=FONT_S, fill=(240, 235, 220))
                cell = Image.new("RGB", (nw, nh + 30))
                cell.paste(lab, (0, 0)); cell.paste(im, (0, 30))
                cells.append(cell)
            except Exception as e:
                print("skip %s: %s" % (f, e))
        if not cells: continue
        H = max(c.size[1] for c in cells)
        W = sum(c.size[0] for c in cells) + 4 * (len(cells) - 1)
        row = Image.new("RGB", (W, H), (12, 12, 12))
        x = 0
        for c in cells:
            row.paste(c, (x, 0)); x += c.size[0] + 4
        rows.append(row)
    if not rows: continue
    W = max(r.size[0] for r in rows); H = sum(r.size[1] for r in rows) + 6 * 8
    M = Image.new("RGB", (W, H), (12, 12, 12))
    y = 0
    for r in rows:
        M.paste(r, (0, y)); y += r.size[1] + 8
    M = M.resize((min(W, 2100), int(H * min(W, 2100) / W)))
    out = os.path.join(RAW, "montage-%d.jpg" % gi)
    M.save(out, quality=72)
    print(out, M.size, "| slots:", group)
