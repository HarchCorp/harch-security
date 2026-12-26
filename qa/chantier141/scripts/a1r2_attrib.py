#!/usr/bin/env python3
"""A1r — attribute specific overlapping text pairs: print DOM context.
Usage: python3 a1r2_attrib.py <route> <vp> <y>
"""
import asyncio, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"

JS = r"""
(() => {
  const vw = window.innerWidth, vh = window.innerHeight;
  const isVisible = (el) => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) return false;
    const r = el.getBoundingClientRect();
    return r.width > 2 && r.height > 2 && (r.bottom > 0 && r.top < vh);
  };
  const describe = (el) => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    let chain = [];
    let p = el.parentElement;
    for (let k = 0; k < 4 && p; k++) {
      chain.push(p.tagName.toLowerCase() + '.' + (p.className||'').toString().slice(0,60));
      p = p.parentElement;
    }
    return {text: (el.textContent||'').trim().slice(0,40), tag: el.tagName.toLowerCase(),
      cls: (el.className||'').toString().slice(0,60),
      rect: [Math.round(r.left), Math.round(r.top + window.scrollY), Math.round(r.width), Math.round(r.height)],
      pos: cs.position, z: cs.zIndex, op: cs.opacity, transform: cs.transform.slice(0,40),
      fs: cs.fontSize, chain};
  };
  const leaves = [];
  for (const el of document.querySelectorAll('body *')) {
    if (!isVisible(el) || el.children.length > 0) continue;
    if ((el.textContent || '').trim().length < 2) continue;
    const r = el.getBoundingClientRect();
    if (r.bottom < 0 || r.top > vh) continue;
    leaves.push(el);
  }
  const pairs = [];
  for (let i = 0; i < leaves.length; i++) {
    for (let j = i + 1; j < leaves.length; j++) {
      const a = leaves[i], b = leaves[j];
      if (a.contains(b) || b.contains(a)) continue;
      const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
      const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
      const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (ox > 6 && oy > 6) pairs.push({a: describe(a), b: describe(b), ov: [Math.round(ox), Math.round(oy)]});
    }
  }
  return pairs.slice(0, 60);
})()
"""


async def main():
    route, vp, y = sys.argv[1], sys.argv[2], int(sys.argv[3])
    w, h = (390, 844) if vp == "mobile" else (320, 568)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": w, "height": h}, is_mobile=True, has_touch=True)
        page = await ctx.new_page()
        await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
        await page.wait_for_timeout(2000)
        await page.evaluate(f"window.scrollTo(0, {max(0, y - 150)})")
        await page.wait_for_timeout(2500)
        pairs = await page.evaluate(JS)
        for pr in pairs:
            a, b, ov = pr["a"], pr["b"], pr["ov"]
            print(f"OVL {ov} @{pr['band'] if 'band' in pr else ''}")
            print(f"  A: {a['tag']}.{a['cls'][:40]} rect={a['rect']} pos={a['pos']} z={a['z']} op={a['op']} fs={a['fs']}")
            print(f"     text={a['text']}")
            print(f"     chain={' < '.join(a['chain'][:3])}")
            print(f"  B: {b['tag']}.{b['cls'][:40]} rect={b['rect']} pos={b['pos']} z={b['z']} op={b['op']} fs={b['fs']}")
            print(f"     text={b['text']}")
            print(f"     chain={' < '.join(b['chain'][:3])}")
            print()
        await ctx.close(); await browser.close()


asyncio.run(main())
