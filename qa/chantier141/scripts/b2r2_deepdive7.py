#!/usr/bin/env python3
"""B2r deep-dive #7 — precise probes:
 H. /report active finding switch via prev/next nav (F-00x ids).
 I. black-box 'Walk one run' numbered steps 01-03: what changes on click?
 J. black-box setup wizard: capture the wizard PANEL text (near Next: Access →)
    before/after Next/Back clicks (the four steps: Scope/Access/Rules/Check).
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"

ACTIVE_FINDING_JS = r"""(() => {
  // the active finding in the reader: aria-selected tab or highlighted card
  const tabs = Array.from(document.querySelectorAll('[role=tab], button')).filter(b => /F-00\d/.test(b.textContent || ''));
  const active = tabs.find(b => (b.getAttribute('aria-selected') || b.getAttribute('aria-current') || /active|acid|is-on/i.test(b.className || '')));
  const cards = Array.from(document.querySelectorAll('main h3, main [class*=finding], main article')).filter(e => /F-00\d/.test(e.textContent || ''));
  const sec = Array.from(document.querySelectorAll('main section')).find(s => /five case files/i.test(s.innerText || ''));
  return {nTabs: tabs.length, firstTabText: tabs.length ? tabs[0].textContent.trim().slice(0, 30) : null,
          activeTab: active ? active.textContent.trim().slice(0, 30) : null,
          secHead: sec ? sec.innerText.slice(0, 150) : null};
})()"""

WALK_JS = r"""(sel) => {
  const secs = Array.from(document.querySelectorAll('main section'));
  const sec = secs.find(s => /walk one run/i.test(s.innerText || ''));
  if (!sec) return null;
  return {len: sec.innerText.length, txt: sec.innerText.slice(0, 700)};
}"""

WIZ_PANEL_JS = r"""(() => {
  const btn = Array.from(document.querySelectorAll('main button')).find(b => /^next:/i.test((b.textContent || '').trim()));
  if (!btn) return null;
  // wizard panel = the nearest ancestor card that contains the step chips
  let host = btn.parentElement;
  for (let k = 0; k < 8 && host; k++) {
    if (/0[1-4]/.test(host.textContent || '') && host.querySelectorAll('button').length <= 6) break;
    host = host.parentElement;
  }
  const r = host ? host.getBoundingClientRect() : null;
  return {hostCls: host ? (host.className || '').toString().slice(0, 60) : null,
          txt: host ? host.innerText.slice(0, 500) : null,
          rect: r ? [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)] : null};
})()"""


async def main():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # H. report active finding
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/report", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        h = {}
        h["initial"] = await page.evaluate(ACTIVE_FINDING_JS)
        # click the first 'next →' button
        nb = page.locator("button", has_text="next →").first
        if await nb.count():
            await nb.scroll_into_view_if_needed(timeout=3000)
            await page.wait_for_timeout(900)
            h["before_click"] = await page.evaluate(ACTIVE_FINDING_JS)
            await nb.click(timeout=4000)
            await page.wait_for_timeout(800)
            h["after_next"] = await page.evaluate(ACTIVE_FINDING_JS)
            await page.screenshot(path=f"{OUT}/report.after-next.png")
            pb = page.locator("button", has_text="← previous").first
            if await pb.count():
                await pb.scroll_into_view_if_needed(timeout=3000)
                await pb.click(timeout=4000)
                await page.wait_for_timeout(800)
                h["after_prev"] = await page.evaluate(ACTIVE_FINDING_JS)
        out["H_report"] = h
        await ctx.close()

        # I. walk one run steps
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/black-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        i = {}
        i["before"] = await page.evaluate(WALK_JS, None)
        btns = await page.evaluate(r"""() => Array.from(document.querySelectorAll('main button'))
            .map((b, idx) => ({idx, t: (b.textContent||'').trim().slice(0, 24)}))
            .filter(x => /^0\d/.test(x.t))""")
        i["step_buttons"] = btns
        if len(btns) >= 2:
            el = page.locator(f"main button >> nth={btns[1]['idx']}")
            await el.scroll_into_view_if_needed(timeout=3000)
            await page.wait_for_timeout(1000)
            await el.click(timeout=4000)
            await page.wait_for_timeout(700)
            i["after_click_02"] = await page.evaluate(WALK_JS, None)
            # class/current state of each step button
            i["step_states"] = await page.evaluate(r"""() => Array.from(document.querySelectorAll('main button'))
                .filter(b => /^0\d/.test((b.textContent||'').trim()))
                .map(b => ({t: (b.textContent||'').trim().slice(0,24), cls: (b.className||'').toString().slice(0,70),
                            ariaCurrent: b.getAttribute('aria-current')}))""")
            await page.screenshot(path=f"{OUT}/platform-black-box.walk-step02.png")
        out["I_walk"] = i

        # J. wizard panel text
        j = {}
        j["panel0"] = await page.evaluate(WIZ_PANEL_JS)
        nb = page.locator("button", has_text="Next:")
        if await nb.count():
            await nb.first.scroll_into_view_if_needed(timeout=3000)
            await page.wait_for_timeout(1000)
            await nb.first.click(timeout=4000)
            await page.wait_for_timeout(800)
            j["panel_after_next1"] = await page.evaluate(WIZ_PANEL_JS)
            await page.screenshot(path=f"{OUT}/platform-black-box.wiz-next1.png")
            if await nb.count():
                await nb.first.click(timeout=4000)
                await page.wait_for_timeout(800)
                j["panel_after_next2"] = await page.evaluate(WIZ_PANEL_JS)
                await page.screenshot(path=f"{OUT}/platform-black-box.wiz-next2.png")
            back = page.locator("button", has_text="← Back")
            if await back.count():
                await back.first.click(timeout=4000)
                await page.wait_for_timeout(800)
                j["panel_after_back"] = await page.evaluate(WIZ_PANEL_JS)
        out["J_wizard"] = j
        await ctx.close()
        await browser.close()

    with open(f"{OUT}/deepdive7.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:5000])

asyncio.run(main())
