#!/usr/bin/env python3
"""C1r fix verification — round-1 mobile defects verified on production at 390x844.

  V1 hero console clipping (X001-X004/X014) on 4 platform routes
  V2 'sequence · 0N steps' duplication (X015) on 4 solutions routes
  V3 contact selects native vs custom (X017)
  V4 solutions micro-label font sizes (X019)
  V5 writing featured dither plate distribution (X020)
  V6 home final CTA h2 wrap (X022)
  V7 home operating loop row numbers + body indent (X023)
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C1r"

async def new(browser):
    ctx = await browser.new_context(
        viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True,
        user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"))
    return ctx, await ctx.new_page()

async def load(page, path):
    await page.goto(BASE + path, wait_until="networkidle", timeout=45000)
    await page.wait_for_timeout(2500)

# V1: hero card clipping — fixed-height overflow-hidden window in hero section
V1_JS = r"""
() => {
  const out = [];
  const main = document.querySelector('main') || document.body;
  // hero window candidates: fixed height + overflow hidden in first ~2 sections
  const cands = Array.from(main.querySelectorAll('div')).filter(d => {
    const cs = getComputedStyle(d);
    const r = d.getBoundingClientRect();
    return (cs.overflow === 'hidden' || cs.overflowY === 'hidden') && r.height >= 300 && r.height <= 700 &&
           (r.top + window.scrollY) < 1600 && (d.scrollHeight > d.clientHeight + 4);
  });
  for (const c of cands.slice(0, 3)) {
    const r = c.getBoundingClientRect();
    const clipBottom = r.bottom + window.scrollY;
    // leaves near the clip edge
    const leaves = [];
    for (const el of c.querySelectorAll('*')) {
      if (el.children.length === 0 && (el.textContent||'').trim().length > 1) {
        const lr = el.getBoundingClientRect();
        const cs = getComputedStyle(el);
        if (lr.height > 4 && cs.display !== 'none') {
          const top = lr.top + window.scrollY, bot = lr.bottom + window.scrollY;
          if (bot > clipBottom - 30 && top < clipBottom + 2) {
            leaves.push({t: (el.textContent||'').trim().slice(0,30), top: Math.round(top),
              bot: Math.round(bot), straddle: Math.round(clipBottom - top), h: Math.round(lr.height)});
          }
        }
      }
    }
    out.push({cardCls: (c.className||'').toString().slice(0,70), y: Math.round(r.top + window.scrollY),
      clientH: c.clientHeight, scrollH: c.scrollHeight, clipOver: c.scrollHeight - c.clientHeight,
      clipBottom: Math.round(clipBottom), leavesNearEdge: leaves.slice(0, 6)});
  }
  return out;
}
"""

# V2: sequence steps duplication
V2_JS = r"""
() => {
  const hits = [];
  for (const el of document.querySelectorAll('body *')) {
    const t = (el.textContent || '').trim();
    if (el.children.length === 0 && /sequence/i.test(t) && t.length < 40) {
      const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
      hits.push({t: t.slice(0,36), tag: el.tagName, fs: cs.fontSize, op: cs.opacity,
        y: Math.round(r.top + window.scrollY), x: Math.round(r.left)});
    }
  }
  return hits;
}
"""

# V3: contact selects
V3_JS = r"""
() => {
  const selects = Array.from(document.querySelectorAll('select'));
  const customs = Array.from(document.querySelectorAll('[role=combobox], [role=listbox], [data-qa-select], button[aria-haspopup=listbox]'));
  const describe = e => {
    const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    return {tag: e.tagName, role: e.getAttribute('role'), id: e.id, name: e.getAttribute('name'),
      cls: (e.className||'').toString().slice(0,60), w: Math.round(r.width), h: Math.round(r.height),
      options: e.tagName === 'SELECT' ? e.options.length : null,
      fontFamily: cs.fontFamily.slice(0,40), appearance: cs.appearance};
  };
  return {nativeSelects: selects.map(describe), customControls: customs.slice(0,6).map(describe)};
}
"""

# V4: solutions micro-labels — measure small font elements
V4_JS = r"""
() => {
  const out = [];
  for (const el of document.querySelectorAll('main *')) {
    if (el.children.length === 0 && (el.textContent||'').trim().length > 1) {
      const fs = parseFloat(getComputedStyle(el).fontSize);
      if (fs > 0 && fs < 9) {
        const r = el.getBoundingClientRect();
        if (r.width > 2 && r.height > 2) {
          out.push({t: (el.textContent||'').trim().slice(0,30), fs,
            cls: (el.className||'').toString().slice(0,56),
            y: Math.round(r.top + window.scrollY), x: Math.round(r.left)});
        }
      }
    }
  }
  return out.slice(0, 60);
}
"""

# V5: writing dither plate
V5_JS = r"""
() => {
  const out = [];
  const main = document.querySelector('main');
  for (const el of (main||document).querySelectorAll('img, svg, canvas, div')) {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    if ((el.tagName === 'IMG' || el.tagName === 'svg' || el.tagName === 'CANVAS' ||
         cs.backgroundImage !== 'none') && r.width > 200 && r.height > 100 && r.top + window.scrollY < 3000) {
      out.push({tag: el.tagName.toLowerCase(), cls: (el.className||'').toString().slice(0,60),
        bg: cs.backgroundImage.slice(0,60), src: (el.getAttribute && el.getAttribute('src') || '').toString().slice(0,40),
        x: Math.round(r.left), y: Math.round(r.top + window.scrollY), w: Math.round(r.width), h: Math.round(r.height)});
    }
  }
  return out.slice(0, 10);
}
"""

# V6: final CTA h2
V6_JS = r"""
() => {
  const h2s = Array.from(document.querySelectorAll('h2')).filter(h => /break into your app/i.test(h.textContent||''));
  return h2s.map(h => {
    const r = h.getBoundingClientRect(); const cs = getComputedStyle(h);
    const cont = h.closest('div, section');
    const cr = cont ? cont.getBoundingClientRect() : null;
    return {text: (h.textContent||'').trim().slice(0,44), fs: cs.fontSize, lh: cs.lineHeight,
      x: Math.round(r.left), x2: Math.round(r.right), w: Math.round(r.width), h: Math.round(r.height),
      contX: cr ? Math.round(cr.left) : null, contX2: cr ? Math.round(cr.right) : null,
      contW: cr ? Math.round(cr.width) : null, padL: cs.paddingLeft, padR: cs.paddingRight};
  });
}
"""

# V7: operating loop rows
V7_JS = r"""
() => {
  const out = [];
  // the step accordion in the operating-loop section: numbered rows 01-05
  const nums = Array.from(document.querySelectorAll('span, div, button')).filter(e =>
    /^0[1-5]$/.test((e.textContent||'').trim()) && e.children.length === 0);
  for (const n of nums.slice(0, 8)) {
    const r = n.getBoundingClientRect();
    if (r.width === 0) continue;
    const row = n.closest('div[class*=border], div[class*=hairline], li, details, button');
    const rr = row ? row.getBoundingClientRect() : null;
    out.push({num: n.textContent.trim(), x: Math.round(r.left), w: Math.round(r.width),
      rowX: rr ? Math.round(rr.left) : null, rowW: rr ? Math.round(rr.width) : null,
      gapLeft: rr ? Math.round(r.left - rr.left) : null,
      rowCls: row ? (row.className||'').toString().slice(0,50) : null});
  }
  return {rows: out};
}
"""

async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # ---- V1 hero cards on 4 platform routes ----
        res["V1"] = {}
        for route in ["/platform/white-box", "/platform/black-box", "/platform/code-review", "/platform/agents"]:
            ctx, page = await new(browser)
            await load(page, route)
            res["V1"][route] = await page.evaluate(V1_JS)
            # screenshot hero card
            h = await page.evaluate_handle("""() => {
              const cands = Array.from(document.querySelectorAll('main div')).filter(d => {
                const cs = getComputedStyle(d);
                const r = d.getBoundingClientRect();
                return (cs.overflow === 'hidden' || cs.overflowY === 'hidden') && r.height >= 300 && r.height <= 700 && (r.top + window.scrollY) < 1600 && d.scrollHeight > d.clientHeight + 4;
              });
              return cands[0] || null;
            }""")
            el = h.as_element()
            if el:
                slug = route.strip('/').replace('/', '-')
                await el.screenshot(path=f"{OUT}/hero.{slug}.png")
            await ctx.close()

        # ---- V2 sequence duplication on 4 solutions routes ----
        res["V2"] = {}
        for route in ["/solutions/enterprise", "/solutions/security-teams", "/solutions/startups", "/solutions/engineering-teams"]:
            ctx, page = await new(browser)
            await load(page, route)
            res["V2"][route] = await page.evaluate(V2_JS)
            await ctx.close()

        # ---- V3 contact selects ----
        ctx, page = await new(browser)
        await load(page, "/contact")
        res["V3"] = await page.evaluate(V3_JS)
        await ctx.close()

        # ---- V4 micro labels on 4 solutions routes ----
        res["V4"] = {}
        for route in ["/solutions/enterprise", "/solutions/security-teams", "/solutions/startups", "/solutions/engineering-teams"]:
            ctx, page = await new(browser)
            await load(page, route)
            res["V4"][route] = await page.evaluate(V4_JS)
            await ctx.close()

        # ---- V5 writing plate ----
        ctx, page = await new(browser)
        await load(page, "/writing")
        res["V5"] = await page.evaluate(V5_JS)
        # capture the featured section element shot for pixel analysis
        h = await page.evaluate_handle("""() => {
          const secs = Array.from(document.querySelectorAll('main section'));
          return secs.find(s => /featured/i.test(s.textContent||'')) || secs[1] || null;
        }""")
        el = h.as_element()
        if el:
            await el.screenshot(path=f"{OUT}/writing.featured.png")
        await ctx.close()

        # ---- V6 home CTA h2 ----
        ctx, page = await new(browser)
        await load(page, "/")
        res["V6"] = await page.evaluate(V6_JS)
        # V7: operating loop — open the first accordion row then measure
        res["V7"] = await page.evaluate(V7_JS)
        btn = await page.query_selector("button[aria-expanded]")
        if btn:
            try:
                await btn.click()
                await page.wait_for_timeout(700)
                res["V7_open"] = await page.evaluate(V7_JS)
                # expanded body indent vs title column
                res["V7_body"] = await page.evaluate(r"""
() => {
  const p = Array.from(document.querySelectorAll('p')).find(x => /Runs are triggered|probes run/i.test(x.textContent||''));
  if (!p) return null;
  const r = p.getBoundingClientRect();
  const num = Array.from(document.querySelectorAll('span')).find(x => /^01$/.test((x.textContent||'').trim()) && x.getBoundingClientRect().width > 4);
  const nr = num ? num.getBoundingClientRect() : null;
  const cont = p.closest('div[class*=pl-], div');
  const row = p.closest('div[class*=hairline], div');
  const cr = row ? row.getBoundingClientRect() : null;
  return {pX: Math.round(r.left), numX: nr ? Math.round(nr.left) : null,
    rowX: cr ? Math.round(cr.left) : null, indentVsNum: nr ? Math.round(r.left - nr.left) : null,
    pCls: (p.className||'').toString().slice(0,60)};
}
""")
            except Exception as e:
                res["V7_err"] = str(e)[:100]
        await ctx.close()

        await browser.close()

    with open(f"{OUT}/fixcheck.json", "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1)[:9000])

asyncio.run(main())
