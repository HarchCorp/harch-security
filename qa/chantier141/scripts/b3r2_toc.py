#!/usr/bin/env python3
"""B3r — clean /report sticky measurement (no smooth-scroll contamination).
html has scroll-behavior:smooth, so programmatic scrollTo animates. To measure
sticky engagement honestly: override scrollBehavior to auto, jump instantly,
confirm window.scrollY reached target, then measure the TOC rail (desktop) and
mobile section strip (mobile) viewport-tops. Save viewport shots at each stop.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/B3r"

MEASURE_JS = r"""
(() => {
  const toc = document.querySelector('.sticky.top-\\[88px\\]');
  const strip = document.querySelector('.rp-no-print.lg\\:hidden.sticky');
  const hd = document.querySelector('header.site-header');
  const g = (el) => el ? {top: Math.round(el.getBoundingClientRect().top),
                          h: Math.round(el.getBoundingClientRect().height),
                          y: Math.round(el.getBoundingClientRect().top + window.scrollY)} : null;
  return {scrollY: Math.round(window.scrollY), toc: g(toc), strip: g(strip), header: g(hd)};
})()
"""

async def main():
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp, w, h in (("desktop", 1440, 900), ("mobile", 390, 844)):
            ctx = await browser.new_context(viewport={"width": w, "height": h},
                                            is_mobile=(vp != "desktop"), has_touch=(vp != "desktop"))
            page = await ctx.new_page()
            await page.goto(BASE + "/report", wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(2500)
            await page.add_style_tag(content="html{scroll-behavior:auto !important}")
            doc_h = await page.evaluate("document.documentElement.scrollHeight")
            stops = [0, 600, 1400, 2600, 4200, 6000] if vp == "desktop" else [0, 600, 1400, 2600, 4200]
            series = []
            for y in stops:
                await page.evaluate(f"window.scrollTo(0, {y})")
                # confirm arrival
                for _ in range(20):
                    await page.wait_for_timeout(100)
                    sy = await page.evaluate("window.scrollY")
                    if abs(sy - y) <= 1:
                        break
                m = await page.evaluate(MEASURE_JS)
                m["target"] = y
                series.append(m)
                if y in (600, 2600):
                    await page.screenshot(path=f"{EV}/report.{vp}.clean-s{y}.png")
            out[vp] = {"docH": doc_h, "series": series}
            await ctx.close()
        await browser.close()
    with open(f"{EV}/report-toc-clean.json", "w") as f:
        json.dump(out, f, indent=1)
    for vp, d in out.items():
        print(f"=== /report {vp} docH={d['docH']} ===")
        for s in d["series"]:
            toc = s["toc"]; strip = s["strip"]
            print(f"scrollY={s['scrollY']:5}  tocTop={toc['top'] if toc else '-':>5}  "
                  f"stripTop={strip['top'] if strip else '-':>5}  headerTop={s['header']['top'] if s['header'] else '-'}")

asyncio.run(main())
