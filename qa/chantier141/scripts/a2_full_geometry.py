#!/usr/bin/env python3
"""A2 full-page geometry sweep: h141 GEOMETRY_JS at every scroll step per route.
Saves evidence/A2/geometry/<base>.geo.json. Local playwright, no API quota.
Usage: python3 a2_full_geometry.py [--vp desktop] [routes...]
"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h141

ROOT = h141.ROOT
EV = h141.EV
VIEWPORTS = h141.VIEWPORTS
GEOMETRY_JS = h141.GEOMETRY_JS

ROUTES = ["/", "/solutions", "/solutions/startups", "/solutions/security-teams",
          "/solutions/enterprise", "/solutions/engineering-teams", "/about", "/contact",
          "/security", "/report"]

async def sweep(route, vp="desktop"):
    from playwright.async_api import async_playwright
    outdir = f"{EV}/A2/geometry"
    os.makedirs(outdir, exist_ok=True)
    base = h141.slug(route, vp)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx, page = await h141.new_page(browser, vp)
        meta = await h141.load(page, route, 2.5)
        total = await page.evaluate("document.documentElement.scrollHeight")
        vh = VIEWPORTS[vp][1]
        seen = {}
        y = 0
        while y <= total:
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(350)
            for iss in await page.evaluate(GEOMETRY_JS):
                key = json.dumps(iss, sort_keys=True)[:140]
                seen.setdefault(key, {**iss, "at_scrollY": y})
            y += int(vh * 0.8)
        # final pass at rest position 0 to be safe
        await ctx.close(); await browser.close()
    issues = list(seen.values())
    out = {"route": route, "viewport": vp, "status": meta["status"],
           "doc_h": total, "n_issues": len(issues), "issues": issues}
    with open(f"{outdir}/{base}.geo.json", "w") as f:
        json.dump(out, f, indent=1)
    from collections import Counter
    kinds = Counter(i["kind"] for i in issues)
    print(f"{route:32} status={meta['status']} doc_h={total} issues={len(issues)} {dict(kinds)}")

async def main():
    vp = "desktop"
    routes = ROUTES
    for a in sys.argv[1:]:
        if a.startswith("--vp="):
            vp = a.split("=")[1]
        else:
            routes = [a if a.startswith("/") else "/" + a]
    for r in routes:
        await sweep(r, vp)

asyncio.run(main())
