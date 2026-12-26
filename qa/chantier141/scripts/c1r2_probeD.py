#!/usr/bin/env python3
"""C1r probe D — /how-it-works sticky step rail: does it visually collide with content while scrolling?
Measure rail container computed styles + screenshots at several scroll positions."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C1r"

RAIL_JS = r"""
() => {
  const chip = Array.from(document.querySelectorAll('*')).find(e =>
     (e.textContent||'').trim() === '01' && e.children.length===0 && (e.className||'').toString().includes('font-mono'));
  if (!chip) return null;
  // walk up to the sticky ancestor
  let rail = chip, sticky = null, a = chip;
  for (let k = 0; k < 10 && a; k++, a = a.parentElement) {
    const cs = getComputedStyle(a);
    if (cs.position === 'sticky' || cs.position === 'fixed') { sticky = a; break; }
    rail = a;
  }
  const dump = (el) => {
    const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return {tag: el.tagName, cls: (el.className||'').toString().slice(0,80),
      pos: cs.position, top: cs.top, z: cs.zIndex, bg: cs.backgroundColor,
      backdrop: cs.backdropFilter !== 'none' ? cs.backdropFilter : 'none',
      border: cs.borderTopWidth + ' ' + cs.borderTopColor,
      x: Math.round(r.left), yv: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height)};
  };
  return {chip: dump(chip), sticky: sticky ? dump(sticky) : null,
    stickyParent: sticky && sticky.parentElement ? dump(sticky.parentElement) : null,
    scrollY: window.scrollY};
}
"""

async def main():
    res = {"shots": []}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(
            viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True,
            user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                        "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"))
        page = await ctx.new_page()
        await page.goto(BASE + "/how-it-works", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        for sy in (0, 300, 675, 900, 1350, 2000):
            await page.evaluate(f"window.scrollTo(0, {sy})")
            await page.wait_for_timeout(700)
            rail = await page.evaluate(RAIL_JS)
            await page.screenshot(path=f"{OUT}/hiw.sticky-rail.s{sy}.png")
            res["shots"].append({"scrollY": sy, "rail": rail})
        await ctx.close()
        await browser.close()
    with open(f"{OUT}/probeD.json", "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1)[:4000])

asyncio.run(main())
