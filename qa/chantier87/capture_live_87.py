#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""capture_live_87.py — WALL 5 terrain : captures + faits live du site
DÉPLOYÉ (harchsecurity.tech), miroir du protocole 85."""
import json
import os
from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/ecosystem/harch-security/qa/chantier87/live"
os.makedirs(OUT, exist_ok=True)

FACTS = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1040})
    # 1 — home : terminal vivant présent + joué
    pg.goto(BASE + "/en/", wait_until="load", timeout=45000)
    pg.wait_for_timeout(3800)
    FACTS["home_term_state"] = pg.evaluate(
        "document.querySelector('[data-v26-term]') && document.querySelector('[data-v26-term]').getAttribute('data-v26-state')")
    FACTS["home_term_lines"] = pg.evaluate("document.querySelectorAll('.v26-term__l').length")
    pg.screenshot(path=os.path.join(OUT, "live-01-home-terminal.png"))
    # 2 — facts band + chain
    pg.evaluate("document.querySelector('.v26-facts').scrollIntoView()")
    pg.wait_for_timeout(500)
    FACTS["facts_band_cells"] = pg.evaluate("document.querySelectorAll('.v26-facts__cell').length")
    FACTS["chron_steps"] = pg.evaluate("document.querySelectorAll('.v26-chron-step').length")
    pg.screenshot(path=os.path.join(OUT, "live-02-facts.png"))
    # 3 — instruments hall + figures
    pg.evaluate("document.querySelector('#instruments').scrollIntoView()")
    pg.wait_for_timeout(500)
    FACTS["hall_panels"] = pg.evaluate("document.querySelectorAll('.v26-panel').length")
    FACTS["viz_exposure"] = pg.evaluate("document.querySelectorAll('.viz--exposure, .viz').length")
    pg.screenshot(path=os.path.join(OUT, "live-03-hall.png"))
    # 4 — proof page
    pg.goto(BASE + "/en/proof/", wait_until="load", timeout=45000)
    pg.wait_for_timeout(500)
    FACTS["proof_pins"] = pg.evaluate("document.querySelectorAll('#pinned tbody tr').length")
    FACTS["proof_sha_visible"] = pg.evaluate("[...document.querySelectorAll('#pinned tbody code')].map(c=>c.textContent.slice(0,8)).slice(0,5)")
    pg.screenshot(path=os.path.join(OUT, "live-04-proof.png"))
    # 5 — algorithms triable + timeline
    pg.goto(BASE + "/en/pqc/algorithms/", wait_until="load", timeout=45000)
    FACTS["alg_table"] = pg.evaluate("!!document.querySelector('[data-v26-table]')")
    pg.goto(BASE + "/en/pqc/timeline/", wait_until="load", timeout=45000)
    FACTS["tl_svg"] = pg.evaluate("!!document.querySelector('.viz--timeline')")
    # 6 — get-started wizard FR (parité)
    pg2 = b.new_page(viewport={"width": 375, "height": 812}, is_mobile=True, has_touch=True)
    pg2.goto(BASE + "/fr/", wait_until="load", timeout=45000)
    pg2.wait_for_timeout(1500)
    FACTS["home_fr_mobile_ovf"] = pg2.evaluate(
        "document.documentElement.scrollWidth - document.documentElement.clientWidth")
    FACTS["home_fr_term"] = pg2.evaluate("!!document.querySelector('[data-v26-term]')")
    pg2.screenshot(path=os.path.join(OUT, "live-05-home-fr-mobile.png"))
    # 7 — mobile scan + platform M1 pager
    pg2.goto(BASE + "/en/platform/", wait_until="load", timeout=45000)
    pg2.wait_for_timeout(700)
    FACTS["m1_pager_mobile"] = pg2.evaluate(
        "document.querySelector('[data-m1-pager]') && document.querySelector('[data-m1-pager]').children.length")
    FACTS["platform_mobile_ovf"] = pg2.evaluate(
        "document.documentElement.scrollWidth - document.documentElement.clientWidth")
    # 8 — console error sweep sur 8 pages clés
    pg3 = b.new_page(viewport={"width": 1920, "height": 1040})
    errs = []
    pg3.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    for path in ["/en/", "/fr/", "/en/proof/", "/fr/proof/", "/en/pqc-scan/",
                 "/en/get-started/", "/en/pqc/algorithms/", "/en/platform/"]:
        pg3.goto(BASE + path, wait_until="load", timeout=45000)
        pg3.wait_for_timeout(300)
    FACTS["console_errors"] = errs[:5]
    b.close()
json.dump(FACTS, open(os.path.join(OUT, "live_facts.json"), "w"), indent=1)
print(json.dumps(FACTS, indent=1))
print("LIVE DONE")
