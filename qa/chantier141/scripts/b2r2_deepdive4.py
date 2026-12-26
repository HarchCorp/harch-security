#!/usr/bin/env python3
"""B2r deep-dive #4:
 E. The state buttons that time out or don't flip: are they hidden (mobile-only),
    covered, or visible-dead? (mockup internal controls)
 F. black-box setup wizard: locate it properly (looser matching), verify steps.
 G. White-box Trace tab: can keyboard user reach tabs? (tabindex order check)
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"

BTN_DETAIL_JS = r"""(() => {
  const btns = Array.from(document.querySelectorAll('button[aria-pressed], button[aria-expanded]'));
  return btns.map((b, i) => {
    const r = b.getBoundingClientRect();
    const cs = getComputedStyle(b);
    const cx = r.x + r.width / 2, cy = r.y + r.height / 2;
    let top = null;
    if (r.width > 0 && r.height > 0 && cy < innerHeight && cy >= 0) {
      const e = document.elementFromPoint(cx, cy);
      top = e === b ? 'self' : (e ? e.tagName.toLowerCase() + '.' + (e.className || '').toString().slice(0, 36) : 'null');
    }
    return {i, text: (b.textContent || '').trim().slice(0, 30),
      visible: cs.display !== 'none' && cs.visibility !== 'hidden' && r.width > 0 && r.height > 0,
      inViewport: r.top >= 0 && r.bottom <= innerHeight,
      cls: (b.className || '').toString().slice(0, 60),
      aria_exp: b.getAttribute('aria-expanded'), aria_prs: b.getAttribute('aria-pressed'),
      topmost: top, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
      closestMock: !!b.closest('[class*=night], [class*=mock], [class*=overflow-hidden]')};
  });
})()"""

WIZARD2_JS = r"""(() => {
  const btns = Array.from(document.querySelectorAll('main button')).filter(b =>
    /next/i.test(b.textContent || '') || /back/i.test(b.textContent || ''));
  if (!btns.length) return null;
  const sec = btns[0].closest('section');
  const all = Array.from(sec.querySelectorAll('button')).map(b => {
    const r = b.getBoundingClientRect();
    return {t: (b.textContent || '').trim().slice(0, 24), aria_exp: b.getAttribute('aria-expanded'),
            aria_dis: b.getAttribute('aria-disabled'), dis: b.disabled, x: Math.round(r.x), y: Math.round(r.y)};
  });
  const nums = Array.from(sec.querySelectorAll('*')).filter(el => {
    const t = (el.textContent || '').trim();
    return /^0[1-9]$/.test(t) && el.children.length === 0;
  }).map(el => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return {t: (el.textContent || '').trim(), x: Math.round(r.x), y: Math.round(r.y), opacity: cs.opacity, cls: (el.className||'').toString().slice(0,40)};
  });
  return {buttons: all, stepMarkers: nums.slice(0, 10), secText: sec.innerText.split('\n').slice(0, 8).join(' | ').slice(0, 260)};
})()"""


async def main():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # E. button detail on routes with interesting state buttons
        out["E_btn_detail"] = {}
        for route in ["/", "/platform", "/platform/black-box", "/report", "/how-it-works", "/solutions/enterprise"]:
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(2000)
            out["E_btn_detail"][route] = await page.evaluate(BTN_DETAIL_JS)
            await ctx.close()

        # E2. 'Came back 01' ledger button on / — real click test while visible
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        came = await page.evaluate(BTN_DETAIL_JS)
        cb = next((b for b in came if b["text"].startswith("Came back")), None)
        if cb:
            # scroll into view then real mouse click at its center
            el = page.locator(f"button[aria-expanded], button[aria-pressed] >> nth={cb['i']}")
            try:
                await el.scroll_into_view_if_needed(timeout=3000)
                await page.wait_for_timeout(1000)  # let reveal finish
                box = await el.bounding_box()
                before = await el.get_attribute("aria-expanded")
                await page.mouse.click(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
                await page.wait_for_timeout(400)
                after = await el.get_attribute("aria-expanded")
                out["E2_cameback_click"] = {"before": before, "after": after, "box": {k: round(v) for k, v in box.items()}}
            except Exception as e:
                out["E2_cameback_click"] = {"error": str(e)[:150]}
        await ctx.close()

        # F. wizard proper
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/black-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        out["F_wizard_dom"] = await page.evaluate(WIZARD2_JS)
        nxt = page.locator("button", has_text="Next").first
        states = []
        for i in range(7):
            dom = await page.evaluate(WIZARD2_JS)
            states.append({"markers": (dom or {}).get("stepMarkers"), "head": (dom or {}).get("secText", "")[:100]})
            if not await nxt.count():
                states.append({"next_gone": True})
                break
            try:
                await nxt.scroll_into_view_if_needed(timeout=2000)
                await page.wait_for_timeout(900)
                await nxt.click(timeout=4000)
                await page.wait_for_timeout(500)
            except Exception as e:
                states.append({"click_error": str(e)[:100]})
                break
        out["F_wizard_states"] = states
        await page.screenshot(path=f"{OUT}/platform-black-box.wizard-cycle.png")
        await ctx.close()

        # G. white-box tabs keyboard reachability
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/white-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        g = await page.evaluate(r"""(() => {
          const tabs = Array.from(document.querySelectorAll('[role=tab]')).slice(0, 2);
          return tabs.map(t => ({t: (t.textContent||'').trim().slice(0,10), tabindex: t.tabIndex,
            rect: (() => { const r = t.getBoundingClientRect(); return [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)]; })()}));
        })()""")
        out["G_wb_tabs"] = g
        # tab to the Report tab from page start, count how many Tabs needed
        await page.evaluate("window.scrollTo(0,0)")
        found = None
        for i in range(60):
            await page.keyboard.press("Tab")
            await page.wait_for_timeout(60)
            is_tab = await page.evaluate("() => { const a = document.activeElement; return a && a.getAttribute && a.getAttribute('role') === 'tab' }")
            if is_tab:
                found = await page.evaluate("() => { const a = document.activeElement; return {tabsPressed: null, text: (a.textContent||'').trim().slice(0,12)} }")
                break
        out["G_tab_reached_after_n_tabs"] = found if found else "not reached in 60 tabs"
        await ctx.close()
        await browser.close()

    with open(f"{OUT}/deepdive4.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:6000])

asyncio.run(main())
