#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""capture_terrain_88.py — Chantier 88 (WALL 5) : terrain PRODUCTION.

Protocole 85/87 : viewport captures (lisibles VLM), états interactifs
joués avant la capture, console écoutée (0 erreur attendu). Production
https://harchsecurity.tech — la couche f88 doit être servie.

Sortie : qa/chantier88/terrain/*.png + terrain_facts.json.
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
OUT = "qa/chantier88/terrain"
os.makedirs(OUT, exist_ok=True)

# (slug, path, states) — états interactifs joués avant capture
SHOTS = [
    ("home-en", "/en/", ["term3"]),
    ("home-fr", "/fr/", ["term3"]),
    ("sol-mech-en", "/en/solutions/ransomware-defense", ["act2"]),
    ("sol-mech-fr", "/fr/solutions/ransomware-defense", ["act2"]),
    ("sol-wizard-en", "/en/solutions", ["wizard1"]),
    ("ind-chain-en", "/en/industries/healthcare", ["step4"]),
    ("ind-chain-fr", "/fr/industries/healthcare", ["step4"]),
    ("ind-rank-en", "/en/industries", ["rank"]),
    ("svc-canvas-en", "/en/services/incident-response", ["step3"]),
    ("svc-canvas-fr", "/fr/services/incident-response", ["step3"]),
    ("blog-toc-en", "/en/blog/ransomware-defense-fundamentals", ["toc2"]),
    ("prod-sheet-en", "/en/products/edr", ["sort"]),
    ("prod-sheet-fr", "/fr/products/edr", []),
    ("pqc-quad-en", "/en/pqc", []),
    ("about-tl-en", "/en/about", []),
    ("contact-recap-en", "/en/contact", ["fillform"]),
]

VIEWPORTS = [("d", {"viewport": {"width": 1280, "height": 800}}),
             ("m", {"viewport": {"width": 375, "height": 812}, "is_mobile": True,
                    "device_scale_factor": 2})]

FACTS = []


def fire(page, state):
    try:
        if state == "term3":
            for _ in range(3):
                page.wait_for_timeout(1400)
        elif state == "act2":
            page.locator("[data-f88-step]").nth(1).click()
        elif state == "step4":
            page.locator("[data-f88-step]").nth(3).click()
        elif state == "step3":
            page.locator("[data-f88-step]").nth(2).click()
        elif state == "rank":
            page.click('[data-f88-rank-btn="vol"]')
        elif state == "wizard1":
            page.locator(".v26-opt").nth(1).click()
        elif state == "toc2":
            page.locator("[data-f88-toc] a").nth(1).click()
        elif state == "sort":
            th = page.locator("[data-v26-table] th[data-v26-sort]").first
            th.scroll_into_view_if_needed()
            th.click()
        elif state == "fillform":
            page.fill("#cf-name", "Capture Person")
            page.fill("#cf-mail", "capture@example.com")
            page.click("[data-cform-submit]")
            page.wait_for_timeout(200)
            page.fill("#cf-msg", "We need a PQC exposure assessment before the 2030 deadline.")
            page.check("#cf-ok")
            page.click("[data-cform-submit]")
        page.wait_for_timeout(300)
    except Exception as e:
        return str(e)
    return None


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for slug, path, states in SHOTS:
            errors = []
            req_failed = []
            for vp_tag, vp in VIEWPORTS:
                ctx = browser.new_context(**vp)
                page = ctx.new_page()
                page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                page.on("requestfailed", lambda r: req_failed.append(r.url))
                resp = page.goto(BASE + path, wait_until="load")
                page.wait_for_timeout(500)
                # le tri de la datasheet est un contrôle desktop : sur mobile
                # la table est empilée (thead masqué par design, max-width:760px)
                page_states = [st for st in states if st != "sort" or vp_tag == "d"]
                for st in page_states:
                    err = fire(page, st)
                    if err:
                        errors.append("fire:%s:%s" % (st, err[:120]))
                f = os.path.join(OUT, "%s-%s.png" % (slug, vp_tag))
                page.screenshot(path=f, full_page=False)
                status = resp.status if resp else 0
                html = page.content()
                f88 = html.count("f88-")
                FACTS.append({
                    "slug": slug, "path": path, "vp": vp_tag, "status": status,
                    "f88_markers": f88,
                    "console_errors": len(errors),
                    "error_samples": errors[:4],
                    "failed_requests": req_failed[:4],
                })
                ctx.close()
                print("%-18s %-4s status=%d f88=%d err=%d" % (slug, vp_tag, status, f88, len(errors)))
        browser.close()
    with open(os.path.join(OUT, "terrain_facts.json"), "w", encoding="utf-8") as fh:
        json.dump(FACTS, fh, ensure_ascii=False, indent=1)
    tot_err = sum(x["console_errors"] for x in FACTS)
    tot_f88 = sum(x["f88_markers"] for x in FACTS)
    print("\nTOTAL: %d captures, %d erreurs console, %d marqueurs f88 servis" % (
        len(FACTS), tot_err, tot_f88))
    if tot_err:
        sys.exit(2)


if __name__ == "__main__":
    main()
