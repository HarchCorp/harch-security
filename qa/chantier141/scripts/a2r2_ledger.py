#!/usr/bin/env python3
"""A2r — X012 re-verify: home engagement-ledger F-001 winner row right inset.

Round-1 D008 claimed 'CAME BACK D46' sits flush to the panel edge without the
right padding other rows keep. Measure every ledger row's state label right
edge vs the panel's border right edge.
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/A2r"

JS = r"""
(() => {
  const hdr = Array.from(document.querySelectorAll('main p')).find(
    p => (p.textContent||'').trim() === 'The engagement ledger');
  if (!hdr) return {found: false};
  // the ledger panel — nearest bordered ancestor
  let pn = hdr.parentElement;
  while (pn && getComputedStyle(pn).borderTopWidth === '0px') pn = pn.parentElement;
  if (!pn) return {found: false};
  const pr = pn.getBoundingClientRect();
  const rows = [];
  for (const el of pn.querySelectorAll('p')) {
    const t = (el.textContent||'').trim();
    if (/^(came back|fixed)\s*·/.test(t) && t.length < 24) {
      const r = el.getBoundingClientRect();
      rows.push({t, right: Math.round(r.right), x: Math.round(r.x), w: Math.round(r.width),
                 fs: getComputedStyle(el).fontSize,
                 rowRight: Math.round(el.closest('div').getBoundingClientRect().right),
                 rowCls: (el.closest('div').className||'').toString().slice(0,50)});
    }
  }
  return {found: true, panelRight: Math.round(pr.right), panelLeft: Math.round(pr.x),
          panelW: Math.round(pr.width), rows};
})()
"""


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp, (w, h) in {"desktop": (1440, 900), "wide": (1920, 1280)}.items():
            ctx = await browser.new_context(viewport={"width": w, "height": h})
            page = await ctx.new_page()
            await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2500)
            out = await page.evaluate(JS)
            print(f"--- {vp}: {json.dumps(out, indent=1)}")
            await ctx.close()
        await browser.close()


asyncio.run(main())
