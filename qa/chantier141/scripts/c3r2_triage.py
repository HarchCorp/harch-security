#!/usr/bin/env python3
"""C3r2 triage of tablet-sweep suspects: home rail-vs-heading overlaps, sub-9px
label inventory, two clipped-text cases."""
import asyncio, json
from playwright.async_api import async_playwright
BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C3r2/triage.json"

HOME_JS = r"""
(() => {
  const grab = (t) => Array.from(document.querySelectorAll('main *')).filter(e =>
    e.childElementCount === 0 && (e.textContent||'').trim() === t).map(e => {
    const r = e.getBoundingClientRect();
    return {rect: [Math.round(r.x), Math.round(r.y+window.scrollY), Math.round(r.width), Math.round(r.height)],
            cls: (e.className||'').toString().slice(0,60),
            parent: e.parentElement ? (e.parentElement.className||'').toString().slice(0,60) : null,
            ariaHidden: e.closest('[aria-hidden=true]') !== null,
            section: e.closest('section') ? (e.closest('section').querySelector('h2,h3')||{}).textContent : null};
  });
  return {
    browser: grab('browser'),
    api_client: grab('api client'),
    heading_same: grab('The same offensive'),
    trace_cloud: grab('Trace cloud paths'),
    runs_triggered: grab('Runs are triggered'),
    n03: grab('03'),
    coupon: Array.from(document.querySelectorAll('main *')).filter(e =>
      (e.textContent||'').includes('coupon applied twice')).slice(0,2).map(e => {
        const r = e.getBoundingClientRect();
        return {t: (e.textContent||'').trim().slice(0,50), rect: [Math.round(r.x), Math.round(r.y+window.scrollY), Math.round(r.width), Math.round(r.height)],
                cls: (e.className||'').toString().slice(0,70), scrollW: e.scrollWidth, clientW: e.clientWidth,
                ariaHidden: e.closest('[aria-hidden=true]') !== null};
    }),
  };
})()
"""

SMALL_JS = r"""
(() => {
  const out = [];
  for (const e of document.querySelectorAll('main *')) {
    if (e.childElementCount > 0) continue;
    const t = (e.textContent||'').trim();
    if (!t || t.length > 30) continue;
    const fs = parseFloat(getComputedStyle(e).fontSize);
    if (fs < 9) out.push({t: t.slice(0,28), fs, cls: (e.className||'').toString().slice(0,60),
                           ariaHidden: e.closest('[aria-hidden=true]') !== null});
  }
  return out.slice(0, 40);
})()
"""

async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 768, "height": 1024})
        pg = await ctx.new_page()
        await pg.goto(BASE + "/", wait_until="networkidle", timeout=60000)
        await pg.wait_for_timeout(2000)
        res["home_overlaps"] = await pg.evaluate(HOME_JS)

        for route in ["/platform/cloud", "/how-it-works", "/solutions/enterprise"]:
            await pg.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await pg.wait_for_timeout(1800)
            res[route] = await pg.evaluate(SMALL_JS)

        # clipped-text on how-it-works
        await pg.goto(BASE + "/how-it-works", wait_until="networkidle", timeout=60000)
        await pg.wait_for_timeout(1500)
        res["hiw_clipped"] = await pg.evaluate(r"""
        (() => Array.from(document.querySelectorAll('main *')).filter(e =>
          (e.textContent||'').includes('the run keeps watch')).slice(0,2).map(e => {
          const r = e.getBoundingClientRect();
          return {t: (e.textContent||'').trim().slice(0,60),
                  rect: [Math.round(r.x), Math.round(r.y+window.scrollY), Math.round(r.width), Math.round(r.height)],
                  scrollW: e.scrollWidth, clientW: e.clientWidth,
                  cls: (e.className||'').toString().slice(0,70),
                  ariaHidden: e.closest('[aria-hidden=true]') !== null};
        }))()""")
        await ctx.close(); await browser.close()
    with open(OUT, "w") as f: json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1)[:6000])

asyncio.run(main())
