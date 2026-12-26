#!/usr/bin/env python3
"""Chantier 141 — technical director verification probes.

Verifies the top defect candidates from the nine-agent audit with REAL
scrolled states (reveal animations triggered) + exact DOM geometry.
Outputs qa/chantier141/registry/verify1.json
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/registry/verify1.json"
EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/verify"
os.makedirs(EV, exist_ok=True)


async def scroll_to(page, y):
    await page.evaluate(f"window.scrollTo(0, {y})")
    await page.wait_for_timeout(900)  # let reveals fire + settle


async def settle(page, s=1.5):
    await page.wait_for_timeout(int(s * 1000))


async def probe_home_console(ctx):
    """Homepage hero console mockup: sidebar overlaps, action row, truncation."""
    page = await ctx.new_page()
    await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
    await settle(page, 3)
    out = {}
    # find the console mockup (dark window with sidebar rows)
    out["sidebar"] = await page.evaluate(r"""
(() => {
  // locate text 'Overview' in the mockup context and measure its neighbors
  const els = Array.from(document.querySelectorAll('body *')).filter(e => {
    const t = (e.childElementCount === 0 && /Overview/i.test(e.textContent || ''));
    return t;
  });
  return els.slice(0, 3).map(e => {
    const r = e.getBoundingClientRect();
    const parent = e.closest('div');
    const pr = parent ? parent.getBoundingClientRect() : null;
    return {text: e.textContent.trim().slice(0, 30), rect: [Math.round(r.x + scrollX), Math.round(r.y + scrollY), Math.round(r.width), Math.round(r.height)],
            parentRect: pr ? [Math.round(pr.x + scrollX), Math.round(pr.y + scrollY), Math.round(pr.width), Math.round(pr.height)] : null};
  });
})()""")
    # overlap measurement: find OPEN FINDINGS stat vs sidebar rows
    out["overlap_pairs"] = await page.evaluate(r"""
(() => {
  const res = [];
  const cands = Array.from(document.querySelectorAll('body *')).filter(e => e.childElementCount === 0);
  const targets = cands.filter(e => /^(Overview|Open findings|Kill chain|Surface|↓ 37 · 30 days|Ranked by reach, not by count|Open findings \d+)$/i.test((e.textContent||'').trim()));
  for (const a of targets) {
    for (const b of targets) {
      if (a === b || a.contains(b) || b.contains(a)) continue;
      const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
      const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
      const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (ox > 2 && oy > 2 && ra.left < 800) {
        res.push({a: a.textContent.trim().slice(0,30), b: b.textContent.trim().slice(0,30),
                  aRect: [Math.round(ra.x), Math.round(ra.y), Math.round(ra.width), Math.round(ra.height)],
                  bRect: [Math.round(rb.x), Math.round(rb.y), Math.round(rb.width), Math.round(rb.height)],
                  overlap: [Math.round(ox), Math.round(oy)]});
      }
    }
  }
  return res.slice(0, 12);
})()""")
    # REVIEW AND FILE vs DONT OFFER AGAIN
    out["action_row"] = await page.evaluate(r"""
(() => {
  const find = (re) => Array.from(document.querySelectorAll('a,button')).filter(e => re.test((e.textContent||'').trim()));
  const review = find(/REVIEW AND FILE/i)[0];
  const dont = find(/DON'T OFFER AGAIN|DONT OFFER AGAIN/i)[0];
  if (!review || !dont) return {found: false};
  const rr = review.getBoundingClientRect(), dr = dont.getBoundingClientRect();
  return {found: true,
    reviewRect: [Math.round(rr.x), Math.round(rr.y), Math.round(rr.width), Math.round(rr.height)],
    dontRect: [Math.round(dr.x), Math.round(dr.y), Math.round(dr.width), Math.round(dr.height)],
    baselineDelta: Math.round((dr.bottom - rr.bottom)), gapX: Math.round(dr.left - rr.right),
    reviewComputedStyle: {fs: getComputedStyle(review).fontSize, pad: getComputedStyle(review).padding}};
})()""")
    # truncated titles in findings list
    out["truncated"] = await page.evaluate(r"""
(() => {
  const out = [];
  for (const e of document.querySelectorAll('body *')) {
    if (e.childElementCount > 0) continue;
    const cs = getComputedStyle(e);
    if (e.scrollWidth > e.clientWidth + 2 && (cs.textOverflow === 'ellipsis' || cs.overflowX === 'hidden')) {
      out.push({text: (e.textContent||'').trim().slice(0,50), scrollW: e.scrollWidth, clientW: e.clientWidth});
    }
  }
  return out.slice(0, 15);
})()""")
    # floating FINDING-REPRODUCED card vs mock header
    out["floating_card"] = await page.evaluate(r"""
(() => {
  const f = Array.from(document.querySelectorAll('body *')).filter(e => /FINDING.REPRODUCED/i.test((e.textContent||'')) && e.childElementCount < 4);
  const hdr = Array.from(document.querySelectorAll('body *')).filter(e => /MERIDIAN|LAST SWEPT|LIVE/i.test((e.textContent||'')) && e.childElementCount < 4);
  if (!f.length) return {found: false};
  const fr = f[0].getBoundingClientRect();
  return {found: true, cardRect: [Math.round(fr.x), Math.round(fr.y), Math.round(fr.width), Math.round(fr.height)], n: f.length};
})()""")
    await page.close()
    return out


async def probe_platform_cards(ctx):
    """Product hero console cards clipped by fixed heights."""
    page = await ctx.new_page()
    out = {}
    for route in ["/platform/white-box", "/platform/black-box", "/platform/code-review", "/platform/agents"]:
        await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
        await settle(page, 2.5)
        out[route] = await page.evaluate(r"""
(() => {
  // find console/mock cards with fixed heights and overflow hidden; detect clipped content
  const res = [];
  for (const el of document.querySelectorAll('main [class*="h-["]')) {
    const cs = getComputedStyle(el);
    const h = parseFloat(cs.height);
    if (!h || h < 200) continue;
    if (cs.overflowY !== 'hidden' && cs.overflow !== 'hidden') continue;
    // detect descendants clipped at bottom
    let clippedCount = 0, worst = null;
    for (const child of el.querySelectorAll('*')) {
      const r = child.getBoundingClientRect(), er = el.getBoundingClientRect();
      if (r.height > 2 && r.bottom > er.bottom + 1 && r.top < er.bottom) {
        clippedCount++;
        if (!worst || r.bottom - er.bottom > worst.by) worst = {tag: child.tagName, text: (child.textContent||'').trim().slice(0,40), by: Math.round(r.bottom - er.bottom)};
      }
    }
    if (clippedCount > 0) res.push({cls: (el.className||'').toString().slice(0,70), h: Math.round(h), clippedCount, worst});
  }
  return res.slice(0, 8);
})()""")
    await page.close()
    return out


async def probe_contact(ctx):
    page = await ctx.new_page()
    await page.goto(BASE + "/contact", wait_until="networkidle", timeout=60000)
    await settle(page, 2)
    out = await page.evaluate(r"""
(() => {
  const chip = Array.from(document.querySelectorAll('code, span, body *')).filter(e => e.childElementCount === 0 && /INCIDENT/i.test((e.textContent||'').trim()) && (e.textContent||'').trim().length < 20);
  const sel = document.querySelector('select');
  const out = {chips: [], select: null};
  for (const c of chip.slice(0,3)) {
    const r = c.getBoundingClientRect();
    const cs = getComputedStyle(c);
    out.chips.push({text: c.textContent.trim(), rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      pad: [cs.paddingTop, cs.paddingRight, cs.paddingBottom, cs.paddingLeft], font: cs.fontFamily.slice(0,30)});
  }
  if (sel) {
    const r = sel.getBoundingClientRect();
    const cs = getComputedStyle(sel);
    out.select = {rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      appearance: cs.appearance, className: (sel.className||'').toString().slice(0,60),
      optionCount: sel.querySelectorAll('option').length};
  }
  return out;
})()""")
    await page.close()
    return out


async def probe_diagrams(ctx):
    """Solutions route diagrams: label-node collisions + dot-grid bleed + dup labels."""
    page = await ctx.new_page()
    out = {}
    for route in ["/solutions/enterprise", "/solutions/security-teams", "/solutions/startups", "/solutions/engineering-teams"]:
        await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
        await scroll_to(page, 600)  # reveal the hero diagram region
        out[route] = await page.evaluate(r"""
(() => {
  const res = {labelCollisions: [], dotBleed: null, dupSeq: []};
  // find micro labels EDGE/API/RULE/HOLE and node squares near them
  const labels = Array.from(document.querySelectorAll('main *')).filter(e => e.childElementCount === 0 && /^(EDGE|API|RULE|HOLE)$/i.test((e.textContent||'').trim()));
  const squares = Array.from(document.querySelectorAll('main *')).filter(e => {
    const cs = getComputedStyle(e);
    const r = e.getBoundingClientRect();
    return r.width >= 6 && r.width <= 14 && r.height >= 6 && r.height <= 14 && (cs.backgroundColor === 'rgb(12, 13, 16)' || cs.backgroundColor === 'rgb(16, 16, 20)' || cs.backgroundColor === 'rgb(28, 29, 34)');
  });
  for (const l of labels) {
    const lr = l.getBoundingClientRect();
    for (const sq of squares) {
      const sr = sq.getBoundingClientRect();
      const ox = Math.min(lr.right, sr.right) - Math.max(lr.left, sr.left);
      const oy = Math.min(lr.bottom, sr.bottom) - Math.max(lr.top, sr.top);
      if (ox > 0 && oy > 0) {
        res.labelCollisions.push({label: l.textContent.trim(), overlap: [Math.round(ox), Math.round(oy)],
          labelRect: [Math.round(lr.x), Math.round(lr.y), Math.round(lr.width), Math.round(lr.height)],
          sqRect: [Math.round(sr.x), Math.round(sr.y), Math.round(sr.width), Math.round(sr.height)]});
      }
    }
  }
  // duplicate 'sequence' labels
  const seqs = Array.from(document.querySelectorAll('main *')).filter(e => e.childElementCount === 0 && /sequence · 0\d steps/i.test((e.textContent||'').trim()));
  res.dupSeq = seqs.map(e => { const r = e.getBoundingClientRect(); return {t: e.textContent.trim(), y: Math.round(r.y + scrollY), fs: getComputedStyle(e).fontSize, opacity: getComputedStyle(e).opacity}; });
  return res;
})()""")
    await page.close()
    return out


async def probe_misc(ctx):
    """Enterprise 2-14 split stat, idor TOC truncation, TLDR width at tablet, writing plate."""
    out = {}
    page = await ctx.new_page()
    await page.goto(BASE + "/solutions/enterprise", wait_until="networkidle", timeout=60000)
    await scroll_to(page, 3200)
    out["split_stat"] = await page.evaluate(r"""
(() => {
  const els = Array.from(document.querySelectorAll('main *')).filter(e => e.childElementCount === 0 && /^\d{3}$|^\d{1,3}$/.test((e.textContent||'').trim()) && parseFloat(getComputedStyle(e).fontSize) > 30);
  return els.slice(0, 10).map(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    return {t: e.textContent.trim(), rect: [Math.round(r.x), Math.round(r.y+scrollY), Math.round(r.width), Math.round(r.height)], fs: cs.fontSize, ls: cs.letterSpacing,
    parent: (e.parentElement ? (e.parentElement.className||'').toString().slice(0,50) : '')}; });
})()""")
    await page.close()

    page = await ctx.new_page()
    await page.goto(BASE + "/writing/anatomy-of-an-idor", wait_until="networkidle", timeout=60000)
    await settle(page, 2)
    out["idor_toc"] = await page.evaluate(r"""
(() => {
  const els = Array.from(document.querySelectorAll('main *')).filter(e => e.childElementCount === 0 && /Anatomy of an IDOR/i.test(e.textContent||''));
  return els.slice(0,4).map(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    return {t: e.textContent.trim().slice(0,60), rect: [Math.round(r.x), Math.round(r.y+scrollY), Math.round(r.width), Math.round(r.height)],
    scrollW: e.scrollWidth, clientW: e.clientWidth, ellipsis: cs.textOverflow, nowrap: cs.whiteSpace, fs: cs.fontSize}; });
})()""")
    await page.close()
    return out


async def probe_anchor_margins(ctx):
    """scroll-margin for #main/#top anchors: does header cover target after hash jump?"""
    page = await ctx.new_page()
    await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
    out = await page.evaluate(r"""
(() => {
  const check = (sel) => { const el = document.querySelector(sel); if (!el) return null;
    const cs = getComputedStyle(el); return {sel, scrollMarginTop: cs.scrollMarginTop}; };
  return {main: check('main'), top: check('#top'), body: check('body'), htmlScrollPadding: getComputedStyle(document.documentElement).scrollPaddingTop};
})()""")
    await page.close()
    return out


async def main():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        results["home_console"] = await probe_home_console(ctx)
        results["platform_cards"] = await probe_platform_cards(ctx)
        results["contact"] = await probe_contact(ctx)
        results["diagrams"] = await probe_diagrams(ctx)
        results["misc"] = await probe_misc(ctx)
        results["anchors"] = await probe_anchor_margins(ctx)
        # tablet context for TLDR width check
        ctx2 = await browser.new_context(viewport={"width": 768, "height": 1024})
        page = await ctx2.new_page()
        await page.goto(BASE + "/guides/cloud-attack-paths", wait_until="networkidle", timeout=60000)
        await settle(page, 2)
        results["tldr_tablet"] = await page.evaluate(r"""
(() => {
  const out = [];
  for (const el of document.querySelectorAll('main *')) {
    const txt = (el.textContent || '').trim();
    if (/^WORKING DEFINITION$/i.test(txt) || /ON THIS PAGE/i.test(txt) && el.childElementCount < 3 || /^TL;DR/i.test(txt) && el.childElementCount < 3) {
      const host = el.closest('[class*="border"], [class*="card"], section > div') || el;
      const r = host.getBoundingClientRect();
      out.push({t: txt.slice(0, 26), hostRect: [Math.round(r.x), Math.round(r.y + scrollY), Math.round(r.width), Math.round(r.height)],
        hostCls: (host.className||'').toString().slice(0,60)});
    }
  }
  return out.slice(0, 8);
})()""")
        await ctx2.close()
        await browser.close()
    with open(OUT, "w") as f:
        json.dump(results, f, indent=1)
    print(json.dumps(results, indent=1)[:9000])
    print(f"\nsaved -> {OUT}")


asyncio.run(main())
