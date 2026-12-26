#!/usr/bin/env python3
"""C1r probe C — find the moving '01' leaves: replay the geometry scroll loop on /how-it-works
and at each step list all 2-char numeric leaves + the h1 muted span position."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C1r"

FIND01 = r"""
() => {
  const leaves = [];
  for (const el of document.querySelectorAll('*')) {
    if (el.children.length === 0) {
      const t = (el.textContent || '').trim();
      if (/^0[1-5]$/.test(t) && t.length === 2) {
        const r = el.getBoundingClientRect();
        const cs = getComputedStyle(el);
        leaves.push({t, x: Math.round(r.left), y: Math.round(r.top + window.scrollY),
          w: Math.round(r.width), h: Math.round(r.height), op: cs.opacity,
          vis: cs.visibility, disp: cs.display, tr: cs.transform !== 'none',
          cls: (el.className || '').toString().slice(0, 50)});
      }
    }
  }
  const h1m = [];
  for (const el of document.querySelectorAll('h1 span, span')) {
    if ((el.textContent || '').includes('Every one leaves evidence') && el.children.length <= 1) {
      const r = el.getBoundingClientRect();
      h1m.push({y: Math.round(r.top + window.scrollY), h: Math.round(r.height),
        cls: (el.className || '').toString().slice(0, 40)});
    }
  }
  return {leaves, h1m, scrollY: window.scrollY};
}
"""

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(
            viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True,
            user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                        "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"))
        page = await ctx.new_page()
        await page.goto(BASE + "/how-it-works", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        total = await page.evaluate("document.documentElement.scrollHeight")
        steps = []
        y = 0
        while y <= total:
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(400)
            r = await page.evaluate(FIND01)
            interesting = [l for l in r["leaves"] if l["y"] not in (528,)]
            if interesting or r["h1m"]:
                steps.append({"scrollY": y, "extra01": interesting, "h1m": r["h1m"],
                              "n01": len(r["leaves"])})
            y += int(844 * 0.8)
        await ctx.close()
        await browser.close()
    with open(f"{OUT}/probeC.json", "w") as f:
        json.dump(steps, f, indent=1)
    print(json.dumps(steps, indent=1)[:5000])

asyncio.run(main())
