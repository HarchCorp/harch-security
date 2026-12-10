#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dom_facts_88.py — Chantier 88 (WALL 4) : faits DOM des familles reconstruites.

Mesure, par chargement réel (Playwright, desktop 1920 + mobile 375) :
  - overflow horizontal (scrollWidth - clientWidth, px) — 0 exigé ;
  - erreurs console (hors favicon) — 0 exigé ;
  - éléments f88/v26 présents (couche vivante) ;
  - hauteur du document et compteurs d'interactifs cliquables.

Pages couvertes : les familles reconstruites (solutions, industries,
services, blog, produits, pqc hub, about, contact, hubs) × EN/FR,
desktop + mobile = 4 mesures par page.

Écrit qa/chantier88/dom_facts.json ; exit 1 si overflow > 0 ou erreur.
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8088"
OUT = "qa/chantier88/dom_facts.json"

PAGES = [
    "/en/solutions", "/en/solutions/ransomware-defense", "/en/solutions/zero-trust-transformation",
    "/en/industries", "/en/industries/financial-services", "/en/industries/energy-utilities",
    "/en/services", "/en/services/incident-response", "/en/services/pqc-readiness",
    "/en/blog", "/en/blog/ransomware-defense-fundamentals", "/en/blog/nist-ir-8547-what-changes",
    "/en/products", "/en/products/edr", "/en/products/post-quantum-scanner", "/en/products/sase",
    "/en/pqc", "/en/about", "/en/contact",
    "/fr/solutions", "/fr/solutions/ransomware-defense", "/fr/industries",
    "/fr/industries/healthcare", "/fr/services", "/fr/services/mdr",
    "/fr/blog/ransomware-defense-fundamentals", "/fr/products/edr",
    "/fr/pqc", "/fr/about", "/fr/contact",
]

VIEWPORTS = [("desktop", {"viewport": {"width": 1920, "height": 1080}}),
             ("mobile", {"viewport": {"width": 375, "height": 812}, "is_mobile": True,
                         "device_scale_factor": 2})]


def main():
    facts = []
    hard_fail = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for vp_name, vp in VIEWPORTS:
            ctx = browser.new_context(**vp)
            page = ctx.new_page()
            errors = []
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errors.append(str(e)))
            for path in PAGES:
                errors.clear()
                page.goto(BASE + path, wait_until="load")
                page.wait_for_timeout(220)
                m = page.evaluate("""() => {
                  const d = document.documentElement;
                  const interactive = document.querySelectorAll(
                    'button, [role=tab], [data-f88-step], a.f88-term, details.f88-acc summary, .v26-opt').length;
                  const f88 = document.querySelectorAll('[class*="f88-"]').length;
                  const v26 = document.querySelectorAll('[class*="v26-"]').length;
                  return {
                    h: d.scrollHeight,
                    overflow: Math.max(0, d.scrollWidth - d.clientWidth),
                    interactive: interactive, f88: f88, v26: v26,
                    title: document.title.slice(0, 70)
                  };
                }""")
                errs = [e for e in errors if "favicon" not in e and "404" not in e]
                fact = {"page": path, "vp": vp_name, **m, "console_errors": len(errs)}
                facts.append(fact)
                if m["overflow"] > 0 or errs:
                    hard_fail.append(fact)
            ctx.close()
        browser.close()

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(facts, f, ensure_ascii=False, indent=1)
    n = len(facts)
    ok = n - len(hard_fail)
    print("DOM facts: %d chargements — %d OK, %d en défaut" % (n, ok, len(hard_fail)))
    for f_ in hard_fail:
        print("  ✗ %s [%s] overflow=%dpx console=%d" % (f_["page"], f_["vp"], f_["overflow"], f_["console_errors"]))
    sys.exit(1 if hard_fail else 0)


if __name__ == "__main__":
    main()
