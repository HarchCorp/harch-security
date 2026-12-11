#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 110 — captures ciblées des deux sections corrigées.

1. EN home : section chaîne (#chain) — desktop 1600 + mobile 390
   (la chaîne affichait du français sur la page EN avant le correctif).
2. FR home : section figures (#figures) — desktop 1600 + mobile 390
   (les libellés du graphe d'exposition affichaient de l'anglais sur la
   page FR avant le correctif).

Usage : python3 scripts/capture_110.py   (serveur 8088 requis)
"""
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/harch-security/qa/chantier110/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = {"width": 1600, "height": 900}
MOBILE = {"width": 390, "height": 844}

# (nom, chemin, sélecteur à cadrer)
SHOTS = [
    ("en-chain", "/en/", "#chain"),
    ("fr-figures", "/fr/", "#figures"),
]


def capture(page, path, sel, name):
    page.goto(BASE + path, wait_until="networkidle")
    # scroll instantané (le site a scroll-behavior:smooth — l'animation
    # laissait le viewport en transit 700 ms après scrollIntoView)
    page.evaluate(
        """() => { const el = document.querySelector('%s');
                   window.scrollTo({top: el.getBoundingClientRect().top
                                    + window.scrollY - 90,
                                   behavior: 'instant'}); }""" % sel)
    page.wait_for_timeout(1400)   # animations d'entrée (v26-chron, barres)
    page.screenshot(path="%s/%s.png" % (OUT, name), full_page=False)


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        # desktop
        pg = b.new_page(viewport=DESKTOP)
        for name, path, sel in SHOTS:
            capture(pg, path, sel, name)
        # mobile
        pgm = b.new_page(viewport=MOBILE)
        for name, path, sel in SHOTS:
            capture(pgm, path, sel, name + "-m")
        b.close()
    print("captures OK :", sorted(os.listdir(OUT)))


if __name__ == "__main__":
    main()
