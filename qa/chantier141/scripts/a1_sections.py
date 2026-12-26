#!/usr/bin/env python3
"""A1 — per-section screenshots (robust): scroll to each section, screenshot element by index.
Usage: a1_sections.py ROUTE VP TAG   (route like /platform)
"""
import asyncio, json, sys
sys.path.insert(0, "qa/chantier141/scripts")
from h141 import BASE, EV, VIEWPORTS, slug, load, new_page, SECTION_JS

async def main(route, vp, tag):
    from playwright.async_api import async_playwright
    outdir = f"{EV}/{tag}"
    import os; os.makedirs(outdir, exist_ok=True)
    base = slug(route, vp)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx, page = await new_page(browser, vp)
        meta = await load(page, route, 3.0)
        await page.screenshot(path=f"{outdir}/{base}.viewport.png")
        await page.screenshot(path=f"{outdir}/{base}.full.png", full_page=True)
        sections = await page.evaluate(SECTION_JS)
        for s in sections:
            try:
                # scroll the section into view first (animations/reveal)
                await page.evaluate("(y) => window.scrollTo(0, Math.max(0, y - 20))", s["y"])
                await page.wait_for_timeout(500)
                el = await page.evaluate_handle(
                    "(i) => { const main = document.querySelector('main') || document.body;"
                    " const secs = Array.from(main.querySelectorAll('section, footer > section, [data-qa-section]'));"
                    " return secs[i] || null; }", s["i"])
                if el:
                    await el.scroll_into_view_if_needed()
                    await page.wait_for_timeout(250)
                    await el.screenshot(path=f"{outdir}/{base}.s{s['i']:02d}.png")
            except Exception as e:
                print(f"  section {s['i']} shot failed: {type(e).__name__} {str(e)[:120]}")
        geometry = await page.evaluate("() => window.scrollTo(0,0)") 
        doc = await page.evaluate("() => ({h: document.documentElement.scrollHeight, w: document.scrollingElement.scrollWidth, title: document.title})")
        await ctx.close(); await browser.close()
    print(f"captured {route} @{vp} status={meta['status']} sections={len(sections)} -> {outdir}/{base}.s*.png")
    return 0

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3]))
