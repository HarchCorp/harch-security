#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""recapture_terrain_88.py — secondes captures terrain, protocole corrigé.

Les 6 allégations VLM FAIL instruites : 4 relèvent du protocole de capture
(méga-menu ouvert, contenu sous le pli, fade stagger non terminé), 2 sont
réfutées au DOM (espacement onglets mesuré égal, chevrons inexistants).
Ce script refait les captures fautives en protocole corrigé :
  1. pqc-quad   : méga-menu fermé (ESC) avant capture
  2. about-tl   : scroll jusqu'à la timeline
  3. prod-sheet-fr : scroll jusqu'à la table comparateur + statut
  4. ind-rank   : attendre la fin du stagger (1.4 s) après le tri
  5. sol-wizard : sélection visible dans la question active (case remplie)
Puis relance VLM sur ces captures.
"""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
OUT = "qa/chantier88/terrain"
os.makedirs(OUT, exist_ok=True)

facts = {}

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 800})

    # 1. pqc-quad : méga-menu fermé
    pg.goto(BASE + "/en/pqc", wait_until="load")
    pg.wait_for_timeout(700)
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(300)
    menu_open = pg.evaluate("() => {const m = document.querySelector('.nav-wrap.is-open, [data-mega].is-open, .mega.is-open'); return m ? true : false;}")
    facts["pqc_menu_open_after_esc"] = menu_open
    pg.screenshot(path=os.path.join(OUT, "pqc-quad-en-d.png"))
    print("pqc-quad recaptured (menu_open=%s)" % menu_open)

    # 2. about-tl : scroll jusqu'à la timeline
    pg.goto(BASE + "/en/about", wait_until="load")
    pg.wait_for_timeout(700)
    ok = pg.evaluate("""() => {
        const t = document.querySelector('.f88-tl, [data-f88-tl], .timeline, [class*="tl-"]');
        if (!t) return 'no-tl-selector';
        t.scrollIntoView({block:'start'});
        return 'ok-' + t.className;
    }""")
    pg.wait_for_timeout(900)
    facts["about_tl_selector"] = ok
    pg.screenshot(path=os.path.join(OUT, "about-tl-en-d.png"))
    print("about-tl recaptured (%s)" % ok[:60])

    # 3. prod-sheet-fr : scroll statut + table
    pg.goto(BASE + "/fr/products/edr", wait_until="load")
    pg.wait_for_timeout(700)
    pg.evaluate("() => {const t = document.querySelector('[data-v26-table]'); if (t) t.scrollIntoView({block:'center'});}")
    pg.wait_for_timeout(900)
    pg.screenshot(path=os.path.join(OUT, "prod-sheet-fr-d.png"))
    print("prod-sheet-fr recaptured (table centered)")

    # 4. ind-rank : stagger terminé
    pg.goto(BASE + "/en/industries", wait_until="load")
    pg.wait_for_timeout(700)
    pg.evaluate("() => {const g = document.querySelector('[data-f88-rank-grid]'); if (g) g.scrollIntoView({block:'start'});}")
    pg.wait_for_timeout(900)
    pg.click('[data-f88-rank-btn="vol"]')
    pg.wait_for_timeout(1400)
    facts["ind_cards_opacity"] = pg.evaluate("""() => {
        const cards = [...document.querySelectorAll('.f88-rank-card')].slice(0, 9);
        return cards.map(c => ({
            t: (c.textContent || '').trim().slice(0, 20),
            op: getComputedStyle(c).opacity}));
    }""")
    pg.screenshot(path=os.path.join(OUT, "ind-rank-en-d.png"))
    print("ind-rank recaptured; opacities:",
          [c["op"] for c in facts["ind_cards_opacity"]])

    # 5. sol-wizard : option sélectionnée visible (case acide remplie)
    pg.goto(BASE + "/en/solutions", wait_until="load")
    pg.wait_for_timeout(700)
    pg.evaluate("() => {const w = document.querySelector('.v26-wizard'); if (w) w.scrollIntoView({block:'start'});}")
    pg.wait_for_timeout(600)
    pg.locator(".v26-opt").nth(1).click()
    pg.wait_for_timeout(500)
    facts["wizard_selected_box"] = pg.evaluate("""() => {
        const sel = document.querySelector('.v26-opt[aria-pressed="true"]');
        if (!sel) return {present: false};
        const box = sel.querySelector('.v26-opt__box');
        const cs = getComputedStyle(box, '::after');
        return {present: true, after_content: cs.content,
                after_bg: cs.backgroundColor, label: sel.textContent.trim().slice(0, 40)};
    }""")
    pg.screenshot(path=os.path.join(OUT, "sol-wizard-en-d.png"))
    print("sol-wizard recaptured; selected box:", facts["wizard_selected_box"])

    b.close()

with open("qa/chantier88/recapture_facts_88.json", "w", encoding="utf-8") as fh:
    json.dump(facts, fh, ensure_ascii=False, indent=1)
print("\nfacts écrits")
