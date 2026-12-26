#!/usr/bin/env python3
"""B2 white-box tab overlay diagnostic — elementsFromPoint walk."""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2"
VP = VIEWPORTS["desktop"]


async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": VP[0], "height": VP[1]})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/white-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        await page.evaluate("window.scrollTo(0, 380)")
        await page.wait_for_timeout(800)
        diag = await page.evaluate("""() => {
          const tab = document.querySelectorAll('[role=tab]')[0];
          const r = tab.getBoundingClientRect();
          const cx = r.left + r.width/2, cy = r.top + r.height/2;
          const stack = document.elementsFromPoint(cx, cy);
          const first = stack[0];
          const rel = [];
          for (const el of stack.slice(0, 6)) {
            const er = el.getBoundingClientRect();
            rel.push({tag: el.tagName.toLowerCase(), cls: (el.className || '').toString().slice(0, 70),
              rect: [Math.round(er.left), Math.round(er.top), Math.round(er.width), Math.round(er.height)],
              pointerEvents: getComputedStyle(el).pointerEvents,
              position: getComputedStyle(el).position, zIndex: getComputedStyle(el).zIndex,
              is_tab_ancestor: tab.contains(el) ? 'no-desc' : (el.contains(tab) ? 'ancestor-of-tab' : 'unrelated'),
              text: (el.textContent || '').trim().slice(0, 26)});
          }
          return {tab_rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
                  first_covers_tab: !first.contains(tab) && !tab.contains(first) ? 'COVERS' : 'ancestor/self',
                  stack: rel,
                  tab_role_aria: tab.getAttribute('role')};
        }""")
        print(json.dumps(diag, indent=1))
        with open(f"{OUT}/b2-whitebox-overlay.json", "w") as f:
            json.dump(diag, f, indent=1)
        await ctx.close(); await browser.close()

asyncio.run(main())
