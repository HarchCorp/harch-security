#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""capture_88.py — Chantier 88 (WALL 4) : captures des familles reconstruites.

Full-page screenshots (desktop 1280 + mobile 375) des pages
représentatives de chaque famille reconstruite, EN + FR. Les captures
vivent dans qa/chantier88/captures/ ; l'inspection visuelle (VLM-equivalent)
se fait sur ces fichiers.
"""
import os
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8088"
OUT = "qa/chantier88/captures"

SHOTS = [
    # (slug, path, states) — states: JS interactions to fire before shooting
    ("sol-mech-en", "/en/solutions/ransomware-defense", ["act2"]),
    ("sol-mech-fr", "/fr/solutions/ransomware-defense", ["act2"]),
    ("sol-wizard-en", "/en/solutions", ["wizard"]),
    ("ind-chain-en", "/en/industries/healthcare", ["step4"]),
    ("ind-chain-fr", "/fr/industries/healthcare", ["step4"]),
    ("ind-rank-en", "/en/industries", ["rank"]),
    ("svc-canvas-en", "/en/services/incident-response", ["step3"]),
    ("svc-canvas-fr", "/fr/services/incident-response", ["step3"]),
    ("blog-toc-en", "/en/blog/ransomware-defense-fundamentals", ["toc2"]),
    ("prod-sheet-en", "/en/products/edr", ["sort"]),
    ("prod-sheet-fr", "/fr/products/edr", []),
    ("pqc-quad-en", "/en/pqc", []),
    ("about-tl-en", "/en/about", []),
    ("contact-recap-en", "/en/contact", ["fillform"]),
]

VIEWPORTS = [("d", {"viewport": {"width": 1280, "height": 800}}),
             ("m", {"viewport": {"width": 375, "height": 812}, "is_mobile": True,
                    "device_scale_factor": 2})]


def fire(page, state):
    try:
        if state == "act2":
            page.locator("[data-f88-step]").nth(1).click()
        elif state == "step4":
            page.locator("[data-f88-step]").nth(3).click()
        elif state == "step3":
            page.locator("[data-f88-step]").nth(2).click()
        elif state == "rank":
            page.click('[data-f88-rank-btn="vol"]')
        elif state == "wizard":
            page.locator(".v26-opt").nth(1).click()
        elif state == "toc2":
            page.locator("[data-f88-toc] a").nth(1).click()
        elif state == "sort":
            th = page.locator("[data-v26-table] th[data-v26-sort]").first
            th.scroll_into_view_if_needed()
            th.click()
        elif state == "fillform":
            page.fill("#cf-name", "Capture Person")
            page.fill("#cf-mail", "capture@example.com")
            page.click("[data-cform-submit]")
            page.wait_for_timeout(200)
            page.fill("#cf-msg", "We need a PQC exposure assessment before the 2030 deadline.")
            page.check("#cf-ok")
            page.click("[data-cform-submit]")
        page.wait_for_timeout(300)
    except Exception:
        pass


def main():
    os.makedirs(OUT, exist_ok=True)
    n = 0
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for slug, path, states in SHOTS:
            for vp_tag, vp in VIEWPORTS:
                ctx = browser.new_context(**vp)
                page = ctx.new_page()
                page.goto(BASE + path, wait_until="load")
                page.wait_for_timeout(400)
                for st in states:
                    fire(page, st)
                f = os.path.join(OUT, "%s-%s.png" % (slug, vp_tag))
                page.screenshot(path=f, full_page=False)
                n += 1
                ctx.close()
        browser.close()
    print("captures: %d fichiers dans %s" % (n, OUT))


if __name__ == "__main__":
    main()
