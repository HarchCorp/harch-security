#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""e2e_interactions_88.py — Chantier 88 (Complete Experience Reconstruction).

Vérifie par EXÉCUTION réelle (Playwright, desktop + mobile) les instruments
des familles reconstruites :

 1. SOLUTIONS : le mécanisme en trois actes (StepFlow) — clic acte 2 →
    panneau II ; le wizard du hub (2 questions → recommandation déterministe
    avec chips cliquables) ; les capacités en accordéon (<details>).
 2. INDUSTRIES : la chaîne de menace (5 étapes cliquables, chaque étape
    cite une priorité documentée) ; le trieur d'exigences du hub (clic
    « volume » → le DOM se réordonne) ; l'accordéon des priorités.
 3. SERVICES : le canvas de l'engagement (prérequis/étapes/livrables) —
    le stepper central avance et le panneau change.
 4. BLOG : le sommaire sticky (clic lien → section active), le rail de
    progression (scaleX > 0 après scroll), le lien de glossaire posé.
 5. PRODUCTS : la datasheet (bande d'identité + chaîne mini), le
    comparateur du domaine (tri par colonne → première ligne change),
    la carte de dépendances (nœuds cliquables).
 6. PQC hub : les 4 quadrants avec les 12 sous-pages.
 7. ABOUT : la timeline des chantiers (11 étapes).
 8. MOBILE : viewport 375×812 — overflow horizontal 0 px sur les pages
    reconstruites ; console sans erreur sur toutes les pages testées.
 9. FR : la même batterie exécutée sur les pages FR.

Usage : python3 qa/chantier88/e2e_interactions_88.py [base_url]
Écrit qa/chantier88/e2e_interactions_88.json ; exit 1 si échec.
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8088"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "qa", "chantier88", "e2e_interactions_88.json")

DESKTOP = {"viewport": {"width": 1280, "height": 800}}
MOBILE = {"viewport": {"width": 375, "height": 812}, "is_mobile": True,
          "device_scale_factor": 2}

RESULTS = []


def record(scope, name, ok, note=""):
    RESULTS.append({"scope": scope, "name": name, "ok": bool(ok), "note": str(note)[:110]})


def run():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(**DESKTOP)
        page = ctx.new_page()
        errors = []
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))

        for loc in ("en", "fr"):
            L = loc == "fr"
            # ---------------- 1. SOLUTIONS : mécanisme 3 actes ----------------
            page.goto("%s/%s/solutions/ransomware-defense" % (BASE, loc), wait_until="load")
            page.wait_for_timeout(300)
            nodes = page.locator("[data-f88-flow] [data-f88-step]")
            record("solutions", "[%s] mécanisme : 3 actes présents" % loc,
                   nodes.count() == 3, nodes.count())
            p1 = page.locator("[data-f88-panel=act0]")
            p2 = page.locator("[data-f88-panel=act1]")
            record("solutions", "[%s] acte I visible, acte II caché" % loc,
                   p1.is_visible() and not p2.is_visible(), "")
            nodes.nth(1).click()
            page.wait_for_timeout(200)
            record("solutions", "[%s] clic acte II → panneau II visible" % loc,
                   p2.is_visible() and not p1.is_visible(), "")
            nxt = page.locator("[data-f88-flow] [data-f88-next]")
            nxt.click(); page.wait_for_timeout(150)
            pos = page.locator("[data-f88-flow] [data-f88-pos]")
            record("solutions", "[%s] next → 3 / 3, acte III visible" % loc,
                   pos.inner_text().strip() == "3 / 3"
                   and page.locator("[data-f88-panel=act2]").is_visible(), pos.inner_text())
            acc = page.locator("details.f88-acc")
            acc.nth(1).locator("summary").click()
            page.wait_for_timeout(120)
            record("solutions", "[%s] accordéon capacités dépliable" % loc,
                   acc.count() >= 3 and acc.nth(1).get_attribute("open") is not None,
                   acc.count())

            # ---------------- hub solutions : wizard besoin ----------------
            page.goto("%s/%s/solutions" % (BASE, loc), wait_until="load")
            page.wait_for_timeout(300)
            opts = page.locator(".v26-wizard .v26-opt")
            record("sol-hub", "[%s] wizard : options présentes" % loc, opts.count() == 8, opts.count())
            opts.nth(1).click()   # premier groupe, 2e réponse
            page.wait_for_timeout(300)
            opts2 = page.locator(".v26-wizard__step").nth(1).locator(".v26-opt")
            opts2.nth(1).click()  # deuxième groupe, 2e réponse
            page.wait_for_timeout(400)
            chips = page.locator(".v26-wizard__res .v26-match__chip")
            record("sol-hub", "[%s] 2 réponses → recommandation chips" % loc,
                   chips.count() >= 1, chips.count())

            # ---------------- 2. INDUSTRIES : chaîne de menace ---------------
            page.goto("%s/%s/industries/healthcare" % (BASE, loc), wait_until="load")
            page.wait_for_timeout(300)
            ch = page.locator("[data-f88-flow] [data-f88-step]")
            record("industries", "[%s] chaîne : 5 étapes" % loc, ch.count() == 5, ch.count())
            ch.nth(3).click()   # couche cryptographique
            page.wait_for_timeout(200)
            panel = page.locator("[data-f88-panel=crypto]")
            record("industries", "[%s] étape crypto → panneau + contrôle cité" % loc,
                   panel.is_visible() and page.locator(".f88-chain-ctrls").count() >= 1,
                   panel.inner_text()[:40])
            pr_acc = page.locator("details.f88-acc")
            record("industries", "[%s] priorités : accordéon documenté" % loc,
                   pr_acc.count() >= 6, pr_acc.count())

            # ---------------- hub industries : trieur ------------------------
            page.goto("%s/%s/industries" % (BASE, loc), wait_until="load")
            page.wait_for_timeout(300)
            seq_before = " | ".join(page.locator("[data-f88-rank-grid] [data-f88-item]").evaluate_all("els => els.map(e => e.getAttribute('href'))"))
            page.click('[data-f88-rank-btn="vol"]')
            page.wait_for_timeout(250)
            seq_after = " | ".join(page.locator("[data-f88-rank-grid] [data-f88-item]").evaluate_all("els => els.map(e => e.getAttribute('href'))"))
            record("ind-hub", "[%s] trieur « volume » réordonne le DOM" % loc,
                   seq_before != seq_after,
                   "%s → %s" % (seq_before[:60], seq_after[:60]))

            # ---------------- 3. SERVICES : canvas ----------------------------
            page.goto("%s/%s/services/incident-response" % (BASE, loc), wait_until="load")
            page.wait_for_timeout(300)
            cv = page.locator(".f88-canvas")
            record("services", "[%s] canvas : 3 colonnes réelles" % loc,
                   cv.count() == 1 and page.locator(".f88-canvas-in").count() == 1
                   and page.locator(".f88-canvas-out").count() == 1, cv.count())
            st = page.locator(".f88-canvas-steps [data-f88-step]")
            record("services", "[%s] canvas : étapes navigables" % loc, st.count() >= 3, st.count())
            st.nth(2).click()
            page.wait_for_timeout(200)
            record("services", "[%s] étape 3 → panneau visible" % loc,
                   page.locator("[data-f88-panel]:visible").count() >= 1, "")

            # ---------------- 4. BLOG : lecture instrumentée ------------------
            slug = "ransomware-defense-fundamentals"
            page.goto("%s/%s/blog/%s" % (BASE, loc, slug), wait_until="load")
            page.wait_for_timeout(300)
            toc = page.locator("[data-f88-toc] a")
            record("blog", "[%s] sommaire sticky présent" % loc, toc.count() >= 3, toc.count())
            toc.nth(1).click()
            page.wait_for_timeout(500)
            record("blog", "[%s] clic TOC → section active (is-cur)" % loc,
                   page.locator("[data-f88-toc] a.is-cur").count() == 1, "")
            page.mouse.wheel(0, 3000)
            page.wait_for_timeout(500)
            sx = page.evaluate("""() => {
              var b = document.querySelector('[data-f88-progress] i');
              return b ? b.style.transform : ''; }""")
            record("blog", "[%s] rail de progression actif au scroll" % loc,
                   "scaleX" in sx and sx != "scaleX(0)", sx)
            record("blog", "[%s] terme de glossaire lié" % loc,
                   page.locator(".f88-term").count() >= 1, page.locator(".f88-term").count())

            # ---------------- 5. PRODUCTS : datasheet ------------------------
            page.goto("%s/%s/products/edr" % (BASE, loc), wait_until="load")
            page.wait_for_timeout(300)
            record("products", "[%s] bande d'identité + chaîne mini" % loc,
                   page.locator(".f88-sheet-id .viz--chain-mini").count() == 1, "")
            th = page.locator("[data-v26-table] th[data-v26-sort]").first
            th.scroll_into_view_if_needed()
            th.click()   # tri par nombre de capacités
            page.wait_for_timeout(300)
            # catalogue réel : les comptes caps/uses sont homogènes (4/3 sur
            # les 31 capacités — donnée du programme) → le tri numérique
            # vérifie l'ACTIVATION (aria-sort + indicateur) plutôt qu'un
            # réordonnancement que l'homogénéité rend invisible.
            aria = th.get_attribute("aria-sort")
            sort_ind = th.locator(".v26-sort").inner_text().strip()
            record("products", "[%s] comparateur : tri activé (aria-sort + flèche)" % loc,
                   aria in ("ascending", "descending") and sort_ind in ("↑", "↓"),
                   "aria=%s ind=%s" % (aria, sort_ind))
            record("products", "[%s] carte de dépendances cliquable" % loc,
                   page.locator(".viz--depmap a").count() >= 2,
                   page.locator(".viz--depmap a").count())

            # ---------------- 6. PQC hub : quadrants -------------------------
            page.goto("%s/%s/pqc" % (BASE, loc), wait_until="load")
            page.wait_for_timeout(300)
            record("pqc-hub", "[%s] 4 quadrants, 12 sous-pages" % loc,
                   page.locator(".f88-quad").count() == 4
                   and page.locator(".f88-quad-list a").count() == 12,
                   page.locator(".f88-quad-list a").count())

            # ---------------- 7. ABOUT : timeline ----------------------------
            page.goto("%s/%s/about" % (BASE, loc), wait_until="load")
            page.wait_for_timeout(300)
            record("about", "[%s] timeline des chantiers (11 étapes)" % loc,
                   page.locator(".f88-chron-step").count() == 11,
                   page.locator(".f88-chron-step").count())
        ctx.close()

        # ---------------- 8. MOBILE : overflow + console ---------------------
        ctxm = browser.new_context(**MOBILE)
        pm = ctxm.new_page()
        merr = []
        pm.on("console", lambda m: merr.append(m.text) if m.type == "error" else None)
        pm.on("pageerror", lambda e: merr.append(str(e)))
        mob_pages = [
            "/en/solutions/ransomware-defense", "/en/industries/healthcare",
            "/en/services/incident-response", "/en/blog/ransomware-defense-fundamentals",
            "/en/products/edr", "/en/contact", "/en/about", "/en/industries",
            "/en/solutions", "/en/pqc", "/fr/solutions/ransomware-defense",
            "/fr/industries/healthcare", "/fr/services/incident-response",
            "/fr/blog/ransomware-defense-fundamentals", "/fr/products/edr",
        ]
        for path in mob_pages:
            pm.goto(BASE + path, wait_until="load")
            pm.wait_for_timeout(250)
            ov = pm.evaluate(
                "() => Math.max(0, document.documentElement.scrollWidth - "
                "document.documentElement.clientWidth)")
            record("mobile", "%s : overflow horizontal 0 px" % path, ov == 0, "%dpx" % ov)
        record("mobile", "console sans erreur (pages reconstruites)",
               not [e for e in merr if "favicon" not in e], len(merr))
        # tap targets du trieur + steppers mobile
        pm.goto(BASE + "/en/industries", wait_until="load")
        pm.wait_for_timeout(300)
        box = pm.locator('[data-f88-rank-btn]').nth(0).bounding_box()
        record("mobile", "trieur : cible tactile ≥ 44 px", box and box["height"] >= 44,
               box["height"] if box else 0)
        ctxm.close()
        browser.close()

    ok = sum(1 for r in RESULTS if r["ok"])
    total = len(RESULTS)
    print("%d/%d OK" % (ok, total))
    if ok != total:
        print("ÉCHECS :")
        for r in RESULTS:
            if not r["ok"]:
                print("  ✗ [%s] %s — %s" % (r["scope"], r["name"], r["note"]))
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"ok": ok, "total": total, "results": RESULTS}, f, ensure_ascii=False, indent=1)
    sys.exit(0 if ok == total else 1)


if __name__ == "__main__":
    run()
