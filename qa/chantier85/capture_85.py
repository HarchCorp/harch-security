#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""capture_85.py — WALL 2 (chantier 85) : captures desktop 1920×1040 + mobile
375×812 des états INTERACTIFS des modules M1–M4 sur /en/platform :
filtre M1, replay M3 (étape dérive + ré-approbation), fiche + filtre M4,
preuve d'arête M2. Évidence pour la validation visuelle humaine + VLM."""
import os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/ecosystem/harch-security/qa/chantier85/audit"
os.makedirs(OUT, exist_ok=True)


def shot(pg, name):
    pg.screenshot(path=os.path.join(OUT, name + ".png"))
    print("capture:", name)


def scroll_to(pg, sel, extra=700):
    pg.evaluate(
        "sel => {const e=document.querySelector(sel); if(e) window.scrollTo(0,"
        " e.getBoundingClientRect().top+window.scrollY-74);}", sel)
    pg.wait_for_timeout(extra)


def run_desktop(pg):
    pg.goto(BASE + "/en/platform.html", wait_until="networkidle",
             timeout=40000)
    pg.wait_for_timeout(1500)

    # 01 — M1 witness + dataset complet au repos
    scroll_to(pg, '[data-module="m1"]')
    shot(pg, "01-m1-dataset")

    # 02 — M1 filtré : quantum-exposed + recherche rsa
    try:
        pg.click('[data-m1-cls="quantum-exposed"]', timeout=2000)
        pg.fill('[data-m1-q]', "rsa")
        pg.wait_for_timeout(500)
        pg.mouse.wheel(0, 500)
        pg.wait_for_timeout(400)
    except Exception as e:
        print("m1 filter:", e)
    shot(pg, "02-m1-filtered")

    # 03 — M2 : preuve d'arête (clic d'un saut du rail)
    scroll_to(pg, '[data-module="m2"]')
    try:
        pg.click("[data-m2-hop]", timeout=2500)
        pg.wait_for_timeout(500)
    except Exception as e:
        print("m2 hop click:", e)
    shot(pg, "03-m2-proof")

    # 04 — M3 étape 1 (proposé)
    scroll_to(pg, '[data-module="m3"]')
    shot(pg, "04-m3-stage1")

    # 05 — M3 étape 4 : LA DÉRIVE (stale + bloqué + 11 actifs marqués)
    try:
        pg.click('[data-m3-dot="3"]', timeout=2000)
        pg.wait_for_timeout(500)
    except Exception as e:
        print("m3 dot:", e)
    shot(pg, "05-m3-drift")

    # 06 — M3 étape 6 : ré-approbation, journal complet
    try:
        pg.click('[data-m3-dot="5"]', timeout=2000)
        pg.wait_for_timeout(500)
    except Exception as e:
        print("m3 dot 6:", e)
    shot(pg, "06-m3-reapproval")

    # 07 — M4 : fiche d'un package bloqué + filtre bloqués
    scroll_to(pg, '[data-module="m4"]')
    try:
        pg.click('[data-m4-card]', timeout=2000)
        pg.wait_for_timeout(300)
        pg.click('[data-m4-filter="blocked"]', timeout=2000)
        pg.wait_for_timeout(500)
        pg.mouse.wheel(0, 300)
        pg.wait_for_timeout(300)
    except Exception as e:
        print("m4 interactions:", e)
    shot(pg, "07-m4-sheet-blocked")

    # 08 — FR : M3 dérive (parité visuelle française)
    pg.goto(BASE + "/fr/platform.html", wait_until="networkidle",
             timeout=40000)
    pg.wait_for_timeout(1200)
    scroll_to(pg, '[data-module="m3"]')
    try:
        pg.click('[data-m3-dot="3"]', timeout=2000)
        pg.wait_for_timeout(500)
    except Exception as e:
        print("m3 fr dot:", e)
    shot(pg, "08-m3-drift-fr")


def center_on(pg, sel, offset=160):
    """Cadre l'élément à ~offset px du haut du viewport — jamais au pli
    (l'actionbar mobile fixe couvre les 57 px bas ; le body compense, la
    capture doit juste cadrer)."""
    pg.evaluate(
        "([sel, off]) => {const e = document.querySelector(sel); if (e)"
        " window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - off);}",
        [sel, offset])
    pg.wait_for_timeout(400)


def run_mobile(pg):
    pg.goto(BASE + "/en/platform.html", wait_until="networkidle",
             timeout=40000)
    pg.wait_for_timeout(1500)

    # m1 — M3 dérive : clic forcé (l'actionbar peut couvrir le pli), puis
    # cadrage DÉLIBÉRÉ de la nav puis du contenu de l'étape VISIBLE
    center_on(pg, '[data-module="m3"]', 100)
    try:
        pg.locator('[data-m3-dot="3"]').dispatch_event("click")
        pg.wait_for_timeout(500)
    except Exception as e:
        print("m3 mobile dot:", e)
    center_on(pg, "[data-m3-nav]", 120)
    shot(pg, "m1-m3-nav")
    pg.evaluate(
        "() => {const s = document.querySelector(\"[data-module='m3'] "
        "[data-m3-stage]:not([hidden])\"); if (s) window.scrollTo(0,"
        " s.getBoundingClientRect().top + window.scrollY - 120);}")
    pg.wait_for_timeout(400)
    shot(pg, "m1-m3-stage")

    # m2 — M4 rail + fiche sur mobile (clic forcé)
    center_on(pg, '[data-module="m4"]', 100)
    try:
        pg.locator("[data-m4-card]").nth(1).dispatch_event("click")
        pg.wait_for_timeout(400)
        pg.evaluate(
            "() => window.scrollBy(0, 260)")
        pg.wait_for_timeout(300)
    except Exception as e:
        print("m4 mobile card:", e)
    shot(pg, "m2-m4-sheet")

    # m3 — M1 dataset filtré sur mobile (clic forcé)
    center_on(pg, '[data-module="m1"]', 100)
    try:
        pg.locator('[data-m1-cls="quantum-exposed"]').dispatch_event("click")
        pg.wait_for_timeout(400)
        pg.evaluate(
            "() => {const t = document.querySelector('.m1-ds .table-wrap');"
            " if (t) window.scrollTo(0, t.getBoundingClientRect().top +"
            " window.scrollY - 150);}")
        pg.wait_for_timeout(300)
    except Exception as e:
        print("m1 mobile filter:", e)
    shot(pg, "m3-m1-filtered")

    # m4 — M2 walker + rail sur mobile
    center_on(pg, '[data-module="m2"]', 100)
    shot(pg, "m4-m2-walker")


def main():
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": 1920, "height": 1040})
        run_desktop(ctx.new_page())
        ctxm = b.new_context(viewport={"width": 375, "height": 812},
                             is_mobile=True, has_touch=True,
                             device_scale_factor=2)
        run_mobile(ctxm.new_page())
        b.close()
    print("captures terminées →", OUT)


if __name__ == "__main__":
    main()
