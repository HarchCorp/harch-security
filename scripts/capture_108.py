#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 108 — évaluation globale, AXE COHÉRENCE VISUELLE : captures.

Une capture de viewport par famille de pages (header + hero), plus une
capture mi-page pour les familles riches, des sondes FR, mobile 390 et
thème sombre. Sortie : qa/chantier108/captures/.

Usage : python3 scripts/capture_108.py   (serveur 8088 requis)
"""
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/harch-security/qa/chantier108/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = {"width": 1600, "height": 900}
MOBILE = {"width": 390, "height": 844}

# (nom, chemin, scroll supplémentaire en px)
SHOTS = [
    ("en-home", "/en/", 0),
    ("en-home-mid", "/en/", 1600),
    ("en-products", "/en/products", 0),
    ("en-products-mid", "/en/products", 1400),
    ("en-product-xdr", "/en/products/xdr", 0),
    ("en-product-xdr-mid", "/en/products/xdr", 1200),
    ("en-solutions", "/en/solutions", 0),
    ("en-services", "/en/services", 0),
    ("en-services-mid", "/en/services", 1300),
    ("en-industries", "/en/industries", 0),
    ("en-blog", "/en/blog", 0),
    ("en-blog-article", "/en/blog/nist-ir-8547-what-changes", 0),
    ("en-blog-article-mid", "/en/blog/nist-ir-8547-what-changes", 1100),
    ("en-glossary", "/en/resources/glossary", 0),
    ("en-resources", "/en/resources", 0),
    ("en-platform", "/en/platform", 0),
    ("en-platform-mid", "/en/platform", 1800),
    ("en-method", "/en/method", 0),
    ("en-method-mid", "/en/method", 1400),
    ("en-proof", "/en/proof", 0),
    ("en-pricing", "/en/pricing", 0),
    ("en-pricing-mid", "/en/pricing", 1200),
    ("en-contact", "/en/contact", 0),
    ("en-about", "/en/about", 0),
    ("en-careers", "/en/careers", 0),
    ("en-newsroom", "/en/newsroom", 0),
    ("en-compliance", "/en/compliance", 0),
    ("en-crypto-intelligence", "/en/crypto-intelligence", 0),
    ("en-pqc", "/en/pqc", 0),
    ("en-pqc-roadmap", "/en/pqc/roadmap", 0),
    ("en-pqc-scan", "/en/pqc-scan", 0),
    ("en-pqc-assessment", "/en/pqc-assessment", 0),
    ("en-get-started", "/en/get-started", 0),
    ("en-partners", "/en/partners", 0),
    ("en-support", "/en/support", 0),
    ("en-privacy", "/en/privacy", 0),
    ("en-terms", "/en/terms", 0),
    ("fr-home", "/fr/", 0),
    ("fr-products", "/fr/products", 0),
    ("fr-blog-article", "/fr/blog/nist-ir-8547-what-changes", 0),
    ("fr-contact", "/fr/contact", 0),
    ("fr-services", "/fr/services", 0),
    ("m-products", "/en/products", 0),
    ("m-blog-article", "/en/blog/nist-ir-8547-what-changes", 0),
    ("m-contact", "/en/contact", 0),
    ("m-platform", "/en/platform", 0),
    ("m-glossary", "/en/resources/glossary", 0),
    ("m-pricing", "/en/pricing", 0),
]

DARK = [("en-home-dark", "/en/", 0), ("en-products-dark", "/en/products", 0),
        ("en-pricing-dark", "/en/pricing", 0), ("en-contact-dark", "/en/contact", 0)]


def shoot(b, name, path, scroll, dark=False, mobile=False):
    ctx = b.new_context(viewport=MOBILE if mobile else DESKTOP)
    pg = ctx.new_page()
    pg.goto(BASE + path, wait_until="load")
    if dark:
        pg.evaluate("localStorage.setItem('harch-theme','dark'); document.documentElement.setAttribute('data-theme','dark')")
    pg.wait_for_timeout(700 if not dark else 1100)
    if scroll:
        pg.evaluate("window.scrollTo(0, %d)" % scroll)
        pg.wait_for_timeout(500)
    pg.screenshot(path="%s/%s.png" % (OUT, name))
    ctx.close()
    print("capture:", name)


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, path, scroll in SHOTS:
            shoot(b, name, path, scroll, mobile=name.startswith("m-"))
        for name, path, scroll in DARK:
            shoot(b, name, path, scroll, dark=True)
        b.close()
    print("→ %s (%d captures)" % (OUT, len(SHOTS) + len(DARK)))


if __name__ == "__main__":
    main()
