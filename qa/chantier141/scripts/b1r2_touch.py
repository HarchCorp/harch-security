#!/usr/bin/env python3
"""B1r (Round 2) — touch target audit + hover-gated content probe at 390x844.

Per route (all 11):
  A. Touch targets: visible tappable controls (button, summary, [role=tab],
     [role=button], a with only an svg/icon child, nav rail buttons) measured;
     flag any under 32px in BOTH tap dimension that are actual discrete
     controls (not inline text links).
  B. Hover-gate: elements whose opacity/visibility only switches on
     group-hover (content unreachable on touch devices).
  C. Sticky header / burger overlap with content at top scroll (hover-trap N/A
     on touch: verify no menus depend on mouse hover - check that no nav
     dropdown is present at mobile, i.e. nav links only reachable in drawer).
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

TOUCH_JS = r"""
(() => {
  const vw = window.innerWidth, vh = window.innerHeight;
  const out = {targets: [], hoverGated: [], navDropdownAtMobile: false};
  const visible = (el) => { const cs = getComputedStyle(el);
    if (cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0) return false;
    const r = el.getBoundingClientRect();
    return r.width>0 && r.height>0 && r.bottom>0 && r.top<vh; };
  // A. touch targets
  const sel = 'button, summary, [role=tab], [role=button], a[aria-label]';
  document.querySelectorAll(sel).forEach(el => {
    if (!visible(el)) return;
    // skip elements inside the closed drawer (offscreen fixed overlay)
    if (el.closest('div[aria-hidden="true"]')) return;
    const r = el.getBoundingClientRect();
    const text = (el.textContent || '').trim().replace(/\s+/g,' ').slice(0,40);
    const onlyIcon = !text && el.querySelector('svg, img');
    if (r.width > 0 && r.height < 32) {
      out.targets.push({tag: el.tagName.toLowerCase(), text: text || '(icon)',
        onlyIcon: !!onlyIcon, rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
        cls: (el.className||'').toString().slice(0,60)});
    }
  });
  // B. hover-gated content: opacity-0 + group-hover:opacity-* pattern
  document.querySelectorAll('*').forEach(el => {
    const cls = (el.getAttribute('class') || '');
    if (/group-hover:/.test(cls) && /(opacity|visible|translate)/.test(cls)) {
      const cs = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      if (r.width>0 && r.height>0) {
        const hasText = (el.textContent||'').trim().length > 0;
        const isLink = !!el.closest('a,button') || el.tagName === 'A';
        out.hoverGated.push({cls: cls.slice(0,120), text: (el.textContent||'').trim().slice(0,40),
                              hasText, isLink,
                              rect:[Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]});
      }
    }
  });
  // C. desktop hover nav presence at mobile width
  const nav = document.querySelector('header nav');
  if (nav) {
    const r = nav.getBoundingClientRect();
    out.navDropdownAtMobile = r.width > 0 && getComputedStyle(nav).display !== 'none';
    out.headerNav = {display: getComputedStyle(nav).display, w: Math.round(r.width)};
  }
  return out;
})()
"""


async def run_route(route):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                        is_mobile=True, has_touch=True, user_agent=UA)
        page = await ctx.new_page()
        res = {"route": route, "targets": [], "hoverGated": [], "console": [], "pageerrors": []}
        page.on("console", lambda m: res["console"].append(m.text[:200]) if m.type == "error" else None)
        page.on("pageerror", lambda e: res["pageerrors"].append(str(e)[:200]))
        try:
            await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
            await page.wait_for_timeout(2200)
            data = await page.evaluate(TOUCH_JS)
            res["targets"] = data["targets"]
            res["hoverGated"] = data["hoverGated"]
            res["navDropdownAtMobile"] = data["navDropdownAtMobile"]
            res["headerNav"] = data.get("headerNav")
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
        print(f"{r}: small_targets={len(rr.get('targets', []))} hover_gated={len(rr.get('hoverGated', []))} "
              f"nav_at_mobile={rr.get('navDropdownAtMobile')} console_err={len(rr.get('console', []))}", flush=True)
    with open(f"{OUT}/b1r2_touch.json", "w") as f:
        json.dump(allres, f, indent=1)
    print("saved b1r2_touch.json")

asyncio.run(main())
