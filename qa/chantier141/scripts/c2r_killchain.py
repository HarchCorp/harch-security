#!/usr/bin/env python3
"""C2r — kill-chain label geometry re-verification on / at desktop 1440x900, scroll y=2500.

Round-1 defects X009 (labels collide with node boxes) and X010 (sub-labels obscured).
Fix claim (c4aa9d5): node notes lifted clear of box borders; cells-node meta moved
left of the dashed code branch. This probe measures, after scroll+reveal settle:
  - every text label inside the kill-chain SVG vs every node box rect (border nodes)
  - connector paths vs labels (sampled intersections via getPointAtLength sampling)
  - 'served-by-*', 'sweep-*', 'PR #482 THE FIX' specific checks
Evidence -> evidence/C2r/killchain-r2.json + killchain-r2.png
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C2r"

PROBE = r"""
(() => {
  const scrolly = window.scrollY;
  // locate the kill-chain section: contains svg with node rects & connector paths
  const svgs = Array.from(document.querySelectorAll('svg'));
  const kill = svgs.find(s => (s.textContent || '').includes('checkout.meridian.shop'));
  if (!kill) return {found: false, scrolly};
  const svgRect = kill.getBoundingClientRect();
  const q = (sel) => Array.from(kill.querySelectorAll(sel));
  const W = (el) => { const b = el.getBBox ? el.getBBox() : el.getBoundingClientRect();
    const r = el.getBoundingClientRect();
    return {x: r.x, y: r.y, w: r.width, h: r.height, bbox: b}; };
  // node boxes: rects with visible stroke/fill used as boxes
  const boxes = q('rect').map((el, i) => ({i, ...W(el), fill: el.getAttribute('fill'),
    stroke: el.getAttribute('stroke'), cls: el.getAttribute('class')})).filter(b => b.w > 40 && b.h > 14);
  const labels = q('text, tspan').map((el, i) => ({i, text: (el.textContent || '').trim().slice(0, 60),
    ...W(el), fs: getComputedStyle(el).fontSize})).filter(l => l.text);
  // overlap label vs box (box interior vs label rect)
  const hits = [];
  for (const l of labels) {
    for (const b of boxes) {
      const ox = Math.min(l.x + l.w, b.x + b.w) - Math.max(l.x, b.x);
      const oy = Math.min(l.y + l.h, b.y + b.h) - Math.max(l.y, b.y);
      if (ox > 2 && oy > 2) {
        hits.push({label: l.text, box: b.i, ox: Math.round(ox), oy: Math.round(oy),
                   labelRect: [Math.round(l.x), Math.round(l.y), Math.round(l.w), Math.round(l.h)],
                   boxRect: [Math.round(b.x), Math.round(b.y), Math.round(b.w), Math.round(b.h)]});
      }
    }
  }
  // connector paths: sample points, check if any text label rect contains them
  const pathHits = [];
  const paths = q('path, line, polyline');
  for (const p of paths) {
    let len = 0; try { len = p.getTotalLength(); } catch (e) { continue; }
    if (!len) continue;
    for (let k = 0; k <= 40; k++) {
      let pt; try { pt = p.getPointAtLength(len * k / 40); } catch (e) { continue; }
      const px = svgRect.x + pt.x, py = svgRect.y + pt.y;
      for (const l of labels) {
        if (l.x - 1 <= px && px <= l.x + l.w + 1 && l.y - 1 <= py && py <= l.y + l.h + 1) {
          pathHits.push({label: l.text, seg: (p.getAttribute('class') || p.getAttribute('stroke-dasharray') || 'path').slice(0, 30),
                         pt: [Math.round(px), Math.round(py)]});
          break;
        }
      }
    }
  }
  const uniq = (arr, k) => { const m = new Map(); for (const x of arr) m.set(k(x), x); return [...m.values()]; };
  return {found: true, scrolly, svgRect: {x: svgRect.x, y: svgRect.y, w: svgRect.width, h: svgRect.height},
          nBoxes: boxes.length, nLabels: labels.length,
          labelBoxHits: uniq(hits, h => h.label + '|' + h.box),
          pathTextHits: uniq(pathHits, h => h.label + '|' + h.pt[0] + '|' + h.pt[1]).slice(0, 40),
          labelsAll: labels.map(l => ({t: l.text.slice(0, 46), r: [Math.round(l.x), Math.round(l.y), Math.round(l.w), Math.round(l.h)], fs: l.fs}))};
})()
"""

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(1500)
        await page.evaluate("window.scrollTo(0, 2500)")
        await page.wait_for_timeout(1200)  # let reveal settle
        res = await page.evaluate(PROBE)
        await page.screenshot(path=f"{OUT}/killchain-r2.png")
        # second settle pass in case reveals shift layout
        await page.wait_for_timeout(800)
        res2 = await page.evaluate(PROBE)
        res["second_pass_labelBoxHits"] = res2.get("labelBoxHits", [])
        res["second_pass_pathTextHits"] = res2.get("pathTextHits", [])
        with open(f"{OUT}/killchain-r2.json", "w") as f:
            json.dump(res, f, indent=1)
        print(json.dumps({k: v for k, v in res.items() if k != "labelsAll"}, indent=1)[:4000])
        await ctx.close(); await browser.close()

asyncio.run(main())
