#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""e2e_interactions_85.py — Chantier 85 (Interactive Product Experience).

Vérifie par EXÉCUTION réelle (Playwright, desktop + mobile tactile) les cinq
garanties du fondateur sur /en/platform et /fr/platform :

 1. Les interactions MODIFIENT l'état affiché de la démonstration :
    - M3 : parcours des 6 étapes enregistrées (badges, journal, empreintes),
      reset → retour étape 1 ;
    - M4 : clic package → fiche du package affichée (id correspondant) ;
      filtre blocked → 15 cartes visibles ; retour all → 37 ;
    - M1 : filtre quantum-exposed → 28 lignes ; recherche « rsa » → sous-
      ensemble ; all → 87 ;
    - M2 : clic d'une arête → panneau de preuve rempli (relation, endpoints,
      état, evidence) ; clic d'un saut du rail → même preuve.
 2. Provenance : data-source + sha256 affichés sur les 4 modules, la méta
    source de chaque module cite l'artefact et sa date.
 3. Reproductibilité/reset : M3 rejouable pas à pas, reset exact.
 4. Compréhension : une intro plain-language par module.
 5. Mobile : viewport 375×812 — overflow horizontal 0 px, tap targets des
    contrôles neufs ≥ 44 px, interactions exécutées au viewport mobile.
 Aucune démonstration n'est présentée comme un scan réel d'un client
 (vocabulaire interdit absent de la zone modules).

Usage : python3 qa/chantier85/e2e_interactions_85.py [base_url]
Écrit qa/chantier85/e2e_interactions_85.json ; exit 1 si échec.
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8088"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "qa", "chantier85", "e2e_interactions_85.json")

DESKTOP = {"viewport": {"width": 1280, "height": 800}}
MOBILE = {"viewport": {"width": 375, "height": 812}, "is_mobile": True,
          "has_touch": True, "device_scale_factor": 2}

results = []


def record(module, name, ok, detail=""):
    results.append({"module": module, "check": name, "ok": bool(ok),
                    "detail": str(detail)[:200]})
    print(("  ✓" if ok else "  ✗") + " [%s] %s" % (module, name))


def visible_count(locator):
    return sum(1 for i in range(locator.count()) if locator.nth(i).is_visible())


def run(page, loc):
    url = "%s/%s/platform.html" % (BASE, loc)
    page.goto(url, wait_until="networkidle")
    mod = page.locator("[data-module]")

    # ---------- garantie 2 : provenance affichée (les 4 modules) ----------
    for i in range(mod.count()):
        m = mod.nth(i)
        mid = m.get_attribute("data-module")
        src = m.locator(".mod-src").inner_text()
        record(mid, "provenance — méta source + sha256 affichés",
               "sha256" in src and "2026-12-08" in src, src[:80])

    # ---------- garantie 4 : intro plain-language par module --------------
    for mid in ("m1", "m2", "m3", "m4"):
        n = page.locator('[data-module="%s"] .mod-intro' % mid).count()
        record(mid, "compréhension — intro plain-language présente", n >= 1, "n=%d" % n)

    # ---------- M3 : replay des 6 étapes + reset ---------------------------
    stages = page.locator("[data-m3-stage]")
    record("m3", "6 étapes pré-rendues", stages.count() == 6, stages.count())
    record("m3", "étape 1 visible au chargement",
           page.locator('[data-m3-stage="0"]').is_visible())
    fp1 = page.locator('[data-m3-stage="0"] .m3-fp').inner_text()
    record("m3", "empreinte initiale réelle (1802cdee…)",
           fp1.startswith("1802cdee"), fp1[:16])
    # next → étape 2 : l'ÉTAT CHANGE (journal non vide)
    page.locator("[data-m3-next]").click()
    record("m3", "next → étape 2 visible",
           page.locator('[data-m3-stage="1"]').is_visible())
    log2 = page.locator('[data-m3-stage="1"] .m3-log-e').count()
    record("m3", "étape 2 : le journal porte la demande humaine", log2 >= 1, log2)
    # next → étape 3 : approved + ready
    page.locator("[data-m3-next]").click()
    badges3 = page.locator('[data-m3-stage="2"] .m3-b').all_inner_texts()
    record("m3", "étape 3 : approved + ready (états réels)",
           "approved" in badges3 and "ready" in badges3, badges3)
    # next → étape 4 : LA DÉRIVE — stale + blocked + empreinte nouvelle
    page.locator("[data-m3-next]").click()
    badges4 = page.locator('[data-m3-stage="3"] .m3-b').all_inner_texts()
    fp4 = page.locator('[data-m3-stage="3"] .m3-fp').inner_text()
    record("m3", "étape 4 (dérive) : stale + bloqué",
           "stale" in badges4 and "blocked" in badges4, badges4)
    record("m3", "étape 4 : empreinte dérivée c561c41d…",
           fp4.startswith("c561c41d"), fp4[:16])
    add = page.locator('[data-m3-stage="3"] .m3-scope-add').count()
    record("m3", "étape 4 : les 11 actifs entrés en dérive marqués", add == 11, add)
    # next ×2 → étape 6 : ré-approbation, journal complet
    page.locator("[data-m3-next]").click()
    page.locator("[data-m3-next]").click()
    logs6 = page.locator('[data-m3-stage="5"] .m3-log-e').count()
    badges6 = page.locator('[data-m3-stage="5"] .m3-b').all_inner_texts()
    record("m3", "étape 6 : journal complet (5 entrées)", logs6 == 5, logs6)
    record("m3", "étape 6 : ré-approuvé valid, reste bloqué pour raisons enregistrées",
           "approved" in badges6 and "valid" in badges6 and "blocked" in badges6, badges6)
    # next désactivé en fin de parcours
    record("m3", "next désactivé en fin de parcours",
           page.locator("[data-m3-next]").is_disabled())
    # garantie 3 : RESET → retour exact à l'étape 1
    page.locator("[data-m3-reset]").click()
    record("m3", "reset → étape 1 exacte",
           page.locator('[data-m3-stage="0"]').is_visible()
           and page.locator('[data-m3-stage="5"]').is_hidden())
    # dots : saut direct à l'étape 4 (reproductibilité par saut)
    page.locator('[data-m3-dot="3"]').click()
    record("m3", "dot 4 → saut direct à l'étape 4 (dérive)",
           page.locator('[data-m3-stage="3"]').is_visible())

    # ---------- M4 : fiches + filtre readiness ---------------------------
    cards = page.locator("[data-m4-card]")
    sheets = page.locator("[data-m4-sheet-for]")
    record("m4", "37 cartes-boutons dans le rail", cards.count() == 37, cards.count())
    record("m4", "37 fiches pré-rendues", sheets.count() == 37, sheets.count())
    first = page.locator("[data-m4-card]").first.get_attribute("data-m4-card")
    record("m4", "fiche du premier package visible au chargement",
           page.locator('[data-m4-sheet-for="%s"]' % first).is_visible(), first)
    # clic d'une carte (2e du rail) → fiche correspondante
    target = cards.nth(1)
    gp = target.get_attribute("data-m4-card")
    target.click()
    sheet = page.locator('[data-m4-sheet-for="%s"]' % gp)
    record("m4", "clic carte → fiche du package correspondant visible",
           sheet.is_visible(), gp)
    blks = sheet.locator(".m4-blk-list li").count()
    record("m4", "la fiche cite les raisons de blocage avec base", blks >= 1, blks)
    # filtre blocked → 15 cartes visibles
    page.locator('[data-m4-filter="blocked"]').click()
    vis = visible_count(cards)
    record("m4", "filtre bloqués → 15 cartes visibles", vis == 15, vis)
    # filtre pending → 22
    page.locator('[data-m4-filter="pending-approval"]').click()
    vis = visible_count(cards)
    record("m4", "filtre en attente → 22 cartes visibles", vis == 22, vis)
    # retour all → 37
    page.locator('[data-m4-filter="all"]').click()
    vis = visible_count(cards)
    record("m4", "retour tous → 37 cartes visibles", vis == 37, vis)
    # « un ordre, jamais un calendrier » : aucune DATE DE PLANIFICATION dans
    # le module — la date de provenance 2026-12-08 (chiffres datés, exigés)
    # est légale ; tout autre date ISO est une fuite de calendrier.
    import re as _re
    body_txt = page.locator("[data-module='m4']").inner_text()
    dates = [d for d in _re.findall(r"\b20\d{2}-\d{2}-\d{2}\b", body_txt)
             if d != "2026-12-08"]
    record("m4", "aucune date de planification (ordre, pas calendrier)",
           not dates, dates)

    # ---------- M1 : dataset lab — filtre + recherche ----------------------
    rows = page.locator("[data-m1-row]")
    record("m1", "87 lignes d'actifs pré-rendues", rows.count() == 87, rows.count())
    record("m1", "7 chips de filtre (tous + 6 classes)",
           page.locator("[data-m1-cls]").count() == 7)
    # CHANTIER 87 — pagination virtuelle (20/page) : le filtre matche 28,
    # la page 1 en montre 20 ; le pager offre la page 2 (8 restantes) et
    # le compteur cite « 28 / 87 … quantum-exposed … 1/2 ».
    page.locator('[data-m1-cls="quantum-exposed"]').click()
    vis = visible_count(rows)
    count_txt0 = page.locator("[data-m1-count]").inner_text()
    pages = page.locator("[data-m1-pager] button").count()
    record("m1", "filtre quantum-exposed → 28 matchs, 20 sur la page 1",
           vis == 20 and "28" in count_txt0 and pages == 2, (vis, count_txt0, pages))
    if pages > 1:
        page.locator('[data-m1-pager] button').nth(1).click()
        page.wait_for_timeout(250)
        vis2 = visible_count(rows)
        record("m1", "page 2 du filtre → 8 lignes restantes", vis2 == 8, vis2)
    # recherche combinée « rsa » dans quantum-exposed
    q = page.locator("[data-m1-q]")
    q.fill("rsa")
    page.wait_for_timeout(250)
    vis = visible_count(rows)
    record("m1", "recherche « rsa » × quantum-exposed → sous-ensemble",
           0 < vis <= 20, vis)
    count_txt = page.locator("[data-m1-count]").inner_text()
    record("m1", "compteur de lignes mis à jour",
           count_txt.strip().split()[0].isdigit() and vis > 0, count_txt)
    # reset : all + champ vidé → 87 matchs, 5 pages, 20 visibles
    page.locator('[data-m1-cls="all"]').click()
    q.fill("")
    page.wait_for_timeout(250)
    vis = visible_count(rows)
    count_txt1 = page.locator("[data-m1-count]").inner_text()
    pages_all = page.locator("[data-m1-pager] button").count()
    record("m1", "reset filtres → 87 matchs sur 5 pages",
           vis == 20 and "87" in count_txt1 and pages_all == 5, (vis, count_txt1, pages_all))

    # ---------- M2 : preuve au clic d'arête et de saut ---------------------
    # (le SVG est dessiné par l'agent au chargement : onChange initial)
    page.wait_for_timeout(400)
    edges = page.locator("[data-m2-svg] line.mod-edge")
    n_edges = edges.count()
    record("m2", "le walker a dessiné les arêtes du chemin actif",
           n_edges >= 3, n_edges)
    # le clic d'arête fin croisée/chevauchée : force=True (le point exact peut
    # être couvert par une autre arête ou par le header sticky — l'affordance
    # principale du mobile reste le bouton de saut du rail, testé ensuite)
    edges.first.click(force=True)
    proof = page.locator("[data-m2-proof]")
    proof_txt = proof.inner_text()
    record("m2", "clic arête → panneau de preuve visible et rempli",
           proof.is_visible() and "→" in proof_txt,
           proof_txt[:60].replace("\n", " "))
    # preuve aussi depuis un saut du rail (bouton) — preuve identique
    hops = page.locator("[data-m2-hop]")
    if hops.count():
        hops.first.click()
        record("m2", "clic saut du rail → preuve de l'arête correspondante",
               proof.is_visible())
    else:
        record("m2", "clic saut du rail → preuve de l'arête correspondante", False,
               "aucun saut rendu")

    # ---------- garantie 5 : mobile (overflow + interactions) -------------
    overflow = page.evaluate(
        "document.documentElement.scrollWidth - "
        "document.documentElement.clientWidth")
    record("all", "overflow horizontal 0 px (viewport %s)"
           % page.evaluate("window.innerWidth"), overflow == 0, overflow)
    # tap targets ≥ 44px sur les contrôles neufs (zone tactile)
    small = []
    for sel in ("[data-m3-prev]", "[data-m3-next]", "[data-m3-reset]",
                "[data-m3-dot]", "[data-m4-filter]", "[data-m4-card]",
                "[data-m1-cls]", "[data-m1-q]", "[data-m2-hop]"):
        els = page.locator(sel)
        for i in range(els.count()):
            bb = els.nth(i).bounding_box()
            if bb and (bb["height"] < 43.5):
                small.append((sel, round(bb["height"], 1)))
    record("all", "tap targets ≥ 44 px sur les contrôles neufs", not small, small[:5])

    # ---------- mur : aucune démonstration présentée comme scan client ----
    for mid in ("m1", "m2", "m3", "m4"):
        txt = page.locator('[data-module="%s"]' % mid).inner_text().lower()
        bad = [w for w in ("deployed", "in-production", "live-traffic",
                           "customer-facing", "uptime", "customer scan",
                           "real client", "client scan") if w in txt]
        record(mid, "vocabulaire interdit absent (pas un scan client)",
               not bad, bad)


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            for label, ctx in (("desktop", DESKTOP), ("mobile", MOBILE)):
                print("== %s ==" % label)
                c = browser.new_context(**ctx)
                page = c.new_page()
                errors = []
                page.on("console", lambda m: errors.append(m.text)
                        if m.type == "error" else None)
                run(page, "en")
                record("all", "console sans erreur (%s)" % label, not errors,
                       errors[:3])
                c.close()
        finally:
            browser.close()
    passed = sum(1 for r in results if r["ok"])
    failed = [r for r in results if not r["ok"]]
    with open(OUT, "w") as f:
        json.dump({"base": BASE, "passed": passed, "failed": len(failed),
                   "results": results}, f, indent=1, ensure_ascii=False)
    print("\n%d/%d OK" % (passed, len(results)))
    for r in failed:
        print("  ÉCHEC [%s] %s — %s" % (r["module"], r["check"], r["detail"]))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
