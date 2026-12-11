#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 108 — évaluation globale, AXE RENDU EXHAUSTIF.

Usage : python3 scripts/eval108_render.py <viewport> <locale>
  viewport ∈ desktop (1600×900) | tablet (768×1024) | mobile (390×844)
  locale   ∈ en | fr

Charge TOUTES les pages de la locale au viewport donné sur le serveur
statique local (serve_dev.py :8088, gzip fidèle Vercel) et enregistre par
page : erreurs console, pageerror, réponses ≥ 400, requêtes échouées,
débordement horizontal (scrollWidth != clientWidth), temps de chargement,
poids transféré (resource entries), nombre de nœuds DOM.

Sortie : qa/chantier108/render_<viewport>_<locale>.jsonl
"""
import json
import os
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
BASE = "http://127.0.0.1:8088"
VP = sys.argv[1] if len(sys.argv) > 1 else "desktop"
LOC = sys.argv[2] if len(sys.argv) > 2 else "en"
VPS = {"desktop": {"width": 1600, "height": 900},
       "tablet": {"width": 768, "height": 1024},
       "mobile": {"width": 390, "height": 844}}
OUT = os.path.join(ROOT, "qa", "chantier108", "render_%s_%s.jsonl" % (VP, LOC))
os.makedirs(os.path.dirname(OUT), exist_ok=True)

pages = []
for dirpath, _, files in os.walk(os.path.join(DIST, LOC)):
    for fn in files:
        if fn.endswith(".html") and fn not in ("design-system.html",):
            rel = os.path.relpath(os.path.join(dirpath, fn), os.path.join(DIST, LOC))
            url = ("/" + LOC) if rel == "index.html" else ("/" + LOC + "/" + rel[:-5])
            pages.append(url)
pages.sort()

MEASURE = """() => {
  const nav = performance.getEntriesByType('navigation')[0];
  const res = performance.getEntriesByType('resource');
  let bytes = {doc: nav ? nav.transferSize : 0, css: 0, js: 0, img: 0, font: 0, media: 0, other: 0};
  let nreq = res.length;
  for (const r of res) {
    const t = r.initiatorType || 'other';
    if (r.transferSize === 0 && r.decodedBodySize === 0) continue;
    const b = r.transferSize || r.decodedBodySize || 0;
    if (t === 'css' || /\\.css$/.test(r.name)) bytes.css += b;
    else if (t === 'script' || /\\.js$/.test(r.name)) bytes.js += b;
    else if (t === 'img' || /\\.(png|jpe?g|webp|svg|gif)$/.test(r.name)) bytes.img += b;
    else if (t === 'link' && /font/i.test(r.name)) bytes.font += b;
    else if (/\\.(woff2?|ttf|otf)$/.test(r.name)) bytes.font += b;
    else if (t === 'video' || /\\.(mp4|webm)$/.test(r.name)) bytes.media += b;
    else bytes.other += b;
  }
  const de = document.documentElement;
  return {sw: de.scrollWidth, cw: de.clientWidth, bsw: document.body.scrollWidth,
          nodes: document.getElementsByTagName('*').length,
          dcl: nav ? Math.round(nav.domContentLoadedEventEnd) : null,
          load: nav ? Math.round(nav.loadEventEnd) : null,
          bytes, nreq};
}"""


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport=VPS[VP])
        pg = ctx.new_page()
        console, pageerrors, bad, failed = [], [], [], []
        pg.on("console", lambda m: console.append(m.type + ": " + m.text[:200]) if m.type == "error" else None)
        pg.on("pageerror", lambda e: pageerrors.append(str(e)[:200]))
        pg.on("response", lambda r: bad.append([r.url, r.status]) if r.status >= 400 else None)
        pg.on("requestfailed", lambda rq: failed.append([rq.url, rq.failure and rq.failure.error_text[:60]]))
        out = open(OUT, "w", encoding="utf-8")
        for i, url in enumerate(pages):
            console.clear(); pageerrors.clear(); bad.clear(); failed.clear()
            t0 = time.time()
            rec = {"vp": VP, "url": url}
            try:
                try:
                    pg.goto(BASE + url, wait_until="load", timeout=25000)
                except Exception:
                    pg.goto(BASE + url, wait_until="domcontentloaded", timeout=25000)
                pg.wait_for_timeout(300)
                rec["wall_ms"] = round((time.time() - t0) * 1000)
                try:
                    rec.update(pg.evaluate(MEASURE))
                except Exception as e:
                    rec["measure_error"] = str(e)[:100]
            except Exception as e:
                rec["load_error"] = str(e)[:160]
            if console:
                rec["console"] = list(console)
            if pageerrors:
                rec["pageerror"] = list(pageerrors)
            if bad:
                rec["resp_4xx"] = bad
            if failed:
                rec["req_failed"] = failed
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if (i + 1) % 40 == 0:
                print("%s/%s %s %s — %d/%d" % (VP, LOC, url, "", i + 1, len(pages)))
        out.close()
        browser.close()
    print("→", OUT, "—", len(pages), "pages")


if __name__ == "__main__":
    main()
