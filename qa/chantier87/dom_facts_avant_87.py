#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dom_facts_avant_87.py — WALL 1 : faits DOM mesurés sur les pages clés,
desktop ET mobile — scrollWidth (débordement), hauteur du document, nombre
de cards visibles dans le MAIN (hors nav), présence des formulaires.
Le VLM allègue des zones vides : ces faits arbitrèrent."""
import json
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
PAGES = [
    ("home", "/en/"), ("home-fr", "/fr/"), ("pqc", "/en/pqc/"),
    ("pqc-scan", "/en/pqc-scan/"), ("pqc-assessment", "/en/pqc-assessment/"),
    ("platform", "/en/platform/"), ("products", "/en/products/"),
    ("solutions", "/en/solutions/"), ("industries", "/en/industries/"),
    ("services", "/en/services/"), ("method", "/en/method/"),
    ("resources", "/en/resources/"), ("about", "/en/about/"),
    ("contact", "/en/contact/"), ("get-started", "/en/get-started/"),
    ("pricing", "/en/pricing/"), ("blog", "/en/blog/"),
    ("glossary", "/en/resources/glossary/"),
    ("solution-detail", "/en/solutions/post-quantum-readiness/"),
    ("industry-detail", "/en/industries/finance/"),
    ("service-detail", "/en/services/audit/"),
    ("product-detail", "/en/products/harch-quantum-transition/"),
]

JS = """() => {
  const main = document.querySelector('main') || document.body;
  const cards = main.querySelectorAll('.card, .link-card, .cardd, [class*="card"]').length;
  const sections = main.querySelectorAll('section').length;
  const forms = document.querySelectorAll('form').length;
  const inputs = document.querySelectorAll('input[type=text],input[type=email],input[type=url]').length;
  const imgs = main.querySelectorAll('img').length;
  const links = main.querySelectorAll('a').length;
  return {
    scrollWidth: document.documentElement.scrollWidth,
    clientWidth: document.documentElement.clientWidth,
    docHeight: document.documentElement.scrollHeight,
    bodyText: main.innerText.trim().length,
    cards, sections, forms, inputs, imgs, links,
  };
}"""

facts = {"desktop": {}, "mobile": {}}
with sync_playwright() as p:
    b = p.chromium.launch()
    for label, vp in (("desktop", {"width": 1920, "height": 1040}),
                      ("mobile", {"width": 375, "height": 812,
                                  "is_mobile": True, "has_touch": True})):
        pg = b.new_page(viewport=vp, **({"is_mobile": True, "has_touch": True}
                                        if label == "mobile" else {}))
        for name, path in PAGES:
            try:
                pg.goto(BASE + path, wait_until="load", timeout=30000)
                pg.wait_for_timeout(300)
                d = pg.evaluate(JS)
                d["overflow"] = d["scrollWidth"] - d["clientWidth"]
                facts[label][name] = d
                flag = " ⚠ OVERFLOW %dpx" % d["overflow"] if d["overflow"] > 0 else ""
                print("%-18s %-8s h=%6d cards=%3d sec=%2d text=%6d%s" %
                      (name, label, d["docHeight"], d["cards"], d["sections"],
                       d["bodyText"], flag))
            except Exception as e:
                facts[label][name] = {"error": str(e)[:100]}
                print("FAIL", name, label)
        pg.close()
    b.close()
json.dump(facts, open("/home/z/my-project/ecosystem/harch-security/qa/chantier87/dom_facts_avant.json", "w"), indent=1)
print("saved dom_facts_avant.json")
