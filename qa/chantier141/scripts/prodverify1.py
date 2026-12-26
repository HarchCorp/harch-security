#!/usr/bin/env python3
"""Chantier 141 — PRODUCTION verification after round-1 deploy (c4aa9d5)."""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/registry/prodverify1.json"
EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/fixcheck"
os.makedirs(EV, exist_ok=True)


async def clipcheck(page):
    return await page.evaluate(r"""
(() => {
  let worst = 0, n = 0;
  for (const el of document.querySelectorAll('main *')) {
    const cs = getComputedStyle(el);
    const h = el.getBoundingClientRect().height;
    if (h < 120 || (cs.overflowY !== 'hidden' && cs.overflowX !== 'hidden')) continue;
    for (const child of el.querySelectorAll('*')) {
      const r = child.getBoundingClientRect(), er = el.getBoundingClientRect();
      if (r.height > 2 && r.bottom > er.bottom + 8 && r.top < er.bottom - 8) {
        n++;
        worst = Math.max(worst, Math.round(r.bottom - er.bottom));
      }
    }
  }
  return {clipped: n, worst: worst};
})()""")


async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # --- mobile windows on production ---
        ctxm = await browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        pm = await ctxm.new_page()
        mob = {}
        for route in ["/platform/white-box", "/platform/black-box", "/platform/code-review", "/platform/agents"]:
            await pm.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await pm.wait_for_timeout(2000)
            mob[route] = await clipcheck(pm)
        res["mobile_windows"] = mob
        await pm.close()
        await ctxm.close()

        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        pg = await ctx.new_page()

        # --- desktop windows ---
        desk = {}
        for route in ["/platform/black-box", "/platform/code-review"]:
            await pg.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await pg.wait_for_timeout(2000)
            desk[route] = await clipcheck(pg)
        res["desktop_windows"] = desk

        # --- duplicate sequence label ---
        seq = {}
        for route in ["/solutions/enterprise", "/solutions/security-teams", "/solutions/startups", "/solutions/engineering-teams"]:
            await pg.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await pg.wait_for_timeout(1500)
            seq[route] = await pg.evaluate(r"""
(() => Array.from(document.querySelectorAll('main *')).filter(e =>
  e.childElementCount === 0 && /sequence · 0\d steps/i.test((e.textContent||'').trim())
).length)()""")
        res["sequence_label_count"] = seq

        # --- contact select ---
        await pg.goto(BASE + "/contact", wait_until="networkidle", timeout=60000)
        await pg.wait_for_timeout(1200)
        res["contact_select"] = await pg.evaluate(r"""
(() => { const s = document.querySelector('select'); const cs = getComputedStyle(s);
  return {appearance: cs.appearance, hasChevron: cs.backgroundImage.includes('svg'), ff: cs.fontFamily.slice(0,20)}; })()""")
        res["incident_chip"] = await pg.evaluate(r"""
(() => { const c = Array.from(document.querySelectorAll('code, span')).filter(e => (e.textContent||'').trim() === 'INCIDENT')[0];
  const cs = getComputedStyle(c); return {pad: [cs.paddingTop, cs.paddingRight]}; })()""")

        # --- kill-chain labels ---
        await pg.goto(BASE + "/", wait_until="networkidle", timeout=60000)
        await pg.evaluate("window.scrollTo(0, 2500)")
        await pg.wait_for_timeout(1500)
        res["killchain"] = await pg.evaluate(r"""
(() => {
  for (const svg of Array.from(document.querySelectorAll('main svg'))) {
    const labels = Array.from(svg.querySelectorAll('text')).map(t => {
      const r = t.getBoundingClientRect();
      return {t: (t.textContent||'').trim().slice(0,30), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)};
    });
    if (labels.some(l => /checkout\.meridian\.shop/.test(l.t))) {
      const rects = Array.from(svg.querySelectorAll('rect')).map(t => {
        const r = t.getBoundingClientRect();
        return {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)};
      });
      const ov = [];
      for (const l of labels) {
        for (const rc of rects) {
          if (rc.w < 24 || rc.h < 24) continue;
          if (/^\d\d$/.test(l.t) || /PR #482|REPRODUCED/.test(l.t)) continue;
          const ox = Math.min(l.x + l.w, rc.x + rc.w) - Math.max(l.x, rc.x);
          const oy = Math.min(l.y + l.h, rc.y + rc.h) - Math.max(l.y, rc.y);
          if (ox > 2 && oy > 2) ov.push({label: l.t, ov: [Math.round(ox), Math.round(oy)]});
        }
      }
      return {labelBoxOverlaps: ov};
    }
  }
  return {found: false};
})()""")

        # --- floating cards opacity ---
        res["floating_cards"] = await pg.evaluate(r"""
(() => { const els = Array.from(document.querySelectorAll('main [class*="bg-[#0a0a0c]"]'));
  return els.slice(0,2).map(e => getComputedStyle(e).backgroundColor); })()""")

        # --- hero card micro labels min font ---
        await pg.goto(BASE + "/solutions/enterprise", wait_until="networkidle", timeout=60000)
        await pg.wait_for_timeout(1500)
        res["hero_card_min_fs"] = await pg.evaluate(r"""
(() => { let min = 99;
  for (const e of document.querySelectorAll('main *')) {
    if (e.childElementCount) continue;
    const t = (e.textContent||'').trim();
    if (/^(payments|billing|identity|exports|reports|mobile|2 tenants|3 hops|read-only|public bucket|1 hop|no route|route verified)$/i.test(t)) {
      min = Math.min(min, parseFloat(getComputedStyle(e).fontSize));
    }
  }
  return min; })()""")

        # --- console errors across key routes ---
        console = {}
        for route in ["/", "/platform/black-box", "/solutions/enterprise", "/contact", "/writing", "/guides/cloud-attack-paths"]:
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            await pg.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await pg.wait_for_timeout(1500)
            console[route] = len([e for e in errs if "Download the React DevTools" not in e])
            pg.remove_listener("console", None) if False else None
        res["console_errors"] = console

        # --- production captures (after state) ---
        await pg.goto(BASE + "/platform/black-box", wait_until="networkidle", timeout=60000)
        await pg.wait_for_timeout(2500)
        await pg.screenshot(path=f"{EV}/blackbox.desktop.PROD.png", full_page=True)
        await pg.goto(BASE + "/", wait_until="networkidle", timeout=60000)
        await pg.evaluate("window.scrollTo(0, 2500)")
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path=f"{EV}/killchain.PROD.png", clip={"x": 300, "y": 250, "width": 900, "height": 350})
        await pg.close()
        await ctx.close()
        await browser.close()

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))


asyncio.run(main())
