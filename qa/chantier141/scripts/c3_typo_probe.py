#!/usr/bin/env python3
"""C3 typography forensics for long-form routes (Chantier 141).

Measures on /writing/anatomy-of-an-idor, /guides/cloud-attack-paths, /legal/privacy
at desktop:
  - body copy font-size / line-height / measure (content width + avg chars/line)
  - paragraph spacing variance (margin-top between consecutive <p>)
  - code block font/size consistency (pre, code)
  - heading hierarchy: h2/h3/h4 sizes, deltas between consecutive roles
  - VLM spot crops: one heading area + one body area at 2x
Outputs: qa/chantier141/evidence/typo/<slug>.json + crops/
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "qa/chantier141/evidence/typo"
ROUTES = ["/writing/anatomy-of-an-idor", "/guides/cloud-attack-paths", "/legal/privacy"]

JS = r"""
(() => {
  const out = {};
  const art = document.querySelector('main article, main [class*=prose], main') || document.body;
  // body paragraphs
  const ps = Array.from(art.querySelectorAll('p')).filter(p => {
    const cs = getComputedStyle(p);
    return p.textContent.trim().length > 80 && cs.display !== 'none';
  });
  out.paragraphs = ps.slice(0, 40).map(p => {
    const cs = getComputedStyle(p);
    const r = p.getBoundingClientRect();
    return {fs: cs.fontSize, lh: cs.lineHeight, ff: cs.fontFamily.split(',')[0],
            mt: cs.marginTop, w: Math.round(r.width), x: Math.round(r.x),
            n_chars: p.textContent.trim().length};
  });
  const first = ps[0] ? getComputedStyle(ps[0]) : null;
  if (ps[0]) {
    // measure: chars per line for first para
    const range = document.createRange();
    range.selectNodeContents(ps[0]);
    const rects = range.getClientRects();
    out.first_para_lines = rects.length;
    out.first_para_chars = ps[0].textContent.trim().length;
    out.first_para_rect = {w: Math.round(rects[0] ? rects[0].width : 0)};
  }
  // paragraphs margin-top variance
  out.para_mt_values = [...new Set(out.paragraphs.map(p => p.mt))];
  // headings
  const hs = [];
  for (const tag of ['h1','h2','h3','h4']) {
    for (const h of art.querySelectorAll(tag)) {
      const cs = getComputedStyle(h);
      const r = h.getBoundingClientRect();
      hs.push({tag, text: h.textContent.trim().slice(0, 36), fs: cs.fontSize,
               fw: cs.fontWeight, ls: cs.letterSpacing, lh: cs.lineHeight,
               mt: cs.marginTop, x: Math.round(r.x), y: Math.round(r.y + window.scrollY)});
    }
  }
  out.headings = hs;
  // code blocks
  const codes = Array.from(art.querySelectorAll('pre')).slice(0, 12).map(c => {
    const cs = getComputedStyle(c);
    return {fs: cs.fontSize, ff: cs.fontFamily.split(',')[0], bg: cs.backgroundColor,
            pad: cs.padding, radius: cs.borderRadius, x: Math.round(c.getBoundingClientRect().x),
            w: Math.round(c.getBoundingClientRect().width)};
  });
  out.pre_blocks = codes;
  const inlineCode = Array.from(art.querySelectorAll('p code, li code')).slice(0, 8).map(c => {
    const cs = getComputedStyle(c);
    return {fs: cs.fontSize, ff: cs.fontFamily.split(',')[0], bg: cs.backgroundColor};
  });
  out.inline_code = inlineCode;
  return out;
})()
"""


async def main():
    os.makedirs(f"{OUT}/crops", exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for route in ROUTES:
            name = route.strip("/").replace("/", "-")
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900},
                                            device_scale_factor=2)
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
            await page.wait_for_timeout(2500)
            m = await page.evaluate(JS)
            with open(f"{OUT}/{name}.json", "w") as f:
                json.dump({"route": route, "typo": m}, f, indent=1)
            # heading area crop: first h2
            hs = [h for h in m["headings"] if h["tag"] in ("h2",)]
            if hs:
                await page.evaluate(f"window.scrollTo(0, {max(0, hs[0]['y'] - 80)})")
                await page.wait_for_timeout(200)
                await page.screenshot(path=f"{OUT}/crops/{name}.heading.png",
                                     clip={"x": 0, "y": 0, "width": 1440, "height": 420})
            # body area crop: first long paragraph
            paras = m.get("paragraphs") or []
            if paras:
                # find the p's y via a fresh evaluate
                py = await page.evaluate("""() => {
                    const ps = Array.from(document.querySelectorAll('main p')).filter(p => p.textContent.trim().length > 80);
                    return ps.length ? Math.round(ps[0].getBoundingClientRect().top + window.scrollY) : 0;
                }""")
                await page.evaluate(f"window.scrollTo(0, {max(0, py - 60)})")
                await page.wait_for_timeout(200)
                await page.screenshot(path=f"{OUT}/crops/{name}.body.png",
                                      clip={"x": 0, "y": 0, "width": 1440, "height": 420})
            print(f"{route}: paras={len(paras)} headings={len(m['headings'])} pre={len(m['pre_blocks'])}")
            print(f"   body fs={paras[0]['fs'] if paras else '-'} lh={paras[0]['lh'] if paras else '-'} "
                  f"w={paras[0]['w'] if paras else '-'} mt-variants={m['para_mt_values']}")
            await ctx.close()
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
