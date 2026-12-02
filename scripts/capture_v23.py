#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""capture_v23.py — captures 1920x1040 des pages clés v23 (protocole réplication §8).
Scroll par ancre de section (robuste), chemins .html (serveur statique)."""
import os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "qa", "v23")
os.makedirs(OUT, exist_ok=True)

# (name, path, scroll-to selector or None for top)
SHOTS = [
    ("home-hero",      "/en/index.html",          None),
    ("home-vision",    "/en/index.html",          ".vision-sec"),
    ("home-join",      "/en/index.html",          ".join-band"),
    ("home-contact",   "/en/index.html",          ".cta-band"),
    ("capabilities",   "/en/products.html",       None),
    ("products-rail",  "/en/products.html",       ".rail-sec"),
    ("autonomy",       "/en/solutions.html",      None),
    ("blog",           "/en/blog.html",           None),
]

def main():
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": 1920, "height": 1040})
        pg = ctx.new_page()
        for name, path, sel in SHOTS:
            pg.goto(BASE + path, wait_until="networkidle", timeout=30000)
            pg.wait_for_timeout(600)
            if sel:
                pg.evaluate("""(sel) => {
                  const el = document.querySelector(sel);
                  if (el) window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - 74);
                }""", sel)
                pg.wait_for_timeout(500)
            pg.screenshot(path=os.path.join(OUT, name + ".png"))
            print("shot", name)
        b.close()

if __name__ == "__main__":
    main()
