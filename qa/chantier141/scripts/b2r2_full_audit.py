#!/usr/bin/env python3
"""B2r — Round 2 desktop interaction audit (1440x900).

Re-runs the round-1 battery with fixes: correct back_ok comparison, dropdown
hover retry, keyboard-open accessibility probe, mockup internal controls
(show-more, banner, sidebar, wizard, tabs, stations, filters), console errors,
dead-styled buttons. Writes per-route + consolidated JSON into evidence/B2r/.
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"
VW, VH = VIEWPORTS["desktop"]

ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box",
          "/platform/cloud", "/platform/code-review", "/platform/agents",
          "/solutions", "/solutions/enterprise", "/report", "/how-it-works"]

DEAD_BTN_JS = r"""(() => {
  const out = [];
  for (const el of document.querySelectorAll('[class*="btn"], [class*="Btn"]')) {
    const tag = el.tagName.toLowerCase();
    const role = el.getAttribute('role');
    if (tag === 'a' || tag === 'button' || role === 'button') continue;
    const r = el.getBoundingClientRect();
    if (r.width < 30 || r.height < 8) continue;
    out.push({tag, text: (el.textContent || '').trim().slice(0, 30), x: Math.round(r.x), y: Math.round(r.y)});
  }
  return out.slice(0, 40);
})()"""

TABS_JS = r"""(() => Array.from(document.querySelectorAll('[role=tab]')).map((t, i) => {
  const r = t.getBoundingClientRect();
  return {i, text: (t.textContent || '').trim().slice(0, 24), selected: t.getAttribute('aria-selected'),
    visible: r.width > 0, x: Math.round(r.x), y: Math.round(r.y)};
}))()"""

STATE_BTN_JS = r"""(() => Array.from(document.querySelectorAll('button[aria-pressed], button[aria-expanded]')).map((b, i) => {
  const r = b.getBoundingClientRect();
  return {i, text: (b.textContent || '').trim().slice(0, 34), pressed: b.getAttribute('aria-pressed'),
    expanded: b.getAttribute('aria-expanded'), x: Math.round(r.x), y: Math.round(r.y)};
}))()"""

FOCUS_JS = r"""(() => {
  const el = document.activeElement;
  if (!el) return null;
  const cs = getComputedStyle(el);
  const r = el.getBoundingClientRect();
  return {tag: el.tagName.toLowerCase(), text: (el.textContent || '').trim().slice(0, 26),
    href: el.getAttribute('href'), outline: cs.outlineStyle + ' ' + cs.outlineWidth,
    focusVisible: el.matches(':focus-visible'), x: Math.round(r.x), y: Math.round(r.y)};
})()"""

MENU_OPEN_JS = r"""(() => {
  for (const li of document.querySelectorAll('nav[aria-label="Primary"] ul > li')) {
    const panel = li.querySelector('div.absolute');
    if (panel && panel.getBoundingClientRect().height > 40) {
      const r = panel.getBoundingClientRect();
      const items = Array.from(panel.querySelectorAll('ul a')).map(a => ({l: a.textContent.trim().slice(0, 34), h: a.getAttribute('href')}));
      return {open: true, box: {l: Math.round(r.left), r: Math.round(r.right), t: Math.round(r.top), b: Math.round(r.bottom)}, items};
    }
  }
  return {open: false};
})()"""


def slug(p):
    return (p.strip("/").replace("/", "-") or "home")


async def watch(page, sink):
    page.on("console", lambda m: sink.append({"type": m.type, "text": m.text[:220]}) if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda e: sink.append({"type": "pageerror", "text": str(e)[:220]}))


async def tab_cycle(page, rep, base):
    tabs = await page.evaluate(TABS_JS)
    res = {"count": len(tabs), "dead": [], "switched": 0}
    vis = [t for t in tabs if t["visible"]]
    # snapshot panel text before to detect actual content switch
    before_txt = await page.evaluate("() => document.querySelector('main').innerText.length")
    for t in vis[:12]:
        el = page.locator(f"[role=tab] >> nth={t['i']}")
        try:
            await el.scroll_into_view_if_needed(timeout=3000)
        except Exception:
            pass
        try:
            await el.click(timeout=4000)
        except Exception as e:
            res["dead"].append({"text": t["text"], "error": str(e)[:70]})
            continue
        await page.wait_for_timeout(300)
        sel = await el.get_attribute("aria-selected")
        if sel != "true":
            res["dead"].append({"text": t["text"], "reason": f"aria-selected={sel}"})
        else:
            res["switched"] += 1
    after_txt = await page.evaluate("() => document.querySelector('main').innerText.length")
    res["content_changed"] = before_txt != after_txt
    if vis:
        await page.screenshot(path=f"{OUT}/{base}.tabs-cycled.png")
    rep["tabs"] = res


async def toggle_buttons(page, rep):
    btns = await page.evaluate(STATE_BTN_JS)
    res = {"count": len(btns), "results": []}
    for b in btns[:14]:
        el = page.locator(f"button[aria-pressed], button[aria-expanded] >> nth={b['i']}")
        try:
            await el.scroll_into_view_if_needed(timeout=2000)
        except Exception:
            pass
        before = b["pressed"] or b["expanded"]
        try:
            await el.click(timeout=3000)
            await page.wait_for_timeout(250)
            after_p = await el.get_attribute("aria-pressed")
            after_e = await el.get_attribute("aria-expanded")
            after = after_p or after_e
            res["results"].append({"text": b["text"], "before": before, "after": after, "flipped": str(before) != str(after)})
        except Exception as e:
            res["results"].append({"text": b["text"], "error": str(e)[:70]})
    rep["state_buttons"] = res


async def keyboard_probe(page, rep, base):
    await page.evaluate("window.scrollTo(0,0)")
    await page.wait_for_timeout(300)
    chain = []
    for i in range(12):
        await page.keyboard.press("Tab")
        await page.wait_for_timeout(110)
        f = await page.evaluate(FOCUS_JS)
        chain.append({"step": i + 1, **(f or {})})
    visible = [c for c in chain if c.get("focusVisible")]
    rep["keyboard_chain"] = chain
    rep["keyboard_focus_indicators"] = f"{len(visible)}/12 steps :focus-visible"
    await page.screenshot(path=f"{OUT}/{base}.kbd-focus.png")


async def dropdown_audit(page, rep, base):
    groups = {}
    for g in ["Platform", "Solutions", "Research"]:
        e = {}
        trig = page.locator(f"nav[aria-label='Primary'] a[aria-haspopup]:has-text('{g}')").first
        if not await trig.count():
            e["error"] = "trigger not found"
            groups[g] = e
            continue
        await page.evaluate("window.scrollTo(0,0)")
        await page.wait_for_timeout(150)
        # hover with retry (round-1 saw one flaky first-hover miss)
        st = {"open": False}
        for attempt in range(3):
            await trig.hover()
            await page.wait_for_timeout(700)
            st = await page.evaluate(MENU_OPEN_JS)
            if st["open"]:
                break
        e["hover_open"] = st["open"]
        e["attempts"] = attempt + 1
        e["items"] = st.get("items", [])[:8]
        if st.get("box"):
            e["clips_viewport"] = st["box"]["l"] < 0 or st["box"]["r"] > VW or st["box"]["t"] < 0 or st["box"]["b"] > VH
            e["box"] = st["box"]
        await page.screenshot(path=f"{OUT}/{base}.dropdown-{g.lower()}.png")
        # hover-out close
        await page.mouse.move(700, 600)
        await page.wait_for_timeout(500)
        st2 = await page.evaluate(MENU_OPEN_JS)
        e["closes_mouseout"] = not st2["open"]
        # Esc close
        await trig.hover()
        await page.wait_for_timeout(700)
        await page.keyboard.press("Escape")
        await page.wait_for_timeout(250)
        st3 = await page.evaluate(MENU_OPEN_JS)
        e["closes_esc"] = not st3["open"]
        groups[g] = e
    rep["dropdowns"] = groups
    # click navigation through Platform dropdown
    nav = {}
    await page.evaluate("window.scrollTo(0,0)")
    route = page.url.rstrip("/").replace(BASE, "") or "/"
    trig = page.locator("nav[aria-label='Primary'] a[aria-haspopup]:has-text('Platform')").first
    await trig.hover()
    await page.wait_for_timeout(700)
    link = page.locator("nav[aria-label='Primary'] div.absolute >> a[href='/platform/black-box']").first
    if await link.count():
        await link.click()
        await page.wait_for_timeout(1800)
        nav["item_clicked"] = "/platform/black-box"
        nav["landed_ok"] = page.url.rstrip("/") == (BASE + "/platform/black-box")
        await page.go_back(wait_until="networkidle")
        await page.wait_for_timeout(1000)
        nav["back_ok"] = page.url.rstrip("/") == (BASE + route.rstrip("/")) if route != "/" else page.url.rstrip("/") == BASE.rstrip("/")
        nav["back_url"] = page.url
        menu_after_back = await page.evaluate(MENU_OPEN_JS)
        nav["menu_closed_after_back"] = not menu_after_back["open"]
        await page.go_forward(wait_until="networkidle")
        await page.wait_for_timeout(800)
        nav["forward_url"] = page.url
        nav["forward_ok"] = page.url.rstrip("/") == (BASE + "/platform/black-box")
    rep["dropdown_nav_back_forward"] = nav
    # keyboard-open accessibility: focus trigger, press Enter then ArrowDown
    kb = {}
    await page.evaluate("window.scrollTo(0,0)")
    trig = page.locator("nav[aria-label='Primary'] a[aria-haspopup]:has-text('Platform')").first
    await trig.focus()
    await page.wait_for_timeout(200)
    kb["trigger_focused"] = await page.evaluate("() => document.activeElement && document.activeElement.getAttribute('aria-haspopup')")
    await page.keyboard.press("Enter")
    await page.wait_for_timeout(600)
    st = await page.evaluate(MENU_OPEN_JS)
    kb["enter_opens_menu"] = st["open"]
    if not st["open"]:
        await page.keyboard.press("ArrowDown")
        await page.wait_for_timeout(600)
        st = await page.evaluate(MENU_OPEN_JS)
        kb["arrowdown_opens_menu"] = st["open"]
    rep["dropdown_keyboard_open"] = kb


async def hero_console(page, rep, base):
    h = {}
    more = page.locator("button:has-text('show 1 more')")
    if await more.count():
        try:
            await more.first.scroll_into_view_if_needed(timeout=3000)
        except Exception:
            pass
        before = await more.first.get_attribute("aria-expanded")
        await more.first.click()
        await page.wait_for_timeout(400)
        after = await more.first.get_attribute("aria-expanded")
        extra = await page.evaluate("() => document.body.innerText.includes('api-gateway')")
        h["show_more_toggle"] = {"before": before, "after": after, "extra_run_visible": extra}
        await page.screenshot(path=f"{OUT}/{base}.hero-toggle-after.png")
        hide = page.locator("button:has-text('hide')")
        if await hide.count():
            await hide.first.click()
            await page.wait_for_timeout(300)
    else:
        h["show_more_toggle"] = "button not found"
    h["banner_actions"] = await page.evaluate("""() => {
      const out = [];
      for (const t of ['review and file', "don't offer again"]) {
        const els = Array.from(document.querySelectorAll('span')).filter(s => (s.textContent || '').trim().toLowerCase() === t);
        for (const el of els) {
          out.push({text: t, tag: el.tagName.toLowerCase(), role: el.getAttribute('role'),
            interactive: !!el.closest('a,button')});
        }
      }
      return out;
    }""")
    rep["hero_console"] = h


async def route_specific(page, route, rep, base):
    if route == "/":
        await hero_console(page, rep, base)
    if route == "/platform":
        fw = {}
        btns = await page.query_selector_all("main button")
        numbered = [b for b in btns if (await b.text_content() or "").strip()[:2] in ("01", "02", "03", "04") and len((await b.text_content() or "").strip()) > 10]
        fw["numbered_buttons"] = len(numbered)
        if numbered:
            before = await page.evaluate("() => document.querySelector('main').innerText.length")
            for b in numbered[:4]:
                try:
                    await b.scroll_into_view_if_needed(timeout=2000)
                    await b.click()
                    await page.wait_for_timeout(400)
                except Exception as e:
                    fw.setdefault("errors", []).append(str(e)[:60])
            after = await page.evaluate("() => document.querySelector('main').innerText.length")
            fw["content_changed"] = before != after
            await page.screenshot(path=f"{OUT}/{base}.four-ways-cycled.png")
        rep["four_ways"] = fw
    if route == "/platform/black-box":
        w = {}
        nxt = page.locator("button:has-text('Next')").first
        if await nxt.count():
            try:
                await nxt.scroll_into_view_if_needed(timeout=3000)
            except Exception:
                pass
            s1 = await page.evaluate("() => document.querySelector('main').innerText.includes('Step 1') || document.body.innerText.match(/step 1 of \\d+/i)")
            await nxt.click()
            await page.wait_for_timeout(500)
            s2 = await page.evaluate("() => document.querySelector('main').innerText.includes('Step 2') || document.body.innerText.match(/step 2 of \\d+/i)")
            await page.screenshot(path=f"{OUT}/{base}.wizard-step2.png")
            nxt2 = page.locator("button:has-text('Next')").first
            if await nxt2.count():
                await nxt2.click()
                await page.wait_for_timeout(500)
                s3 = await page.evaluate("() => document.body.innerText.match(/step 3 of \\d+/i)")
            else:
                s3 = None
            prev = page.locator("button:has-text('Back')").first
            if await prev.count():
                await prev.scroll_into_view_if_needed(timeout=2000)
                await prev.click()
                await page.wait_for_timeout(400)
                w["back_works"] = True
            w.update({"step1": bool(s1), "step2": bool(s2), "step3": bool(s3)})
        rep["setup_wizard"] = w
    if route == "/platform/white-box":
        # mtab buttons (Report3 / Trace) — real switches?
        w = {}
        tabs = await page.query_selector_all("main button.mtab")
        w["mtab_count"] = len(tabs)
        if len(tabs) >= 2:
            try:
                await tabs[0].scroll_into_view_if_needed(timeout=3000)
            except Exception:
                pass
            t0_before = await tabs[0].get_attribute("aria-selected")
            try:
                await tabs[1].click(timeout=3000)
                await page.wait_for_timeout(400)
                w["tab2_selected"] = await tabs[1].get_attribute("aria-selected")
                w["tab1_selected_after"] = await tabs[0].get_attribute("aria-selected")
                await page.screenshot(path=f"{OUT}/{base}.tab-trace.png")
                await tabs[0].click(timeout=3000)
                await page.wait_for_timeout(400)
                w["tab1_selected_restored"] = await tabs[0].get_attribute("aria-selected")
                w["t0_before"] = t0_before
            except Exception as e:
                w["click_error"] = str(e)[:100]
        rep["whitebox_tabs"] = w
    if route == "/report":
        r = {}
        # severity filter chips
        chips = await page.query_selector_all("main button")
        sev = [b for b in chips if (await b.text_content() or "").strip().lower() in ("all", "high", "critical", "medium", "low", "info")]
        r["filter_chips"] = len(sev)
        if sev:
            try:
                await sev[0].scroll_into_view_if_needed(timeout=3000)
            except Exception:
                pass
            before_txt = await page.evaluate("() => document.querySelector('main').innerText.length")
            for c in sev[:6]:
                try:
                    await c.click()
                    await page.wait_for_timeout(400)
                except Exception:
                    pass
            after_txt = await page.evaluate("() => document.querySelector('main').innerText.length")
            r["filter_changes_content"] = before_txt != after_txt
            await page.screenshot(path=f"{OUT}/{base}.filter-applied.png")
        # next/prev finding
        nxt = page.locator("button[aria-label*='next' i], button:has-text('Next finding')")
        if await nxt.count():
            n = nxt.first
            try:
                await n.scroll_into_view_if_needed(timeout=2000)
                before = await page.evaluate("() => document.body.innerText.match(/Finding 00\\d/)")
                await n.click(timeout=3000)
                await page.wait_for_timeout(500)
                after = await page.evaluate("() => document.body.innerText.match(/Finding 00\\d/)")
                r["next_finding"] = {"before": before, "after": after}
            except Exception as e:
                r["next_finding"] = {"error": str(e)[:80]}
        rep["report_reader"] = r
    if route == "/how-it-works":
        st = await page.query_selector_all("main button")
        stations = [b for b in st if (await b.text_content() or "").strip().isdigit()]
        s = {"count": len(stations)}
        if len(stations) >= 3:
            try:
                await stations[2].scroll_into_view_if_needed(timeout=3000)
            except Exception:
                pass
            await stations[2].click()
            await page.wait_for_timeout(600)
            active = await page.evaluate("""() => {
              const b = document.querySelectorAll('main button');
              for (const x of b) {
                const t = (x.textContent || '').trim();
                if (t === '3' && (x.getAttribute('aria-pressed') === 'true' || x.getAttribute('aria-current') || /activ/i.test(x.className || '')))
                  return {found: true, pressed: x.getAttribute('aria-pressed'), cls: (x.className || '').toString().slice(0, 60)};
              }
              return {found: false};
            }""")
            s["station3_state"] = active
            await page.screenshot(path=f"{OUT}/{base}.journey-station3.png")
        rep["journey_stations"] = s


async def main():
    from playwright.async_api import async_playwright
    os.makedirs(OUT, exist_ok=True)
    report = {"routes": {}}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for route in ROUTES:
            base = slug(route)
            rep = {"route": route, "console": []}
            ctx = await browser.new_context(viewport={"width": VW, "height": VH})
            page = await ctx.new_page()
            await watch(page, rep["console"])
            try:
                await page.goto(BASE + route, wait_until="networkidle", timeout=40000)
            except Exception as e:
                rep["load_error"] = str(e)[:120]
                report["routes"][route] = rep
                await ctx.close()
                continue
            await page.wait_for_timeout(2000)
            rep["inventory"] = await page.evaluate("""() => ({
              interactive: document.querySelectorAll('a, button, [role=button], [role=tab], summary, select, input, textarea, label').length,
              tabs: document.querySelectorAll('[role=tab]').length,
              buttons: document.querySelectorAll('button').length,
              links: document.querySelectorAll('a').length})""")
            rep["dead_styled_buttons"] = await page.evaluate(DEAD_BTN_JS)
            for fn in (tab_cycle, toggle_buttons):
                try:
                    await fn(page, rep, base)
                except Exception as e:
                    rep[fn.__name__ + "_error"] = str(e)[:100]
            if route in ("/", "/platform"):
                try:
                    await dropdown_audit(page, rep, base)
                except Exception as e:
                    rep["dropdown_error"] = str(e)[:150]
            try:
                await route_specific(page, route, rep, base)
            except Exception as e:
                rep["route_specific_error"] = str(e)[:150]
            if route in ("/", "/platform", "/report", "/how-it-works"):
                try:
                    await keyboard_probe(page, rep, base)
                except Exception as e:
                    rep["kbd_error"] = str(e)[:100]
            report["routes"][route] = rep
            with open(f"{OUT}/{base}.audit.json", "w") as f:
                json.dump(rep, f, indent=1)
            await ctx.close()
            print(f"done {route}: tabs={rep.get('tabs', {}).get('count', '-')} dead={rep.get('tabs', {}).get('dead', [])} "
                  f"statebtns={rep.get('state_buttons', {}).get('count', '-')} console={len(rep['console'])}")
        await browser.close()
    with open(f"{OUT}/b2r-full-audit.json", "w") as f:
        json.dump(report, f, indent=1)
    print("ROUND-2 FULL AUDIT COMPLETE")

asyncio.run(main())
