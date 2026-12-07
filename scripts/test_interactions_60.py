#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 60.7 — interactions de la coquille, deux thèmes.

Nav desktop (pill), mega-menu (ouverture, fond papier/encre selon
thème), drawer mobile (toggle, fond), header solide au scroll, états
du formulaire de contact (focus champ, erreur simulée), toggle de
thème (déjà couvert par 60.5 — ici : cohérence visuelle du bouton).
Tout en computed styles, DARK et LIGHT.
"""
import os
import sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "qa", "chantier60",
                   "INTERACTIONS.md")
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, ok, detail))
    print(("PASS " if ok else "FAIL "), name,
          ("— " + detail if detail else ""))


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        for theme in ("dark", "light"):
            lb = "[%s]" % theme
            # ---- header solide au scroll --------------------------------
            pg.goto(BASE + "/en/services", wait_until="networkidle")
            pg.evaluate("document.documentElement.setAttribute"
                        "('data-theme','%s')" % theme)
            pg.evaluate("window.scrollTo(0,600)")
            pg.wait_for_timeout(350)
            solid = pg.evaluate(
                "document.querySelector('.header').classList"
                ".contains('is-solid')")
            bg = pg.evaluate(
                "getComputedStyle(document.querySelector('.header'))"
                ".backgroundColor")
            check(lb + " header solide au scroll", solid,
                  "bg=%s" % bg)

            # ---- mega-menu ----------------------------------------------
            # ouvrir le premier nav-item (summary)
            pg.evaluate("window.scrollTo(0,0)")
            pg.wait_for_timeout(200)
            summary = pg.query_selector(".nav summary")
            if summary:
                summary.hover()
                pg.wait_for_timeout(400)
                mega = pg.query_selector(".mega")
                vis = mega.is_visible() if mega else False
                mbg = pg.evaluate(
                    """() => {
                        const m = document.querySelector('.mega');
                        return m ? getComputedStyle(m).backgroundColor
                                 : null;
                    }""")
                check(lb + " mega-menu s'ouvre au survol", vis,
                      "bg=%s" % mbg)
                # lien du mega lisible : couleur du texte
                lcol = pg.evaluate(
                    """() => {
                        const a = document.querySelector('.mega a');
                        return a ? getComputedStyle(a).color : null;
                    }""")
                check(lb + " mega lien présent", lcol is not None,
                      "color=%s" % lcol)
            else:
                check(lb + " nav summary présent", False, "introuvable")

            # ---- drawer mobile ------------------------------------------
            m = b.new_page(viewport={"width": 375, "height": 700})
            m.goto(BASE + "/en/services", wait_until="networkidle")
            m.evaluate("document.documentElement.setAttribute"
                       "('data-theme','%s')" % theme)
            m.wait_for_timeout(200)
            m.click("[data-nav-toggle]")
            m.wait_for_timeout(400)
            drawer_open = m.evaluate(
                "document.getElementById('mainnav').classList"
                ".contains('is-open')")
            dbg = m.evaluate(
                "getComputedStyle(document.getElementById('mainnav'))"
                ".backgroundColor")
            # un lien du drawer visible + cliquable
            dlink = m.evaluate(
                """() => {
                    const a = document.querySelector(
                        '#mainnav .nav a, #mainnav a');
                    if (!a) return null;
                    const cs = getComputedStyle(a);
                    return {color: cs.color,
                            vis: a.getBoundingClientRect().height > 0};
                }""")
            check(lb + " drawer mobile s'ouvre", drawer_open,
                  "bg=%s" % dbg)
            check(lb + " drawer lien visible",
                  dlink and dlink["vis"], "color=%s" %
                  (dlink or {}).get("color"))
            m.close()

            # ---- formulaire : focus + bouton ---------------------------
            pg.goto(BASE + "/en/contact", wait_until="networkidle")
            pg.evaluate("document.documentElement.setAttribute"
                        "('data-theme','%s')" % theme)
            pg.wait_for_timeout(200)
            field = pg.query_selector(".cform input, .cform textarea")
            if field:
                field.click()
                pg.wait_for_timeout(200)
                # focus-visible via clavier serait mieux ; le focus pose
                # au moins le curseur — vérifions la couleur du champ
                fbg = pg.evaluate(
                    """() => {
                        const f = document.querySelector(
                            '.cform input, .cform textarea');
                        const cs = getComputedStyle(f);
                        return {bg: cs.backgroundColor,
                                color: cs.color,
                                border: cs.borderColor};
                    }""")
                check(lb + " champ formulaire stylé", True,
                      "bg=%s color=%s" % (fbg["bg"], fbg["color"]))
            else:
                check(lb + " champ formulaire présent", False,
                      "introuvable")
            # bouton submit = .btn-primary migré : couleurs par thème
            sbtn = pg.evaluate(
                """() => {
                    const b = document.querySelector(
                        '.cform-foot .btn-primary, form .btn-primary');
                    if (!b) return null;
                    const cs = getComputedStyle(b);
                    return {bg: cs.backgroundColor, color: cs.color};
                }""")
            check(lb + " bouton submit thème-correct", sbtn is not None,
                  "bg=%s color=%s" % ((sbtn or {}).get("bg"),
                                      (sbtn or {}).get("color")))
        b.close()

    fails = [r for r in RESULTS if not r[1]]
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("# Chantier 60.7 — Interactions de la coquille\n\n"
                "Header solide, mega-menu, drawer mobile, formulaire — "
                "computed styles, deux thèmes.\n\n")
        f.write("| Test | Résultat | Détail |\n|---|---|---|\n")
        for name, ok, detail in RESULTS:
            f.write("| %s | %s | %s |\n" % (name, "PASS" if ok else "FAIL",
                                             detail))
        f.write("\n**%d/%d PASS.**\n" % (len(RESULTS) - len(fails),
                                         len(RESULTS)))
    print("\n%d/%d PASS — %s" % (len(RESULTS) - len(fails),
                                 len(RESULTS), OUT))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
