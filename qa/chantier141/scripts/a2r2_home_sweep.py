#!/usr/bin/env python3
"""A2r — home console specifics + sub-9px font sweep across assigned routes.

1. X007 re-verify: gap between 'REVIEW AND FILE' button and 'DON'T OFFER AGAIN'
   ghost link in the home hero console banner row.
2. X012 re-verify: engagement ledger F-001 row 'CAME BACK D 46' right padding.
3. X013: CVSS micro-label font size in the floating finding card.
4. 'demo' labels at 8px in the console mock.
5. Sweep: every text leaf < 9px (below the site's own 9px floor) at desktop+wide
   on the 10 assigned routes, with parent class context.
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/A2r"
OUT = "/home/z/my-project/harch-security/qa/chantier141/registry/a2r-sub9px.json"

ROUTES = ["/", "/solutions", "/solutions/startups", "/solutions/security-teams",
          "/solutions/enterprise", "/solutions/engineering-teams", "/about",
          "/contact", "/security", "/report"]
VPS = {"desktop": (1440, 900), "wide": (1920, 1280)}

HOME_JS = r"""
(() => {
  const out = {};
  const findText = (pred) => Array.from(document.querySelectorAll('body *')).filter(
    e => e.childElementCount === 0 && pred((e.textContent||'').trim(), e));
  // 1. REVIEW AND FILE vs DONT OFFER AGAIN
  const btn = findText((t) => /review and file/i.test(t))[0];
  const ghost = findText((t) => /don.?t offer again/i.test(t))[0];
  if (btn && ghost) {
    const rb = btn.getBoundingClientRect(), rg = ghost.getBoundingClientRect();
    out.bannerRow = {btn: {x:Math.round(rb.x), y:Math.round(rb.y), w:Math.round(rb.width), h:Math.round(rb.height), fs: getComputedStyle(btn).fontSize},
                    ghost: {x:Math.round(rg.x), y:Math.round(rg.y), w:Math.round(rg.width), h:Math.round(rg.height), fs: getComputedStyle(ghost).fontSize},
                    gap: Math.round(rg.x - (rb.x + rb.width)),
                    sameRow: Math.abs(rg.y - rb.y) < 30};
  }
  // 2. ledger F-001 row
  const f001 = findText((t) => /^F-001$/.test(t))[0];
  if (f001) {
    const row = f001.closest('tr, li, div');
    const rr = row.getBoundingClientRect();
    const cameBack = findText((t) => /CAME BACK/i.test(t))[0];
    if (cameBack) {
      const cb = cameBack.getBoundingClientRect();
      const panel = row.parentElement.getBoundingClientRect();
      out.ledger = {rowRight: Math.round(rr.right), panelRight: Math.round(panel.right),
                    labelRight: Math.round(cb.right), labelW: Math.round(cb.width),
                    rightInset: Math.round(panel.right - cb.right)};
    }
  }
  // 3. CVSS micro-label
  const cvss = findText((t) => t === 'CVSS')[0];
  if (cvss) out.cvss = {fs: getComputedStyle(cvss).fontSize, rect: (r => ({x:Math.round(r.x), y:Math.round(r.y)}))(cvss.getBoundingClientRect())};
  // 4. demo labels
  out.demo = findText((t) => t === 'demo').map(e => {
    const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    return {fs: cs.fontSize, x: Math.round(r.x), y: Math.round(r.y),
            cls: (e.className||'').toString().slice(0,70)};
  });
  return out;
})()
"""

SWEEP_JS = r"""
(() => {
  const vh = window.innerHeight;
  const hits = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.childElementCount !== 0) continue;
    const t = (el.textContent || '').trim();
    if (t.length < 1) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const fs = parseFloat(cs.fontSize);
    if (!(fs > 0 && fs < 9)) continue;
    const r = el.getBoundingClientRect();
    if (r.bottom <= 0 || r.top >= vh) continue;
    hits.push({fs, t: t.slice(0, 40), x: Math.round(r.x), y: Math.round(r.y),
               cls: (el.className||'').toString().slice(0,60)});
  }
  return hits;
})()
"""


async def main():
    out = {"home": {}, "sub9": {}}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp, (w, h) in VPS.items():
            ctx = await browser.new_context(viewport={"width": w, "height": h})
            page = await ctx.new_page()
            await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(3000)
            out["home"][vp] = await page.evaluate(HOME_JS)
            print(f"[home @{vp}]", json.dumps(out["home"][vp])[:400])
            await ctx.close()
        # sub-9px sweep — scroll through whole page in steps
        for vp, (w, h) in VPS.items():
            out["sub9"][vp] = {}
            ctx = await browser.new_context(viewport={"width": w, "height": h})
            page = await ctx.new_page()
            for route in ROUTES:
                await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
                await page.wait_for_timeout(2000)
                total = await page.evaluate("document.documentElement.scrollHeight")
                seen = {}
                y = 0
                while y <= total:
                    await page.evaluate(f"window.scrollTo(0, {y})")
                    await page.wait_for_timeout(300)
                    for hit in await page.evaluate(SWEEP_JS):
                        key = (hit["fs"], hit["t"], hit["x"] // 50)
                        if key not in seen:
                            seen[key] = hit
                    y += int(h * 0.8)
                out["sub9"][vp][route] = list(seen.values())
                print(f"[sub9 @{vp}] {route}: {len(seen)} hits")
            await ctx.close()
        await browser.close()
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print(f"-> {OUT}")


asyncio.run(main())
