#!/usr/bin/env python3
"""A2r — pixel-level check: does kill-chain note ink cross the node-box top?

The em-box of 'checkout.meridian.shop' measures 1px into node 02's top border
(getBoundingClientRect em-box artifact). Decisive check: shoot the node-02 and
node-04 regions at 4x, isolate the box-top border row, and count text-ink
pixels in the box interior within 6px below the border (the border stroke
itself excluded via its own color/width).
"""
import asyncio, json
from playwright.async_api import async_playwright
from PIL import Image
import io

BASE = "https://harchsecurity.tech"
EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/A2r"

KC_JS = r"""
(() => {
  const svgs = Array.from(document.querySelectorAll('main svg'));
  const svg = svgs.find(s => (s.textContent||'').includes('checkout.meridian.shop'));
  if (!svg) return null;
  const nodes = [];
  for (const r of svg.querySelectorAll('rect')) {
    if (r.getAttribute('width') === '54' && r.getAttribute('height') === '54') {
      const b = r.getBoundingClientRect();
      nodes.push({x: b.x, y: b.y, w: b.width, h: b.height});
    }
  }
  const notes = [];
  for (const t of svg.querySelectorAll('text')) {
    if ((t.textContent||'').includes('checkout.meridian.shop') || (t.textContent||'').includes('src/api/orders')) {
      const b = t.getBoundingClientRect();
      notes.push({t: t.textContent.trim().slice(0,30), x: b.x, y: b.y, w: b.width, h: b.height});
    }
  }
  const sr = svg.getBoundingClientRect();
  return {nodes, notes, svgY: sr.y};
})()
"""


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900},
                                        device_scale_factor=4)
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
        await page.wait_for_timeout(3000)
        kc = await page.evaluate(KC_JS)
        print(json.dumps(kc, indent=1))
        # scroll so the svg is in view
        await page.evaluate(f"window.scrollTo(0, {kc['svgY'] - 100})")
        await page.wait_for_timeout(800)
        kc = await page.evaluate(KC_JS)
        for i, nd in enumerate(kc["nodes"]):
            # crop box + 30px above the box top, 6px inside
            clip = {"x": nd["x"] - 8, "y": nd["y"] - 30,
                    "width": nd["w"] + 16, "height": 36}
            await page.screenshot(path=f"{EV}/fix-killchain.node{i}-top4x.png", clip=clip)
        # note the node indices: node list order = 02 (Web app), 03 (API), 04 (Code+cloud)
        await ctx.close(); await browser.close()

    # pixel analysis: for node02/04 shots, find the border row (bright-ish horizontal line)
    # and count ink below it inside the box
    for i in (0, 2):
        f = f"{EV}/fix-killchain.node{i}-top4x.png"
        im = Image.open(f).convert("RGB")
        px = im.load()
        w, h = im.size
        # scan rows for the border: a row where many pixels are mid-gray (>=100 lum) across width
        border_row = None
        for y in range(h):
            cnt = sum(1 for x in range(0, w, 4) if sum(px[x, y]) / 3 > 90)
            if cnt > (w // 4) * 0.5:
                border_row = y
                break
        if border_row is None:
            print(f"node{i}: no border row found"); continue
        # count ink pixels in the 10 rows below the border line (inside box), excluding border band
        ink = 0
        for y in range(border_row + 3, min(border_row + 13, h)):
            for x in range(6, w - 6):
                r, g, b = px[x, y]
                lum = (r + g + b) / 3
                if lum > 70:  # ink on #141519 interior
                    ink += 1
        print(f"node{i}: border_row={border_row} (4x) ink_px_below_border={ink}")
        # also ink in 6 rows above border (should be the descender area)
        ink_above = 0
        for y in range(max(0, border_row - 8), border_row - 2):
            for x in range(6, w - 6):
                r, g, b = px[x, y]
                if (r + g + b) / 3 > 70:
                    ink_above += 1
        print(f"node{i}: ink_px_above_border={ink_above}")


asyncio.run(main())
