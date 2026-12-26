#!/usr/bin/env python3
"""Chantier 141 round 2 — A2r desktop fix verification against PRODUCTION.

Verifies the four round-1 fix families (commit c4aa9d5) in the desktop-visual
domain at desktop 1440x900 and wide 1920x1280:

  1. hero console windows full height (X014 desktop part) — platform routes
  2. 'sequence · 0N steps' label rendered once (X015) — solutions routes
  3. contact selects styled to the system + INCIDENT chip padded (X016/X017)
  4. kill-chain diagram labels clear of node boxes (X009/X010)

Evidence crops -> qa/chantier141/evidence/A2r/ ; summary JSON -> registry.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/A2r"
OUT = f"{ROOT}/qa/chantier141/registry/a2r-fixcheck.json"
os.makedirs(EV, exist_ok=True)

VPS = {"desktop": (1440, 900), "wide": (1920, 1280)}

# X014 desktop: the four product hero windows (fix verification — routes sit
# outside the 10 assigned coverage routes, but the desktop half of X014 lives
# there; recorded as fix-verification work, per briefing fix list).
WIN_ROUTES = ["/platform/black-box", "/platform/code-review", "/platform/agents",
              "/platform/white-box"]
SEQ_ROUTES = ["/solutions/startups", "/solutions/security-teams",
              "/solutions/enterprise", "/solutions/engineering-teams"]

WINDOWS_JS = r"""
(() => {
  // hero window clipping — same method as round-1 fixcheck (clippedChildren)
  let worst = 0, worstInfo = null, total = 0, windows = [];
  for (const el of document.querySelectorAll('main *')) {
    const cs = getComputedStyle(el);
    const h = el.getBoundingClientRect().height;
    if (h < 120 || (cs.overflowY !== 'hidden' && cs.overflowX !== 'hidden')) continue;
    // only hero-zone containers (top of page) — the mock windows
    const er = el.getBoundingClientRect();
    if (er.top > 900) continue;
    let clipped = 0;
    for (const child of el.querySelectorAll('*')) {
      const r = child.getBoundingClientRect();
      if (r.height > 2 && r.bottom > er.bottom + 1 && r.top < er.bottom - 4) {
        clipped++; total++;
        const by = Math.round(r.bottom - er.bottom);
        if (by > worst) { worst = by; worstInfo = (child.textContent||'').trim().slice(0,40); }
      }
    }
    windows.push({cls: (el.className||'').toString().slice(0,60), h: Math.round(er.height),
                  scrollH: el.scrollHeight, clipped});
  }
  return {clippedChildren: total, worst, worstText: worstInfo, windows: windows.slice(0,6)};
})()
"""

SEQ_JS = r"""
(() => {
  const hits = Array.from(document.querySelectorAll('main *')).filter(e =>
    e.childElementCount === 0 && /sequence · \d+ steps/i.test((e.textContent||'').trim())
  ).map(e => {
    const cs = getComputedStyle(e);
    const anc = e.closest('svg') ? 'svg' : 'html';
    return {t: e.textContent.trim(), fs: cs.fontSize, inside: anc,
            parentCls: (e.parentElement ? (e.parentElement.className||'').toString().slice(0,60) : '')};
  });
  return {count: hits.length, hits};
})()
"""

CONTACT_JS = r"""
(() => {
  const out = {};
  for (const id of ['size','topic']) {
    const sel = document.getElementById(id);
    if (!sel) { out[id] = null; continue; }
    const cs = getComputedStyle(sel);
    out[id] = {appearance: cs.appearance, webkitAppearance: cs.webkitAppearance,
               bgImg: (cs.backgroundImage||'').slice(0,80), bgPos: cs.backgroundPosition,
               fontFamily: cs.fontFamily, fontSize: cs.fontSize, fontWeight: cs.fontWeight,
               paddingRight: cs.paddingRight, cursor: cs.cursor,
               border: cs.borderTopWidth + ' ' + cs.borderTopColor,
               h: Math.round(sel.getBoundingClientRect().height)};
  }
  const chip = Array.from(document.querySelectorAll('.code-inline')).find(e =>
    (e.textContent||'').includes('INCIDENT'));
  if (chip) {
    const cs = getComputedStyle(chip);
    const r = chip.getBoundingClientRect();
    out.incidentChip = {fs: cs.fontSize, padV: cs.paddingTop + '/' + cs.paddingBottom,
                        padH: cs.paddingLeft + '/' + cs.paddingRight,
                        borderRadius: cs.borderRadius, bg: cs.backgroundColor,
                        rect: {w: Math.round(r.width), h: Math.round(r.height)}};
  } else out.incidentChip = null;
  return out;
})()
"""

KILLCHAIN_JS = r"""
(() => {
  // find the kill-chain svg (contains 'checkout.meridian.shop' as a note)
  const svgs = Array.from(document.querySelectorAll('main svg'));
  const svg = svgs.find(s => (s.textContent||'').includes('checkout.meridian.shop'));
  if (!svg) return {found: false};
  const sr = svg.getBoundingClientRect();
  const boxes = [];   // node boxes: rects 54x54 + circles r26/r30
  for (const r of svg.querySelectorAll('rect')) {
    const w = r.width.baseVal.value, h = r.height.baseVal.value;
    if (Math.round(w) === 54 && Math.round(h) === 54 && !r.getAttribute('x')) boxes.push({el:r, kind:'node-rect'});
  }
  // circles as boxes too
  for (const c of svg.querySelectorAll('circle')) {
    const r = c.r.baseVal.value;
    if (r === 26 || r === 30) boxes.push({el:c, kind:'node-circle', r});
  }
  const texts = Array.from(svg.querySelectorAll('text')).map(t => {
    const b = t.getBoundingClientRect();
    return {t: t.textContent.trim(), x: Math.round(b.x), y: Math.round(b.y),
            w: Math.round(b.width), h: Math.round(b.height),
            bottom: Math.round(b.bottom), top: Math.round(b.top), right: Math.round(b.right)};
  });
  const boxRects = boxes.map(b => {
    const g = b.el.getBoundingClientRect();
    return {kind: b.kind, x: Math.round(g.x), y: Math.round(g.y),
            w: Math.round(g.width), h: Math.round(g.height),
            bottom: Math.round(g.bottom), right: Math.round(g.right), top: Math.round(g.top)};
  });
  // the dashed code branch from node 3 (x=740 in svg coords) down to the PR chip
  const branch = [];
  for (const ln of svg.querySelectorAll('line, path')) {
    const bb = ln.getBoundingClientRect();
    if (bb.width < 3 && bb.height > 40 && Math.abs(bb.width) < 3 && bb.x > 400) {
      branch.push({x: Math.round(bb.x + bb.width/2), y: Math.round(bb.y), h: Math.round(bb.height), tag: ln.tagName});
    }
  }
  return {found: true, svgRect: {w: Math.round(sr.width), h: Math.round(sr.height)},
          boxes: boxRects, texts, branch: branch.slice(0,8)};
})()
"""


async def probe(route, vp, page, js, shot=None, wait=2.5):
    w, h = VPS[vp]
    await page.set_viewport_size({"width": w, "height": h})
    await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
    await page.wait_for_timeout(int(wait * 1000))
    data = await page.evaluate(js)
    if shot:
        await page.screenshot(path=f"{EV}/{shot}")
    return data


async def main():
    res = {"base": BASE, "commit": "c4aa9d5", "viewports": list(VPS)}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp in ("desktop", "wide"):
            ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
            page = await ctx.new_page()

            # 1. windows full height (X014 desktop)
            res.setdefault("windows", {})[vp] = {}
            for r in WIN_ROUTES:
                d = await probe(r, vp, page, WINDOWS_JS, wait=3.0)
                res["windows"][vp][r] = d
                print(f"[windows] {r} @{vp}: clipped={d['clippedChildren']} worst={d['worst']}")
            # hero crop evidence at desktop only
            if vp == "desktop":
                await page.set_viewport_size({"width": 1440, "height": 900})
                await page.goto(BASE + "/platform/black-box", wait_until="networkidle")
                await page.wait_for_timeout(2500)
                await page.screenshot(path=f"{EV}/fix-windows-blackbox.desktop.png")

            # 2. sequence label once (X015)
            res.setdefault("sequence", {})[vp] = {}
            for r in SEQ_ROUTES:
                d = await probe(r, vp, page, SEQ_JS, wait=2.0)
                res["sequence"][vp][r] = d
                print(f"[sequence] {r} @{vp}: count={d['count']} hits={d['hits']}")

            # 3. contact (X016/X017)
            d = await probe("/contact", vp, page, CONTACT_JS,
                            shot=f"fix-contact.{vp}.png", wait=2.0)
            res.setdefault("contact", {})[vp] = d
            print(f"[contact] @{vp}: size={d.get('size')} chip={d.get('incidentChip')}")

            # 4. kill-chain (X009/X010)
            d = await probe("/", vp, page, KILLCHAIN_JS,
                            shot=f"fix-killchain.{vp}.png", wait=2.5)
            res.setdefault("killchain", {})[vp] = d
            print(f"[killchain] @{vp}: found={d.get('found')} boxes={len(d.get('boxes',[]))} "
                  f"branch={d.get('branch')}")
            await ctx.close()
        await browser.close()

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print(f"\nwritten -> {OUT}")


asyncio.run(main())
