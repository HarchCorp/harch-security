#!/usr/bin/env python3
"""A2 probe: dump DOM structure/text of a section by index on a route."""
import asyncio, sys, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"

async def main():
    route = sys.argv[1]
    idx = int(sys.argv[2])
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport={"width": 1440, "height": 900})
        await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(3000)
        out = await page.evaluate("""(idx) => {
            const main = document.querySelector('main') || document.body;
            const secs = Array.from(main.querySelectorAll('section, [data-qa-section]'));
            const s = secs[idx];
            if (!s) return null;
            const walk = (el, d) => {
                const r = el.getBoundingClientRect();
                const o = {tag: el.tagName.toLowerCase(), cls: (el.className||'').toString().slice(0,60),
                           x: Math.round(r.left), y: Math.round(r.top + scrollY), w: Math.round(r.width), h: Math.round(r.height), d};
                const kids = Array.from(el.children).slice(0, 30).map(c => walk(c, d+1));
                if (kids.length) o.kids = kids;
                const t = (el.textContent || '').trim();
                if (t && !el.children.length) o.text = t.slice(0, 120);
                return o;
            };
            return {heading: (s.querySelector('h1,h2,h3')||{}).textContent, tree: walk(s, 0)};
        }""", idx)
        print(json.dumps(out, indent=1)[:7000])
        await browser.close()

asyncio.run(main())
