#!/usr/bin/env python3
"""B2r — X023 body indent probe + sub-9px micro-label sweep across my 11 routes."""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"
ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box", "/platform/cloud",
          "/platform/code-review", "/platform/agents", "/solutions", "/solutions/enterprise",
          "/report", "/how-it-works"]

BODY_JS = r"""(() => {
  // operating loop: button + its content region structure
  const btn = document.querySelector('main button[aria-expanded]');
  if (!btn) return null;
  // walk up to the li/row wrapper, then look for the body panel
  let wrap = btn.closest('li') || btn.closest('div');
  const bodyEl = wrap ? wrap.querySelector(':scope > *:not(button):not(div:first-child)') : null;
  const info = {btnX: Math.round(btn.getBoundingClientRect().x), btnPL: getComputedStyle(btn).paddingLeft,
                btnNumX: null, bodyX: null, bodyPL: null};
  const num = btn.querySelector('span');
  if (num) info.btnNumX = Math.round(num.getBoundingClientRect().x);
  // grid region after button
  const region = wrap ? Array.from(wrap.children).find(c => c !== btn && c.tagName !== 'BUTTON' && c.getBoundingClientRect().height > 30) : null;
  if (region) {
    info.bodyX = Math.round(region.getBoundingClientRect().x);
    info.bodyPL = getComputedStyle(region).paddingLeft;
    info.bodyText = (region.textContent || '').trim().slice(0, 30);
  }
  info.wrapTag = wrap ? wrap.tagName.toLowerCase() : null;
  return info;
})()"""

SMALL_ALL_JS = r"""(() => {
  const rows = [];
  for (const el of document.querySelectorAll('main *')) {
    if (el.children.length === 0 && (el.textContent || '').trim().length > 0) {
      const fs = parseFloat(getComputedStyle(el).fontSize);
      const r = el.getBoundingClientRect();
      if (fs < 9 && r.width > 0 && r.height > 0) {
        rows.push({fs, t: (el.textContent || '').trim().slice(0, 30),
          cls: ((el.className || '').toString()).slice(0, 50),
          x: Math.round(r.x), y: Math.round(r.y + window.scrollY)});
      }
    }
  }
  return rows.slice(0, 40);
})()"""


async def main():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        # X023 body indent on home
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        out["loop_body"] = await page.evaluate(BODY_JS)
        await ctx.close()
        # sub-9px sweep on all routes
        out["sub9"] = {}
        for route in ROUTES:
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            try:
                await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
                await page.wait_for_timeout(1500)
                out["sub9"][route] = await page.evaluate(SMALL_ALL_JS)
            except Exception as e:
                out["sub9"][route] = [{"error": str(e)[:80]}]
            await ctx.close()
        await browser.close()
    with open(f"{OUT}/fixcheck3.json", "w") as f:
        json.dump(out, f, indent=1)
    for r, v in out["sub9"].items():
        print(f"{r}: {len(v)} sub-9px items")
        for it in v[:8]:
            print("   ", it.get("fs"), it.get("t", "")[:28], "|", it.get("cls", "")[:40], "@", it.get("x"), it.get("y"))

asyncio.run(main())
