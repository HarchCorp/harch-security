#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_live_scan.py — Chantier 36 : vérification navigateur de production.

Playwright contre https://harchsecurity.tech :
  1. /en/pqc-scan : saisie d'un vrai hôte (harchsecurity.tech) → verdict
     quantum-vulnerable rendu en place + tableau des constats (5-6 lignes).
  2. /fr/pqc-scan : idem en français (verdict FR).
  3. Hôte mal formé → verdict d'erreur.
  4. Chantier 43 : clic sur « Download the PDF report » → vrai PDF
     téléchargé (nom harch-pqc-scan-*, en-tête %PDF-).
Exit 1 si échec. Écrit qa/live_scan.json.
"""
import json
import sys

from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
import pathlib as _pl
OUT = str(_pl.Path(__file__).resolve().parents[1] / "qa" / "live_scan.json")

results = []


def rec(name, ok, detail=""):
    results.append({"name": name, "ok": bool(ok), "detail": str(detail)[:200]})
    print(("  ✓ " if ok else "  ✗ ") + name + (" — " + str(detail)[:120] if not ok else ""))


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        page = ctx.new_page()
        page.set_default_timeout(30000)
        errors = []
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)

        # ---- EN flow
        page.goto(BASE + "/en/pqc-scan", wait_until="load")
        page.wait_for_timeout(500)
        page.fill("#scan-host", "harchsecurity.tech")
        page.click("[data-scan-btn]")
        page.wait_for_timeout(2500)  # real network: Vercel function + TLS handshake
        body = page.content()
        rec("EN : verdict quantum rendu", page.locator(".scan-verdict--qv").count() >= 1, "")
        rec("EN : titre du verdict", "Quantum-vulnerable public-key cryptography in use" in body, "")
        rec("EN : tableau 5-6 constats", 5 <= page.locator(".scan-table tbody tr").count() <= 6,
            page.locator(".scan-table tbody tr").count())
        # Chantier 74 : le certificat du site est ECDSA (SHA384) — l'attente
        # RSA datait du chantier 36. On vérifie désormais qu'au moins un
        # algorithme de certificat est classifié (family + nist remplis),
        # quel que soit le certificat déployé.
        # Chantier 75 : le mur testait le JETON BRUT « deprecated_2030 » que
        # l'interface ne rend jamais — elle rend le libellé humain
        # (« Quantum-vulnerable — deprecated after 2030 (NIST IR 8547) »).
        # La preuve commitée du 74 (qa/live_scan.json) montre ce check
        # ok:false — le mur mesurait autre chose que le produit. Corrigé :
        # il teste désormais le verdict RENDU, le comportement réel.
        rec("EN : algorithme certificat classifié",
            ("id-ecPublicKey" in body or "rsaEncryption" in body)
            and "deprecated after 2030" in body, "")
        rec("EN : zéro erreur console", not errors, errors[:2])

        # ---- Chantier 43 : PDF en libre-service (clic → téléchargement réel)
        try:
            with page.expect_download(timeout=30000) as dl_info:
                page.click("[data-scan-pdf]")
            dl = dl_info.value
            fname = dl.suggested_filename or ""
            head = b""
            try:
                with open(dl.path(), "rb") as fh:
                    head = fh.read(8)
            except Exception:
                pass
            rec("EN : PDF téléchargé (nom + %PDF-)",
                fname.startswith("harch-pqc-scan-") and head.startswith(b"%PDF-"),
                "%s / %r" % (fname, head))
        except Exception as e:
            rec("EN : PDF téléchargé (nom + %PDF-)", False, str(e)[:120])

        # ---- FR flow
        page.goto(BASE + "/fr/pqc-scan", wait_until="load")
        page.wait_for_timeout(500)
        page.fill("#scan-host", "github.com")
        page.click("[data-scan-btn]")
        page.wait_for_timeout(2500)
        body = page.content()
        rec("FR : verdict quantum rendu", page.locator(".scan-verdict--qv").count() >= 1, "")
        rec("FR : titre du verdict FR", "Cryptographie à clé publique vulnérable au quantique en usage" in body, "")
        rec("FR : tableau 5-6 constats", 5 <= page.locator(".scan-table tbody tr").count() <= 6,
            page.locator(".scan-table tbody tr").count())

        # ---- error path
        page.fill("#scan-host", "a..b")
        page.click("[data-scan-btn]")
        page.wait_for_timeout(400)
        rec("ERREUR : hôte mal formé → verdict d'erreur",
            page.locator(".scan-verdict--err").count() >= 1, "")

        # ---- mobile viewport quick check
        ctx2 = b.new_context(viewport={"width": 375, "height": 700}, is_mobile=True, has_touch=True)
        pg2 = ctx2.new_page()
        pg2.goto(BASE + "/en/pqc-scan", wait_until="load")
        pg2.wait_for_timeout(400)
        ov = pg2.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        rec("mobile 375px : zéro overflow", ov == 0, ov)
        pg2.fill("#scan-host", "google.com")
        pg2.click("[data-scan-btn]")
        pg2.wait_for_timeout(2500)
        rec("mobile : verdict rendu", pg2.locator(".scan-verdict--qv").count() >= 1, "")
        ctx2.close()
        ctx.close()
        b.close()

    json.dump(results, open(OUT, "w"), indent=2)
    bad = [r for r in results if not r["ok"]]
    print("\n%d/%d vérifications passées" % (len(results) - len(bad), len(results)))
    if bad:
        print("ÉCHECS :")
        for r in bad:
            print("  ✗ %s — %s" % (r["name"], r["detail"]))
        return 1
    print("OK — qa/live_scan.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
