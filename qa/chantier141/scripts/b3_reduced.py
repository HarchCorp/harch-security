#!/usr/bin/env python3
"""B3 — reduced-motion audit + CLS probe.
A) CLS: PerformanceObserver layout-shift entries during first 10s load (no scroll).
B) prefers-reduced-motion=reduce (via page.emulate_media):
   - [data-reveal] computed opacity must be 1 (visible without .is-in)
   - canvases: static (3s diff == 0) yet drawn (non-blank)
   - after scroll to bottom: all sections have visible text; no stuck-invisible content
   - scroll-behavior auto (no smooth jump)
Output: evidence/B3/<slug>.reduced.json
"""
import asyncio, json, os
from playwright.async_api import async_playwright
from PIL import Image, ImageChops

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/B3"
ROUTES = ["/", "/solutions", "/solutions/startups", "/solutions/security-teams",
          "/solutions/enterprise", "/solutions/engineering-teams", "/how-it-works",
          "/report", "/writing", "/guides/ai-penetration-testing", "/contact"]

CLS_JS = r"""
(() => new Promise(resolve => {
  let cls = 0, n = 0;
  try {
    const po = new PerformanceObserver(list => {
      for (const e of list.getEntries()) { if (e.value) { cls += e.value; n++; } }
    });
    po.observe({type: 'layout-shift', buffered: true});
    setTimeout(() => { po.disconnect(); resolve({cls: Math.round(cls*1000)/1000, events: n}); }, 1000);
  } catch (e) { resolve({cls: null, error: String(e)}); }
}))()
"""

async def cls_probe(browser, route):
    ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
    page = await ctx.new_page()
    await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
    await page.wait_for_timeout(9000)
    res = await page.evaluate(CLS_JS)
    await ctx.close()
    return res

def diff_px(a, b, thresh=8):
    ia, ib = Image.open(a).convert("L"), Image.open(b).convert("L")
    if ia.size != ib.size:
        return -1
    d = ImageChops.difference(ia, ib)
    return sum(d.histogram()[thresh + 1:])

async def reduced_route(browser, route):
    slug = (route.strip("/").replace("/", "-") or "home")
    ctx = await browser.new_context(viewport={"width": 1440, "height": 900},
                                     reduced_motion="reduce")
    page = await ctx.new_page()
    await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
    await page.wait_for_timeout(2500)
    reveal_state = await page.evaluate("""(() => {
      const els = Array.from(document.querySelectorAll('[data-reveal]'));
      return {total: els.length, hidden: els.filter(e => {
        const cs = getComputedStyle(e); return parseFloat(cs.opacity) < 0.9;
      }).map(e => (e.textContent||'').trim().slice(0, 40))};
    })()""")
    scroll_behavior = await page.evaluate("getComputedStyle(document.documentElement).scrollBehavior")
    # canvases: two shots 3s apart -> expect 0 diff (static frame) but not blank
    cvs = await page.evaluate("() => Array.from(document.querySelectorAll('canvas')).map((c,i)=>({i, w: Math.round(c.getBoundingClientRect().width), h: Math.round(c.getBoundingClientRect().height)}))")
    cv_results = []
    for c in cvs:
        try:
            el = page.locator("canvas").nth(c["i"])
            await page.evaluate("(y)=>window.scrollTo(0,Math.max(0,y-300))", c.get("y", 0) if "y" in c else 0)
            await page.wait_for_timeout(1000)
            a, b = f"{EV}/{slug}.rm-cv{c['i']}a.png", f"{EV}/{slug}.rm-cv{c['i']}b.png"
            await el.screenshot(path=a)
            await page.wait_for_timeout(3000)
            await el.screenshot(path=b)
            d = diff_px(a, b)
            ia = Image.open(a).convert("L")
            hist = ia.histogram()
            nonbg = ia.size[0] * ia.size[1] - max(hist)
            cv_results.append({"i": c["i"], "diff_px": d, "nonbg_px": nonbg,
                               "static_ok": d == 0, "drawn": nonbg > 20})
        except Exception as e:
            cv_results.append({"i": c["i"], "error": str(e)[:80]})
    # scroll to bottom: sections reachable & visible
    doc_h = await page.evaluate("document.documentElement.scrollHeight")
    await page.evaluate(f"window.scrollTo(0, {doc_h})")
    await page.wait_for_timeout(1400)
    bottom = await page.evaluate("""(() => {
      const secs = Array.from(document.querySelectorAll('main section'));
      const invisible = secs.filter(s => {
        const r = s.getBoundingClientRect();
        if (r.top > window.innerHeight) return false; // below fold, fine
        const cs = getComputedStyle(s);
        return parseFloat(cs.opacity) < 0.5;
      }).length;
      return {sections: secs.length, invisibleInView: invisible};
    })()""")
    await page.screenshot(path=f"{EV}/{slug}.reduced-bottom.png")
    await ctx.close()
    return {"route": route, "reveal": reveal_state, "scroll_behavior": scroll_behavior,
            "canvases": cv_results, "bottom": bottom}

async def main():
    os.makedirs(EV, exist_ok=True)
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        # A) CLS during load
        for route in ROUTES:
            try:
                cls = await cls_probe(browser, route)
                out.setdefault(route, {})["cls"] = cls
                print(f"{route:42} CLS(load,10s)={cls}")
            except Exception as e:
                print(f"{route:42} CLS failed {str(e)[:60]}")
        # B) reduced motion
        for route in ROUTES:
            try:
                r = await reduced_route(browser, route)
                out[route]["reduced"] = r
                hid = r["reveal"]["hidden"]
                cvline = " ".join(f"cv{c['i']}:{'static' if c.get('static_ok') else 'MOVING'}" for c in r["canvases"])
                print(f"{route:42} RM: hidden_reveals={len(hid)} sb={r['scroll_behavior']} {cvline} bottom={r['bottom']}")
            except Exception as e:
                print(f"{route:42} RM failed {str(e)[:60]}")
        await browser.close()
    with open(f"{EV}/reduced-motion.json", "w") as f:
        json.dump(out, f, indent=1)

if __name__ == "__main__":
    asyncio.run(main())
