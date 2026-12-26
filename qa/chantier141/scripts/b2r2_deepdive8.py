#!/usr/bin/env python3
"""B2r deep-dive #8 — 'Walk one run' step mechanics on /platform/black-box:
 diff the walk section's outerHTML before/after clicking step 02; find hidden
 panels, mock console swap, animation delays."""
import asyncio, json, os, sys, difflib

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"

WALK_HTML_JS = r"""(() => {
  const sec = Array.from(document.querySelectorAll('main section')).find(s => /walk one run/i.test(s.innerText || ''));
  return sec ? sec.outerHTML : null;
})()"""

MOCK_TXT_JS = r"""(() => {
  const sec = Array.from(document.querySelectorAll('main section')).find(s => /walk one run/i.test(s.innerText || ''));
  if (!sec) return null;
  // the mock console: the sub-block containing 'harch ' or 'HARCH ' command text
  const blocks = Array.from(sec.querySelectorAll('div')).filter(d => /harch |HARCH /.test(d.innerText || '') && d.querySelectorAll('div').length > 3);
  return blocks.map(b => b.innerText.slice(0, 120));
})()"""


async def main():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/black-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        html0 = await page.evaluate(WALK_HTML_JS)
        mock0 = await page.evaluate(MOCK_TXT_JS)
        btns = await page.evaluate(r"""() => Array.from(document.querySelectorAll('main button'))
            .map((b, idx) => ({idx, t: (b.textContent||'').trim().slice(0, 24)}))
            .filter(x => /^0\d/.test(x.t))""")
        el = page.locator(f"main button >> nth={btns[1]['idx']}")
        await el.scroll_into_view_if_needed(timeout=3000)
        await page.wait_for_timeout(1200)
        await page.screenshot(path=f"{OUT}/platform-black-box.walk-before.png")
        htmlA = await page.evaluate(WALK_HTML_JS)
        await el.click(timeout=4000)
        await page.wait_for_timeout(2500)  # generous for animations
        html1 = await page.evaluate(WALK_HTML_JS)
        mock1 = await page.evaluate(MOCK_TXT_JS)
        await page.screenshot(path=f"{OUT}/platform-black-box.walk-after.png")
        out["mock0"] = mock0
        out["mock1"] = mock1
        out["html_changed"] = html0 != html1 or htmlA != html1
        if htmlA and html1:
            diff = [l for l in difflib.unified_diff(htmlA.split("><"), html1.split("><"), n=0) if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))]
            out["html_diff_n"] = len(diff)
            out["html_diff_sample"] = diff[:24]
        await ctx.close()
        await browser.close()
    with open(f"{OUT}/deepdive8.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:4000])

asyncio.run(main())
