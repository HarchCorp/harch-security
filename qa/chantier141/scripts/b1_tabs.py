#!/usr/bin/env python3
"""B1 — tabs & steppers probe at mobile 390px.

Covers: MockTabs ([role=tablist] with role=tab buttons), kill-chain tabs (home),
tour rail stops (platform pages), journey stepper (how-it-works).
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
OUT = f"{ROOT}/qa/chantier141/evidence/B1"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
      "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box", "/how-it-works", "/report"]


async def probe_route(route):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                        is_mobile=True, has_touch=True, user_agent=UA)
        page = await ctx.new_page()
        res = {"route": route, "tablists": [], "rails": [], "console": [], "pageerrors": []}
        page.on("console", lambda m: res["console"].append(m.text[:200]) if m.type == "error" else None)
        page.on("pageerror", lambda e: res["pageerrors"].append(str(e)[:200]))
        slug = route.strip("/").replace("/", "-") or "home"
        try:
            await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
            await page.wait_for_timeout(2200)

            # ---------- MockTabs / any role=tablist ----------
            lists = await page.evaluate("""() => Array.from(document.querySelectorAll('[role=tablist]')).map((tl,i) => ({
                i, label: tl.getAttribute('aria-label') || '(none)',
                tabs: Array.from(tl.querySelectorAll('[role=tab]')).map(t => ({
                  id: t.id, text: t.textContent.trim().slice(0,30),
                  selected: t.getAttribute('aria-selected') === 'true',
                  rect: (()=>{const r=t.getBoundingClientRect(); return [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)];})()
                })),
                scrollable: tl.scrollWidth > tl.clientWidth + 1
            }))""")
            for tl in lists[:8]:
                entry = {"label": tl["label"], "tabs": [t["text"] for t in tl["tabs"]],
                         "scrollable_strip": tl["scrollable"], "clicks": []}
                # click every tab of this list
                sel = f"[role=tablist] >> nth={tl['i']}"
                ntabs = len(tl["tabs"])
                for k in range(ntabs):
                    try:
                        btn = page.locator("[role=tablist]").nth(tl["i"]).locator("[role=tab]").nth(k)
                        await btn.scroll_into_view_if_needed(timeout=5000)
                        await btn.click(timeout=5000)
                        await page.wait_for_timeout(450)
                        state = await page.evaluate("""(args) => {
                          const tls = document.querySelectorAll('[role=tablist]');
                          const tl = tls[args.i]; if (!tl) return {err:'list gone'};
                          const tab = tl.querySelectorAll('[role=tab]')[args.k];
                          const panelId = tab ? tab.getAttribute('aria-controls') : null;
                          const panel = panelId ? document.getElementById(panelId) : null;
                          return {selected: tab ? tab.getAttribute('aria-selected') : null,
                                  panelId, panelVisible: panel ? !!panel.offsetParent || panel.getClientRects().length>0 : false};
                        }""", {"i": tl["i"], "k": k})
                        entry["clicks"].append({"k": k, **state})
                    except Exception as e:
                        entry["clicks"].append({"k": k, "error": str(e)[:150]})
                if len(lists) <= 4:
                    await page.screenshot(path=f"{OUT}/{slug}.mobile.tablist{tl['i']}-cycled.png")
                res["tablists"].append(entry)

            # ---------- tour rail (Product tour nav) ----------
            rail = page.locator("nav[aria-label='Product tour'] button")
            if await rail.count():
                n = await rail.count()
                entry = {"kind": "tour-rail", "stops": n, "clicks": []}
                for k in range(n):
                    try:
                        beforeY = await page.evaluate("window.scrollY")
                        await rail.nth(k).scroll_into_view_if_needed(timeout=4000)
                        await rail.nth(k).click(timeout=4000)
                        await page.wait_for_timeout(900)
                        afterY = await page.evaluate("window.scrollY")
                        cur = await rail.nth(k).get_attribute("aria-current")
                        entry["clicks"].append({"k": k, "scrollY_before": beforeY,
                                                "scrollY_after": afterY,
                                                "aria_current": cur,
                                                "moved": afterY != beforeY})
                    except Exception as e:
                        entry["clicks"].append({"k": k, "error": str(e)[:150]})
                res["rails"].append(entry)

            # ---------- journey stepper (how-it-works) ----------
            step = page.locator("div[role=group][aria-label*='five stations'] button")
            if await step.count():
                n = await step.count()
                entry = {"kind": "journey-stepper", "stops": n, "clicks": []}
                for k in range(n):
                    try:
                        await step.nth(k).scroll_into_view_if_needed(timeout=4000)
                        await step.nth(k).click(timeout=4000)
                        await page.wait_for_timeout(800)
                        cur = await step.nth(k).get_attribute("aria-current")
                        entry["clicks"].append({"k": k, "aria_current": cur})
                    except Exception as e:
                        entry["clicks"].append({"k": k, "error": str(e)[:150]})
                await page.screenshot(path=f"{OUT}/{slug}.mobile.stepper-cycled.png")
                res["rails"].append(entry)
        except Exception as e:
            res["error"] = str(e)[:300]
        try:
            await browser.close()
        except Exception:
            pass
    return res


async def main():
    allres = []
    for r in ROUTES:
        rr = await probe_route(r)
        allres.append(rr)
        ntabs = sum(len(t["tabs"]) for t in rr["tablists"])
        okc = sum(1 for t in rr["tablists"] for c in t["clicks"] if c.get("selected") == "true")
        badc = sum(1 for t in rr["tablists"] for c in t["clicks"] if c.get("selected") != "true")
        print(f"{r}: tablists={len(rr['tablists'])} tabs={ntabs} clicks_selected_ok={okc} not_selected={badc} "
              f"rails={len(rr['rails'])} console_err={len(rr['console'])}", flush=True)
        for t in rr["tablists"]:
            for c in t["clicks"]:
                if c.get("selected") != "true":
                    print("   TAB FAIL:", json.dumps(c)[:180])
        for r_ in rr["rails"]:
            for c in r_["clicks"]:
                if "error" in c or (r_["kind"] == "tour-rail" and not c.get("moved") and "error" not in c):
                    print(f"   {r_['kind']} ISSUE:", json.dumps(c)[:180])
    with open(f"{OUT}/b1_tabs.json", "w") as f:
        json.dump(allres, f, indent=1)
    print("saved b1_tabs.json")

asyncio.run(main())
