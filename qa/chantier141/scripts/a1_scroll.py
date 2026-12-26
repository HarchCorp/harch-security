#!/usr/bin/env python3
"""a1_scroll.py — load route at mobile, scroll through page slowly (triggering
reveal animations), then screenshot target element(s) after dwell.
Usage: a1_scroll.py <route> <selector-or-pageY> [outname]
"""
import sys, asyncio
ROUTE = sys.argv[1]
TARGET = sys.argv[2]  # css selector
OUT = sys.argv[3] if len(sys.argv) > 3 else "/tmp/a1_scroll.png"
BASE = "https://harchsecurity.tech"

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True)
        ctx = await b.new_context(viewport={"width":390,"height":844}, is_mobile=True, has_touch=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        pg = await ctx.new_page()
        await pg.goto(BASE + ROUTE, wait_until="networkidle", timeout=45000)
        await pg.wait_for_timeout(1500)
        # scroll through the whole page slowly to trigger all reveals
        total = await pg.evaluate("document.documentElement.scrollHeight")
        y = 0
        while y < total:
            await pg.evaluate(f"window.scrollTo(0,{y})")
            await pg.wait_for_timeout(350)
            y += 700
        await pg.evaluate("window.scrollTo(0,0)")
        await pg.wait_for_timeout(800)
        # find target element and scroll to it, dwell, screenshot
        el = await pg.query_selector(TARGET)
        if el:
            await el.scroll_into_view_if_needed()
            await pg.wait_for_timeout(2500)  # allow draw-in animations to finish
            await el.screenshot(path=OUT)
            print(f"element shot -> {OUT}")
        else:
            print("selector not found")
        await b.close()

asyncio.run(main())
