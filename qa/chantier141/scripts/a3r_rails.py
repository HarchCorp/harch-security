#!/usr/bin/env python3
"""A3r probe: /guides card rail (grid, card sizes, meta rows) at tablet+laptop;
article right-rail clipped text at laptop; tablet header 'Read the letter' overlap;
guides article chip overlap (03A WORKFLOW vs NIST SP 800-115) at tablet."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
VPS = {"tablet": (768, 1024), "laptop": (1280, 800)}

GUIDES_JS = r"""
(() => {
  const out = {cards: [], metaRows: [], h2s: [], chipOverlaps: []};
  // guide cards: links in main with substantial size
  for (const a of document.querySelectorAll('main a')) {
    const r = a.getBoundingClientRect();
    if (r.width < 150 || r.height < 100) continue;
    const kids = {};
    for (const k of a.querySelectorAll('*')) {
      const kr = k.getBoundingClientRect();
      if (kr.width < 4 || kr.height < 4) continue;
      const tag = k.tagName.toLowerCase();
      kids[tag] = kids[tag] || [];
      if (kids[tag].length < 6) kids[tag].push({cls: (k.className||'').toString().slice(0,60),
        w: Math.round(kr.width), h: Math.round(kr.height), x: Math.round(kr.x), y: Math.round(kr.y),
        text: (k.textContent||'').trim().slice(0,40)});
    }
    out.cards.push({href: a.getAttribute('href'), w: Math.round(r.width), h: Math.round(r.height),
      x: Math.round(r.x), y: Math.round(r.y + scrollY), kids});
  }
  for (const h2 of document.querySelectorAll('main h2')) {
    const r = h2.getBoundingClientRect();
    out.h2s.push({text: h2.textContent.trim().slice(0,50), w: Math.round(r.width),
      fs: getComputedStyle(h2).fontSize, wrap: getComputedStyle(h2).textWrap});
  }
  return out;
})()
"""

RAIL_JS = r"""
(() => {
  const out = {rails: [], clippedCandidates: [], headerArea: []};
  // elements with overflow-x auto/scroll that contain >1 card-ish child
  for (const el of document.querySelectorAll('main *')) {
    const cs = getComputedStyle(el);
    if ((cs.overflowX === 'auto' || cs.overflowX === 'scroll') && el.clientWidth > 100) {
      const kids = el.children.length;
      if (kids >= 2) {
        const r = el.getBoundingClientRect();
        out.rails.push({cls: (el.className||'').toString().slice(0,100),
          scrollW: el.scrollWidth, clientW: el.clientWidth,
          snap: cs.scrollSnapType, kids, x: Math.round(r.x), w: Math.round(r.width)});
      }
    }
  }
  // find text nodes clipped: scrollW > clientW, report ellipsis state
  for (const el of document.querySelectorAll('main *')) {
    if (el.children.length > 0) continue;
    const t = (el.textContent || '').trim();
    if (!t || t.length < 10) continue;
    if (el.scrollWidth > el.clientWidth + 3) {
      const cs = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      out.clippedCandidates.push({text: t.slice(0,60), tag: el.tagName,
        cls: (el.className||'').toString().slice(0,80),
        scrollW: el.scrollWidth, clientW: el.clientWidth,
        textOverflow: cs.textOverflow, whiteSpace: cs.whiteSpace, overflowX: cs.overflowX,
        x: Math.round(r.x), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height)});
    }
  }
  // header area elements at tablet: find "Read the letter" and the nav links
  for (const el of document.querySelectorAll('body *')) {
    const t = (el.textContent || '').trim();
    if (t === 'Read the letter' || (t.startsWith('Read the letter') && t.length < 30)) {
      const r = el.getBoundingClientRect();
      out.headerArea.push({text: t.slice(0,30), tag: el.tagName, cls: (el.className||'').toString().slice(0,80),
        x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
        href: el.getAttribute('href') || (el.closest('a') ? el.closest('a').getAttribute('href') : null)});
    }
  }
  return out;
})()
"""

CHIP_JS = r"""
(() => {
  // locate '03A WORKFLOW' chip and 'NIST SP 800-115' link; measure their rects + text sizes
  const out = [];
  const all = document.querySelectorAll('body *');
  for (const el of all) {
    const t = (el.textContent || '').trim();
    if ((t.includes('03A') || t.includes('NIST SP 800-115')) && t.length < 60) {
      const r = el.getBoundingClientRect();
      if (r.width === 0) continue;
      out.push({text: t.slice(0,50), tag: el.tagName, cls: (el.className||'').toString().slice(0,70),
        x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
        fs: getComputedStyle(el).fontSize});
    }
  }
  return out;
})()
"""

async def main():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        # 1. guides index
        for vp in ("tablet", "laptop"):
            ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
            page = await ctx.new_page()
            await page.goto(BASE + "/guides", wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(1200)
            results[f"guides-index@{vp}"] = await page.evaluate(GUIDES_JS)
            await ctx.close()
        # 2. article rail probe (right rail clipped text) at laptop + tablet
        for route in ("/writing/anatomy-of-an-idor", "/writing/dependency-confusion", "/guides/ai-penetration-testing"):
            for vp in ("laptop", "tablet"):
                ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
                page = await ctx.new_page()
                await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
                await page.wait_for_timeout(1200)
                results[f"rail@{route}@{vp}"] = await page.evaluate(RAIL_JS)
                if route == "/guides/ai-penetration-testing" and vp == "tablet":
                    results["chip@ai-pentest@tablet"] = await page.evaluate(CHIP_JS)
                await ctx.close()
        await browser.close()
    with open("/home/z/my-project/harch-security/qa/chantier141/evidence/A3r/rails-guides.json", "w") as f:
        json.dump(results, f, indent=1, ensure_ascii=False)
    print(json.dumps(results, indent=1, ensure_ascii=False)[:9000])
asyncio.run(main())
