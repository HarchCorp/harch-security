#!/usr/bin/env python3
"""B2r Round-2 fix verification — desktop 1440x900, DOM measurement.

Verifies in B2r's domain (desktop interactions):
  F1 (X014): product hero mock windows now auto-height, no clipped children
             (round-1 desktop clipping: black-box 165px, code-review 73px).
  F2 (X015): 'sequence · 0N steps' label appears exactly once on /solutions/enterprise.
  F3 (X018): home hero floating stat cards fully opaque (no text bleed-through).
  F4 (X019): solutions hero-card micro-labels >= 9px on /solutions + /solutions/enterprise.
  F5 (X023): home operating-loop accordion rows: number leading padding + body indent alignment.
  F6 (X022 desktop sanity): home final-CTA h2 font-size/line-wrap sanity at 1440 (fix was mobile clamp).
Writes evidence/B2r/fixcheck.json + screenshots.
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"
VP = ("desktop", 1440, 900)

HERO_WIN_JS = r"""(() => {
  // hero mock windows: overflow-hidden containers that host the console mocks
  const cands = [];
  const seen = new Set();
  for (const el of document.querySelectorAll('main section [class*=overflow-hidden], main [class*=overflow-hidden]')) {
    const cls = (el.className || '').toString();
    const txt = (el.textContent || '');
    if (!/console\.|RUN |AGENT |@@ |agent—|meridian/i.test(txt) && !/h-\[\d{3,4}px\]/.test(cls)) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 300 || r.height < 100) continue;
    if (seen.has(cls)) continue;
    seen.add(cls);
    // count children clipped by this container
    let n = 0, worst = 0, worstText = null;
    const rootR = r;
    const walk = (parent) => {
      for (const c of parent.children) {
        const cs = getComputedStyle(c);
        if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        const cr = c.getBoundingClientRect();
        if (cr.height > 4 && (cr.bottom > rootR.bottom + 2 || cr.top < rootR.top - 2)) {
          n++;
          const by = Math.round(Math.max(cr.bottom - rootR.bottom, rootR.top - cr.top));
          if (by > worst) { worst = by; worstText = (c.textContent || '').trim().slice(0, 36); }
        }
        walk(c);
      }
    };
    walk(el);
    cands.push({cls: cls.slice(0, 110), w: Math.round(r.width), h: Math.round(r.height),
      scrollH: el.scrollHeight, clientH: el.clientHeight, fixedH: /h-\[\d{3,4}px\]/.test(cls),
      clip_n: n, clip_worst: worst, clip_worst_text: worstText});
  }
  return cands.slice(0, 6);
})()"""

SEQ_JS = r"""(() => {
  const hits = [];
  const walk = (el) => {
    for (const c of el.children) {
      const own = Array.from(c.childNodes).filter(n => n.nodeType === 3)
        .map(n => n.textContent.trim()).join(' ').trim();
      if (/^sequence\s*·\s*\d+\s*steps$/i.test(own)) {
        const r = c.getBoundingClientRect();
        hits.push({text: own, tag: c.tagName.toLowerCase(), fs: getComputedStyle(c).fontSize,
                   x: Math.round(r.x), y: Math.round(r.y + window.scrollY)});
      }
      walk(c);
    }
  };
  walk(document.body);
  return hits;
})()"""

FLOATCARDS_JS = r"""(() => {
  const out = [];
  for (const el of document.querySelectorAll('main [class*=absolute]')) {
    const t = (el.textContent || '').trim();
    if (/^(OPEN FINDINGS|SURFACE|KILL CHAIN)/i.test(t) && t.length < 60 && el.querySelector('svg, [class*=border]') !== null || /^(OPEN FINDINGS|SURFACE|KILL CHAIN)\s*\d+/i.test(t) && t.length < 60) {
      const cs = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      out.push({text: t.slice(0, 30), bg: cs.backgroundColor, opacity: cs.opacity,
                backdrop: cs.backdropFilter, x: Math.round(r.x), y: Math.round(r.y)});
    }
  }
  return out.slice(0, 8);
})()"""

MICROLABEL_JS = r"""(() => {
  // smallest font sizes in the hero cards region (first two sections)
  const secs = Array.from(document.querySelectorAll('main section')).slice(0, 2);
  const sizes = {};
  const rows = [];
  for (const s of secs) {
    for (const el of s.querySelectorAll('*')) {
      if (el.children.length === 0 && (el.textContent || '').trim().length > 0) {
        const fs = parseFloat(getComputedStyle(el).fontSize);
        if (fs < 10) {
          sizes[fs] = (sizes[fs] || 0) + 1;
          if (rows.length < 20) rows.push({fs, t: (el.textContent || '').trim().slice(0, 24)});
        }
      }
    }
  }
  const minFs = sizes.length ? Math.min(...Object.keys(sizes).map(Number)) : null;
  return {minFs, sizes, rows};
})()"""

ACCORDION_JS = r"""(() => {
  // operating loop accordion: rows are buttons whose text starts with 0N
  const btns = Array.from(document.querySelectorAll('main button')).filter(b =>
    /^0\d/.test((b.textContent || '').trim()));
  const out = [];
  for (const b of btns.slice(0, 6)) {
    const cs = getComputedStyle(b);
    const r = b.getBoundingClientRect();
    out.push({text: (b.textContent || '').trim().slice(0, 30),
      paddingLeft: cs.paddingLeft, padRight: cs.paddingRight,
      x: Math.round(r.x), w: Math.round(r.width), expanded: b.getAttribute('aria-expanded')});
  }
  return out;
})()"""

CTA_JS = r"""(() => {
  const h2s = Array.from(document.querySelectorAll('main h2'));
  const cta = h2s.find(h => /agent break|Could an agent/i.test(h.textContent || ''));
  if (!cta) return null;
  const cs = getComputedStyle(cta);
  const r = cta.getBoundingClientRect();
  return {text: cta.textContent.trim().slice(0, 60), fs: cs.fontSize, lh: cs.lineHeight,
          w: Math.round(r.width), h: Math.round(r.height), x: Math.round(r.x)};
})()"""


async def one(browser, route, checks, shots=()):
    ctx = await browser.new_context(viewport={"width": VP[1], "height": VP[2]})
    page = await ctx.new_page()
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)[:150]))
    rep = {"route": route, "pageerrors": errs}
    await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
    await page.wait_for_timeout(2200)
    for name, js in checks.items():
        try:
            rep[name] = await page.evaluate(js)
        except Exception as e:
            rep[name] = {"error": str(e)[:100]}
    for shot in shots:
        await page.screenshot(path=f"{OUT}/{route.strip('/').replace('/', '-') or 'home'}.{shot}.png")
    await ctx.close()
    return rep


async def main():
    from playwright.async_api import async_playwright
    os.makedirs(OUT, exist_ok=True)
    report = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        # F1 — hero windows on product routes (incl /platform)
        report["hero_windows"] = {}
        for route in ["/platform", "/platform/black-box", "/platform/white-box",
                      "/platform/cloud", "/platform/code-review", "/platform/agents"]:
            r = await one(browser, route, {"windows": HERO_WIN_JS})
            report["hero_windows"][route] = r["windows"]
        # F2 — sequence label dedup
        rep_seq = await one(browser, "/solutions/enterprise", {"seq": SEQ_JS})
        report["sequence_labels"] = rep_seq["seq"]
        # F3 — floating cards opaque
        rep_cards = await one(browser, "/", {"cards": FLOATCARDS_JS}, shots=("hero-float",))
        report["floating_cards"] = rep_cards["cards"]
        # F4 — micro-label floors
        report["micro_solutions"] = (await one(browser, "/solutions", {"ml": MICROLABEL_JS}))["ml"]
        report["micro_enterprise"] = (await one(browser, "/solutions/enterprise", {"ml": MICROLABEL_JS}))["ml"]
        # F5 — accordion row padding
        report["accordion_rows"] = (await one(browser, "/", {"rows": ACCORDION_JS}))["rows"]
        # F6 — CTA h2 sanity
        report["cta_h2"] = (await one(browser, "/", {"cta": CTA_JS}))["cta"]
        await browser.close()

    with open(f"{OUT}/fixcheck.json", "w") as f:
        json.dump(report, f, indent=1)
    print(json.dumps(report, indent=1)[:9000])

asyncio.run(main())
