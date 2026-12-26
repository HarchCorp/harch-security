#!/usr/bin/env python3
"""B3r — diagnostic: what happens to above-viewport reveals after a fast jump?
Fast-jump to bottom, then sample every reveal's opacity over 6s, plus the
document.getAnimations() playStates. Then scroll back up slowly and re-sample:
does content appear for a real user who scrolls back?
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"

MEASURE_JS = r"""
(() => {
  const els = document.querySelectorAll('[data-reveal]');
  const out = [];
  for (const el of els) {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    out.push({isIn: el.classList.contains('is-in'), op: parseFloat(cs.opacity),
              top: Math.round(r.top + window.scrollY),
              t: (el.textContent || '').trim().slice(0, 30)});
  }
  return out;
})()
"""

ANIMS_JS = r"""
(() => {
  const an = document.getAnimations();
  return {n: an.length, states: an.slice(0, 40).map(a => ({
      name: (a.animationName || a.transitionProperty || '?').toString().slice(0,24),
      state: a.playState, ct: Math.round((a.currentTime||0))}))};
})()
"""

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        doc_h = await page.evaluate("document.documentElement.scrollHeight")
        print(f"docH={doc_h}")
        await page.evaluate(f"window.scrollTo(0, {doc_h})")
        for t in (250, 500, 1000, 2000, 3000, 5000):
            await page.wait_for_timeout(t if t == 250 else t - {250:0, 500:250, 1000:500, 2000:1000, 3000:2000, 5000:3000}[t])
            m = await page.evaluate(MEASURE_JS)
            anims = await page.evaluate(ANIMS_JS)
            ops = [x["op"] for x in m]
            print(f"t+{t:>5}ms  is-in:{sum(1 for x in m if x['isIn'])}/{len(m)}  "
                  f"op<0.99:{sum(1 for o in ops if o < 0.99)}  "
                  f"op0:{sum(1 for o in ops if o == 0)}  anims n={anims['n']}")
        # scroll back up to the hero in 300px steps and check whether content shows
        await page.evaluate("window.scrollTo(0, 0)")
        for y in (0, 300, 600, 900, 1200):
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(400)
            m = await page.evaluate(MEASURE_JS)
            band = [x for x in m if y - 100 <= x["top"] <= y + 900]
            print(f"scrollback y={y:5}  band_reveals={len(band)}  "
                  f"op<0.99 in band: {[(x['t'][:22], x['op']) for x in band if x['op'] < 0.99][:4]}")
        await ctx.close(); await browser.close()

asyncio.run(main())
