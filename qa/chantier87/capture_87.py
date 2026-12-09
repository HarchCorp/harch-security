#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""capture_87.py — WALL 4 (chantier 87) : captures du site RECONSTRUIT.
Protocole 85 corrigé : les captures PLEINE-PAGE trop hautes sont illisibles
pour le VLM (downscaling) — on capture (a) le viewport (above-the-fold) par
page-clé, (b) les états interactifs (terminal joué, filtre M1+pager, wizard
get-started, timeline pqc) et (c) deux pleine-page pour l'archive. Desktop
1920x1040 + mobile 375x812."""
import os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/ecosystem/harch-security/qa/chantier87/audit"
os.makedirs(OUT, exist_ok=True)


def shot(pg, name):
    pg.screenshot(path=os.path.join(OUT, name + ".png"))
    print("capture:", name)


def scroll_to(pg, sel, extra=700):
    pg.evaluate(
        "sel => {const e=document.querySelector(sel); if(e) window.scrollTo(0,"
        " e.getBoundingClientRect().top+window.scrollY-74);}", sel)
    pg.wait_for_timeout(extra)


with sync_playwright() as p:
    b = p.chromium.launch()

    # ---------- desktop ----------
    pg = b.new_page(viewport={"width": 1920, "height": 1040})
    # 01 — home above-the-fold : titre + terminal vivant joué
    pg.goto(BASE + "/en/", wait_until="load")
    pg.wait_for_timeout(3800)  # le terminal joue son exécution enregistrée
    shot(pg, "01-home-viewport-d")
    # 02 — home : bande de faits + chaîne scrollée
    scroll_to(pg, ".v26-facts", 500)
    shot(pg, "02-home-facts-chain-d")
    # 03 — home : salle des instruments
    scroll_to(pg, "#instruments", 500)
    shot(pg, "03-home-hall-d")
    # 04 — home : laboratoire en figures
    scroll_to(pg, "#figures", 600)
    shot(pg, "04-home-figures-d")
    # 05 — home mobile
    pg2 = b.new_page(viewport={"width": 375, "height": 812}, is_mobile=True, has_touch=True)
    pg2.goto(BASE + "/en/", wait_until="load")
    pg2.wait_for_timeout(1200)
    shot(pg2, "05-home-viewport-m")
    pg2.evaluate("window.scrollTo(0, 900)")
    pg2.wait_for_timeout(500)
    shot(pg2, "06-home-facts-m")
    # 07 — /proof
    pg.goto(BASE + "/en/proof/", wait_until="load")
    pg.wait_for_timeout(500)
    shot(pg, "07-proof-viewport-d")
    pg.evaluate("document.querySelector('#pinned').scrollIntoView()")
    pg.wait_for_timeout(400)
    shot(pg, "08-proof-ledger-d")
    # 09 — get-started : wizard répondu (état résultat)
    pg.goto(BASE + "/en/get-started/", wait_until="load")
    pg.wait_for_timeout(400)
    for _ in range(4):
        pg.wait_for_selector(".v26-wizard__step.is-on .v26-opt", timeout=3000)
        pg.click(".v26-wizard__step.is-on .v26-opt")
        pg.wait_for_timeout(280)
    shot(pg, "09-getstarted-wizard-d")
    # 10 — pqc-scan : pédagogie des verdicts (une ouverte)
    pg.goto(BASE + "/en/pqc-scan/", wait_until="load")
    pg.wait_for_timeout(400)
    pg.click(".v26-verdict__tgl")
    pg.wait_for_timeout(300)
    shot(pg, "10-scan-verdict-d")
    # 11 — pqc/algorithms : table triée par octets
    pg.goto(BASE + "/en/pqc/algorithms/", wait_until="load")
    pg.wait_for_timeout(400)
    pg.evaluate("document.querySelector('.v26-table-wrap').scrollIntoView()")
    pg.click('.v26-table th[data-v26-sort]:last-child')
    pg.wait_for_timeout(300)
    shot(pg, "11-algorithms-sorted-d")
    # 12 — pqc/timeline : la figure
    pg.goto(BASE + "/en/pqc/timeline/", wait_until="load")
    pg.evaluate("document.querySelector('.viz--timeline').scrollIntoView()")
    pg.wait_for_timeout(500)
    shot(pg, "12-timeline-viz-d")
    # 13 — method : registre de preuve
    pg.goto(BASE + "/en/method/", wait_until="load")
    pg.evaluate("document.querySelector('.v26-ledger').scrollIntoView()")
    pg.wait_for_timeout(400)
    shot(pg, "13-method-proof-d")
    # 14 — products hub : chaîne mini
    pg.goto(BASE + "/en/products/", wait_until="load")
    pg.wait_for_timeout(400)
    shot(pg, "14-products-viewport-d")
    # 15 — platform : M1 paginé
    pg.goto(BASE + "/en/platform/", wait_until="load")
    pg.wait_for_timeout(600)
    scroll_to(pg, '[data-module="m1"]', 600)
    shot(pg, "15-platform-m1-d")
    # 16 — home FR viewport (parité)
    pg.goto(BASE + "/fr/", wait_until="load")
    pg.wait_for_timeout(3800)
    shot(pg, "16-home-fr-viewport-d")
    # 17/18 — deux pleine-page pour l'archive
    pg.goto(BASE + "/en/", wait_until="load")
    pg.wait_for_timeout(600)
    shot(pg, "17-home-full-d")  # viewport only (full page too big)
    b.close()
print("DONE")
