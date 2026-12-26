#!/usr/bin/env python3
"""C2r — / hero + console geometry probes at desktop 1440x900.

Verifies round-1 OPEN items X005 (demo chip vs FINDING-REPRODUCED card),
X006 (OPEN FINDINGS stat card vs console sidebar rows), X007 (REVIEW AND FILE
vs DONT OFFER AGAIN gap), X011 (step 01 number vs accent rule), X012 (ledger
F-001 right padding), X013 (CVSS 6.5px font), and fixed X018 (floating card
opacity / bleed-through).
Evidence -> evidence/C2r/hero-r2.json (+ crops)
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
  const css = (el, props) => { const cs = getComputedStyle(el); const o = {}; for (const p of props) o[p] = cs[p]; return o; };
  const byText = (sel, txt) => Array.from(document.querySelectorAll(sel))
    .filter(e => (e.textContent || '').trim().toLowerCase().startsWith(txt.toLowerCase()));

  // X018: floating evidence/stat cards — opacity + backdrop
  out.floatingCards = byText('div,aside,section', 'FINDING — REPRODUCED').slice(0,2).map(e => ({text: e.textContent.trim().slice(0,40), rect: rect(e), style: css(e, ['opacity','backgroundColor','backdropFilter','position','zIndex'])}));
  out.statCards = byText('div,aside,section', 'OPEN FINDINGS').slice(0,3).map(e => ({text: e.textContent.trim().slice(0,40), rect: rect(e), style: css(e, ['opacity','backgroundColor','position','zIndex'])}));

  // X005: demo tab chip in console header vs the floating card
  out.demoChips = byText('*', 'demo').slice(0,6).map(e => ({tag: e.tagName, text: e.textContent.trim().slice(0,30), rect: rect(e), fs: css(e,['fontSize']).fontSize}));

  // X006: console sidebar labels
  out.sidebarRows = ['Overview','Open findings','Kill chain','Surface','Ranked by reach'].map(t => {
    const e = byText('*', t)[0];
    return e ? {text: t, rect: rect(e)} : null;
  }).filter(Boolean);

  // X007: REVIEW AND FILE button vs DONT OFFER AGAIN link
  const btn = byText('button,a', 'Review and file')[0];
  const ghost = byText('a,button,span', "Don't offer again").concat(byText('a,button,span', 'Dont offer again'))[0];
  if (btn && ghost) {
    const rb = rect(btn), rg = rect(ghost);
    out.x007 = {btn: rb, ghost: rg,
      gapX: Math.round(rg.x - (rb.x + rb.w)), gapY: Math.round(rg.y - (rb.y + rb.h)),
      overlapX: Math.min(rb.x+rb.w, rg.x+rg.w) - Math.max(rb.x, rg.x),
      overlapY: Math.min(rb.y+rb.h, rg.y+rg.h) - Math.max(rb.y, rg.y)};
  } else out.x007 = {btn: !!btn, ghost: !!ghost};

  // X013: CVSS micro-label font size
  out.cvss = byText('*', 'CVSS').slice(0,3).map(e => ({text: e.textContent.trim().slice(0,24), fs: css(e,['fontSize']).fontSize, rect: rect(e)}));

  // X011: step numbers vs left accent rule (numbered steps 01-05)
  const steps = Array.from(document.querySelectorAll('li,div')).filter(e => /^0[1-5]$/.test((e.textContent||'').trim()) && e.children.length <= 3).slice(0,8);
  out.stepNumbers = [];
  for (const s of steps) {
    const numEl = Array.from(s.querySelectorAll('*')).find(c => /^0[1-5]$/.test((c.textContent||'').trim()));
    if (!numEl) continue;
    // nearest preceding vertical rule: look for a sibling with border-left or a thin tall div
    const r = rect(numEl);
    out.stepNumbers.push({num: (numEl.textContent||'').trim(), rect: r,
      marginLeft: css(numEl, ['marginLeft']).marginLeft, paddingLeft: css(numEl,['paddingLeft']).paddingLeft,
      parentRect: rect(s)});
  }

  // X012: ledger rows F-001 right label flush
  out.ledger = {};
  const f001 = byText('div,li,tr', 'F-001')[0];
  if (f001) {
    const rr = f001.getBoundingClientRect();
    // find panel ancestor with border
    let panel = f001; let depth = 0;
    while (panel.parentElement && depth < 8) { panel = panel.parentElement; depth++;
      const st = getComputedStyle(panel); if (st.borderRightWidth !== '0px' || st.border !== '') { if (panel.getBoundingClientRect().width < 900) break; } }
    const pr = panel.getBoundingClientRect();
    out.ledger = {row: rect(f001), panel: {x: Math.round(pr.x), y: Math.round(pr.y), w: Math.round(pr.width), h: Math.round(pr.height)},
      rightGap: Math.round(pr.right - rr.right)};
  }
  // compare: other rows' right gap
  const ledgerRows = Array.from(document.querySelectorAll('div,li,tr')).filter(e => /^F-00[1-9]/.test((e.textContent||'').trim().slice(0,5)) && e.children.length >= 1).slice(0,8);
  out.ledgerRows = ledgerRows.map(e => ({text: e.textContent.trim().slice(0,60), rect: rect(e)})).slice(0,8);
  return out;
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
        with open(f"{OUT}/hero-r2.json", "w") as f:
            json.dump(res, f, indent=1)
        print(json.dumps(res, indent=1)[:5000])
        await page.screenshot(path=f"{OUT}/hero-viewport-r2.png")
        await ctx.close(); await browser.close()

asyncio.run(main())
