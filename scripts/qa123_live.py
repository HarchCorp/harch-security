#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 123 — QA LIVE : le scanner se souvient sur harchsecurity.tech.

Scan RÉEL en production → panneau des scans récents avec la mesure du jour ;
la même mémoire se lit en français sur la même origine ; 0 erreur console.
Usage : python3 scripts/qa123_live.py   (le déploiement doit être live)
Écrit : qa/chantier123/live_report.json
"""
import json
import os
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "chantier123")
os.makedirs(OUT, exist_ok=True)
BASE = "https://harchsecurity.tech"

report = {"checks": [], "console_errors": {}}


def check(name, ok, detail=""):
    report["checks"].append({"name": name, "ok": bool(ok), "detail": str(detail)[:300]})
    print("%s %s%s" % ("PASS" if ok else "FAIL", name, (" — " + str(detail)[:130]) if detail else ""))


def main():
    html = os.popen("curl -s --max-time 20 %s/en/pqc-scan | grep -c data-scan-recent" % BASE).read().strip()
    try:
        n = int(html)
    except ValueError:
        n = 0
    if n < 1:
        print("le déploiement 123 n'est pas live (marqueur %r)" % html)
        sys.exit(2)

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        errors = []
        page = ctx.new_page()
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))

        # ---- scan réel en production → la mémoire s'écrit
        page.goto(BASE + "/en/pqc-scan", wait_until="domcontentloaded")
        page.wait_for_timeout(400)
        check("fresh live visit: panel hidden", page.locator("[data-scan-recent]").is_hidden())
        page.fill("#scan-host", "harchsecurity.tech")
        page.click("[data-scan-btn]")
        page.wait_for_selector("[data-scan-results] .scan-verdict", timeout=30000)
        page.wait_for_selector("[data-scan-recent]:not([hidden])", timeout=8000)
        row = page.locator(".scan-rec-row", has_text="harchsecurity.tech")
        row_txt = row.inner_text()
        check("REAL production scan → recent row with live measurement",
              "days" in row_txt.lower() and "quantum" in row_txt.lower(), row_txt[:90])
        check("recent citable link offered (fresh token)",
              page.locator('.scan-rec-act a[href*="format=html"]').count() >= 1)
        report["console_errors"]["en-scan"] = list(errors); errors.clear()

        # ---- la même mémoire, lue en français (même origine)
        fr = ctx.new_page()
        fr.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        fr.on("pageerror", lambda e: errors.append(str(e)))
        fr.goto(BASE + "/fr/pqc-scan", wait_until="domcontentloaded")
        fr.wait_for_selector("[data-scan-recent]:not([hidden])", timeout=8000)
        fr_row = fr.locator(".scan-rec-row", has_text="harchsecurity.tech")
        check("FR reads the same memory, localized",
              "Vos scans récents" in fr.locator("[data-scan-recent]").inner_text()
              and "vulnérable au quantique" in fr_row.locator(".scan-badge").inner_text().lower(),
              fr_row.locator(".scan-badge").first.inner_text()[:40])
        check("FR honesty note live",
              "ce navigateur" in fr.locator(".scan-rec-note").inner_text().lower())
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
