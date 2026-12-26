#!/usr/bin/env python3
"""C1r probe F2 — diff rows geometry (fixed) + crops of hiw diff mock and guides FAQ."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C1r"

ROWS_JS = r"""
() => {
  const hits = [];
  for (const e of document.querySelectorAll('div, p')) {
    const cls = (e.className || '').toString();
    if (cls.includes('px-4') && /getInvoicePdf|findUnique|where: \{ id/.test(e.textContent || '')) {
      hits.push(e);
    }
  }
  return hits.slice(0, 10).map(row => {
    const rr = row.getBoundingClientRect();
    const kids = [];
    for (const el of row.querySelectorAll(':scope > *')) {
      const r = el.getBoundingClientRect();
      kids.push({t: ((el.textContent||'').trim().slice(0,24)) || el.tagName.toLowerCase(),
        x: Math.round(r.left), x2: Math.round(r.right), w: Math.round(r.width),
        yv: Math.round(r.top), h: Math.round(r.height),
        disp: getComputedStyle(el).display});
    }
    return {rowCls: (row.className||'').toString().slice(0,56), yv: Math.round(rr.top),
      y: Math.round(rr.top + window.scrollY), h: Math.round(rr.height), kids};
  });
}
"""

async def new(browser):
    ctx = await browser.new_context(
        viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True,
        user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"))
    return ctx, await ctx.new_page()

async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # diff rows on /how-it-works
        ctx, page = await new(browser)
        await page.goto(BASE + "/how-it-works", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        await page.evaluate("window.scrollTo(0, 4650)")
        await page.wait_for_timeout(800)
        res["rows"] = await page.evaluate(ROWS_JS)
        h = await page.evaluate_handle("""() => {
          const t = Array.from(document.querySelectorAll('div')).find(e => /getInvoicePdf/.test(e.textContent||'') && e.textContent.length < 2000);
          let n = t;
          while (n && n.getBoundingClientRect().height < 320) n = n.parentElement;
          return n;
        }""")
        el = h.as_element()
        if el:
            await el.screenshot(path=f"{OUT}/crop.hiw.diff-mock.png")
        await ctx.close()

        # FAQ crop
        ctx, page = await new(browser)
        await page.goto(BASE + "/guides/ai-penetration-testing", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        await page.evaluate("window.scrollTo(0, 15850)")
        await page.wait_for_timeout(800)
        h = await page.evaluate_handle("""() => {
          const hdr = Array.from(document.querySelectorAll('h2')).find(h2 => /Questions, answered/.test(h2.textContent||''));
          return hdr ? hdr.closest('section') || hdr.parentElement : null;
        }""")
        el = h.as_element()
        if el:
            await el.screenshot(path=f"{OUT}/crop.faq.ai-pentest.png")
        await ctx.close()
        await browser.close()

    with open(f"{OUT}/probeF2.json", "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1)[:5000])

asyncio.run(main())
