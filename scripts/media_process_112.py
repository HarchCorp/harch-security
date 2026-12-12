#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""media_process_112.py — Chantier 112 : traitement des gagnants.

1. Charge la carte des gagnants (VLM-sélectionnés) + pools de provenance.
2. Recadre au ratio du slot, redimensionne (1920 max), exporte JPEG q84
   (+variantes 960/640 pour les slots paysage ; WebP pour blog).
3. Écrit le manifeste de provenance (qa/chantier112/media-manifest.json).
Les fichiers partent dans site/src/harch/assets/img/ (mêmes noms de slots).
"""
import json, os, re
from PIL import Image, ImageFilter

ROOT = "/home/z/my-project/harch-security"
R = os.path.join(ROOT, "qa", "chantier112", "research")
RAW = os.path.join(R, "raw")
IMG = os.path.join(ROOT, "site", "src", "harch", "assets", "img")
os.makedirs(IMG, exist_ok=True)

# slot → (fichier brut sans extension, ratio cible, nom de sortie, format)
# ratio: "wide"=1.739 (8/4.6)  "blog"=0.75  "band"=2.65  "wide1920"=1.739
WINNERS = {
    "cat-architecture":              ("cat-architecture--1", 1.739, "cat-architecture.jpg", "jpg"),
    "cat-cloud":                      ("cat-cloud--4", 1.739, "cat-cloud.jpg", "jpg"),
    "cat-cryptography":               ("cat-cryptography--4", 1.739, "cat-cryptography.jpg", "jpg"),
    "cat-data":                       ("cat-data--4", 1.739, "cat-data.jpg", "jpg"),
    "cat-endpoint":                   ("cat-endpoint--3", 1.739, "cat-endpoint.jpg", "jpg"),
    "cat-identity":                   ("cat-identity--3", 1.739, "cat-identity.jpg", "jpg"),
    "cat-network":                    ("cat-network--v2-1", 1.739, "cat-network.jpg", "jpg"),
    "cat-operations":                 ("cat-operations--2", 1.739, "cat-operations.jpg", "jpg"),
    "cat-threat":                     ("cat-threat--v3-5", 1.739, "cat-threat.jpg", "jpg"),
    "ind-education":                  ("ind-education--3", 1.739, "ind-education.jpg", "jpg"),
    "ind-energy-utilities":           ("ind-energy-utilities--0", 1.739, "ind-energy-utilities.jpg", "jpg"),
    "ind-financial-services":         ("ind-financial-services--4", 1.739, "ind-financial-services.jpg", "jpg"),
    "ind-healthcare":                 ("ind-healthcare--2", 1.739, "ind-healthcare.jpg", "jpg"),
    "ind-manufacturing":              ("ind-manufacturing--4", 1.739, "ind-manufacturing.jpg", "jpg"),
    "ind-public-sector":              ("ind-public-sector--0", 1.739, "ind-public-sector.jpg", "jpg"),
    "ind-retail-ecommerce":           ("ind-retail-ecommerce--v2-0", 1.739, "ind-retail-ecommerce.jpg", "jpg"),
    "ind-small-medium-business":      ("ind-small-medium-business--0", 1.739, "ind-small-medium-business.jpg", "jpg"),
    "ind-transportation-logistics":   ("ind-transportation-logistics--2", 1.739, "ind-transportation-logistics.jpg", "jpg"),
    "blog-law-proof":                 ("blog-law-proof--2", 0.75, "blog-law-proof.webp", "webp"),
    "blog-morocco-data":              ("blog-morocco-data--1", 0.75, "blog-morocco-data.webp", "webp"),
    "blog-nist-8547":                 ("blog-nist-8547--0", 0.75, "blog-nist-8547.webp", "webp"),
    "blog-outsourcing":               ("blog-outsourcing--2", 0.75, "blog-outsourcing.webp", "webp"),
    "blog-passi-verify":              ("blog-passi-verify--v2-2", 0.75, "blog-passi-verify.webp", "webp"),
    "blog-ransomware":                ("blog-ransomware--4", 0.75, "blog-ransomware.webp", "webp"),
    "blog-rsa-hides":                 ("blog-rsa-hides--4", 0.75, "blog-rsa-hides.webp", "webp"),
    "blog-zero-trust":                ("blog-zero-trust--3", 0.75, "blog-zero-trust.webp", "webp"),
    "band-join":                      ("band-join--v3-1", 2.65, "band-join.jpg", "jpg"),
    "careers":                        ("careers--2", 1.739, "careers-hero.jpg", "jpg"),
    "company-about":                  ("company-about--v3-3", 1.739, "company-about.jpg", "jpg"),
    "platform":                       ("platform--0", 1.739, "platform-hero.jpg", "jpg"),
    "hero-datacenter":                ("hero-v4-06", 1.739, "hero-datacenter.jpg", "jpg"),
    # extras (bibliothèque, placements futurs)
    "lib-rackbay":                    ("hero-v4-19", 1.739, "lib-rackbay.jpg", "jpg"),
    "lib-aisle-b":                    ("hero-v4-07", 1.739, "lib-aisle-b.jpg", "jpg"),
    "lib-aisle-c":                    ("hero-v4-05", 1.739, "lib-aisle-c.jpg", "jpg"),
}

def load_pools():
    pools = {}
    for src in ("candidates-commons.json", "candidates-commons2.json",
                "candidates-commons3.json", "candidates-openverse.json",
                "candidates-zai.json"):
        p = os.path.join(R, src)
        if os.path.exists(p):
            d = json.load(open(p))
            if isinstance(d, dict):
                pools[src] = d
    # hero pool (liste)
    p4 = os.path.join(R, "candidates-commons4.json")
    if os.path.exists(p4):
        d4 = json.load(open(p4))
        pool = d4["hero-datacenter"] if isinstance(d4, dict) else d4
        pools["_hero"] = {("hero-v4-%02d" % i): c for i, c in enumerate(pool)}
    return pools

def find_provenance(stem, pools):
    # stem like "cat-architecture--1" / "cat-network--v2-1" / "hero-v4-06"
    for src, pool in pools.items():
        for slot, cands in pool.items():
            if not isinstance(cands, list): continue
            for c in cands:
                f = c.get("_file") or ""
                if os.path.basename(f).rsplit(".", 1)[0] == stem or stem + ".jpg" == os.path.basename(f) or stem + ".jpeg" == os.path.basename(f) or stem + ".png" == os.path.basename(f) or stem + ".webp" == os.path.basename(f):
                    return slot, c, src
    return None, None, None

def raw_path(stem):
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        p = os.path.join(RAW, stem + ext)
        if os.path.exists(p): return p
    return None

def crop_resize(im, ratio, target_w, sharpen=True):
    w, h = im.size
    cur = w / h
    if cur > ratio:   # trop large → coupe les côtés (centre)
        nw = int(h * ratio); x = (w - nw) // 2
        im = im.crop((x, 0, x + nw, h))
    else:             # trop haut → coupe haut/bas (biais léger vers le haut)
        nh = int(w / ratio); y = max(0, int((h - nh) * 0.42))
        im = im.crop((0, y, w, y + min(nh, h)))
    im = im.resize((target_w, int(target_w / ratio)), Image.LANCZOS)
    if sharpen:
        im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=2))
    return im

def main():
    pools = load_pools()
    manifest = {}
    misses = []
    for slot, (stem, ratio, out_name, fmt) in WINNERS.items():
        src = raw_path(stem)
        if not src:
            misses.append(stem); continue
        im = Image.open(src)
        im = im.convert("RGB")
        if fmt == "webp":
            im2 = crop_resize(im, ratio, 864, sharpen=False)  # portrait 864x1152
            out = os.path.join(IMG, out_name)
            im2.save(out, "WEBP", quality=84, method=6)
            # variante 2x pour DPR
            im3 = crop_resize(im, ratio, 1152, sharpen=False)
            im3.save(os.path.join(IMG, out_name.replace(".webp", "-1152.webp")), "WEBP", quality=80, method=6)
        else:
            W = 1920 if ratio != 2.65 else 1920
            im2 = crop_resize(im, ratio, W)
            out = os.path.join(IMG, out_name)
            im2.save(out, "JPEG", quality=84, progressive=True, optimize=True)
            # variantes responsives pour slots paysage
            if ratio == 1.739:
                im960 = im2.resize((960, 552), Image.LANCZOS)
                im960.save(os.path.join(IMG, out_name.replace(".jpg", "-960.jpg")), "JPEG", quality=80, optimize=True)
                im640 = im2.resize((640, 368), Image.LANCZOS)
                im640.save(os.path.join(IMG, out_name.replace(".jpg", "-640.jpg")), "JPEG", quality=78, optimize=True)
        glx_slot, cand, pool_src = find_provenance(stem, pools)
        manifest[out_name] = {
            "slot": slot, "raw": stem,
            "source_url": (cand or {}).get("url") or (cand or {}).get("descpage"),
            "descpage": (cand or {}).get("descpage") or (cand or {}).get("landing"),
            "license": (cand or {}).get("license"),
            "artist": (cand or {}).get("artist") or (cand or {}).get("creator"),
            "title": (cand or {}).get("title"),
            "w": im2.size[0], "h": im2.size[1],
        }
        print("%-26s → %-32s %dx%d" % (slot, out_name, im2.size[0], im2.size[1]))
    json.dump(manifest, open(os.path.join(ROOT, "qa", "chantier112", "media-manifest.json"), "w"),
              indent=1, ensure_ascii=False)
    print("\nMANIFEST:", len(manifest), "entrées | manquants:", misses or "aucun")

if __name__ == "__main__":
    main()
