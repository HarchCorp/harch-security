#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""capture_avant_87.py — WALL 1 baseline: captures AVANT of the key page
universe, desktop 1920x1040 + mobile 375x812, full-page, for the audit and
the before/after protocol."""
import os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/ecosystem/harch-security/qa/chantier87/avant"
os.makedirs(OUT, exist_ok=True)

PAGES = [
    ("home", "/en/"),
    ("home-fr", "/fr/"),
    ("pqc", "/en/pqc/"),
    ("pqc-scan", "/en/pqc-scan/"),
    ("pqc-assessment", "/en/pqc-assessment/"),
    ("platform", "/en/platform/"),
    ("products", "/en/products/"),
    ("solutions", "/en/solutions/"),
    ("industries", "/en/industries/"),
    ("services", "/en/services/"),
    ("method", "/en/method/"),
    ("resources", "/en/resources/"),
    ("company-about", "/en/about/"),
    ("contact", "/en/contact/"),
    ("get-started", "/en/get-started/"),
    ("pricing", "/en/pricing/"),
    ("blog", "/en/blog/"),
    ("glossary", "/en/resources/glossary/"),
    ("product-detail", "/en/products/harch-quantum-transition/"),
    ("solution-detail", "/en/solutions/post-quantum-readiness/"),
    ("industry-detail", "/en/industries/finance/"),
    ("service-detail", "/en/services/audit/"),
    ("support", "/en/support/"),
    ("compliance", "/en/compliance/"),
]


def run(pg, suffix):
    for name, path in PAGES:
        try:
            pg.goto(BASE + path, wait_until="load", timeout=30000)
            pg.wait_for_timeout(600)
            pg.screenshot(path=os.path.join(OUT, "%s-%s.png" % (name, suffix)),
                          full_page=True)
            print("ok:", name, suffix)
        except Exception as e:
            print("FAIL:", name, suffix, str(e)[:80])


with sync_playwright() as p:
    browser = p.chromium.launch()
    pg = browser.new_page(viewport={"width": 1920, "height": 1040})
    run(pg, "d")
    pg = browser.new_page(viewport={"width": 375, "height": 812},
                          is_mobile=True, has_touch=True)
    run(pg, "m")
    browser.close()
print("DONE")
