#!/usr/bin/env python3
"""Chantier 141 — post-fix local verification against http://localhost:3111."""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "http://localhost:3111"
EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/fixcheck"
os.makedirs(EV, exist_ok=True)
OUT = "/home/z/my-project/harch-security/qa/chantier141/registry/fixcheck.json"


async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # 1. hero console windows — no clipped children anymore
        ctx = await browser.new_context(viewport={"width": 390, "height": 844})
        pm = await ctx.new_page()
        mob = {}
        for route in ["/platform/white-box", "/platform/black-box", "/platform/code-review", "/platform/agents"]:
            await pm.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await pm.wait_for_timeout(1500)
            mob[route] = await pm.evaluate(r"""
(() => {
  let worst = 0, worstInfo = null, total = 0;
  for (const el of document.querySelectorAll('main *')) {
    const cs = getComputedStyle(el);
    const h = el.getBoundingClientRect().height;
    if (h < 120 || (cs.overflowY !== 'hidden' && cs.overflowX !== 'hidden')) continue;
    for (const child of el.querySelectorAll('*')) {
      const r = child.getBoundingClientRect(), er = el.getBoundingClientRect();
      if (r.height > 2 && r.bottom > er.bottom + 1 && r.top < er.bottom - 4) {
        total++;
        const by = Math.round(r.bottom - er.bottom);
        if (by > worst) { worst = by; worstInfo = (child.textContent||'').trim().slice(0,40); }
      }
    }
  }
  return {clippedChildren: total, worst: worst, worstText: worstInfo};
})()""")
        res["mobile_windows"] = mob
        await pm.close()
        await ctx.close()

        # 2. duplicate sequence label gone
        ctxd = await browser.new_context(viewport={"width": 1440, "height": 900})
        pd = await ctxd.new_page()
        dup = {}
        for route in ["/solutions/enterprise", "/solutions/security-teams"]:
            await pd.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await pd.wait_for_timeout(1200)
            dup[route] = await pd.evaluate(r"""
(() => Array.from(document.querySelectorAll('main *')).filter(e =>
  e.childElementCount === 0 && /sequence · 0\d steps/i.test((e.textContent||'').trim())
).map(e => ({t: e.textContent.trim(), fs: getComputedStyle(e).fontSize})))()""")
        res["sequence_labels"] = dup

        # 3. contact select styled + INCIDENT chip
        await pd.goto(BASE + "/contact", wait_until="networkidle", timeout=60000)
        await pd.wait_for_timeout(800)
        res["contact"] = await pd.evaluate(r"""
(() => {
  const sel = document.querySelector('select');
  const cs = sel ? getComputedStyle(sel) : null;
  return {selectAppearance: cs ? cs.appearance : null,
          selectBg: cs ? cs.backgroundImage.slice(0, 60) : null,
          selectFs: cs ? cs.fontSize : null};
})()""")
        await pd.close()
        await ctxd.close()

        # 4. capture fixed routes for the record
        ctxc = await browser.new_context(viewport={"width": 1440, "height": 900})
        pc = await ctxc.new_page()
        for route, name in [("/platform/black-box", "blackbox"), ("/solutions/enterprise", "enterprise"), ("/contact", "contact")]:
            await pc.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await pc.wait_for_timeout(2500)
            await pc.screenshot(path=f"{EV}/{name}.desktop.png", full_page=True)
        await pc.close()
        ctxm = await browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        pcm = await ctxm.new_page()
        for route, name in [("/platform/code-review", "codereview"), ("/platform/white-box", "whitebox"), ("/writing", "writing")]:
            await pcm.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await pcm.wait_for_timeout(2500)
            await pcm.screenshot(path=f"{EV}/{name}.mobile.png", full_page=True)
        await pcm.close()
        await ctxm.close()
        await browser.close()

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1)[:3500])


asyncio.run(main())
