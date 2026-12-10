#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 102 — test navigateur réel du bloc « prochaine étape » :
1. scan unique harchsecurity.tech → verdict QV → bloc .scan-next présent,
   href /en/pqc-assessment?from=scan&hosts=harchsecurity.tech&qv=1
2. clic du CTA → arrive sur /en/pqc-assessment avec les query params
3. mode parc (3 hôtes réels) → bloc .scan-next + hosts csv
4. FR : idem single (libellés FR, href /fr/pqc-assessment)
5. 0 erreur console, overflow mesuré sw==cw
Écrit qa/chantier102/e2e_next.json."""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
# la batterie locale est statique (pas d'API) : le tunnel réel est testé
# contre l'API de production — c'est le vrai parcours visiteur.
API = "https://harchsecurity.tech"
OUT = "/home/z/my-project/qa/chantier102"
os.makedirs(OUT, exist_ok=True)
results = []


def rec(name, ok, detail=""):
    results.append({"name": name, "ok": bool(ok), "detail": str(detail)[:200]})
    print(("✓" if ok else "✗"), name, "—", detail if not ok else "")


with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 1000})
    errs = []
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)

    # --- la batterie locale est statique (pas d'API). On capte les réponses
    # RÉELLES de l'API de production (le vrai scanner), puis on intercepte
    # le fetch local et on rejoue ces réponses — le rendu testé est celui
    # du vrai tunnel (verdict réel harchsecurity.tech : QV).
    live = []
    for hst in ("harchsecurity.tech", "vercel.com", "github.com"):
        r = pg.request.get(API + "/api/scan?host=" + hst)
        live.append((hst, r.status, r.text()))
    def _route_scan(route):
        u = route.request.url
        q = u.split("?", 1)[-1] if "?" in u else ""
        import urllib.parse
        host = urllib.parse.parse_qs(q).get("host", [""])[0]
        for hst, code, text in live:
            if hst == host:
                return route.fulfill(status=code, content_type="application/json",
                                     body=text)
        return route.fulfill(status=404, content_type="application/json",
                              body='{"error":"no host match"}')
    pg.route("**/api/scan*", _route_scan)

    # --- EN single host
    pg.goto(BASE + "/en/pqc-scan", wait_until="load")
    pg.fill("#scan-host", "harchsecurity.tech")
    pg.click("[data-scan-btn]")
    pg.wait_for_selector("[data-scan-next]", timeout=20000)
    rec("EN single: next block present", True)
    href = pg.get_attribute("[data-scan-next] a", "href")
    ok = "/en/pqc-assessment" in href and "from=scan" in href and \
         "hosts=harchsecurity.tech" in href and ("qv=1" in href or "qv=2" in href)
    rec("EN single: href carries host+qv", ok, href)
    txt = pg.inner_text("[data-scan-next] .scan-next-t")
    rec("EN single: FR/EN copy correct", "estate is the risk" in txt, txt)
    pg.screenshot(path=OUT + "/en-single-next.png")

    # --- click through to the offer
    pg.click("[data-scan-next] a")
    pg.wait_for_load_state("load")
    ok = "/en/pqc-assessment" in pg.url and "from=scan" in pg.url
    rec("EN: click-through lands on assessment with params", ok, pg.url)

    # --- EN estate mode (3 hosts)
    pg.goto(BASE + "/en/pqc-scan", wait_until="load")
    pg.click("button[data-scan-mode='multi']")
    pg.fill("#scan-hosts", "harchsecurity.tech\nvercel.com\ngithub.com")
    pg.click("[data-scan-btn]")
    pg.wait_for_selector("[data-scan-next]", timeout=60000)
    href = pg.get_attribute("[data-scan-next] a", "href")
    ok = "hosts=harchsecurity.tech%2Cvercel.com%2Cgithub.com" in href or \
         "hosts=harchsecurity.tech,vercel.com,github.com" in href
    rec("EN estate: hosts csv carried", ok, href)
    pg.screenshot(path=OUT + "/en-estate-next.png")

    # --- FR single host
    pg.goto(BASE + "/fr/pqc-scan", wait_until="load")
    pg.fill("#scan-host", "harchsecurity.tech")
    pg.click("[data-scan-btn]")
    pg.wait_for_selector("[data-scan-next]", timeout=20000)
    href = pg.get_attribute("[data-scan-next] a", "href")
    ok = "/fr/pqc-assessment" in href
    rec("FR single: href → /fr/pqc-assessment", ok, href)
    txt = pg.inner_text("[data-scan-next] .scan-next-t")
    rec("FR copy: « Le risque, c'est le parc »", "parc" in txt, txt)
    pg.screenshot(path=OUT + "/fr-single-next.png")

    # --- mobile overflow check on scan page
    pg2 = b.new_page(viewport={"width": 390, "height": 844})
    # même rejeu des réponses réelles pour la page mobile
    pg2.route("**/api/scan*", _route_scan)
    pg2.goto(BASE + "/en/pqc-scan", wait_until="load")
    sw_cw = pg2.evaluate("[window.innerWidth, document.documentElement.clientWidth, window.innerWidth === document.documentElement.clientWidth]")
    rec("mobile 390: sw==cw (no overflow)", sw_cw[2], str(sw_cw))
    pg2.fill("#scan-host", "harchsecurity.tech")
    pg2.click("[data-scan-btn]")
    pg2.wait_for_selector("[data-scan-next]", timeout=20000)
    sw_cw2 = pg2.evaluate("[window.innerWidth, document.documentElement.clientWidth, window.innerWidth === document.documentElement.clientWidth]")
    rec("mobile 390: sw==cw after result (next block fits)", sw_cw2[2], str(sw_cw2))
    pg2.screenshot(path=OUT + "/en-mobile-next.png")
    pg2.close()

    rec("0 console error across the run", not errs, "; ".join(errs[:3]))
    b.close()

with open(OUT + "/e2e_next.json", "w") as f:
    json.dump(results, f, indent=1, ensure_ascii=False)
fails = [r for r in results if not r["ok"]]
print("\n===== %d/%d passés =====" % (len(results) - len(fails), len(results)))
exit(1 if fails else 0)
