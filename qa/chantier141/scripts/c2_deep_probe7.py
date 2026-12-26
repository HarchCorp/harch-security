#!/usr/bin/env python3
"""C2 DOM probe 7 — /writing/ssrf two overlapping <p> at y=1525:
'will users abuse this' [612,1525,152x19] vs 'what does the fetching box sit n...' [416,1525,662x49].
Capture computed styles + screenshot of region."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

JS = """
() => {
  const grab = (txt) => Array.from(document.querySelectorAll('body p')).filter(el =>
    (el.textContent||'').trim().startsWith(txt)).map(el => {
    const b = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return {x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
      pos: cs.position, display: cs.display, margin: cs.margin, padding: cs.padding,
      float: cs.cssFloat, transform: cs.transform, opacity: cs.opacity,
      text: el.textContent.trim().slice(0, 60)};
  });
  return {a: grab('will users abuse this'), b: grab('what does the fetching box sit')};
}
"""

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        page = await ctx.new_page()
        await page.goto(BASE + "/writing/ssrf-the-door-to-your-cloud", wait_until="networkidle", timeout=60000)
        await page.wait_for_timeout(2500)
        res = await page.evaluate(JS)
        print(json.dumps(res, indent=1))
        # scroll to the region and screenshot
        await page.evaluate("window.scrollTo(0, 1435)")
        await page.wait_for_timeout(1500)
        await page.screenshot(path=f"{OUT}/ssrf-questions.vp.png",
                              clip={"x": 380, "y": 90, "width": 760, "height": 300})
        print("shot saved")
        await ctx.close(); await browser.close()

asyncio.run(main())