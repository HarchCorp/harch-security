#!/usr/bin/env python3
"""A2r — kill-chain note-crossing check v2: box-only crops at 4x.

Shoot each 54x54 node box alone at 4x; find its top border (top bright rows);
count ink pixels in the 2–5 CSS px band INSIDE the box below the border.
The only legit content there is nothing (numbers sit at box center), so any
ink = the above-note descenders crossing into the box.
"""
import asyncio, json
from playwright.async_api import async_playwright
from PIL import Image

BASE = "https://harchsecurity.tech"
EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/A2r"

NODES_JS = r"""
(() => {
  const svgs = Array.from(document.querySelectorAll('main svg'));
  const svg = svgs.find(s => (s.textContent||'').includes('checkout.meridian.shop'));
  if (!svg) return null;
  const nodes = [];
  for (const r of svg.querySelectorAll('rect')) {
    if (r.getAttribute('width') === '54' && r.getAttribute('height') === '54') {
      const b = r.getBoundingClientRect();
      nodes.push({x: b.x, y: b.y, w: b.width, h: b.height, fill: 'x'});
    }
  }
  const sr = svg.getBoundingClientRect();
  return {nodes, svgY: sr.y};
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
        kc = await page.evaluate(NODES_JS)
        await page.evaluate(f"window.scrollTo({{top: {kc['svgY'] - 120}, behavior: 'instant'}})")
        await page.wait_for_timeout(1500)
        a = await page.evaluate(NODES_JS)
        await page.wait_for_timeout(600)
        b = await page.evaluate(NODES_JS)
        kc = b
        if abs(a["nodes"][0]["y"] - b["nodes"][0]["y"]) > 1:
            print("WARN scroll still moving", a["nodes"][0]["y"], b["nodes"][0]["y"])
        shots = []
        for i, nd in enumerate(kc["nodes"]):
            clip = {"x": nd["x"] - 2, "y": nd["y"] - 2, "width": nd["w"] + 4, "height": nd["h"] + 4}
            path = f"{EV}/fix-killchain.box{i}-4x.png"
            await page.screenshot(path=path, clip=clip)
            shots.append((i, path))
        await ctx.close(); await browser.close()

    for i, path in shots:
        im = Image.open(path).convert("RGB")
        px = im.load(); w, h = im.size
        # top border: first row where >=60% sampled cols are bright
        border_y = None
        for y in range(h):
            cnt = sum(1 for x in range(0, w, 2) if sum(px[x, y]) / 3 > 80)
            if cnt > (w / 2) * 0.6:
                border_y = y
                break
        if border_y is None:
            print(f"box{i}: border not found"); continue
        band_from, band_to = border_y + 10, border_y + 26  # 2.5–6.5 CSS px inside
        ink = sum(1 for y in range(band_from, min(band_to, h))
                    for x in range(4, w - 4) if sum(px[x, y]) / 3 > 60)
        print(f"box{i}: border_y={border_y} (4x) ink in interior top band = {ink}")


asyncio.run(main())
