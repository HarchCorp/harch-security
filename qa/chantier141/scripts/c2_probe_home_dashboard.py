#!/usr/bin/env python3
"""C2 probe A — homepage dashboard mockup: verify 'Overview' vs 'Open findings',
'Kill chain' vs '↓ 37 · 30 days', 'Surface' vs 'Ranked by reach' overlaps.
Desktop 1440x900. Captures screenshot + exact rects + computed styles."""
import asyncio, json, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

TARGETS = [
    ("Overview", "Open findings"),
    ("Kill chain", "\u2193 37 \u00b7 30 days"),
    ("Surface", "Ranked by reach, not by count"),
]

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
        await page.wait_for_timeout(3000)

        results = []
        for a_txt, b_txt in TARGETS:
            r = await page.evaluate("""
async ([aTxt, bTxt]) => {
  const find = (txt) => {
    const els = Array.from(document.querySelectorAll('body *')).filter(el =>
      el.children.length === 0 && (el.textContent || '').trim() === txt);
    return els.map(el => {
      const bcr = el.getBoundingClientRect();
      const cs = getComputedStyle(el);
      return {text: txt, found: true,
        rect: {x: Math.round(bcr.x), y: Math.round(bcr.y), w: Math.round(bcr.width), h: Math.round(bcr.height),
               top: Math.round(bcr.top + window.scrollY), docY: Math.round(bcr.top + window.scrollY)},
        fontSize: cs.fontSize, lineHeight: cs.lineHeight, margin: cs.margin, padding: cs.padding,
        opacity: cs.opacity, color: cs.color, display: cs.display,
        cls: (el.className || '').toString().slice(0, 80),
        parentCls: el.parentElement ? (el.parentElement.className || '').toString().slice(0, 80) : null};
    });
  };
  return {a: find(aTxt), b: find(bTxt)};
}
""", [a_txt, b_txt])
            results.append({"pair": [a_txt, b_txt], "detail": r})

        # scroll to the dashboard mockup region (y≈671 doc) and screenshot it
        await page.evaluate("window.scrollTo(0, 550)")
        await page.wait_for_timeout(800)
        await page.screenshot(path=f"{OUT}/home.dashboard.region.png")
        # element-level: screenshot the section containing the mockup
        sec = await page.evaluate_handle("""
() => { const secs = document.querySelectorAll('main section');
  for (const s of secs) { const r = s.getBoundingClientRect();
    if (r.top + window.scrollY < 680 && r.top + window.scrollY + r.height > 760) return s; }
  return null; }
""")
        try:
            if sec:
                await sec.as_element().screenshot(path=f"{OUT}/home.dashboard.section.png")
        except Exception as e:
            print("section shot failed:", e)

        with open(f"{OUT}/home.dashboard.probe.json", "w") as f:
            json.dump(results, f, indent=1)
        print(json.dumps(results, indent=1))
        await ctx.close(); await browser.close()

asyncio.run(main())