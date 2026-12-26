#!/usr/bin/env python3
"""C3r2 follow-up precision probe:
 1. identify the right-edge overflow in hero windows at mobile (black-box/code-review)
 2. pixel-confirm kill-chain meta strike-through (cells-node meta vs main circuit x=630)
 3. guides h1 span-level computed text-wrap
 4. note-vs-nodebox 1px overlaps visual crop
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/C3r2"

OVERFLOW_JS = r"""
(() => {
  const secs = document.querySelectorAll('main section');
  const scope = secs[0] || document.querySelector('main');
  const out = {scrollY: Math.round(window.scrollY), win: []};
  for (const el of scope.querySelectorAll('*')) {
    const cs = getComputedStyle(el);
    if (cs.overflowY !== 'hidden' && cs.overflowX !== 'hidden') continue;
    const r = el.getBoundingClientRect();
    if (r.height < 150 || r.width < 200) continue;
    let nested = false;
    for (const other of scope.querySelectorAll('*')) {
      if (other === el || !other.contains(el)) continue;
      const cs2 = getComputedStyle(other);
      if ((cs2.overflowY === 'hidden' || cs2.overflowX === 'hidden')) {
        const r2 = other.getBoundingClientRect();
        if (r2.height >= 150 && r2.width >= 200) { nested = true; break; }
      }
    }
    if (nested) continue;
    const bad = [];
    for (const k of el.querySelectorAll('*')) {
      const kr = k.getBoundingClientRect();
      if (kr.height < 2 && kr.width < 2) continue;
      if (kr.right > r.right + 2 && kr.left < r.right - 4)
        bad.push({tag: k.tagName.toLowerCase(), cls: (k.className||'').toString().slice(0,60),
                  text: (k.textContent||'').trim().slice(0,40),
                  rect: [Math.round(kr.x), Math.round(kr.y), Math.round(kr.width), Math.round(kr.height)],
                  overR: Math.round(kr.right - r.right)});
      if (kr.bottom > r.bottom + 2 && kr.top < r.bottom - 4)
        bad.push({tag: k.tagName.toLowerCase(), cls: (k.className||'').toString().slice(0,60),
                  text: (k.textContent||'').trim().slice(0,40),
                  rect: [Math.round(kr.x), Math.round(kr.y), Math.round(kr.width), Math.round(kr.height)],
                  overB: Math.round(kr.bottom - r.bottom)});
    }
    out.win.push({cls: (el.className||'').toString().slice(0,60),
                  rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
                  bad: bad.slice(0, 10)});
  }
  return out;
})()
"""

SPANWRAP_JS = r"""
(() => {
  const h1 = document.querySelector('h1');
  const spans = Array.from(h1.querySelectorAll('span'));
  return spans.map(s => ({text: (s.textContent||'').trim().slice(0,50),
                          cls: (s.className||'').toString(),
                          textWrap: getComputedStyle(s).getPropertyValue('text-wrap')}));
})()
"""


async def main():
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # 1. mobile hero windows right-overflow identification
        ctx = await browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        pg = await ctx.new_page()
        mob = {}
        for route in ["/platform/black-box", "/platform/code-review", "/platform/agents", "/platform/white-box"]:
            await pg.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await pg.wait_for_timeout(2500)
            # scroll window into view for stable measurement
            await pg.evaluate("""(() => { const w = document.querySelectorAll('main section [class*=overflow-hidden]');
                for (const el of w) { const r = el.getBoundingClientRect();
                  if (r.height > 150 && r.width > 200) { window.scrollTo(0, window.scrollY + r.top - 80); break; } } })()""")
            await pg.wait_for_timeout(600)
            mob[route] = await pg.evaluate(OVERFLOW_JS)
        out["mobile_overflow"] = mob
        await ctx.close()

        # 2. kill-chain pixel crops
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        pg = await ctx.new_page()
        await pg.goto(BASE + "/", wait_until="networkidle", timeout=60000)
        await pg.wait_for_timeout(2500)
        await pg.evaluate("window.scrollTo(0, 2600)")
        await pg.wait_for_timeout(1800)
        # crop around the cells-node meta (user x 573-724, y 144-156 -> client x 805-994, y 421-436)
        await pg.screenshot(path=f"{EV}/kc.meta.crop.png", clip={"x": 760, "y": 400, "width": 300, "height": 60})
        # crop node-1 note / box-top seam (client [375,322,176,18], box top y=339)
        await pg.screenshot(path=f"{EV}/kc.node1note.crop.png", clip={"x": 350, "y": 295, "width": 260, "height": 60})
        # crop node-3 note (src/api...) [894,322,240,18] box top 339
        await pg.screenshot(path=f"{EV}/kc.node3note.crop.png", clip={"x": 860, "y": 295, "width": 300, "height": 60})
        # DOM re-measure of the meta + the main circuit vertical segment x=630
        out["kc_meta"] = await pg.evaluate(r"""
        (() => {
          let target = null;
          for (const svg of Array.from(document.querySelectorAll('main svg'))) {
            for (const t of svg.querySelectorAll('text')) if (/served by ECS/.test(t.textContent||'')) { target = svg; break; }
            if (target) break;
          }
          if (!target) return {found: false};
          const svgR = target.getBoundingClientRect();
          const scale = svgR.width / 1150; // viewBox width
          const meta = Array.from(target.querySelectorAll('text')).filter(t => /served by ECS/.test(t.textContent||''))[0];
          const mr = meta.getBoundingClientRect();
          // the main circuit vertical connector is at user x=630, spanning user y 106..168
          const line = {x1: (630 + 70) * scale, y1: svgR.top + 106 * (svgR.height/300), y2: svgR.top + 168 * (svgR.height/300)};
          const cross = line.x1 >= mr.left && line.x1 <= mr.right && line.y1 <= mr.bottom && line.y2 >= mr.top;
          return {found: true, metaRect: [Math.round(mr.left), Math.round(mr.top), Math.round(mr.width), Math.round(mr.height)],
                  circuitX: Math.round(line.x1), lineY: [Math.round(line.y1), Math.round(line.y2)], crosses: cross};
        })()""")
        # 3. guides h1 spans computed text-wrap
        await pg.goto(BASE + "/guides/cloud-attack-paths", wait_until="networkidle", timeout=60000)
        await pg.wait_for_timeout(1500)
        out["guides_h1_spans"] = await pg.evaluate(SPANWRAP_JS)
        await ctx.close()
        await browser.close()

    with open(f"{EV}/challenge2.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:4000])

asyncio.run(main())
