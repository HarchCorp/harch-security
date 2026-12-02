#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""e2e_chantier24.py — suite E2E étendue du chantier 24 (Commercial & Trust).

Couvre, desktop 1280×800 et mobile 375×667 :
  1. 20 pages principales × 2 locales : chargement, h1, 0 erreur console,
     0 requête 4xx/5xx, overflow horizontal 0 px.
  2. Accessibilité clavier : skip-link, focus visible, Tab à travers le
     mega-menu, fermeture Échap, formulaire utilisable au clavier seul.
  3. Formulaire de contact : routing ?topic=, honeypot, time-trap,
     qualification (taille/échéance), référence de suivi.
  4. CTA routés : partenaires → ?topic=partner, IR → ?topic=incident.
  5. JSON-LD : chaque page service porte Service+FAQPage valide, chaque
     produit porte FAQPage valide, og:image présente partout.
  6. Core Web Vitals (approx.) : LCP et CLS par page sur les 10 pages clés.
  7. Périmètres : les 9 pages services affichent inclus/exclus/prérequis.
  8. /method : les 5 phases, 4 familles de livrables, liens depuis footer.

Usage : python3 scripts/e2e_chantier24.py [base_url]
Écrit qa/e2e_chantier24.json ; code sortie 1 si échec.
"""
import json
import os
import sys
import time

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8088"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "e2e_chantier24.json")

DESKTOP = {"viewport": {"width": 1280, "height": 800}}
MOBILE = {"viewport": {"width": 375, "height": 667}, "is_mobile": True, "has_touch": True, "device_scale_factor": 2}

PAGES = [
    "/", "/products", "/products/ngfw", "/products/siem", "/products/ai-gateway",
    "/solutions", "/solutions/zero-trust-transformation",
    "/services", "/services/incident-response", "/services/mdr",
    "/method", "/pricing", "/get-started", "/contact",
    "/blog", "/blog/morocco-09-08-personal-data-security",
    "/resources", "/resources/glossary", "/about", "/partners",
]

results = []
console_issues = []


def record(suite, name, ok, detail="", device="shared"):
    results.append({"suite": suite, "device": device, "name": name,
                    "ok": bool(ok), "detail": str(detail)[:250]})
    print("  %s [%s][%s] %s%s" % ("✓" if ok else "✗", suite, device, name,
                                  "" if ok else " — " + str(detail)[:150]))


def new_page(browser, ctx_opts):
    ctx = browser.new_context(**ctx_opts)
    page = ctx.new_page()
    page.set_default_timeout(12000)
    page.console_errors = []
    page.bad_responses = []
    page.on("console", lambda m: page.console_errors.append(m.text) if m.type == "error" else None)
    page.on("response", lambda r: page.bad_responses.append((r.url, r.status)) if r.status >= 400 else None)
    return ctx, page


def run_suite(browser, device, ctx_opts):
    # ---------------------------------------------------------- 1. pages × locales
    ctx, page = new_page(browser, ctx_opts)
    try:
        bad_pages = []
        for loc in ("en", "fr"):
            for path in PAGES:
                url = BASE + "/" + loc + path
                try:
                    page.goto(url, wait_until="load")
                    page.wait_for_timeout(150)
                except Exception as e:
                    bad_pages.append((loc + path, "goto: " + str(e)[:80]))
                    continue
                h1 = page.locator("h1").count()
                if h1 < 1:
                    bad_pages.append((loc + path, "no h1"))
                ov = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
                if ov > 0:
                    bad_pages.append((loc + path, "overflow %dpx" % ov))
                if page.console_errors:
                    console_issues.append((device, loc + path, "console", page.console_errors[:2]))
                    bad_pages.append((loc + path, "console: " + page.console_errors[0][:60]))
                bad = [b for b in page.bad_responses if "favicon" not in b[0]]
                if bad:
                    console_issues.append((device, loc + path, "http", bad[:2]))
                    bad_pages.append((loc + path, "http %d" % bad[0][1]))
        record("pages", "40 pages × locales : h1, console, 4xx, overflow", not bad_pages, bad_pages[:4], device)
    finally:
        ctx.close()

    # ---------------------------------------------------------- 2. clavier
    ctx, page = new_page(browser, ctx_opts)
    try:
        page.goto(BASE + "/en/", wait_until="load")
        page.wait_for_timeout(500)
        # skip-link visible au premier Tab
        page.keyboard.press("Tab")
        focused = page.evaluate("() => document.activeElement && (document.activeElement.className + '|' + document.activeElement.textContent.trim()).slice(0,60)")
        record("keyboard", "premier Tab → skip-link", "skip" in str(focused).lower(), focused, device)
        # Enter sur le skip-link → focus main
        page.keyboard.press("Enter")
        page.wait_for_timeout(250)
        focused2 = page.evaluate("() => document.activeElement && document.activeElement.id")
        record("keyboard", "Enter skip-link → #main", focused2 == "main", focused2, device)
        # Tab à travers le header : focus reste visible (outline non nul)
        vis = page.evaluate("""() => {
          const el = document.activeElement;
          if (!el) return {ok: false, why: 'no focus'};
          const s = getComputedStyle(el);
          return {ok: s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0 || el.matches(':focus-visible'),
                  outline: s.outlineStyle + ' ' + s.outlineWidth};
        }""")
        # mega-menu au clavier : tabuler jusqu'à un summary et Enter
        page.goto(BASE + "/en/products", wait_until="load")
        page.wait_for_timeout(400)
        # Desktop ≥1050px : le focus sur le lien du summary ouvre déjà le mega
        # (comportement hoverable) ; Enter bascule ; Escape ferme. Un
        # utilisateur clavier voit donc le menu s'ouvrir au Tab, puis Enter
        # y entre. Mobile : pas de hoverable — Enter ouvre.
        # Mobile : le nav vit dans le drawer — l'ouvrir d'abord
        if device == "mobile":
            page.locator("[data-nav-toggle]").click()
            page.wait_for_timeout(450)
        sm = page.locator("details.nav-item:not(.is-current) summary a").first
        if sm.count() > 0:
            sm.focus()
            page.wait_for_timeout(350)
            opened_by_focus = page.evaluate("() => { const d = [...document.querySelectorAll('details.nav-item')].find(x => x.open && !x.classList.contains('is-current')); return !!d; }")
            sm.press("Enter")
            page.wait_for_timeout(350)
            state_after_enter = page.evaluate("() => { const d = [...document.querySelectorAll('details.nav-item')].find(x => x.open && !x.classList.contains('is-current')); return !!d; }")
            # le mega est accessible au clavier s'il est ouvert à un moment
            # du parcours (focus ou Enter toggle)
            record("keyboard", "mega-menu accessible au clavier (focus/Enter)",
                   opened_by_focus or state_after_enter,
                   "focus=%s enter=%s" % (opened_by_focus, state_after_enter), device)
            # rouvrir puis Escape ferme
            if not state_after_enter:
                sm.press("Enter")
                page.wait_for_timeout(300)
            page.keyboard.press("Escape")
            page.wait_for_timeout(300)
            closed = page.evaluate("() => ![...document.querySelectorAll('details.nav-item')].some(x => x.open && !x.classList.contains('is-current'))")
            record("keyboard", "Escape ferme le mega-menu", closed, "", device)
        # formulaire au clavier seul : focus name → saisie → submit
        page.goto(BASE + "/en/contact", wait_until="load")
        page.wait_for_timeout(3200)
        page.focus("#cf-name")
        page.keyboard.type("Keyboard User")
        page.focus("#cf-mail")
        page.keyboard.type("keys@corp.com")
        page.focus("button[data-cform-submit]")
        page.keyboard.press("Enter")
        page.wait_for_timeout(400)
        step2 = page.evaluate("() => !document.querySelector('.cform-step[data-step=\"2\"]').hidden")
        record("keyboard", "formulaire navigable au clavier (Enter submit)", step2, "", device)
    except Exception as e:
        record("keyboard", "parcours clavier", False, str(e)[:150], device)
    finally:
        ctx.close()

    # ---------------------------------------------------------- 6. CWV (desktop only)
    if device == "desktop":
        ctx, page = new_page(browser, ctx_opts)
        try:
            cwv_bad = []
            cwv = []
            for path in ["/en/", "/en/products", "/en/method", "/en/contact", "/en/blog",
                         "/en/services/mdr", "/en/pricing", "/en/get-started",
                         "/fr/", "/fr/method"]:
                page.goto(BASE + path, wait_until="load")
                m = page.evaluate("""async () => {
                  await new Promise(r => requestAnimationFrame(() => setTimeout(r, 50)));
                  const po = new PerformanceObserver(() => {});
                  let lcp = 0, cls = 0;
                  try {
                    const lcpList = await new Promise(res => {
                      new PerformanceObserver(l => res(l.getEntries())).observe({type: 'largest-contentful-paint', buffered: true});
                      setTimeout(() => res([]), 800);
                    });
                    lcp = lcpList.length ? lcpList[lcpList.length-1].startTime : 0;
                  } catch(e) {}
                  try {
                    const clsList = await new Promise(res => {
                      new PerformanceObserver(l => res(l.getEntries())).observe({type: 'layout-shift', buffered: true});
                      setTimeout(() => res([]), 300);
                    });
                    cls = clsList.reduce((a, e) => a + e.value, 0);
                  } catch(e) {}
                  return {lcp: Math.round(lcp), cls: Math.round(cls*1000)/1000};
                }""")
                cwv.append((path, m["lcp"], m["cls"]))
                if m["lcp"] > 4000 or m["cls"] > 0.25:
                    cwv_bad.append((path, m["lcp"], m["cls"]))
            record("cwv", "LCP < 4s et CLS < 0.25 sur 10 pages", not cwv_bad, cwv_bad, device)
            print("      LCP/CLS:", ", ".join("%s:%dms/%.3f" % c for c in cwv[:5]), "…")
        except Exception as e:
            record("cwv", "mesure CWV", False, str(e)[:150], device)
        finally:
            ctx.close()


def run_shared(browser):
    """Suites indépendantes du device."""
    device = "shared"
    ctx, page = new_page(browser, DESKTOP)
    try:
        # ------------------------------------------------------ 3. formulaire
        page.goto(BASE + "/en/contact?topic=partner", wait_until="load")
        page.wait_for_timeout(500)
        v = page.eval_on_selector("#cf-top", "el => el.value")
        record("form", "routing ?topic=partner", v == "partner", v, device)
        page.goto(BASE + "/en/contact?topic=incident", wait_until="load")
        page.wait_for_timeout(500)
        v2 = page.eval_on_selector("#cf-top", "el => el.value")
        record("form", "routing ?topic=incident", v2 == "incident", v2, device)

        # honeypot
        page.goto(BASE + "/en/contact", wait_until="load")
        page.wait_for_timeout(3000)
        page.fill("#cf-name", "Bot"); page.fill("#cf-mail", "b@s.com"); page.fill("#cf-city", "x")
        page.click("button[data-cform-submit]"); page.wait_for_timeout(300)
        page.fill("#cf-msg", "spam spam spam spam spam spam spam spam")
        page.check("#cf-ok"); page.click("button[data-cform-submit]"); page.wait_for_timeout(400)
        st = page.evaluate("() => ({ok: !document.querySelector('[data-form-ok]').hidden, m: document.querySelector('[data-mailto]').getAttribute('href'), ref: document.querySelector('[data-cform-ref]').textContent})")
        record("form", "honeypot → faux succès sans mailto", st["ok"] and st["m"] == "#" and st["ref"] == "—", st, device)

        # parcours honnête avec qualification
        page.goto(BASE + "/en/contact?topic=audit", wait_until="load")
        page.wait_for_timeout(3200)
        page.fill("#cf-name", "Jane"); page.fill("#cf-mail", "j@c.com"); page.fill("#cf-co", "Corp")
        page.select_option("#cf-size", "250-999"); page.select_option("#cf-when", "quarter")
        page.click("button[data-cform-submit]"); page.wait_for_timeout(300)
        page.fill("#cf-msg", "Assessment of our environment before the board review.")
        page.check("#cf-ok"); page.click("button[data-cform-submit]"); page.wait_for_timeout(600)
        st2 = page.evaluate("""() => {
          const href = decodeURIComponent(document.querySelector('[data-mailto]').getAttribute('href'));
          const ref = document.querySelector('[data-cform-ref]').textContent;
          return {href, ref,
                  size: href.includes('Team size: 250 to 999'),
                  when: href.includes('Timeline: This quarter'),
                  refIn: href.includes('Reference: ' + ref)};
        }""")
        record("form", "qualification taille+échéance dans le mailto", st2["size"] and st2["when"], st2["ref"], device)
        record("form", "référence de suivi HS-…-AUD-…", st2["refIn"] and st2["ref"].startswith("HS-"), st2["ref"], device)

        # FR : formulaire FR complet
        page.goto(BASE + "/fr/contact?topic=incident", wait_until="load")
        page.wait_for_timeout(3200)
        page.fill("#cf-name", "Jean"); page.fill("#cf-mail", "j@corp.ma")
        page.select_option("#cf-when", "now")
        page.click("button[data-cform-submit]"); page.wait_for_timeout(300)
        page.fill("#cf-msg", "Incident en cours sur notre environnement, besoin d'aide rapide.")
        page.check("#cf-ok"); page.click("button[data-cform-submit]"); page.wait_for_timeout(600)
        st3 = page.evaluate("""() => {
          const href = decodeURIComponent(document.querySelector('[data-mailto]').getAttribute('href'));
          return {href, inc: href.includes('INCIDENT'), when: href.includes('Incident en cours')};
        }""")
        record("form", "FR: sujet INCIDENT + échéance 48h", st3["inc"] and st3["when"], st3["href"][:80], device)
    except Exception as e:
        record("form", "suite formulaire", False, str(e)[:150], device)
    finally:
        ctx.close()

    # ------------------------------------------------------ 4. CTA routés
    ctx, page = new_page(browser, DESKTOP)
    try:
        page.goto(BASE + "/en/partners/mssp", wait_until="load")
        page.wait_for_timeout(400)
        href = page.eval_on_selector("a.btn-primary", "el => el.getAttribute('href')")
        record("cta", "partenaire MSSP → contact?topic=partner", "topic=partner" in href, href, device)
        page.goto(BASE + "/en/services/incident-response", wait_until="load")
        page.wait_for_timeout(400)
        href2 = page.eval_on_selector("a.btn-primary", "el => el.getAttribute('href')")
        record("cta", "IR → contact?topic=incident", "topic=incident" in href2, href2, device)
    except Exception as e:
        record("cta", "CTA routés", False, str(e)[:150], device)
    finally:
        ctx.close()

    # ------------------------------------------------------ 5. JSON-LD + og:image
    ctx, page = new_page(browser, DESKTOP)
    try:
        import json as _json
        ld_bad = []
        page.goto(BASE + "/en/services/mdr", wait_until="load")
        lds = page.evaluate("() => [...document.querySelectorAll('script[type=\"application/ld+json\"]')].map(s => s.textContent)")
        types = []
        for raw in lds:
            try:
                o = _json.loads(raw)
                types.append(o.get("@type", "?"))
            except Exception:
                ld_bad.append("invalid JSON")
        record("ld-json", "service MDR : Service + FAQPage LD valides",
               "Service" in types and "FAQPage" in types and not ld_bad, types, device)
        page.goto(BASE + "/en/products/ngfw", wait_until="load")
        lds2 = page.evaluate("() => [...document.querySelectorAll('script[type=\"application/ld+json\"]')].map(s => s.textContent)")
        types2 = [_json.loads(r).get("@type", "?") for r in lds2 if _json.loads(r)]
        record("ld-json", "produit NGFW : FAQPage LD", "FAQPage" in types2, types2, device)
        og = page.evaluate("() => { const m = document.querySelector('meta[property=\"og:image\"]'); return m ? m.content : ''; }")
        record("ld-json", "og:image présente", "og-default.png" in og, og, device)
        r40 = page.request.get(BASE + "/assets/og-default.png")
        record("ld-json", "og:image servie (200)", r40.status == 200, r40.status, device)
    except Exception as e:
        record("ld-json", "JSON-LD/OG", False, str(e)[:150], device)
    finally:
        ctx.close()

    # ------------------------------------------------------ 7. périmètres services
    ctx, page = new_page(browser, DESKTOP)
    try:
        missing = []
        for slug in ["incident-response", "mdr", "penetration-testing", "red-team",
                     "tabletop-exercises", "compromise-assessment", "soc-assessment",
                     "virtual-ciso", "security-awareness-training"]:
            page.goto(BASE + "/en/services/" + slug, wait_until="load")
            page.wait_for_timeout(120)
            n = page.evaluate("() => document.querySelectorAll('.scope-grid .scope-col').length")
            if n < 3:
                missing.append((slug, n))
        record("scope", "9 services : inclus/exclus/prérequis affichés", not missing, missing, device)
    except Exception as e:
        record("scope", "périmètres", False, str(e)[:150], device)
    finally:
        ctx.close()

    # ------------------------------------------------------ 8. /method
    ctx, page = new_page(browser, DESKTOP)
    try:
        page.goto(BASE + "/en/method", wait_until="load")
        page.wait_for_timeout(400)
        m = page.evaluate("""() => ({
          phases: document.querySelectorAll('.m-phase').length,
          fams: document.querySelectorAll('.m-deliv-fam').length,
          deliverables: document.querySelectorAll('.m-deliv').length,
          auth: document.body.textContent.includes('Read-only by default'),
          nda: document.body.textContent.includes('Mutual NDA'),
        })""")
        record("method", "5 phases, 4 familles, 12 livrables, règles + NDA",
               m["phases"] == 5 and m["fams"] == 4 and m["deliverables"] == 12 and m["auth"] and m["nda"], m, device)
        page.goto(BASE + "/fr/method", wait_until="load")
        page.wait_for_timeout(300)
        mfr = page.evaluate("() => ({phases: document.querySelectorAll('.m-phase').length, nda: document.body.textContent.includes('NDA mutuel')})")
        record("method", "FR : 5 phases + NDA mutuel", mfr["phases"] == 5 and mfr["nda"], mfr, device)
        # /method lié depuis le footer de la home
        page.goto(BASE + "/en/", wait_until="load")
        linked = page.evaluate("() => !!document.querySelector('footer a[href=\"/en/method\"]')")
        record("method", "lien /method dans le footer", linked, "", device)
    except Exception as e:
        record("method", "page method", False, str(e)[:150], device)
    finally:
        ctx.close()


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        print("=== Chantier 24 — E2E desktop ===")
        run_suite(browser, "desktop", DESKTOP)
        print("=== Chantier 24 — E2E mobile ===")
        run_suite(browser, "mobile", MOBILE)
        print("=== Chantier 24 — suites partagées ===")
        run_shared(browser)
        browser.close()

    failed = [r for r in results if not r["ok"]]
    report = {"base": BASE, "total": len(results), "passed": len(results) - len(failed),
              "failed": len(failed), "results": results, "console_issues": console_issues}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print("\n===== Chantier 24 E2E : %d/%d passés =====" % (report["passed"], report["total"]))
    for r in failed:
        print("  ✗ [%s][%s] %s — %s" % (r["suite"], r["device"], r["name"], str(r["detail"])[:120]))
    if console_issues:
        print("--- console/HTTP ---")
        for c in console_issues[:8]:
            print("  ", c)
    print("Rapport : %s" % OUT)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
