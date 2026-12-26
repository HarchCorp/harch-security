#!/usr/bin/env python3
"""C2 probe v2 — scroll-reveal pages need real scrolling before capture.
cfg: route, label, docx, docy (region top-left in page coords), w, h.
Scrolls down progressively (triggers reveals), parks region at viewport y=40,
captures that viewport clip at 2x."""
import asyncio, json, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

async def main(cfg_path):
    cfgs = json.load(open(cfg_path))
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for cfg in cfgs:
            route, label = cfg["route"], cfg["label"]
            docx, docy = cfg["docx"], cfg["docy"]
            w, h = cfg.get("w", 900), cfg.get("h", 500)
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900},
                                            device_scale_factor=2)
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2000)
            scroll_to = max(0, docy - 40)
            cur = 0
            while cur < scroll_to:
                await page.evaluate(f"window.scrollTo(0, {cur})")
                await page.wait_for_timeout(90)
                cur += 800
            await page.evaluate(f"window.scrollTo(0, {scroll_to})")
            await page.wait_for_timeout(1400)
            clip_y = docy - scroll_to
            await page.screenshot(path=f"{OUT}/{label}.vp.png",
                                  clip={"x": docx, "y": clip_y, "width": w, "height": h})
            print(f"captured {route} :: {label} scroll={scroll_to} clip=({docx},{clip_y},{w},{h})")
            await ctx.close()
        await browser.close()

asyncio.run(main(sys.argv[1]))