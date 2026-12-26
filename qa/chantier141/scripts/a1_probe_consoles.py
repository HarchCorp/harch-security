#!/usr/bin/env python3
"""A1 DOM probe 2 — hero console card bottom-clipping + tab/badge rows.

For routes with a fixed-height overflow-hidden hero console card
(black-box, white-box, cloud, code-review, agents, home):
  - card rect + computed overflow
  - child text leaves whose rect crosses the card bottom edge (cut mid-glyph)
  - console header row elements (tabs, badges) and their x-extents vs card edge
Saves evidence JSON + 2x crops of the console area for VLM verification.
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/A1"
ROUTES = ["/", "/platform/black-box", "/platform/white-box", "/platform/cloud",
          "/platform/code-review", "/platform/agents"]

JS = r"""
() => {
  const hero = document.querySelector('main section');
  const card = hero ? hero.querySelector('.overflow-hidden') : null;
  if (!card) return {error: 'no card'};
  const cr = card.getBoundingClientRect();
  const abs = (r) => ({x:r.x, y:r.y+scrollY, r:r.right, b:r.bottom});
  const out = {card: {x:cr.x, y:cr.y+scrollY, w:cr.width, h:cr.height,
                      cls: card.className.toString().slice(0,90)},
               ovx: getComputedStyle(card).overflowX};
  // text leaves inside the card whose box crosses the card's bottom edge
  const leaves = [...card.querySelectorAll('*')].filter(e => e.children.length===0 &&
      (e.textContent||'').trim().length > 0);
  out.cut = leaves.map(e => {
    const r = e.getBoundingClientRect();
    return {t:(e.textContent||'').trim().slice(0,44), y:Math.round(r.y+scrollY),
            h:Math.round(r.height), bottom_in_card: Math.round(cr.bottom - r.bottom)};
  }).filter(o => o.bottom_in_card !== 0 && o.bottom_in_card > -60 && o.bottom_in_card < 30)
    .slice(0, 12);
  // last 3 leaves fully inside, for context
  out.lastInside = leaves.slice(-3).map(e => { const r = e.getBoundingClientRect();
    return {t:(e.textContent||'').trim().slice(0,44), y:Math.round(r.y+scrollY)}; });
  // top row: first ~12 leaves near card top (tabs/badges)
  out.topRow = leaves.slice(0, 12).map(e => { const r = e.getBoundingClientRect();
    return {t:(e.textContent||'').trim().slice(0,24), x:Math.round(r.x), r:Math.round(r.right),
            y:Math.round(r.y+scrollY), w:Math.round(r.width)}; });
  return out;
}
"""

async def main():
    results = {}
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        ctx = await browser.new_context(viewport={"width":390,"height":844},
                 device_scale_factor=2, is_mobile=True, has_touch=True,
                 user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        page = await ctx.new_page()
        for r in ROUTES:
            await page.goto(BASE + r, wait_until="networkidle")
            await page.wait_for_timeout(1000)
            res = await page.evaluate(JS)
            slug = r.strip('/').replace('/','-') or 'home'
            # 2x crop of the hero console area (card rect in viewport coords)
            if isinstance(res, dict) and 'card' in res:
                cr = res['card']
                await page.screenshot(path=f"{OUT}/a1-probe-console-{slug}.png",
                    clip={"x":max(0,cr['x']-8), "y":max(0,cr['y']-40),
                          "width":min(390,cr['w']+16), "height":min(700,cr['h']+80)})
            results[r] = res
        await browser.close()
    json.dump(results, open(f"{OUT}/a1-probe-consoles.json","w"), indent=1)
    print(json.dumps(results, indent=1))

asyncio.run(main())
