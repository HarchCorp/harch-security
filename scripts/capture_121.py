#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 121 — captures de la ligne de preuve.

Nouvelles surfaces :
  · les 4 coupes sectorielles (/pqc-index/banking…) — desktop + mobile,
  · la page scan APRÈS un scan réel (le panneau « Citer ce verdict » +
    le bouton CBOM doivent exister dans le DOM rendu),
  · la page de rapport publique rendue par l'API locale (format=html).

Méthode héritée du 115/116/117 :
  · défilement COMPLET avant capture (lazy-load + reveals joués),
  · retour en haut, attente des animations d'entrée, capture viewport,
  · 1440×900 desktop / 390×844 mobile,
  · collecte des erreurs console par page (standard maison : 0).

Usage : python3 scripts/capture_121.py   (serveurs 8088 + API 8090 requis)
"""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8090"   # serve_with_api : dist/ + les vraies fonctions API
API = "http://127.0.0.1:8090"
OUT = "/home/z/my-project/work/hs/qa/chantier121/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}

DESKTOP_SHOTS = [
    ("en-sector-banking", "/en/pqc-index/banking"),
    ("en-sector-telecom", "/en/pqc-index/telecom"),
    ("en-sector-media", "/en/pqc-index/media"),
    ("en-sector-retail", "/en/pqc-index/retail"),
    ("fr-sector-banking", "/fr/pqc-index/banking"),
    ("en-pqc-index-cuts", "/en/pqc-index"),
]

MOBILE_SHOTS = [
    ("en-sector-banking", "/en/pqc-index/banking"),
    ("en-sector-retail", "/en/pqc-index/retail"),
]

CONSOLE_LOG = os.path.join(OUT, "console-errors.json")
DOM_LOG = os.path.join(OUT, "dom-checks.json")


def full_scroll(page):
    """Défilement complet (lazy + reveals), puis retour en haut."""
    page.evaluate(
        """() => new Promise(resolve => {
             const h = document.body.scrollHeight;
             let y = 0;
             const step = () => {
               y += 700;
               window.scrollTo({top: y, behavior: 'instant'});
                 if (y < h) setTimeout(step, 90);
                 else resolve();
             };
             step();
           })"""
    )
    page.wait_for_timeout(600)
    page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
    page.wait_for_timeout(1100)  # animations d'entrée (chron, barres)


def shoot(browser, name, path, viewport, suffix):
    page = browser.new_page(viewport=viewport)
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(BASE + path, wait_until="networkidle")
    full_scroll(page)
    page.screenshot(path=os.path.join(OUT, "%s-%s.png" % (name, suffix)),
                    full_page=False)
    page.close()
    return errors


def shoot_scan_flow(browser):
    """Le scan réel + le panneau de preuve rendu (desktop).

    Nécessite l'API locale 8090 (serve_with_api.py) pour /api/scan et
    /api/report. Le scan vise harchsecurity.tech — un hôte public stable.
    """
    page = browser.new_page(viewport=DESKTOP)
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(BASE + "/en/pqc-scan", wait_until="networkidle")
    page.fill("#scan-host", "harchsecurity.tech")
    page.click("[data-scan-btn]")
    # le scan + le rendu du résultat
    page.wait_for_selector("[data-scan-cite]", timeout=30000)
    page.wait_for_timeout(800)
    # vérifications DOM : le panneau de preuve ET le jeton vivant
    checks = {}
    checks["cite_panel"] = page.query_selector("[data-scan-cite]") is not None
    checks["cite_copy_btn"] = page.query_selector("[data-scan-cite-copy]") is not None
    checks["cbom_btn"] = page.query_selector("[data-scan-cbom]") is not None
    checks["report_open_link"] = page.query_selector("[data-scan-cite-open]") is not None
    tok_el = page.query_selector("[data-scan-token]")
    checks["token_in_dom"] = bool(tok_el and tok_el.get_attribute("data-scan-token"))
    # capture viewport + capture du panneau de preuve seul
    page.screenshot(path=os.path.join(OUT, "en-scan-evidence-d.png"), full_page=False)
    cite = page.query_selector("[data-scan-cite]")
    if cite:
        try:
            cite.screenshot(path=os.path.join(OUT, "en-scan-cite-panel.png"))
        except Exception:
            pass
    # capture le panneau rapport (email + PDF) avec la nouvelle ligne
    rep = page.query_selector("[data-scan-report]")
    if rep:
        try:
            rep.screenshot(path=os.path.join(OUT, "en-scan-report-panel.png"))
        except Exception:
            pass
    # capture plein écran du résultat (scroll calé pour voir le panneau ENTIER —
    # block:'center' laissait le bas du panneau coupé par le viewport)
    page.evaluate("""() => {
        const el = document.querySelector('[data-scan-cite]');
        const y = el.getBoundingClientRect().top + window.scrollY - 90;
        window.scrollTo({top: Math.max(0, y), behavior: 'instant'});
    }""")
    page.wait_for_timeout(400)
    page.screenshot(path=os.path.join(OUT, "en-scan-evidence-full-d.png"), full_page=False)
    # tester le lien du rapport public : l'ouvrir et le capturer
    href = page.evaluate("""() => {
        var t = document.querySelector('[data-scan-token]');
        if (!t) return null;
        return '/api/report?format=html&token=' + encodeURIComponent(t.getAttribute('data-scan-token'));
    }""")
    if href:
        rpage = browser.new_page(viewport=DESKTOP)
        rerrs = []
        rpage.on("console", lambda m: rerrs.append(m.text) if m.type == "error" else None)
        rpage.on("pageerror", lambda e: rerrs.append(str(e)))
        rpage.goto(API + href, wait_until="networkidle")
        rpage.screenshot(path=os.path.join(OUT, "en-public-report-d.png"), full_page=False)
        checks["public_report_h1"] = rpage.evaluate(
            "() => !!document.querySelector('h1')")
        checks["public_report_title"] = rpage.title()
        errors += rerrs
        rpage.close()
    page.close()
    return errors, checks


def main():
    console = {}
    dom = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, path in DESKTOP_SHOTS:
            console["%s-d" % name] = shoot(b, name, path, DESKTOP, "d")
            print("captured %s-d (console errors: %d)" % (name, len(console["%s-d" % name])))
        for name, path in MOBILE_SHOTS:
            console["%s-m" % name] = shoot(b, name, path, MOBILE, "m")
            print("captured %s-m (console errors: %d)" % (name, len(console["%s-m" % name])))
        errs, checks = shoot_scan_flow(b)
        console["en-scan-evidence-d"] = errs
        dom["scan_flow"] = checks
        print("captured scan flow (console errors: %d)" % len(errs))
        b.close()
    with open(CONSOLE_LOG, "w", encoding="utf-8") as f:
        json.dump(console, f, ensure_ascii=False, indent=1)
    with open(DOM_LOG, "w", encoding="utf-8") as f:
        json.dump(dom, f, ensure_ascii=False, indent=1)
    n = sum(len(v) for v in console.values())
    print("\ntotal console errors: %d" % n)
    print("dom checks:", json.dumps(dom))


if __name__ == "__main__":
    main()
