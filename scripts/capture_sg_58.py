#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 58.8 — captures comparatives du style guide (dark/light).

Capture la page /design-system dans les deux thèmes (le toggle JS pose
data-theme) à trois largeurs (1440 desktop, 768 tablette, 390 mobile),
pleine page, vers qa/chantier58/capture/.
"""
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "qa", "chantier58", "capture")
BASE = "http://127.0.0.1:8088"

os.makedirs(OUT, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch()
    for width, name in ((1440, "desktop"), (768, "tablet"), (390, "mobile")):
        for loc in ("en",):
            page = browser.new_page(viewport={"width": width,
                                              "height": 900})
            page.goto(BASE + "/%s/design-system.html" % loc,
                      wait_until="networkidle")
            # thème dark (défaut) puis light via le toggle
            for theme in ("dark", "light"):
                page.evaluate(
                    "document.documentElement.setAttribute('data-theme','%s')"
                    % theme)
                page.wait_for_timeout(250)
                path = os.path.join(
                    OUT, "sg-%s-%s-%s.png" % (name, theme, loc))
                page.screenshot(path=path, full_page=True)
                print("capture:", os.path.basename(path),
                      os.path.getsize(path) // 1024, "Kio")
            page.close()
    browser.close()
print("captures terminées →", OUT)
