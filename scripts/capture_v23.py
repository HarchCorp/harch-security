#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""capture_v23.py — captures 1920x1040 des pages clés v23 (protocole réplication §8).
Scroll par ancre de section, robuste aux décalages de mise en page tardive
(double scroll + attentes), chemins .html (serveur statique).
Pass 10 : products-rail pointe sur le carrousel Multi-Domain de l'accueil
(SCR-005), pas sur le hero de la page produits."""
import os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "qa", "v23")
os.makedirs(OUT, exist_ok=True)

# (name, path, scroll-to selector or None for top, scroll offset px)
SHOTS = [
    ("home-hero",      "/en/index.html",          None,          0),
    ("home-vision",    "/en/index.html",          ".vision-sec", 74),
    ("home-join",      "/en/index.html",          ".join-band",  74),
    ("home-contact",   "/en/index.html",          ".cta-band",   74),
    ("capabilities",   "/en/products.html",       None,          0),
    ("products-rail",  "/en/index.html",          ".rail-sec",   0),
    ("autonomy",       "/en/solutions.html",      None,          0),
    ("blog",           "/en/blog.html",           None,          0),
]

SCROLL_JS = """(sel, off) => {
  const el = document.querySelector(sel);
  if (el) window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - off);
}"""
SCROLL_JS_OFF = """(sel) => {
  const el = document.querySelector(sel);
  if (el) window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - %s);
}"""

def main():
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": 1920, "height": 1040})
        pg = ctx.new_page()
        for name, path, sel, off in SHOTS:
            pg.goto(BASE + path, wait_until="networkidle", timeout=30000)
            pg.wait_for_timeout(900)
            if sel:
                pg.evaluate(SCROLL_JS_OFF % off, sel)
                pg.wait_for_timeout(700)
                # second pass : les médias tardifs (vidéos/lazy) déplacent la page
                pg.evaluate(SCROLL_JS_OFF % off, sel)
                pg.wait_for_timeout(700)
            pg.screenshot(path=os.path.join(OUT, name + ".png"))
            print("shot", name)
        b.close()

if __name__ == "__main__":
    main()
