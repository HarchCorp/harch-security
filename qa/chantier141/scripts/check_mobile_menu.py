#!/usr/bin/env python3
"""Verify mobile menu open/close behavior on production."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True,
                                        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        page = await ctx.new_page()
        await page.goto(BASE, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)

        # inventory buttons
        btns = await page.evaluate("""() => Array.from(document.querySelectorAll('button')).map((b,i) => {
            const r = b.getBoundingClientRect();
            return {i, label: b.getAttribute('aria-label') || b.getAttribute('aria-expanded') || b.textContent.trim().slice(0,24),
                    x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), visible: r.width>0&&r.height>0};
        })""")
        print("BUTTONS:", json.dumps(btns[:12], indent=1))

        # find burger-ish button
        burger_sel = "button[aria-label*='menu' i], button[aria-expanded], header button"
        b = await page.query_selector(burger_sel)
        if not b:
            print("NO BURGER FOUND"); return
        await b.click()
        await page.wait_for_timeout(800)
        state = await page.evaluate("""() => {
            const out = {nav: null, overlays: [], bodyLock: document.body.style.overflow};
            const nav = document.querySelector('nav');
            if (nav) { const cs = getComputedStyle(nav); const r = nav.getBoundingClientRect();
                out.nav = {display: cs.display, w: Math.round(r.width), h: Math.round(r.height), links: nav.querySelectorAll('a').length,
                           ariaExpanded: nav.getAttribute('aria-expanded')}; }
            for (const el of document.querySelectorAll('[class*=menu], [id*=menu], [role=dialog], [class*=drawer], [class*=mobile]')) {
                const cs = getComputedStyle(el); const r = el.getBoundingClientRect();
                if (r.width > 100 && r.height > 100) out.overlays.push({cls: (el.className||'').toString().slice(0,60), display: cs.display, w: Math.round(r.width), h: Math.round(r.height), links: el.querySelectorAll('a').length});
            }
            return out;
        }""")
        print("MENU-OPEN STATE:", json.dumps(state, indent=1))
        await page.screenshot(path="/tmp/menu-open.png")
        # try closing and re-open second time
        b2 = await page.query_selector(burger_sel)
        if b2:
            await b2.click()
            await page.wait_for_timeout(600)
        await page.screenshot(path="/tmp/menu-closed.png")
        print("screenshots: /tmp/menu-open.png /tmp/menu-closed.png")
        await ctx.close(); await browser.close()

asyncio.run(main())
