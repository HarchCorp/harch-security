#!/usr/bin/env python3
"""A2r — footer overlap probes on production (home route, desktop+wide).

Full-page geometry flagged:
  A) 'Request access' CTA vs 'All writing' link — 150x31px overlap at [1151,5756]
  B) footer logo link vs '├─Agents & integrations' tree item — 127x25 at [120,8654]
Check whether these are visible-real overlaps or hidden/clipped ghosts.
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"

JS = r"""
(() => {
  const out = {a: [], b: []};
  const describe = (el) => {
    const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return {tag: el.tagName, text: (el.textContent||'').trim().slice(0,50),
      href: el.getAttribute('href'),
      rect: {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)},
      display: cs.display, visibility: cs.visibility, opacity: cs.opacity,
      position: cs.position, overflow: cs.overflow};
  };
  // A) Request access vs All writing
  for (const el of document.querySelectorAll('a, button')) {
    const t = (el.textContent||'').trim();
    if (t === 'Request access' || t === 'All writing') out.a.push(describe(el));
  }
  // their common ancestors
  const ra = Array.from(document.querySelectorAll('a,button')).find(e => (e.textContent||'').trim() === 'Request access');
  if (ra) {
    let chain = [];
    let p = ra.parentElement;
    for (let i = 0; i < 4 && p; i++, p = p.parentElement) {
      const r = p.getBoundingClientRect();
      chain.push({cls: (p.className||'').toString().slice(0,50), rect: {y: Math.round(r.y), h: Math.round(r.height)}, display: getComputedStyle(p).display});
    }
    out.aChain = chain;
  }
  // B) logo vs tree items
  for (const el of document.querySelectorAll('a')) {
    const t = (el.textContent||'').trim();
    if (t.startsWith('Harch Security') || t.includes('Agents & integrations')) {
      const d = describe(el);
      if (Math.abs(d.rect.y - 8654) < 200 || t.startsWith('Harch Security')) out.b.push(d);
    }
  }
  return out;
})()
"""


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp, (w, h) in {"desktop": (1440, 900), "wide": (1920, 1280)}.items():
            ctx = await browser.new_context(viewport={"width": w, "height": h})
            page = await ctx.new_page()
            await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2500)
            out = await page.evaluate(JS)
            print(f"--- {vp}: {json.dumps(out, indent=1)}")
            await ctx.close()
        await browser.close()


asyncio.run(main())
