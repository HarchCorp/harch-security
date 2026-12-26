#!/usr/bin/env python3
"""C1 glyph-level probe: measure TRUE painted line boxes (Range.getClientRects)
for flagged text pairs, so bounding-box false positives (inline wrap, line-height)
can be separated from real visual collisions."""
import json, asyncio, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
VP = {"width": 390, "height": 844, "is_mobile": True, "has_touch": True,
      "user_agent": ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                     "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")}

JS = r"""
(pairs) => {
  const findLeaf = (txt) => {
    const leaves = [];
    document.querySelectorAll('body *').forEach(el => {
      if (el.children.length === 0 && (el.textContent||'').trim().length > 1) {
        if (el.textContent.includes(txt)) leaves.push(el);
      }
    });
    return leaves.filter(el => {
      const r = el.getBoundingClientRect();
      return r.width > 2 && r.height > 2;
    });
  };
  const lineRects = (el) => {
    // union of the text-node Range rects = painted glyph line boxes
    const out = [];
    for (const child of el.childNodes) {
      if (child.nodeType === 3 && child.textContent.trim()) {
        const rg = document.createRange();
        rg.selectNodeContents(child);
        for (const r of rg.getClientRects()) {
          if (r.width > 1 && r.height > 1)
            out.push([Math.round(r.left), Math.round(r.top + window.scrollY), Math.round(r.width), Math.round(r.height)]);
        }
      } else if (child.nodeType === 1) {
        // element children (svg etc.) — use its rect
        const r = child.getBoundingClientRect();
        if (r.width > 1 && r.height > 1)
          out.push([Math.round(r.left), Math.round(r.top + window.scrollY), Math.round(r.width), Math.round(r.height)]);
      }
    }
    return out;
  };
  const res = [];
  for (const [a, b] of pairs) {
    const ea = findLeaf(a); const eb = findLeaf(b);
    const la = ea.slice(0,3).flatMap(lineRects); const lb = eb.slice(0,3).flatMap(lineRects);
    // true overlap between any line boxes
    let hits = [];
    for (const ra of la) for (const rb of lb) {
      const ox = Math.min(ra[0]+ra[2], rb[0]+rb[2]) - Math.max(ra[0], rb[0]);
      const oy = Math.min(ra[1]+ra[3], rb[1]+rb[3]) - Math.max(ra[1], rb[1]);
      if (ox > 2 && oy > 2) hits.push({a: ra, b: rb, ox: Math.round(ox), oy: Math.round(oy)});
    }
    res.push({a, b, aLines: la, bLines: lb, glyphOverlap: hits.length ? hits : null});
  }
  return res;
}
"""

CASES = [
    ("/how-it-works", 700, [["Every one leaves evidence behind.", "01"], ["Every one leaves evidence behind.", "05"]],
     "hi-rail caption vs step-number rail"),
    ("/guides/cloud-attack-paths", 11530, [["One role per workload, scoped to one prefix.", "developer"], ["One role per workload, scoped to one prefix.", "app-readonly"]],
     "guide strong vs inline code"),
    ("/status", 200, [["not roadmap", "theater."]], "status h1 spans"),
    ("/how-it-works", 4640, [["Add invoice PDF download", "merge held"]], "pr title vs chip"),
]


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport=VP, device_scale_factor=2)
        page = await ctx.new_page()
        for route, y, pairs, note in CASES:
            await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(2000)
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(700)
            res = await page.evaluate(JS, pairs)
            print(f"== {route} @{y} — {note}")
            for r in res:
                print(f"  A {r['a'][:40]!r} lines={r['aLines']}")
                print(f"  B {r['b'][:40]!r} lines={r['bLines']}")
                print(f"  GLYPH OVERLAP: {json.dumps(r['glyphOverlap'])[:300] if r['glyphOverlap'] else 'NONE'}")
        await ctx.close(); await browser.close()

asyncio.run(main())
