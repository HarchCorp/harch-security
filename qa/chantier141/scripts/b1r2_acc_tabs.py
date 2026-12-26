#!/usr/bin/env python3
"""B1r (Round 2) — touch accordion + tabs/steppers/tour-rails probe at 390x844.

Per route (all 11): every <details> open/close toggle verification; every
[role=tablist] tab click cycle with panel visibility; tour rail stops;
journey stepper. One page load per route.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
OUT = f"{ROOT}/qa/chantier141/evidence/B1r"
os.makedirs(OUT, exist_ok=True)

ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box", "/how-it-works",
          "/report", "/contact", "/writing/anatomy-of-an-idor",
          "/guides/continuous-pentesting", "/status", "/security"]

UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
      "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")


async def run_route(route):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                        is_mobile=True, has_touch=True, user_agent=UA)
        page = await ctx.new_page()
        res = {"route": route, "details": [], "tablists": [], "rails": [],
               "console": [], "pageerrors": []}
        page.on("console", lambda m: res["console"].append(m.text[:200]) if m.type == "error" else None)
        page.on("pageerror", lambda e: res["pageerrors"].append(str(e)[:200]))
        slug = route.strip("/").replace("/", "-") or "home"
        try:
            await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
            await page.wait_for_timeout(2200)

            # ---------- accordions (all <details>) ----------
            inv = await page.evaluate("""() => {
              const out = [];
              document.querySelectorAll('details').forEach((d, i) => {
                const s = d.querySelector('summary');
                const r = d.getBoundingClientRect();
                const sr = s ? s.getBoundingClientRect() : null;
                out.push({i, open: d.open,
                  text: s ? s.textContent.trim().replace(/\\s+/g,' ').slice(0,70) : null,
                  y: Math.round(r.top + window.scrollY),
                  summaryW: sr ? Math.round(sr.width) : 0, summaryH: sr ? Math.round(sr.height) : 0});
              });
              return out;
            }""")
            shots = 0
            for d in inv:
                i = d["i"]
                try:
                    s = page.locator("details").nth(i).locator("summary")
                    await s.scroll_into_view_if_needed(timeout=4000)
                    await s.click(timeout=4000)
                    await page.wait_for_timeout(500)
                    openAfter = await page.evaluate(f"document.querySelectorAll('details')[{i}].open")
                    hAfter = await page.evaluate(
                        f"Math.round(document.querySelectorAll('details')[{i}].getBoundingClientRect().height)")
                    await s.click(timeout=4000)
                    await page.wait_for_timeout(400)
                    openBack = await page.evaluate(f"document.querySelectorAll('details')[{i}].open")
                    if shots < 2 and openAfter:
                        await page.screenshot(path=f"{OUT}/{slug}.mobile.acc{i:02d}-open.png")
                        shots += 1
                    res["details"].append({"text": d["text"], "toggle_works": openAfter and not openBack,
                                           "open_after_tap": openAfter, "open_after_second_tap": openBack,
                                           "height_expanded": hAfter})
                except Exception as e:
                    res["details"].append({"text": d["text"], "error": str(e)[:160]})

            # ---------- tablists ----------
            lists = await page.evaluate("""() => Array.from(document.querySelectorAll('[role=tablist]')).map((tl,i) => ({
                i, label: tl.getAttribute('aria-label') || '(none)',
                tabs: Array.from(tl.querySelectorAll('[role=tab]')).map(t => ({
                  text: t.textContent.trim().slice(0,30),
                  selected: t.getAttribute('aria-selected') === 'true'})),
                scrollable: tl.scrollWidth > tl.clientWidth + 1
            }))""")
            for tl in lists[:8]:
                entry = {"label": tl["label"], "tabs": [t["text"] for t in tl["tabs"]],
                         "scrollable_strip": tl["scrollable"], "clicks": []}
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
        rr = await run_route(r)
        allres.append(rr)
        ok = sum(1 for d in rr["details"] if d.get("toggle_works"))
        bad = [d for d in rr["details"] if not d.get("toggle_works") and "error" not in d]
        errs = [d for d in rr["details"] if "error" in d]
        ntabs = sum(len(t["tabs"]) for t in rr["tablists"])
        okc = sum(1 for t in rr["tablists"] for c in t["clicks"] if c.get("selected") == "true")
        badc = sum(1 for t in rr["tablists"] for c in t["clicks"] if c.get("selected") != "true")
        print(f"{r}: details={len(rr['details'])} toggle_ok={ok} toggle_fail={len(bad)} probe_err={len(errs)} "
              f"tablists={len(rr['tablists'])} tabs={ntabs} clicks_selected_ok={okc} not_selected={badc} "
              f"rails={len(rr['rails'])} console_err={len(rr['console'])}", flush=True)
        for d in bad:
            print("   ACC FAIL:", json.dumps(d)[:200])
        for t in rr["tablists"]:
            for c in t["clicks"]:
                if c.get("selected") != "true":
                    print("   TAB FAIL:", json.dumps(c)[:180])
        for r_ in rr["rails"]:
            for c in r_["clicks"]:
                if "error" in c or (r_["kind"] == "tour-rail" and not c.get("moved") and "error" not in c):
                    print(f"   {r_['kind']} ISSUE:", json.dumps(c)[:180])
    with open(f"{OUT}/b1r2_acc_tabs.json", "w") as f:
        json.dump(allres, f, indent=1)
    print("saved b1r2_acc_tabs.json")

asyncio.run(main())
