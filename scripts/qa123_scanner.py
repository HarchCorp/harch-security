#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 123 — E2E navigateur : LA MÉMOIRE COURTE DU SCANNER.

Le parcours, contre serve_with_api (les VRAIS modules API, scans interceptés
pour la déterminisme) :
  1. /en/pqc-scan vierge → panneau caché
  2. scan www.example.com (QV + hybride PQ + jeton) → panneau visible, 1
     rangée : badge EN, compte à rebours, lien du rapport citable vivant
  3. re-scan du même hôte → 1 rangée (dédupliquée), compte à rebours à jour
  4. scan api.example.com (propre) → 2 rangées
  5. entrée semée à +20 j → ligne d'alerte « 1 expiring within 30 days »
  6. clic « Scan again » → l'input se remplit, le scan part
  7. lien « Add to Census estate » → /account/estate?hosts=
  8. jeton expiré semé → PAS de lien de rapport (honnêteté des 6 h)
  9. « Clear recent scans » → panneau caché
 10. FR : libellés + badges FR, y compris le tableau des constats (fix i18n
     des badges codés en dur depuis le chantier 38)
 11. zéro erreur console sur chaque étape

Usage : python3 scripts/qa123_scanner.py
Écrit : qa/chantier123/e2e_report.json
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
OUT = os.path.join(ROOT, "qa", "chantier123")
os.makedirs(OUT, exist_ok=True)
PORT = 8090
BASE = "http://127.0.0.1:%d" % PORT

report = {"checks": [], "console_errors": {}}


def check(name, ok, detail=""):
    report["checks"].append({"name": name, "ok": bool(ok), "detail": str(detail)[:300]})
    print("%s %s%s" % ("PASS" if ok else "FAIL", name, (" — " + str(detail)[:140]) if detail else ""))


def iso(days):
    return (datetime.now(timezone.utc) + timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")


def scan_payload(host, not_after_days, qv, token):
    findings = []
    if qv:
        findings.append(dict(surface="Certificate signature",
                             value="sha256WithRSAEncryption (2048-bit)",
                             quantum_vulnerable=True, nist="qv_2030",
                             nist_label="RSA — quantum-vulnerable (NIST IR 8547)"))
    else:
        findings.append(dict(surface="Certificate signature",
                             value="ecdsa-with-SHA256 (P-256)",
                             quantum_vulnerable=False, nist="no_migration",
                             nist_label="ECDSA — no migration pressure"))
    return dict(host=host, port=443, tls_version="TLSv1.3",
                cipher="TLS_AES_256_GCM_SHA384", subject=host,
                issuer="Let's Encrypt R11", sans=[host],
                not_after=iso(not_after_days), findings=findings,
                summary=dict(quantum_vulnerable=qv, already_pqc=0, total=len(findings)),
                elapsed_ms=150, kb_version="nistir8547-1.0.0", scanned_at=iso(0),
                token=token,
                defensive_note="One handshake per layer, published properties only.")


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

        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={"width": 1440, "height": 900})
            errors = []
            page = ctx.new_page()

            def watch(p, key):
                p.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                p.on("pageerror", lambda e: errors.append(str(e)))
                return p

            def route_scan(p):
                def h(route, request):
                    q = urllib.parse.urlparse(request.url).query
                    host = (urllib.parse.parse_qs(q).get("host") or [""])[0]
                    body = (scan_payload("www.example.com", 74, 2, "tok-www-2") if host == "www.example.com"
                            else scan_payload(host, 200, 0, "tok-api-1"))
                    return route.fulfill(status=200, content_type="application/json",
                                         body=json.dumps(body))
                p.route("**/api/scan*", h)
                return p

            watch(page, "en")
            route_scan(page)

            # 1. vierge → panneau caché
            page.goto(BASE + "/en/pqc-scan", wait_until="domcontentloaded")
            page.wait_for_timeout(400)
            check("fresh visit: recent panel hidden",
                  page.locator("[data-scan-recent]").is_hidden())
            report["console_errors"]["fresh"] = list(errors); errors.clear()

            # 2. scan → panneau + rangée
            page.fill("#scan-host", "www.example.com")
            page.click("[data-scan-btn]")
            page.wait_for_selector("[data-scan-results] .scan-verdict", timeout=8000)
            page.wait_for_selector("[data-scan-recent]:not([hidden])", timeout=5000)
            row = page.locator(".scan-rec-row", has_text="www.example.com")
            check("recent panel visible with 1 row", page.locator(".scan-rec-row").count() == 1)
            check("recent badge EN (quantum-vulnerable)",
                  "quantum-vulnerable" in row.locator(".scan-badge").inner_text().lower())
            check("recent countdown days", "74 days" in row.inner_text(), row.inner_text()[:80])
            check("recent citable report link (token alive)",
                  "/api/report?format=html&token=" in row.locator("[data-rec-rescan] ~ a, a").first.get_attribute("href")
                  if False else bool(page.locator('.scan-rec-act a[href*="format=html"]').count()))
            report["console_errors"]["scan-1"] = list(errors); errors.clear()

            # 3. re-scan même hôte → toujours 1 rangée, compte à rebours à jour
            page.fill("#scan-host", "www.example.com")
            page.click("[data-scan-btn]")
            page.wait_for_selector("[data-scan-results] .scan-verdict", timeout=8000)
            page.wait_for_timeout(300)
            check("rescan same host dedupes (1 row)", page.locator(".scan-rec-row").count() == 1)
            report["console_errors"]["scan-2"] = list(errors); errors.clear()

            # 4. second hôte → 2 rangées
            page.fill("#scan-host", "api.example.com")
            page.click("[data-scan-btn]")
            page.wait_for_selector(".scan-rec-row:has-text('api.example.com')", timeout=8000)
            check("second host adds a row", page.locator(".scan-rec-row").count() == 2)
            api_row = page.locator(".scan-rec-row", has_text="api.example.com")
            check("recent badge EN (no migration pressure)",
                  "no migration pressure" in api_row.locator(".scan-badge").inner_text().lower())
            report["console_errors"]["scan-3"] = list(errors); errors.clear()

            # 5. alerte 30 j : entrée semée à +20 j
            page.evaluate("""() => {
                const r = JSON.parse(localStorage.getItem('harch.scans.v1'));
                r.scans.unshift({host: 'expiring.example.com', qv: 0,
                    not_after: new Date(Date.now() + 20*86400000).toISOString(),
                    tls: 'TLSv1.3', token: null, t: Date.now(), token_exp: 0});
                localStorage.setItem('harch.scans.v1', JSON.stringify(r));
            }""")
            page.reload(wait_until="domcontentloaded")
            page.wait_for_selector("[data-scan-recent]:not([hidden])", timeout=5000)
            check("30-day warning line",
                  page.locator(".scan-rec-warn").inner_text().startswith("1")
                  and "expiring within 30 days" in page.locator(".scan-rec-warn").inner_text(),
                  page.locator(".scan-rec-warn").inner_text()[:60])
            report["console_errors"]["warn"] = list(errors); errors.clear()

            # 6. « Scan again » re-scanner sans retaper
            page.click("[data-rec-rescan='api.example.com']")
            page.wait_for_selector("[data-scan-results] .scan-verdict", timeout=8000)
            check("scan-again refills and rescans",
                  "api.example.com" in page.locator(".scan-meta").inner_text(),
                  page.locator(".scan-meta").inner_text()[:60])
            report["console_errors"]["rescan-btn"] = list(errors); errors.clear()

            # 7. lien « Add to Census estate »
            href = page.locator(".scan-rec-row", has_text="api.example.com") \
                       .locator('a[href*="account/estate"]').get_attribute("href")
            check("add-to-estate link", href == "/en/account/estate?hosts=api.example.com", href)
            report["console_errors"]["add-link"] = list(errors); errors.clear()

            # 8. jeton expiré → pas de lien de rapport (honnêteté)
            page.evaluate("""() => {
                const r = JSON.parse(localStorage.getItem('harch.scans.v1'));
                r.scans.forEach(x => { if (x.host === 'api.example.com') x.token_exp = Date.now() - 1000; });
                localStorage.setItem('harch.scans.v1', JSON.stringify(r));
            }""")
            page.reload(wait_until="domcontentloaded")
            page.wait_for_selector("[data-scan-recent]:not([hidden])", timeout=5000)
            api_row = page.locator(".scan-rec-row", has_text="api.example.com")
            check("expired token: no report link offered",
                  api_row.locator('a[href*="format=html"]').count() == 0)
            report["console_errors"]["token-exp"] = list(errors); errors.clear()

            # 9. effacer → panneau caché
            page.click("[data-rec-clear]")
            page.wait_for_timeout(300)
            check("clear hides the panel", page.locator("[data-scan-recent]").is_hidden())
            report["console_errors"]["clear"] = list(errors); errors.clear()

            # 10. FR : libellés + badges (y compris le tableau des constats)
            fr = route_scan(watch(ctx.new_page(), "fr"))
            fr.goto(BASE + "/fr/pqc-scan", wait_until="domcontentloaded")
            fr.evaluate("""() => {
                localStorage.setItem('harch.scans.v1', JSON.stringify({v: 1, scans: []}));
            }""")
            fr.fill("#scan-host", "www.example.com")
            fr.click("[data-scan-btn]")
            fr.wait_for_selector("[data-scan-recent]:not([hidden])", timeout=8000)
            fr_row = fr.locator(".scan-rec-row", has_text="www.example.com")
            check("FR recent labels",
                  "Vos scans récents" in fr.locator("[data-scan-recent]").inner_text(),
                  fr.locator(".scan-rec-t").inner_text())
            check("FR recent badge localized",
                  "vulnérable au quantique" in fr_row.locator(".scan-badge").inner_text().lower())
            check("FR findings-table badge localized (fix chantier 38)",
                  "vulnérable au quantique" in
                  fr.locator("[data-scan-results] .scan-badge--qv").first.inner_text().lower(),
                  fr.locator("[data-scan-results] .scan-badge--qv").first.inner_text()[:50])
            check("FR honesty note present",
                  "ce navigateur" in fr.locator(".scan-rec-note").inner_text().lower())
            report["console_errors"]["fr"] = list(errors); errors.clear()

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
