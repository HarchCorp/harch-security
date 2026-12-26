#!/usr/bin/env python3
"""B2r deep-dive: white-box mtab buttons (Report3/Trace) and how-it-works tabs.

Questions:
 1. Is the white-box tab a real button (role=tab) and can a real mouse click
    land on it? What element sits on top at its center? Does js-click switch panels?
 2. On /how-it-works, does the 'Solution' tab switch aria-selected on click?
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"

WB_JS = r"""(() => {
  const tabs = Array.from(document.querySelectorAll('[role=tab]')).slice(0, 8);
  return tabs.map(t => {
    const r = t.getBoundingClientRect();
    const cx = r.x + r.width / 2, cy = r.y + r.height / 2;
    const top = document.elementFromPoint(cx, cy);
    const panels = Array.from(document.querySelectorAll('[role=tabpanel]'));
    return {text: (t.textContent || '').trim().slice(0, 20), cls: (t.className || '').toString().slice(0, 50),
      rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      ariaSelected: t.getAttribute('aria-selected'), tabIndex: t.tabIndex,
      topmostAtCenter: top ? top.tagName.toLowerCase() + '.' + (top.className || '').toString().slice(0, 40) : null,
      topmostIsSelf: top === t, topmostInside: top ? t.contains(top) : false,
      nPanels: panels.length,
      panelVisible: panels.map(p => {
        const pr = p.getBoundingClientRect();
        const cs = getComputedStyle(p);
        return {hidden: p.hidden, display: cs.display, h: Math.round(pr.height)};
      })};
  });
})()"""

HIW_JS = r"""(() => {
  const tabs = Array.from(document.querySelectorAll('[role=tab]'));
  return tabs.map(t => {
    const r = t.getBoundingClientRect();
    return {text: (t.textContent || '').trim().slice(0, 24), ariaSelected: t.getAttribute('aria-selected'),
      rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      cls: (t.className || '').toString().slice(0, 60)};
  });
})()"""


async def main():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        # WHITE-BOX
        await page.goto(BASE + "/platform/white-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        out["wb_tabs_initial"] = await page.evaluate(WB_JS)
        # try a physical-style click with position on first tab
        t0 = page.locator("[role=tab] >> nth=0")
        try:
            await t0.scroll_into_view_if_needed(timeout=3000)
        except Exception as e:
            out["wb_scroll_err"] = str(e)[:80]
        try:
            await t0.click(timeout=5000)
            out["wb_click0"] = "ok"
        except Exception as e:
            out["wb_click0"] = str(e)[:300]
        # dispatch real click via js (what a user's click would target)
        out["wb_js_click_result"] = await page.evaluate("""() => {
          const t = document.querySelectorAll('[role=tab]')[0];
          t.click();
          return t.getAttribute('aria-selected');
        }""")
        await page.wait_for_timeout(400)
        out["wb_after_js_click"] = await page.evaluate(WB_JS)
        await page.screenshot(path=f"{OUT}/platform-white-box.tabcheck.png")
        # keyboard activation on tab 1 (ArrowRight from tab 0)
        out["wb_keyboard"] = await page.evaluate("""() => {
          const t = document.querySelectorAll('[role=tab]')[0];
          t.focus();
          return document.activeElement === t;
        }""")
        await page.keyboard.press("ArrowRight")
        await page.wait_for_timeout(300)
        out["wb_after_arrow"] = await page.evaluate(WB_JS)
        # HOW IT WORKS
        await page.goto(BASE + "/how-it-works", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        out["hiw_tabs_initial"] = await page.evaluate(HIW_JS)
        for i in range(4):
            try:
                t = page.locator("[role=tab] >> nth=%d" % i)
                await t.scroll_into_view_if_needed(timeout=3000)
                await t.click(timeout=4000)
                await page.wait_for_timeout(350)
                sel = await t.get_attribute("aria-selected")
                out.setdefault("hiw_clicks", []).append({"i": i, "aria_selected_after": sel})
            except Exception as e:
                out.setdefault("hiw_clicks", []).append({"i": i, "error": str(e)[:100]})
        out["hiw_tabs_final"] = await page.evaluate(HIW_JS)
        await page.screenshot(path=f"{OUT}/how-it-works.tabcheck.png")
        await ctx.close(); await browser.close()
    with open(f"{OUT}/tabcheck.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:6000])

asyncio.run(main())
