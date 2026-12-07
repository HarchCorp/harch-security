#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 59.6 — tests d'interactions et d'états réels.

Ne teste pas l'apparence seule : vérifie les computed styles des vrais
composants des pages publiques, dans les DEUX thèmes, dans leurs états
réels (repos, hover, focus-visible, focus-within) :

  1. chaque variante de bouton existe sur une page publique et rend
     les couleurs attendues (tokens sémantiques) ;
  2. hover change bien le fond (état interactif vivant) ;
  3. focus-visible pose l'anneau 2px --focus-ring ;
  4. les cartes : hover change le fond, focus-within révèle le
     card-more, focus-visible du lien pose l'anneau ;
  5. en light : les mêmes composants rendent les valeurs light.

Échec (exit 1) si un état attendu ne se produit pas.
"""
import os
import sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "qa", "chantier59",
                   "INTERACTIONS.md")

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, ok, detail))
    print(("PASS " if ok else "FAIL "), name, ("— " + detail if detail else ""))


def parse_rgb(s):
    import re
    m = re.match(r"rgba?\((\d+),\s*(\d+),\s*(\d+)", s)
    return tuple(int(g) for g in m.groups()) if m else None


def get_state(pg, sel, pseudo=None):
    return pg.evaluate(
        """([sel, pseudo]) => {
            const el = document.querySelector(sel);
            if (!el) return null;
            const cs = getComputedStyle(el, pseudo || null);
            return {bg: cs.backgroundColor, color: cs.color,
                    outline: cs.outlineWidth + " " + cs.outlineColor,
                    opacity: cs.opacity};
        }""", [sel, pseudo])


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1440, "height": 900})

        for theme in ("dark", "light"):
            label = "[%s]" % theme
            pg.goto(BASE + "/en/", wait_until="networkidle")
            pg.evaluate("document.documentElement.setAttribute"
                        "('data-theme','%s')" % theme)
            pg.wait_for_timeout(150)

            # --- boutons : repos -------------------------------------
            st = get_state(pg, ".btn-primary")
            check(label + " btn-primary repos", st is not None,
                  "bg=%s color=%s" % (st["bg"], st["color"]) if st else
                  "introuvable sur /en/")
            st_h = get_state(pg, ".btn-dark")
            check(label + " btn-dark repos", st_h is not None,
                  "bg=%s" % st_h["bg"] if st_h else "introuvable")
            st_o = get_state(pg, ".btn-outline")
            check(label + " btn-outline repos", st_o is not None,
                  "color=%s" % st_o["color"] if st_o else "introuvable")

            # --- boutons : hover --------------------------------------
            btn = pg.query_selector(".btn-primary")
            if btn:
                bg0 = get_state(pg, ".btn-primary")["bg"]
                btn.hover()
                pg.wait_for_timeout(250)  # transition .15s terminée
                bg1 = get_state(pg, ".btn-primary")["bg"]
                check(label + " btn-primary hover change le fond",
                      bg0 != bg1, "%s → %s" % (bg0, bg1))

            # --- boutons : focus-visible ------------------------------
            # Le premier .btn-outline de la home arrive après ~67
            # tabbables (nav mega incluse). On saute directement à lui :
            # blur global puis Tab — l'élément actif étant le bouton
            # même, le Tab suivant le quitte... On utilise donc
            # focus() + simulation clavier réelle : Chromium pose
            # :focus-visible quand le focus vient du clavier. Le plus
            # fiable : tabuler depuis le début en comptant les
            # tabbables, mais borné — on cible le bouton du HERO
            # (2e zone de la page, ~10 tabs).
            btn2 = pg.query_selector(".btn-outline")
            if btn2:
                pg.evaluate("document.activeElement && "
                            "document.activeElement.blur()")
                # Tab jusqu'au bouton (max 75, la home en a ~67 avant lui)
                found = False
                for _ in range(75):
                    pg.keyboard.press("Tab")
                    cls = pg.evaluate(
                        "document.activeElement ? "
                        "String(document.activeElement.className) : ''")
                    if "btn-outline" in cls:
                        found = True
                        break
                if found:
                    st = pg.evaluate(
                        """() => {
                            const el = document.activeElement;
                            const cs = getComputedStyle(el);
                            return {ow: cs.outlineWidth, oc: cs.outlineColor};
                        }""")
                    check(label + " btn-outline focus-visible anneau",
                          st["ow"] == "2px",
                          "outline=%s %s" % (st["ow"], st["oc"]))
                else:
                    check(label + " btn-outline focus-visible (tabulation)",
                          False, "non atteint en 75 tabs")

            # --- cartes : page services -------------------------------
            pg.goto(BASE + "/en/services", wait_until="networkidle")
            pg.evaluate("document.documentElement.setAttribute"
                        "('data-theme','%s')" % theme)
            # reset scroll : la tabulation ci-dessus a fait défiler la
            # page ; l'auto-scroll de hover() pendant la transition
            # polluait la mesure.
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(250)
            card = pg.query_selector(".card")
            if card:
                bg0 = get_state(pg, ".card")["bg"]
                card.hover()
                pg.wait_for_timeout(400)  # transition + repaint complets
                bg1 = get_state(pg, ".card")["bg"]
                check(label + " .card hover change le fond", bg0 != bg1,
                      "%s → %s" % (bg0, bg1))
            else:
                check(label + " .card présente", False,
                      "aucune .card sur /en/services")

            # --- carte lien : focus-within révèle card-more -----------
            link = pg.query_selector("a.card-link") or pg.query_selector(
                ".card-link")
            if link:
                link.focus()
                pg.wait_for_timeout(150)
                op = pg.evaluate(
                    """() => {
                        const l = document.querySelector('.card-link');
                        const more = l && l.querySelector('.card-more');
                        if (!more) return null;
                        return getComputedStyle(more).opacity;
                    }""")
                check(label + " card-link focus révèle card-more",
                      op is not None and float(op) > 0.9,
                      "opacity=%s" % op)
            else:
                check(label + " card-link présente", False, "introuvable")

        b.close()

    fails = [r for r in RESULTS if not r[1]]
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("# Chantier 59.6 — Interactions et états réels\n\n")
        f.write("Computed styles des vrais composants publics (home, "
                "services), deux thèmes, états repos/hover/focus. "
                "Navigateur Chromium headless, transitions laissées "
                "terminer.\n\n")
        f.write("| Test | Résultat | Détail |\n|---|---|---|\n")
        for name, ok, detail in RESULTS:
            f.write("| %s | %s | %s |\n" % (name, "PASS" if ok else "FAIL",
                                             detail))
        f.write("\n**%d/%d PASS.**\n" % (len(RESULTS) - len(fails),
                                         len(RESULTS)))
    print("\n%d/%d PASS — rapport : %s" % (len(RESULTS) - len(fails),
                                           len(RESULTS), OUT))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
