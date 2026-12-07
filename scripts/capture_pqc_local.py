#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Capture locale du centre de connaissances PQC (reconstruction chantier 54).

Capture le hub + pages clés en 1440 et 390 px contre le serveur statique
local, pour vérification visuelle avant commit (protocole chantier 54).
Usage: python3 scripts/capture_pqc_local.py [base_url]
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8088"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "chantier54-rec", "capture")
os.makedirs(OUT, exist_ok=True)

PAGES = ["/en/pqc", "/fr/pqc", "/en/pqc/standards", "/en/pqc/tutorial",
         "/en/pqc/faq", "/fr/pqc/healthcare", "/en/pqc/cloud", "/en/pqc/timeline"]

results = {}
with sync_playwright() as p:
    browser = p.chromium.launch()
    for width, tag in ((1440, "1440"), (390, "390")):
        ctx = browser.new_context(viewport={"width": width, "height": 900},
                                  device_scale_factor=1)
        page = ctx.new_page()
        for path in PAGES:
            page.goto(BASE + path, wait_until="networkidle")
            # filet de sécurité stagger 2.4s de main.js + forçage des révélations
            page.wait_for_timeout(3000)
            page.evaluate("""() => {
                document.querySelectorAll('.reveal, .will-fade, .grid.cards').forEach(e => e.classList.add('is-in'));
            }""")
            page.wait_for_timeout(400)
            name = path.strip("/").replace("/", "-") + "-" + tag + ".png"
            page.screenshot(path=os.path.join(OUT, name), full_page=True)
            results[name] = {"url": path, "w": width}
        ctx.close()
    browser.close()

with open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=1)
print("captured:", len(results), "-> ", OUT)
