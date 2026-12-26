#!/usr/bin/env python3
"""B1 — dead-control sweep + internal link destination check at mobile 390px.

For every route: click every VISIBLE button (tap), detect effect via
MutationObserver / URL / aria state / focus. Then resolve every unique
internal <a href> site-wide via navigation and record HTTP status.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
OUT = f"{ROOT}/qa/chantier141/evidence/B1"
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
  document.querySelectorAll('button, [role=button]').forEach((b, i) => {
    if (!visible(b)) return;
    const r = b.getBoundingClientRect();
    out.push({i: out.length, text: b.textContent.trim().replace(/\\s+/g,' ').slice(0,60) || b.getAttribute('aria-label') || '(icon)',
      id: b.id || null, y: Math.round(r.top + window.scrollY),
      cls: (b.className || '').toString().slice(0, 60),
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
    slug = route.strip("/").replace("/", "-") or "home"
    try:
        await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(2200)
        await page.evaluate(MUTATION_SETUP)
        btns = await page.evaluate(BTN_INVENTORY)
        res["button_count"] = len(btns)
        hrefs = await page.evaluate("""() => Array.from(document.querySelectorAll('a[href]'))
            .map(a => a.getAttribute('href')).filter(h => h && !h.startsWith('#') && !h.startsWith('mailto') && !h.startsWith('tel') && !h.startsWith('http'))""")
        res["internal_hrefs"] = sorted(set(hrefs))
        skipped = 0
        for bi, b in enumerate(btns):
            if b["isSubmit"] and route == "/contact":
                skipped += 1
                continue  # submit tested separately
            try:
                loc = page.locator("button, [role=button]").filter(visible=False)
                btn = page.locator("button, [role=button]").nth(0)
                # re-locate by text position in visible order
                btn = page.evaluate_handle(BTN_INVENTORY)  # no-op placeholder
            except Exception:
                pass
            # click by nth-of-all matching visible index
            try:
                all_btns = page.locator("button, [role=button]")
                # find the visible button at global index: recompute mapping
                gi = await page.evaluate(f"""() => {{
                  const visible = el => {{ const cs = getComputedStyle(el); const r = el.getBoundingClientRect();
                    return cs.display !== 'none' && cs.visibility !== 'hidden' && r.width > 4 && r.height > 4; }};
                  const els = Array.from(document.querySelectorAll('button, [role=button]'));
                  let vi = -1;
                  for (let k = 0; k < els.length; k++) {{
                    if (!visible(els[k])) continue;
                    vi++;
                    if (vi === {bi}) return k;
                  }}
                  return -1;
                }}""")
                if gi is None or gi < 0:
                    raise Exception("button not found")
                target = all_btns.nth(gi)
                before = {"url": page.url, "mut": 0, "scrollY": await page.evaluate("window.scrollY"),
                          "expanded": await target.get_attribute("aria-expanded"),
                          "pressed": await target.get_attribute("aria-pressed")}
                await page.evaluate("window.__mut = 0")
                await target.scroll_into_view_if_needed(timeout=6000)
                await target.tap(timeout=6000)
                await page.wait_for_timeout(700)
                mut = await page.evaluate("window.__mut")
                after = {"url": page.url, "scrollY": await page.evaluate("window.scrollY"),
                         "expanded": await target.get_attribute("aria-expanded"),
                         "pressed": await target.get_attribute("aria-pressed")}
                detail = {"text": b["text"], "mutations": mut,
                          "url": after["url"] if after["url"] != before["url"] else None,
                          "scroll_moved": abs(after["scrollY"] - before["scrollY"]) > 60,
                          "aria_expanded": (before["expanded"], after["expanded"]) if before["expanded"] != after["expanded"] else None,
                          "aria_pressed": (before["pressed"], after["pressed"]) if before["pressed"] != after["pressed"] else None,
                          "console_error_burst": None}
                detail["any_effect"] = bool(detail["mutations"] or detail["url"] or
                                           detail["scroll_moved"] or detail["aria_expanded"] or detail["aria_pressed"])
                res["buttons"].append(detail)
                if not detail["any_effect"]:
                    res.setdefault("suspected_dead", []).append({"text": b["text"], "y": b["y"], "route": route})
            except Exception as e:
                res["buttons"].append({"text": b["text"], "probe_error": str(e)[:140]})
        res["skipped_submit"] = skipped
    except Exception as e:
        res["error"] = str(e)[:300]
    try:
        await ctx.close()
    except Exception:
        pass
    return res


async def link_status_check(browser, hrefs):
    ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                    is_mobile=True, has_touch=True, user_agent=UA)
    page = await ctx.new_page()
    out = []
    for h in hrefs:
        try:
            resp = await page.goto(BASE + h, wait_until="domcontentloaded", timeout=30000)
            title = await page.title()
            out.append({"href": h, "status": resp.status if resp else None, "title": title[:50]})
        except Exception as e:
            out.append({"href": h, "error": str(e)[:120]})
    try:
        await ctx.close()
    except Exception:
        pass
    return out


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
                print("   DEAD?:", json.dumps(d)[:200])
            for e in errs[:4]:
                print("   ERR:", json.dumps(e)[:160])
        hrefs = sorted(all_hrefs)
        print(f"\nunique internal hrefs across routes: {len(hrefs)}", flush=True)
        statuses = await link_status_check(browser, hrefs)
        await browser.close()
    bad_links = [s for s in statuses if s.get("status") != 200 or "error" in s]
    print(f"link status check: {len(statuses)} checked, non-200/errors: {len(bad_links)}")
    for b in bad_links:
        print("   BAD:", json.dumps(b)[:200])
    with open(f"{OUT}/b1_buttons.json", "w") as f:
        json.dump({"routes": results, "link_statuses": statuses}, f, indent=1)
    print("saved b1_buttons.json")

asyncio.run(main())
