#!/usr/bin/env python3
"""A3r probe 2: exact h1 DOM structure + per-span line boxes for guides routes."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
VPS = {"tablet": (768, 1024), "laptop": (1280, 800)}
ROUTES = ["/guides", "/guides/ai-penetration-testing", "/guides/choosing-an-ai-pentest-vendor",
          "/guides/cloud-attack-paths", "/guides/continuous-pentesting",
          "/writing", "/writing/anatomy-of-an-idor", "/writing/the-offensive-turn"]

JS = r"""
(() => {
  const h1 = document.querySelector('h1');
  const cs = getComputedStyle(h1);
  const out = {h1TextWrap: cs.textWrap, html: h1.innerHTML.slice(0, 400), children: [], lines: []};
  for (const el of h1.querySelectorAll('*')) {
    const c = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    out.children.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,40),
      display: c.display, textWrap: c.textWrap,
      rect: {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}});
  }
  // per text node line mapping with exact substrings
  const walker = document.createTreeWalker(h1, NodeFilter.SHOW_TEXT);
  const groups = [];
  while (walker.nextNode()) {
    const n = walker.currentNode;
    const range = document.createRange();
    range.selectNodeContents(n);
    const rects = Array.from(range.getClientRects()).filter(r => r.width > 1);
    // group this node's chars by line using per-character rects
    const lineBuckets = [];
    for (let i = 0; i < n.textContent.length; i++) {
      const rr = document.createRange();
      rr.setStart(n, i); rr.setEnd(n, i+1);
      const cr = rr.getBoundingClientRect();
      if (cr.width === 0 && cr.height === 0) continue;
      let placed = false;
      for (const b of lineBuckets) {
        if (Math.abs(b.top - cr.top) < 8) { b.text += n.textContent[i]; b.top = (b.top+cr.top)/2; b.w = Math.max(b.w, cr.right - b.left0); placed = true; break; }
      }
      if (!placed) lineBuckets.push({top: cr.top, left0: cr.left, w: cr.right - cr.left, text: n.textContent[i]});
    }
    for (const b of lineBuckets) out.lines.push({node: n.textContent.slice(0,20), line: b.text, w: Math.round(b.w)});
  }
  out.lines.sort((a,b) => 0);
  return out;
})()
"""

async def main():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp in ("laptop", "tablet"):
            for route in ROUTES:
                ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
                page = await ctx.new_page()
                await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
                await page.wait_for_timeout(1000)
                data = await page.evaluate(JS)
                results[f"{route}@{vp}"] = data
                await ctx.close()
        await browser.close()
    with open("/home/z/my-project/harch-security/qa/chantier141/evidence/A3r/h1-structure.json", "w") as f:
        json.dump(results, f, indent=1, ensure_ascii=False)
    for k, v in results.items():
        print(f"== {k} h1TextWrap={v['h1TextWrap']}")
        print(f"   html: {v['html'][:200]}")
        for c in v['children']:
            print(f"   child {c['tag']}.{c['cls']} display={c['display']} wrap={c['textWrap']} rect={c['rect']}")
        for l in v['lines']:
            print(f"   LINE {l['w']:>4}px [{l['node'][:14]}] -> {l['line'][:60]!r}")
asyncio.run(main())
