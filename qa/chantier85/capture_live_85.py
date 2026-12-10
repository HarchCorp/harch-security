#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""capture_live_85.py — clôture terrain (chantier 85) : captures du site
DÉPLOYÉ (harchsecurity.tech, commit 251aca2) — états interactifs M3/M1,
desktop + mobile. La preuve que production sert l'expérience interactive 85."""
from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/ecosystem/harch-security/qa/chantier85/live"


def center_on(pg, sel, offset=160):
    pg.evaluate(
        "([sel, off]) => {const e = document.querySelector(sel); if (e)"
        " window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - off);}",
        [sel, offset])
    pg.wait_for_timeout(600)


def main():
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": 1920, "height": 1040})
        pg = ctx.new_page()
        pg.goto(BASE + "/en/platform/", wait_until="networkidle", timeout=60000)
        pg.wait_for_timeout(2000)

        # live 01 — M3 dérive (dot 4)
        center_on(pg, '[data-module="m3"]')
        pg.locator('[data-m3-dot="3"]').dispatch_event("click")
        pg.wait_for_timeout(700)
        pg.screenshot(path=OUT + "/live-01-m3-drift.png")
        print("capture: live-01-m3-drift")

        # live 02 — M1 filtré quantum-exposed + rsa
        center_on(pg, '[data-module="m1"]')
        pg.locator('[data-m1-cls="quantum-exposed"]').dispatch_event("click")
        pg.locator("[data-m1-q]").fill("rsa")
        pg.wait_for_timeout(600)
        pg.screenshot(path=OUT + "/live-02-m1-filtered.png")
        print("capture: live-02-m1-filtered")
        ctx.close()

        ctxm = b.new_context(viewport={"width": 375, "height": 812},
                             is_mobile=True, has_touch=True,
                             device_scale_factor=2)
        pgm = ctxm.new_page()
        pgm.goto(BASE + "/en/platform/", wait_until="networkidle", timeout=60000)
        pgm.wait_for_timeout(2000)
        center_on(pgm, '[data-module="m3"]', 100)
        pgm.locator('[data-m3-dot="3"]').dispatch_event("click")
        pgm.wait_for_timeout(700)
        JS = ("() => {const q = String.fromCharCode(39); const s = "
              "document.querySelector('[data-module=' + q + 'm3' + q + '] "
              "[data-m3-stage]:not([hidden])'); if (s) window.scrollTo(0, "
              "s.getBoundingClientRect().top + window.scrollY - 120);}")
        pgm.evaluate(JS)
        pgm.wait_for_timeout(600)
        pgm.screenshot(path=OUT + "/live-03-m3-drift-mobile.png")
        print("capture: live-03-m3-drift-mobile")
        # overflow mobile en production
        ov = pgm.evaluate(
            "document.documentElement.scrollWidth - "
            "document.documentElement.clientWidth")
        print("overflow mobile live:", ov, "px")
        ctxm.close()
        b.close()


if __name__ == "__main__":
    main()
