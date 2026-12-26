#!/usr/bin/env python3
"""C2 generic geometry probe — for a list of (route, label, clip, target-texts):
scroll to region, capture 2x clip screenshot, dump exact rects + computed styles
of elements whose text matches targets. Writes evidence JSON + PNG per label.
Usage: python3 c2_probe.py <config.json>"""
import asyncio, json, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

async def main(cfg_path):
    cfgs = json.load(open(cfg_path))
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for cfg in cfgs:
            route, label = cfg["route"], cfg["label"]
            clip = cfg["clip"]
            targets = cfg.get("targets", [])
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900},
                                            device_scale_factor=2)
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2500)
            # settle any hero animation
            await page.wait_for_timeout(1500)
            detail = {}
            if targets:
                detail = await page.evaluate("""
(targets) => {
  const out = {};
  const grab = (txt) => Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && (el.textContent || '').trim() === txt).map(el => {
    const b = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return {x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
      fs: cs.fontSize, lh: cs.lineHeight, color: cs.color, display: cs.display,
      opacity: cs.opacity, visibility: cs.visibility,
      cls: (el.className || '').toString().slice(0, 90),
      parentCls: el.parentElement ? (el.parentElement.className || '').toString().slice(0, 90) : ''};
  });
  for (const t of targets) out[t] = grab(t);
  return out;
}
""", targets)
            await page.screenshot(path=f"{OUT}/{label}.clip.png", full_page=True, clip=clip)
            with open(f"{OUT}/{label}.probe.json", "w") as f:
                json.dump({"route": route, "clip": clip, "detail": detail}, f, indent=1)
            print(f"=== {route} :: {label}")
            for t, hits in detail.items():
                for hh in hits[:3]:
                    print(f"  {t!r}: x={hh['x']} y={hh['y']} w={hh['w']} h={hh['h']} fs={hh['fs']} lh={hh['lh']} disp={hh['display']} vis={hh['visibility']} op={hh['opacity']}")
                    print(f"        cls={hh['cls'][:80]}")
            await ctx.close()
        await browser.close()

asyncio.run(main(sys.argv[1]))