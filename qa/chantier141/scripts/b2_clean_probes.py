#!/usr/bin/env python3
"""B2 clean probes — fresh-load keyboard order, dropdown hover on fresh page,
hero console micro-audit, white-box tab click deep-dive, focus ring check."""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2"
VP = VIEWPORTS["desktop"]

FOCUS_JS = r"""(() => {
  const el = document.activeElement;
  if (!el) return null;
  const cs = getComputedStyle(el);
  const r = el.getBoundingClientRect();
  return {tag: el.tagName.toLowerCase(), text: (el.textContent || '').trim().slice(0, 34),
    href: el.getAttribute('href'), role: el.getAttribute('role'),
    outline: cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor,
    boxShadow: cs.boxShadow.slice(0, 70), focusVisible: el.matches(':focus-visible'),
    x: Math.round(r.x), y: Math.round(r.y)};
})()"""

MENU_STATE_JS = r"""(() => {
  for (const li of document.querySelectorAll('nav[aria-label="Primary"] ul > li')) {
    const panel = li.querySelector('div.absolute');
    if (panel && panel.getBoundingClientRect().height > 40) {
      const r = panel.getBoundingClientRect();
      const items = Array.from(panel.querySelectorAll('ul a')).map(a => ({l: a.textContent.trim().slice(0, 26), h: a.getAttribute('href')}));
      return {open: true, group: (li.querySelector('a[aria-haspopup]').textContent || '').trim(),
        box: {l: Math.round(r.left), r: Math.round(r.right), t: Math.round(r.top), b: Math.round(r.bottom)}, items};
    }
  }
  return {open: false};
})()"""


async def watch(page, sink):
    page.on("console", lambda m: sink.append({"type": m.type, "text": m.text[:200]}) if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda e: sink.append({"type": "pageerror", "text": str(e)[:200]}))


async def main():
    from playwright.async_api import async_playwright
    report = {}
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": VP[0], "height": VP[1]})
        page = await ctx.new_page()
        errs = []
        await watch(page, errs)

        # ---------- 1. clean keyboard order on / ----------
        await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        await page.evaluate("window.scrollTo(0,0)")
        await page.wait_for_timeout(300)
        chain = []
        for i in range(16):
            await page.keyboard.press("Tab")
            await page.wait_for_timeout(140)
            f = await page.evaluate(FOCUS_JS)
            chain.append({"step": i + 1, **(f or {})})
        report["clean_tab_chain_home"] = chain
        await page.screenshot(path=f"{OUT}/home.kbd-clean.png")
        # Enter on the active element if it is a link — check activation
        rep_enter = {}
        await page.keyboard.press("Enter")
        await page.wait_for_timeout(1200)
        rep_enter["url_after_enter"] = page.url
        report["enter_after_16_tabs"] = rep_enter
        # focus ring visibility summary
        rings = [c for c in chain if c.get("outline") and c["outline"].split()[0] == "solid"]
        report["focus_rings_visible"] = f"{len(rings)}/16"

        # ---------- 2. dropdown hover on FRESH / (all three groups) ----------
        dd = {}
        for g in ["Platform", "Solutions", "Research"]:
            await page.evaluate("window.scrollTo(0,0)")
            await page.wait_for_timeout(150)
            trig = page.locator(f"nav[aria-label='Primary'] a[aria-haspopup]:has-text('{g}')").first
            await trig.hover()
            await page.wait_for_timeout(700)
            st = await page.evaluate(MENU_STATE_JS)
            dd[g] = {"open": st.get("open"), "group": st.get("group"), "box": st.get("box"),
                     "items": st.get("items", [])[:7]}
            await page.screenshot(path=f"{OUT}/home.dropdown-{g.lower()}.png")
            # clip check
            if st.get("box"):
                dd[g]["clips"] = st["box"]["l"] < 0 or st["box"]["r"] > VP[0]
            # close by hover-out
            await page.mouse.move(VP[0] // 2, VP[1] - 80)
            await page.wait_for_timeout(500)
        report["fresh_dropdowns_home"] = dd

        # ---------- 3. hero console micro-audit on fresh / ----------
        h = {}
        more = page.locator("button:has-text('show 1 more')").first
        if await more.count():
            await more.scroll_into_view_if_needed(timeout=5000)
            await page.wait_for_timeout(400)
            await page.screenshot(path=f"{OUT}/home.hero-before.png")
            before = await more.get_attribute("aria-expanded")
            await more.click()
            await page.wait_for_timeout(500)
            after = await more.get_attribute("aria-expanded")
            extra = await page.evaluate("() => document.body.innerText.includes('api-gateway')")
            h["show_more"] = {"before": before, "after": after, "extra_run_visible": extra}
            await page.screenshot(path=f"{OUT}/home.hero-toggle-after.png")
            await page.locator("button:has-text('hide')").first.click()
            await page.wait_for_timeout(300)
        h["sidebar_rows"] = await page.evaluate("""() => {
          const rows = [];
          for (const t of ['Kill chain','Findings','Cloud']) {
            const el = Array.from(document.querySelectorAll('main span, main div')).find(s => (s.textContent || '').trim().startsWith(t) && s.children.length <= 2 && s.getBoundingClientRect().width > 0 && s.getBoundingClientRect().width < 200);
            if (el) rows.push({text: t, tag: el.tagName.toLowerCase(), clickable: !!el.closest('a,button,[role=button]'), cursor: getComputedStyle(el).cursor});
          }
          return rows;
        }""")
        h["banner_actions"] = await page.evaluate("""() => {
          const out = [];
          for (const t of ['review and file', "don't offer again"]) {
            const els = Array.from(document.querySelectorAll('main span')).filter(s => (s.textContent || '').trim().toLowerCase() === t);
            for (const el of els) {
              const cs = getComputedStyle(el);
              out.push({text: t, tag: el.tagName.toLowerCase(), role: el.getAttribute('role'),
                cursor: cs.cursor, pointer_events: cs.pointerEvents,
                looks_clickable: /review and file/.test(t) || cs.textDecorationLine.includes('underline') || el.className.toString().includes('hover')});
            }
          }
          return out;
        }""")
        h["finding_row"] = await page.evaluate("""() => {
          const li = Array.from(document.querySelectorAll('main ol li')).find(l => (l.textContent || '').includes('IDOR on /api/v1/orders'));
          return li ? {tag: li.tagName.toLowerCase(), clickable: !!li.closest('a,button'), cursor: getComputedStyle(li).cursor, link_inside: !!li.querySelector('a')} : null;
        }""")
        report["hero_console"] = h

        # ---------- 4. white-box tabs deep dive ----------
        page2 = await ctx.new_page()
        await page2.goto(BASE + "/platform/white-box", wait_until="networkidle", timeout=45000)
        await page2.wait_for_timeout(2200)
        tabs = await page2.evaluate("""() => Array.from(document.querySelectorAll('[role=tab]')).map((t, i) => {
          const r = t.getBoundingClientRect();
          const cs = getComputedStyle(t);
          return {i, text: (t.textContent || '').trim().slice(0, 22), w: Math.round(r.width), h: Math.round(r.height),
            x: Math.round(r.x), y: Math.round(r.y), display: cs.display, selected: t.getAttribute('aria-selected')};
        })""")
        out = {"tabs_found": tabs}
        clicked = []
        for t in tabs:
            el = page2.locator(f"[role=tab] >> nth={t['i']}")
            try:
                await el.scroll_into_view_if_needed(timeout=4000)
                await page2.wait_for_timeout(250)
                await el.click(timeout=4000)
                await page2.wait_for_timeout(350)
                sel = await el.get_attribute("aria-selected")
                clicked.append({"text": t["text"], "selected_after": sel})
            except Exception as e:
                clicked.append({"text": t["text"], "error": str(e)[:110]})
        out["clicks"] = clicked
        await page2.screenshot(path=f"{OUT}/platform-white-box.tabs-cycled.png")
        report["white_box_tabs"] = out
        await page2.close()

        # ---------- 5. tabpanel focus ring (finding-detail on home) ----------
        await page.bring_to_front()
        await page.evaluate("window.scrollTo(0,0)")
        # focus the finding mock tabs: find via attribute
        focused_panel = await page.evaluate("""() => {
          const panels = document.querySelectorAll('[role=tabpanel]');
          return {panels: panels.length, first: panels[0] ? {tabIndex: panels[0].tabIndex, cls: panels[0].className.slice(0, 40)} : null};
        }""")
        report["tabpanels"] = focused_panel
        report["console_errors"] = errs
        await ctx.close()
        await browser.close()

    with open(f"{OUT}/b2-clean-probes.json", "w") as f:
        json.dump(report, f, indent=1)
    print(json.dumps({k: (v if k not in ("clean_tab_chain_home",) else v[:20]) for k, v in report.items()}, indent=1)[:3500])


if __name__ == "__main__":
    asyncio.run(main())
