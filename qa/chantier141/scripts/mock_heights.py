#!/usr/bin/env python3
"""Measure intrinsic heights of each product mock at mobile/desktop widths."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/registry/mock-heights.json"


async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp, w, h in [("mobile", 390, 844), ("desktop", 1440, 900)]:
            ctx = await browser.new_context(viewport={"width": w, "height": h})
            page = await ctx.new_page()
            routes = {
                "/platform/white-box": ".overflow-hidden.h-\\[360px\\]",  # not reliable; measure the visual child instead
            }
            res[vp] = {}
            for route in ["/platform/white-box", "/platform/black-box", "/platform/code-review", "/platform/agents", "/platform/cloud", "/"]:
                await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
                await page.wait_for_timeout(1500)
                # find the fixed-height window and its inner visual; measure inner natural height
                data = await page.evaluate(r"""
(() => {
  const wins = Array.from(document.querySelectorAll('main [class*="h-["]')).filter(e => {
    const cs = getComputedStyle(e);
    return cs.overflow === 'hidden' || cs.overflowY === 'hidden';
  });
  const out = [];
  for (const w of wins) {
    const h = w.getBoundingClientRect().height;
    if (h < 300) continue;
    const inner = w.firstElementChild;
    const ih = inner ? (inner.scrollHeight || inner.getBoundingClientRect().height) : 0;
    out.push({winCls: (w.className||'').toString().slice(0,56), winH: Math.round(h),
              innerH: Math.round(ih), clip: Math.round(ih - h)});
  }
  return out;
})()""")
                res[vp][route] = data
            await ctx.close()
        await browser.close()
    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    for vp in res:
        print(f"=== {vp}")
        for route, wins in res[vp].items():
            for w in wins:
                if w["clip"] > 20:
                    print(f"  {route}: winH={w['winH']} innerH={w['innerH']} CLIP={w['clip']} [{w['winCls'][:40]}]")


asyncio.run(main())
