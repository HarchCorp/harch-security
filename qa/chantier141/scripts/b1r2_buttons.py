#!/usr/bin/env python3
"""B1r (Round 2) — dead-control sweep at mobile 390x844, all 11 routes.

Tap every VISIBLE button; detect effect via MutationObserver count, URL change,
scroll movement, aria state change. Buttons with zero effect are listed.
Internal link statuses resolved once site-wide.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
OUT = f"{ROOT}/qa/chantier141/evidence/B1r"
os.makedirs(OUT, exist_ok=True)
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
      "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box", "/how-it-works",
          "/report", "/contact", "/writing/anatomy-of-an-idor",
          "/guides/continuous-pentesting", "/status", "/security"]

MUTATION_SETUP = """window.__mut = 0;
new MutationObserver(m => { window.__mut += m.length; }).observe(document.documentElement,
  {subtree: true, childList: true, attributes: true, characterData: true});"""

BTN_INVENTORY = """() => {
  const out = [];
  const visible = el => { const cs = getComputedStyle(el); const r = el.getBoundingClientRect();
    return cs.display !== 'none' && cs.visibility !== 'hidden' && r.width > 4 && r.height > 4 &&
      (el.offsetParent || el.getClientRects().length > 0); };
  document.querySelectorAll('button, [role=button]').forEach((b) => {
    if (!visible(b)) return;
    const r = b.getBoundingClientRect();
    out.push({text: b.textContent.trim().replace(/\\s+/g,' ').slice(0,60) || b.getAttribute('aria-label') || '(icon)',
      y: Math.round(r.top + window.scrollY), rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      cls: (b.className || '').toString().slice(0, 60),
      cursor: getComputedStyle(b).cursor,
      isSubmit: b.type === 'submit'});
  });
  return out;
}"""


async def sweep_route(browser, route):
    ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                    is_mobile=True, has_touch=True, user_agent=UA)
    page = await ctx.new_page()
    res = {"route": route, "buttons": [], "console": [], "pageerrors": []}
    page.on("console", lambda m: res["console"].append(m.text[:200]) if m.type == "error" else None)
    page.on("pageerror", lambda e: res["pageerrors"].append(str(e)[:200]))
    try:
        await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(2200)
        await page.evaluate(MUTATION_SETUP)
        btns = await page.evaluate(BTN_INVENTORY)
        res["button_count"] = len(btns)
        hrefs = await page.evaluate("""() => Array.from(document.querySelectorAll('a[href]'))
            .map(a => a.getAttribute('href')).filter(h => h && !h.startsWith('#') && !h.startsWith('mailto') && !h.startsWith('tel') && !h.startsWith('http'))""")
        res["internal_hrefs"] = sorted(set(hrefs))
        for bi, b in enumerate(btns):
            if b["isSubmit"] and route == "/contact":
                res.setdefault("skipped", []).append("submit (tested in form battery)")
                continue
            try:
                gi = await page.evaluate("""(bi) => {
                  const visible = el => { const cs = getComputedStyle(el); const r = el.getBoundingClientRect();
                    return cs.display !== 'none' && cs.visibility !== 'hidden' && r.width > 4 && r.height > 4; };
                  const els = Array.from(document.querySelectorAll('button, [role=button]'));
                  let vi = -1;
                  for (let k = 0; k < els.length; k++) {
                    if (!visible(els[k])) continue;
                    vi++;
                    if (vi === bi) return k;
                  }
                  return -1;
                }""", bi)
                if gi is None or gi < 0:
                    raise Exception("button not found")
                target = page.locator("button, [role=button]").nth(gi)
                before = {"url": page.url, "scrollY": await page.evaluate("window.scrollY"),
                          "expanded": await target.get_attribute("aria-expanded"),
                          "pressed": await target.get_attribute("aria-pressed")}
                await page.evaluate("window.__mut = 0")
                try:
                    await target.scroll_into_view_if_needed(timeout=4000)
                except Exception:
                    pass
                await target.tap(timeout=6000)
                await page.wait_for_timeout(700)
                mut = await page.evaluate("window.__mut")
                after = {"url": page.url, "scrollY": await page.evaluate("window.scrollY"),
                         "expanded": await target.get_attribute("aria-expanded"),
                         "pressed": await target.get_attribute("aria-pressed")}
                detail = {"text": b["text"], "rect": b["rect"], "cursor": b["cursor"], "mutations": mut,
                          "url": after["url"] if after["url"] != before["url"] else None,
                          "scroll_moved": abs(after["scrollY"] - before["scrollY"]) > 60,
                          "aria_expanded": [before["expanded"], after["expanded"]] if before["expanded"] != after["expanded"] else None,
                          "aria_pressed": [before["pressed"], after["pressed"]] if before["pressed"] != after["pressed"] else None}
                detail["any_effect"] = bool(detail["mutations"] or detail["url"] or
                                           detail["scroll_moved"] or detail["aria_expanded"] or detail["aria_pressed"])
                res["buttons"].append(detail)
                if not detail["any_effect"]:
                    res.setdefault("suspected_dead", []).append({"text": b["text"], "rect": b["rect"], "cursor": b["cursor"], "route": route})
            except Exception as e:
                res["buttons"].append({"text": b["text"], "probe_error": str(e)[:140]})
    except Exception as e:
        res["error"] = str(e)[:300]
    try:
        await ctx.close()
    except Exception:
        pass
    return res


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        results = []
        all_hrefs = set()
        for r in ROUTES:
            rr = await sweep_route(browser, r)
            results.append(rr)
            all_hrefs.update(rr.get("internal_hrefs", []))
            dead = rr.get("suspected_dead", [])
            errs = [b for b in rr.get("buttons", []) if "probe_error" in b]
            print(f"{r}: buttons={rr.get('button_count')} suspected_dead={len(dead)} probe_errors={len(errs)} "
                  f"console_err={len(rr['console'])}", flush=True)
            for d in dead:
                print("   DEAD?:", json.dumps(d)[:170])
        await browser.close()
    with open(f"{OUT}/b1r2_buttons.json", "w") as f:
        json.dump({"routes": results}, f, indent=1)
    print("saved b1r2_buttons.json")

asyncio.run(main())
