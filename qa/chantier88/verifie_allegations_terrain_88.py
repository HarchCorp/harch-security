#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verifie_allegations_terrain_88.py — vérifie au DOM les allégations VLM terrain.

Allégations à instruire (protocole 85/87/88 : une allégation VLM ne devient
défaut qu'après vérification DOM) :
  A. sol-mech : espacement incohérent onglet III vs II ; chevrons ambigus.
  B. sol-wizard : état sélectionné invisible après choix ; poids publiés.
  C. ind-rank : carte 3 quasi invisible (opacité) après le tri.
"""
import json
from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
OUT = "qa/chantier88/verifie_allegations_terrain.json"

facts = {}

with sync_playwright() as pw:
    b = pw.chromium.launch()

    # ---- A. sol-mech onglets ----
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.goto(BASE + "/en/solutions/ransomware-defense", wait_until="load")
    pg.wait_for_timeout(600)
    pg.locator("[data-f88-step]").nth(1).click()
    pg.wait_for_timeout(400)
    facts["sol_mech_tabs"] = pg.evaluate("""() => {
        const steps = [...document.querySelectorAll('[data-f88-step]')];
        return steps.map(s => {
            const r = s.getBoundingClientRect();
            return {text: (s.textContent || '').trim().slice(0, 30),
                    x: Math.round(r.x), w: Math.round(r.width),
                    y: Math.round(r.y), h: Math.round(r.height),
                    aria: s.getAttribute('aria-selected')};
        });
    }""")
    # caractères réellement présents dans chaque libellé d'onglet
    facts["sol_mech_tab_text"] = pg.evaluate(
        "() => [...document.querySelectorAll('[data-f88-step]')].map(s => JSON.stringify(s.textContent.trim()))")

    # ---- B. sol-wizard état sélectionné + poids ----
    pg.goto(BASE + "/en/solutions", wait_until="load")
    pg.wait_for_timeout(600)
    facts["wizard_opt_count"] = pg.evaluate(
        "() => document.querySelectorAll('.v26-opt').length")
    pg.locator(".v26-opt").nth(1).click()
    pg.wait_for_timeout(400)
    facts["wizard_after_click"] = pg.evaluate("""() => {
        const opts = [...document.querySelectorAll('.v26-opt')];
        const w = document.querySelector('.v26-wizard') || document.body;
        return {
            opt_states: opts.map(o => ({
                selected: o.getAttribute('aria-pressed') || o.getAttribute('aria-checked')
                          || o.className,
                checked_box: o.querySelector('input[type=checkbox], input[type=radio]')
                             ? (o.querySelector('input[type=checkbox], input[type=radio]').checked
                                || o.querySelector('input').dataset.state || 'n/a') : null,
            })),
            data_attrs: opts.slice(0, 4).map(o => ({
                weights: o.dataset.w || o.dataset.weights || null,
                data_state: o.dataset.state || null,
                outer: o.outerHTML.slice(0, 200)})),
            weights_published_in_html: document.querySelector('.v26-wizard')
                ? document.querySelector('.v26-wizard').outerHTML.match(/data-w/g) ?
                  document.querySelector('.v26-wizard').outerHTML.match(/data-w/g).length : 0 : 0,
        };
    }""")

    # ---- C. ind-rank opacité des cartes après tri ----
    pg.goto(BASE + "/en/industries", wait_until="load")
    pg.wait_for_timeout(800)
    pg.click('[data-f88-rank-btn="vol"]')
    pg.wait_for_timeout(1800)  # laisse finir les transitions de reveal
    facts["ind_cards_opacity"] = pg.evaluate("""() => {
        const cards = [...document.querySelectorAll('[data-f88-rank-card], .f88-rankcard, .v26-card')]
            .filter(c => c.offsetParent !== null).slice(0, 12);
        return cards.map(c => ({
            t: (c.textContent || '').trim().slice(0, 22),
            op: getComputedStyle(c).opacity,
            vis: getComputedStyle(c).visibility,
            cls: c.className.split(' ').slice(0, 3).join(' ')}));
    }""")
    b.close()

with open(OUT, "w", encoding="utf-8") as fh:
    json.dump(facts, fh, ensure_ascii=False, indent=1)
print(json.dumps(facts, ensure_ascii=False, indent=1)[:3000])
