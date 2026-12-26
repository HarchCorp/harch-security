#!/usr/bin/env python3
"""B2r deep-dive #2 — unresolved leads from the full audit.

Leads:
 L1 home dropdown: does Enter on trigger navigate (explaining hero probe loss)?
 L2 home dropdown first-hover reliability (round-1 also saw one miss).
 L3 white-box mtab Report3/Trace: full click error, real mouse.click at coords,
     is-in overlay geometry, pointer-events.
 L4 Solution tab (white-box y~3184, how-it-works): does click select it? panel change?
 L5 black-box setup wizard: real step indicators (find DOM structure, click Next x3).
 L6 hero console show-more on a fresh home page.
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"

MENUSTATE_JS = r"""(() => {
  for (const li of document.querySelectorAll('nav[aria-label="Primary"] ul > li')) {
    const panel = li.querySelector('div.absolute');
    if (panel && panel.getBoundingClientRect().height > 40) return {open: true, group: (li.querySelector('a[aria-haspopup]')||{}).textContent};
  }
  return {open: false};
})()"""


async def main():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # ---------- L1 + L2: home dropdown behavior ----------
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        trig = page.locator("nav[aria-label='Primary'] a[aria-haspopup]:has-text('Platform')").first
        await trig.focus()
        await page.wait_for_timeout(200)
        await page.keyboard.press("Enter")
        await page.wait_for_timeout(300)
        out["L1_enter_url_after_300ms"] = page.url
        st = await page.evaluate(MENUSTATE_JS)
        out["L1_menu_open_at_300ms"] = st
        await page.wait_for_timeout(1200)
        out["L1_enter_url_after_1500ms"] = page.url
        out["L1_menu_open_at_1500ms"] = await page.evaluate(MENUSTATE_JS)
        await ctx.close()

        # L2: first-hover reliability across 4 fresh loads
        out["L2_first_hover"] = []
        for i in range(4):
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(2500)
            trig = page.locator("nav[aria-label='Primary'] a[aria-haspopup]:has-text('Platform')").first
            await trig.hover()
            await page.wait_for_timeout(700)
            st = await page.evaluate(MENUSTATE_JS)
            out["L2_first_hover"].append({"run": i + 1, "open": st.get("open"), "group": st.get("group")})
            await ctx.close()

        # ---------- L6: hero console show-more on fresh home ----------
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        more = page.locator("button:has-text('show 1 more')")
        h = {"found": await more.count()}
        if await more.count():
            await more.first.scroll_into_view_if_needed(timeout=3000)
            before = await page.evaluate("() => { const b = Array.from(document.querySelectorAll('button')).find(x => /show 1 more/i.test(x.textContent||'')); return b ? b.getAttribute('aria-expanded') : null }")
            await more.first.click()
            await page.wait_for_timeout(400)
            after = await page.evaluate("() => { const b = Array.from(document.querySelectorAll('button')).find(x => /show 1 more|hide/i.test(x.textContent||'')); return b ? b.getAttribute('aria-expanded') + '|' + (b.textContent||'').trim().slice(0,20) : 'gone' }")
            h.update({"before": before, "after": after, "extra_run_visible": await page.evaluate("() => document.body.innerText.includes('api-gateway')")})
            await page.screenshot(path=f"{OUT}/home.hero-toggle-after.png")
        out["L6_show_more"] = h
        await ctx.close()

        # ---------- L3: white-box Report3/Trace tabs ----------
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/white-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        t0 = page.locator("[role=tab] >> nth=0")
        try:
            await t0.scroll_into_view_if_needed(timeout=3000)
        except Exception as e:
            out["L3_scroll_err"] = str(e)[:100]
        try:
            await t0.click(timeout=4000)
            out["L3_pw_click"] = "ok"
        except Exception as e:
            out["L3_pw_click"] = str(e)[:700]
        # geometry of is-in overlay vs tab row
        out["L3_geometry"] = await page.evaluate(r"""(() => {
          const tabs = Array.from(document.querySelectorAll('[role=tab]')).slice(0, 2);
          const tabRects = tabs.map(t => { const r = t.getBoundingClientRect();
            return {t: (t.textContent||'').trim().slice(0,10), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}; });
          const overlays = [];
          for (const el of document.querySelectorAll('div.is-in')) {
            const r = el.getBoundingClientRect();
            if (r.height > 4) {
              overlays.push({cls: (el.className||'').toString().slice(0,60),
                x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
                pe: getComputedStyle(el).pointerEvents, pos: getComputedStyle(el).position,
                text: (el.textContent || '').trim().slice(0, 40)});
            }
          }
          const cx = tabRects[0].x + tabRects[0].w / 2, cy = tabRects[0].y + tabRects[0].h / 2;
          const topEl = document.elementFromPoint(cx, cy);
          return {tabRects, overlays: overlays.slice(0, 6), topAtTab0Center: topEl ? {tag: topEl.tagName.toLowerCase(), cls: (topEl.className||'').toString().slice(0,50), text: (topEl.textContent||'').trim().slice(0,40)} : null};
        })()""")
        # real mouse click at the Trace tab coordinates
        trace = page.locator("[role=tab] >> nth=1")
        r = await trace.bounding_box()
        if r:
            before_sel = await page.evaluate("() => document.querySelectorAll('[role=tab]')[1].getAttribute('aria-selected')")
            before_txt = await page.evaluate("() => document.querySelector('main').innerText.slice(0, 400)")
            await page.mouse.click(r["x"] + r["width"] / 2, r["y"] + r["height"] / 2)
            await page.wait_for_timeout(400)
            after_sel = await page.evaluate("() => document.querySelectorAll('[role=tab]')[1].getAttribute('aria-selected')")
            after_txt = await page.evaluate("() => document.querySelector('main').innerText.slice(0, 400)")
            out["L3_mouse_click_trace"] = {"before_sel": before_sel, "after_sel": after_sel,
                                           "content_changed": before_txt != after_txt}
            await page.screenshot(path=f"{OUT}/platform-white-box.mouseclick-trace.png")

        # ---------- L4: Solution tab on white-box and how-it-works ----------
        sol = page.locator("[role=tab]", has_text="Solution")
        if await sol.count():
            r = await sol.first.bounding_box()
            if r:
                before_sel = await sol.first.get_attribute("aria-selected")
                await sol.first.scroll_into_view_if_needed(timeout=3000)
                # click via playwright (real events)
                try:
                    await sol.first.click(timeout=4000)
                    await page.wait_for_timeout(400)
                    after_sel = await sol.first.get_attribute("aria-selected")
                    out["L4_whitebox_solution"] = {"before": before_sel, "after": after_sel}
                except Exception as e:
                    out["L4_whitebox_solution"] = {"error": str(e)[:150]}
        await ctx.close()

        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/how-it-works", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        sol = page.locator("[role=tab]", has_text="Solution").first
        if await sol.count():
            before_sel = await sol.get_attribute("aria-selected")
            before_panel = await page.evaluate("() => { const t = document.querySelector('[role=tab][aria-controls]'); const p = document.getElementById(t.getAttribute('aria-controls')); return p ? p.innerText.slice(0, 200) : null }")
            await sol.scroll_into_view_if_needed(timeout=3000)
            try:
                await sol.click(timeout=4000)
                await page.wait_for_timeout(500)
                after_sel = await sol.get_attribute("aria-selected")
                after_panel = await page.evaluate("() => { const t = document.querySelector('[role=tab][aria-controls]'); const p = document.getElementById(t.getAttribute('aria-controls')); return p ? p.innerText.slice(0, 200) : null }")
                # also re-query all tabs' selected state
                allsel = await page.evaluate("() => Array.from(document.querySelectorAll('[role=tab]')).map(t => ({t: (t.textContent||'').trim().slice(0,14), s: t.getAttribute('aria-selected')}))")
                out["L4_hiw_solution"] = {"before": before_sel, "after": after_sel,
                                          "panel_changed": before_panel != after_panel, "all_tabs": allsel}
                await page.screenshot(path=f"{OUT}/how-it-works.solution-clicked.png")
            except Exception as e:
                out["L4_hiw_solution"] = {"error": str(e)[:150]}
        await ctx.close()

        # ---------- L5: black-box setup wizard structure ----------
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/black-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        w = {}
        w["dom"] = await page.evaluate(r"""(() => {
          // find the wizard: buttons Next/Back and step markers
          const btns = Array.from(document.querySelectorAll('main button')).filter(b => /next|back|continue/i.test(b.textContent || ''));
          if (!btns.length) return null;
          const host = btns[0].closest('section, div[class*=wizard], div[class*=grid]');
          const sec = btns[0].closest('section');
          return {nBtns: btns.length, sectionText: sec ? sec.innerText.slice(0, 300) : null,
                  stepText: sec ? (sec.innerText.match(/step \d[^\\n]*/i) || [null])[0] : null};
        })()""")
        nxt = page.locator("button:has-text('Next')").first
        if await nxt.count():
            await nxt.scroll_into_view_if_needed(timeout=3000)
            await page.screenshot(path=f"{OUT}/platform-black-box.wizard1.png")
            states = []
            for i in range(4):
                st = await page.evaluate(r"""() => {
                  const sec = Array.from(document.querySelectorAll('main section')).find(s => /next/i.test(s.innerText) && /back/i.test(s.innerText));
                  return sec ? (sec.innerText.match(/step \d of \d/i) || sec.innerText.match(/0\d\s*\/\s*\d\d/) || [null])[0] : null;
                }""")
                states.append(st)
                try:
                    await nxt.click(timeout=4000)
                    await page.wait_for_timeout(450)
                except Exception as e:
                    states.append("clickerr " + str(e)[:60])
                    break
            await page.screenshot(path=f"{OUT}/platform-black-box.wizard-final.png")
            w["step_states"] = states
            back = page.locator("button:has-text('Back')").first
            if await back.count():
                await back.click()
                await page.wait_for_timeout(400)
                w["back_after_next"] = await page.evaluate(r"""() => {
                  const sec = Array.from(document.querySelectorAll('main section')).find(s => /next/i.test(s.innerText) && /back/i.test(s.innerText));
                  return sec ? (sec.innerText.match(/step \d of \d/i) || [null])[0] : null;
                }""")
        out["L5_wizard"] = w
        await ctx.close()
        await browser.close()

    with open(f"{OUT}/deepdive2.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:7000])

asyncio.run(main())
