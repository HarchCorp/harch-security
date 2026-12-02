#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""qa_v22_layout.py — contrôle layout programmatique (protocole v22 §6) :
débordement horizontal à 375px, présence du logo Signal, vidéo de scène,
data-scène par page, h1 unique."""
import sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
PAGES = [
    "/en/", "/fr/", "/en/products", "/en/products/network-security",
    "/en/products/ngfw", "/en/solutions", "/en/solutions/zero-trust-transformation",
    "/en/services", "/en/services/incident-response", "/en/industries",
    "/en/industries/financial-services", "/en/resources", "/en/partners",
    "/en/pricing", "/en/contact", "/en/get-started", "/en/blog",
    "/en/resources/glossary", "/en/privacy", "/en/terms",
]

def main():
    fails = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for vw, vh, tag in [(375, 812, "375px"), (1440, 900, "1440px")]:
            ctx = browser.new_context(viewport={"width": vw, "height": vh})
            page = ctx.new_page()
            for path in PAGES:
                try:
                    page.goto(BASE + path, wait_until="networkidle", timeout=20000)
                except Exception as e:
                    fails.append("%s %s LOAD %s" % (tag, path, str(e).split("\n")[0]))
                    continue
                ov = page.evaluate(
                    "document.documentElement.scrollWidth - document.documentElement.clientWidth")
                if ov > 1:
                    fails.append("%s %s OVERFLOW %dpx" % (tag, path, ov))
                if tag == "1440px":
                    n_h1 = page.evaluate("document.querySelectorAll('h1').length")
                    n_logo = page.evaluate("document.querySelectorAll('.sig-mark').length")
                    has_video = page.evaluate("!!document.querySelector('.ambient-video video')")
                    scene = page.evaluate("document.body.dataset.scene || 'none'")
                    vid_src = page.evaluate(
                        "(document.querySelector('.ambient-video video source')||{}).src || '-'")
                    vid_ok = ("/assets/video/ambient-" + scene + ".mp4") in str(vid_src) if has_video else False
                    if n_h1 != 1: fails.append("1440px %s H1=%d" % (path, n_h1))
                    if n_logo < 1: fails.append("1440px %s LOGO=%d" % (path, n_logo))
                    if not vid_ok: fails.append("1440px %s VIDEO scene=%s src=%s" % (path, scene, vid_src))
            ctx.close()
        browser.close()
    if fails:
        print("ÉCHECS (%d):" % len(fails))
        for f in fails: print("  -", f)
        sys.exit(1)
    print("LAYOUT OK — %d pages × 2 viewports : zéro débordement, h1 unique, logo Signal présent, vidéo de scène correcte." % len(PAGES))

if __name__ == "__main__":
    main()
