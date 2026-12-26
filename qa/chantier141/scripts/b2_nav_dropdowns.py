#!/usr/bin/env python3
"""B2 — header mega-menu dropdown audit (desktop 1440x900).

For each nav group (Platform / Solutions / Research) on a route:
  hover-open -> screenshot -> items+hrefs inventory -> clip check ->
  hover-out close -> Esc close -> click-to-open -> item-link navigation ->
  browser-back state sanity -> HTTP status of every dropdown href.
Console errors captured for the whole session.
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS  # reuse harness constants

OUT = f"{EV}/B2"
GROUPS = ["Platform", "Solutions", "Research"]


async def console_watch(page, sink):
    page.on("console", lambda m: sink.append({"type": m.type, "text": m.text[:200]}) if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda e: sink.append({"type": "pageerror", "text": str(e)[:200]}))


async def menu_state(page):
    return await page.evaluate("""() => {
      const items = [];
      let openPanel = null;
      for (const li of document.querySelectorAll('nav[aria-label="Primary"] ul > li')) {
        const trigger = li.querySelector('a[aria-haspopup]');
        const panel = li.querySelector('div.absolute'); // mega panel container
        const vis = panel && panel.getBoundingClientRect().height > 40;
        if (vis) {
          openPanel = {group: trigger ? trigger.textContent.trim() : '?'};
          panel.querySelectorAll('ul a').forEach(a => items.push({label: a.textContent.trim().slice(0,60), href: a.getAttribute('href')}));
        }
      }
      return {open: !!openPanel, group: openPanel ? openPanel.group : null, items};
    }""")


async def panel_box(page):
    return await page.evaluate("""() => {
      for (const li of document.querySelectorAll('nav[aria-label="Primary"] ul > li')) {
        const panel = li.querySelector('div.absolute');
        if (panel && panel.getBoundingClientRect().height > 40) {
          const r = panel.getBoundingClientRect();
          return {l: Math.round(r.left), r: Math.round(r.right), t: Math.round(r.top), b: Math.round(r.bottom), w: Math.round(r.width)};
        }
      }
      return null;
    }""")


async def main(route="/"):
    from playwright.async_api import async_playwright
    os.makedirs(OUT, exist_ok=True)
    report = {"route": route, "console": [], "groups": {}}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": VIEWPORTS["desktop"][0], "height": VIEWPORTS["desktop"][1]})
        page = await ctx.new_page()
        await console_watch(page, report["console"])
        await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)

        for g in GROUPS:
            entry = {}
            # locate trigger
            trig = page.locator(f"nav[aria-label='Primary'] a[aria-haspopup]:has-text('{g}')").first
            if not await trig.count():
                entry["error"] = "trigger not found"
                report["groups"][g] = entry
                continue
            # 1. hover open
            await trig.hover()
            await page.wait_for_timeout(600)
            st = await menu_state(page)
            entry["hover_open"] = st["open"] and st["group"] and g.lower() in st["group"].lower()
            entry["open_group_label"] = st["group"]
            entry["items"] = [{"label": it["label"].split("\n")[0][:34], "href": it["href"]} for it in st["items"]]
            box = await panel_box(page)
            entry["panel_box"] = box
            if box:
                vw, vh = VIEWPORTS["desktop"]
                clipped = box["l"] < 0 or box["r"] > vw or box["t"] < 0 or box["b"] > vh
                entry["clips_viewport"] = clipped
            await page.screenshot(path=f"{OUT}/dropdown-{g.lower()}.open.png")
            # 2. hover out to body center
            await page.mouse.move(700, 500)
            await page.wait_for_timeout(500)
            st2 = await menu_state(page)
            entry["closes_on_mouseout"] = not st2["open"]
            # 3. hover again then Escape
            await trig.hover()
            await page.wait_for_timeout(600)
            await page.keyboard.press("Escape")
            await page.wait_for_timeout(300)
            st3 = await menu_state(page)
            entry["closes_on_esc"] = not st3["open"]
            # 4. click trigger (menu closed) -> should open, not navigate
            await page.mouse.move(700, 500)
            await page.wait_for_timeout(400)
            await trig.click()
            await page.wait_for_timeout(500)
            st4 = await menu_state(page)
            entry["click_opens_menu"] = st4["open"]
            entry["stayed_on_url_after_click"] = page.url.rstrip("/") == (BASE + route).rstrip("/")
            await page.screenshot(path=f"{OUT}/dropdown-{g.lower()}.click-open.png")
            # 5. click first dropdown item -> navigate
            if st4["open"] and st4["items"]:
                target = st4["items"][0]
                link = page.locator(f"nav[aria-label='Primary'] div.absolute >> a[href='{target['href']}']").first
                await link.click()
                await page.wait_for_timeout(1500)
                entry["item_clicked"] = target["href"]
                entry["landed_url"] = page.url
                entry["landed_ok"] = (BASE + target["href"]) == page.url
                # 6. browser back
                await page.go_back(wait_until="networkidle")
                await page.wait_for_timeout(1000)
                entry["back_url"] = page.url
                entry["back_ok"] = page.url.rstrip("/") == (BASE + route).rstrip("/")
                stb = await menu_state(page)
                entry["back_menu_closed"] = not stb["open"]
                # 7. forward again
                await page.go_forward(wait_until="networkidle")
                await page.wait_for_timeout(800)
                entry["forward_url"] = page.url
            report["groups"][g] = entry

        # 8. HTTP status of all dropdown hrefs
        hrefs = set()
        for g in GROUPS:
            for it in report["groups"].get(g, {}).get("items", []):
                if it["href"]:
                    hrefs.add(it["href"])
        statuses = {}
        for h in sorted(hrefs):
            try:
                r = await ctx.request.get(BASE + h)
                statuses[h] = r.status
            except Exception as e:
                statuses[h] = f"ERR {str(e)[:60]}"
        report["href_statuses"] = statuses
        await ctx.close(); await browser.close()

    with open(f"{OUT}/b2-nav-dropdowns.json", "w") as f:
        json.dump(report, f, indent=1)
    print(json.dumps(report, indent=1)[:4000])


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "/"))
