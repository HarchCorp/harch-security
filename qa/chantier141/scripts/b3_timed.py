#!/usr/bin/env python3
"""B3 — timed load/hydration captures: t0 / t2s / t5s / t10s per route.

Per route (desktop 1440x900 primary):
  - screenshot viewport at each t (evidence/B3/<slug>.tN.png)
  - record: scrollHeight, #sections, #data-reveal, #is-in, #canvas, html.js flag,
    header rect -> detect late hydration growth / content jumping between samples.
  - full-page shot at t10.
Output: evidence/B3/<slug>.timed.json + summary evidence/B3/timed-summary.json
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/B3"

ROUTES = ["/", "/solutions", "/solutions/startups", "/solutions/security-teams",
          "/solutions/enterprise", "/solutions/engineering-teams", "/how-it-works",
          "/report", "/writing", "/guides/ai-penetration-testing", "/contact"]
VP = (1440, 900)
TS = [(0, "t0"), (2, "t2"), (5, "t5"), (10, "t10")]

STATE_JS = r"""
(() => {
  const de = document.documentElement;
  const reveals = document.querySelectorAll('[data-reveal]');
  const isIn = document.querySelectorAll('[data-reveal].is-in');
  const canvases = Array.from(document.querySelectorAll('canvas')).map(c => {
    const r = c.getBoundingClientRect();
    return {w: Math.round(r.width), h: Math.round(r.height),
            y: Math.round(r.top + window.scrollY), id: (c.id || c.className || 'canvas').slice(0, 40)};
  });
  const hd = document.querySelector('header');
  const hr = hd ? hd.getBoundingClientRect() : null;
  return {scrollY: window.scrollY, docH: de.scrollHeight, docW: de.scrollWidth,
          js: de.classList.contains('js'),
          sections: document.querySelectorAll('main section').length,
          reveals: reveals.length, isIn: isIn.length, canvases,
          headerH: hr ? Math.round(hr.height) : null};
})()
"""

async def timed_route(browser, route):
    slug = (route.strip("/").replace("/", "-") or "home")
    ctx = await browser.new_context(viewport={"width": VP[0], "height": VP[1]})
    page = await ctx.new_page()
    console_errs, page_errs = [], []
    page.on("console", lambda m: console_errs.append(m.text[:200]) if m.type == "error" else None)
    page.on("pageerror", lambda e: page_errs.append(str(e)[:200]))
    samples = {}
    await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
    t0 = None
    start = asyncio.get_event_loop().time()
    for sec, name in TS:
        target = start + sec
        now = asyncio.get_event_loop().time()
        if now < target:
            await page.wait_for_timeout((target - now) * 1000)
        try:
            state = await page.evaluate(STATE_JS)
        except Exception as e:
            state = {"error": str(e)}
        await page.screenshot(path=f"{EV}/{slug}.{name}.png")
        samples[name] = state
    # full page at t10
    await page.screenshot(path=f"{EV}/{slug}.full-t10.png", full_page=True)
    out = {"route": route, "viewport": f"{VP[0]}x{VP[1]}", "samples": samples,
           "console_errors": console_errs, "page_errors": page_errs}
    with open(f"{EV}/{slug}.timed.json", "w") as f:
        json.dump(out, f, indent=1)
    await ctx.close()
    return out

async def main():
    os.makedirs(EV, exist_ok=True)
    summary = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for route in ROUTES:
            try:
                r = await timed_route(browser, route)
                s0, s10 = r["samples"].get("t0", {}), r["samples"].get("t10", {})
                dh = (s10.get("docH") or 0) - (s0.get("docH") or 0)
                js0, js10 = s0.get("js"), s10.get("js")
                print(f"{route:42} docH {s0.get('docH')}->{s10.get('docH')} (Δ{dh}) js:{js0}->{js10} "
                      f"reveal {s0.get('reveals')}/{s0.get('isIn')} -> {s10.get('reveals')}/{s10.get('isIn')} "
                      f"canvases t10={len(s10.get('canvases') or [])} errs={len(r['console_errors'])+len(r['page_errors'])}")
                summary.append(r)
            except Exception as e:
                print(f"{route:42} FAILED: {e}")
                summary.append({"route": route, "error": str(e)})
        await browser.close()
    with open(f"{EV}/timed-summary.json", "w") as f:
        json.dump(summary, f, indent=1)
    print("saved timed-summary.json")

if __name__ == "__main__":
    asyncio.run(main())
