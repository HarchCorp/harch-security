#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 111 — QA navigateur du kit d'interactions v111.

Pour chaque page de la batterie :
  1. zéro erreur console / pageerror (tolérance : 0) ;
  2. comptage des SYSTÈMES d'interaction présents et actifs dans le DOM
     (objectif : ≥15 par page) ;
  3. capture desktop 1600×900 (et mobile 390 pour un sous-ensemble).

Sortie : qa/chantier111/qa111_browser.json + captures .png
"""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/harch-security/qa/chantier111/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = {"width": 1600, "height": 900}
MOBILE = {"width": 390, "height": 844}

# (nom, chemin, mobile?)
BATTERY = [
    ("home-en", "/", False),
    ("home-fr", "/fr/", False),
    ("glossary-term-en", "/en/resources/glossary/zero-trust/", True),
    ("glossary-term-fr", "/fr/resources/glossary/zero-trust/", False),
    ("glossary-crypto-fr", "/fr/resources/glossary/cbom/", False),
    ("industry-en", "/en/industries/financial-services/", True),
    ("industry-fr", "/fr/industries/energy-utilities/", False),
    ("partner-en", "/en/partners/mssp/", True),
    ("legal-privacy-en", "/en/privacy/", True),
    ("careers-en", "/en/careers/", False),
    ("trust-en", "/en/trust/", False),
    ("demo-en", "/en/demo/", False),
    ("docs-en", "/en/docs/", False),
    ("status-en", "/en/status/", False),
    ("events-en", "/en/events/", False),
    ("faq-en", "/en/faq/", False),
    ("changelog-en", "/en/changelog/", False),
    ("press-en", "/en/press/", False),
    ("leadership-en", "/en/leadership/", False),
    ("sitemap-page-en", "/en/sitemap-page/", False),
    ("blog-hub-en", "/en/blog/", True),
    ("blog-post-en", "/en/blog/nist-ir-8547-what-changes/", False),
    ("products-hub-en", "/en/products/", False),
    ("pqc-en", "/en/pqc/", False),
    ("method-en", "/en/method/", False),
    ("terms-fr", "/fr/terms/", False),
]

# Systèmes d'interaction comptés (un = présent = 1 point)
SYSTEMS = [
    ("theme-toggle", "[data-theme-toggle]"),
    ("search", "[data-search-open], .search"),
    ("nav-mega", ".nav-item[data-nav]"),
    ("mobile-drawer", ".mobile-actionbar, [data-drawer]"),
    ("advisory", ".advisory"),
    ("progress", ".progress, .scroll-progress"),
    ("back-to-top", "[data-to-top]"),
    ("v111-share", "[data-v111-share-panel] [data-v111-share-act]"),
    ("v111-help", "[data-v111-help]"),
    ("shortcut-layer", "[data-v111-help-panel] .v111-hrow"),
    ("lang-switch", "link[rel='alternate'][hreflang], .hdr-lang a, footer a[href*='/fr/'], footer a[href*='/en/']"),
    ("breadcrumb", ".breadcrumb a"),
    ("v111-toc", ".v111-toc"),
    ("v111-feedback", ".v111-fb"),
    ("v111-copy-val", "[data-v111-copy-val]"),
    ("term-tooltips", ".term-ln"),
    ("media-plate", ".media-plate"),
    ("faq", "details.faq-item"),
    ("accordion", "details.dd-disc"),
    ("counters", "[data-count]"),
    ("chips-filter", ".chip[data-filter], .chip.lib-tab, .gl-letter"),
    ("az-rail", ".glx-az-l"),
    ("pager", ".glx-pg-prev, .glx-pg-next"),
    ("lightbox-zoom", ".v111-zoom"),
    ("card-spotlight", ".card, .gl-item, .sol-card, .blog-card"),
    ("sticky-toc-f88", ".f88-toc, .rv-ln"),
    ("wizard", ".v26-wizard, .v111-wizard"),
    ("tabs", ".v26-opt, [data-tab]"),
    ("carousel", ".sig-track"),
    ("copy-chips", ".v111-copy, .chip[data-copy]"),
    ("reveal", ".reveal, .will-fade"),
    ("reading-time", ".v111-read"),
    ("print-action", "[data-v111-print], [data-v111-share-act='print']"),
]


def audit(page, path, name, do_mobile):
    errors = []
    page.on("console", lambda m: errors.append("console: " + m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
    page.goto(BASE + path, wait_until="networkidle")
    page.wait_for_timeout(600)
    # déclenche le reveal du bas de page (le kit auto-reveal force à 1,8 s)
    page.evaluate("window.scrollTo({top: document.body.scrollHeight * 0.6, behavior: 'instant'})")
    page.wait_for_timeout(2100)
    counts = page.evaluate("""() => {
      const s = %s;
      const out = {};
      for (const [k, sel] of s) {
        try { out[k] = document.querySelectorAll(sel).length; }
        catch (e) { out[k] = 0; }
      }
      return out;
    }""" % json.dumps(SYSTEMS))
    systems = {k: v for k, v in counts.items() if v and v > 0}
    score = len(systems)
    page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
    page.wait_for_timeout(300)
    page.screenshot(path="%s/%s--d.png" % (OUT, name))
    mobile_ok = None
    if do_mobile:
        page.set_viewport_size(MOBILE)
        page.wait_for_timeout(500)
        sw = page.evaluate(
            "document.documentElement.scrollWidth - document.documentElement.clientWidth")
        mobile_ok = (sw <= 1)
        page.screenshot(path="%s/%s--m.png" % (OUT, name))
        page.set_viewport_size(DESKTOP)
    return {"path": path, "systems": systems, "score": score,
            "errors": errors[:8], "mobile_no_hscroll": mobile_ok}


def main():
    results = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport=DESKTOP)
        for name, path, mob in BATTERY:
            try:
                r = audit(pg, path, name, mob)
                r["name"] = name
                results.append(r)
                print("%-22s score=%2d  errors=%d  mobile=%s" % (
                    name, r["score"], len(r["errors"]), r["mobile_no_hscroll"]))
            except Exception as e:
                print("%-22s EXCEPTION %s" % (name, e))
                results.append({"name": name, "path": path, "error": str(e)})
        b.close()
    with open("/home/z/my-project/harch-security/qa/chantier111/qa111_browser.json", "w",
              encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)
    lows = [r for r in results if r.get("score", 0) < 15]
    errs = [r for r in results if r.get("errors")]
    print("\n=== pages sous 15 interactions : %d ===" % len(lows))
    for r in lows:
        print("  %-22s score=%d" % (r["name"], r["score"]))
    print("=== pages avec erreurs console : %d ===" % len(errs))
    for r in errs:
        print("  %-22s %s" % (r["name"], r["errors"][:2]))


if __name__ == "__main__":
    main()
