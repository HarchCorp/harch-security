#!/usr/bin/env python3
"""Chantier 141 — verification round 2: precise re-probes for remaining candidates."""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/registry/verify2.json"
EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/verify"
os.makedirs(EV, exist_ok=True)


async def settle(page, s=2.0):
    await page.wait_for_timeout(int(s * 1000))


async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # 1. home console action row + floating card + sidebar structure
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
        await settle(page, 3)
        res["home_action_row"] = await page.evaluate(r"""
(() => {
  const out = [];
  const spans = Array.from(document.querySelectorAll('main *')).filter(e => e.childElementCount <= 1);
  const review = spans.filter(e => /review and file/i.test((e.textContent||'').trim()));
  const dont = spans.filter(e => /don'?t offer again/i.test((e.textContent||'').trim()));
  for (const rEl of review.slice(0, 2)) {
    for (const dEl of dont.slice(0, 2)) {
      const rr = rEl.getBoundingClientRect(), dr = dEl.getBoundingClientRect();
      const rp = rEl.parentElement ? rEl.parentElement.getBoundingClientRect() : null;
      const dp = dEl.parentElement ? dEl.parentElement.getBoundingClientRect() : null;
      out.push({review: rEl.textContent.trim().slice(0,30), dont: dEl.textContent.trim().slice(0,30),
        rRect: [Math.round(rr.x), Math.round(rr.y), Math.round(rr.width), Math.round(rr.height)],
        dRect: [Math.round(dr.x), Math.round(dr.y), Math.round(dr.width), Math.round(dr.height)],
        rParent: rp ? [Math.round(rp.x), Math.round(rp.y), Math.round(rp.width), Math.round(rp.height)] : null,
        dParent: dp ? [Math.round(dp.x), Math.round(dp.y), Math.round(dp.width), Math.round(dp.height)] : null});
    }
  }
  return out;
})()""")
        # the overlapping sidebar rows: full structure dump for context
        res["sidebar_structure"] = await page.evaluate(r"""
(() => {
  const target = Array.from(document.querySelectorAll('main *')).filter(e => e.childElementCount === 0 && /^Surface$/i.test((e.textContent||'').trim()));
  if (!target.length) return null;
  let host = target[0];
  for (let i = 0; i < 5 && host.parentElement; i++) {
    host = host.parentElement;
    const r = host.getBoundingClientRect();
    const cs = getComputedStyle(host);
    return {level: i, tag: host.tagName, cls: (host.className||'').toString().slice(0,80),
      rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      display: cs.display, pos: cs.position, html: host.innerHTML.slice(0, 400)};
  }
  return null;
})()""")
        # screenshot crop of the sidebar region
        await page.evaluate("window.scrollTo(0, 300)")
        await settle(page, 1)
        await page.screenshot(path=f"{EV}/home-console-full.png", clip={"x": 0, "y": 250, "width": 1440, "height": 650})
        await page.close()

        # 2. diagram labels with broad detector (any small square-ish block, any color)
        page = await ctx.new_page()
        diags = {}
        for route in ["/solutions/enterprise", "/solutions/security-teams"]:
            await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await settle(page, 1.5)
            diags[route] = await page.evaluate(r"""
(() => {
  const labels = Array.from(document.querySelectorAll('main *')).filter(e => e.childElementCount === 0 && /^(EDGE|API|RULE|HOLE)$/i.test((e.textContent||'').trim()));
  const squares = Array.from(document.querySelectorAll('main *')).filter(e => {
    const r = e.getBoundingClientRect();
    const cs = getComputedStyle(e);
    if (r.width < 5 || r.width > 16 || r.height < 5 || r.height > 16) return false;
    const bg = cs.backgroundColor;
    return bg !== 'rgba(0, 0, 0, 0)' && e.children.length === 0;
  });
  const coll = [];
  for (const l of labels) {
    const lr = l.getBoundingClientRect();
    for (const sq of squares) {
      const sr = sq.getBoundingClientRect();
      const ox = Math.min(lr.right, sr.right) - Math.max(lr.left, sr.left);
      const oy = Math.min(lr.bottom, sr.bottom) - Math.max(lr.top, sr.top);
      if (ox > 1 && oy > 1) coll.push({label: l.textContent.trim(), ov: [Math.round(ox), Math.round(oy)],
        lr: [Math.round(lr.x), Math.round(lr.y), Math.round(lr.width), Math.round(lr.height)],
        sr: [Math.round(sr.x), Math.round(sr.y), Math.round(sr.width), Math.round(sr.height)]});
    }
  }
  // also SVG nodes
  const svgRects = Array.from(document.querySelectorAll('main svg rect, main svg path'));
  for (const l of labels) {
    const lr = l.getBoundingClientRect();
    for (const sq of svgRects) {
      const sr = sq.getBoundingClientRect();
      if (sr.width > 40 || sr.height > 40 || !sr.width) continue;
      const ox = Math.min(lr.right, sr.right) - Math.max(lr.left, sr.left);
      const oy = Math.min(lr.bottom, sr.bottom) - Math.max(lr.top, sr.top);
      if (ox > 1 && oy > 1) coll.push({label: l.textContent.trim() + '(svg)', ov: [Math.round(ox), Math.round(oy)],
        lr: [Math.round(lr.x), Math.round(lr.y), Math.round(lr.width), Math.round(lr.height)],
        sr: [Math.round(sr.x), Math.round(sr.y), Math.round(sr.width), Math.round(sr.height)]});
    }
  }
  return {nLabels: labels.length, nSquares: squares.length, coll: coll.slice(0, 10),
    labelInfo: labels.slice(0,6).map(l => {const r = l.getBoundingClientRect(); return {t: l.textContent.trim(), r: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)], cls: (l.className||'').toString().slice(0,50)};})};
})()""")
        res["diagrams2"] = diags
        await page.close()

        # 3. mobile platform hero cards clipping at 390px
        ctxm = await browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        pm = await ctxm.new_page()
        mob = {}
        for route in ["/platform/white-box", "/platform/black-box", "/platform/code-review", "/platform/agents", "/platform", "/how-it-works", "/report"]:
            await pm.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await settle(pm, 2)
            mob[route] = await pm.evaluate(r"""
(() => {
  const res = [];
  for (const el of document.querySelectorAll('main *')) {
    const cs = getComputedStyle(el);
    const h = el.getBoundingClientRect().height;
    if (h < 120 || (cs.overflowY !== 'hidden' && cs.overflowX !== 'hidden')) continue;
    let clipped = 0, worst = null;
    for (const child of el.querySelectorAll('*')) {
      const r = child.getBoundingClientRect(), er = el.getBoundingClientRect();
      if (r.height > 2 && r.bottom > er.bottom + 1 && r.top < er.bottom - 4) {
        clipped++;
        if (!worst || (r.bottom - er.bottom) > worst.by) worst = {t: (child.textContent||'').trim().slice(0,40), by: Math.round(r.bottom - er.bottom)};
      }
    }
    if (clipped >= 2) res.push({cls: (el.className||'').toString().slice(0,60), h: Math.round(h), clipped, worst});
  }
  return res.slice(0, 5);
})()""")
        res["mobile_cards"] = mob
        await pm.close()
        await ctxm.close()

        # 4. enterprise split stat crop at the metrics row
        page = await ctx.new_page()
        await page.goto(BASE + "/solutions/enterprise", wait_until="networkidle", timeout=60000)
        await page.evaluate("window.scrollTo(0, 3400)")
        await settle(page, 1.5)
        # find the metrics row by searching text 'ENDPOINTS'
        box = await page.evaluate(r"""
(() => {
  const el = Array.from(document.querySelectorAll('main *')).filter(e => e.childElementCount === 0 && /ENDPOINTS/i.test(e.textContent||''));
  if (!el.length) return null;
  const r = el[0].getBoundingClientRect();
  return {x: Math.max(0, Math.round(r.x) - 420), y: Math.max(0, Math.round(r.y) - 110), w: 900, h: 260};
})()""")
        if box and box.get("w") and box.get("h"):
            await page.screenshot(path=f"{EV}/enterprise-metrics.png", clip={"x": box["x"], "y": box["y"], "width": box["w"], "height": box["h"]})
            res["metrics_crop"] = f"{EV}/enterprise-metrics.png"
        await page.close()

        # 5. TL;DR card width at tablet (dedicated)
        ctxt = await browser.new_context(viewport={"width": 768, "height": 1024})
        pt = await ctxt.new_page()
        await pt.goto(BASE + "/guides/cloud-attack-paths", wait_until="networkidle", timeout=60000)
        await settle(pt, 2)
        res["tldr_width_tablet"] = await pt.evaluate(r"""
(() => {
  const heads = Array.from(document.querySelectorAll('main *')).filter(e => e.childElementCount === 0 && /TL;DR/i.test(e.textContent||''));
  return heads.slice(0, 3).map(h => {
    let host = h;
    for (let i = 0; i < 4; i++) host = host.parentElement || host;
    const r = host.getBoundingClientRect();
    return {t: h.textContent.trim().slice(0, 30), hostRect: [Math.round(r.x), Math.round(r.y + scrollY), Math.round(r.width), Math.round(r.height)],
      hostCls: (host.className||'').toString().slice(0, 70)};
  });
})()""")
        await pt.goto(BASE + "/writing", wait_until="networkidle", timeout=60000)
        await settle(pt, 2)
        await pt.evaluate("window.scrollTo(0, 500)")
        await settle(pt, 1)
        await pt.screenshot(path=f"{EV}/writing-plate-tablet.png", clip={"x": 0, "y": 550, "width": 768, "height": 400})
        res["writing_plate_crop"] = f"{EV}/writing-plate-tablet.png"
        await ctxt.close()
        await ctx.close()
        await browser.close()

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1)[:6000])
    print("saved ->", OUT)


asyncio.run(main())
