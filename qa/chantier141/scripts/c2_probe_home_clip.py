#!/usr/bin/env python3
"""C2 probe A2 — zoomed clip of the annotation card + sidebar region on /.
Clip: x 0..520, doc-y 590..830 (2x scale for VLM readability)."""
import asyncio
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
        await page.wait_for_timeout(3000)
        # element-level facts: which sidebar rows exist, and which are covered by the card
        facts = await page.evaluate("""
() => {
  const card = document.querySelector('[class*="left-[-46px]"]');
  const cardR = card ? card.getBoundingClientRect() : null;
  const rows = Array.from(document.querySelectorAll('main *')).filter(el =>
    el.children.length === 0 && ['Overview','Kill chain','Surface','Findings','Code','Cloud','Scope']
      .includes((el.textContent||'').trim()) && el.getBoundingClientRect().width > 3);
  const out = {card: null, rows: []};
  if (cardR) out.card = {x: Math.round(cardR.x), y: Math.round(cardR.y + scrollY),
    w: Math.round(cardR.width), h: Math.round(cardR.height),
    cls: card.className.toString().slice(0, 120)};
  for (const r of rows.slice(0, 20)) {
    const b = r.getBoundingClientRect();
    out.rows.push({text: r.textContent.trim(), x: Math.round(b.x), y: Math.round(b.y + scrollY),
      w: Math.round(b.width), h: Math.round(b.height)});
  }
  // card z-index & background
  if (card) { const cs = getComputedStyle(card);
    out.cardBg = cs.backgroundColor; out.cardBorder = cs.border; out.cardZ = cs.zIndex; }
  return out;
}
""")
        print(facts)
        await page.screenshot(path=f"{OUT}/home.dashboard.clip.png", full_page=True,
                              clip={"x": 0, "y": 590, "width": 560, "height": 260})
        await ctx.close(); await browser.close()

asyncio.run(main())