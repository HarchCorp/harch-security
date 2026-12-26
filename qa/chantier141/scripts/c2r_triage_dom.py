#!/usr/bin/env python3
"""C2r — targeted DOM triage for flagged geometry items (desktop 1440x900).

A. /status H1 'not roadmap' vs 'theater.' overlap [120,336,222,14]
B. /how-it-works '/ 05' ghost double label (10 hits)
C. /guides/cloud-attack-paths IAM chain 'developer'/'app-readonly'/'GetObject'
D. FAQ answer-vs-answer overlaps (representative /platform/black-box ~y=7891)
E. /writing/anatomy-of-an-idor right-rail H1 clip [925,214,370,19] scrollW441
Evidence -> evidence/C2r/triage-r2.json
"""
import asyncio, json
from playwright.async_api import async_playwright

OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C2r"

A = r"""
(() => {
  const out = {h1: null, parts: [], topAt: []};
  const h1 = document.querySelector('h1');
  if (h1) {
    const r = h1.getBoundingClientRect();
    out.h1 = {rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
              fs: getComputedStyle(h1).fontSize, lh: getComputedStyle(h1).lineHeight};
    // walk leaves
    for (const el of h1.querySelectorAll('*')) {
      if (el.children.length) continue;
      const t = (el.textContent || '').trim(); if (!t) continue;
      const rr = el.getBoundingClientRect();
      out.parts.push({text: t.slice(0,40), rect: [Math.round(rr.x), Math.round(rr.y), Math.round(rr.width), Math.round(rr.height)],
                      fs: getComputedStyle(el).fontSize, display: getComputedStyle(el).display,
                      pos: getComputedStyle(el).position});
    }
    // elementFromPoint inside the h1 zone where the overlap was measured
    for (const [x, y] of [[150, 345], [250, 343], [340, 343]]) {
      const top = document.elementFromPoint(x, y);
      out.topAt.push({pt: [x, y], topText: top ? (top.textContent||'').trim().slice(0,40) : null,
                      topCls: top ? (top.className||'').toString().slice(0,40) : null});
    }
  }
  return out;
})()
"""

B = r"""
(() => {
  const out = {slashes: [], topAt: []};
  const els = Array.from(document.querySelectorAll('span,div,p,tspan,text')).filter(e =>
    (e.textContent||'').trim() === '/ 05' && e.children.length === 0);
  for (const e of els) {
    const r = e.getBoundingClientRect();
    if (r.width < 1) continue;
    out.slashes.push({cls: (e.className||'').toString().slice(0,60),
      rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      op: getComputedStyle(e).opacity, pos: getComputedStyle(e).position,
      parentCls: (e.parentElement ? (e.parentElement.className||'').toString().slice(0,60) : null)});
  }
  // for the first on-screen pair, what paints on top at the overlap?
  const onscreen = out.slashes.filter(s => s.rect[1] > 0 && s.rect[1] < 900);
  for (const s of onscreen.slice(0, 2)) {
    const [x, y, w, h] = s.rect;
    const top = document.elementFromPoint(x + w/2, y + h/2);
    out.topAt.push({at: [x, y], topText: top ? (top.textContent||'').trim().slice(0,30) : null,
                    topCls: top ? (top.className||'').toString().slice(0,50) : null});
  }
  return out;
})()
"""

C = r"""
(() => {
  const out = {parts: [], topAt: []};
  for (const t of ['developer', 'app-readonly', 'GetObject', 'One role per workload, scoped to one pre']) {
    const els = Array.from(document.querySelectorAll('span,div,p,code,text,tspan')).filter(e =>
      (e.textContent||'').trim().startsWith(t) && e.children.length === 0);
    for (const e of els) {
      const r = e.getBoundingClientRect();
      if (r.width < 1) continue;
      out.parts.push({text: (e.textContent||'').trim().slice(0,44),
        rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
        fs: getComputedStyle(e).fontSize, op: getComputedStyle(e).opacity, vis: getComputedStyle(e).visibility});
    }
  }
  // dedupe by rect
  const seen = new Set(); out.parts = out.parts.filter(p => {
    const k = p.rect.join(','); if (seen.has(k)) return false; seen.add(k); return true; });
  for (const p of out.parts) {
    const top = document.elementFromPoint(p.rect[0] + 4, p.rect[1] + p.rect[3]/2);
    out.topAt.push({part: p.text.slice(0,30), topText: top ? (top.textContent||'').trim().slice(0,30) : null,
                    topCls: top ? (top.className||'').toString().slice(0,40) : null});
  }
  return out;
})()
"""

D = r"""
(() => {
  // FAQ answers that r2 geometry says overlap at ~y7891 (platform/black-box)
  const t1 = 'No. A scanner matches signatures', t2 = 'Every run is boxed. Rate ceilings';
  const find = (t) => Array.from(document.querySelectorAll('p,div')).filter(e =>
    (e.textContent||'').trim().startsWith(t) && e.children.length === 0);
  const e1 = find(t1)[0], e2 = find(t2)[0];
  if (!e1 || !e2) return {found: false};
  const r1 = e1.getBoundingClientRect(), r2 = e2.getBoundingClientRect();
  // ancestor chain of both to find the common layout parent
  const chain = (el) => { let c = [], p = el; for (let i=0;i<5&&p;i++){ c.push((p.className||'').toString().slice(0,50)); p = p.parentElement;} return c; };
  return {found: true,
    e1: {rect: [Math.round(r1.x), Math.round(r1.y), Math.round(r1.width), Math.round(r1.height)], chain: chain(e1)},
    e2: {rect: [Math.round(r2.x), Math.round(r2.y), Math.round(r2.width), Math.round(r2.height)], chain: chain(e2)},
    overlap: {x: Math.round(Math.min(r1.right,r2.right)-Math.max(r1.x,r2.x)), y: Math.round(Math.min(r1.bottom,r2.bottom)-Math.max(r1.y,r2.y))},
    transform: getComputedStyle(e1).transform, opacity: getComputedStyle(e1).opacity,
    opacity2: getComputedStyle(e2).opacity};
})()
"""

E = r"""
(() => {
  const out = {};
  // the clipped element at x=925 y=214 w=370 with H1-ish text
  const els = Array.from(document.querySelectorAll('*')).filter(e => {
    if (e.children.length) return false;
    const t = (e.textContent||'').trim();
    return t.startsWith('Anatomy of an IDOR: the vulnerability') && e.getBoundingClientRect().x > 800;
  });
  out.targets = els.map(e => {
    const r = e.getBoundingClientRect();
    let p = e.parentElement, chain = [];
    for (let i=0;i<6&&p;i++){ chain.push((p.tagName.toLowerCase())+'.'+(p.className||'').toString().slice(0,44)); p = p.parentElement; }
    return {tag: e.tagName, text: (e.textContent||'').trim().slice(0,50),
      rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      scrollW: e.scrollWidth, clientW: e.clientWidth, overflow: getComputedStyle(e).overflow,
      whiteSpace: getComputedStyle(e).whiteSpace, textOverflow: getComputedStyle(e).textOverflow,
      chain};
  });
  return out;
})()
"""

async def run(page, name, script, scroll=None, wait=1200):
    if scroll is not None:
        await page.evaluate(f"window.scrollTo(0, {scroll})")
        await page.wait_for_timeout(wait)
    res = await page.evaluate(script)
    return name, res

async def main():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        async def load(route):
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto("https://harchsecurity.tech" + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(2000)
            return ctx, page

        ctx, page = await load("/status")
        n, r = await run(page, "status-h1", A)
        results[n] = r
        await page.screenshot(path=f"{OUT}/status-h1-r2.png")
        await ctx.close()

        ctx, page = await load("/how-it-works")
        n, r = await run(page, "hiw-slash05", B, scroll=1300)
        results[n] = r
        await ctx.close()

        ctx, page = await load("/guides/cloud-attack-paths")
        n, r = await run(page, "cloudpath-iam", C, scroll=7000)
        results[n] = r
        await page.screenshot(path=f"{OUT}/cloudpath-iam-r2.png")
        await ctx.close()

        ctx, page = await load("/platform/black-box")
        n, r = await run(page, "faq-overlap", D, scroll=7600)
        results[n] = r
        await ctx.close()

        ctx, page = await load("/writing/anatomy-of-an-idor")
        n, r = await run(page, "idor-rail-clip", E)
        results[n] = r
        await ctx.close()

        await browser.close()
    with open(f"{OUT}/triage-r2.json", "w") as f:
        json.dump(results, f, indent=1)
    print(json.dumps(results, indent=1)[:9000])

asyncio.run(main())
