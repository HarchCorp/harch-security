#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_live_contact.py — Chantier 37 : parcours complet du formulaire en production.

Playwright contre https://harchsecurity.tech :
  1. /en/contact : les deux étapes se remplissent, la soumission POSTe vers
     /api/lead (interceptée pour ne pas créer de faux lead) et le panneau de
     succès affiche la référence serveur + la note.
  2. /fr/contact : idem en français.
  3. Vérifie que la note de formulaire dit bien « submitted to Harch
     directly » (le mailto n'est plus le chemin primaire).
Interception obligatoire : on teste le MÉCANISME, on n'envoie pas de
fausses demandes réelles.
"""
import json
import sys

from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
import pathlib as _pl
OUT = str(_pl.Path(__file__).resolve().parents[1] / "qa" / "live_contact.json")

results = []


def rec(name, ok, detail=""):
    results.append({"name": name, "ok": bool(ok), "detail": str(detail)[:200]})
    print(("  ✓ " if ok else "  ✗ ") + name + (" — " + str(detail)[:120] if not ok else ""))


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        for loc, mail_label in (("en", "Your request is submitted to Harch directly"), ("fr", "Votre demande est transmise à Harch directement")):
            page = b.new_context(viewport={"width": 1280, "height": 900}).new_page()
            page.set_default_timeout(30000)
            errors = []
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.goto(BASE + "/" + loc + "/contact", wait_until="load")
            page.wait_for_timeout(500)
            body = page.content()
            rec("[%s] note honnête (soumission serveur)" % loc, mail_label in body, "")
            # intercept /api/lead to test the mechanism without creating leads
            seen = {}

            def handle(route):
                seen["body"] = route.request.post_data
                route.fulfill(status=200, content_type="application/json",
                              body=json.dumps({"ok": True, "ref": "HAR-LIVETEST01",
                                               "storage_mode": "logged", "storage_detail": "function-log",
                                               "received_at": "2026-12-04T00:00:00Z",
                                               "note": ("Your request is recorded with its tracking reference."
                                                        if loc == "en" else
                                                        "Votre demande est enregistrée avec sa référence de suivi.")}))

            page.route("**/api/lead**", handle)
            page.fill("#cf-name", "Live Test")
            page.fill("#cf-mail", "livetest@example.com")
            page.fill("#cf-co", "Test SA")
            page.select_option("#cf-sec", index=1)
            page.click("[data-cform-submit]")
            page.wait_for_timeout(300)
            page.fill("#cf-msg", "Live verification of the full form flow in production, no real request.")
            page.check("#cf-ok")
            # chantier 50 : le piège temporel client (>= 2,5 s depuis l'ouverture
            # du formulaire) bloquait le second envoi selon la vitesse machine —
            # la course est rendue déterministe (même correctif que le chantier
            # 45 côté e2e : attente explicite 2,6 s avant l'envoi).
            page.wait_for_timeout(2600)
            page.click("[data-cform-submit]")
            page.wait_for_timeout(1500)
            rec("[%s] POST /api/lead parti (payload capturé)" % loc, bool(seen.get("body")), (seen.get("body") or "")[:60])
            try:
                payload = json.loads(seen.get("body") or "{}")
            except ValueError:
                payload = {}
            rec("[%s] payload conforme (locale + consentement)" % loc,
                payload.get("locale") == loc and payload.get("consent") is True, payload.get("locale"))
            ref_txt = page.locator("[data-cform-ref]").inner_text().strip()
            rec("[%s] référence serveur affichée" % loc, ref_txt == "HAR-LIVETEST01", ref_txt)
            rec("[%s] note de confirmation affichée" % loc, page.locator("[data-cform-note]:not([hidden])").count() >= 1, "")
            rec("[%s] zéro erreur console" % loc, not errors, errors[:1])
            page.unroute("**/api/lead**")
            page.context.close()
        b.close()

    json.dump(results, open(OUT, "w"), indent=2)
    bad = [r for r in results if not r["ok"]]
    print("\n%d/%d vérifications passées" % (len(results) - len(bad), len(results)))
    if bad:
        for r in bad:
            print("  ✗ %s — %s" % (r["name"], r["detail"]))
        return 1
    print("OK — qa/live_contact.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
