#!/usr/bin/env python3
"""A3r probe 6: article block map at tablet — sequence of top-level blocks,
visibility of toc vs tldr, plus computed styles to explain overlap."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"

BLOCK_JS = r"""
(() => {
  const out = {blocks: [], tocInfo: null};
  // find the deepest common parent that holds the article flow
  const header = document.querySelector('main header');
  let parent = header ? header.parentElement : document.querySelector('main');
  out.parentCls = (parent ? (parent.className||'').toString().slice(0,80) : null);
  if (parent) {
    for (const el of parent.children) {
      const r = el.getBoundingClientRect();
      const cs = getComputedStyle(el);
      out.blocks.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,90),
        text: (el.textContent||'').trim().slice(0,36),
        x: Math.round(r.x), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height),
        pos: cs.position, display: cs.display, overflow: cs.overflow, z: cs.zIndex});
    }
  }
  // the grid that wraps toc + body
  const grid = document.querySelector('[class*="grid"][class*="grid-cols"]');
  // toc container: the visible toc links' parent
  const tocLinks = Array.from(document.querySelectorAll('.toc-link')).filter(t => t.getBoundingClientRect().width > 5);
  if (tocLinks.length) {
    const cont = tocLinks[0].closest('nav, aside, div');
    const r = cont.getBoundingClientRect();
    const cs = getComputedStyle(cont);
    out.tocInfo = {cls: (cont.className||'').toString().slice(0,100),
      tag: cont.tagName, x: Math.round(r.x), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height),
      pos: cs.position, display: cs.display, overflowY: cs.overflowY, sticky: cs.position + '/' + cs.top,
      childCount: cont.children.length};
  }
  // tldr detail state
  const tldr = document.querySelector('.tldr');
  if (tldr) {
    const cs = getComputedStyle(tldr);
    const r = tldr.getBoundingClientRect();
    out.tldrInfo = {pos: cs.position, display: cs.display, transform: cs.transform,
      x: Math.round(r.x), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height)};
    // tldr's parent chain
    out.tldrParent = (() => { let p = tldr.parentElement, chain = [];
      for (let i = 0; i < 5 && p; i++) { const pr = p.getBoundingClientRect();
        chain.push(p.tagName + '.' + (p.className||'').toString().slice(0,50) + ' y=' + Math.round(pr.y + scrollY) + ' h=' + Math.round(pr.height));
        p = p.parentElement; } return chain; })();
  }
  return out;
})()
"""

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 768, "height": 1024})
        page = await ctx.new_page()
        await page.goto(BASE + "/guides/ai-penetration-testing", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(1200)
        data = await page.evaluate(BLOCK_JS)
        await ctx.close(); await browser.close()
    with open("/home/z/my-project/harch-security/qa/chantier141/evidence/A3r/article-blockmap.json", "w") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
    print(json.dumps(data, indent=1, ensure_ascii=False)[:6000])
asyncio.run(main())
