#!/usr/bin/env python3
"""B1 — mobile menu deep probe (crash-resilient: fresh browser per route).

For every assigned route: open burger, verify drawer visibility, body scroll
lock (real scroll attempt), link inventory, close via burger, verify restored.
Then from home: click EVERY drawer link and verify navigation destination.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
OUT = f"{ROOT}/qa/chantier141/evidence/B1"
os.makedirs(OUT, exist_ok=True)

ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box", "/how-it-works",
          "/report", "/contact", "/writing/anatomy-of-an-idor",
          "/guides/continuous-pentesting", "/status", "/security"]

UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
      "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

DRAWER_JS = """() => {
  const d = document.querySelector('div[class*="fixed inset-0"]');
  if (!d) return null;
  const cs = getComputedStyle(d);
  const links = Array.from(d.querySelectorAll('a')).map(a => ({
    text: a.textContent.trim().replace(/\\s+/g,' ').slice(0,50), href: a.getAttribute('href')}));
  return {ariaHidden: d.getAttribute('aria-hidden'), inert: d.inert,
          transform: cs.transform, display: cs.display, links};
}"""


async def fresh(browser):
    ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                    is_mobile=True, has_touch=True, user_agent=UA)
    page = await ctx.new_page()
    console, perr, crashed = [], [], []
    page.on("console", lambda m: console.append({"t": m.type, "x": m.text[:200]}) if m.type == "error" else None)
    page.on("pageerror", lambda e: perr.append(str(e)[:200]))
    page.on("crash", lambda: crashed.append(True))
    return ctx, page, console, perr, crashed


async def with_page(fn, route):
    """Run fn(page) with a fresh browser; retry once on renderer crash."""
    for attempt in (1, 2):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            try:
                ctx, page, console, perr, crashed = await fresh(browser)
                out = await fn(page, route)
                out["console"] = console; out["pageerrors"] = perr
                if crashed:
                    out["renderer_crash"] = True
                await browser.close()
                return out
            except Exception as e:
                if attempt == 1:
                    print(f"  retry after error on {route}: {str(e)[:120]}", flush=True)
                    try:
                        await browser.close()
                    except Exception:
                        pass
                    continue
                try:
                    await browser.close()
                except Exception:
                    pass
                return {"route": route, "error": str(e)[:300]}
    return {"route": route, "error": "unreachable"}


async def menu_probe_page(page, route):
    res = {"route": route, "steps": []}
    await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
    await page.wait_for_timeout(2200)
    burger = page.locator("button[aria-label='Open menu']").first
    if not await burger.count():
        res["steps"].append({"step": "burger-missing"})
        return res
    # ---- open
    await burger.click()
    await page.wait_for_timeout(800)
    st = await page.evaluate(DRAWER_JS)
    await page.evaluate("window.scrollTo(0, 400)")
    await page.wait_for_timeout(250)
    scrollY = await page.evaluate("window.scrollY")
    bodyOverflow = await page.evaluate("document.body.style.overflow")
    res["steps"].append({"step": "open", "ariaHidden": st["ariaHidden"], "inert": st["inert"],
                         "transform": st["transform"], "links": len(st["links"]),
                         "scrollY_after_forced_scroll": scrollY, "body_overflow": bodyOverflow,
                         "scroll_lock_ok": bodyOverflow == "hidden" and scrollY == 0})
    res["menu_links"] = st["links"]
    slug = route.strip("/").replace("/", "-") or "home"
    await page.screenshot(path=f"{OUT}/{slug}.mobile.menu-open.png")
    # ---- drawer inner scroll (CTA reachability)
    await page.evaluate("""() => { const d = document.querySelector('div[class*="fixed inset-0"] > div');
        if (d) d.scrollTop = d.scrollHeight; }""")
    await page.wait_for_timeout(300)
    ctas = await page.evaluate("""() => {
      const d = document.querySelector('div[class*="fixed inset-0"]');
      const links = d.querySelectorAll('a');
      const last = links[links.length-1];
      const r = last.getBoundingClientRect();
      return {last_link: last.textContent.trim().slice(0,40),
              inViewport: r.top < window.innerHeight && r.bottom > 0};
    }""")
    res["steps"].append({"step": "drawer-scroll", **ctas})
    # ---- close via burger
    await page.locator("button[aria-label='Close menu']").first.click()
    await page.wait_for_timeout(700)
    st2 = await page.evaluate(DRAWER_JS)
    await page.evaluate("window.scrollTo(0, 300)")
    await page.wait_for_timeout(200)
    scrollY2 = await page.evaluate("window.scrollY")
    res["steps"].append({"step": "close", "ariaHidden": st2["ariaHidden"], "inert": st2["inert"],
                         "transform": st2["transform"], "scrollY_after_close": scrollY2,
                         "close_ok": st2["ariaHidden"] == "true" and bool(st2["inert"])})
    await page.screenshot(path=f"{OUT}/{slug}.mobile.menu-closed.png")
    # ---- Esc while open (informational)
    await burger.click(); await page.wait_for_timeout(600)
    await page.keyboard.press("Escape"); await page.wait_for_timeout(400)
    st3 = await page.evaluate(DRAWER_JS)
    res["steps"].append({"step": "esc-while-open", "still_open": st3["ariaHidden"] == "false",
                         "note": "Esc does not close mobile drawer (Esc wired to mega-menu only)"})
    return res


async def destinations_page(page, route_unused):
    out = {"from": "/", "checks": []}
    await page.goto(BASE + "/", wait_until="domcontentloaded", timeout=45000)
    await page.wait_for_timeout(2200)
    await page.locator("button[aria-label='Open menu']").first.click()
    await page.wait_for_timeout(800)
    st = await page.evaluate(DRAWER_JS)
    links = st["links"]
    await page.locator("button[aria-label='Close menu']").first.click()
    await page.wait_for_timeout(500)
    for i, L in enumerate(links):
        href = L["href"]
        try:
            await page.locator("button[aria-label='Open menu']").first.click()
            await page.wait_for_timeout(800)
            a = page.locator('div[class*="fixed inset-0"] a').nth(i)
            await a.click(timeout=9000)
            await page.wait_for_timeout(2000)
            final = page.url
            title = await page.title()
            dsel = await page.evaluate("""() => { const d=document.querySelector('div[class*="fixed inset-0"]');
                return d? d.getAttribute('aria-hidden') : 'gone' }""")
            out["checks"].append({"i": i, "text": L["text"], "href": href,
                                  "final": final.replace(BASE, ""),
                                  "match": final.rstrip("/") == (BASE + href).rstrip("/"),
                                  "title": title[:60], "drawer_state_after": dsel})
            await page.goto(BASE + "/", wait_until="domcontentloaded")
            await page.wait_for_timeout(1500)
        except Exception as e:
            out["checks"].append({"i": i, "text": L["text"], "href": href, "error": str(e)[:160]})
            try:
                await page.goto(BASE + "/", wait_until="domcontentloaded")
                await page.wait_for_timeout(1500)
            except Exception:
                pass
    return out


async def main():
    results = []
    for r in ROUTES:
        results.append(await with_page(menu_probe_page, r))
        print(f"menu probe done: {r}", flush=True)
    dest = await with_page(destinations_page, "/")
    with open(f"{OUT}/b1_menu.json", "w") as f:
        json.dump({"routes": results, "link_destinations": dest}, f, indent=1)
    for r in results:
        print(f"\n== {r['route']}")
        for s in r.get("steps", []):
            print("  ", json.dumps(s)[:230])
    bad = [c for c in dest.get("checks", []) if not c.get("match")]
    print(f"\nlink destinations: {len(dest.get('checks', []))} checked, mismatches={len(bad)}")
    for c in bad:
        print("  MISMATCH:", json.dumps(c)[:220])


asyncio.run(main())
