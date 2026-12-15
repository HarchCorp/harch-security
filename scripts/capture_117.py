#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 117 — captures de la porte VLM « perfect 100 % ».

Pages NON couvertes par les chantiers 115/116 (qui ont audités le parcours
d'argent : home, scan, contact, demo, pricing, platform, products).

Méthode héritée du 115/116 :
  · défilement COMPLET avant capture (lazy-load + reveals joués),
  · retour en haut, attente des animations d'entrée, capture viewport,
  · 1440×900 desktop / 390×844 mobile,
  · collecte des erreurs console par page (standard maison : 0).

Usage : python3 scripts/capture_117.py   (serveur 8088 requis)
"""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/repos/harch-security/qa/chantier117/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}

# (nom, chemin) — desktop
DESKTOP_SHOTS = [
    ("en-method", "/en/method"),
    ("en-solutions", "/en/solutions"),
    ("en-industries", "/en/industries"),
    ("en-blog", "/en/blog"),
    ("en-glossary", "/en/resources/glossary"),
    ("en-pqc", "/en/pqc"),
    ("en-about", "/en/about"),
    ("en-services-mdr", "/en/services/mdr"),
    ("en-docs", "/en/docs"),
    ("en-get-started", "/en/get-started"),
    ("fr-method", "/fr/method"),
    ("fr-pqc", "/fr/pqc"),
]

# (nom, chemin) — mobile 390
MOBILE_SHOTS = [
    ("en-home", "/en/"),
    ("en-method", "/en/method"),
    ("en-pqc", "/en/pqc"),
    ("en-solutions", "/en/solutions"),
    ("fr-method", "/fr/method"),
]

CONSOLE_LOG = os.path.join(OUT, "console-errors.json")


def full_scroll(page):
    """Défilement complet (lazy + reveals), puis retour en haut."""
    page.evaluate(
        """() => new Promise(resolve => {
             const h = document.body.scrollHeight;
             let y = 0;
             const step = () => {
               y += 700;
               window.scrollTo({top: y, behavior: 'instant'});
                 if (y < h) setTimeout(step, 90);
                 else resolve();
             };
             step();
           })"""
    )
    page.wait_for_timeout(600)
    page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
    page.wait_for_timeout(1100)  # animations d'entrée (chron, barres)


def shoot(browser, name, path, viewport, suffix):
    page = browser.new_page(viewport=viewport)
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(BASE + path, wait_until="networkidle")
    full_scroll(page)
    page.screenshot(path=os.path.join(OUT, "%s-%s.png" % (name, suffix)),
                    full_page=False)
    page.close()
    return errors


def main():
    console = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, path in DESKTOP_SHOTS:
            console["%s-d" % name] = shoot(b, name, path, DESKTOP, "d")
            print("captured %s-d (console errors: %d)" % (name, len(console["%s-d" % name])))
        for name, path in MOBILE_SHOTS:
            console["%s-m" % name] = shoot(b, name, path, MOBILE, "m")
            print("captured %s-m (console errors: %d)" % (name, len(console["%s-m" % name])))
        b.close()
    with open(CONSOLE_LOG, "w", encoding="utf-8") as f:
        json.dump(console, f, ensure_ascii=False, indent=1)
    n = sum(len(v) for v in console.values())
    print("\ntotal console errors: %d" % n)


if __name__ == "__main__":
    main()
