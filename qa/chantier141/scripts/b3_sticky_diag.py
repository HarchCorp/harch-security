#!/usr/bin/env python3
"""B3 — diagnose the two never-pinning sticky elements (/report TOC rail, / runs column).
Collect: ancestor chain computed overflow / height, sticky el rect at two scroll positions.
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/B3"

DIAG_JS = r"""
(clsFrag) => {
  const cand = Array.from(document.querySelectorAll('div, aside')).filter(e => (e.getAttribute('class')||'').includes(clsFrag));
  const el = cand[0];
  if (!el) return {found: false, n: cand.length};
  const chain = [];
  let a = el.parentElement;
  while (a && a !== document.body) {
    const cs = getComputedStyle(a);
    chain.push({tag: a.tagName.toLowerCase(), cls: (a.getAttribute('class')||'').slice(0,60),
                overflow: cs.overflow, position: cs.position, display: cs.display,
                alignItems: cs.alignItems, h: Math.round(a.getBoundingClientRect().height)});
    a = a.parentElement;
  }
  const r = el.getBoundingClientRect();
  const pr = el.parentElement.getBoundingClientRect();
  return {found: true, elRect: {top: Math.round(r.top), h: Math.round(r.height)},
          parentRect: {top: Math.round(pr.top), h: Math.round(pr.height)},
          elCss: getComputedStyle(el).top, chain};
}
"""

async def main():
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        # /report TOC rail
        await page.goto(BASE + "/report", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2000)
        TOC = "top-[88px]"
        RUNS = "lg:sticky"
        d1 = await page.evaluate(DIAG_JS, TOC)
        at0 = await page.evaluate("(f) => { const e = Array.from(document.querySelectorAll('div, aside')).filter(x => (x.getAttribute('class')||'').includes(f))[0]; return {top: Math.round(e.getBoundingClientRect().top)}; }", TOC)
        await page.evaluate("window.scrollTo(0, 3000)")
        await page.wait_for_timeout(400)
        at3000 = await page.evaluate("(f) => { const e = Array.from(document.querySelectorAll('div, aside')).filter(x => (x.getAttribute('class')||'').includes(f))[0]; return {top: Math.round(e.getBoundingClientRect().top)}; }", TOC)
        out["report-toc"] = {"diag": d1, "rectAt0": at0, "rectAtScroll3000": at3000}
        # / runs sticky column
        await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2000)
        d2 = await page.evaluate(DIAG_JS, RUNS)
        r0 = await page.evaluate("(f) => { const e = Array.from(document.querySelectorAll('div, aside')).filter(x => (x.getAttribute('class')||'').includes(f))[0]; return {top: Math.round(e.getBoundingClientRect().top)}; }", RUNS)
        await page.evaluate("window.scrollTo(0, 6000)")
        await page.wait_for_timeout(400)
        r6000 = await page.evaluate("(f) => { const e = Array.from(document.querySelectorAll('div, aside')).filter(x => (x.getAttribute('class')||'').includes(f))[0]; return {top: Math.round(e.getBoundingClientRect().top)}; }", RUNS)
        out["home-runs-col"] = {"diag": d2, "rectAt0": r0, "rectAtScroll6000": r6000}
        await ctx.close()
        await browser.close()
    print(json.dumps(out, indent=1)[:4000])
    with open(f"{EV}/sticky-diag.json", "w") as f:
        json.dump(out, f, indent=1)

asyncio.run(main())
