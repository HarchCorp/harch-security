#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 117 — remplacement du média en violation de licence.

blog-zero-trust.webp provenait d'une recherche web (image-search) et porte un
filigrane « Unsplash+ » répété en grille : ce n'est PAS une licence libre.
Remplacée par « Vault door — Reserve Bank Museum, Wellington » (Buffy May,
CC BY-SA 2.0, Wikimedia Commons), QC VLM « rendu éditorial haut de gamme ».

Pipeline identique au 112 (crop central 3:4, LANCZOS, webp q84/q80 method 6) :
  · blog-zero-trust.webp      864×1152
  · blog-zero-trust-1152.webp 1152×1536

Usage : python3 scripts/replace_blog_zero_trust_117.py
"""
import os
import urllib.parse
import urllib.request

from PIL import Image

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG = os.path.join(REPO, "site/src/harch/assets/img")
SRC_URL = ("https://commons.wikimedia.org/wiki/Special:FilePath/"
           + urllib.parse.quote("Vault_door_-_Reserve_Bank_Museum_-_Wellington,_New_Zealand.jpg")
           + "?width=2906")
RAW = os.path.join(REPO, "qa/chantier117/research/vault-door-full.jpg")
UA = {"User-Agent": "HarchSecurityMediaAudit/117 (contact: amine@harchcorp.com)"}


def crop_resize(im, ratio, target_w):
    w, h = im.size
    if w / h > ratio:
        nw = int(h * ratio)
        x = (w - nw) // 2
        im = im.crop((x, 0, x + nw, h))
    else:
        nh = int(w / ratio)
        y = (h - nh) // 2
        im = im.crop((0, y, w, y + nh))
    return im.resize((target_w, int(target_w / ratio)), Image.LANCZOS)


def main():
    if not os.path.exists(RAW):
        req = urllib.request.Request(SRC_URL, headers=UA)
        data = urllib.request.urlopen(req, timeout=180).read()
        open(RAW, "wb").write(data)
    im = Image.open(RAW).convert("RGB")
    print("source:", im.size)

    cover = crop_resize(im, 0.75, 864)
    cover.save(os.path.join(IMG, "blog-zero-trust.webp"), "WEBP", quality=84, method=6)
    wide = crop_resize(im, 0.75, 1152)
    wide.save(os.path.join(IMG, "blog-zero-trust-1152.webp"), "WEBP", quality=80, method=6)
    print("written: blog-zero-trust.webp %s + -1152 %s" % (cover.size, wide.size))


if __name__ == "__main__":
    main()
