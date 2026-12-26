#!/usr/bin/env python3
"""A2r — /contact wide (1920) interactive-overlap probe.

Round-2 capture geometry flagged two links overlapping by 262x15px at
[1124,1153]: 'what actually exists today' vs 'how to evaluate any vendor...'.
Locate both elements, their boxes, computed styles, and what they are.
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/A2r"

JS = r"""
(() => {
  const hits = [];
  for (const el of document.querySelectorAll('a, button, [role=button]')) {
    const t = (el.textContent || '').trim();
    if (!t) continue;
    if (t.includes('what actually exists today') || t.includes('how to evaluate any vendor')) {
      const r = el.getBoundingClientRect();
      const cs = getComputedStyle(el);
      hits.push({text: t.slice(0, 90), tag: el.tagName, href: el.getAttribute('href'),
        rect: {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)},
        display: cs.display, opacity: cs.opacity, position: cs.position, zIndex: cs.zIndex,
        fontSize: cs.fontSize, color: cs.color,
        parentCls: (el.parentElement ? (el.parentElement.className||'').toString().slice(0,80) : ''),
        section: (el.closest('section') ? (el.closest('section').className||'').toString().slice(0,60) : '')});
    }
  }
  // also dump every link in the same area (y 1100-1200, x>1000)
  const near = [];
  for (const el of document.querySelectorAll('a, button')) {
    const r = el.getBoundingClientRect();
    if (r.y > 1080 && r.y < 1250 && r.x > 950 && r.width > 20) {
      near.push({t: (el.textContent||'').trim().slice(0,60), href: el.getAttribute('href'),
                 x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
                 fs: getComputedStyle(el).fontSize});
    }
  }
  return {hits, near};
})()
"""


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1920, "height": 1280})
        page = await ctx.new_page()
        await page.goto(BASE + "/contact", wait_until="networkidle", timeout=60000)
        await page.wait_for_timeout(2500)
        out = await page.evaluate(JS)
        print(json.dumps(out, indent=1))
        await page.screenshot(path=f"{EV}/contact.wide.footerlinks.png", full_page=True)
        await ctx.close(); await browser.close()


asyncio.run(main())
