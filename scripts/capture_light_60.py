#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 60.9b — captures LIGHT des 9 templates + dark de référence.

Capture chaque template représentatif en thème clair (toggle simulé par
data-theme) pleine page 1440px, et la home en dark mobile 375px (drawer).
Sortie : qa/chantier60/capture-light/ — pour revue VLM et archive.
"""
import os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "qa", "chantier60",
                   "capture-light")

PAGES = [
    ("/en/", "home"),
    ("/en/services", "services"),
    ("/en/method", "method"),
    ("/en/blog", "blog"),
    ("/en/crypto-intelligence", "lexique"),
    ("/en/products", "products"),
    ("/en/contact", "contact"),
    ("/en/get-started", "get-started"),
    ("/en/pricing", "pricing"),
    ("/fr/", "home-fr"),
]

FREEZE = """() => {
  document.querySelectorAll('video').forEach(v => {
    try { v.pause(); v.currentTime = 0.1; } catch(e) {}
  });
  if (window.__aurora) window.__aurora.stop && window.__aurora.stop();
}"""


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        for path, name in PAGES:
            pg.goto(BASE + path, wait_until="networkidle")
            pg.evaluate("document.documentElement.setAttribute"
                        "('data-theme','light')")
            pg.wait_for_timeout(300)
            pg.add_style_tag(content="*,*::before,*::after{animation:none"
                                     " !important;transition:none !important}")
            pg.evaluate(FREEZE)
            pg.wait_for_timeout(200)
            f = os.path.join(OUT, "light-%s.png" % name)
            pg.screenshot(path=f, full_page=True)
            print("capture:", os.path.basename(f),
                  os.path.getsize(f) // 1024, "Kio")
        # home dark mobile (drawer fermé — l'ouverture est testée en 60.7)
        m = b.new_page(viewport={"width": 375, "height": 700})
        m.goto(BASE + "/en/", wait_until="networkidle")
        m.add_style_tag(content="*,*::before,*::after{animation:none"
                                " !important;transition:none !important}")
        m.evaluate(FREEZE)
        m.wait_for_timeout(200)
        m.screenshot(path=os.path.join(OUT, "dark-home-mobile.png"))
        # home light mobile
        m.evaluate("document.documentElement.setAttribute"
                   "('data-theme','light')")
        m.wait_for_timeout(250)
        m.screenshot(path=os.path.join(OUT, "light-home-mobile.png"))
        print("captures mobile OK")
        b.close()


if __name__ == "__main__":
    main()
