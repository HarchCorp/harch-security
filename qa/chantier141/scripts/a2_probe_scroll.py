#!/usr/bin/env python3
"""A2 targeted scroll probe: screenshot specific scroll positions with long settle.
Usage: python3 a2_probe_scroll.py ROUTE Y1,Y2,... [--vp desktop] [--settle 4]
Saves evidence/A2/probe/<base>.yYYYY.png (+ .settle.png second pass)
"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h141

EV = h141.EV

async def probe(route, ys, vp="desktop", settle=4.0):
    from playwright.async_api import async_playwright
    outdir = f"{EV}/A2/probe"
    os.makedirs(outdir, exist_ok=True)
    base = h141.slug(route, vp)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx, page = await h141.new_page(browser, vp)
        await h141.load(page, route, 3.0)
        for y in ys:
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(int(settle * 1000))
            await page.screenshot(path=f"{outdir}/{base}.y{y}.png")
            # re-measure geometry at this position after settle
            issues = await page.evaluate(h141.GEOMETRY_JS)
            keep = [i for i in issues if i["kind"] in ("text-overlap-text", "interactive-overlap",
                                                       "clipped-text-x", "clipped-text-y")]
            print(f"{route} y={y}: {len(keep)} overlap-flags after {settle}s settle")
            for i in keep[:8]:
                print("   ", json.dumps(i)[:170])
            # sticky diagnostic: elements with position:fixed/sticky in viewport
            sticky = await page.evaluate("""() => Array.from(document.querySelectorAll('*')).filter(e => {
                const cs = getComputedStyle(e); const r = e.getBoundingClientRect();
                return (cs.position === 'fixed' || cs.position === 'sticky') && r.width > 40 && r.height > 20 && r.bottom > 0 && r.top < innerHeight;
            }).slice(0, 12).map(e => ({tag: e.tagName.toLowerCase(), cls: (e.className||'').toString().slice(0,40),
                text: (e.textContent||'').trim().slice(0,40), x: Math.round(e.getBoundingClientRect().x), y: Math.round(e.getBoundingClientRect().y),
                w: Math.round(e.getBoundingClientRect().width), h: Math.round(e.getBoundingClientRect().height)}))""")
            for s in sticky:
                print("    sticky:", json.dumps(s)[:150])
        await ctx.close(); await browser.close()

def main():
    route = sys.argv[1]
    ys = [int(y) for y in sys.argv[2].split(",")]
    vp = "desktop"
    settle = 4.0
    for a in sys.argv[3:]:
        if a.startswith("--vp="): vp = a.split("=")[1]
        if a.startswith("--settle="): settle = float(a.split("=")[1])
    asyncio.run(probe(route, ys, vp, settle))

main()
