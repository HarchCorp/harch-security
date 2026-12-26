#!/usr/bin/env python3
"""B1 — touch accordion probe: every <details> on assigned routes, open/close
toggle verification with screenshots of first few."""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
OUT = f"{ROOT}/qa/chantier141/evidence/B1"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
      "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box",
          "/writing/anatomy-of-an-idor", "/guides/continuous-pentesting", "/security"]


async def run_route(route):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                        is_mobile=True, has_touch=True, user_agent=UA)
        page = await ctx.new_page()
        res = {"route": route, "details": [], "console": [], "pageerrors": []}
        page.on("console", lambda m: res["console"].append(m.text[:200]) if m.type == "error" else None)
        page.on("pageerror", lambda e: res["pageerrors"].append(str(e)[:200]))
        try:
            await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
            await page.wait_for_timeout(2200)
            # inventory all details with visible summaries
            inv = await page.evaluate("""() => {
              const out = [];
              document.querySelectorAll('details').forEach((d, i) => {
                const s = d.querySelector('summary');
                const r = d.getBoundingClientRect();
                const sr = s ? s.getBoundingClientRect() : null;
                out.push({i, open: d.open,
                  text: s ? s.textContent.trim().replace(/\\s+/g,' ').slice(0,70) : null,
                  y: Math.round(r.top + window.scrollY),
                  summaryVisible: sr ? (sr.top < window.innerHeight && sr.bottom > 0) : false,
                  summaryW: sr ? Math.round(sr.width) : 0, summaryH: sr ? Math.round(sr.height) : 0});
              });
              return out;
            }""")
            slug = route.strip("/").replace("/", "-") or "home"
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
                    await s.click(timeout=4000)   # toggle back
                    await page.wait_for_timeout(400)
                    openBack = await page.evaluate(f"document.querySelectorAll('details')[{i}].open")
                    if shots < 3 and openAfter:
                        await page.screenshot(path=f"{OUT}/{slug}.mobile.acc{i:02d}-open.png")
                        shots += 1
                    res["details"].append({"text": d["text"], "toggle_works": openAfter and not openBack,
                                           "open_after_tap": openAfter, "open_after_second_tap": openBack,
                                           "height_expanded": hAfter})
                except Exception as e:
                    res["details"].append({"text": d["text"], "error": str(e)[:160]})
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
        print(f"{r}: details={len(rr['details'])} toggle_ok={ok} toggle_fail={len(bad)} probe_err={len(errs)}", flush=True)
        for d in bad:
            print("   FAIL:", json.dumps(d)[:200])
        for d in errs:
            print("   ERR :", json.dumps(d)[:200])
    with open(f"{OUT}/b1_accordions.json", "w") as f:
        json.dump(allres, f, indent=1)
    print("saved b1_accordions.json")

asyncio.run(main())
