#!/usr/bin/env python3
"""C2 DOM deep-probe — no VLM needed. For specific suspicious regions, dump
element rects, computed styles, and parent ancestry, to judge real vs FP."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

PROBES = {
  # /how-it-works: duplicate "/ 05" counters stacked at same position
  "/how-it-works": """
() => {
  const els = Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && (el.textContent||'').trim() === '/ 05');
  return els.slice(0, 14).map(el => {
    const b = el.getBoundingClientRect();
    const chain = [];
    let n = el;
    for (let k = 0; k < 5 && n.parentElement; k++) { n = n.parentElement;
      chain.push((n.tagName.toLowerCase() + '.' + (n.className||'').toString().slice(0,60))); }
    return {x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
      ariaHidden: el.getAttribute('aria-hidden'), chain};
  });
}
""",
  # /writing/anatomy-of-an-idor + dependency-confusion: right-rail TOC clipping
  "/writing/anatomy-of-an-idor": """
() => {
  const out = [];
  // TOC rail on right: find nav/aside in right area
  for (const nav of document.querySelectorAll('nav, aside, [class*=toc], [class*=Toc]')) {
    const r = nav.getBoundingClientRect();
    if (r.x > 800 && r.width > 100 && r.width < 600) {
      for (const a of nav.querySelectorAll('a, span, div')) {
        const ar = a.getBoundingClientRect();
        if (ar.height > 0 && (a.scrollWidth > a.clientWidth + 2)) {
          const cs = getComputedStyle(a);
          out.push({text: (a.textContent||'').trim().slice(0, 60),
            x: Math.round(ar.x), y: Math.round(ar.y + scrollY), w: Math.round(ar.width),
            scrollW: a.scrollWidth, clientW: a.clientWidth,
            overflowX: cs.overflowX, textOverflow: cs.textOverflow,
            whiteSpace: cs.whiteSpace, cls: (a.className||'').toString().slice(0, 80)});
        }
      }
    }
  }
  return out.slice(0, 12);
}
""",
  "/writing/dependency-confusion": None,  # same as anatomy
  # / homepage steps region: chips vs big text blocks
  "/": """
() => {
  const grab = (txt) => Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && (el.textContent||'').trim().startsWith(txt)).map(el => {
    const b = el.getBoundingClientRect();
    return {x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
      fs: getComputedStyle(el).fontSize, color: getComputedStyle(el).color,
      cls: (el.className||'').toString().slice(0, 70)};
  });
  const chips = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.children.length === 0) {
      const t = (el.textContent||'').trim();
      if (['browser','api client','session pool','replayer','github','gitlab','bitbucket',
           'aws','azure','gcp','kubernetes','tracker','editor','mcp','cli','demo'].includes(t)) {
        const b = el.getBoundingClientRect();
        if (b.y + scrollY > 4700 && b.y + scrollY < 5200) {
          chips.push({t, x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
            fs: getComputedStyle(el).fontSize, cls: (el.className||'').toString().slice(0, 60)});
        }
      }
    }
  }
  return {blocks: grab('The same offensive rules'), blocks2: grab('Cloud findings are joined'),
          blocks3: grab('A finding is never closed'), hint: grab('click a step to pin'),
          blocks4: grab('Runs are triggered by change'), chips};
}
""",
  # /platform/agents: diff line numbers vs code
  "/platform/agents": """
() => {
  const out = {nums: [], lines: []};
  for (const el of document.querySelectorAll('body *')) {
    if (el.children.length === 0) {
      const t = (el.textContent||'').trim();
      const b = el.getBoundingClientRect();
      const dy = b.y + scrollY;
      if (/^-?\\s*(db\\.order|where|\\+|-)/.test(t) && dy > 1450 && dy < 1600 && b.width > 50) {
        out.lines.push({t: t.slice(0, 50), x: Math.round(b.x), y: Math.round(dy), w: Math.round(b.width), h: Math.round(b.height), cls: (el.className||'').toString().slice(0,60)});
      }
      if (/^(41|42)$/.test(t) && dy > 1450 && dy < 1600) {
        const p = el.closest('div,pre,code');
        out.nums.push({t, x: Math.round(b.x), y: Math.round(dy), w: Math.round(b.width), h: Math.round(b.height),
          parentTag: p ? p.tagName + '.' + (p.className||'').toString().slice(0,70) : ''});
      }
    }
  }
  return out;
}
""",
}

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        res = {}
        for route, js in PROBES.items():
            if js is None:
                continue
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2000)
            res[route] = await page.evaluate(js)
            print(f"=== {route}")
            print(json.dumps(res[route], indent=1)[:4000])
            await ctx.close()
        with open(f"{OUT}/deep_probe.json", "w") as f:
            json.dump(res, f, indent=1)
        await browser.close()

asyncio.run(main())