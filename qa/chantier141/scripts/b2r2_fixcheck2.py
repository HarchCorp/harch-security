#!/usr/bin/env python3
"""B2r follow-up: (a) identify the 8.5px texts on /solutions/enterprise,
(b) operating-loop accordion rows on / (X023 desktop), (c) check remaining
micro-label font sizes across hero sections of /solutions/enterprise."""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"

SMALL_JS = r"""(() => {
  const rows = [];
  for (const el of document.querySelectorAll('main *')) {
    if (el.children.length === 0 && (el.textContent || '').trim().length > 0) {
      const fs = parseFloat(getComputedStyle(el).fontSize);
      if (fs <= 8.6) {
        const r = el.getBoundingClientRect();
        rows.push({fs, t: (el.textContent || '').trim().slice(0, 40),
          cls: (el.className || '').toString().slice(0, 60),
          x: Math.round(r.x), y: Math.round(r.y + window.scrollY),
          section: (sec => sec ? (sec.querySelector('h2,h3') ? sec.querySelector('h2,h3').textContent.trim().slice(0,40) : 'no-h') : 'no-sec')(el.closest('section'))});
      }
    }
  }
  return rows.slice(0, 30);
})()"""

LOOP_JS = r"""(() => {
  const btns = Array.from(document.querySelectorAll('main button[aria-expanded]'))
    .filter(b => /^0\d/.test((b.textContent || '').trim()));
  return btns.map(b => {
    const cs = getComputedStyle(b);
    const r = b.getBoundingClientRect();
    return {text: (b.textContent || '').trim().slice(0, 40), expanded: b.getAttribute('aria-expanded'),
            paddingLeft: cs.paddingLeft, x: Math.round(r.x), w: Math.round(r.width)};
  });
})()"""


async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        out = {}
        await page.goto(BASE + "/solutions/enterprise", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2000)
        out["ent_small"] = await page.evaluate(SMALL_JS)
        # click the first accordion row to inspect expanded body indent
        await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2000)
        out["loop_rows_closed"] = await page.evaluate(LOOP_JS)
        # expand first operating-loop row
        first = page.locator("main button[aria-expanded] >> nth=0")
        try:
            await first.scroll_into_view_if_needed(timeout=3000)
            await first.click(timeout=4000)
            await page.wait_for_timeout(600)
            out["loop_rows_open"] = await page.evaluate(LOOP_JS)
            body = await page.evaluate(r"""(() => {
              const btn = document.querySelector('main button[aria-expanded][aria-expanded=true]');
              if (!btn) return null;
              const panel = btn.closest('[class*=grid],div').parentElement.querySelector('div[role=region], div[class*=accordion], .body');
              const host = btn.parentElement;
              // find next sibling region
              let n = btn.closest('div');
              let region = null;
              while (n && !region) {
                region = n.querySelector(':scope > div[role=region], :scope > div[hidden], :scope > div[class*=body]');
                n = n.parentElement;
              }
              return region ? {pl: getComputedStyle(region).paddingLeft, ml: getComputedStyle(region).marginLeft,
                               x: Math.round(region.getBoundingClientRect().x)} : null;
            })()""")
            out["loop_body"] = body
        except Exception as e:
            out["loop_open_error"] = str(e)[:120]
        await ctx.close(); await browser.close()
    with open(f"{OUT}/fixcheck2.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:5000])

asyncio.run(main())
