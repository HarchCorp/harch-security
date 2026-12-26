#!/usr/bin/env python3
"""A3r probe: crop h1 element screenshots for visual balance verification."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
VPS = {"tablet": (768, 1024), "laptop": (1280, 800)}
ROUTES = ["/guides/cloud-attack-paths", "/guides/choosing-an-ai-pentest-vendor",
           "/writing/anatomy-of-an-idor", "/writing/dependency-confusion",
           "/writing/ssrf-the-door-to-your-cloud", "/legal/privacy"]
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/A3r"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp in ("laptop", "tablet"):
            for route in ROUTES:
                ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
                page = await ctx.new_page()
                await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
                await page.wait_for_timeout(1000)
                h1 = await page.query_selector("h1")
                name = route.strip("/").replace("/", "-") + f".h1.{vp}.png"
                if h1:
                    await h1.screenshot(path=f"{OUT}/{name}")
                    print("saved", name)
                await ctx.close()
        await browser.close()
asyncio.run(main())
