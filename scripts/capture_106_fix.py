#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 106 — re-captures des zones corrigées (protocole 105 « boucle VLM
après fix ») : héros avec le scrim renforcé (EN/FR, sombre, mobile), et le
formulaire du scan (textarea « parc » désormais caché sous l'onglet simple)."""
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/harch-security/qa/chantier106/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = {"width": 1600, "height": 900}
MOBILE = {"width": 390, "height": 844}


def shot(pg, name):
    pg.wait_for_timeout(1300)
    pg.screenshot(path="%s/%s.png" % (OUT, name))
    print("capture:", name)


with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport=DESKTOP)

    pg.goto(BASE + "/en/", wait_until="load")
    shot(pg, "fix-en-home-top")
    pg.click("button[data-theme-toggle]")
    pg.wait_for_timeout(500)
    shot(pg, "fix-en-home-top-dark")

    pg.goto(BASE + "/fr/", wait_until="load")
    shot(pg, "fix-fr-home-top")

    pg.goto(BASE + "/en/products", wait_until="load")
    shot(pg, "fix-en-products")

    pg.goto(BASE + "/en/pqc-scan", wait_until="load")
    shot(pg, "fix-en-pqc-scan")

    # to-top désormais vivant : scroll 800px puis capture (desktop)
    pg.goto(BASE + "/en/", wait_until="load")
    pg.evaluate("window.scrollTo(0, 800)")
    pg.wait_for_timeout(700)
    shot(pg, "fix-to-top")

    m = b.new_page(viewport=MOBILE)
    m.goto(BASE + "/en/", wait_until="load")
    shot(m, "fix-en-home-m")
    m.goto(BASE + "/fr/", wait_until="load")
    shot(m, "fix-fr-home-m")

    b.close()

print("DONE")
