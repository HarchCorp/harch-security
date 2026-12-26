#!/usr/bin/env python3
"""C2r — verify round-1 FIXED-LOCAL items in production at desktop (1440x900) + one laptop spot-check.

X014 desktop: hero console windows fit content (black-box, code-review).
X015: 'sequence · 0N steps' duplication removed on /solutions/*.
X016: /contact INCIDENT chip padding.
X019: solutions hero-card micro-labels raised to 9px floor.
X021: /guides/cloud-attack-paths H1 no 'route,' widow (laptop 1280x800 spot check).
Also: guides code-block clipped-text-x triage (designed scroll vs hard clip).
Evidence -> evidence/C2r/fixcheck-r2.json
"""
import asyncio, json
from playwright.async_api import async_playwright

OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C2r"

X014 = r"""
(() => {
  // hero console windows: fixed-height overflow-hidden panels in the hero
  const out = [];
  const panels = Array.from(document.querySelectorAll('div[class*=overflow-hidden], div[style*=overflow]')).filter(p => {
    const cs = getComputedStyle(p);
    if (cs.overflow !== 'hidden' && !cs.overflow.includes('hidden')) return false;
    const r = p.getBoundingClientRect();
    return r.y < 900 && r.width > 300 && r.height > 200 && (p.querySelector('code,pre,table,svg') !== null || /console|terminal|diff/i.test((p.className||'').toString()));
  });
  const seen = new Set();
  for (const p of panels) {
    const pr = p.getBoundingClientRect();
    // deepest content: scrollHeight vs clientHeight
    let inner = p.scrollHeight, innerW = p.scrollWidth;
    out.push({cls: (p.className||'').toString().slice(0,80),
      rect: [Math.round(pr.x), Math.round(pr.y), Math.round(pr.width), Math.round(pr.height)],
      scrollH: p.scrollHeight, clientH: p.clientHeight,
      clippedY: p.scrollHeight - p.clientHeight, clippedX: p.scrollWidth - p.clientWidth});
  }
  return out.slice(0, 12);
})()
"""

X015 = r"""
(() => {
  const hits = [];
  const walk = (root) => {
    for (const el of root.querySelectorAll('span,p,div,text,tspan')) {
      const t = (el.textContent || '').trim();
      if (/^sequence\s*·\s*\d+\s*steps$/i.test(t) && el.children.length === 0) {
        const r = el.getBoundingClientRect();
        hits.push({text: t, rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
          fs: getComputedStyle(el).fontSize, tag: el.tagName.toLowerCase(),
          inSvg: !!el.ownerSVGElement || el.tagName.toLowerCase() === 'text' || el.tagName.toLowerCase() === 'tspan'});
      }
    }
  };
  walk(document);
  return {count: hits.length, hits};
})()
"""

X019 = r"""
(() => {
  // micro-labels in the solutions hero exhibit cards + estate/cadence cards
  const out = [];
  for (const el of document.querySelectorAll('span,p,div')) {
    if (el.children.length) continue;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    const t = (el.textContent || '').trim();
    if (!t || t.length < 3 || t.length > 40) continue;
    if (fs < 9) {
      const r = el.getBoundingClientRect();
      if (r.width < 2 || r.y < 100) continue;
      out.push({text: t.slice(0,30), fs, rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)]});
    }
  }
  return {count: out.length, items: out.slice(0, 40)};
})()
"""

X016 = r"""
(() => {
  const out = [];
  for (const el of document.querySelectorAll('code,span')) {
    if (el.children.length) continue;
    if (!/incident/i.test((el.textContent || '').trim())) continue;
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    out.push({tag: el.tagName.toLowerCase(), text: (el.textContent||'').trim().slice(0,20),
      rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      pad: {t: cs.paddingTop, b: cs.paddingBottom, l: cs.paddingLeft, r: cs.paddingRight}, fs: cs.fontSize});
  }
  return out;
})()
"""

X021 = r"""
(() => {
  const h1 = document.querySelector('h1');
  if (!h1) return {found: false};
  const range = document.createRange(); range.selectNodeContents(h1);
  const lines = Array.from(range.getClientRects()).filter(r => r.width > 5);
  const pr = h1.getBoundingClientRect();
  return {found: true, rect: [Math.round(pr.x), Math.round(pr.y), Math.round(pr.width), Math.round(pr.height)],
    fs: getComputedStyle(h1).fontSize,
    lineRects: lines.map(r => [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)]),
    text: h1.textContent.trim()};
})()
"""

CLIPCODE = r"""
(() => {
  // code panels flagged clipped-text-x: check scrollability
  const out = [];
  for (const el of document.querySelectorAll('pre,code,div')) {
    const r = el.getBoundingClientRect();
    if (r.width < 100) continue;
    if (el.scrollWidth > el.clientWidth + 3 && el.clientWidth > 500) {
      const cs = getComputedStyle(el);
      out.push({tag: el.tagName.toLowerCase(), cls: (el.className||'').toString().slice(0,60),
        rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
        scrollW: el.scrollWidth, clientW: el.clientWidth, overflowX: cs.overflowX,
        text: (el.textContent||'').trim().slice(0,40)});
    }
  }
  return out.slice(0, 10);
})()
"""

async def load(browser, route, w=1440, h=900, scroll=None):
    ctx = await browser.new_context(viewport={"width": w, "height": h})
    page = await ctx.new_page()
    await page.goto("https://harchsecurity.tech" + route, wait_until="networkidle", timeout=45000)
    await page.wait_for_timeout(2000)
    if scroll is not None:
        await page.evaluate(f"window.scrollTo(0, {scroll})")
        await page.wait_for_timeout(1200)
    return ctx, page

async def main():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        for route in ["/platform/black-box", "/platform/code-review", "/platform/white-box", "/platform/agents"]:
            ctx, page = await load(browser, route)
            results[f"x014{route}"] = await page.evaluate(X014)
            await ctx.close()

        for route in ["/solutions", "/solutions/enterprise", "/solutions/security-teams",
                      "/solutions/startups", "/solutions/engineering-teams"]:
            ctx, page = await load(browser, route)
            results[f"x015{route}"] = await page.evaluate(X015)
            await ctx.close()

        ctx, page = await load(browser, "/solutions/enterprise", scroll=900)
        results["x019-enterprise"] = await page.evaluate(X019)
        await ctx.close()
        ctx, page = await load(browser, "/solutions/startups", scroll=900)
        results["x019-startups"] = await page.evaluate(X019)
        await ctx.close()

        ctx, page = await load(browser, "/contact")
        results["x016-contact"] = await page.evaluate(X016)
        await ctx.close()

        # X021 at laptop 1280x800
        ctx, page = await load(browser, "/guides/cloud-attack-paths", w=1280, h=800)
        results["x021-cloudpaths-laptop"] = await page.evaluate(X021)
        await ctx.close()

        # guides code clip triage
        for route in ["/guides/ai-penetration-testing", "/guides/cloud-attack-paths"]:
            ctx, page = await load(browser, route, scroll=4600)
            results[f"clipcode{route}"] = await page.evaluate(CLIPCODE)
            await ctx.close()

        await browser.close()
    with open(f"{OUT}/fixcheck-r2.json", "w") as f:
        json.dump(results, f, indent=1)
    print(json.dumps(results, indent=1)[:9000])

asyncio.run(main())
