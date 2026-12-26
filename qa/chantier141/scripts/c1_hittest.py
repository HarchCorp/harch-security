#!/usr/bin/env python3
"""C1 hit-test probe: prove closed-accordion content is not painted/tappable."""
import json, asyncio
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
VP = {"width": 390, "height": 844, "is_mobile": True, "has_touch": True,
      "user_agent": ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                     "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")}

CASES = [
    # (route, scrollY, test-points [(x, viewportY)], note)
    ("/guides/ai-penetration-testing", 16010, [(100, 124), (150, 160), (200, 240)],
     "closed <details> FAQ answer P at abs y=16044 h=183: hit-test inside its box"),
    ("/", 6060, [(100, 67), (150, 107), (200, 147)],
     "closed .acc-panel caption P at abs y=6067 h=118: hit-test inside its box"),
]

JS = r"""
(pts) => {
  const out = [];
  for (const [x, y] of pts) {
    const el = document.elementFromPoint(x, y);
    if (!el) { out.push({x, y, hit: null}); continue; }
    const r = el.getBoundingClientRect();
    out.push({x, y, hit: el.tagName, text: (el.textContent||'').trim().slice(0,60),
      cls: (el.className||'').toString().slice(0,60),
      rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
      painted: !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length)});
  }
  // accordion / details states
  const states = [];
  document.querySelectorAll('details').forEach((d, i) => {
    if (i < 6) states.push({open: d.open});
  });
  const panels = [];
  document.querySelectorAll('.acc-panel').forEach((p, i) => {
    const cs = getComputedStyle(p);
    const inner = p.firstElementChild;
    const ics = inner ? getComputedStyle(inner) : null;
    panels.push({open: p.getAttribute('data-open'), rows: cs.gridTemplateRows,
      innerOverflow: ics ? ics.overflow : null, h: Math.round(p.getBoundingClientRect().height)});
  });
  return {hits: out, detailsStates: states, accPanels: panels.slice(0, 6)};
}
"""

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport=VP, device_scale_factor=2)
        page = await ctx.new_page()
        for route, y, pts, note in CASES:
            await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(2000)
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(600)
            data = await page.evaluate(JS, pts)
            print(f"== {route} @{y} — {note}")
            print(json.dumps(data, indent=1)[:2500])
        await ctx.close(); await browser.close()

asyncio.run(main())
