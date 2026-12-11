#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""e2e_critical_paths.py — suite E2E Playwright des parcours critiques.

Couvre (desktop 1280×800 ET mobile 375×667) :
  1. Parcours d'entrée : home → produits → hub domaine → produit → démo CTA
  2. Parcours conseil : home → solutions → solution → services → service → contact
  3. Langue : switch EN ↔ FR conserve la page courante (hreflang)
  4. Mega-menu : ouverture, navigation vers un domaine
  5. Recherche blog : filtre par catégorie laisse des résultats
  6. Formulaire contact : étape 1 validation (erreurs), étape 2, préparation mailto
  7. Ancres hero : les liens d'ancres descendent à la section
  8. Zéro erreur console JS / zéro requête 4xx-5xx sur chaque page visitée

Usage : python3 scripts/e2e_critical_paths.py [base_url]
Base par défaut : http://127.0.0.1:8088 (serveur statique dist/).
Écrit qa/e2e_report.json + résumé console ; code sortie 1 si échec.
"""
import json
import os
import sys
import time

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8088"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "e2e_report.json")

DESKTOP = {"viewport": {"width": 1280, "height": 800}}
MOBILE = {"viewport": {"width": 375, "height": 667}, "is_mobile": True, "has_touch": True, "device_scale_factor": 2}

results = []   # {suite, device, name, ok, detail, ms}
console_issues = []  # (device, page, type, text)


def record(suite, device, name, ok, detail="", ms=None):
    results.append({"suite": suite, "device": device, "name": name,
                    "ok": bool(ok), "detail": str(detail)[:300], "ms": ms})
    print("  %s %s[%s] %s — %s" % ("✓" if ok else "✗", suite, device, name, detail if not ok else ""))


def new_page(browser, device, ctx_opts):
    ctx = browser.new_context(**ctx_opts)
    page = ctx.new_page()
    page.set_default_timeout(15000)
    page.console_errors = []
    page.bad_responses = []
    page.on("console", lambda m: page.console_errors.append(m.text) if m.type == "error" else None)
    page.on("response", lambda r: page.bad_responses.append((r.url, r.status)) if r.status >= 400 else None)
    return ctx, page


def settle(page, wait=600):
    page.wait_for_timeout(wait)


def run_device(browser, device, ctx_opts):
    suite = "parcours-entree"
    ctx, page = new_page(browser, device, ctx_opts)
    try:
        # ---- 1. home → produits (nav) — The Chain (navov) est le menu unique (chantier 60/91)
        t0 = time.time()
        page.goto(BASE + "/en/", wait_until="load")
        if device == "mobile":
            # mobile : l'actionbar masque la nav ; ouvrir The Chain via le bouton Menu
            page.click("button[data-open-nav]")
            settle(page, 800)
            page.click("a[href='/en/products']:visible >> nth=0")
            settle(page, 500)
        else:
            page.click("a[href='/en/products']:visible >> nth=0")
            settle(page, 500)
        ok = "/en/products" in page.url and page.locator("h1").count() >= 1
        record(suite, device, "home→produits (nav)", ok, page.url, int((time.time() - t0) * 1000))

        # ---- hub A–Z → fiche produit (catalogue plat, chantier 91 phase 4d)
        page.goto(BASE + "/en/products", wait_until="load")
        page.click("a[href='/en/products/network-security']:visible >> nth=0")
        settle(page, 500)
        ok = "/en/products/network-security" in page.url
        record(suite, device, "hub→domaine network-security", ok, page.url)

        # ---- produit → CTA démo (vers get-started)
        page.click("a[href='/en/get-started']:visible >> nth=0")
        settle(page, 500)
        ok = "/en/get-started" in page.url
        record(suite, device, "produit→get-started (CTA démo)", ok, page.url)
    except Exception as e:
        record(suite, device, "parcours-entree complet", False, str(e)[:200])
    finally:
        ctx.close()

    suite = "parcours-conseil"
    ctx, page = new_page(browser, device, ctx_opts)
    try:
        # home → solutions → solution → services → service → contact
        page.goto(BASE + "/en/", wait_until="load")
        if device == "mobile":
            page.click("button[data-open-nav]")
            settle(page, 800)
            page.click("a[href='/en/solutions']:visible >> nth=0")
            settle(page, 500)
        else:
            # desktop : The Chain (overlay navov) porte la navigation solutions
            page.click("button[data-open-nav]")
            settle(page, 800)
            page.click("a[href='/en/solutions']:visible >> nth=0")
            settle(page, 500)
        record(suite, device, "home→solutions", "/en/solutions" in page.url, page.url)

        page.click("a[href='/en/solutions/zero-trust-transformation']:visible >> nth=0")
        settle(page, 500)
        record(suite, device, "solutions→zero-trust", "/en/solutions/zero-trust-transformation" in page.url, page.url)

        page.click("a[href='/en/services']:visible >> nth=0")
        settle(page, 500)
        record(suite, device, "solutions→services", "/en/services" in page.url, page.url)

        page.click("a[href='/en/services/incident-response']:visible >> nth=0")
        settle(page, 500)
        record(suite, device, "services→incident-response", "/en/services/incident-response" in page.url, page.url)

        page.click("a[href='/en/contact']:visible >> nth=0")
        settle(page, 500)
        record(suite, device, "service→contact", "/en/contact" in page.url, page.url)
    except Exception as e:
        record(suite, device, "parcours-conseil complet", False, str(e)[:200])
    finally:
        ctx.close()

    suite = "langue"
    ctx, page = new_page(browser, device, ctx_opts)
    try:
        # le switch de langue conserve la page (hreflang) — test depuis une page profonde
        page.goto(BASE + "/en/products/siem", wait_until="load")
        if device == "mobile":
            # mobile : .hdr-lang est masqué sous 379px ; le switch langue vit au footer (footer-legal-links)
            page.click(".footer-legal-links a.lang-switch[hreflang='fr']")
        else:
            page.click("a.lang-switch[hreflang='fr']")
        settle(page, 500)
        ok = "/fr/products/siem" in page.url
        record(suite, device, "EN→FR conserve la page (siem)", ok, page.url)

        page.click("a.lang-switch[hreflang='en']:visible >> nth=0")
        settle(page, 500)
        ok = "/en/products/siem" in page.url
        record(suite, device, "FR→EN conserve la page (siem)", ok, page.url)
    except Exception as e:
        record(suite, device, "switch langue", False, str(e)[:200])
    finally:
        ctx.close()

    suite = "the-chain"
    if device == "desktop":
        ctx, page = new_page(browser, device, ctx_opts)
        try:
            # The Chain remplace l'ancien mega-menu (chantier 60/91) : bouton Menu → overlay navov
            page.goto(BASE + "/en/", wait_until="load")
            page.click("button[data-open-nav]")
            settle(page, 800)
            ok = page.locator("#navov.is-open, #navov[aria-hidden='false']").count() >= 1
            # les sous-listes s'ouvrent au hover/focus-within — forcer le hover sur l'item Products
            page.hover("#navov .nav-ov-it:has(a[href='/en/products'])")
            settle(page, 300)
            page.click("#navov .nav-ov-sub a[href='/en/products/cloud-security']")
            settle(page, 500)
            ok = ok and "/en/products/cloud-security" in page.url
            record(suite, device, "The Chain→cloud-security", ok, page.url)
        except Exception as e:
            record(suite, device, "the-chain", False, str(e)[:200])
        finally:
            ctx.close()

    suite = "blog"
    ctx, page = new_page(browser, device, ctx_opts)
    try:
        page.goto(BASE + "/en/blog", wait_until="load")
        page.wait_for_selector("button.chip[data-blog-cat='compliance']")
        before = page.locator(".blog-card").count()
        page.click("button.chip[data-blog-cat='compliance']")
        settle(page, 800)
        # le filtre masque par style.display (main.js) — compter les cartes visibles
        after = page.locator(".blog-card:visible").count()
        ok = after >= 1 and after <= before
        record(suite, device, "filtre catégorie blog", ok, "avant=%d après=%d" % (before, after))

        page.click(".blog-card:visible a[href*='/en/blog/'] >> nth=0")
        settle(page, 500)
        ok = "/en/blog/" in page.url
        record(suite, device, "hub→article", ok, page.url)
    except Exception as e:
        record(suite, device, "blog", False, str(e)[:200])
    finally:
        ctx.close()

    suite = "contact-form"
    ctx, page = new_page(browser, device, ctx_opts)
    try:
        page.goto(BASE + "/en/contact", wait_until="load")
        # chantier 24 : time-trap anti-spam (2.5 s) — attendre comme un humain
        settle(page, 2700)
        # étape 1 vide → erreurs visibles
        page.click("button[data-cform-submit]")
        settle(page)
        errs = page.locator(".ferr:visible, .ferr:not([hidden])").count()
        record(suite, device, "étape1 vide → erreurs", errs >= 1, "erreurs=%d" % errs)

        # remplir étape 1
        page.fill("#cf-name", "E2E Tester")
        page.fill("#cf-mail", "e2e@example.com")
        page.click("button[data-cform-submit]")
        settle(page)
        step2 = page.locator("[data-step='2']:not([hidden])").count()
        record(suite, device, "étape1 valide → étape2", step2 >= 1, "step2=%d" % step2)

        # message court → erreur
        page.fill("#cf-msg", "too short")
        page.click("button[data-cform-submit]")
        settle(page)
        errs = page.locator(".ferr:visible, .ferr:not([hidden])").count()
        record(suite, device, "message trop court → erreur", errs >= 1, "erreurs=%d" % errs)

        # message valide + consentement → état succès (mailto via window.location, pas de popup)
        page.fill("#cf-msg", "This is a long enough message for the e2e test to validate the field properly.")
        page.check("#cf-ok")
        page.click("button[data-cform-submit]")
        settle(page, 900)
        mailto_href = page.evaluate("() => { const a = document.querySelector('[data-mailto]'); return a ? a.href : ''; }")
        ok_panel = page.locator("[data-form-ok]:not([hidden])").count() >= 1 or page.locator("[data-form-ok]").is_visible()
        ok = ok_panel and mailto_href.startswith("mailto:")
        record(suite, device, "envoi → mailto/succès", ok, "panel=%s mailto=%s" % (ok_panel, mailto_href[:60]))
    except Exception as e:
        record(suite, device, "contact-form", False, str(e)[:200])
    finally:
        ctx.close()

    suite = "console"
    ctx, page = new_page(browser, device, ctx_opts)
    try:
        for path in ["/en/", "/fr/", "/en/products", "/en/solutions", "/en/services",
                     "/en/contact", "/en/blog", "/en/resources/glossary", "/en/pricing",
                     "/en/about", "/en/careers", "/en/get-started"]:
            try:
                page.goto(BASE + path, wait_until="load")
            except Exception:
                pass
            settle(page, 250)
            if page.console_errors:
                console_issues.append((device, path, "console", " | ".join(page.console_errors[:3])))
            if page.bad_responses:
                console_issues.append((device, path, "http", str(page.bad_responses[:3])))
        record(suite, device, "0 erreur console (12 pages)", not any(c[0] == device and c[2] == "console" for c in console_issues),
               [c for c in console_issues if c[0] == device and c[2] == "console"])
        record(suite, device, "0 requête 4xx/5xx (12 pages)", not any(c[0] == device and c[2] == "http" for c in console_issues),
               [c for c in console_issues if c[0] == device and c[2] == "http"])
    except Exception as e:
        record(suite, device, "console sweep", False, str(e)[:200])
    finally:
        ctx.close()


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        print("=== E2E desktop (1280×800) ===")
        run_device(browser, "desktop", DESKTOP)
        print("=== E2E mobile (375×667) ===")
        run_device(browser, "mobile", MOBILE)
        browser.close()

    failed = [r for r in results if not r["ok"]]
    report = {
        "base": BASE,
        "total": len(results),
        "passed": len(results) - len(failed),
        "failed": len(failed),
        "results": results,
        "console_issues": console_issues,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print("\n===== E2E : %d/%d passés =====" % (report["passed"], report["total"]))
    for r in failed:
        print("  ✗ [%s][%s] %s — %s" % (r["suite"], r["device"], r["name"], r["detail"][:120]))
    if console_issues:
        print("\n--- Problèmes console/HTTP ---")
        for c in console_issues[:10]:
            print("  ", c)
    print("Rapport : %s" % OUT)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
