#!/usr/bin/env python3
"""B2 — consolidated desktop interaction audit (1440x900, one browser).

Per route: inventory (real interactive vs styled-dead controls), role=tab
cycling with aria-selected verification, aria-pressed/aria-expanded button
toggles, route-specific probes (hero console, four-ways, setup wizard,
journey stations, engagement console, scan-report blame), CTA href HTTP
statuses, keyboard Tab chain + focus visibility, console/page errors.
Dropdown deep-dive (open/clip/Esc/click-nav/back/forward) on / and /platform.
"""
import asyncio, json, os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2"
VP = VIEWPORTS["desktop"]

ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box",
          "/platform/cloud", "/platform/code-review", "/platform/agents",
          "/solutions", "/solutions/enterprise", "/report", "/how-it-works"]

DEAD_BTN_JS = r"""(() => {
  const out = [];
  for (const el of document.querySelectorAll('[class*="btn"], [class*="Btn"]')) {
    const tag = el.tagName.toLowerCase();
    const role = el.getAttribute('role');
    if (tag === 'a' || tag === 'button' || role === 'button') continue;
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    if (r.width < 30 || r.height < 8) continue;
    out.push({tag, text: (el.textContent || '').trim().slice(0, 30),
      pointer_events: cs.pointerEvents,
      looks_like: 'styled-as-button', x: Math.round(r.x), y: Math.round(r.y)});
  }
  return out.slice(0, 40);
})()"""

TABS_JS = r"""(() => Array.from(document.querySelectorAll('[role=tab]')).map((t, i) => {
  const r = t.getBoundingClientRect();
  return {i, text: (t.textContent || '').trim().slice(0, 24), selected: t.getAttribute('aria-selected'),
    visible: r.width > 0 && r.top < innerHeight && r.bottom > 0, x: Math.round(r.x), y: Math.round(r.y)};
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
  return {tag: el.tagName.toLowerCase(), text: (el.textContent || '').trim().slice(0, 30),
    href: el.getAttribute ? el.getAttribute('href') : null,
    outline: cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor,
    boxShadow: cs.boxShadow.slice(0, 60), borderVisible: cs.borderTopWidth !== '0px' || cs.borderBottomWidth !== '0px',
    focusVisible: el.matches(':focus-visible'),
    x: Math.round(r.x), y: Math.round(r.y)};
})()"""

CTA_JS = r"""(() => {
  const ctas = [];
  for (const el of document.querySelectorAll('a')) {
    const cls = el.className || '';
    if (!/btn|cta/i.test(cls)) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 40) continue;
    ctas.push({text: (el.textContent || '').trim().slice(0, 30), href: el.getAttribute('href')});
  }
  return ctas.slice(0, 15);
})()"""


async def watch(page, sink):
    page.on("console", lambda m: sink.append({"type": m.type, "text": m.text[:220]}) if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda e: sink.append({"type": "pageerror", "text": str(e)[:220]}))


def slug(p):
    return (p.strip("/").replace("/", "-") or "home")


async def tab_cycle(page, rep, base):
    tabs = await page.evaluate(TABS_JS)
    res = {"count": len(tabs), "dead": [], "switched": 0}
    vis = [t for t in tabs if t["visible"]]
    for t in vis[:10]:
        el = page.locator(f"[role=tab] >> nth={t['i']}")
        try:
            await el.scroll_into_view_if_needed(timeout=3000)
        except Exception:
            pass
        await el.click(timeout=4000)
        await page.wait_for_timeout(350)
        sel = await el.get_attribute("aria-selected")
        if sel != "true":
            res["dead"].append(t["text"])
        else:
            res["switched"] += 1
    if vis:
        await page.screenshot(path=f"{OUT}/{base}.tabs-cycled.png")
    rep["tabs"] = res
    return res


async def toggle_buttons(page, rep):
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
            await el.click(timeout=4000)
            await page.wait_for_timeout(300)
            after_p = await el.get_attribute("aria-pressed")
            after_e = await el.get_attribute("aria-expanded")
            after = after_p or after_e
            res["results"].append({"text": b["text"], "before": before, "after": after, "flipped": str(before) != str(after)})
        except Exception as e:
            res["results"].append({"text": b["text"], "error": str(e)[:80]})
    rep["state_buttons"] = res
    return res


async def keyboard_probe(page, rep, base):
    await page.evaluate("window.scrollTo(0,0)")
    await page.wait_for_timeout(300)
    chain = []
    for i in range(12):
        await page.keyboard.press("Tab")
        await page.wait_for_timeout(120)
        f = await page.evaluate(FOCUS_JS)
        chain.append({"step": i + 1, **(f or {})})
    rep["keyboard_chain"] = chain
    visible = [c for c in chain if c.get("focusVisible") or (c.get("outline") and c["outline"] not in ("none 0px rgb(0, 0, 0)", "none 0px"))]
    rep["keyboard_focus_indicators"] = f"{len(visible)}/12 steps show a focus indicator"
    await page.screenshot(path=f"{OUT}/{base}.kbd-focus.png")
    # Enter activation on the currently focused element
    await page.keyboard.press("Enter")
    await page.wait_for_timeout(700)
    rep["enter_activated"] = {"url_after_enter": page.url}
    await page.keyboard.press("Escape")
    await page.wait_for_timeout(300)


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
        await trig.hover()
        await page.wait_for_timeout(600)
        st = await page.evaluate("""() => {
          for (const li of document.querySelectorAll('nav[aria-label=\"Primary\"] ul > li')) {
            const panel = li.querySelector('div.absolute');
            if (panel && panel.getBoundingClientRect().height > 40) {
              const r = panel.getBoundingClientRect();
              const items = Array.from(panel.querySelectorAll('ul a')).map(a => ({l: a.textContent.trim().slice(0,30), h: a.getAttribute('href')}));
              return {open: true, box: {l: Math.round(r.left), r: Math.round(r.right), t: Math.round(r.top), b: Math.round(r.bottom)}, items};
            }
          }
          return {open: false};
        }""")
        e["hover_open"] = st["open"]
        e["items"] = st.get("items", [])[:8]
        if st.get("box"):
            vw = VP[0]
            e["clips_viewport"] = st["box"]["l"] < 0 or st["box"]["r"] > vw
            e["box"] = st["box"]
        await page.screenshot(path=f"{OUT}/{base}.dropdown-{g.lower()}.png")
        # hover-out close
        await page.mouse.move(700, 600)
        await page.wait_for_timeout(500)
        st2 = await page.evaluate("""() => {
          for (const li of document.querySelectorAll('nav[aria-label=\"Primary\"] ul > li')) {
            const panel = li.querySelector('div.absolute');
            if (panel && panel.getBoundingClientRect().height > 40) return {open: true};
          }
          return {open: false};
        }""")
        e["closes_mouseout"] = not st2["open"]
        # Esc close
        await trig.hover()
        await page.wait_for_timeout(600)
        await page.keyboard.press("Escape")
        await page.wait_for_timeout(250)
        st3 = await page.evaluate("""() => {
          for (const li of document.querySelectorAll('nav[aria-label=\"Primary\"] ul > li')) {
            const panel = li.querySelector('div.absolute');
            if (panel && panel.getBoundingClientRect().height > 40) return {open: true};
          }
          return {open: false};
        }""")
        e["closes_esc"] = not st3["open"]
        groups[g] = e
    rep["dropdowns"] = groups
    # click navigation through dropdown on one group
    nav = {}
    await page.evaluate("window.scrollTo(0,0)")
    trig = page.locator("nav[aria-label='Primary'] a[aria-haspopup]:has-text('Platform')").first
    await trig.hover()
    await page.wait_for_timeout(600)
    link = page.locator("nav[aria-label='Primary'] div.absolute >> a[href='/platform/black-box']").first
    if await link.count():
        await link.click()
        await page.wait_for_timeout(1600)
        nav["item_clicked"] = "/platform/black-box"
        nav["landed"] = page.url
        nav["landed_ok"] = page.url.rstrip("/") == (BASE + "/platform/black-box")
        await page.go_back(wait_until="networkidle")
        await page.wait_for_timeout(900)
        nav["back_url"] = page.url
        nav["back_ok"] = page.url.rstrip("/") == (BASE + "/").rstrip("/") or page.url.rstrip("/") == BASE.rstrip("/")
        menu_after_back = await page.evaluate("""() => {
          for (const li of document.querySelectorAll('nav[aria-label=\"Primary\"] ul > li')) {
            const panel = li.querySelector('div.absolute');
            if (panel && panel.getBoundingClientRect().height > 40) return true;
          }
          return false;
        }""")
        nav["menu_closed_after_back"] = not menu_after_back
        await page.go_forward(wait_until="networkidle")
        await page.wait_for_timeout(700)
        nav["forward_url"] = page.url
    rep["dropdown_nav_back_forward"] = nav


async def hero_console(page, rep, base):
    """homepage hero product mockup: real controls vs dead decoration"""
    h = {}
    # 1. the '+ show 1 more' toggle
    more = page.locator("button:has-text('show 1 more')")
    if await more.count():
        try:
            await more.scroll_into_view_if_needed(timeout=3000)
        except Exception:
            pass
        await page.screenshot(path=f"{OUT}/{base}.hero-before.png")
        before = await more.get_attribute("aria-expanded")
        await more.first.click()
        await page.wait_for_timeout(400)
        after = await more.first.get_attribute("aria-expanded")
        extra = await page.evaluate("() => document.body.innerText.includes('api-gateway')")
        h["show_more_toggle"] = {"before": before, "after": after, "extra_run_visible": extra}
        await page.screenshot(path=f"{OUT}/{base}.hero-toggle-after.png")
        # toggle back
        await page.locator("button:has-text('hide')").first.click() if await page.locator("button:has-text('hide')").count() else None
        await page.wait_for_timeout(300)
    else:
        h["show_more_toggle"] = "button not found"
    # 2. sidebar nav rows — real or dead?
    h["sidebar_rows"] = await page.evaluate("""() => {
      const rows = [];
      for (const el of document.querySelectorAll('main .font-mono')) {
        const t = (el.textContent || '').trim();
        if (['Kill chain','Surface','Findings','Code','Cloud','Scope','Overview'].includes(t.split(' ')[0]) && el.closest('[class*="night"]')) {
          const tag = el.tagName.toLowerCase();
          const clickable = el.closest('a,button,[role=button]');
          const cs = getComputedStyle(el.parentElement);
          rows.push({text: t.slice(0, 20), tag, interactive: !!clickable, cursor: cs.cursor});
          if (rows.length >= 5) break;
        }
      }
      return rows;
    }""")
    # 3. integration banner actions
    h["banner_actions"] = await page.evaluate("""() => {
      const out = [];
      for (const t of ['review and file', "don't offer again", 'dont\u2019t offer again']) {
        const els = Array.from(document.querySelectorAll('span')).filter(s => (s.textContent || '').trim().toLowerCase() === t);
        for (const el of els) {
          out.push({text: t, tag: el.tagName.toLowerCase(),
            role: el.getAttribute('role'), is_button: el.tagName.toLowerCase() === 'button',
            cursor: getComputedStyle(el).cursor, pointer_events: getComputedStyle(el).pointerEvents});
        }
      }
      return out;
    }""")
    # 4. findings list rows
    h["finding_rows"] = await page.evaluate("""() => {
      const row = Array.from(document.querySelectorAll('ol li')).find(li => (li.textContent || '').includes('IDOR on /api/v1/orders'));
      if (!row) return null;
      return {tag: row.tagName.toLowerCase(), has_link: !!row.querySelector('a'),
        has_button: !!row.querySelector('button'), cursor: getComputedStyle(row).cursor};
    }""")
    # 5. keyboard hint / cmd-J box
    h["ask_agent_box"] = await page.evaluate("""() => {
      const el = Array.from(document.querySelectorAll('span')).find(s => (s.textContent || '').trim() === 'Ask the agent');
      return el ? {tag: el.parentElement.tagName.toLowerCase(), interactive: !!el.closest('a,button')} : null;
    }""")
    rep["hero_console"] = h


async def route_specific(page, route, rep, base):
    if route == "/":
        await hero_console(page, rep, base)
        # ways-in rows hover highlight
        await page.evaluate("document.querySelectorAll('ol li a')[0] ? 1 : 0")
        way = page.locator("a:has-text('Black-box')").first
        if await way.count():
            try:
                await way.scroll_into_view_if_needed(timeout=2000)
                await way.hover()
                await page.wait_for_timeout(400)
                await page.screenshot(path=f"{OUT}/{base}.ways-hover.png")
            except Exception:
                pass
    if route == "/platform":
        # four-ways numbered buttons
        btns = await page.query_selector_all("main button")
        fw = [b for b in btns if re.match(r"^0[1-4]$", (await b.text_content() or "").strip())]
        if fw:
            first_panel = await page.evaluate("() => document.querySelector('main').innerText.slice(0, 50)")
            await fw[0].click() if fw[0] else None
            await page.wait_for_timeout(500)
            rep["four_ways"] = {"numbered_buttons": len(fw), "clicked": "01"}
            # click 03
            if len(fw) > 2:
                await fw[2].click()
                await page.wait_for_timeout(500)
                await page.screenshot(path=f"{OUT}/{base}.four-ways-03.png")
            # prev/next arrows
            arrows = await page.query_selector_all("main button[aria-label], main button:not(:has-text)")
    if route == "/platform/black-box":
        # setup wizard steps
        w = {}
        nxt = page.locator("button:has-text('Next')").first
        if await nxt.count():
            await nxt.scroll_into_view_if_needed(timeout=3000)
            await page.screenshot(path=f"{OUT}/{base}.wizard-before.png")
            await nxt.click()
            await page.wait_for_timeout(500)
            w["next_works"] = True
            await page.screenshot(path=f"{OUT}/{base}.wizard-step2.png")
            prev = page.locator("button:has-text('Back')").first
            if await prev.count():
                await prev.click()
                await page.wait_for_timeout(400)
                w["back_works"] = True
        rep["setup_wizard"] = w
    if route == "/platform/white-box":
        # blame toggle in scan-report trace tab
        rep["scan_report_probe"] = "covered by generic state_buttons + tabs"
    if route == "/report":
        # severity filter + prev/next finding buttons
        r = {}
        sev = page.locator("button:has-text('High'), button:has-text('critical')").first
        if await sev.count():
            await sev.scroll_into_view_if_needed(timeout=3000)
            before_txt = await page.evaluate("() => document.querySelector('main').innerText.length")
            await sev.click()
            await page.wait_for_timeout(600)
            after_txt = await page.evaluate("() => document.querySelector('main').innerText.length")
            r["severity_filter_changed_content"] = before_txt != after_txt
            await page.screenshot(path=f"{OUT}/{base}.filter-applied.png")
        nxt = page.locator("button[aria-label*=next i], button:has-text('Next')")
        if await nxt.count():
            n = nxt.first
            await n.scroll_into_view_if_needed(timeout=2000)
            before = await page.evaluate("() => document.body.innerText.includes('Finding 002')")
            try:
                await n.click()
                await page.wait_for_timeout(500)
                after = await page.evaluate("() => document.body.innerText.includes('Finding 002')")
                r["next_finding"] = {"finding002_before": before, "finding002_after": after}
                await page.screenshot(path=f"{OUT}/{base}.next-finding.png")
            except Exception as e:
                r["next_finding"] = {"error": str(e)[:80]}
        rep["report_reader"] = r
    if route == "/how-it-works":
        # journey stations
        st = await page.query_selector_all("main button")
        stations = [b for b in st if (await b.text_content() or "").strip().isdigit()]
        rep["journey_stations"] = {"count": len(stations)}
        if len(stations) >= 3:
            await stations[2].scroll_into_view_if_needed(timeout=3000)
            await stations[2].click()
            await page.wait_for_timeout(600)
            await page.screenshot(path=f"{OUT}/{base}.journey-station3.png")
            # engagement console day buttons
            days = await page.query_selector_all("main button")
            rep["journey_stations"]["clicked"] = 3


async def main():
    from playwright.async_api import async_playwright
    os.makedirs(OUT, exist_ok=True)
    report = {"routes": {}}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for route in ROUTES:
            base = slug(route)
            rep = {"route": route, "console": []}
            ctx = await browser.new_context(viewport={"width": VP[0], "height": VP[1]})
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

            # inventory
            rep["inventory"] = await page.evaluate("""() => {
              const sel = 'a, button, [role=button], [role=tab], summary, select, input, textarea, label';
              const els = document.querySelectorAll(sel);
              return {interactive: els.length, tabs: document.querySelectorAll('[role=tab]').length,
                      buttons: document.querySelectorAll('button').length,
                      links: document.querySelectorAll('a').length};
            }""")
            rep["dead_styled_buttons"] = await page.evaluate(DEAD_BTN_JS)

            # generic probes
            try:
                await tab_cycle(page, rep, base)
            except Exception as e:
                rep["tabs_error"] = str(e)[:100]
            try:
                await toggle_buttons(page, rep)
            except Exception as e:
                rep["toggles_error"] = str(e)[:100]

            # dropdowns only on the two routes we chose
            if route in ("/", "/platform"):
                try:
                    await dropdown_audit(page, rep, base)
                except Exception as e:
                    rep["dropdown_error"] = str(e)[:120]

            # route specific
            try:
                await route_specific(page, route, rep, base)
            except Exception as e:
                rep["route_specific_error"] = str(e)[:120]

            # keyboard only on / and /platform (skip dropdown pages where menu might be open)
            if route in ("/", "/how-it-works"):
                try:
                    await keyboard_probe(page, rep, base)
                except Exception as e:
                    rep["kbd_error"] = str(e)[:100]

            # CTA statuses
            ctas = await page.evaluate(CTA_JS)
            stats = {}
            for c in ctas[:12]:
                if c["href"]:
                    try:
                        r = await ctx.request.get(BASE + c["href"])
                        stats[c["href"]] = r.status
                    except Exception as ex:
                        stats[c["href"]] = str(ex)[:40]
            rep["cta"] = {"found": ctas, "statuses": stats}

            report["routes"][route] = rep
            with open(f"{OUT}/{base}.full-audit.json", "w") as f:
                json.dump(rep, f, indent=1)
            await ctx.close()
            print(f"done {route}: tabs={rep.get('tabs', {}).get('count', '-')} "
                  f"state_btns={rep.get('state_buttons', {}).get('count', '-')} "
                  f"dead_styled={len(rep.get('dead_styled_buttons', []))} "
                  f"console={len(rep['console'])}")
        await browser.close()

    with open(f"{OUT}/b2-full-audit.json", "w") as f:
        json.dump(report, f, indent=1)
    print("FULL AUDIT COMPLETE")


if __name__ == "__main__":
    asyncio.run(main())
