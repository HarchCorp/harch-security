#!/usr/bin/env python3
"""C1r round-2 triage probes — targeted DOM measurement of geometry flags on production at mobile 390x844.

Probes:
  P1 diff-mock line-number gutter overlap (how-it-works, platform/agents)
  P2 step chips '01'-'05' vs ghost paragraph on /how-it-works hero
  P3 FAQ stacked answers opacity/visibility (guides routes) — reveal-ghost check
  P4 clipped-text-x mechanism (truncate vs scroll vs real cut)
  P5 icon-offcenter inventory
  P6 header interactive-overlap flood mechanism (nav drawer off-canvas check)
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C1r"

async def new_page(browser):
    ctx = await browser.new_context(
        viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True,
        user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"))
    return ctx, await ctx.new_page()

async def load(page, path, scroll_to=None):
    resp = await page.goto(BASE + path, wait_until="networkidle", timeout=45000)
    await page.wait_for_timeout(2500)
    if scroll_to is not None:
        await page.evaluate(f"window.scrollTo(0, {scroll_to})")
        await page.wait_for_timeout(600)
    return resp.status if resp else None

# ---------- P1: diff mock line numbers ----------
P1_JS = r"""
(() => {
  const out = [];
  const nums = Array.from(document.querySelectorAll('span, div')).filter(e =>
     /^(\d{1,3})$/.test((e.textContent||'').trim()) && (e.className||'').toString().includes('select-none'));
  for (const n of nums.slice(0, 40)) {
    const r = n.getBoundingClientRect();
    // next text sibling after the number in same row
    const row = n.parentElement;
    const sibs = row ? Array.from(row.childNodes).filter(x => x.nodeType===3 || (x.nodeType===1 && x.tagName!=='SPAN')) : [];
    let codeRect = null, codeText = '';
    const nx = n.nextElementSibling;
    if (nx) { const nr = nx.getBoundingClientRect(); codeRect=[Math.round(nr.left),Math.round(nr.width)]; codeText=(nx.textContent||'').trim().slice(0,30); }
    out.push({num: n.textContent.trim(), x: Math.round(r.left), w: Math.round(r.width), h: Math.round(r.height),
      cls: (n.className||'').toString().slice(0,80), parentCls: (row? (row.className||''):'').toString().slice(0,60),
      nextX: codeRect, nextText: codeText, y: Math.round(r.top + window.scrollY)});
  }
  return out.slice(0, 25);
})()
"""

# ---------- P2: step chips vs ghost paragraph ----------
P2_JS = r"""
(() => {
  const out = {chips: [], ghosts: []};
  const chips = Array.from(document.querySelectorAll('*')).filter(e => /^0[1-5]$/.test((e.textContent||'').trim()) && e.children.length===0);
  for (const c of chips.slice(0, 10)) {
    const r = c.getBoundingClientRect(); const cs = getComputedStyle(c);
    out.chips.push({t: c.textContent.trim(), x: Math.round(r.left), y: Math.round(r.top + window.scrollY),
      w: Math.round(r.width), h: Math.round(r.height), fs: cs.fontSize, color: cs.color, opacity: cs.opacity,
      cls: (c.className||'').toString().slice(0,70)});
  }
  const targets = Array.from(document.querySelectorAll('p, span, h2')).filter(e =>
    /Every one leaves evidence|Before the first probe|A finding closes when the replay/.test(e.textContent||''));
  for (const g of targets.slice(0, 6)) {
    const r = g.getBoundingClientRect(); const cs = getComputedStyle(g);
    out.ghosts.push({t: (g.textContent||'').trim().slice(0,40), x: Math.round(r.left), y: Math.round(r.top+window.scrollY),
      w: Math.round(r.width), h: Math.round(r.height), fs: cs.fontSize, color: cs.color,
      opacity: cs.opacity, cls: (g.className||'').toString().slice(0,90)});
  }
  return out;
})()
"""

# ---------- P3: FAQ stacked answers ----------
P3_JS = r"""
(() => {
  const out = [];
  const pat = /No\\. A scanner matches|It replaces human hours|Any pentest touches data/;
  const els = Array.from(document.querySelectorAll('p, div')).filter(e => pat.test(e.textContent||'') && e.children.length <= 2);
  for (const e of els.slice(0, 8)) {
    const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    // nearest details/accordion ancestor state
    let acc = e.closest('details, [data-accordion], [role=region]');
    let accState = null;
    if (acc) accState = acc.tagName + (acc.hasAttribute('open') ? '[open]' : '');
    out.push({t: (e.textContent||'').trim().slice(0,36), y: Math.round(r.top+window.scrollY), h: Math.round(r.height),
      opacity: cs.opacity, visibility: cs.visibility, display: cs.display, maxHeight: cs.maxHeight,
      height: cs.height, cls: (e.className||'').toString().slice(0,70), acc: accState});
  }
  return out;
})()
"""

# ---------- P4: clipped-text mechanism ----------
P4_JS = r"""
(texts) => {
  const out = [];
  const wanted = texts;
  const leaves = Array.from(document.querySelectorAll('*')).filter(e => e.children.length===0 && (e.textContent||'').trim().length>1);
  for (const t of wanted) {
    const m = leaves.filter(e => (e.textContent||'').trim().startsWith(t.slice(0, 18)));
    for (const e of m.slice(0, 2)) {
      const cs = getComputedStyle(e);
      let scrollable = e.scrollWidth > e.clientWidth;
      // find nearest ancestor with overflow-x auto/scroll (pre/code scroll container)
      let scrollAnc = null, a = e.parentElement;
      for (let k=0; k<4 && a; k++, a=a.parentElement) {
        const acs = getComputedStyle(a);
        if ((acs.overflowX==='auto'||acs.overflowX==='scroll')) { scrollAnc = (a.tagName+'.'+(a.className||'').toString().slice(0,40)); break; }
        if (acs.overflow !== 'visible' && acs.overflowX !== 'visible') { scrollAnc = 'clip:'+ (a.tagName+'.'+(a.className||'').toString().slice(0,40)); break; }
      }
      const r = e.getBoundingClientRect();
      out.push({t: t.slice(0,30), tag: e.tagName, cls: (e.className||'').toString().slice(0,60),
        scrollW: e.scrollWidth, clientW: e.clientWidth, overflowX: cs.overflowX, textOverflow: cs.textOverflow,
        whiteSpace: cs.whiteSpace, ellipsis: (e.textContent||'').includes('…') || (e.textContent||'').includes('...'),
        scrollAnc, y: Math.round(r.top + window.scrollY)});
    }
  }
  return out;
}
"""

# ---------- P5: icon offcenter inventory ----------
P5_JS = r"""
(() => {
  const out = [];
  const smalls = document.querySelectorAll('a svg, button svg, [role=button] svg');
  for (const s of smalls) {
    const host = s.closest('a,button,[role=button]');
    if (!host) continue;
    const rh = host.getBoundingClientRect(), rs = s.getBoundingClientRect();
    const dx = Math.round((rs.left + rs.width/2) - (rh.left + rh.width/2));
    const dy = Math.round((rs.top + rs.height/2) - (rh.top + rh.height/2));
    if (Math.abs(dx) > 3 || Math.abs(dy) > 3) {
      out.push({host: (host.textContent||host.getAttribute('aria-label')||host.tagName).trim().slice(0,26),
        hostCls: (host.className||'').toString().slice(0,50), svgCls: (s.className||'').toString().slice(0,40),
        dx, dy, hostW: Math.round(rh.width), hostH: Math.round(rh.height), svgW: Math.round(rs.width)});
    }
  }
  return out.slice(0, 30);
})()
"""

# ---------- P6: header nav drawer mechanism ----------
P6_JS = r"""
(() => {
  const out = {header: null, navlinks: [], burger: null};
  const hd = document.querySelector('header');
  if (hd) { const r = hd.getBoundingClientRect(); out.header = {x: Math.round(r.left), y: Math.round(r.top),
    w: Math.round(r.width), h: Math.round(r.height), pos: getComputedStyle(hd).position}; }
  const burger = document.querySelector("button[aria-label*='menu' i], button[aria-expanded]");
  if (burger) { const r = burger.getBoundingClientRect(); const cs = getComputedStyle(burger);
    out.burger = {x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height),
      display: cs.display, visibility: cs.visibility, opacity: cs.opacity}; }
  for (const a of Array.from(document.querySelectorAll('nav a')).slice(0, 12)) {
    const r = a.getBoundingClientRect(); const cs = getComputedStyle(a);
    const nav = a.closest('nav');
    out.navlinks.push({t: (a.textContent||'').trim().slice(0,18), x: Math.round(r.left), y: Math.round(r.top),
      w: Math.round(r.width), h: Math.round(r.height), display: cs.display, visibility: cs.visibility,
      opacity: cs.opacity, navDisplay: nav ? getComputedStyle(nav).display : null,
      navCls: nav ? (nav.className||'').toString().slice(0,60) : null});
  }
  return out;
})()
"""

async def main():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # --- P1: diff line numbers on /how-it-works and /platform/agents ---
        for route, label in [("/how-it-works", "hiw"), ("/platform/agents", "agents")]:
            ctx, page = await new_page(browser)
            await load(page, route)
            await page.evaluate("window.scrollTo(0, 4600)")
            await page.wait_for_timeout(500)
            results[f"P1_{label}"] = await page.evaluate(P1_JS)
            await ctx.close()

        # --- P2: chips vs ghost paragraph on /how-it-works (hero) ---
        ctx, page = await new_page(browser)
        await load(page, "/how-it-works")
        results["P2_hiw_hero"] = await page.evaluate(P2_JS)
        await ctx.close()

        # --- P3: FAQ answers on /guides/ai-penetration-testing ---
        ctx, page = await new_page(browser)
        await load(page, "/guides/ai-penetration-testing", scroll_to=16000)
        results["P3_faq"] = await page.evaluate(P3_JS)
        await ctx.close()

        # --- P4: clipped-text mechanism, sampled routes ---
        samples = {
            "/report": ["F-001 · /api/v1/orders/:id", "F-004 · /api/v1/auth/login", "curl -H \"Authorization: Bearer $TENANT"],
            "/how-it-works": ["Harch console › meridian › findings › ", "Retest · IDOR on /api/v1/orders/:id", "tenant-boundary retest"],
            "/platform/white-box": ["SQL built from the raw query string in", "harch scan — meridian/payments-api · s"],
            "/solutions/security-teams": ["Broken object-level authorization on /", "reproduction rate"],
            "/status": ["Planned — designed, honest enough to b"],
            "/": ["Exports bucket grants public read", "IDOR on /api/v1/orders/:id"],
        }
        results["P4"] = {}
        for route, texts in samples.items():
            ctx, page = await new_page(browser)
            await load(page, route)
            await page.evaluate("window.scrollTo(0, document.body.scrollHeight/2)")
            await page.wait_for_timeout(400)
            results["P4"][route] = await page.evaluate(P4_JS, texts)
            await ctx.close()

        # --- P5: icon offcenter on the worst routes ---
        results["P5"] = {}
        for route in ["/", "/platform/cloud", "/platform/white-box", "/solutions/enterprise", "/report"]:
            ctx, page = await new_page(browser)
            await load(page, route)
            await page.evaluate("window.scrollTo(0, 600)")
            await page.wait_for_timeout(400)
            results["P5"][route] = await page.evaluate(P5_JS)
            await ctx.close()

        # --- P6: header mechanism on /about ---
        ctx, page = await new_page(browser)
        await load(page, "/about")
        results["P6_header"] = await page.evaluate(P6_JS)
        await ctx.close()

        await browser.close()

    with open(f"{OUT}/triage-probes.json", "w") as f:
        json.dump(results, f, indent=1)
    print(json.dumps(results, indent=1)[:9000])

if __name__ == "__main__":
    asyncio.run(main())
