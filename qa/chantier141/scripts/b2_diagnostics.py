#!/usr/bin/env python3
"""B2 diagnostics — why do white-box tabs time out on click? elementFromPoint
cover test + force-click + state check. Plus hero console probe re-run on home."""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2"
VP = VIEWPORTS["desktop"]


async def main():
    from playwright.async_api import async_playwright
    report = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": VP[0], "height": VP[1]})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/white-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)

        # scroll to the Report tab (y=497 in doc coords)
        await page.evaluate("window.scrollTo(0, 380)")
        await page.wait_for_timeout(500)
        diag = await page.evaluate("""() => {
          const tabs = Array.from(document.querySelectorAll('[role=tab]'));
          const out = [];
          for (const t of tabs.slice(0, 2)) {
            const r = t.getBoundingClientRect();
            const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
            const top = document.elementFromPoint(cx, cy);
            out.push({text: (t.textContent || '').trim().slice(0, 12), rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
              topmost: top ? top.tagName.toLowerCase() + '.' + (top.className || '').toString().slice(0, 60) : null,
              topmost_is_tab_or_child: top ? t.contains(top) || top === t : false,
              tab_zindex: getComputedStyle(t).zIndex, tab_position: getComputedStyle(t).position,
              in_shadow: !!t.getRootNode().host});
          }
          return out;
        }""")
        report["whitebox_diag"] = diag
        # try force click via JS
        res = await page.evaluate("""() => {
          const t = document.querySelectorAll('[role=tab]')[0];
          const before = t.getAttribute('aria-selected');
          t.click();
          const after = t.getAttribute('aria-selected');
          return {before, after};
        }""")
        report["whitebox_tab0_js_click"] = res
        await page.wait_for_timeout(400)
        await page.screenshot(path=f"{OUT}/platform-white-box.tab-report-js.png")
        # playwright click with force
        try:
            await page.locator("[role=tab]").first.click(force=True, timeout=3000)
            await page.wait_for_timeout(400)
            report["whitebox_tab0_force_click"] = "ok, selected=" + str(await page.locator("[role=tab]").first.get_attribute("aria-selected"))
        except Exception as e:
            report["whitebox_tab0_force_click"] = str(e)[:150]
        # now the Trace tab via keyboard arrows: focus tab 0, ArrowRight
        try:
            await page.locator("[role=tab]").first.focus()
            await page.keyboard.press("ArrowRight")
            await page.wait_for_timeout(300)
            sel = await page.evaluate("() => document.querySelectorAll('[role=tab]')[1].getAttribute('aria-selected')")
            report["whitebox_tab_arrowright"] = {"tab1_selected": sel}
        except Exception as e:
            report["whitebox_tab_arrowright"] = str(e)[:120]

        # dump partial after white-box section too
        with open(f"{OUT}/b2-diagnostics.json", "w") as f:
            json.dump(report, f, indent=1)

        # ---------- hero console on home (fresh) ----------
        page2 = await ctx.new_page()
        await page2.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page2.wait_for_timeout(2500)
        h = {}
        more = page2.locator("button:has-text('show 1 more')").first
        cnt = await page2.locator("button:has-text('show 1 more')").count()
        h["show_more_count"] = cnt
        if cnt:
            await more.scroll_into_view_if_needed(timeout=5000)
            await page2.wait_for_timeout(400)
            await page2.screenshot(path=f"{OUT}/home.hero-before.png")
            before = await more.get_attribute("aria-expanded")
            await page2.wait_for_timeout(200)
            await more.click()
            await page2.wait_for_timeout(600)
            hide_cnt = await page2.locator("button:has-text('hide')").count()
            h["show_more"] = {"before": before, "label_changed_to_hide": hide_cnt > 0,
                              "extra_run_visible": await page2.evaluate("() => document.body.innerText.includes('api-gateway')")}
            await page2.screenshot(path=f"{OUT}/home.hero-toggle-after.png")
            with open(f"{OUT}/b2-diagnostics.json", "w") as f:
                json.dump(report, f, indent=1)
        h["sidebar_rows"] = await page2.evaluate("""() => {
          const rows = [];
          const sidebar = document.querySelector('main .night');
          for (const label of ['Kill chain', 'Findings', 'Cloud']) {
            const el = Array.from(document.querySelectorAll('div')).find(d => {
              const t = (d.textContent || '').trim();
              return t.startsWith(label) && d.children.length <= 2 && d.getBoundingClientRect().width > 20 && d.getBoundingClientRect().width < 200 && !d.querySelector('div');
            });
            if (el) rows.push({text: label, tag: el.tagName.toLowerCase(), clickable: !!el.closest('a,button,[role=button]'), cursor: getComputedStyle(el).cursor});
          }
          return rows;
        }""")
        h["banner_actions"] = await page2.evaluate("""() => {
          const out = [];
          for (const t of ['review and file', "don't offer again"]) {
            const els = Array.from(document.querySelectorAll('main span')).filter(s => (s.textContent || '').trim().toLowerCase() === t);
            for (const el of els) {
              const cs = getComputedStyle(el);
              out.push({text: t, tag: el.tagName.toLowerCase(), role: el.getAttribute('role'),
                cursor: cs.cursor, pointer_events: cs.pointerEvents,
                has_hover_class: el.className.toString().includes('hover')});
            }
          }
          return out;
        }""")
        h["finding_row"] = await page2.evaluate("""() => {
          const li = Array.from(document.querySelectorAll('main ol li')).find(l => (l.textContent || '').includes('IDOR on /api/v1/orders'));
          return li ? {tag: li.tagName.toLowerCase(), clickable: !!li.closest('a,button'), cursor: getComputedStyle(li).cursor, link_inside: !!li.querySelector('a')} : null;
        }""")
        h["ask_agent"] = await page2.evaluate("""() => {
          const el = Array.from(document.querySelectorAll('main span')).find(s => (s.textContent || '').trim() === 'Ask the agent');
          return el ? {tag: el.parentElement.tagName.toLowerCase(), interactive: !!el.closest('a,button')} : null;
        }""")
        report["hero_console"] = h
        await page2.close()
        await ctx.close()
        await browser.close()
    with open(f"{OUT}/b2-diagnostics.json", "w") as f:
        json.dump(report, f, indent=1)
    print(json.dumps(report, indent=1)[:3500])


if __name__ == "__main__":
    asyncio.run(main())
