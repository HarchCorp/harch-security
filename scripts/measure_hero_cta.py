#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""measure_hero_cta.py — Chantier 51 : mesure (protocole de clonage §2) du CTA
du hero de l'accueil, avant/après restitution desktop.

Le pied à coulleur machine (jamais à l'œil) :
- captures 1440×900 et 390×844 (EN + FR) ;
- géométrie DOM du bloc .hero-cta et de ses boutons : display, opacity calculée,
  bbox, hauteur de bouton (tolérance protocole : 28–56px), interlignage,
  position relative au sous-titre hero ;
- verdict par appareil : CTA présent et visible ou masqué.

Usage : python3 scripts/measure_hero_cta.py <tag>   # ex. avant | apres
Écrit qa/chantier51/<tag>-*.png + qa/chantier51/<tag>.json
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "qa", "chantier51")
os.makedirs(OUT, exist_ok=True)

PAGES = [("en", "/en/index.html"), ("fr", "/fr/index.html")]
DEVICES = [("desktop", 1440, 900), ("mobile", 390, 844)]

MEASURE_JS = """() => {
  const cta = document.querySelector('.hero-home .hero-cta');
  const sub = document.querySelector('.hero-home .hero-sub');
  const btns = cta ? [...cta.querySelectorAll('.btn')] : [];
  const vis = el => {
    if (!el) return null;
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return {
      display: cs.display, opacity: cs.opacity,
      in_dom: true,
      in_viewport: r.top >= 0 && r.top < innerHeight && r.width > 0 && r.height > 0,
      bbox: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
    };
  };
  return {
    hero_cta: vis(cta),
    hero_sub: vis(sub),
    gap_sub_to_cta: (cta && sub)
      ? Math.round(cta.getBoundingClientRect().top - sub.getBoundingClientRect().bottom) : null,
    buttons: btns.map(b => {
      const r = b.getBoundingClientRect();
      const cs = getComputedStyle(b);
      return {
        label: b.textContent.trim(),
        href: b.getAttribute('href'),
        h: Math.round(r.height), w: Math.round(r.width),
        // protocole §2 — boutons : blobs compacts 28–56px de haut, ratio 2–6
        h_in_tolerance: r.height >= 28 && r.height <= 56,
        w_over_h: +(r.width / r.height).toFixed(2),
        font_size: cs.fontSize, letter_spacing: cs.letterSpacing,
        bg: cs.backgroundColor, color: cs.color,
        radius: cs.borderRadius,
      };
    }),
  };
}"""


def main():
    tag = sys.argv[1] if len(sys.argv) > 1 else "mesure"
    report = {"tag": tag, "base": BASE, "pages": {}}
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for dev, w, h in DEVICES:
            for loc, path in PAGES:
                ctx = b.new_context(viewport={"width": w, "height": h})
                pg = ctx.new_page()
                pg.goto(BASE + path, wait_until="networkidle")
                pg.wait_for_timeout(2600)  # hero-go + hlUp .44s + marge
                data = pg.evaluate(MEASURE_JS)
                shot = os.path.join(OUT, f"{tag}-{loc}-{dev}.png")
                pg.screenshot(path=shot, clip={"x": 0, "y": 0, "width": w, "height": h})
                verdict = "VISIBLE" if (data["hero_cta"] and data["hero_cta"]["display"] != "none"
                                        and float(data["hero_cta"]["opacity"]) > 0.99
                                        and data["hero_cta"]["in_viewport"]) else "HIDDEN"
                data["verdict"] = verdict
                report["pages"][f"{loc}-{dev}"] = data
                print(f"{tag} {loc} {dev} ({w}x{h}): CTA {verdict}"
                      + (f" | buttons={[(x['label'], x['h'], x['w_over_h']) for x in data['buttons']]}"
                         if data["buttons"] else " | (no buttons)"))
                ctx.close()
        b.close()
    out_json = os.path.join(OUT, f"{tag}.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print("written:", out_json)


if __name__ == "__main__":
    main()
