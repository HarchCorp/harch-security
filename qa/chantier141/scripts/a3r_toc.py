#!/usr/bin/env python3
"""A3r probe 4: tablet header 'Read the letter' geometry; ai-pentest TOC vs body
overlap at tablet; /writing index card internals at tablet."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
VPS = {"tablet": (768, 1024)}

HEADER_JS = r"""
(() => {
  const out = {header: null, rows: []};
  const hd = document.querySelector('header') || document.querySelector('body > div');
  if (hd) {
    const hr = hd.getBoundingClientRect();
    out.header = {h: Math.round(hr.height), w: Math.round(hr.width), y: Math.round(hr.y)};
    for (const el of hd.querySelectorAll('*')) {
      const r = el.getBoundingClientRect();
      if (r.width < 30 || r.height < 8) continue;
      if (r.y > 200) continue;
      const cs = getComputedStyle(el);
      out.rows.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,70),
        text: (el.textContent||'').trim().slice(0,30),
        x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
        pos: cs.position, display: cs.display, z: cs.zIndex});
    }
  }
  return out;
})()
"""

TOC_JS = r"""
(() => {
  const out = {toc: null, nist: [], bodyFirstLines: []};
  const tocLinks = document.querySelectorAll('.toc-link, [class*="toc"]');
  for (const t of tocLinks) {
    const r = t.getBoundingClientRect();
    if (r.width < 50) continue;
    const txt = (t.textContent || '').trim();
    if (txt.includes('03A') || txt.includes('WORKFLOW')) {
      const cs = getComputedStyle(t);
      out.toc = {tag: t.tagName, cls: (t.className||'').toString().slice(0,80),
        x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
        pad: cs.padding, margin: cs.margin,
        parentCls: (t.parentElement ? (t.parentElement.className||'').toString().slice(0,80) : null),
        parentPos: t.parentElement ? getComputedStyle(t.parentElement).position : null};
    }
  }
  for (const el of document.querySelectorAll('a')) {
    const t = (el.textContent || '').trim();
    if (t === 'NIST SP 800-115') {
      const r = el.getBoundingClientRect();
      out.nist.push({x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
        cls: (el.className||'').toString().slice(0,60),
        ancestor: (() => { let p = el.parentElement, chain = [];
          for (let i = 0; i < 4 && p; i++) { chain.push(p.tagName + '.' + (p.className||'').toString().slice(0,40)); p = p.parentElement; }
          return chain.join(' > '); })()});
    }
  }
  return out;
})()
"""

WRITING_CARDS_JS = r"""
(() => {
  const out = [];
  for (const a of document.querySelectorAll('main a')) {
    const r = a.getBoundingClientRect();
    if (r.width < 180 || r.width > 260 || r.height < 100) continue;
    const title = a.querySelector('h2,h3, [class*="display"]');
    const kids = [];
    for (const k of a.querySelectorAll('*')) {
      const kr = k.getBoundingClientRect();
      if (kr.width < 5 || kr.height < 5) continue;
      kids.push({tag: k.tagName, cls: (k.className||'').toString().slice(0,70),
        text: (k.textContent||'').trim().slice(0,36),
        x: Math.round(kr.x), y: Math.round(kr.y + scrollY), w: Math.round(kr.width), h: Math.round(kr.height),
        fs: getComputedStyle(k).fontSize});
    }
    out.push({href: a.getAttribute('href'), w: Math.round(r.width), h: Math.round(r.height),
      y: Math.round(r.y + scrollY), kids: kids.slice(0, 14)});
  }
  return out;
})()
"""

async def main():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        vp = "tablet"
        for route in ("/guides/ai-penetration-testing", "/writing/anatomy-of-an-idor"):
            ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(1200)
            results[f"header@{route}@tablet"] = await page.evaluate(HEADER_JS)
            await ctx.close()
        ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
        page = await ctx.new_page()
        await page.goto(BASE + "/guides/ai-penetration-testing", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(1200)
        results["toc@ai-pentest@tablet"] = await page.evaluate(TOC_JS)
        await ctx.close()
        ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
        page = await ctx.new_page()
        await page.goto(BASE + "/writing", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(1500)
        results["writing-cards@tablet"] = await page.evaluate(WRITING_CARDS_JS)
        await ctx.close()
        await browser.close()
    with open("/home/z/my-project/harch-security/qa/chantier141/evidence/A3r/toc-header-cards.json", "w") as f:
        json.dump(results, f, indent=1, ensure_ascii=False)
    print(json.dumps(results, indent=1, ensure_ascii=False)[:10000])
asyncio.run(main())
