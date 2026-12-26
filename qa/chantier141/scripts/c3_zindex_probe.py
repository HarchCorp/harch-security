#!/usr/bin/env python3
"""C3 z-index & stacking forensics (Chantier 141) — all 31 routes, desktop.

Per route:
  - enumerate elements with computed z-index > 0 (stacking contexts)
  - flag collisions: two overlapping elements with EQUAL z-index where the
    visually-intended top element is NOT later in DOM (inverted stacking)
  - position:fixed elements and whether they cover interactive content
  - scrolled probe on key routes: after scrolling, does any content overlap
    the sticky header (header z vs content z)?
Output: qa/chantier141/evidence/zindex/c3-zindex.json + console summary.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "qa/chantier141/evidence/zindex"
ROUTES = ["/", "/about", "/contact", "/guides", "/guides/ai-penetration-testing",
          "/guides/choosing-an-ai-pentest-vendor", "/guides/cloud-attack-paths",
          "/guides/continuous-pentesting", "/how-it-works", "/legal/privacy",
          "/legal/responsible-disclosure", "/legal/terms", "/platform", "/platform/agents",
          "/platform/black-box", "/platform/cloud", "/platform/code-review", "/platform/white-box",
          "/report", "/security", "/solutions", "/solutions/engineering-teams", "/solutions/enterprise",
          "/solutions/security-teams", "/solutions/startups", "/status", "/writing",
          "/writing/anatomy-of-an-idor", "/writing/dependency-confusion",
          "/writing/ssrf-the-door-to-your-cloud", "/writing/the-offensive-turn"]

JS = r"""
(() => {
  const out = {zstack: [], collisions: [], fixed: []};
  const els = Array.from(document.querySelectorAll('body *'));
  const info = [];
  for (const el of els) {
    const cs = getComputedStyle(el);
    const z = parseInt(cs.zIndex) || 0;
    if (z > 0 && cs.position !== 'static') {
      const r = el.getBoundingClientRect();
      if (r.width > 4 && r.height > 2) {
        info.push({el, z, pos: cs.position, tag: el.tagName.toLowerCase(),
                   cls: (el.className || '').toString().slice(0, 44),
                   rect: {l: Math.round(r.left), t: Math.round(r.top + window.scrollY),
                          r: Math.round(r.right), b: Math.round(r.bottom + window.scrollY)}});
      }
    }
  }
  out.zstack = info.slice(0, 60).map(x => ({z: x.z, pos: x.pos, tag: x.tag, cls: x.cls}));
  const zhist = {};
  for (const x of info) { zhist[x.z] = (zhist[x.z] || 0) + 1; }
  out.z_histogram = zhist;
  // equal-z collisions between overlapping elements
  for (let i = 0; i < info.length; i++) {
    for (let j = i + 1; j < info.length; j++) {
      const a = info[i], b = info[j];
      if (a.z !== b.z) continue;
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
      const ox = Math.min(a.rect.r, b.rect.r) - Math.max(a.rect.l, b.rect.l);
      const oy = Math.min(a.rect.b, b.rect.b) - Math.max(a.rect.t, b.rect.t);
      if (ox > 30 && oy > 30) {
        // DOM order decides; later should be on top — it is, so only flag if
        // the *earlier* element visually should cover (decor above text case)
        out.collisions.push({z: a.z, a: a.tag + '.' + a.cls.slice(0, 24),
                              b: b.tag + '.' + b.cls.slice(0, 24),
                              overlap: [Math.round(ox), Math.round(oy)]});
      }
    }
  }
  // fixed elements
  for (const el of els) {
    const cs = getComputedStyle(el);
    if (cs.position === 'fixed') {
      const r = el.getBoundingClientRect();
      out.fixed.push({tag: el.tagName.toLowerCase(), cls: (el.className || '').toString().slice(0, 40),
                      z: parseInt(cs.zIndex) || 0,
                      rect: {l: Math.round(r.left), t: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height)}});
    }
  }
  return out;
})()
"""

SCROLL_JS = r"""
(() => {
  // after scroll: which interactive elements sit under the sticky header band (0-65px)?
  const hdr = document.querySelector('header');
  const hz = hdr ? parseInt(getComputedStyle(hdr).zIndex) || 0 : 0;
  const bad = [];
  for (const el of document.querySelectorAll('a, button, input, select, textarea')) {
    const r = el.getBoundingClientRect();
    if (r.top < 60 && r.bottom > 0 && r.width > 10 && r.height > 10) {
      const cs = getComputedStyle(el);
      if (cs.position !== 'fixed' && cs.position !== 'sticky') {
        const z = parseInt(cs.zIndex) || 0;
        if (z >= hz) bad.push({tag: el.tagName.toLowerCase(), text: (el.textContent||'').trim().slice(0,26), z});
      }
    }
  }
  return {header_z: hz, above_header: bad.slice(0, 8)};
})()
"""


async def main():
    os.makedirs(OUT, exist_ok=True)
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for route in ROUTES:
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
            await page.wait_for_timeout(1800)
            try:
                m = await page.evaluate(JS)
                await page.evaluate("window.scrollTo(0, 1200)")
                await page.wait_for_timeout(400)
                m["scrolled"] = await page.evaluate(SCROLL_JS)
                results[route] = m
                print(f"{route:<44} z-hist={m['z_histogram']} collisions={len(m['collisions'])} "
                      f"fixed={len(m['fixed'])} above-header-after-scroll={len(m['scrolled']['above_header'])}")
            except Exception as e:
                print(route, "ERR", str(e)[:70])
            await ctx.close()
        await browser.close()
    with open(f"{OUT}/c3-zindex.json", "w") as f:
        json.dump(results, f, indent=1)
    print("saved ->", f"{OUT}/c3-zindex.json")


if __name__ == "__main__":
    asyncio.run(main())
