#!/usr/bin/env python3
"""B3r (round 2) — reveal system re-verification on production.

Per route+viewport, three phases:
  A. slow-scroll: scroll to bottom in 600px steps, settle, then measure every
     [data-reveal]: is-in class, computed opacity, transform. Any element
     still opacity<0.99 after a full slow scroll = stuck reveal (defect).
  B. fast-jump: fresh load, instant scrollTo(bottom), wait, measure — every
     reveal including skipped-past (above-viewport) ones must be is-in
     (regression check for the chantier-126 fast-jump bug).
  C. reduced-motion: fresh load under emulate_media(reduce), no scroll —
     below-fold [data-reveal] computed opacity must be 1 per design intent
     (CSS comment: "never a visibility dependency").

Output: evidence/B3r/reveals.json + per-route stuck-reveal crops.
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/B3r"
os.makedirs(EV, exist_ok=True)

DESKTOP = ["/", "/solutions", "/solutions/startups", "/solutions/security-teams",
           "/solutions/engineering-teams", "/solutions/enterprise", "/how-it-works",
           "/report", "/writing", "/guides/ai-penetration-testing", "/contact"]
MOBILE = ["/", "/how-it-works", "/guides/ai-penetration-testing"]

MEASURE_JS = r"""
(() => {
  const els = document.querySelectorAll('[data-reveal]');
  return Array.from(els).map((el, i) => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    return {i, isIn: el.classList.contains('is-in'),
            opacity: parseFloat(cs.opacity),
            transform: cs.transform === 'none' ? null : cs.transform.slice(0, 40),
            delay: cs.transitionDelay,
            text: (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 60),
            top: Math.round(r.top + window.scrollY), h: Math.round(r.height)};
  });
})()
"""

async def reveal_phase(page, route, vp, phase):
    doc_h = await page.evaluate("document.documentElement.scrollHeight")
    if phase == "A":  # slow scroll to bottom
        y = 0
        while y < doc_h:
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(280)
            y += 600
        await page.evaluate(f"window.scrollTo(0, {doc_h})")
        await page.wait_for_timeout(1200)
    elif phase == "B":  # instant jump to bottom
        await page.evaluate(f"window.scrollTo(0, {doc_h})")
        await page.wait_for_timeout(1000)
    # phase C: no scroll at all
    m = await page.evaluate(MEASURE_JS)
    vh = 900 if vp == "desktop" else 844
    stuck = [x for x in m if x["opacity"] < 0.99 or not x["isIn"]]
    below_fold_unrevealed = [x for x in m if not x["isIn"] and x["top"] > vh]
    return {"route": route, "vp": vp, "phase": phase, "docH": doc_h,
            "total": len(m),
            "isInCount": sum(1 for x in m if x["isIn"]),
            "stuck": stuck, "below_fold_unrevealed_n": len(below_fold_unrevealed),
            "samples": m}


async def run_route(p, route, vp):
    out = []
    slug = (route.strip("/").replace("/", "-") or "home")
    for attempt in (1, 2):
        try:
            browser = await p.chromium.launch(headless=True)
            w, h = (1440, 900) if vp == "desktop" else (390, 844)
            ctx = await browser.new_context(viewport={"width": w, "height": h},
                                            is_mobile=(vp != "desktop"), has_touch=(vp != "desktop"))
            page = await ctx.new_page()
            # Phase A
            await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(3000)
            a = await reveal_phase(page, route, vp, "A")
            out.append(a)
            # Phase B (fresh load; 2.2s settle — is-in propagates + up to
            # 0.65s transitions with stagger delays must finish: jumpdiag
            # showed everything revealed by t+2s)
            page2 = await ctx.new_page()
            await page2.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page2.wait_for_timeout(1200)
            b = await reveal_phase(page2, route, vp, "B")
            b["wait_ms"] = 1000
            b2 = await reveal_phase(page2, route, vp, "B")
            b2["wait_ms"] = 2200
            out.append(b2)
            # Phase C — reduced motion, no scroll
            page3 = await ctx.new_page()
            await page3.emulate_media(reduced_motion="reduce")
            await page3.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page3.wait_for_timeout(2000)
            c = await reveal_phase(page3, route, vp, "C")
            out.append(c)
            # evidence crop of phase-A stuck reveals
            if a["stuck"]:
                try:
                    await page.evaluate(f"window.scrollTo(0, {max(0, a['stuck'][0]['top'] - 200)})")
                    await page.wait_for_timeout(500)
                    await page.screenshot(path=f"{EV}/{slug}.{vp}.stuck-reveal.png")
                except Exception:
                    pass
            await ctx.close()
            await browser.close()
            return out
        except Exception as e:
            try:
                await ctx.close(); await browser.close()
            except Exception:
                pass
            print(f"  {route} {vp} attempt{attempt} FAILED: {str(e)[:100]}", flush=True)
            await asyncio.sleep(6)
    return out


async def main():
    routes_filter = sys.argv[1].split(",") if len(sys.argv) > 1 else None
    results = []
    async with async_playwright() as p:
        jobs = [("desktop", r) for r in DESKTOP] + [("mobile", r) for r in MOBILE]
        for vp, route in jobs:
            if routes_filter and route not in routes_filter:
                continue
            res = await run_route(p, route, vp)
            if res:
                for ph in res:
                    flag = "OK" if (not ph["stuck"] and ph["isInCount"] == ph["total"]) else "ISSUE"
                    print(f"{route:38} {vp:8} {ph['phase']} total={ph['total']:3} isIn={ph['isInCount']:3} "
                          f"stuck={len(ph['stuck']):3} belowFoldUnrev={ph['below_fold_unrevealed_n']} [{flag}]", flush=True)
                results.extend(res)
    with open(f"{EV}/reveals.json", "w") as f:
        json.dump(results, f, indent=1)
    print(f"saved {EV}/reveals.json")


if __name__ == "__main__":
    asyncio.run(main())
