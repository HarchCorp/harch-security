"""Chantier 142 — A3 reference-side hero/seam grammar probe (Trident).

Measures the same composition dimensions as a3_driftmap.py on the
REFERENCE's product + solutions families, so drift claims on Harch are
judged against the reference's own per-family grammar, not against a
fictional uniformity.

Usage: python3 a3_trident_ref.py
Output: qa/chantier142/evidence/A3/drift/trident-ref-heroes.json
"""
import json, os

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(ROOT, "qa", "chantier142", "evidence", "A3", "drift")

ROUTES = [
    "/products", "/products/web-app-pentesting", "/products/black-box-pentest",
    "/products/white-box-pentest", "/products/cloud-security", "/products/pr-review",
    "/products/agents", "/solutions", "/solutions/cloud", "/solutions/enterprise",
    "/solutions/startups", "/how-it-works",
]
BASE = "https://trident.security"

JS = r"""
() => {
  const lum = c => { const m = c.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)/); return m ? (+m[1]*.2126 + +m[2]*.7152 + +m[3]*.0722)/255 : null; };
  const main = document.querySelector('main') || document.body;
  const docH = document.documentElement.scrollHeight;
  let blocks = [...main.children].filter(el => !['SCRIPT','STYLE','NOSCRIPT'].includes(el.tagName));
  if (blocks.length <= 2 && blocks[0] && blocks[0].getBoundingClientRect().height > docH * 0.6) {
    blocks = [...blocks[0].children].filter(el => el.getBoundingClientRect().height > 20);
  }
  const sec = blocks.map(el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    const l = lum(cs.backgroundColor);
    return {tag: el.tagName.toLowerCase(), cls: (el.className||'').toString().replace(/\s+/g,' ').slice(0,60),
            y: +r.y.toFixed(0), h: +r.height.toFixed(0), bg: cs.backgroundColor,
            tone: l===null?'clear':(l<.35?'dark':'light'), pt: cs.paddingTop, pb: cs.paddingBottom}; }).filter(s=>s.h>30);
  const bands = [];
  for (const el of document.querySelectorAll('[aria-hidden="true"]')) {
    const svg = el.querySelector('svg');
    if (svg) { const vb = svg.getAttribute('viewBox') || '';
      if (vb.includes('5280') || vb.includes('4096')) { const r = el.getBoundingClientRect();
        bands.push({y:+r.y.toFixed(0), h:+r.height.toFixed(0), size: vb.includes('5280')?'home160':'page64'}); } } }
  const h1 = document.querySelector('main h1') || document.querySelector('h1');
  let hero = null;
  if (h1) { const r = h1.getBoundingClientRect(); const cs = getComputedStyle(h1);
    hero = {fs: cs.fontSize, fw: cs.fontWeight, ls: cs.letterSpacing, w: +r.width.toFixed(0), h: +r.height.toFixed(0), x: +r.x.toFixed(0)};
    let el = h1;
    for (let i=0;i<6;i++) { el = el.parentElement; if (!el) break;
      const g = getComputedStyle(el); if (g.display.includes('grid')) { hero.grid = g.gridTemplateColumns.slice(0,60); break; } }
    const hs = h1.closest('section, header');
    if (hs) { const hr = hs.getBoundingClientRect(); hero.secH = +hr.height.toFixed(0);
      hero.canvas = hs.querySelectorAll('canvas').length; hero.secBg = getComputedStyle(hs).backgroundColor; } }
  const footer = document.querySelector('footer');
  const last = sec.length ? sec[sec.length-1] : null;
  return {url: location.pathname, docH, hero, sections: sec.slice(0,14), bands: bands.slice(0,10),
          footerGap: footer && last ? +(footer.getBoundingClientRect().top - (last.y+last.h)).toFixed(0) : null,
          footerBg: footer ? getComputedStyle(footer).backgroundColor : null};
}
"""

def main():
    os.makedirs(OUT, exist_ok=True)
    res = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        for r in ROUTES:
            try:
                page.goto(BASE + r, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(2200)
                h = page.evaluate("document.documentElement.scrollHeight")
                y = 0
                while y < h:
                    y += 540
                    page.evaluate(f"window.scrollTo(0,{y})")
                    page.wait_for_timeout(200)
                d = page.evaluate(JS)
                res[r] = d
                hero = d["hero"] or {}
                print(f"OK {r}: docH={d['docH']} h1={hero.get('fs')}/{hero.get('fw')} w={hero.get('w')} grid='{(hero.get('grid') or '')[:40]}' heroH={hero.get('secH')} bands={len(d['bands'])} sec={len(d['sections'])}")
            except Exception as e:
                print(f"FAIL {r}: {e}")
        ctx.close(); b.close()
    with open(os.path.join(OUT, "trident-ref-heroes.json"), "w") as fh:
        json.dump(res, fh, indent=1)

if __name__ == "__main__":
    main()
