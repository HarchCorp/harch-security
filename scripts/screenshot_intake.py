#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""screenshot_intake.py — passe au pied à coulisse d'un screenshot (protocole v22 « Calque »).

Mesure (jamais à l'œil) : palette dominante, fond effectif, blocs de texte
(bbox, cap-height, graisse, interlignage, chasse), marges de contenu, unité
d'espacement, rythme vertical, boutons, zones photo/vidéo, overlay sur média,
position du texte sur média. Toutes les valeurs sont normalisées en espace
1440. Sortie : JSON (machine) + rapport lisible (humain).

Usage:
  python3 screenshot_intake.py <image> [--json out.json] [--report out.md]
  python3 screenshot_intake.py --batch research/screenshots/<batch>/   # tous les PNG/JPG
"""
import sys, os, json, glob, argparse
import numpy as np
from PIL import Image

BASE_W = 1440.0          # espace normalisé de mesure
UI_MAX_DARK = 70         # luminance en-dessous: "sombre"
UI_MIN_LIGHT = 185       # luminance au-dessus: "clair"
TEXT_MIN_DARK_INK = 0.42 # densité d'encre min d'une ligne de texte sombre sur clair
TEXT_MIN_LIGHT_INK = 0.30
ROW_MIN_PX = 4           # hauteur min d'une ligne de texte
ROW_MAX_PX = 200         # hauteur max (un bloc texte, pas un décor)
BUTTON_H_RANGE = (24, 64)
MEDIA_VAR_THRESH = 14.0  # écart-type chromatique régional: au-dessus = photo/vidéo

# ---------------------------------------------------------------- primitives
def to_norm(v, w):
    return round(v * BASE_W / w, 2)

def hex_of(rgb):
    return "#%02x%02x%02x" % tuple(int(round(c)) for c in rgb[:3])

def rel_lum(rgb):
    def f(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (f(c) for c in rgb[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def delta_e(rgb1, rgb2):
    """ΔE76 sur Lab — suffisant pour comparer fonds et accents."""
    def rgb2lab(rgb):
        rgb = np.array(rgb[:3], dtype=np.float64) / 255.0
        lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
        m = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
        xyz = lin @ m.T
        xyz /= np.array([0.95047, 1.0, 1.08883])
        f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
        return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])
    return float(np.linalg.norm(rgb2lab(rgb1) - rgb2lab(rgb2)))

def classify_weight(ink_ratio):
    """Graisse estimée par densité d'encre du bloc texte."""
    if ink_ratio < 0.30: return 400
    if ink_ratio < 0.38: return 450
    if ink_ratio < 0.46: return 500
    if ink_ratio < 0.54: return 600
    return 700

def classify_width_class(h_norm, ink_per_glyph_px):
    """Chasse : mono ? serré ? normal ? (heuristique mono: encre/glyphe élevée
    pour une hauteur donnée, car les monotypes ont des glyphes pleins)."""
    if ink_per_glyph_px > h_norm * 0.48: return "dense/mono?"
    if ink_per_glyph_px > h_norm * 0.34: return "normal"
    return "extended/air"

# ---------------------------------------------------------------- palettes
def dominant_palette(arr, k=12):
    """Quantification par histogramme 4bits/canal + sélection des modes."""
    h, w, _ = arr.shape
    q = (arr >> 4).astype(np.uint16)
    key = (q[..., 0] << 8) | (q[..., 1] << 4) | q[..., 2]
    counts = np.bincount(key.ravel(), minlength=4096)
    top = np.argsort(counts)[::-1][:k * 3]
    total = h * w
    out, seen = [], []
    for t in top:
        if counts[t] == 0: break
        r = (t >> 8) & 0xF; g = (t >> 4) & 0xF; b = t & 0xF
        # moyenne réelle dans ce bin
        mask = key == t
        mean = arr[mask].reshape(-1, 3).mean(axis=0)
        # fusion ΔE < 10 avec un déjà-retenu
        if any(delta_e(mean, s[0]) < 10 for s in seen):
            continue
        seen.append((mean, counts[t]))
        out.append({"hex": hex_of(mean), "share": round(100.0 * counts[t] / total, 2),
                    "lum": round(rel_lum(mean), 3)})
        if len(out) >= k: break
    return out

# ---------------------------------------------------------------- luminance
def luma_profile(arr, bands=72):
    """Luminance moyenne par bandes horizontales → rythme sombre/clair."""
    g = arr.mean(axis=2)
    h = g.shape[0]
    step = max(1, h // bands)
    prof = []
    for y in range(0, h - step + 1, step):
        prof.append(float(g[y:y + step].mean()))
    # segments continus sombre/clair
    segs, cur, start = [], None, 0, 
    for i, v in enumerate(prof):
        s = "D" if v < 110 else ("L" if v > 170 else "M")
        if s != cur:
            if cur: segs.append({"tone": cur, "from": round(start / len(prof) * 100, 1),
                                 "to": round(i / len(prof) * 100, 1)})
            cur, start = s, i
    if cur: segs.append({"tone": cur, "from": round(start / len(prof) * 100, 1),
                         "to": 100.0})
    return [round(v, 1) for v in prof], segs

# ---------------------------------------------------------------- texte
def find_text_blocks(arr, dark_bg):
    """Binarisation adaptative + composantes connectées par lignes.

    Retourne des blocs (groupes de lignes proches) avec bbox, nb de lignes,
    hauteur de ligne médiane, interlignage, densité d'encre.
    """
    g = arr.mean(axis=2).astype(np.float64)
    h, w = g.shape
    # seuil local : moyenne glissante 31px
    from scipy.ndimage import uniform_filter
    local = uniform_filter(g, size=(31, 31))
    if dark_bg:
        ink = (g < local - 26) & (g < 120)
    else:
        ink = (g > local + 26) & (g > 140)
    # densité d'encre par ligne de pixels
    row_density = ink.sum(axis=1) / w
    # segmenter en lignes de texte
    lines, in_line, start = [], False, 0
    for y, d in enumerate(row_density):
        on = d > (0.004 if dark_bg else 0.003)
        if on and not in_line: in_line, start = True, y
        elif not on and in_line:
            in_line = False
            if ROW_MIN_PX <= y - start <= ROW_MAX_PX:
                lines.append((start, y))
    if in_line and ROW_MIN_PX <= h - start <= ROW_MAX_PX:
        lines.append((start, h))
    # regrouper les lignes en blocs (gap < 1.2 × hauteur de ligne)
    blocks = []
    for (y0, y1) in lines:
        seg = ink[y0:y1]
        cols = np.where(seg.any(axis=0))[0]
        if len(cols) < 8: continue
        x0, x1 = int(cols[0]), int(cols[-1])
        hgt = y1 - y0
        if blocks and y0 - blocks[-1]["y1"] < 1.25 * max(hgt, blocks[-1]["lh"]):
            b = blocks[-1]
            b["lines"].append((y0, y1, x0, x1, float(seg.mean())))
            b["y1"] = y1; b["x0"] = min(b["x0"], x0); b["x1"] = max(b["x1"], x1)
        else:
            blocks.append({"y0": y0, "y1": y1, "x0": x0, "x1": x1, "lh": hgt,
                           "lines": [(y0, y1, x0, x1, float(seg.mean()))]})
    # stats par bloc + gaps bruts pour l'unité d'espacement
    out, raw_gaps = [], []
    for b in blocks:
        hs = [l[1] - l[0] for l in b["lines"]]
        lh = float(np.median(hs))
        gaps = [b["lines"][i + 1][0] - b["lines"][i][1] for i in range(len(b["lines"]) - 1)]
        raw_gaps += gaps
        lead = round((lh + (float(np.median(gaps)) if gaps else lh * 0.45)) / lh, 2) if lh else None
        ink_ratio = float(np.mean([l[4] for l in b["lines"]]))
        out.append({
            "bbox_px": [b["x0"], b["y0"], b["x1"], b["y1"]],
            "n_lines": len(b["lines"]),
            "cap_height_px": round(lh, 1),
            "leading": lead,
            "ink_ratio": round(ink_ratio, 3),
            "weight_guess": classify_weight(ink_ratio),
        })
    out.sort(key=lambda b: -b["cap_height_px"])
    return out[:14], raw_gaps

# ---------------------------------------------------------------- boutons
def find_buttons(arr, dark_bg):
    """Blobs compacts d'encre claire (ou sombres sur fond clair), 24-64px de
    haut, ratio w/h 1.6-6, densité pleine — heuristique de bouton/pill."""
    g = arr.mean(axis=2)
    h, w = g.shape
    if dark_bg:
        solid = g > 165
    else:
        solid = g < 90
    # composantes par projections : scan de fenêtres 64×64 à pas 16
    from scipy.ndimage import label, find_objects
    lab, n = label(solid)
    cands = []
    for sl in find_objects(lab):
        if sl is None: continue
        bh = sl[0].stop - sl[0].start; bw = sl[1].stop - sl[1].start
        if not (BUTTON_H_RANGE[0] <= bh <= BUTTON_H_RANGE[1]): continue
        ratio = bw / max(bh, 1)
        if not (1.4 <= ratio <= 8): continue
        zone = lab[sl] > 0
        if zone.mean() < 0.5: continue  # pas un bloc plein
        cands.append({"h_px": int(bh), "w_px": int(bw), "ratio": round(ratio, 2),
                      "y_px": int(sl[0].start), "x_px": int(sl[1].start)})
    cands.sort(key=lambda c: (c["y_px"], c["x_px"]))
    return cands[:10]

# ---------------------------------------------------------------- médias
def find_media_zones(arr):
    """Zones à forte variance chromatique régionale = photo/vidéo/aurora.
    Grille 24×16, écart-type par tuile sur les 3 canaux."""
    h, w, _ = arr.shape
    ty, tx = 16, 24
    tiles_y = np.array_split(np.arange(h), ty)
    tiles_x = np.array_split(np.arange(w), tx)
    grid = np.zeros((ty, tx))
    for i, ys in enumerate(tiles_y):
        for j, xs in enumerate(tiles_x):
            t = arr[np.ix_(ys, xs)]
            grid[i, j] = float(t.std(axis=(0, 1)).mean())
    hot = grid > MEDIA_VAR_THRESH
    zones = []
    visited = np.zeros_like(hot, dtype=bool)
    from scipy.ndimage import label
    lab, n = label(hot)
    for k in range(1, n + 1):
        mask = lab == k
        if mask.sum() < 6: continue
        ii, jj = np.where(mask)
        y0, y1 = ii.min() / ty, (ii.max() + 1) / ty
        x0, x1 = jj.min() / tx, (jj.max() + 1) / tx
        # overlay estimé : gradient de luminance dans la zone
        sub = arr[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)].mean(axis=2)
        if sub.size == 0: continue
        top_l, bot_l = float(sub[:max(1, sub.shape[0] // 6)].mean()), float(sub[-max(1, sub.shape[0] // 6):].mean())
        zones.append({
            "bbox_pct": [round(x0 * 100, 1), round(y0 * 100, 1),
                         round(x1 * 100, 1), round(y1 * 100, 1)],
            "coverage_pct": round(100 * mask.sum() / (ty * tx), 1),
            "top_luma": round(top_l, 1), "bottom_luma": round(bot_l, 1),
            "overlay_hint": "top-darker" if top_l < bot_l - 12 else
                            ("bottom-darker" if bot_l < top_l - 12 else "uniform"),
        })
    zones.sort(key=lambda z: -z["coverage_pct"])
    return zones[:5]

# ---------------------------------------------------------------- marges
def content_margins(arr, dark_bg):
    """Bornes d'encre du contenu (colonnes) sur la zone centrale (sous navbar)."""
    g = arr.mean(axis=2)
    h, w = g.shape
    y0 = int(h * 0.12); y1 = int(h * 0.92)
    band = g[y0:y1]
    if dark_bg:
        inkcols = (band > 120).sum(axis=0)
    else:
        inkcols = (band < 120).sum(axis=0)
    thresh = max(2, band.shape[0] * 0.004)
    cols = np.where(inkcols > thresh)[0]
    if len(cols) < 20:
        return None
    lm, rm = int(cols[0]), int(cols[-1])
    return {"left_px": lm, "right_px": w - rm, "content_w_px": rm - lm,
            "container_ratio": round((rm - lm) / w, 3),
            "gutter_px": min(lm, w - rm)}

# ---------------------------------------------------------------- spacing
def spacing_unit(raw_gaps):
    """Histogramme des gaps verticaux entre lignes, arrondi à 4px → unité."""
    if len(raw_gaps) < 3:
        return {"unit_guess": 8, "votes": len(raw_gaps), "note": "peu de données"}
    gs = np.array(raw_gaps, dtype=float)
    rounded = np.round(gs / 4) * 4
    vals, counts = np.unique(rounded, return_counts=True)
    unit = 8
    for v, c in zip(vals, counts):
        if v >= 8 and c == counts.max():
            unit = int(v); break
    return {"unit_guess": unit, "votes": int(counts.max()),
            "median_gap_px": round(float(np.median(gs)), 1)}

# ---------------------------------------------------------------- passe
def analyze(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    arr = np.asarray(im, dtype=np.uint8)
    # fond effectif : bandes hautes et basses
    top_band = arr[: max(1, h // 24)].reshape(-1, 3).mean(axis=0)
    bot_band = arr[-max(1, h // 24):].reshape(-1, 3).mean(axis=0)
    bg_rgb = (top_band + bot_band) / 2
    dark_bg = rel_lum(bg_rgb) < 0.5
    palette = dominant_palette(arr)
    blocks, raw_gaps = find_text_blocks(arr, dark_bg)
    buttons = find_buttons(arr, dark_bg)
    media = find_media_zones(arr)
    margins = content_margins(arr, dark_bg)
    luma, segs = luma_profile(arr)
    # normalisation 1440 des blocs
    for b in blocks:
        b["cap_height_1440"] = to_norm(b["cap_height_px"], w)
    if buttons:
        med_bh = float(np.median([c["h_px"] for c in buttons]))
        btn = {"count": len(buttons), "median_h_px": round(med_bh, 1),
               "median_h_1440": to_norm(med_bh, w),
               "items": buttons}
    else:
        btn = {"count": 0}
    # position du plus gros bloc texte sur le plus grand média
    text_on_media = None
    if blocks and media:
        m = media[0]; b = blocks[0]
        bx0, by0, bx1, by1 = b["bbox_px"]
        mx0, my0, mx1, my1 = [p / 100 for p in m["bbox_pct"]]
        cx = (b["bbox_px"][0] + b["bbox_px"][2]) / 2 / w
        cy = (by0 + by1) / 2 / h
        text_on_media = {
            "block_cap_1440": b["cap_height_1440"],
            "anchor_x_pct_of_media": round((cx - mx0) / max(mx1 - mx0, 1e-6) * 100, 1),
            "anchor_y_pct_of_media": round((cy - my0) / max(my1 - my0, 1e-6) * 100, 1),
            "alignment": "left" if cx < 0.45 else ("right" if cx > 0.62 else "center"),
        }
    return {
        "file": os.path.basename(path),
        "size_px": [w, h],
        "device_guess": "mobile" if w < 480 else ("desktop" if w >= 1024 else "tablet"),
        "bg_effective": {"hex": hex_of(bg_rgb), "dark": bool(dark_bg),
                         "lum": round(rel_lum(bg_rgb), 3)},
        "palette": palette,
        "luma_segments": segs,
        "text_blocks": blocks,
        "buttons": btn,
        "media_zones": media,
        "content_margins": margins,
        "spacing": spacing_unit(raw_gaps),
        "text_on_media": text_on_media,
    }

# ---------------------------------------------------------------- rapport
def fmt_report(r):
    L = []
    A = L.append
    w = r["size_px"][0]
    A("# Intake — %s" % r["file"])
    A("")
    A("- Source : `%s` — %d×%d px (%s), normalisé @1440" %
      (r["file"], r["size_px"][0], r["size_px"][1], r["device_guess"]))
    A("- Fond effectif : `%s` (%s, luminance %.3f)" %
      (r["bg_effective"]["hex"], "sombre" if r["bg_effective"]["dark"] else "clair",
       r["bg_effective"]["lum"]))
    A("")
    A("## Palette dominante")
    A("")
    A("| # | Hex | Part de surface | Luminance |")
    A("| --- | --- | --- | --- |")
    for i, p in enumerate(r["palette"], 1):
        A("| %d | `%s` | %.1f %% | %.2f |" % (i, p["hex"], p["share"], p["lum"]))
    A("")
    A("## Rythme vertical (bandes)")
    A("")
    for s in r["luma_segments"][:12]:
        tone = {"D": "sombre", "M": "moyen", "L": "clair"}[s["tone"]]
        A("- %s → %s %% : %s" % (s["from"], s["to"], tone))
    A("")
    A("## Blocs texte (triés par hauteur de capitale)")
    A("")
    A("| Cap px | Cap @1440 | Lignes | Interlignage | Graisse | bbox px |")
    A("| --- | --- | --- | --- | --- | --- |")
    for b in r["text_blocks"][:10]:
        A("| %.0f | %.1f | %d | %s | %d | %s |" % (
            b["cap_height_px"], b["cap_height_1440"], b["n_lines"],
            b["leading"] or "—", b["weight_guess"], b["bbox_px"]))
    A("")
    A("## Boutons / pills détectés : %s" % r["buttons"]["count"])
    if r["buttons"]["count"]:
        A("- Hauteur médiane : %.0f px (@1440 : %.1f)" %
          (r["buttons"]["median_h_px"], r["buttons"]["median_h_1440"]))
        for c in r["buttons"]["items"][:6]:
            A("  - %d×%d px @ (%d,%d)" % (c["w_px"], c["h_px"], c["x_px"], c["y_px"]))
    A("")
    A("## Zones média (photo / vidéo / aurora)")
    A("")
    if r["media_zones"]:
        for m in r["media_zones"]:
            A("- bbox %s %% — couverture %.0f %% — overlay : %s" %
              (m["bbox_pct"], m["coverage_pct"], m["overlay_hint"]))
    else:
        A("- aucune (page UI plate)")
    A("")
    A("## Marges de contenu")
    A("")
    if r["content_margins"]:
        m = r["content_margins"]
        A("- Ratio conteneur/viewport : %.3f — gouttière %d px" %
          (m["container_ratio"], m["gutter_px"]))
    else:
        A("- non mesurable")
    A("")
    A("## Unité d'espacement")
    A("")
    sp = r["spacing"]
    A("- Base : %d px (%d votes, gap médian %.0f px)" %
      (sp["unit_guess"], sp["votes"], sp.get("median_gap_px", 0)))
    if r["text_on_media"]:
        A("")
        A("## Texte sur média")
        A("")
        t = r["text_on_media"]
        A("- Cap @1440 : %.1f — ancre x %s %% / y %s %% — alignement %s" %
          (t["block_cap_1440"], t["anchor_x_pct_of_media"], t["anchor_y_pct_of_media"],
           t["alignment"]))
    return "\n".join(L)

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image", nargs="?", help="chemin image ou répertoire (avec --batch)")
    ap.add_argument("--batch", action="store_true", help="analyser tous les PNG/JPG du répertoire")
    ap.add_argument("--json", help="écrire le JSON agrégé ici")
    ap.add_argument("--report", help="écrire le rapport MD ici")
    args = ap.parse_args()
    if not args.image:
        ap.error("image requise")
    paths = []
    if args.batch:
        for ext in ("*.png", "*.jpg", "*.jpeg"):
            paths += sorted(glob.glob(os.path.join(args.image, "**", ext), recursive=True))
    else:
        paths = [args.image]
    if not paths:
        print("aucune image", file=sys.stderr); sys.exit(1)
    results = [analyze(p) for p in paths]
    blob = {"protocol": "v22-calque", "base_w": BASE_W, "captures": results}
    js = json.dumps(blob, ensure_ascii=False, indent=1)
    if args.json:
        os.makedirs(os.path.dirname(os.path.abspath(args.json)), exist_ok=True)
        with open(args.json, "w", encoding="utf-8") as f:
            f.write(js)
    rep = "\n\n---\n\n".join(fmt_report(r) for r in results)
    if args.report:
        os.makedirs(os.path.dirname(os.path.abspath(args.report)), exist_ok=True)
        with open(args.report, "w", encoding="utf-8") as f:
            f.write(rep)
    # console : synthèse compacte
    for r in results:
        big = r["text_blocks"][0] if r["text_blocks"] else None
        print("%s  %dx%d  bg=%s %s  palette1=%s %s%%  cap1@1440=%s  btn=%s  media=%s" % (
            r["file"], r["size_px"][0], r["size_px"][1],
            r["bg_effective"]["hex"], "dark" if r["bg_effective"]["dark"] else "light",
            r["palette"][0]["hex"] if r["palette"] else "-", 
            r["palette"][0]["share"] if r["palette"] else "-",
            ("%.1f/%dL/w%d" % (big["cap_height_1440"], big["n_lines"], big["weight_guess"])) if big else "-",
            r["buttons"]["count"], len(r["media_zones"])))
    if args.json: print("JSON   →", args.json)
    if args.report: print("RAPPORT→", args.report)

if __name__ == "__main__":
    main()
