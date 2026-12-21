#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 122 — QA LIVE sur harchsecurity.tech (post-déploiement).

Vérifie en navigateur réel, CONTRE LA PRODUCTION :
  · le déploiement porte bien la mémoire (note de phase 2, légende tendance,
    ligne deux couches) ;
  · le parcours complet live : signup → ajout d'hôtes → SCANS RÉELS via
    /api/scan de production → journal écrit par un re-scan réel contre un
    état antérieur semé → bandeau « depuis votre dernière visite » →
    exports téléchargés (digest/CSV/ICS) → mur au 6e hôte + demande de bloc ;
  · le parcours FR (verdicts + journal + bandeau en français) ;
  · les 3 liens comparaison de /fr/pqc-scan résolvent en 200 (fix du 122) ;
  · 0 erreur console à chaque écran.

Le canal /api/lead est intercepté (réponse ok simulée) pour ne pas polluer
les leads réels du fondateur — la validation serveur du topic block/signup
est couverte par test_api_lead.py (24/24) et le canal live a été prouvé au
chantier 118.

Usage : python3 scripts/qa122_live.py   (attend que le déploiement soit live)
Écrit : qa/chantier122/live_report.json
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "chantier122")
os.makedirs(OUT, exist_ok=True)
BASE = "https://harchsecurity.tech"

report = {"checks": [], "console_errors": {}}


def check(name, ok, detail=""):
    report["checks"].append({"name": name, "ok": bool(ok), "detail": str(detail)[:300]})
    print("%s %s%s" % ("PASS" if ok else "FAIL", name, (" — " + str(detail)[:140]) if detail else ""))


def wait_deploy():
    """Attend que le build en production porte la marque du chantier 122."""
    needle = "trend_leg_qv"   # présent dans le payload JS du nouveau build
    for i in range(90):
        try:
            html = urllib.request.urlopen(BASE + "/en/account/estate", timeout=15).read().decode("utf-8", "replace")
            if needle in html:
                print("deploy live détecté (essai %d)" % (i + 1))
                return True
        except Exception as e:
            print("attente déploiement (%d) : %s" % (i + 1, str(e)[:60]))
        time.sleep(20)
    return False


def main():
    if not wait_deploy():
        print("LE DÉPLOIEMENT N'EST PAS ENCORE LIVE — abandon")
        sys.exit(2)

    # liens FR comparaison (fix 122) — statut HTTP direct
    for path in ("/fr/compare/ssl-labs-alternatives",
                 "/fr/compare/pqc-readiness-checkers",
                 "/fr/compare/tls-ssl-checkers"):
        try:
            r = urllib.request.urlopen(BASE + path, timeout=15)
            code = r.getcode()
        except urllib.error.HTTPError as e:
            code = e.code
        check("FR compare link %s → 200" % path.split("/")[-1], code == 200, code)

    # la page FR du scanner porte-t-elle les liens corrigés ?
    fr_scan = urllib.request.urlopen(BASE + "/fr/pqc-scan", timeout=15).read().decode("utf-8", "replace")
    check("fr/pqc-scan links to served FR compare URLs",
          "/fr/compare/tls-ssl-checkers" in fr_scan
          and "/fr/compare/ssl-labs-alternatives" in fr_scan
          and "/fr/compare/pqc-readiness-checkers" in fr_scan
          and "verificateurs-tls-ssl" not in fr_scan)

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 900},
                                  accept_downloads=True)
        errors = []

        def watch(p, key):
            p.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            p.on("pageerror", lambda e: errors.append(str(e)))
            return p

        page = ctx.new_page()
        watch(page, "signup")

        def route_lead(p):
            def lead_h(route, request):
                return route.fulfill(status=200, content_type="application/json",
                                     body=json.dumps(dict(ok=True, ref="QA-LIVE-122")))
            p.route("**/api/lead", lead_h)
            return p

        route_lead(page)

        # ---- signup live
        page.goto(BASE + "/en/account", wait_until="domcontentloaded")
        page.fill("[data-acc-email]", "qa-122-live@harch-qa.example")
        page.check("[data-acc-consent]")
        page.click("[data-acc-btn]")
        page.wait_for_url("**/account/estate**", timeout=15000)
        check("live signup → estate", "welcome=1" in page.url, page.url)
        report["console_errors"]["signup"] = list(errors); errors.clear()

        # ---- hôtes réels (scans de production, zéro interception)
        hosts = ["harchsecurity.tech", "github.com", "google.com",
                 "www.cloudflare.com", "wikipedia.org"]
        page.fill("[data-est-hosts]", "\n".join(hosts))
        page.click("[data-est-add]")
        measured = 0
        for _poll in range(60):
            time.sleep(3)
            st = page.evaluate("""() => {
                const v = JSON.parse(localStorage.getItem('harch.census.v1') || '{"hosts":[]}');
                return v.hosts.filter(h => h.last_scan && h.last_scan.not_after).length;
            }""")
            if st >= len(hosts):
                measured = st
                break
        check("5 REAL production scans measured", measured == 5, measured)
        check("rounds note live (phase 2)",
              "Phase 2" in page.locator(".est-rounds-note").inner_text())
        check("two-layer explainer live",
              "How to read the verdict" in page.inner_text("body"))
        report["console_errors"]["estate"] = list(errors); errors.clear()

        # ---- le journal s'écrit en live : état antérieur semé pour 2 hôtes,
        #      puis re-scan réel → renouvellement + hybride PQ gagné
        seeded = page.evaluate("""() => {
            const v = JSON.parse(localStorage.getItem('harch.census.v1'));
            const seedHost = (host) => {
              const h = v.hosts.filter(x => x.host === host)[0];
              if (!h || !h.last_scan || !h.last_scan.not_after) return false;
              const cur = h.last_scan;
              const prior = Object.assign({}, cur);
              prior.not_after = new Date(Date.parse(cur.not_after) - 60*86400000).toISOString();
              prior.days = Math.round((Date.parse(prior.not_after) - Date.now())/86400000);
              prior.kex_group = 'X25519';
              prior.kex_pq = false;
              prior.scanned_at = new Date(Date.now() - 12*86400000).toISOString();
              prior.token = null;
              h.history = [prior];
              h.last_scan = prior;
              return true;
            };
            const a = seedHost('harchsecurity.tech');
            const b = seedHost('github.com');
            v.last_visit = new Date(Date.now() - 2*86400000).toISOString();
            localStorage.setItem('harch.census.v1', JSON.stringify(v));
            return {harch: a, github: b};
        }""")
        check("seeded priors for live diff journey",
              bool(seeded and seeded.get("harch") and seeded.get("github")), seeded)
        page.reload(wait_until="domcontentloaded")
        page.wait_for_selector("tr:has-text('harchsecurity.tech')", timeout=15000)
        got_renewed = False
        for _poll in range(40):
            time.sleep(3)
            st = page.evaluate(
                "document.querySelector('[data-rounds-status]') ?"
                " document.querySelector('[data-rounds-status]').textContent : 'none'")
            if "re-measured" in st:
                got_renewed = True
                break
        check("live rounds re-measured the stale hosts", got_renewed, st[:80])
        renewed = page.locator("[data-journal] li:has-text('certificate renewed')").count()
        pqg = page.locator("[data-journal] li:has-text('post-quantum hybrid')").count()
        check("live journal: certificate renewed written by production scans", renewed >= 1, renewed)
        check("live journal: PQ hybrid gained", pqg >= 1, pqg)
        banner = page.locator("[data-est-since]").inner_text().lower()
        check("live since banner speaks", "since your last visit" in banner and ("changed" in banner or "nothing changed" in banner),
              banner[:80])
        report["console_errors"]["journal"] = list(errors); errors.clear()

        # ---- exports live
        with page.expect_download() as dl:
            page.click("[data-exp-digest]")
        dg = os.path.join(OUT, "artifacts", "digest-live-prod.html")
        os.makedirs(os.path.dirname(dg), exist_ok=True)
        dl.value.save_as(dg)
        dig = open(dg, encoding="utf-8").read()
        check("live digest: title + journal + two-layer line",
              "State of the estate" in dig and "How to read the verdict" in dig
              and "certificate renewed" in dig)
        with page.expect_download() as dl:
            page.click("[data-exp-csv]")
        cv = os.path.join(OUT, "artifacts", "estate-live-prod.csv")
        dl.value.save_as(cv)
        check("live CSV export", "harchsecurity.tech" in open(cv, encoding="utf-8").read())
        report["console_errors"]["exports"] = list(errors); errors.clear()

        # ---- mur + demande de bloc (lead intercepté)
        page.fill("[data-est-hosts]", "sixth-live.example.com")
        page.click("[data-est-add]")
        page.wait_for_selector("[data-est-wall]:not([hidden])", timeout=8000)
        check("live wall at 6th host", page.locator("[data-est-wall]").is_visible())
        page.fill("[data-wall-email]", "qa-122-live@harch-qa.example")
        page.click("[data-wall-btn]")
        page.wait_for_selector("[data-wall-ok]:not([hidden])", timeout=10000)
        check("live block request ok", "QA-LIVE-122" in page.locator("[data-wall-ok]").inner_text())
        report["console_errors"]["wall"] = list(errors); errors.clear()

        # ---- FR live (le coffre voyage, la langue change, rien ne se perd)
        fr = route_lead(watch(ctx.new_page(), "fr"))
        fr.goto(BASE + "/fr/account/estate", wait_until="domcontentloaded")
        fr.wait_for_selector("tr:has-text('harchsecurity.tech')", timeout=15000)
        www_fr = fr.locator("tr:has-text('harchsecurity.tech')")
        check("live FR verdict localized",
              "vulnérable au quantique" in www_fr.locator(".scan-badge").first.inner_text().lower(),
              www_fr.locator(".scan-badge").first.inner_text()[:40])
        check("live FR journal localized",
              fr.locator("[data-journal] li:has-text('certificat renouvelé')").count() >= 1)
        check("live FR rounds note localized",
              "phase 2" in fr.locator(".est-rounds-note").inner_text().lower())
        report["console_errors"]["fr"] = list(errors); errors.clear()

        browser.close()

    total = sum(1 for c in report["checks"] if c["ok"])
    all_errors = {k: v for k, v in report["console_errors"].items() if v}
    report["summary"] = "%d/%d checks pass, console errors: %s" % (
        total, len(report["checks"]), "0" if not all_errors else json.dumps(all_errors)[:200])
    print("\n%s" % report["summary"])
    with open(os.path.join(OUT, "live_report.json"), "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)
    sys.exit(0 if total == len(report["checks"]) and not all_errors else 1)


if __name__ == "__main__":
    main()
