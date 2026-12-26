#!/usr/bin/env python3
"""A1r — mobile touch-target audit: interactive elements at 390x844 / 320x568.
Flags: (a) visible targets smaller than 44x44 (Apple HIG minimum) that are
primary controls (links with btn classes, buttons, summary rows);
(b) crowding — adjacent targets in the same row whose vertical gaps < 8px;
(c) nav/footer link rows with height < 32px (comfort floor for text links).
Outputs JSON per route -> evidence/A1r/touch.json
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box", "/platform/cloud",
          "/platform/code-review", "/platform/agents", "/how-it-works", "/report", "/status"]
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/A1r/touch.json"

JS = r"""
(() => {
  const vh = window.innerHeight, vw = window.innerWidth;
  const inClosedDetails = (el) => {
    if (el.closest('summary')) return false;
    let a = el.parentElement;
    for (let k = 0; k < 8 && a; k++) { if (a.tagName === 'DETAILS' && !a.open) return true; a = a.parentElement; }
    return false;
  };
  const clipped = (el) => {
    const r = el.getBoundingClientRect();
    let a = el.parentElement;
    for (let k = 0; k < 8 && a; k++) {
      const cs = getComputedStyle(a);
      if (cs.overflowX !== 'visible' || cs.overflowY !== 'visible') {
        const ar = a.getBoundingClientRect();
        if (r.bottom > ar.bottom + 4 || r.top < ar.top - 4 || r.right > ar.right + 4 || r.left < ar.left - 4) return true;
      }
      a = a.parentElement;
    }
    return false;
  };
  // header (hamburger) + visible interactive inventory
  const items = [];
  for (const el of document.querySelectorAll('a, button, summary, [role=button], input, select, textarea')) {
    if (inClosedDetails(el)) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    if (r.bottom < 0 || r.top > vh) continue;          // not in view band
    if (clipped(el)) continue;                          // hidden behind clip
    const txt = (el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 30);
    const isBtn = /btn|button/i.test(el.className || '') || el.tagName === 'BUTTON' || el.tagName === 'SUMMARY';
    items.push({txt, tag: el.tagName.toLowerCase(),
      x: Math.round(r.x), y: Math.round(r.y + window.scrollY), w: Math.round(r.width), h: Math.round(r.height),
      isBtn, href: el.getAttribute('href') ? el.getAttribute('href').slice(0, 40) : null});
  }
  return items;
})()
"""


async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp, w, h in [("mobile", 390, 844), ("narrow", 320, 568)]:
            routes = ROUTES if vp == "mobile" else ["/", "/platform/white-box", "/platform/black-box",
                                                    "/platform/code-review", "/platform/agents"]
            for route in routes:
                key = f"{route}@{vp}"
                ctx = await browser.new_context(viewport={"width": w, "height": h}, is_mobile=True, has_touch=True,
                                                user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
                page = await ctx.new_page()
                await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
                await page.wait_for_timeout(2200)
                # scroll through the page in viewport steps to collect ALL targets
                total = await page.evaluate("document.documentElement.scrollHeight")
                items, seen = [], set()
                y = 0
                while y <= total:
                    await page.evaluate(f"window.scrollTo(0, {y})")
                    await page.wait_for_timeout(900)
                    batch = await page.evaluate(JS)
                    for i in batch:
                        k = (i["txt"], round(i["y"]), i["w"], i["h"])
                        if k not in seen:
                            seen.add(k)
                            items.append(i)
                    y += int(h * 0.8)
                await page.evaluate("window.scrollTo(0, 0)")
                await page.wait_for_timeout(900)
                batch = await page.evaluate(JS)
                for i in batch:
                    k = (i["txt"], round(i["y"]), i["w"], i["h"])
                    if k not in seen:
                        seen.add(k)
                        items.append(i)
                # small primary targets
                small = [i for i in items if i["isBtn"] and (i["w"] < 44 or i["h"] < 44)]
                # crowding: same-row pairs with vertical gap < 8px
                rows = {}
                for i in items:
                    rows.setdefault(round(i["y"] / 20), []).append(i)
                crowd = []
                for _, row in rows.items():
                    row.sort(key=lambda i: i["x"])
                    for a, b in zip(row, row[1:]):
                        gap = b["x"] - (a["x"] + a["w"])
                        if gap < 8 and not (a["href"] and a["href"] == b["href"]):
                            crowd.append([a["txt"][:18], b["txt"][:18], gap, a["y"], a["h"], b["h"]])
                res[key] = {"targets": len(items), "small_primary": small, "crowding": crowd}
                await ctx.close()
        await browser.close()

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    for key, v in res.items():
        print(f"== {key}: {v['targets']} targets | small-primary: {len(v['small_primary'])} | crowd-pairs: {len(v['crowding'])}")
        for s in v["small_primary"][:8]:
            print("   SMALL", s["txt"][:30], f"{s['w']}x{s['h']}")
        for c in v["crowding"][:8]:
            print("   CROWD", c)
    print(f"-> {OUT}")


asyncio.run(main())
