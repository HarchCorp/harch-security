#!/usr/bin/env python3
"""a1_capture2.py — capture a route at mobile WITH a slow scroll-through first
(so scroll-reveal animations have fired), then per-section element screenshots.
Usage: a1_capture2.py <route> <slug> [vp=mobile]
Writes: evidence/A1/<slug>.<vp>.live-s00..sNN.png and .live.json
"""
import sys, json, asyncio, os

ROUTE = sys.argv[1]
SLUG = sys.argv[2]
VP = sys.argv[3] if len(sys.argv) > 3 else "mobile"
BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
OUT = f"{ROOT}/qa/chantier141/evidence/A1"
os.makedirs(OUT, exist_ok=True)
VPS = {"mobile": (390, 844), "narrow": (320, 568)}

SECTION_JS = r"""
(() => {
  const main = document.querySelector('main') || document.body;
  const secs = Array.from(main.querySelectorAll('section, footer > section, [data-qa-section]'));
  return secs.map((s, i) => {
    const r = s.getBoundingClientRect();
    const h = s.querySelector('h1,h2,h3');
    return {i, y: Math.round(r.top + window.scrollY), h: Math.round(r.height), w: Math.round(r.width),
            heading: h ? h.textContent.trim().slice(0, 80) : null};
  });
})()
"""

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True)
        w, hgt = VPS[VP]
        ctx = await b.new_context(viewport={"width": w, "height": hgt}, is_mobile=True, has_touch=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        pg = await ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
        await pg.goto(BASE + ROUTE, wait_until="networkidle", timeout=45000)
        await pg.wait_for_timeout(1500)
        # slow scroll-through to fire all reveal observers
        total = await pg.evaluate("document.documentElement.scrollHeight")
        y = 0
        while y < total:
            await pg.evaluate(f"window.scrollTo(0,{y})")
            await pg.wait_for_timeout(280)
            y += int(hgt * 0.8)
        await pg.evaluate("window.scrollTo(0,0)")
        await pg.wait_for_timeout(900)
        await pg.screenshot(path=f"{OUT}/{SLUG}.{VP}.live-viewport.png")
        sections = await pg.evaluate(SECTION_JS)
        nshots = 0
        for s in sections:
            try:
                el = await pg.evaluate_handle(
                    "(i) => { const secs = document.querySelectorAll('main section, footer section, [data-qa-section]'); "
                    "return secs[i] || null; }", s["i"])
                if el and await el.evaluate("e => !!e"):
                    await el.as_element().scroll_into_view_if_needed()
                    await pg.wait_for_timeout(700)   # let reveal settle
                    await el.as_element().screenshot(path=f"{OUT}/{SLUG}.{VP}.live-s{s['i']:02d}.png")
                    nshots += 1
            except Exception as ex:
                errs.append(f"sec-shot {s['i']}: {str(ex)[:100]}")
        doc = await pg.evaluate("() => ({h: document.documentElement.scrollHeight, w: document.scrollingElement.scrollWidth})")
        await ctx.close(); await b.close()
    with open(f"{OUT}/{SLUG}.{VP}.live.json", "w") as f:
        json.dump({"route": ROUTE, "viewport": VP, "doc": doc, "sections": sections,
                   "pageerrors": errs, "n_shots": nshots}, f, indent=1)
    print(f"live-captured {ROUTE} @{VP}: sections={len(sections)} shots={nshots} doc={doc} errs={len(errs)}")

asyncio.run(main())
