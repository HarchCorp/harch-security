#!/usr/bin/env python3
"""B2r deep-dive #3:
 A. state_buttons re-run (round-2 audit lost them to an arg bug).
 B. 'Solution' tab timing experiment (immediate click vs delayed) on /how-it-works.
 C. black-box setup wizard DOM + step transitions done properly.
 D. dead_styled buttons on code-review/agents/how-it-works: decorative or real?
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"

STATE_BTN_JS = r"""(() => Array.from(document.querySelectorAll('button[aria-pressed], button[aria-expanded]')).map((b, i) => {
  const r = b.getBoundingClientRect();
  return {i, text: (b.textContent || '').trim().slice(0, 34), pressed: b.getAttribute('aria-pressed'),
    expanded: b.getAttribute('aria-expanded'), x: Math.round(r.x), y: Math.round(r.y)};
}))()"""

WIZARD_JS = r"""(() => {
  // the wizard host: the section containing Next & Back buttons
  const btns = Array.from(document.querySelectorAll('main button')).filter(b => /^(next|back)$/i.test((b.textContent || '').trim()));
  if (!btns.length) return null;
  const sec = btns[0].closest('section');
  const txt = sec ? sec.innerText : '';
  // step indicator candidates
  const steps = Array.from(sec ? sec.querySelectorAll('*') : []).filter(el => {
    const t = (el.textContent || '').trim();
    return /^0\d$/.test(t) || /^step \d/i.test(t) || /^\d\s*\/\s*\d+$/.test(t);
  }).map(el => ({t: (el.textContent || '').trim().slice(0, 12), cls: (el.className || '').toString().slice(0, 40),
                 'aria-current': el.getAttribute('aria-current'), 'aria-selected': el.getAttribute('aria-selected')}));
  return {nNextBack: btns.length, steps: steps.slice(0, 12),
          wizardTextHead: txt.split('\n').slice(0, 6).join(' | ').slice(0, 200)};
})()"""

DEADSTYLED_JS = r"""(() => {
  const out = [];
  for (const el of document.querySelectorAll('[class*="btn"], [class*="Btn"]')) {
    const tag = el.tagName.toLowerCase();
    const role = el.getAttribute('role');
    if (tag === 'a' || tag === 'button' || role === 'button') continue;
    const r = el.getBoundingClientRect();
    if (r.width < 30 || r.height < 8) continue;
    const cs = getComputedStyle(el);
    out.push({tag, text: (el.textContent || '').trim().slice(0, 34), x: Math.round(r.x), y: Math.round(r.y),
      cursor: cs.cursor, pe: cs.pointerEvents,
      insideMock: !!el.closest('[class*=night], [class*=overflow-hidden]')});
  }
  return out.slice(0, 20);
})()"""

ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box", "/platform/cloud",
          "/platform/code-review", "/platform/agents", "/solutions", "/solutions/enterprise",
          "/report", "/how-it-works"]


async def main():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # A. state buttons on all routes
        out["state_buttons"] = {}
        for route in ROUTES:
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(1800)
            btns = await page.evaluate(STATE_BTN_JS)
            res = {"count": len(btns), "results": []}
            for b in btns[:12]:
                el = page.locator(f"button[aria-pressed], button[aria-expanded] >> nth={b['i']}")
                try:
                    await el.scroll_into_view_if_needed(timeout=2000)
                except Exception:
                    pass
                before = b["pressed"] or b["expanded"]
                try:
                    await el.click(timeout=3000)
                    await page.wait_for_timeout(250)
                    after = (await el.get_attribute("aria-pressed")) or (await el.get_attribute("aria-expanded"))
                    res["results"].append({"t": b["text"], "before": before, "after": after, "flipped": str(before) != str(after)})
                except Exception as e:
                    res["results"].append({"t": b["text"], "error": str(e)[:60]})
            out["state_buttons"][route] = res
            await ctx.close()
            print("A statebtns", route, res["count"], [x for x in res["results"] if x.get("error") or not x.get("flipped")])

        # B. Solution tab timing experiment on /how-it-works
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/how-it-works", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2000)
        sol = page.locator("[role=tab]", has_text="Solution").first
        r = await sol.bounding_box()
        # immediate click after scroll
        await sol.scroll_into_view_if_needed(timeout=3000)
        await sol.click(timeout=4000)
        await page.wait_for_timeout(300)
        out["B_immediate_click"] = await sol.get_attribute("aria-selected")
        await ctx.close()
        for delay in (0, 1200):
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto(BASE + "/how-it-works", wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(2000)
            sol = page.locator("[role=tab]", has_text="Solution").first
            await sol.scroll_into_view_if_needed(timeout=3000)
            if delay:
                await page.wait_for_timeout(delay)
            await sol.click(timeout=4000)
            await page.wait_for_timeout(400)
            out[f"B_delay{delay}_click"] = await sol.get_attribute("aria-selected")
            # what's on top at tab center
            top = await page.evaluate("""() => {
              const t = Array.from(document.querySelectorAll('[role=tab]')).find(x => /Solution/.test(x.textContent||''));
              if (!t) return null;
              const r = t.getBoundingClientRect();
              const e = document.elementFromPoint(r.x + r.width/2, r.y + r.height/2);
              return e === t ? 'self' : (e ? e.tagName + '.' + (e.className||'').toString().slice(0, 40) : 'null');
            }""")
            out[f"B_delay{delay}_topmost"] = top
            await ctx.close()

        # C. wizard done properly
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/black-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        out["C_wizard_dom"] = await page.evaluate(WIZARD_JS)
        states = []
        nxt = page.locator("button:has-text('Next')").first
        for i in range(6):
            dom = await page.evaluate(WIZARD_JS)
            states.append({"steps": dom["steps"] if dom else None, "head": (dom or {}).get("wizardTextHead", "")[:80]})
            if not await nxt.count():
                states.append({"next_gone": True})
                break
            try:
                await nxt.scroll_into_view_if_needed(timeout=2000)
                await nxt.click(timeout=4000)
                await page.wait_for_timeout(500)
            except Exception as e:
                states.append({"click_error": str(e)[:80]})
                break
        out["C_wizard_states"] = states
        await page.screenshot(path=f"{OUT}/platform-black-box.wizard-cycle.png")
        await ctx.close()

        # D. dead-styled buttons detail on 3 routes
        out["D_deadstyled"] = {}
        for route in ["/platform/code-review", "/platform/agents", "/how-it-works"]:
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(1800)
            out["D_deadstyled"][route] = await page.evaluate(DEADSTYLED_JS)
            await ctx.close()
        await browser.close()

    with open(f"{OUT}/deepdive3.json", "w") as f:
        json.dump(out, f, indent=1)
    print("WROTE deepdive3.json")

asyncio.run(main())
