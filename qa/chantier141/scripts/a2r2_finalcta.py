#!/usr/bin/env python3
"""A2r — FinalCta vs footer junction check (home, desktop+wide).

The full-page geometry flagged 'Request access →' (final CTA button, with a
duplicated hover label) overlapping the footer 'All writing' link by ~150x31.
Measure precisely in document coords and shoot the junction crop.
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/A2r"

JS = r"""
(() => {
  const hits = [];
  for (const el of document.querySelectorAll('a, button, h2 span, span')) {
    const t = (el.textContent||'').trim();
    if ((t.includes('Request access') || t === 'All writing') && el.closest('a,button') === null || true) {
      if (t.includes('Request access') || t === 'All writing') {
        const r = el.getBoundingClientRect();
        if (r.width < 2 && r.height < 2) continue;
        const cs = getComputedStyle(el);
        hits.push({tag: el.tagName, text: t.slice(0,40), href: el.getAttribute('href'),
          y: Math.round(r.y + scrollY), x: Math.round(r.x), w: Math.round(r.width), h: Math.round(r.height),
          display: cs.display, pos: cs.position, overflow: cs.overflow,
          clip: cs.clip, transform: cs.transform.slice(0,40)});
      }
    }
  }
  // dedupe by (text, y)
  const seen = {};
  for (const h of hits) { const k = h.text + ':' + h.y; if (!seen[k]) seen[k] = h; }
  return Object.values(seen);
})()
"""


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp, (w, h) in {"desktop": (1440, 900), "wide": (1920, 1280)}.items():
            ctx = await browser.new_context(viewport={"width": w, "height": h})
            page = await ctx.new_page()
            await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2500)
            hits = await page.evaluate(JS)
            print(f"--- {vp}")
            for h_ in hits:
                print("   ", json.dumps(h_))
            # overlap calc between Request-access-ish and All writing
            ra = [h_ for h_ in hits if "Request access" in h_["text"]]
            aw = [h_ for h_ in hits if h_["text"] == "All writing"]
            for a in ra:
                for b in aw:
                    ox = min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"])
                    oy = min(a["y"] + a["h"], b["y"] + b["h"]) - max(a["y"], b["y"])
                    if ox > 0 and oy > 0:
                        print(f"   OVERLAP {a['text']!r} x {b['text']!r} ox={ox} oy={oy}")
            # junction crop
            if aw:
                yv = aw[0]["y"] - 260
                await page.evaluate(f"window.scrollTo(0, {max(0, yv)})")
                await page.wait_for_timeout(500)
                await page.screenshot(path=f"{EV}/home.{vp}.finalcta-junction.png")
            await ctx.close()
        await browser.close()


asyncio.run(main())
