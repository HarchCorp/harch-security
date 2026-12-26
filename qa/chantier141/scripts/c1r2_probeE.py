#!/usr/bin/env python3
"""C1r probe E — route '/' y≈6060-6410: what are the overlapping text pairs (reveal ghosts or real)?"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C1r"

JS = r"""
() => {
  const pats = [/Runs are triggered/, /The same offensive rules/, /Cloud findings are joined/,
                /A finding is never closed/, /^aws$/, /^azure$/, /^cli$/, /^editor$/, /^mcp$/, /^tracker$/,
                /reproduced with proof/, /merge held until fixed/, /internet → data/];
  const out = [];
  const leaves = [];
  for (const el of document.querySelectorAll('*')) {
    if (el.children.length === 0) {
      const t = (el.textContent || '').trim();
      if (t.length > 1 && pats.some(rx => rx.test(t))) leaves.push(el);
    }
  }
  for (const e of leaves) {
    const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    out.push({t: (e.textContent||'').trim().slice(0,34), x: Math.round(r.left),
      y: Math.round(r.top + window.scrollY), w: Math.round(r.width), h: Math.round(r.height),
      op: cs.opacity, pos: cs.position, color: cs.color.slice(0,60),
      cls: (e.className||'').toString().slice(0,64)});
  }
  return out;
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
        await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        data = await page.evaluate(JS)
        await page.evaluate("window.scrollTo(0, 5900)")
        await page.wait_for_timeout(900)
        await page.screenshot(path=f"{OUT}/crop.home.y5900.png")
        data2 = await page.evaluate(JS)
        await ctx.close(); await browser.close()
    with open(f"{OUT}/probeE.json", "w") as f:
        json.dump({"load": data, "scrolled": data2}, f, indent=1)
    for label, d in (("load", data), ("scrolled", data2)):
        print(f"--- {label} ---")
        for e in d:
            print(f"  {e['t'][:34]!r:38} x={e['x']:4} y={e['y']:5} {e['w']:4}x{e['h']:<3} op={e['op']:<5} pos={e['pos']:<9} cls={e['cls'][:44]}")

asyncio.run(main())
