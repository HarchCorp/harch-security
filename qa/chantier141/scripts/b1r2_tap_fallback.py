#!/usr/bin/env python3
"""B1r (Round 2) — coordinate-tap fallback for animated controls that defeat
scroll_into_view: home 'Finding story' first tablist tabs, and how-it-works
journey stepper stops 5-9. Uses real touch taps at element coordinates.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
OUT = f"{ROOT}/qa/chantier141/evidence/B1r"
os.makedirs(OUT, exist_ok=True)
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
      "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")


async def tap(page, loc):
    """Tap element via touchscreen at its current coordinates (no scroll_into_view)."""
    box = await loc.bounding_box()
    if not box:
        return {"error": "no bounding box"}
    x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    if y < 0 or y > 844:
        await page.evaluate(f"window.scrollTo(0, window.scrollY + {int(y) - 400})")
        await page.wait_for_timeout(400)
        box = await loc.bounding_box()
        x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    await page.touchscreen.tap(x, y)
    await page.wait_for_timeout(700)
    return {"tap": [round(x), round(y)]}


async def main():
    res = {"home_tabs": [], "hiw_stepper": []}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                        is_mobile=True, has_touch=True, user_agent=UA)
        page = await ctx.new_page()
        # ---------- home Finding story tablist #0 ----------
        await page.goto(BASE + "/", wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(2500)
        # scroll Finding story section into view by heading text
        await page.evaluate("""() => { const els = Array.from(document.querySelectorAll('h2,h3'));
          const h = els.find(e => /finding story/i.test(e.textContent));
          if (h) h.scrollIntoView({block:'center'}); }""")
        await page.wait_for_timeout(900)
        info = await page.evaluate("""() => {
          const tls = Array.from(document.querySelectorAll('[role=tablist]'));
          const tl = tls[0];
          const tabs = Array.from(tl.querySelectorAll('[role=tab]'));
          return tabs.map((t,i) => { const r = t.getBoundingClientRect();
            return {i, text: t.textContent.trim().slice(0,30), selected: t.getAttribute('aria-selected'),
                    rect:[Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]}; });
        }""")
        for i, t in enumerate(info):
            try:
                loc = page.locator("[role=tablist]").nth(0).locator("[role=tab]").nth(i)
                tapres = await tap(page, loc)
                state = await page.evaluate("""(args) => {
                  const tls = document.querySelectorAll('[role=tablist]');
                  const tab = tls[0].querySelectorAll('[role=tab]')[args.i];
                  return {selected: tab.getAttribute('aria-selected')};
                }""", {"i": i})
                res["home_tabs"].append({"i": i, "text": t["text"], **tapres, **state})
            except Exception as e:
                res["home_tabs"].append({"i": i, "text": t["text"], "error": str(e)[:150]})
        await page.screenshot(path=f"{OUT}/home.mobile.tablist0-tap-cycled.png")
        await browser.close()

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                        is_mobile=True, has_touch=True, user_agent=UA)
        page = await ctx.new_page()
        # ---------- how-it-works journey stepper stops 5-9 ----------
        await page.goto(BASE + "/how-it-works", wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(2500)
        await page.evaluate("""() => { const g = document.querySelector("div[role=group][aria-label*='five stations']");
          if (g) g.scrollIntoView({block:'center'}); }""")
        await page.wait_for_timeout(900)
        info = await page.evaluate("""() => {
          const btns = Array.from(document.querySelectorAll("div[role=group][aria-label*='five stations'] button"));
          return btns.map((b,i) => { const r = b.getBoundingClientRect();
            return {i, label: b.getAttribute('aria-label') || b.textContent.trim().slice(0,30),
                    rect:[Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]}; });
        }""")
        for i, b in enumerate(info):
            if i < 5:
                continue
            try:
                loc = page.locator("div[role=group][aria-label*='five stations'] button").nth(i)
                tapres = await tap(page, loc)
                state = await page.evaluate("""(args) => {
                  const btns = document.querySelectorAll("div[role=group][aria-label*='five stations'] button");
                  const b = btns[args.i];
                  const h = document.querySelector('h2,h3');
                  return {aria_current: b.getAttribute('aria-current'),
                          scrollY: Math.round(window.scrollY)};
                }""", {"i": i})
                res["hiw_stepper"].append({"i": i, "label": b["label"], **tapres, **state})
            except Exception as e:
                res["hiw_stepper"].append({"i": i, "label": b["label"], "error": str(e)[:150]})
        await page.screenshot(path=f"{OUT}/how-it-works.mobile.stepper-tap-cycled.png")
        await browser.close()

    with open(f"{OUT}/b1r2_tap_fallback.json", "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1)[:2500])

asyncio.run(main())
