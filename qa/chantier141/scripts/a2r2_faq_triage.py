#!/usr/bin/env python3
"""A2r — FAQ answer 'overlap' triage: are overlapping answer paragraphs visible?

Full-page geometry flagged adjacent FAQ answer paragraphs overlapping by
29–53px on /solutions/*, /security, /about. Accordion-collapsed panels keep
children laid out (clipped), which ghosts as overlaps. This probe checks
whether the flagged pairs are inside collapsed (0-height / clipped) panels
(ghost) or actually visible-and-overlapping (real defect).
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"

PAIRS = [
    ("/solutions/startups", "Maybe", "The pilot cohort opens"),
    ("/solutions/enterprise", "We can walk procurement", "Not yet"),
    ("/solutions/security-teams", "No — and anyone who tells", "Findings are being designed"),
    ("/solutions/engineering-teams", "That is the plan, stated plainly", "TypeScript and JavaScript"),
    ("/security", "Harch's agents run from our own infrastr", "Your data is scoped"),
]

JS = r"""
(() => {
  const probes = [];
  const findP = (frag) => Array.from(document.querySelectorAll('main p')).find(
    p => (p.textContent||'').trim().startsWith(frag));
  window.__frags && window.__frags.forEach(([f1, f2]) => {
    const a = findP(f1), b = findP(f2);
    if (!a || !b) { probes.push({f1, missing: !a ? 'a' : 'b'}); return; }
    const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
    // walk up: find a clipped/zero ancestor
    const clippedAnc = (el) => {
      let p = el.parentElement, chain = [];
      for (let i = 0; i < 6 && p; i++, p = p.parentElement) {
        const cs = getComputedStyle(p);
        const r = p.getBoundingClientRect();
        chain.push({cls: (p.className||'').toString().slice(0,44), h: Math.round(r.height),
                    ov: cs.overflow, maxH: cs.maxHeight, display: cs.display});
        if (cs.overflow !== 'visible' && r.height < 40) return {clippedBy: chain[chain.length-1].cls, chain};
      }
      return {clippedBy: null, chain};
    };
    probes.push({f1: f1.slice(0,30), f2: f2.slice(0,30),
      a: {y: Math.round(ra.y), h: Math.round(ra.height), w: Math.round(ra.width)},
      b: {y: Math.round(rb.y), h: Math.round(rb.height), w: Math.round(rb.width)},
      ov: Math.round(Math.min(ra.bottom, rb.bottom) - Math.max(ra.y, rb.y)),
      aClipped: clippedAnc(a), bClipped: clippedAnc(b)});
  });
  return probes;
})()
"""


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        for route, f1, f2 in PAIRS:
            await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2000)
            await page.evaluate("([a,b]) => window.__frags = [[a,b]]", [f1, f2])
            out = await page.evaluate(JS)
            for o in out:
                print(route, json.dumps(o)[:700])
        await ctx.close(); await browser.close()


asyncio.run(main())
