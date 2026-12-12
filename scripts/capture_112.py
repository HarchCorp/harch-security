#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 112 — captures QA : pages porteuses de média + familles
représentatives, 3 viewports (desktop/tablette/mobile), erreurs console
collectées, chargement vidéo sondé. Sortie : qa/chantier112/evidence/captures/
"""
import json, os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/harch-security/qa/chantier112/evidence/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = {"width": 1600, "height": 900}
TABLET = {"width": 834, "height": 1112}
MOBILE = {"width": 390, "height": 844}

SHOTS = [
    # (nom, chemin, viewport, scroll)
    ("d-en-home", "/en/", DESKTOP, 0),
    ("d-en-home-band", "/en/", DESKTOP, 4800),
    ("d-fr-home", "/fr/", DESKTOP, 0),
    ("d-en-platform", "/en/platform.html", DESKTOP, 0),
    ("d-en-crypto-intel", "/en/crypto-intelligence.html", DESKTOP, 0),
    ("d-en-about", "/en/about.html", DESKTOP, 0),
    ("d-en-careers", "/en/careers.html", DESKTOP, 0),
    ("d-en-industry-energy", "/en/industries/energy-utilities.html", DESKTOP, 0),
    ("d-fr-industry-finance", "/fr/industries/financial-services.html", DESKTOP, 0),
    ("d-en-industry-retail", "/en/industries/retail-ecommerce.html", DESKTOP, 0),
    ("d-en-glossary-zt", "/en/resources/glossary/zero-trust.html", DESKTOP, 0),
    ("d-fr-glossary-siem", "/fr/resources/glossary/siem.html", DESKTOP, 0),
    ("d-en-blog", "/en/blog.html", DESKTOP, 0),
    ("d-en-blog-article", "/en/blog/nist-ir-8547-what-changes.html", DESKTOP, 0),
    ("d-fr-blog-article", "/fr/blog/morocco-09-08-personal-data-security.html", DESKTOP, 0),
    ("d-en-media-credits", "/en/media-credits.html", DESKTOP, 0),
    ("d-fr-media-credits", "/fr/media-credits.html", DESKTOP, 900),
    ("t-en-home", "/en/", TABLET, 0),
    ("t-en-platform", "/en/platform.html", TABLET, 0),
    ("m-en-home", "/en/", MOBILE, 0),
    ("m-en-industry-energy", "/en/industries/energy-utilities.html", MOBILE, 0),
    ("m-en-blog-article", "/en/blog/nist-ir-8547-what-changes.html", MOBILE, 0),
    ("m-en-media-credits", "/en/media-credits.html", MOBILE, 0),
    ("m-en-about", "/en/about.html", MOBILE, 0),
]

report = {"console_errors": [], "pages": {}}

with sync_playwright() as p:
    b = p.chromium.launch()
    for name, path, vp, scroll in SHOTS:
        pg = b.new_page(viewport=vp)
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        try:
            pg.goto(BASE + path, wait_until="networkidle", timeout=45000)
        except Exception as e:
            report["pages"][name] = {"url": path, "goto_timeout": str(e)[:80]}
        pg.wait_for_timeout(700)
        if scroll:
            pg.evaluate("window.scrollTo(0, %d)" % scroll)
            pg.wait_for_timeout(900)
        pg.screenshot(path=os.path.join(OUT, name + ".jpg"),
                      type="jpeg", quality=70)
        report["pages"][name] = {"url": path, "console_errors": errs[:4]}
        report["console_errors"].extend(["%s: %s" % (name, e) for e in errs])
        print("%-24s %s  erreurs console: %d" % (name, path, len(errs)), flush=True)
        pg.close()

    # — sonde vidéo du hero : l'élément <video> charge et progresse —
    pg = b.new_page(viewport=DESKTOP)
    pg.goto(BASE + "/en/", wait_until="networkidle", timeout=45000)
    vid = pg.query_selector("video[data-ambient]")
    if vid:
        state = pg.evaluate("""() => { const v = document.querySelector('video[data-ambient]');
            return {src: v.currentSrc || v.querySelector('source')?.src, ready: v.readyState,
                    t: v.currentTime, w: v.videoWidth, h: v.videoHeight}; }""")
        report["hero_video"] = state
        print("hero video:", state, flush=True)
    else:
        report["hero_video"] = None
    pg.close()
    b.close()

json.dump(report, open(os.path.join(OUT, "capture-report.json"), "w"),
          indent=1, ensure_ascii=False)
total_err = len(report["console_errors"])
print("\nCAPTURES: %d | erreurs console totales: %d" % (len(SHOTS), total_err))
