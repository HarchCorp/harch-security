#!/usr/bin/env python3
"""A3r probe 5: resolve tablet 'Read the letter' vs breadcrumb Home/Guides overlap;
resolve toc row vs tldr NIST link DOM/paint order on /guides/ai-penetration-testing."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"

TOP_JS = r"""
(() => {
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    const r = el.getBoundingClientRect();
    if (r.y < 60 || r.y > 190) continue;
    if (r.width < 20 || r.height < 8) continue;
    const cs = getComputedStyle(el);
    out.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,80),
      text: (el.textContent||'').trim().slice(0,26),
      x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
      pos: cs.position, z: cs.zIndex, opacity: cs.opacity});
  }
  out.sort((a,b)=>a.y-b.y);
  return out;
})()
"""

REL_JS = r"""
(() => {
  const out = {};
  const tocLinks = document.querySelectorAll('.toc-link');
  out.tocLinks = [];
  let last = null;
  for (const t of tocLinks) {
    const r = t.getBoundingClientRect();
    const label = t.querySelector('.toc-label');
    const lr = label ? label.getBoundingClientRect() : null;
    out.tocLinks.push({text: (t.textContent||'').trim().slice(0,40),
      x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
      labelY: lr ? Math.round(lr.y) : null, labelH: lr ? Math.round(lr.height) : null,
      cs: getComputedStyle(t).padding});
    last = t;
  }
  // toc container
  const toc = document.querySelector('[class*="toc"]');
  if (toc) { const r = toc.getBoundingClientRect();
    out.tocContainer = {cls: (toc.className||'').toString().slice(0,80), y: Math.round(r.y), h: Math.round(r.height), w: Math.round(r.width)}; }
  // tldr section
  const tldr = document.querySelector('.tldr');
  if (tldr) { const r = tldr.getBoundingClientRect();
    out.tldr = {cls: (tldr.className||'').toString().slice(0,80), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}; }
  // DOM order check
  const all = document.querySelectorAll('main *');
  const seq = [];
  let seenToc = -1, seenTldr = -1;
  for (let i = 0; i < all.length; i++) {
    if (seenToc < 0 && all[i].classList && all[i].classList.contains('toc-link')) seenToc = i;
    if (seenTldr < 0 && all[i].classList && all[i].classList.contains('tldr')) seenTldr = i;
  }
  out.domOrder = {tocLinkIndex: seenToc, tldrIndex: seenTldr, tldrAfterToc: seenTldr > seenToc};
  // elementFromPoint at the overlap center (NIST link top half)
  const pt = document.elementFromPoint(500, 830);
  out.elementAt_500_830 = pt ? pt.tagName + '.' + (pt.className||'').toString().slice(0,50) + ' :: ' + (pt.textContent||'').trim().slice(0,30) : null;
  const pt2 = document.elementFromPoint(500, 836);
  out.elementAt_500_836 = pt2 ? pt2.tagName + '.' + (pt2.className||'').toString().slice(0,50) : null;
  return out;
})()
"""

async def main():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 768, "height": 1024})
        page = await ctx.new_page()
        await page.goto(BASE + "/guides/ai-penetration-testing", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(1200)
        results["top@ai-pentest@tablet"] = await page.evaluate(TOP_JS)
        results["rel@ai-pentest@tablet"] = await page.evaluate(REL_JS)
        await ctx.close()
        await browser.close()
    with open("/home/z/my-project/harch-security/qa/chantier141/evidence/A3r/topband-toc.json", "w") as f:
        json.dump(results, f, indent=1, ensure_ascii=False)
    print(json.dumps(results, indent=1, ensure_ascii=False)[:8000])
asyncio.run(main())
