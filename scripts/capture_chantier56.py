#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Capture locale — chantier 56 : le logo « Lattice-Dots H » (neuf points).

Capture le nouveau logo dans ses contextes réels avant commit :
  - nav (1440 + 390), zoom nav x4 (le H doit se lire par la lumière),
  - footer, vision-mark, cta-band,
  - le favicon rendu en 128 px (dark) et une pastille claire (light) —
    le SVG currentColor doit marcher sur les deux fonds.

Usage: python3 scripts/capture_chantier56.py [base_url]
"""
import os
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8088"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "chantier56", "capture")
os.makedirs(OUT, exist_ok=True)

def reveal(page):
    page.evaluate("""() => {
        document.querySelectorAll('.reveal, .will-fade, .grid.cards').forEach(e => e.classList.add('is-in'));
    }""")

with sync_playwright() as p:
    browser = p.chromium.launch()

    # --- nav + footer, 1440 et 390 ------------------------------------
    for width, tag in ((1440, "1440"), (390, "390")):
        ctx = browser.new_context(viewport={"width": width, "height": 900},
                                  device_scale_factor=2)
        page = ctx.new_page()
        page.goto(BASE + "/en/", wait_until="networkidle")
        page.wait_for_timeout(2600)
        reveal(page)
        page.wait_for_timeout(400)
        # nav seule
        page.locator(".header-in").screenshot(
            path=os.path.join(OUT, "nav-%s.png" % tag))
        # footer seul (bas de page)
        page.locator(".footer").first.screenshot(
            path=os.path.join(OUT, "footer-%s.png" % tag))
        # page entière pour contexte
        page.screenshot(path=os.path.join(OUT, "home-en-%s.png" % tag),
                        full_page=True)
        ctx.close()

    # --- zoom nav x4 : la lisibilité du H à la lumière ------------------
    ctx = browser.new_context(viewport={"width": 1440, "height": 400},
                              device_scale_factor=4)
    page = ctx.new_page()
    page.goto(BASE + "/en/", wait_until="networkidle")
    page.wait_for_timeout(2600)
    reveal(page)
    page.wait_for_timeout(400)
    page.locator(".brand").screenshot(path=os.path.join(OUT, "brand-zoom.png"))
    # vision-mark (page About, contexte clair)
    page.goto(BASE + "/en/company/about", wait_until="networkidle")
    page.wait_for_timeout(2600)
    reveal(page)
    page.wait_for_timeout(400)
    vm = page.locator(".vision-mark")
    if vm.count():
        vm.first.screenshot(path=os.path.join(OUT, "vision-mark.png"))
    ctx.close()

    # --- favicon (fond sombre du SVG) + pastille light ------------------
    # favicon.svg rendu en data-URI : fond propre #0c0c0c du fichier
    import base64
    svg = open(os.path.join(ROOT, "site", "src", "harch", "assets",
                            "favicon.svg"), "rb").read()
    b64 = base64.b64encode(svg).decode()
    ctx = browser.new_context(viewport={"width": 400, "height": 300},
                              device_scale_factor=1)
    page = ctx.new_page()
    # dark : le carrelage du favicon tel quel, x4
    page.set_content("""<body style="margin:0;background:#0c0c0c;display:flex;
        align-items:center;justify-content:center;height:300px">
        <img src="data:image/svg+xml;base64,%s" style="width:128px;height:128px">
        </body>""" % b64)
    page.wait_for_timeout(300)
    page.screenshot(path=os.path.join(OUT, "favicon-dark.png"))
    # light : le SVG de la marque sur fond clair (currentColor = encre)
    logo_svg = open(os.path.join(ROOT, "dist", "favicon.svg"), "rb").read()
    # reconstruit depuis logo_svg() : on extrait le SVG inline de la nav
    page.goto(BASE + "/en/", wait_until="networkidle")
    inline = page.evaluate("""() => {
        const s = document.querySelector('.brand svg');
        return s ? s.outerHTML : '';
    }""")
    if inline:
        b64i = base64.b64encode(inline.encode()).decode()
        page.set_content("""<body style="margin:0;background:#f6f4ef;display:flex;
            align-items:center;justify-content:center;height:300px">
            <div style="color:#141311;width:128px;height:128px">
            <svg viewBox="0 0 32 32" style="width:128px;height:128px"
             xmlns="http://www.w3.org/2000/svg">%s</svg></div>
            </body>""" % inline.replace('<svg class="logo-mark sig-mark" viewBox="0 0 32 32" fill="none" aria-hidden="true">', '').replace("</svg>", ""))
        page.wait_for_timeout(300)
        page.screenshot(path=os.path.join(OUT, "logo-light.png"))
    ctx.close()

    # --- animations : 3 instants de la vague ---------------------------
    ctx = browser.new_context(viewport={"width": 1440, "height": 400},
                              device_scale_factor=4)
    page = ctx.new_page()
    page.goto(BASE + "/en/", wait_until="networkidle")
    page.wait_for_timeout(2600)
    for i, t in enumerate((0, 1200, 2400)):
        page.wait_for_timeout(t if i == 0 else 1200)
        page.locator(".brand").screenshot(
            path=os.path.join(OUT, "wave-%d.png" % i))
    ctx.close()
    browser.close()

for f in sorted(os.listdir(OUT)):
    print("capturé:", f, os.path.getsize(os.path.join(OUT, f)), "bytes")
