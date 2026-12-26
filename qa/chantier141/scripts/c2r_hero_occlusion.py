#!/usr/bin/env python3
"""C2r — precise occlusion probe for hero console region on / (desktop).

Uses elementFromPoint at the r1/r2 overlap coordinates to settle which element
paints on top for X005 (demo chip vs FINDING-REPRODUCED card) and X006 (stat
card vs console sidebar rows); measures X007 button gap, X011 step-01 rule
gap, X012 ledger right gaps, X018 card opacity.
Evidence -> evidence/C2r/hero-occlusion-r2.json
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C2r"

PROBE = r"""
(async () => {
  const out = {};
  const rect = (el) => { const r = el.getBoundingClientRect();
    return {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}; };
  const desc = (el) => {
    if (!el) return null;
    const cs = getComputedStyle(el);
    return {tag: el.tagName.toLowerCase(), cls: (el.className||'').toString().slice(0,60),
            text: (el.textContent||'').trim().slice(0,50), rect: rect(el),
            pos: cs.position, zi: cs.zIndex, opacity: cs.opacity, bg: cs.backgroundColor};
  };

  // --- X005: demo chip vs floating finding card ---
  const demoChip = Array.from(document.querySelectorAll('span,div,button')).find(e =>
    (e.children||[]).length === 0 && (e.textContent||'').trim() === 'demo' && e.getBoundingClientRect().x > 1200);
  out.demoChip = desc(demoChip);
  if (demoChip) {
    const r = demoChip.getBoundingClientRect();
    const pts = [[r.x + 1, r.y + r.height/2], [r.x + r.width/2, r.y + r.height/2], [r.x + r.width - 1, r.y + r.height/2]];
    out.demoChip_topAt = pts.filter(([x,y]) => isFinite(x) && isFinite(y)).map(([x,y]) => {
      const top = document.elementFromPoint(x, y);
      return {pt: [Math.round(x), Math.round(y)], top: top === demoChip ? 'demoChip(top)' : desc(top),
              same: top === demoChip, contains: top ? demoChip.contains(top) || (top && top.contains(demoChip)) : false};
    });
  }

  // --- floating card: the absolute-positioned one near demo chip ---
  const cards = Array.from(document.querySelectorAll('div')).filter(e => {
    const t = (e.textContent||'').trim();
    return t.startsWith('Finding — reproduced') || t.startsWith('FINDING — REPRODUCED');
  });
  out.findingCards = cards.map(c => {
    const cs = getComputedStyle(c);
    return {text: c.textContent.trim().slice(0,60), rect: rect(c), pos: cs.position, zi: cs.zIndex,
            opacity: cs.opacity, bg: cs.backgroundColor, border: cs.border.slice(0,80)};
  });

  // --- X006: console sidebar rows vs floating stat card ---
  // sidebar text leaves around x=20..205, y=650..760
  const leaves = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.children.length) continue;
    const t = (el.textContent || '').trim();
    if (!t || t.length > 40) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    if (r.x < 220 && r.y > 640 && r.y < 780) leaves.push({text: t.slice(0,36), rect: {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}, fs: getComputedStyle(el).fontSize});
  }
  out.consoleSidebarLeaves = leaves;
  // stat card: text 'OPEN FINDINGS' + big '14' nearby, positioned absolute in hero
  const statCard = Array.from(document.querySelectorAll('div,aside')).find(e => {
    const t = (e.textContent||'').trim();
    return /^14/.test(t.slice(0,3)) && /open findings/i.test(t.slice(3,40)) && e.getBoundingClientRect().height < 200;
  });
  out.statCard = desc(statCard);
  if (statCard) {
    const sr = statCard.getBoundingClientRect();
    out.statCard_overlapWith = leaves.filter(l => {
      const ox = Math.min(sr.right, l.rect.x + l.rect.w) - Math.max(sr.x, l.rect.x);
      const oy = Math.min(sr.bottom, l.rect.y + l.rect.h) - Math.max(sr.y, l.rect.y);
      return ox > 2 && oy > 2;
    });
    // what paints on top at each leaf center?
    out.sidebarLeaves_topAt = leaves.filter(l => isFinite(l.rect.x) && isFinite(l.rect.y)).map(l => {
      const x = l.rect.x + l.rect.w/2, y = l.rect.y + l.rect.h/2;
      const top = document.elementFromPoint(x, y);
      return {leaf: l.text, topIsOwn: top && (top.textContent||'').trim() === l.text, top: top ? desc(top) : null};
    });
  }

  // --- X018: hero console sidebar rows: do texts bleed through the floating card? ---
  const idorText = Array.from(document.querySelectorAll('body *')).find(e =>
    (e.children||[]).length === 0 && (e.textContent||'').includes('IDOR on /api/orgs/:id/members'));
  out.idorText = desc(idorText);

  // --- X007: Review-and-file button row ---
  const btns = Array.from(document.querySelectorAll('button, a, [role=button], span')).filter(e =>
    /review and file/i.test((e.textContent||'').trim()) && e.children.length === 0);
  const ghosts = Array.from(document.querySelectorAll('a, button, span')).filter(e =>
    /offer again/i.test((e.textContent||'').trim()) && e.children.length === 0);
  out.reviewBtns = btns.map(b => desc(b));
  out.ghostLinks = ghosts.map(g => desc(g));
  if (btns[0] && ghosts[0]) {
    const rb = btns[0].getBoundingClientRect(), rg = ghosts[0].getBoundingClientRect();
    out.x007gap = {btn: [Math.round(rb.x), Math.round(rb.y), Math.round(rb.width), Math.round(rb.height)],
                   ghost: [Math.round(rg.x), Math.round(rg.y), Math.round(rg.width), Math.round(rg.height)],
                   hGap: Math.round(rg.x - rb.right), vGap: Math.round(rg.y - rb.bottom),
                   overlap: {x: Math.round(Math.min(rb.right, rg.right) - Math.max(rb.x, rg.x)),
                             y: Math.round(Math.min(rb.bottom, rg.bottom) - Math.max(rb.y, rg.y))}};
  }
  return out;
})()
"""

STEP_PROBE = r"""
(async () => {
  // --- X011: numbered steps 01-05 vs left vertical accent rule ---
  const out = {steps: []};
  const rect = (el) => { const r = el.getBoundingClientRect();
    return {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}; };
  // step rows: elements whose direct child is exactly the number '01'...'05'
  const nums = Array.from(document.querySelectorAll('div,span,p')).filter(e => /^0[1-5]$/.test((e.textContent||'').trim()) && e.children.length === 0);
  for (const n of nums) {
    const r = n.getBoundingClientRect();
    if (r.width < 1) continue;
    // find the vertical rule: previous sibling or parent's ::before border — look for element with borderLeft near x
    let rule = null, ruleGap = null;
    const sib = n.previousElementSibling;
    if (sib) { const sr = sib.getBoundingClientRect(); if (sr.height > 30 && sr.width < 6) { rule = rect(sib); ruleGap = Math.round(r.x - sr.right); } }
    if (!rule) {
      // walk up: parent li with border-left
      let p = n.parentElement;
      while (p && p !== document.body) {
        const st = getComputedStyle(p);
        if (st.borderLeftWidth !== '0px' && st.borderLeftStyle !== 'none') {
          const pr = p.getBoundingClientRect();
          rule = 'parent-border-left'; ruleGap = Math.round(r.x - pr.left);
          break;
        }
        p = p.parentElement;
      }
    }
    out.steps.push({num: n.textContent.trim(), numRect: rect(n), rule, ruleGap});
  }
  return out;
})()
"""

LEDGER_PROBE = r"""
(async () => {
  // --- X012: engagement ledger rows right-side labels ---
  const rect = (el) => { const r = el.getBoundingClientRect();
    return {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}; };
  const rows = Array.from(document.querySelectorAll('div,li')).filter(e => /^F-00[1-9]/.test((e.textContent||'').trim().slice(0,5)) && e.children.length > 0 && e.getBoundingClientRect().height > 10 && e.getBoundingClientRect().height < 80);
  return {rows: rows.slice(0,10).map(rw => {
    const rr = rw.getBoundingClientRect();
    // right-most descendant leaf
    let rightLeaf = null, maxX = -1;
    for (const d of rw.querySelectorAll('*')) {
      if (d.children.length) continue;
      const dr = d.getBoundingClientRect();
      if (dr.width < 2 || dr.height < 2) continue;
      if (dr.right > maxX && dr.right < rr.right + 2) { maxX = dr.right; rightLeaf = d; }
    }
    return {text: rw.textContent.trim().slice(0,50), row: rect(rw),
            rightLeaf: rightLeaf ? {text: (rightLeaf.textContent||'').trim().slice(0,30), right: Math.round(rightLeaf.getBoundingClientRect().right), rect: rect(rightLeaf)} : null,
            rowRight: Math.round(rr.right)};
  })};
})()
"""

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        res = await page.evaluate(PROBE)
        # scroll to steps section for X011 (y~4800)
        await page.evaluate("window.scrollTo(0, 4400)")
        await page.wait_for_timeout(1500)
        res["x011"] = await page.evaluate(STEP_PROBE)
        # scroll to ledger (y~5976)
        await page.evaluate("window.scrollTo(0, 5600)")
        await page.wait_for_timeout(1500)
        res["x012"] = await page.evaluate(LEDGER_PROBE)
        with open(f"{OUT}/hero-occlusion-r2.json", "w") as f:
            json.dump(res, f, indent=1)
        print(json.dumps({k: v for k, v in res.items() if k in ("demoChip", "demoChip_topAt", "findingCards", "statCard", "statCard_overlapWith", "x007gap", "reviewBtns", "ghostLinks")}, indent=1)[:4000])
        await ctx.close(); await browser.close()

asyncio.run(main())
