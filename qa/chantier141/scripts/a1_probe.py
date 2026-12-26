#!/usr/bin/env python3
"""a1_probe.py — DOM measurements for hero text alignment + line rects + colors.
Usage: a1_probe.py <route> > json
Measures per-line alignment of h1/h2 (via Range rects) and text colors,
plus page bg + canvas presence, at mobile viewport.
"""
import sys, json, asyncio

ROUTE = sys.argv[1]
BASE = "https://harchsecurity.tech"

JS = r"""
(() => {
  const out = {h1: null, blocks: []};
  const lum = (c) => { const m = c.match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)/); if(!m) return null;
    const [r,g,b] = m.slice(1).map(Number); return (0.2126*r+0.7152*g+0.0722*b)/255; };
  const h1 = document.querySelector('h1');
  if (h1) {
    const cs = getComputedStyle(h1);
    const range = document.createRange(); range.selectNodeContents(h1);
    const lines = [];
    let lastBottom = null;
    for (let i = 0; i < range.getClientRects().length; i++) {
      const r = range.getClientRects()[i];
      if (r.width < 2) continue;
      if (lastBottom !== null && Math.abs(r.top - lastBottom) < 2) continue;
      lastBottom = r.top;
      lines.push({x: Math.round(r.left), w: Math.round(r.width), top: Math.round(r.top), text: null});
    }
    out.h1 = {textAlign: cs.textAlign, color: cs.color, fontSize: cs.fontSize, lineHeight: cs.lineHeight,
              rect: {x: Math.round(h1.getBoundingClientRect().x), w: Math.round(h1.getBoundingClientRect().width)}, lines};
    // grab text per line by walking text nodes
    const texts = Array.from(h1.querySelectorAll('*')).length ? Array.from(h1.childNodes).filter(n=>n.nodeType===3) : [];
    out.h1.nodeTexts = texts.map(t => t.textContent.trim()).filter(Boolean);
  }
  // hero paragraph + first 3 sections' headings & paragraphs
  const main = document.querySelector('main');
  for (const el of main.querySelectorAll('h1, h2, p')) {
    const r = el.getBoundingClientRect();
    if (r.width < 10 || r.bottom < 0 || r.top > innerHeight) continue;
    const cs = getComputedStyle(el);
    out.blocks.push({tag: el.tagName, text: (el.textContent||'').trim().slice(0,60),
      x: Math.round(r.x), y: Math.round(r.top + scrollY), w: Math.round(r.width),
      align: cs.textAlign, color: cs.color, fs: cs.fontSize, lh: cs.lineHeight, fw: cs.fontWeight});
  }
  out.bg = getComputedStyle(document.body).backgroundColor;
  return out;
})()
"""

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width":390,"height":844}, is_mobile=True, has_touch=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        page = await ctx.new_page()
        await page.goto(BASE + ROUTE, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        data = await page.evaluate(JS)
        await ctx.close(); await browser.close()
    print(json.dumps(data, indent=1))

asyncio.run(main())
