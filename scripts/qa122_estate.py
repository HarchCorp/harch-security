#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 122 — E2E navigateur : LA MÉMOIRE DU PARC, de bout en bout.

Serveurs : scripts/serve_with_api.py (dist/ + les VRAIS modules api/*) sur 8090.
Le parcours, exécuté dans un VRAI navigateur (Chromium) :

  1.  /account/estate sans coffre → redirection vers /account
  2.  création de compte (lead intercepté) → estate?welcome=1
  3.  bandeau « première visite » + journal vide
  4.  ajout www.example.com (scan intercepté v1 : QV + hybride PQ) → tableau,
      bandeau, journal « hôte ajouté », score 1/1, verdict EN localisé
  5.  re-scan v2 (expiration +56 j) → journal « certificat renouvelé »,
      tiroir d'historique : 2 mesures, delta +56 days
  6.  ajout harchsecurity.tech — scan RÉEL via l'API locale (aucune
      interception) → ligne rendue avec une mesure authentique
  7.  ajout api.example.com (intercepté, propre) → « no migration pressure »
  8.  étiquette « client A » → filtre par étiquette → retour « All »
  9.  tendance semée (3 jours) → rechargement : 2 courbes + légende
  10. bandeau « depuis votre dernière visite » : 1 hôte a changé (renouvellement)
  11. exports : rapport de parc HTML autonome (journal + tableau + tendance),
      CSV, .ics — les 3 téléchargements vérifiés
  12. 3 hôtes de plus → 5/5 ; le 6e déclenche LE MUR ; demande d'activation
      de bloc → /api/lead topic=block (intercepté, payload vérifié)
  13. LA RONDE : mesure périmée (10 j) semée → rechargement → re-scan
      automatique → journal « expiration avancée » ET le bandeau se met à
      jour SANS rechargement (le fil rouge du chantier)
  14. passage FR : verdicts + journal + bandeau + note de phase 2 + légende
      en français, mur + demande de bloc en français
  15. zéro erreur console sur chaque écran

Usage : python3 scripts/qa122_estate.py
Écrit : qa/chantier122/e2e_report.json + artifacts/ (digest, csv, ics)
"""
import json
import os
import subprocess
import sys
import time
import urllib.parse
from datetime import datetime, timedelta, timezone

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "chantier122")
ART = os.path.join(OUT, "artifacts")
os.makedirs(ART, exist_ok=True)
PORT = 8090
BASE = "http://127.0.0.1:%d" % PORT
KEY = "harch.census.v1"

report = {"checks": [], "console_errors": {}, "lead_bodies": []}


def check(name, ok, detail=""):
    report["checks"].append({"name": name, "ok": bool(ok), "detail": str(detail)[:300]})
    print("%s %s%s" % ("PASS" if ok else "FAIL", name, (" — " + str(detail)[:160]) if detail else ""))


def iso(days_from_now):
    t = datetime.now(timezone.utc) + timedelta(days=days_from_now)
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def scan_payload(host, not_after_days, qv, pq_kex, token, issuer="Let's Encrypt R11"):
    findings = []
    if pq_kex:
        findings.append(dict(surface="Key-exchange group (transport)", value="X25519MLKEM768",
                             family="kex", quantum_vulnerable=False, nist="pqc_standard",
                             nist_label="ML-KEM-768 hybrid key exchange (FIPS 203)"))
    else:
        findings.append(dict(surface="Key-exchange group (transport)", value="classical only",
                             family="kex", quantum_vulnerable=True, nist="qv_2030",
                             nist_label="No quantum-safe key exchange offered"))
    if qv:
        findings.append(dict(surface="Certificate signature", value="sha256WithRSAEncryption (2048-bit)",
                             family="sig", quantum_vulnerable=True, nist="qv_2030",
                             nist_label="RSA — quantum-vulnerable (NIST IR 8547)"))
        findings.append(dict(surface="Public key (SPKI)", value="RSA-2048",
                             family="spki", quantum_vulnerable=True, nist="qv_2030",
                             nist_label="RSA — quantum-vulnerable (NIST IR 8547)"))
    else:
        findings.append(dict(surface="Certificate signature", value="ecdsa-with-SHA256 (P-256)",
                             family="sig", quantum_vulnerable=False, nist="no_migration",
                             nist_label="ECDSA — no migration pressure"))
    return dict(host=host, port=443, tls_version="TLSv1.3",
                cipher="TLS_AES_256_GCM_SHA384", subject=host, issuer=issuer,
                sans=[host], not_after=iso(not_after_days), findings=findings,
                summary=dict(quantum_vulnerable=qv, already_pqc=(1 if pq_kex else 0),
                             total=len(findings)),
                elapsed_ms=180, kb_version="nistir8547-1.0.0",
                scanned_at=iso(0), token=token,
                defensive_note="One handshake per layer, published properties only.")


# les réponses interceptées, par hôte et par version (chaque appel avance)
SCAN_BANK = {}
CALLS = {"www.example.com": 0}


def www_scan(_route, _request):
    CALLS["www.example.com"] += 1
    n = CALLS["www.example.com"]
    if n == 1:
        return scan_payload("www.example.com", 74, 2, True, "qa-token-www-1")
    if n == 2:
        return scan_payload("www.example.com", 130, 2, True, "qa-token-www-2")
    return scan_payload("www.example.com", 40, 2, True, "qa-token-www-3")


SCAN_BANK["www.example.com"] = www_scan
SCAN_BANK["api.example.com"] = lambda r, q: scan_payload("api.example.com", 200, 0, False, "qa-token-api-1")
SCAN_BANK["vpn.example.com"] = lambda r, q: scan_payload("vpn.example.com", 100, 0, True, "qa-token-vpn-1")
SCAN_BANK["mail.example.com"] = lambda r, q: scan_payload("mail.example.com", 150, 0, False, "qa-token-mail-1")


def main():
    server = subprocess.Popen(
        [sys.executable, os.path.join(ROOT, "scripts", "serve_with_api.py"), str(PORT)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                import urllib.request
                urllib.request.urlopen(BASE + "/en/", timeout=1).read(64)
                break
            except Exception:
                time.sleep(0.2)
        else:
            print("server did not start")
            sys.exit(2)

        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={"width": 1440, "height": 900},
                                      accept_downloads=True)
            errors = []

            def watch(p):
                p.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                p.on("pageerror", lambda e: errors.append(str(e)))
                return p

            def route_all(p):
                def scan_h(route, request):
                    q = urllib.parse.urlparse(request.url).query
                    host = (urllib.parse.parse_qs(q).get("host") or [""])[0]
                    if host == "harchsecurity.tech":
                        return route.continue_()   # LE VRAI SCAN — zéro interception
                    fn = SCAN_BANK.get(host)
                    if fn is None:
                        return route.fulfill(status=200, content_type="application/json",
                                             body=json.dumps(scan_payload(host, 90, 0, False, "qa-tok-x")))
                    return route.fulfill(status=200, content_type="application/json",
                                         body=json.dumps(fn(route, request)))
                p.route("**/api/scan*", scan_h)

                def lead_h(route, request):
                    body = request.post_data or ""
                    try:
                        j = json.loads(body)
                    except Exception:
                        j = {}
                    report["lead_bodies"].append(j)
                    return route.fulfill(status=200, content_type="application/json",
                                         body=json.dumps(dict(ok=True, ref="QA-122-" + str(len(report["lead_bodies"])))))
                p.route("**/api/lead", lead_h)
                return p

            # ---------- 1. pas de coffre → redirection /account
            page = route_all(watch(ctx.new_page()))
            page.goto(BASE + "/en/account/estate", wait_until="domcontentloaded")
            page.wait_for_url("**/en/account**", timeout=8000)
            check("no-vault redirect to /account", "/account" in page.url, page.url)
            report["console_errors"]["no-vault"] = list(errors); errors.clear()

            # ---------- 2. création de compte
            page.fill("[data-acc-email]", "jane.operator@example.com")
            page.check("[data-acc-consent]")
            page.click("[data-acc-btn]")
            page.wait_for_url("**/account/estate**", timeout=10000)
            check("signup redirects to estate", "welcome=1" in page.url, page.url)
            report["console_errors"]["signup"] = list(errors); errors.clear()

            # ---------- 3. première visite + journal vide
            check("first-visit banner",
                  "first visit on this estate" in page.locator("[data-est-since]").inner_text().lower(),
                  page.locator("[data-est-since]").inner_text()[:80])
            check("journal empty note visible", page.locator("[data-journal-none]").is_visible())
            report["console_errors"]["estate-empty"] = list(errors); errors.clear()

            # ---------- 4. hôte 1 : www.example.com (intercepté, QV + PQ)
            page.fill("[data-est-hosts]", "www.example.com")
            page.click("[data-est-add]")
            page.wait_for_selector("tr:has-text('www.example.com')", timeout=8000)
            row = page.locator("tr:has-text('www.example.com')")
            check("www row rendered", row.count() >= 1)
            check("www verdict EN (quantum-vulnerable)",
                  "quantum-vulnerable" in row.locator(".scan-badge").first.inner_text().lower())
            check("strip hosts=1", page.locator("[data-strip-hosts]").inner_text() == "1")
            check("journal added event",
                  "host added to the estate" in page.locator("[data-journal]").inner_text())
            check("score 1/1", "1/1" in page.locator("[data-est-score-n]").inner_text())
            report["console_errors"]["add-www"] = list(errors); errors.clear()

            # ---------- 5. re-scan v2 : renouvellement +56 j
            page.click("[data-rescan='www.example.com']")
            page.wait_for_selector("[data-journal] li:has-text('certificate renewed')", timeout=8000)
            check("journal renewal event",
                  "certificate renewed" in page.locator("[data-journal]").inner_text())
            page.click("[data-hist='www.example.com']")
            page.wait_for_selector("[data-drawer-in='www.example.com'] .est-hist li", timeout=5000)
            hist = page.locator("[data-drawer-in='www.example.com'] .est-hist")
            check("drawer shows 2 measurements", hist.locator("li").count() == 2,
                  hist.locator("li").count())
            check("drawer delta +56 days", "+56 days" in hist.inner_text())
            report["console_errors"]["rescan-renewal"] = list(errors); errors.clear()

            # ---------- 6. hôte 2 : harchsecurity.tech — SCAN RÉEL
            page.click("[data-hist='www.example.com']")  # referme le tiroir
            page.fill("[data-est-hosts]", "harchsecurity.tech")
            page.click("[data-est-add]")
            page.wait_for_selector("tr:has-text('harchsecurity.tech')", timeout=20000)
            real = page.locator("tr:has-text('harchsecurity.tech')")
            real_txt = real.inner_text()[:120]
            ok_real = real.locator(".scan-badge").count() >= 1
            check("REAL scan renders a measured row (local API, no interception)", ok_real, real_txt)
            report["console_errors"]["real-scan"] = list(errors); errors.clear()

            # ---------- 7. hôte 3 : api.example.com (propre)
            page.fill("[data-est-hosts]", "api.example.com")
            page.click("[data-est-add]")
            page.wait_for_selector("tr:has-text('api.example.com')", timeout=8000)
            api_row = page.locator("tr:has-text('api.example.com')")
            check("api verdict EN (no migration pressure)",
                  "no migration pressure" in api_row.locator(".scan-badge").first.inner_text().lower())
            # invariant structurel (allégation VLM live « bandeau 38 d vs tableau
            # 35 days ») : les DEUX sources lisent la même valeur stockée dans la
            # même passe de rendu — le bandeau « soonest expiry » DOIT être le
            # minimum des comptes à rebours du tableau.
            strip_next = page.locator("[data-strip-next]").inner_text().strip()
            table_days = page.evaluate("""() => {
                const out = [];
                document.querySelectorAll('[data-est-body] tr:not(.est-drawer)')
                  .forEach(tr => {
                    const t = (tr.cells[1] || {}).textContent || '';
                    const m = t.match(/^-?\\d+/);
                    if (m) out.push(parseInt(m[0], 10));
                  });
                return out;
            }""")
            check("invariant: strip soonest expiry == min(table countdowns)",
                  bool(table_days) and strip_next == ("%d d" % min(table_days)),
                  "strip=%r table_min=%r" % (strip_next, min(table_days) if table_days else None))
            report["console_errors"]["add-api"] = list(errors); errors.clear()

            # ---------- 8. étiquette + filtre
            page.click("[data-hist='www.example.com']")
            page.wait_for_selector("[data-tag-in='www.example.com']", timeout=5000)
            page.fill("[data-tag-in='www.example.com']", "client A")
            page.click("[data-tag-save='www.example.com']")
            page.wait_for_selector("[data-est-filters] .chip:has-text('client A')", timeout=5000)
            check("tag chip appears", True)
            page.click("[data-est-filters] .chip[data-filter='client A']")
            page.wait_for_timeout(150)
            visible_hosts = page.locator("[data-est-body] tr:not(.est-drawer)").count()
            check("filter shows 1 host", visible_hosts == 1, visible_hosts)
            page.click("[data-est-filters] .chip[data-filter='']")
            page.wait_for_timeout(150)
            visible_hosts = page.locator("[data-est-body] tr:not(.est-drawer)").count()
            check("filter All shows 3 hosts", visible_hosts == 3, visible_hosts)
            report["console_errors"]["tag-filter"] = list(errors); errors.clear()

            # ---------- 9. tendance : 3 jours semés → rechargement
            page.evaluate("""() => {
                const v = JSON.parse(localStorage.getItem('harch.census.v1'));
                v.score_history = [
                  {d: '2026-12-19', qv: 3, pq: 1, n: 3},
                  {d: '2026-12-20', qv: 2, pq: 2, n: 3},
                  {d: '2026-12-21', qv: 1, pq: 2, n: 3}];
                localStorage.setItem('harch.census.v1', JSON.stringify(v));
            }""")
            page.reload(wait_until="domcontentloaded")
            page.wait_for_selector(".est-line--qv", timeout=8000)
            check("trend: QV polyline drawn", page.locator(".est-line--qv").count() == 1)
            check("trend: PQ polyline drawn", page.locator(".est-line--pq").count() == 1)
            leg = page.locator(".est-leg").inner_text()
            check("trend legend labels", "quantum-vulnerable keys" in leg and "PQ hybrid" in leg, leg[:90])
            report["console_errors"]["trend"] = list(errors); errors.clear()

            # ---------- 10. bandeau « depuis votre dernière visite »
            since_txt = page.locator("[data-est-since]").inner_text()
            check("since banner shows 1 host changed",
                  ("host changed" in since_txt or "hosts changed" in since_txt) and "1" in since_txt,
                  since_txt[:120])
            report["console_errors"]["since"] = list(errors); errors.clear()

            # ---------- 11. exports (digest HTML, CSV, ICS)
            with page.expect_download() as dl:
                page.click("[data-exp-digest]")
            dig_path = os.path.join(ART, "digest.html")
            dl.value.save_as(dig_path)
            dig = open(dig_path, encoding="utf-8").read()
            check("digest: title + operator", "State of the estate" in dig and "jane.operator@example.com" in dig)
            check("digest: journal + rows", "certificate renewed" in dig and "www.example.com" in dig)
            check("digest: two-curve trend + legend",
                  dig.count("dg-line--qv") >= 1 and dig.count("dg-line--pq") >= 1 and "dg-legk--qv" in dig)
            with page.expect_download() as dl:
                page.click("[data-exp-csv]")
            csv_path = os.path.join(ART, "harch-census-estate.csv")
            dl.value.save_as(csv_path)
            csv = open(csv_path, encoding="utf-8").read()
            check("CSV: 3 hosts + tag", "www.example.com" in csv and "client A" in csv
                  and "harchsecurity.tech" in csv and "api.example.com" in csv)
            with page.expect_download() as dl:
                page.click("[data-exp-ics]")
            ics_path = os.path.join(ART, "harch-census.ics")
            dl.value.save_as(ics_path)
            ics = open(ics_path, encoding="utf-8").read()
            check("ICS: calendar with reminders",
                  "BEGIN:VCALENDAR" in ics and "D-30" in ics and ics.count("BEGIN:VEVENT") >= 5,
                  ics.count("BEGIN:VEVENT"))
            report["console_errors"]["exports"] = list(errors); errors.clear()

            # ---------- 12. le mur : 5/5 puis le 6e hôte
            page.fill("[data-est-hosts]", "vpn.example.com\nmail.example.com")
            page.click("[data-est-add]")
            page.wait_for_selector("tr:has-text('mail.example.com')", timeout=8000)
            check("counter 5/5", "5/5" in page.locator("[data-est-counter]").inner_text(),
                  page.locator("[data-est-counter]").inner_text())
            page.fill("[data-est-hosts]", "sixth.example.com")
            page.click("[data-est-add]")
            page.wait_for_selector("[data-est-wall]:not([hidden])", timeout=5000)
            check("wall visible at 6th host", page.locator("[data-est-wall]").is_visible())
            n_before = len(report["lead_bodies"])
            page.fill("[data-wall-email]", "jane.operator@example.com")
            page.click("[data-wall-btn]")
            page.wait_for_selector("[data-wall-ok]:not([hidden])", timeout=8000)
            check("wall block request ok note", "QA-122-" in page.locator("[data-wall-ok]").inner_text(),
                  page.locator("[data-wall-ok]").inner_text()[:80])
            bodies = report["lead_bodies"][n_before:]
            check("wall request topic=block", bool(bodies) and bodies[-1].get("topic") == "block",
                  bodies[-1].get("topic") if bodies else "no body")
            report["console_errors"]["wall"] = list(errors); errors.clear()

            # ---------- 13. LA RONDE : mesure périmée → re-scan auto →
            #      journal « expiration avancée » + bandeau mis à jour SANS rechargement
            page.evaluate("""() => {
                const v = JSON.parse(localStorage.getItem('harch.census.v1'));
                const h = v.hosts.filter(x => x.host === 'www.example.com')[0];
                const old = new Date(Date.now() - 10 * 86400000).toISOString();
                h.last_scan.scanned_at = old;
                h.history[0].scanned_at = old;
                localStorage.setItem('harch.census.v1', JSON.stringify(v));
            }""")
            page.reload(wait_until="domcontentloaded")
            page.wait_for_timeout(400)
            banner_before = page.locator("[data-est-since]").inner_text()
            page.wait_for_selector("[data-rounds-status]:has-text('re-measured')", timeout=15000)
            check("rounds re-measured the stale host",
                  "1 hosts re-measured" in page.locator("[data-rounds-status]").inner_text(),
                  page.locator("[data-rounds-status]").inner_text()[:80])
            check("rounds journal: expiry moved earlier",
                  page.locator("[data-journal] li:has-text('expiry moved earlier')").count() >= 1)
            page.wait_for_timeout(600)
            banner_after = page.locator("[data-est-since]").inner_text()
            check("since banner refreshed after rounds (no reload)",
                  banner_before != banner_after
                  and ("host changed" in banner_after or "hosts changed" in banner_after),
                  "%s  ->  %s" % (banner_before[:40], banner_after[:40]))
            check("rounds note (phase 2 honesty)",
                  "Phase 2" in page.locator(".est-rounds-note").inner_text())
            report["console_errors"]["rounds"] = list(errors); errors.clear()

            # ---------- 14. FR : la mémoire parle français
            fr = route_all(watch(ctx.new_page()))
            fr.goto(BASE + "/fr/account/estate", wait_until="domcontentloaded")
            fr.wait_for_selector("tr:has-text('www.example.com')", timeout=8000)
            www_fr = fr.locator("tr:has-text('www.example.com')")
            check("FR verdict localized (vulnérable au quantique)",
                  "vulnérable au quantique" in www_fr.locator(".scan-badge").first.inner_text().lower(),
                  www_fr.locator(".scan-badge").first.inner_text())
            api_fr = fr.locator("tr:has-text('api.example.com')")
            check("FR verdict localized (pas de pression de migration)",
                  "pas de pression de migration" in api_fr.locator(".scan-badge").first.inner_text().lower())
            check("FR journal localized (certificat renouvelé)",
                  fr.locator("[data-journal] li:has-text('certificat renouvelé')").count() >= 1)
            check("FR journal localized (expiration avancée)",
                  fr.locator("[data-journal] li:has-text(\"l'expiration avancée\")").count() >= 1
                  or fr.locator("[data-journal] li:has-text('expiration avancée')").count() >= 1)
            check("FR since banner localized",
                  "depuis votre dernière visite" in fr.locator("[data-est-since]").inner_text().lower(),
                  fr.locator("[data-est-since]").inner_text()[:60])
            check("FR rounds note localized", "phase 2" in fr.locator(".est-rounds-note").inner_text().lower())
            check("FR trend legend localized",
                  "vulnérables au quantique" in fr.locator(".est-leg").inner_text(),
                  fr.locator(".est-leg").inner_text()[:90])
            fr.fill("[data-est-hosts]", "septieme.example.com")
            fr.click("[data-est-add]")
            fr.wait_for_selector("[data-est-wall]:not([hidden])", timeout=5000)
            check("FR wall visible", fr.locator("[data-est-wall]").is_visible())
            n_fr = len(report["lead_bodies"])
            fr.fill("[data-wall-email]", "jane.operator@example.com")
            fr.click("[data-wall-btn]")
            fr.wait_for_selector("[data-wall-ok]:not([hidden])", timeout=8000)
            check("FR block request accepted",
                  "Demande enregistrée" in fr.locator("[data-wall-ok]").inner_text(),
                  fr.locator("[data-wall-ok]").inner_text()[:80])
            fr_bodies = report["lead_bodies"][n_fr:]
            check("FR block request topic=block", bool(fr_bodies) and fr_bodies[-1].get("topic") == "block")
            report["console_errors"]["fr-journey"] = list(errors); errors.clear()

            # ---------- compte FR (formulaire) : rendu propre + panneau de reprise
            fracc = watch(ctx.new_page())
            fracc.goto(BASE + "/fr/account", wait_until="domcontentloaded")
            check("FR account form hidden behind continue panel",
                  fracc.locator("[data-acc-form]").is_hidden())
            check("FR continue panel with operator e-mail (fix cont_d)",
                  fracc.locator("[data-acc-cont]").is_visible()
                  and "jane.operator@example.com" in fracc.locator("[data-acc-cont-d]").inner_text(),
                  fracc.locator("[data-acc-cont-d]").inner_text()[:80])
            report["console_errors"]["fr-account"] = list(errors); errors.clear()

            browser.close()

        total = sum(1 for c in report["checks"] if c["ok"])
        all_errors = {k: v for k, v in report["console_errors"].items() if v}
        report["summary"] = "%d/%d checks pass, console errors: %s" % (
            total, len(report["checks"]), "0" if not all_errors else json.dumps(all_errors)[:200])
        print("\n%s" % report["summary"])
        with open(os.path.join(OUT, "e2e_report.json"), "w", encoding="utf-8") as fh:
            json.dump(report, fh, ensure_ascii=False, indent=1)
        sys.exit(0 if total == len(report["checks"]) and not all_errors else 1)
    finally:
        server.terminate()
        server.wait(timeout=5)


if __name__ == "__main__":
    main()
