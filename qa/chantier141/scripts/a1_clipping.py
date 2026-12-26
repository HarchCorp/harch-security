#!/usr/bin/env python3
"""a1_clipping.py — systematically find overflow-clipped content containers on all
assigned routes at mobile 390x844. An element with overflow hidden/clip whose
content (scrollHeight) exceeds its clientHeight by >8px = clipped content.
Also collects tiny-font stats. Output JSON to /tmp + stdout summary.
"""
import asyncio, json
ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box", "/platform/cloud",
          "/platform/code-review", "/platform/agents", "/how-it-works", "/report", "/status"]
BASE = "https://harchsecurity.tech"
JS = r"""
(() => {
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.children.length === 0) continue;
    const cs = getComputedStyle(el);
    const ov = cs.overflowY + '/' + cs.overflowX;
    if (!/(hidden|clip|auto|scroll)/.test(ov)) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 80 || r.height < 80) continue;
    const sh = el.scrollHeight, ch = el.clientHeight, sw = el.scrollWidth, cw = el.clientWidth;
    const clippedY = sh - ch, clippedX = sw - cw;
    if ((ov.includes('hidden') || ov.includes('clip')) && (clippedY > 8 || clippedX > 8)) {
      const txt = (el.textContent || '').trim().slice(0, 60).replace(/\s+/g, ' ');
      out.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 70),
        rect: [Math.round(r.x), Math.round(r.y + scrollY), Math.round(r.width), Math.round(r.height)],
        clippedY, clippedX, ov, text: txt});
    }
  }
  return out.slice(0, 60);
})()
"""
async def main():
    from playwright.async_api import async_playwright
    results = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True)
        for route in ROUTES:
            ctx = await b.new_context(viewport={"width":390,"height":844}, is_mobile=True, has_touch=True,
                user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
            pg = await ctx.new_page()
            try:
                await pg.goto(BASE + route, wait_until="networkidle", timeout=45000)
                await pg.wait_for_timeout(2200)
                # scroll through to trigger reveals so heights settle
                total = await pg.evaluate("document.documentElement.scrollHeight")
                y = 0
                while y < total:
                    await pg.evaluate(f"window.scrollTo(0,{y})")
                    await pg.wait_for_timeout(150)
                    y += 800
                await pg.evaluate("window.scrollTo(0,0)")
                await pg.wait_for_timeout(400)
                issues = await pg.evaluate(JS)
                results[route] = issues
                big = [i for i in issues if i["clippedY"] > 40]
                print(f"{route}: {len(issues)} clipped containers ({len(big)} with >40px cut)")
                for i in big:
                    print(f"    {i['tag']}.{i['cls'][:48]} y={i['rect'][1]} h={i['rect'][3]} cutY={i['clippedY']} :: {i['text'][:40]!r}")
            except Exception as e:
                print(f"{route}: ERROR {e}")
            await ctx.close()
        await b.close()
    with open("/tmp/A1-clipping.json", "w") as f:
        json.dump(results, f, indent=1)
asyncio.run(main())
