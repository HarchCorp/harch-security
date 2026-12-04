#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_live_estate.py — Chantier 41 : mode parc vérifié EN PRODUCTION.

Playwright contre https://harchsecurity.tech (les scans /api/scan sont
interceptés pour ne pas multiplier les handshakes réels ; le test porte sur
l'UI : bascule de mode, textarea, progression, blocs hôtes, synthèse, CSV,
étape rapport avec lot de jetons).
"""
import json
import sys

from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
results = []


def rec(name, ok, detail=""):
    results.append((name, bool(ok), str(detail)[:150]))
    print(("  ✓ " if ok else "  ✗ ") + name + (" — " + str(detail)[:120] if not ok else ""))


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        errors = []
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        page = ctx.new_page()
        page.set_default_timeout(30000)
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.goto(BASE + "/en/pqc-scan", wait_until="load")
        page.wait_for_timeout(400)
        rec("mode parc : boutons présents", page.locator("[data-scan-mode]").count() == 2, "")
        page.click('[data-scan-mode="multi"]')
        rec("bascule : textarea visible", page.locator("#scan-hosts").is_visible(), "")
        rec("bascule : input simple masqué", page.locator("#scan-host").is_hidden(), "")
        rec("bascule : bouton d'envoi toujours visible", page.locator("[data-scan-btn]").is_visible(), "")
        # intercept scans: 2 hosts with distinct tokens
        def scan_per_host(route):
            url = route.request.url
            host = "a.example.com" if "a.example.com" in url else "b.example.com"
            qv = 1 if host == "a.example.com" else 0
            body = json.dumps({
                "host": host, "tls_version": "TLSv1.3",
                "cipher": "TLS_AES_128_GCM_SHA256", "elapsed_ms": 30,
                "findings": [
                    {"surface": "Certificate public key", "value": "rsaEncryption (2048 bits)",
                     "family": "rsa", "quantum_vulnerable": bool(qv), "nist": "deprecated_2030",
                     "nist_label": "Quantum-vulnerable — deprecated after 2030 (NIST IR 8547)"}],
                "summary": {"quantum_vulnerable": qv, "already_pqc": 0, "total": 1},
                "token": "tokA.sig" if qv else "tokB.sig", "defensive_note": "n"})
            route.fulfill(status=200, content_type="application/json", body=body)
        page.route("**/api/scan**", scan_per_host)
        page.fill("#scan-hosts", "a.example.com\na.example.com\nb.example.com")
        page.click("[data-scan-btn]")
        page.wait_for_timeout(800)
        rec("parc : 2 blocs hôtes (dédoublonné)", page.locator("[data-scan-host-blk]").count() == 2, "")
        rec("parc : synthèse présente", page.locator(".scan-estate-sum").count() == 1, "")
        rec("parc : synthèse 1/2 vulnérable", "1 / 2" in page.content(), "")
        rec("parc : bouton CSV présent", page.locator("[data-scan-csv]").count() == 1, "")
        # report with the token batch
        seen = {}

        def handle_report(route):
            seen["body"] = route.request.post_data
            route.fulfill(status=200, content_type="application/json",
                          body=json.dumps({"ok": True, "ref": "HAR-LIVEEST01",
                                           "storage_mode": "logged", "storage_detail": "function-log",
                                           "received_at": "2026-12-04T00:00:00Z",
                                           "note": "Estate report request recorded."}))
        page.route("**/api/report**", handle_report)
        page.fill("[data-scan-report-mail]", "live@example.com")
        page.click("[data-scan-report-btn]")
        page.wait_for_timeout(600)
        try:
            payload = json.loads(seen.get("body") or "{}")
        except ValueError:
            payload = {}
        rec("rapport : lot de jetons envoyé", payload.get("tokens") == ["tokA.sig", "tokB.sig"], payload.get("tokens"))
        out_txt = page.locator("[data-scan-report-out]").inner_text()
        rec("rapport : référence affichée", "HAR-LIVEEST01" in out_txt, out_txt)
        page.unroute("**/api/report**")
        page.unroute("**/api/scan**")
        # FR page: mode toggle exists too
        page.goto(BASE + "/fr/pqc-scan", wait_until="load")
        page.wait_for_timeout(300)
        rec("[fr] boutons de mode présents", page.locator("[data-scan-mode]").count() == 2, "")
        rec("zéro erreur console", not errors, errors[:1])
        ctx.close()
        b.close()

    bad = [r for r in results if not r[1]]
    print("\n%d/%d vérifications passées" % (len(results) - len(bad), len(results)))
    if bad:
        for n, _, d in bad:
            print("  ✗ %s — %s" % (n, d))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
