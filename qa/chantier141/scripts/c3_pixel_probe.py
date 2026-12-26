#!/usr/bin/env python3
"""C3 pixel-level forensic probe (Chantier 141).

For the 6 highest-traffic compositions at desktop 1440x900 @2x:
  crops: header (0-96), hero block, first seam band, CTA band before footer,
         footer top.
  DOM: nav link baseline alignment, h1 vs kicker/lede left edges, CTA button
       height/radius/padding-balance, seam band heights (160 home / 64 page
       grammar), header top offset, what sits above the header.
Outputs: qa/chantier141/evidence/pixel/<slug>.dom.json + crops/*.png
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "qa/chantier141/evidence/pixel"
ROUTES = ["/", "/platform", "/platform/black-box", "/solutions", "/how-it-works", "/report"]

MEASURE_JS = r"""
(() => {
  const out = {};
  const hd = document.querySelector('header');
  if (hd) {
    const r = hd.getBoundingClientRect();
    out.header = {y: Math.round(r.y), h: Math.round(r.height)};
    const sibs = [];
    let el = document.body.firstElementChild;
    while (el && sibs.length < 5) {
      const rr = el.getBoundingClientRect();
      sibs.push({tag: el.tagName.toLowerCase(), id: el.id || null,
                 cls: (el.className||'').toString().slice(0,50),
                 y: Math.round(rr.y), h: Math.round(rr.height)});
      el = el.nextElementSibling;
    }
    out.body_children = sibs;
  }
  const nav = document.querySelector('header nav') || document.querySelector('nav');
  if (nav) {
    out.navlinks = Array.from(nav.querySelectorAll('a')).slice(0, 12).map(a => {
      const r = a.getBoundingClientRect();
      return {t: a.textContent.trim().slice(0,20), top: +r.top.toFixed(1),
              bottom: +r.bottom.toFixed(1), cy: +(r.top + r.height/2).toFixed(1),
              h: +r.height.toFixed(1)};
    });
  }
  const h1 = document.querySelector('h1');
  if (h1) {
    const r1 = h1.getBoundingClientRect();
    out.h1 = {x: +r1.x.toFixed(1), y: +r1.y.toFixed(1), w: +r1.width.toFixed(1)};
    let prev = h1.previousElementSibling;
    while (prev && prev.getBoundingClientRect().height === 0) prev = prev.previousElementSibling;
    if (prev) {
      const rp = prev.getBoundingClientRect();
      out.pre_h1 = {tag: prev.tagName.toLowerCase(), text: (prev.textContent||'').trim().slice(0,40),
                    x: +rp.x.toFixed(1), w: +rp.width.toFixed(1)};
    }
    let next = h1.nextElementSibling;
    while (next && next.getBoundingClientRect().height === 0) next = next.nextElementSibling;
    if (next) {
      const rn = next.getBoundingClientRect();
      out.post_h1 = {tag: next.tagName.toLowerCase(), text: (next.textContent||'').trim().slice(0,40),
                     x: +rn.x.toFixed(1)};
    }
  }
  const bands = [];
  for (const el of document.querySelectorAll('div[aria-hidden=true]')) {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    if (r.width > 1000 && (Math.abs(r.height - 160) < 30 || Math.abs(r.height - 64) < 20)
        && cs.overflow === 'hidden' && el.querySelector('svg')) {
      bands.push({y: Math.round(r.y + window.scrollY), h: +r.height.toFixed(1),
                  ground: cs.backgroundColor,
                  svg_x: +el.querySelector('svg').getBoundingClientRect().x.toFixed(1),
                  svg_w: +el.querySelector('svg').getBoundingClientRect().width.toFixed(1)});
    }
  }
  out.seam_bands = bands;
  const mains = document.querySelectorAll('main section');
  const last = mains[mains.length - 1];
  if (last) {
    const hd2 = last.querySelector('h1,h2,h3');
    out.cta_section = {heading: hd2 ? hd2.textContent.trim().slice(0, 60) : null};
    out.cta_buttons = Array.from(last.querySelectorAll('a, button'))
      .filter(b => b.getBoundingClientRect().height > 20)
      .slice(0, 6)
      .map(b => {
        const r = b.getBoundingClientRect(); const cs = getComputedStyle(b);
        return {t: b.textContent.trim().slice(0, 26), h: +r.height.toFixed(1), w: +r.width.toFixed(1),
                radius: cs.borderRadius,
                padT: parseFloat(cs.paddingTop), padB: parseFloat(cs.paddingBottom),
                padL: parseFloat(cs.paddingLeft), padR: parseFloat(cs.paddingRight),
                fs: cs.fontSize, bg: cs.backgroundColor, color: cs.color};
      });
  }
  const ft = document.querySelector('footer');
  if (ft) {
    const r = ft.getBoundingClientRect();
    out.footer = {y: Math.round(r.y + window.scrollY), h: Math.round(r.height)};
  }
  return out;
})()
"""


async def probe_route(browser, route):
    name = (route.strip("/").replace("/", "-") or "home")
    result = {"route": route}
    ctx = None
    for attempt in range(2):
        try:
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900},
                                            device_scale_factor=2)
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
            await page.wait_for_timeout(3500)
            m = await page.evaluate(MEASURE_JS)
            result["dom"] = m
            with open(f"{OUT}/{name}.dom.json", "w") as f:
                json.dump(result, f, indent=1)
            # crops
            await page.screenshot(path=f"{OUT}/crops/{name}.header.png",
                                  clip={"x": 0, "y": 0, "width": 1440, "height": 96})

            async def shot_at(path, y_doc, height, x=0, width=1440):
                # scroll so that y_doc sits at viewport top, then viewport-relative clip
                await page.evaluate(f"window.scrollTo(0, {max(0, int(y_doc))})")
                await page.wait_for_timeout(250)
                await page.screenshot(path=path,
                                      clip={"x": x, "y": 0, "width": width,
                                            "height": min(height, 900)})

            hero = await page.query_selector("main section")
            if hero:
                hr = await hero.bounding_box()
                await shot_at(f"{OUT}/crops/{name}.hero.png",
                              hr["y"] - 10, min(760, hr["height"] + 10))
            bands = m.get("seam_bands") or []
            if bands:
                await shot_at(f"{OUT}/crops/{name}.seam.png", bands[0]["y"] - 24, 200)
            if m.get("footer"):
                fy = m["footer"]["y"]
                await shot_at(f"{OUT}/crops/{name}.cta.png", fy - 320, 380)
                await shot_at(f"{OUT}/crops/{name}.footer.png", fy - 40, 260)
            await page.evaluate("window.scrollTo(0, 0)")
            print(f"{route}: bands={[(b['h'], b['ground']) for b in bands]}")
            print(f"   header={m.get('header')} h1x={(m.get('h1') or {}).get('x')} "
                  f"pre_x={(m.get('pre_h1') or {}).get('x')} post_x={(m.get('post_h1') or {}).get('x')}")
            await ctx.close()
            return result
        except Exception as e:
            print(f"  !! {route} attempt {attempt} failed: {str(e)[:120]}")
            try:
                if ctx:
                    await ctx.close()
            except Exception:
                pass
    return result


async def main():
    os.makedirs(f"{OUT}/crops", exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for route in ROUTES:
            await probe_route(browser, route)
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
