#!/usr/bin/env python3
"""C1r probe F — diff-mock line numbers visual/geometry check + text-over-decor sampling + FAQ crop."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C1r"

DIFF_JS = r"""
() => {
  // rows of the replay-console diff mock containing the flagged code
  const rows = Array.from(document.querySelectorAll('div')).filter(e =>
    /getInvoicePdf|db\.invoice\.findUnique/.test(e.textContent||'') &&
    e.children.length >= 2 && (e.textContent||'').length < 200);
  return rows.slice(0, 8).map(row => {
    const rr = row.getBoundingClientRect();
    const kids = [];
    for (const el of row.querySelectorAll(':scope > *')) {
      const r = el.getBoundingClientRect();
      kids.push({t: (el.textContent||'').trim().slice(0,24) || el.tagName.toLowerCase(),
        x: Math.round(r.left), x2: Math.round(r.right), w: Math.round(r.width),
        y: Math.round(r.top + window.scrollY), h: Math.round(r.height)});
    }
    return {rowCls: (row.className||'').toString().slice(0,56), y: Math.round(rr.top + window.scrollY),
      h: Math.round(rr.height), kids};
  });
}
"""

DECOR_JS = r"""
() => {
  // sample text-over-decor pairs: find absolute-positioned svg/img near flagged texts
  const samples = [];
  const decors = Array.from(document.querySelectorAll('svg, img, canvas')).filter(e => {
    const cs = getComputedStyle(e);
    return (cs.position === 'absolute' || cs.position === 'fixed') && e.getBoundingClientRect().height > 30;
  });
  for (const d of decors.slice(0, 6)) {
    const r = d.getBoundingClientRect();
    const cs = getComputedStyle(d);
    samples.push({tag: d.tagName.toLowerCase(), x: Math.round(r.left), y: Math.round(r.top + window.scrollY),
      w: Math.round(r.width), h: Math.round(r.height), op: cs.opacity, zIndex: cs.zIndex,
      cls: (d.getAttribute('class')||'').toString().slice(0,50)});
  }
  return samples;
}
"""

async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # F1: /how-it-works diff mock rows + crop shot
        ctx, page = await new(browser)
        await page.goto(BASE + "/how-it-works", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        await page.evaluate("window.scrollTo(0, 4650)")
        await page.wait_for_timeout(800)
        res["F1_diff_rows"] = await page.evaluate(DIFF_JS)
        el = await page.evaluate_handle("""() => {
          const rows = Array.from(document.querySelectorAll('div')).filter(e => /getInvoicePdf/.test(e.textContent||'') && e.textContent.length < 3000);
          let n = rows[0];
          while (n && n.getBoundingClientRect().height < 300) n = n.parentElement;
          return n;
        }""")
        try:
            await el.screenshot(path=f"{OUT}/crop.hiw.diff-mock.png")
        except Exception as e:
            res["F1_shot_err"] = str(e)[:120]
        await ctx.close()

        # F2: /guides/ai-penetration-testing FAQ crop (closed accordion)
        ctx, page = await new(browser)
        await page.goto(BASE + "/guides/ai-penetration-testing", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        await page.evaluate("window.scrollTo(0, 15850)")
        await page.wait_for_timeout(800)
        el = await page.evaluate_handle("""() => {
          const hdr = Array.from(document.querySelectorAll('h2')).find(h => /Questions, answered/.test(h.textContent||''));
          return hdr ? hdr.closest('section') || hdr.parentElement : null;
        }""")
        try:
            await el.screenshot(path=f"{OUT}/crop.faq.ai-pentest.png")
        except Exception as e:
            res["F2_shot_err"] = str(e)[:120]
        res["F2_decor"] = await page.evaluate(DECOR_JS)
        await ctx.close()

        # F3: decor samples on / and /platform/white-box
        for route, key in [("/", "F3_home"), ("/platform/white-box", "F3_whitebox")]:
            ctx, page = await new(browser)
            await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(2500)
            await page.evaluate("window.scrollTo(0, 500)")
            await page.wait_for_timeout(700)
            res[key] = await page.evaluate(DECOR_JS)
            await ctx.close()

        await browser.close()

    with open(f"{OUT}/probeF.json", "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1)[:6000])

async def new(browser):
    ctx = await browser.new_context(
        viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True,
        user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"))
    return ctx, await ctx.new_page()

asyncio.run(main())
