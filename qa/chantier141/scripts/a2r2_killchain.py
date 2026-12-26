#!/usr/bin/env python3
"""A2r — kill-chain fix verification, part 2 (X009/X010).

Precise node-box geometry (the 54x54 node rects, the dashed-circle and vault
nodes) vs label/note/meta text boxes, plus a 2x zoomed evidence crop of the
two above-midline nodes and the node-3 meta vs code branch.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/A2r"
OUT = f"{ROOT}/qa/chantier141/registry/a2r-killchain.json"

KC_JS = r"""
(() => {
  const svgs = Array.from(document.querySelectorAll('main svg'));
  const svg = svgs.find(s => (s.textContent||'').includes('checkout.meridian.shop'));
  if (!svg) return {found: false};
  const sr = svg.getBoundingClientRect();
  // node boxes: the 54x54 rects (attr values) + dashed/vault circles
  const nodes = [];
  for (const r of svg.querySelectorAll('rect')) {
    const w = r.getAttribute('width'), h = r.getAttribute('height');
    if (w === '54' && h === '54') {
      const b = r.getBoundingClientRect();
      nodes.push({kind:'rect54', x:Math.round(b.x), y:Math.round(b.y),
        w:Math.round(b.width), h:Math.round(b.height),
        top:Math.round(b.top), bottom:Math.round(b.bottom),
        cx: Math.round(b.x + b.width/2), cy: Math.round(b.y + b.height/2)});
    }
  }
  for (const c of svg.querySelectorAll('circle')) {
    const rv = c.getAttribute('r');
    if (rv === '26' || rv === '30') {
      const b = c.getBoundingClientRect();
      nodes.push({kind:'circle'+rv, x:Math.round(b.x), y:Math.round(b.y),
        w:Math.round(b.width), h:Math.round(b.height),
        top:Math.round(b.top), bottom:Math.round(b.bottom),
        cx: Math.round(b.x + b.width/2), cy: Math.round(b.y + b.height/2)});
    }
  }
  const texts = Array.from(svg.querySelectorAll('text')).map(t => {
    const b = t.getBoundingClientRect();
    return {t: t.textContent.trim(), x:Math.round(b.x), y:Math.round(b.y),
      w:Math.round(b.width), h:Math.round(b.height),
      top:Math.round(b.top), bottom:Math.round(b.bottom),
      right:Math.round(b.right), cx: Math.round(b.x + b.width/2)};
  });
  // gaps: for each node box, distance from each text box to the node box
  const nodeNums = texts.filter(t => /^(0[1-5])$/.test(t.t));
  const gaps = [];
  for (const n of nodes) {
    const num = nodeNums.find(t => Math.abs(t.cx - n.cx) < 40 && Math.abs((t.top + t.bottom)/2 - n.cy) < 40);
    if (!num) continue;
    const near = texts.filter(t => t !== num && Math.abs(t.cx - n.cx) < 120 && t.t.length > 3);
    for (const t of near) {
      const verticalGapTop = Math.round(n.top - t.bottom);   // >0 = clear above box
      const verticalGapBottom = Math.round(t.top - n.bottom); // >0 = clear below box
      gaps.push({node: num.t, label: t.t.slice(0, 30), kind: n.kind,
                 gapAbove: verticalGapTop, gapBelow: verticalGapBottom,
                 textTop: t.top, textBottom: t.bottom, boxTop: n.top, boxBottom: n.bottom});
    }
  }
  // the code branch bezier — get its path element and approximate its right extent
  const branchPath = svg.querySelector('path[d^="M 740 136"]');
  let branch = null;
  if (branchPath) {
    const b = branchPath.getBoundingClientRect();
    branch = {x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width),
              h: Math.round(b.height), right: Math.round(b.right)};
  }
  const meta = texts.find(t => t.t.includes('served by ECS'));
  return {found: true, svgRect: {x:Math.round(sr.x), y:Math.round(sr.y),
    w:Math.round(sr.width), h:Math.round(sr.height)}, nodes, gaps,
    branch, meta, texts};
})()
"""


async def main():
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900},
                                        device_scale_factor=2)
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
        await page.wait_for_timeout(3000)
        # scroll the kill-chain into view so the svg is laid out
        out = await page.evaluate(KC_JS)
        # scroll the kill-chain into view so the svg is laid out + shot it
        kc = out
        if kc.get("found"):
            await page.evaluate(f"window.scrollTo(0, {kc['svgRect']['y'] - 80})")
            await page.wait_for_timeout(600)
            # re-measure viewport-relative after scroll
            kc = await page.evaluate(KC_JS)
            out.update(kc)
            x0 = min(n["x"] for n in kc["nodes"]) - 40
            x1 = max(n["x"] + n["w"] for n in kc["nodes"]) + 40
            y0 = min(t["top"] for t in kc["texts"]) - 24
            y1 = max(t["bottom"] for t in kc["texts"]) + 24
            y0 = max(0, y0); y1 = min(900, y1)
            await page.screenshot(path=f"{EV}/fix-killchain.zoom2x.png",
                                  clip={"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0})
            out["clip"] = {"x": x0, "y": y0, "w": x1 - x0, "h": y1 - y0}
            await page.evaluate("window.scrollTo(0, 0)")
        await ctx.close(); await browser.close()
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: out[k] for k in ("found", "nodes", "gaps", "branch", "meta")}, indent=1)[:2600])
    print(f"-> {OUT}")


asyncio.run(main())
