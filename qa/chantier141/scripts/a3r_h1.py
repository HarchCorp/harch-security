#!/usr/bin/env python3
"""A3r probe: h1 line-balance measurement across assigned routes at tablet+laptop.
For each route: computed text-wrap of h1, per-line boxes (via Range rects) and
per-line text content, to detect widows like 'route,' on its own line.
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
VPS = {"tablet": (768, 1024), "laptop": (1280, 800)}
ROUTES = ["/guides", "/guides/ai-penetration-testing", "/guides/choosing-an-ai-pentest-vendor",
          "/guides/cloud-attack-paths", "/guides/continuous-pentesting", "/writing",
          "/writing/anatomy-of-an-idor", "/writing/dependency-confusion",
          "/writing/ssrf-the-door-to-your-cloud", "/writing/the-offensive-turn",
          "/legal/privacy", "/legal/terms", "/legal/responsible-disclosure"]

JS = r"""
(() => {
  const h1 = document.querySelector('h1');
  if (!h1) return {err: 'no h1'};
  const cs = getComputedStyle(h1);
  const out = {textWrap: cs.textWrap, textAlign: cs.textAlign, fs: cs.fontSize,
               rect: (()=>{const r=h1.getBoundingClientRect();return {w:Math.round(r.width),h:Math.round(r.height)};})(),
               lines: []};
  // segment lines by client rects over the whole h1 text
  const range = document.createRange();
  range.selectNodeContents(h1);
  const rects = Array.from(range.getClientRects());
  // group rects by top (line boxes)
  const byTop = [];
  for (const r of rects) {
    if (r.width < 1 || r.height < 1) continue;
    const key = Math.round(r.top / 4);
    let found = false;
    for (const g of byTop) {
      if (Math.abs(g.top - r.top) < 6) { g.rects.push(r); g.top = Math.min(g.top, r.top); found = true; break; }
    }
    if (!found) byTop.push({top: r.top, rects: [r]});
  }
  // for each line group, extract text by walking text nodes whose rect top matches
  const walker = document.createTreeWalker(h1, NodeFilter.SHOW_TEXT);
  const textNodes = [];
  while (walker.nextNode()) textNodes.push(walker.currentNode);
  for (const g of byTop.sort((a,b)=>a.top-b.top)) {
    let lineText = '';
    for (const n of textNodes) {
      const rr = document.createRange();
      rr.selectNodeContents(n);
      const rs = Array.from(rr.getClientRects());
      for (const r of rs) {
        if (Math.abs(r.top - g.top) < 6 && r.width > 0) { lineText += n.textContent; break; }
      }
    }
    const w = Math.max(...g.rects.map(r=>r.width));
    const l = Math.min(...g.rects.map(r=>r.left));
    const rr = Math.max(...g.rects.map(r=>r.right));
    out.lines.push({text: lineText.trim().slice(0, 70), w: Math.round(w), left: Math.round(l), right: Math.round(rr)});
  }
  // widow detection: last line much shorter than previous and only 1-2 words
  if (out.lines.length >= 2) {
    const L = out.lines;
    const last = L[L.length-1].text, prev = L[L.length-2].text;
    out.widowSuspect = (last.split(/\s+/).filter(Boolean).length <= 2 && L[L.length-1].w < L[L.length-2].w * 0.45) || null;
    out.lastLine = last;
  }
  return out;
})()
"""

async def main():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp in ("tablet", "laptop"):
            for route in ROUTES:
                ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
                page = await ctx.new_page()
                await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
                await page.wait_for_timeout(1200)
                data = await page.evaluate(JS)
                results[f"{route}@{vp}"] = data
                await ctx.close()
        await browser.close()
    with open("/home/z/my-project/harch-security/qa/chantier141/evidence/A3r/h1-balance.json", "w") as f:
        json.dump(results, f, indent=1, ensure_ascii=False)
    for k, v in results.items():
        if "err" in v:
            print(f"{k}: {v['err']}")
            continue
        lines = " | ".join(f"[{l['text']}]{l['w']}px" for l in v["lines"])
        print(f"{k}: wrap={v['textWrap']} fs={v['fs']} h={v['rect']['h']}px lines={len(v['lines'])} widow={v.get('widowSuspect')}")
        print(f"    {lines[:200]}")

asyncio.run(main())
