#!/usr/bin/env python3
"""C2 DOM probe 2 — precise geometry without VLM:
1. /writing/* right-rail TOC: find the clipped element at [925, 214, 370, 19]
2. /platform/agents diff: getClientRects() per-line of the flagged code spans
3. / homepage steps: text-block lines vs chips via getClientRects
4. /writing/ssrf + /guides/cloud-attack-paths code-inline wraps via getClientRects
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

async def run_route(browser, route, js, key, arg=None):
    ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
    page = await ctx.new_page()
    await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
    await page.wait_for_timeout(2000)
    res = await page.evaluate(js, arg) if arg is not None else await page.evaluate(js)
    print(f"=== {route} :: {key}")
    print(json.dumps(res, indent=1)[:3500])
    await ctx.close()
    return res

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        out = {}

        # 1. TOC clipping on both writing routes
        toc_js = """
() => {
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    const b = el.getBoundingClientRect();
    const dy = b.y + scrollY;
    if (b.x > 800 && dy > 100 && dy < 600 && b.width > 50 && b.width < 500 && b.height < 40) {
      if (el.scrollWidth > el.clientWidth + 2) {
        const cs = getComputedStyle(el);
        out.push({text: (el.textContent||'').trim().slice(0, 50),
          x: Math.round(b.x), y: Math.round(dy), w: Math.round(b.width), h: Math.round(b.height),
          scrollW: el.scrollWidth, clientW: el.clientWidth, overflowX: cs.overflowX,
          textOverflow: cs.textOverflow, whiteSpace: cs.whiteSpace, display: cs.display,
          cls: (el.className||'').toString().slice(0, 90)});
      }
    }
  }
  return out.slice(0, 10);
}
"""
        out["idor-toc"] = await run_route(browser, "/writing/anatomy-of-an-idor", toc_js, "toc")
        out["depconf-toc"] = await run_route(browser, "/writing/dependency-confusion", toc_js, "toc")

        # 2. agents diff per-line rects
        diff_js = """
() => {
  const grab = (txt) => Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && (el.textContent||'').trim().startsWith(txt)).map(el => {
    const rs = Array.from(el.getClientRects()).map(r =>
      ({x: Math.round(r.x), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height)}));
    const parent = el.closest('div');
    return {text: (el.textContent||'').trim().slice(0, 40), rects: rs,
      parentCls: parent ? (parent.className||'').toString().slice(0, 80) : ''};
  });
  const num = Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && /^(41|42)$/.test((el.textContent||'').trim()) &&
    el.getBoundingClientRect().y + scrollY > 1450 && el.getBoundingClientRect().y + scrollY < 1600).map(el => {
    const b = el.getBoundingClientRect();
    return {text: el.textContent.trim(), x: Math.round(b.x), y: Math.round(b.y + scrollY),
      w: Math.round(b.width), h: Math.round(b.height)};
  });
  return {num, line1: grab('- db.order.findUnique'), line2: grab('+ db.order.findFirst'), line3: grab('+     where')};
}
"""
        out["agents-diff"] = await run_route(browser, "/platform/agents", diff_js, "diff")

        # 3. home steps: per-line rects of description blocks vs chips
        home_js = """
() => {
  const grabRects = (txt) => Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && (el.textContent||'').trim().startsWith(txt) &&
    el.getBoundingClientRect().y + scrollY > 4800 && el.getBoundingClientRect().y + scrollY < 5200).map(el => {
    const rs = Array.from(el.getClientRects()).map(r =>
      ({x: Math.round(r.x), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height)}));
    return {text: (el.textContent||'').trim().slice(0, 30), rects: rs};
  });
  return {block1: grabRects('The same offensive rules'), block2: grabRects('Cloud findings are joined'),
          block3: grabRects('A finding is never closed'), block4: grabRects('Runs are triggered by change'),
          block5: grabRects('Every pull request, checked')};
}
"""
        out["home-steps"] = await run_route(browser, "/", home_js, "steps")

        # 4. ssrf + cloudpaths code-inline per-line rects
        ssrf_js = """
(txts) => {
  const out = {};
  for (const txt of txts) {
    out[txt.slice(0, 24)] = Array.from(document.querySelectorAll('body *')).filter(el =>
      el.children.length === 0 && (el.textContent||'').trim() === txt).map(el => {
      const rs = Array.from(el.getClientRects()).map(r =>
        ({x: Math.round(r.x), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height)}));
      return {rects: rs};
    });
  }
  return out;
}
"""
        out["ssrf-code"] = await run_route(browser, "/writing/ssrf-the-door-to-your-cloud", ssrf_js, ["checkout.meridian.shop", "POST /api/v1/webhooks", "url"], "code")
        cp_js = """
(txts) => {
  const out = {};
  for (const txt of txts) {
    out[txt.slice(0, 24)] = Array.from(document.querySelectorAll('body *')).filter(el =>
      el.children.length === 0 && (el.textContent||'').trim() === txt).map(el => {
      const rs = Array.from(el.getClientRects()).map(r =>
        ({x: Math.round(r.x), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height)}));
      return {rects: rs};
    });
  }
  return out;
}
"""
        out["cloudpaths-code"] = await run_route(browser, "/guides/cloud-attack-paths", cp_js, ["app-readonly", "developer", "GetObject", "One role per workload, scope"], "code")

        with open(f"{OUT}/deep_probe2.json", "w") as f:
            json.dump(out, f, indent=1)
        await browser.close()

asyncio.run(main())