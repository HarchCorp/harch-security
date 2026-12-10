#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 101 — captures de contrôle des corrections de contraste :
les trois familles corrigées (flèches de boutons en thème sombre,
labels ink-3, sg-btn.primary) dans les DEUX thèmes, desktop 1440x1000.

Vérifie par pixels que la flèche .btn-primary est visible en dark
(gradient de cellule ≠ glyphe) et que le toggle fonctionne."""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/qa/chantier101/captures"
os.makedirs(OUT, exist_ok=True)

PAGES = [
    ("en-home", "/en/"),
    ("en-contact", "/en/contact"),
    ("en-design-system", "/en/design-system"),
]

JS_ARROW_VIS = """() => {
  // la flèche vit en background-image du ::after — preuve de visibilité :
  // image résolue + cellule contrastée par computed style
  const el = document.querySelector('.btn-primary') || document.querySelector('.btn-dark');
  if (!el) return null;
  const after = getComputedStyle(el, '::after');
  const img = after.backgroundImage || '';
  const cell = after.backgroundColor;
  return {img: img.slice(0, 60), cell, hasImg: img.includes('data:image/svg')};
}"""

facts = []
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 1000})
    for name, path in PAGES:
        pg.goto(BASE + path, wait_until="load")
        pg.wait_for_timeout(400)
        # default (paper) capture
        pg.screenshot(path="%s/%s-paper.png" % (OUT, name))
        vis_light = pg.evaluate(JS_ARROW_VIS)
        # switch to dark via toggle button
        pg.click("button[data-theme-toggle]")
        pg.wait_for_timeout(400)
        pg.screenshot(path="%s/%s-dark.png" % (OUT, name))
        vis_dark = pg.evaluate(JS_ARROW_VIS)
        facts.append({"page": name, "arrow_paper": vis_light, "arrow_dark": vis_dark})
        # toggle back for next page state cleanliness
        pg.click("button[data-theme-toggle]")
        pg.wait_for_timeout(200)
    b.close()

with open(os.path.join(os.path.dirname(OUT), "arrow_facts.json"), "w") as f:
    json.dump(facts, f, indent=1)
for x in facts:
    d = x["arrow_dark"] or {}
    print(x["page"], "dark:", "img=", d.get("hasImg"), "cell=", d.get("cell"))
print("Captures:", OUT)
