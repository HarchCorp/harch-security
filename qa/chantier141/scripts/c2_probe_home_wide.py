#!/usr/bin/env python3
"""C2 probe A3 — same annotation card at wide 1920: does it still cover the
mockup sidebar rows (Overview/Kill chain/Surface), or sit in the gutter?"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1920, "height": 1280})
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
        await page.wait_for_timeout(3000)
        facts = await page.evaluate("""
() => {
  const card = document.querySelector('[class*="left-[-46px]"]');
  const cardR = card ? card.getBoundingClientRect() : null;
  const rows = Array.from(document.querySelectorAll('main *')).filter(el =>
    el.children.length === 0 && ['Overview','Kill chain','Surface','Findings'].includes((el.textContent||'').trim())
    && el.getBoundingClientRect().width > 3 && el.getBoundingClientRect().y < 300);
  const out = {vw: innerWidth, card: null, rows: []};
  if (cardR) out.card = {x: Math.round(cardR.x), y: Math.round(cardR.y + scrollY),
    w: Math.round(cardR.width), h: Math.round(cardR.height)};
  for (const r of rows.slice(0, 8)) {
    const b = r.getBoundingClientRect();
    out.rows.push({text: r.textContent.trim(), x: Math.round(b.x), y: Math.round(b.y + scrollY),
      w: Math.round(b.width), h: Math.round(b.height)});
  }
  return out;
}
""")
        print(json.dumps(facts))
        # occlusion math
        if facts["card"]:
            c = facts["card"]
            for r in facts["rows"]:
                if r["text"] in ("Overview", "Kill chain", "Surface", "Findings"):
                    ox = min(c["x"] + c["w"], r["x"] + r["w"]) - max(c["x"], r["x"])
                    oy = min(c["y"] + c["h"], r["y"] + r["h"]) - max(c["y"], r["y"])
                    print(f"  occlusion {r['text']}: ox={max(0, ox)} oy={max(0, oy)}")
        await ctx.close(); await browser.close()

asyncio.run(main())