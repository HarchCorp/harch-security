#!/usr/bin/env python3
"""C3r2 pixel-level forensic probe at desktop 1440x900 @2x on /, /platform, /solutions.
Bands: header (0-96), hero fold, first seam band, CTA band, footer top.
DOM: nav link baselines, h1 left edges, CTA button geometry, seam band heights.
Also: home 'coupon applied twice' clipped label measurement.
Out: qa/chantier141/evidence/C3r2/pixel/*.png + pixel.json
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
OUT = f"{ROOT}/qa/chantier141/evidence/C3r2/pixel"
os.makedirs(OUT, exist_ok=True)
ROUTES = ["/", "/platform", "/solutions"]

DOM_JS = r"""
(() => {
  const out = {};
  const hd = document.querySelector('header');
  if (hd) { const r = hd.getBoundingClientRect(); out.header = {y: Math.round(r.y), h: Math.round(r.height)}; }
  const nav = document.querySelector('header nav') || document.querySelector('nav');
  if (nav) {
    out.navlinks = Array.from(nav.querySelectorAll('a')).slice(0, 10).map(a => {
      const r = a.getBoundingClientRect();
      return {t: a.textContent.trim().slice(0, 18), top: +r.top.toFixed(1), bottom: +r.bottom.toFixed(1), h: +r.height.toFixed(1)};
    });
  }
  const h1 = document.querySelector('h1');
  if (h1) {
    const r1 = h1.getBoundingClientRect();
    out.h1 = {x: +r1.x.toFixed(1), y: +r1.y.toFixed(1), w: +r1.width.toFixed(1), h: +r1.height.toFixed(1)};
    let prev = h1.previousElementSibling;
    while (prev && prev.getBoundingClientRect().height === 0) prev = prev.previousElementSibling;
    if (prev) { const rp = prev.getBoundingClientRect();
      out.pre_h1 = {tag: prev.tagName.toLowerCase(), text: (prev.textContent||'').trim().slice(0, 30), x: +rp.x.toFixed(1)}; }
  }
  const bands = [];
  for (const el of document.querySelectorAll('div[aria-hidden=true]')) {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    if (r.width > 1000 && (Math.abs(r.height - 160) < 30 || Math.abs(r.height - 64) < 20) && cs.overflow === 'hidden' && el.querySelector('svg')) {
      bands.push({y: Math.round(r.y + window.scrollY), h: +r.height.toFixed(1), ground: cs.backgroundColor});
    }
  }
  out.seam_bands = bands;
  const mains = document.querySelectorAll('main section');
  const last = mains[mains.length - 1];
  if (last) {
    const hd2 = last.querySelector('h1,h2,h3');
    out.cta_section = {heading: hd2 ? hd2.textContent.trim().slice(0, 50) : null};
    out.cta_buttons = Array.from(last.querySelectorAll('a, button')).filter(b => b.getBoundingClientRect().height > 20).slice(0, 4).map(b => {
      const r = b.getBoundingClientRect(); const cs = getComputedStyle(b);
      return {t: b.textContent.trim().slice(0, 24), h: +r.height.toFixed(1), w: +r.width.toFixed(1),
              radius: cs.borderRadius, padT: parseFloat(cs.paddingTop), padB: parseFloat(cs.paddingBottom),
              padL: parseFloat(cs.paddingLeft), padR: parseFloat(cs.paddingRight)};
    });
  }
  const ft = document.querySelector('footer');
  if (ft) { const r = ft.getBoundingClientRect(); out.footer = {y: Math.round(r.y + window.scrollY), h: Math.round(r.height)}; }
  // section tops (seam positions)
  out.section_tops = Array.from(mains).slice(0, 5).map(s => {
    const r = s.getBoundingClientRect();
    return {y: Math.round(r.y + window.scrollY), h: Math.round(r.height), bg: getComputedStyle(s).backgroundColor};
  });
  return out;
})()
"""

COUPON_JS = r"""
(() => {
  const out = [];
  for (const e of document.querySelectorAll('main *')) {
    if (e.childElementCount > 0) continue;
    const t = (e.textContent||'').trim();
    if (!/coupon applied twice/.test(t)) continue;
    const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    out.push({t: t.slice(0, 50), rect: [Math.round(r.x), Math.round(r.y + window.scrollY), Math.round(r.width), Math.round(r.height)],
              scrollW: e.scrollWidth, clientW: e.clientWidth, fs: cs.fontSize,
              cls: (e.className||'').toString().slice(0, 90),
              ariaHidden: e.closest('[aria-hidden=true]') !== null,
              sectionH: e.closest('section') ? (e.closest('section').querySelector('h2,h3')||{}).textContent : null});
  }
  return out;
})()
"""


async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for route in ROUTES:
            name = (route.strip("/").replace("/", "-") or "home")
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
            pg = await ctx.new_page()
            await pg.goto(BASE + route, wait_until="domcontentloaded", timeout=60000)
            await pg.wait_for_timeout(3500)
            m = await pg.evaluate(DOM_JS)
            res[route] = m
            # header band
            await pg.screenshot(path=f"{OUT}/{name}.header.png", clip={"x": 0, "y": 0, "width": 1440, "height": 96})

            async def shot_at(path, y_doc, height, x=0, width=1440):
                await pg.evaluate(f"window.scrollTo(0, {max(0, int(y_doc))})")
                await pg.wait_for_timeout(300)
                await pg.screenshot(path=path, clip={"x": x, "y": 0, "width": width, "height": min(height, 900)})

            hero = await pg.query_selector("main section")
            if hero:
                hr = await hero.bounding_box()
                await shot_at(f"{OUT}/{name}.hero.png", hr["y"] - 10, min(760, hr["height"] + 10))
            tops = m.get("section_tops") or []
            if len(tops) > 1:
                await shot_at(f"{OUT}/{name}.seam.png", tops[1]["y"] - 26, 200)
            if m.get("footer"):
                fy = m["footer"]["y"]
                await shot_at(f"{OUT}/{name}.cta.png", fy - 320, 380)
                await shot_at(f"{OUT}/{name}.footer.png", fy - 40, 260)
            await ctx.close()
            print(route, "header", m.get("header"), "h1", m.get("h1"), "bands", m.get("seam_bands"))

        # home coupon clipped label
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        pg = await ctx.new_page()
        await pg.goto(BASE + "/", wait_until="networkidle", timeout=60000)
        await pg.wait_for_timeout(2500)
        res["/coupon"] = await pg.evaluate(COUPON_JS)
        if res["/coupon"]:
            y = res["/coupon"][0]["rect"][1]
            await pg.evaluate(f"window.scrollTo(0, {max(0, y - 200)})")
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"{OUT}/home.coupon.png", clip={"x": 0, "y": 0, "width": 1440, "height": 400})
        await ctx.close()
        await browser.close()

    with open(f"{ROOT}/qa/chantier141/evidence/C3r2/pixel.json", "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "/" or True}, indent=1)[:2600])

asyncio.run(main())
