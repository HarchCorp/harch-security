#!/usr/bin/env python3
"""B2r exploratory — current DOM structure of product hero windows post-fix (X014),
plus nav dropdown markup sanity. Writes evidence/B2r/explore.json."""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"
VP = "desktop"

PROBES = {
    "/platform/black-box": r"""(() => {
      // find the hero mock window: the element that round1 had as h-[420px] overflow-hidden
      const cands = [];
      for (const el of document.querySelectorAll('main [class*=overflow-hidden]')) {
        const cls = (el.className || '').toString();
        if (/h-\[\d{3,4}px\]/.test(cls) || /console\.harchsecurity/.test(el.textContent || '')) {
          const r = el.getBoundingClientRect();
          cands.push({cls: cls.slice(0, 120), tag: el.tagName.toLowerCase(),
                       w: Math.round(r.width), h: Math.round(r.height),
                       scrollH: el.scrollHeight, clientH: el.clientHeight,
                       clippedChildren: countClip(el)});
        }
      }
      function countClip(root) {
        let n = 0, worst = 0, worstText = null;
        const walk = (el) => {
          for (const c of el.children) {
            const cs = getComputedStyle(c);
            if (cs.display === 'none' || cs.visibility === 'hidden') continue;
            const r = c.getBoundingClientRect();
            if (r.height > 4 && (r.bottom > root.getBoundingClientRect().bottom + 2 || r.top < root.getBoundingClientRect().top - 2)) {
              n++; const by = Math.round(Math.max(r.bottom - root.getBoundingClientRect().bottom, root.getBoundingClientRect().top - r.top));
              if (by > worst) { worst = by; worstText = (c.textContent || '').trim().slice(0, 40); }
            }
            walk(c);
          }
        };
        walk(root);
        return {n, worst, worstText};
      }
      return cands.slice(0, 8);
    })()""",
}

async def main():
    from playwright.async_api import async_playwright
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": VIEWPORTS[VP][0], "height": VIEWPORTS[VP][1]})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/black-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        res = await page.evaluate(PROBES["/platform/black-box"])
        print(json.dumps(res, indent=1))
        with open(f"{OUT}/explore.json", "w") as f:
            json.dump(res, f, indent=1)
        await ctx.close(); await browser.close()

asyncio.run(main())
