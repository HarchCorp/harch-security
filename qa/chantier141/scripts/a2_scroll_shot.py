#!/usr/bin/env python3
"""A2 probe: scroll through the page like a user (trigger IntersectionObserver
reveals), then screenshot a named section or the full page."""
import asyncio, sys, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"

async def main():
    route = sys.argv[1]
    vp = {"width": 1440, "height": 900}
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/A2-scrolled.png"
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport=vp)
        await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        total = await page.evaluate("document.documentElement.scrollHeight")
        y = 0
        while y < total:
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(600)
            y += 700
        await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        await page.wait_for_timeout(1200)
        await page.evaluate("window.scrollTo(0, 0)")
        await page.wait_for_timeout(800)
        await page.screenshot(path=out, full_page=True)
        print(f"scrolled full-page shot -> {out} (doc {total}px)")
        await browser.close()

asyncio.run(main())
