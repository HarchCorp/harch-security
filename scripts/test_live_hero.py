#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_live_hero.py — Chantier 51 : vérification LIVE (production) du CTA du
hero d'accueil, sur harchsecurity.tech, desktop 1440 + mobile 390, EN + FR.
Même géométrie que la garde e2e locale + capture d'évidence."""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "qa", "chantier51")
os.makedirs(OUT, exist_ok=True)

CASES = [
    ("en", "Scan one endpoint free", "PQC assessment — published fees"),
    ("fr", "Scanner un point de terminaison", "Évaluation PQC — tarifs publiés"),
]
DEVICES = [("desktop", 1440, 900), ("mobile", 390, 844)]


def main():
    results, shots = [], []
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for dev, w, h in DEVICES:
            for loc, p_lbl, s_lbl in CASES:
                pg = b.new_context(viewport={"width": w, "height": h}).new_page()
                # Chantier 76 : « load » + 2600 ms (protocole établi des captures
                # 67/71/75/76) — « networkidle » ne se pose jamais sur la home
                # live : les vidéos ambient en boucle émettent des requêtes de
                # buffer en continu (aucune fenêtre calme de 500 ms). Les
                # ASSERTIONS du mur sont inchangées.
                pg.goto(f"{BASE}/{loc}/", wait_until="load", timeout=60000)
                pg.wait_for_timeout(2600)  # hero-go + hlUp
                cta = pg.evaluate(
                    """() => { const c = document.querySelector('.hero-home .hero-cta');
                       if (!c) return null;
                       const cs = getComputedStyle(c);
                       const r = c.getBoundingClientRect();
                       const btns = [...c.querySelectorAll('.btn')].map(b => ({
                         label: b.textContent.trim(), href: b.getAttribute('href'),
                         h: Math.round(b.getBoundingClientRect().height)}));
                       return {display: cs.display, opacity: cs.opacity,
                               in_vp: r.top >= 0 && r.top < innerHeight && r.width > 0 && r.height > 0,
                               overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
                               buttons: btns}; }""")
                ok = (cta and cta["display"] != "none" and float(cta["opacity"]) > .99
                      and cta["in_vp"] and cta["overflow"] == 0 and len(cta["buttons"]) == 2
                      and cta["buttons"][0]["href"].endswith(f"/{loc}/pqc-scan")
                      and cta["buttons"][1]["href"].endswith(f"/{loc}/pqc-assessment")
                      and cta["buttons"][0]["label"] == p_lbl
                      and cta["buttons"][1]["label"] == s_lbl
                      and (70 <= cta["buttons"][0]["h"] <= 90 if dev == "desktop" else True))
                shot = os.path.join(OUT, f"live-{loc}-{dev}.png")
                pg.screenshot(path=shot, clip={"x": 0, "y": 0, "width": w, "height": h})
                shots.append(shot)
                results.append({"case": f"{loc}-{dev}", "ok": ok, "data": cta})
                print(f"{loc} {dev}: {'OK' if ok else 'FAIL'} | {cta}")
                pg.context.close()
        b.close()
    with open(os.path.join(OUT, "live_verification.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)
    n_ok = sum(1 for r in results if r["ok"])
    print(f"\n{n_ok}/{len(results)} vérifications live passées")
    if n_ok != len(results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
