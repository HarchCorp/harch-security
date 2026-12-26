#!/usr/bin/env python3
"""C2 DOM probe 3 — focused:
1. ssrf request snippet: per-line client rects of the 3 flagged spans
2. cloud-attack-paths IAM snippet: per-line rects of flagged spans
3. home steps region: chips parent chain + whether chips are in-flow or absolute
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

LINES_JS = """
(txts) => {
  const out = {};
  for (const txt of txts) {
    const matches = Array.from(document.querySelectorAll('body *')).filter(el =>
      el.children.length === 0 && (el.textContent||'').trim() === txt);
    out[txt] = matches.map(el => {
      const rs = Array.from(el.getClientRects()).map(r =>
        ({x: Math.round(r.x), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height)}));
      const b = el.getBoundingClientRect();
      return {bbox: {x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height)},
        rects: rs, parentCls: (el.parentElement.className||'').toString().slice(0, 90)};
    });
  }
  return out;
}
"""

CHIPS_JS = """
() => {
  const chips = ['browser','api client','session pool','replayer','github','aws','tracker'];
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.children.length === 0) {
      const t = (el.textContent||'').trim();
      if (chips.includes(t)) {
        const b = el.getBoundingClientRect();
        if (b.y + scrollY > 4700 && b.y + scrollY < 5300) {
          const chain = [];
          let n = el;
          for (let k = 0; k < 6 && n.parentElement; k++) { n = n.parentElement;
            chain.push(n.tagName.toLowerCase() + '.' + (n.className||'').toString().slice(0, 60)); }
          const cs = getComputedStyle(el.parentElement);
          out.push({t, x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
            parentPosition: cs.position, chain});
        }
      }
    }
  }
  // also: description blocks line rects
  const desc = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.children.length === 0 && (el.textContent||'').trim().startsWith('The same offensive rules')) {
      const rs = Array.from(el.getClientRects()).map(r =>
        ({x: Math.round(r.x), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height)}));
      desc.push({rects: rs});
    }
  }
  return {chips: out.slice(0, 8), desc};
}
"""

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        out = {}
        for route, js, arg, key in [
            ("/writing/ssrf-the-door-to-your-cloud", LINES_JS,
             ["checkout.meridian.shop", "POST /api/v1/webhooks", "url"], "ssrf"),
            ("/guides/cloud-attack-paths", LINES_JS,
             ["app-readonly", "developer", "GetObject", "One role per workload, scope"], "cloudpaths"),
            ("/", CHIPS_JS, None, "home-chips"),
        ]:
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2500)
            res = await page.evaluate(js, arg) if arg is not None else await page.evaluate(js)
            out[key] = res
            print(f"=== {key}")
            print(json.dumps(res, indent=1)[:3000])
            await ctx.close()
        with open(f"{OUT}/deep_probe3.json", "w") as f:
            json.dump(out, f, indent=1)
        await browser.close()

asyncio.run(main())