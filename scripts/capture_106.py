#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 106 — captures du build local (reprise post-reset) pour la boucle
VLM « it needs to be perfect 100 % », protocole 105 : zones 1600×900 de la
home (haut/milieu/bas via scroll), héros des pages clés, FR, mobile 390,
et deux contrôles en thème sombre (toggle data-theme-toggle).

Les héros portent maintenant les vraies vidéos v23 (real-sandstorm /
real-dunes) — les captures doivent montrer la footage en mouvement."""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/harch-security/qa/chantier106/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = {"width": 1600, "height": 900}
MOBILE = {"width": 390, "height": 844}


def shot(pg, name, full=False):
    pg.wait_for_timeout(1300)  # laisse tourner la vidéo d'ambiance
    pg.screenshot(path="%s/%s.png" % (OUT, name), full_page=full)
    print("capture:", name)


def zone(pg, y):
    """Scroll à y — la capture viewport suivante EST la zone (protocole 105)."""
    pg.evaluate("window.scrollTo(0, %d)" % y)
    pg.wait_for_timeout(250)


with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport=DESKTOP)

    # --- EN home : haut / milieu / bas (protocole 105) ---
    pg.goto(BASE + "/en/", wait_until="load")
    shot(pg, "en-home-top")
    zone(pg, 1700)
    shot(pg, "en-home-mid")
    h = pg.evaluate("document.body.scrollHeight")
    zone(pg, max(0, h - 900))
    shot(pg, "en-home-bottom")
    # retour en haut pour la capture pleine page (composition d'ensemble)
    zone(pg, 0)
    shot(pg, "en-home-full", full=True)

    # --- héros des pages clés (vidéos réelles présentes ?) ---
    for name, path in [("en-products", "/en/products"),
                       ("en-solutions", "/en/solutions"),
                       ("en-services", "/en/services"),
                       ("en-pqc-scan", "/en/pqc-scan"),
                       ("en-contact", "/en/contact")]:
        pg.goto(BASE + path, wait_until="load")
        shot(pg, name)

    # --- FR home (parité visuelle) ---
    pg.goto(BASE + "/fr/", wait_until="load")
    shot(pg, "fr-home-top")

    # --- thème sombre : toggle puis re-capture home + contact ---
    pg.goto(BASE + "/en/", wait_until="load")
    pg.click("button[data-theme-toggle]")
    pg.wait_for_timeout(500)
    shot(pg, "en-home-top-dark")
    pg.goto(BASE + "/en/contact", wait_until="load")
    pg.click("button[data-theme-toggle]")
    pg.wait_for_timeout(500)
    shot(pg, "en-contact-dark")

    # --- mobile 390×844 (mur 105 : sw==cw, pas d'overflow) ---
    m = b.new_page(viewport=MOBILE)
    for name, path in [("en-home-m", "/en/"),
                       ("en-products-m", "/en/products"),
                       ("fr-home-m", "/fr/")]:
        m.goto(BASE + path, wait_until="load")
        shot(m, name)
    sw_cw = m.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
    json.dump({"mobile_sw_cw": sw_cw}, open(OUT + "/../mobile_facts.json", "w"))

    b.close()

print("DONE — captures dans", OUT)
