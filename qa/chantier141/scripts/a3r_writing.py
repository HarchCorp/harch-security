#!/usr/bin/env python3
"""A3r probe: /writing featured plate composition below lg (X020 verification)
+ card rail / grid measurement + chip/plate icon geometry."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
VPS = {"tablet": (768, 1024), "laptop": (1280, 800)}

JS = r"""
(() => {
  const out = {plate: null, featuredGrid: null, cards: [], chips: [], interactiveDivs: []};
  // find elements whose class mentions plate / dither
  const plateEls = document.querySelectorAll('[class*="plate"], [class*="dither"], [class*="mask"]');
  for (const el of plateEls) {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    if (r.width < 20 || r.height < 10) continue;
    out.plate = out.plate || {};
    const list = out.plate[el.tagName] || (out.plate[el.tagName] = []);
    list.push({cls: (el.className||'').toString().slice(0,140), x: Math.round(r.x), y: Math.round(r.y),
      w: Math.round(r.width), h: Math.round(r.height),
      maskImage: cs.maskImage.slice(0,220), maskPosition: cs.maskPosition, maskSize: cs.maskSize,
      maskRepeat: cs.maskRepeat, background: cs.backgroundImage.slice(0,120),
      position: cs.position, inset: cs.inset, cursor: cs.cursor, role: el.getAttribute('role')});
  }
  // featured section / grid
  const secs = document.querySelectorAll('main section');
  for (const s of secs) {
    const r = s.getBoundingClientRect();
    const grids = s.querySelectorAll('[class*="grid"]');
    if (s.querySelector('[class*="plate"]') || (s.textContent||'').includes('plate 01')) {
      out.featuredGrid = {sectionCls: (s.className||'').toString().slice(0,120),
        secW: Math.round(r.width), secH: Math.round(r.height), y: Math.round(r.y)};
      for (const g of grids) {
        const gr = g.getBoundingClientRect();
        const gc = getComputedStyle(g);
        out.featuredGrid.grids = out.featuredGrid.grids || [];
        out.featuredGrid.grids.push({cls: (g.className||'').toString().slice(0,140),
          cols: gc.gridTemplateColumns, gap: gc.gap, w: Math.round(gr.width), h: Math.round(gr.height),
          children: g.children.length});
      }
    }
  }
  // writing index cards
  for (const a of document.querySelectorAll('main a')) {
    const r = a.getBoundingClientRect();
    if (r.width < 140 || r.height < 60) continue;
    const cs = getComputedStyle(a);
    out.cards.push({href: a.getAttribute('href'), x: Math.round(r.x), y: Math.round(r.y + scrollY),
      w: Math.round(r.width), h: Math.round(r.height), display: cs.display, cls: (a.className||'').toString().slice(0,100)});
  }
  // chips with svgs flagged off-center
  for (const el of document.querySelectorAll('[class*="chip"], [class*="tag"]')) {
    const r = el.getBoundingClientRect();
    const svg = el.querySelector('svg');
    if (svg) {
      const sr = svg.getBoundingClientRect();
      out.chips.push({text: (el.textContent||'').trim().slice(0,50),
        cls: (el.className||'').toString().slice(0,80),
        elRect: {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)},
        svgRect: {x: Math.round(sr.x), y: Math.round(sr.y), w: Math.round(sr.width), h: Math.round(sr.height)},
        svgPos: getComputedStyle(svg).position});
    }
  }
  // interactive divs (the overlapping DIVs from geometry)
  for (const el of document.querySelectorAll('main div')) {
    const cs = getComputedStyle(el);
    const role = el.getAttribute('role');
    const interactive = cs.cursor === 'pointer' || role === 'button';
    if (!interactive) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 100) continue;
    out.interactiveDivs.push({cls: (el.className||'').toString().slice(0,120),
      role, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
      text: (el.textContent||'').trim().slice(0,60)});
  }
  return out;
})()
"""

async def main():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp in ("tablet", "laptop"):
            ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
            page = await ctx.new_page()
            await page.goto(BASE + "/writing", wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(1500)
            results[vp] = await page.evaluate(JS)
            await ctx.close()
        await browser.close()
    with open("/home/z/my-project/harch-security/qa/chantier141/evidence/A3r/writing-plate.json", "w") as f:
        json.dump(results, f, indent=1, ensure_ascii=False)
    print(json.dumps(results, indent=1, ensure_ascii=False)[:7000])
asyncio.run(main())
