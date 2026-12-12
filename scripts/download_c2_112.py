#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""download_c2_112.py — télécharge les candidats commons2 (≤5/slot) en
vignettes 1920px, puis construit la planche montage-v2.jpg."""
import json, os, time, urllib.request, urllib.parse
from PIL import Image, ImageDraw, ImageFont

R = "/home/z/my-project/harch-security/qa/chantier112/research"
RAW = os.path.join(R, "raw")
UA = {"User-Agent": "HarchSecurity-media-research/1.0 (amine@harchcorp.com)"}
pool = json.load(open(os.path.join(R, "candidates-commons2.json")))

def wikimedia_thumb(url, width=1920):
    q = urllib.parse.urlparse(url).path
    if "/thumb/" in q: return url
    m = q.replace("/wikipedia/commons/", "/wikipedia/commons/thumb/")
    name = m.rsplit("/", 1)[-1]
    ext = name.rsplit(".", 1)[-1].lower()
    out_ext = "jpg" if ext in ("tif", "tiff") else ext
    return "https://upload.wikimedia.org" + m + "/%dpx-%s" % (width, name.rsplit(".", 1)[0] + "." + out_ext)

def fetch(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 20000: return "exists"
    req = urllib.request.Request(url, headers=UA)
    for a in (0, 1):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
            if len(data) < 30000: return "small"
            open(dest, "wb").write(data); return "ok"
        except Exception as e:
            if a: return "err:%s" % str(e)[:50]
            time.sleep(3)

n = 0
for slot, cands in pool.items():
    for i, c in enumerate(cands[:5]):
        url = wikimedia_thumb(c["url"])
        dest = os.path.join(RAW, "%s--v2-%d.jpg" % (slot, i))
        res = fetch(url, dest)
        if res.startswith("ok"): n += 1; c["_file"] = dest
        elif res == "exists": c["_file"] = dest
        time.sleep(1.2)
json.dump(pool, open(os.path.join(R, "candidates-commons2.json"), "w"), indent=1, ensure_ascii=False)
print("téléchargés:", n)

# --- planche-contact v2 -----------------------------------------------------
THUMB_W = 420
FONT_S = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
rows = []
for slot in sorted(pool):
    files = sorted(f for f in os.listdir(RAW) if f.startswith(slot + "--v2-"))
    cells = []
    for f in files:
        try:
            im = Image.open(os.path.join(RAW, f)).convert("RGB")
            w, h = im.size
            im = im.resize((THUMB_W, int(h * THUMB_W / w)))
            lab = Image.new("RGB", (THUMB_W, 30), (24, 24, 24))
            ImageDraw.Draw(lab).text((6, 5), f, font=FONT_S, fill=(240, 235, 220))
            cell = Image.new("RGB", (THUMB_W, im.size[1] + 30))
            cell.paste(lab, (0, 0)); cell.paste(im, (0, 30))
            cells.append(cell)
        except Exception as e:
            print("skip", f, e)
    if not cells: continue
    H = max(c.size[1] for c in cells)
    W = sum(c.size[0] for c in cells) + 4 * (len(cells) - 1)
    row = Image.new("RGB", (W, H), (12, 12, 12))
    x = 0
    for c in cells: row.paste(c, (x, 0)); x += c.size[0] + 4
    rows.append(row)
W = max(r.size[0] for r in rows); H = sum(r.size[1] for r in rows) + 8 * len(rows)
M = Image.new("RGB", (W, H), (12, 12, 12))
y = 0
for r in rows: M.paste(r, (0, y)); y += r.size[1] + 8
M = M.resize((2100, int(H * 2100 / W)))
M.save(os.path.join(RAW, "montage-v2.jpg"), quality=72)
print("montage-v2.jpg", M.size)
