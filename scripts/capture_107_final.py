#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 107 — captures finales post-build-définitif (protocole 105/106) :
zones 1600×900 de la home EN alignées sur les SÉLECTEURS des nouvelles
sections 107 (héros+header verre, carrousel flèches/plein-cadre, vision
révélée, Our software /0.x, scène iso instruments, split 50/50, footer
pilules), FR héros, mobile 390 et thème sombre. Sorties qa/chantier107/captures."""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/harch-security/qa/chantier107/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = {"width": 1600, "height": 900}
MOBILE = {"width": 390, "height": 844}

# (nom, sélecteur d'ancrage) — la capture viewport centrée sur la section
ZONES = [
    ("en-home-top", "header.hdr"),
    ("en-home-signal", ".c93-signal"),
    ("en-home-vision", ".vision-sec"),
    ("en-home-software", ".c107-sw"),
    ("en-home-instruments", "#instruments"),
    ("en-home-more", ".c93-more"),
    ("en-home-footer", "footer"),
]


def shot(pg, name):
    pg.wait_for_timeout(1200)
    pg.screenshot(path="%s/%s.png" % (OUT, name))
    print("capture:", name)


def scroll_to_sel(pg, sel):
    """Scroll la section au haut du viewport (moins 60px de chevauchement)."""
    y = pg.evaluate(
        "() => {const el = document.querySelector(%r); if (!el) return -1;"
        "return el.getBoundingClientRect().top + window.scrollY - 60;}" % sel)
    if y < 0:
        print("  !! sélecteur introuvable:", sel)
        return
    pg.evaluate("window.scrollTo(0, %d)" % max(0, y))
    pg.wait_for_timeout(300)


with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport=DESKTOP)

    # --- EN home zones ---
    pg.goto(BASE + "/en/", wait_until="load")
    pg.wait_for_timeout(900)
    for name, sel in ZONES:
        scroll_to_sel(pg, sel)
        shot(pg, name)

    # --- EN home mobile 390 ---
    pm = b.new_page(viewport=MOBILE)
    pm.goto(BASE + "/en/", wait_until="load")
    pm.wait_for_timeout(900)
    shot(pm, "en-home-m")

    # --- FR home top + signal ---
    pg.goto(BASE + "/fr/", wait_until="load")
    pg.wait_for_timeout(900)
    shot(pg, "fr-home-top")
    scroll_to_sel(pg, ".c93-signal")
    shot(pg, "fr-home-signal")

    # --- Thème sombre : héros + carrousel ---
    pg.goto(BASE + "/en/", wait_until="load")
    pg.wait_for_timeout(600)
    pg.click("button[data-theme-toggle]")
    pg.wait_for_timeout(700)
    shot(pg, "en-home-top-dark")
    scroll_to_sel(pg, ".c93-signal")
    shot(pg, "en-home-signal-dark")

    b.close()

print("TERMINÉ — 12 captures dans", OUT)
