#!/usr/bin/env python3
"""a1_header.py — probe header/nav geometry on a route (mobile).
Reports rects of header, logo, nav links, hamburger, utility bar.
"""
import sys, json, asyncio
ROUTE = sys.argv[1]
BASE = "https://harchsecurity.tech"
JS = r"""
(() => {
  const out = [];
  const describe = (el) => {
    const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return {tag: el.tagName, label: (el.getAttribute('aria-label')||el.textContent||'').trim().slice(0,40),
      rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      display: cs.display, visibility: cs.visibility, opacity: cs.opacity,
      position: cs.position, transform: cs.transform !== 'none' ? cs.transform.slice(0,40) : null,
      overflow: cs.overflow, clip: cs.clipPath !== 'none' ? String(cs.clipPath).slice(0,40) : null,
      parentHidden: (() => {let p = el.parentElement; while(p){const s=getComputedStyle(p);
        if(s.display==='none'||s.visibility==='hidden'||+s.opacity===0) return true; p=p.parentElement;} return false;})()};
  };
  const hdr = document.querySelector('header') || document.querySelector('[class*=header i]');
  if (hdr) out.push({role:'header', ...describe(hdr)});
  for (const el of document.querySelectorAll('header a, header button, [aria-label*=menu i]')) out.push(describe(el));
  const nav = document.querySelector('nav');
  if (nav) out.push({role:'nav', ...describe(nav)});
  return out;
})()
"""
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width":390,"height":844}, is_mobile=True, has_touch=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        page = await ctx.new_page()
        await page.goto(BASE + ROUTE, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2000)
        data = await page.evaluate(JS)
        await ctx.close(); await browser.close()
    print(json.dumps(data, indent=1))
asyncio.run(main())
