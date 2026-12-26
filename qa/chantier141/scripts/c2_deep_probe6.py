#!/usr/bin/env python3
"""C2 DOM probe 6 — residual flag verification:
1. code-block horizontal overflow style (aipentest y=5103, cloudpaths y=3587)
2. home 'demo' vs 'IDOR on /api/orgs/:id/members' [1336,588,7x9]
3. platform-cloud 'analytics' vs 'meridian/infra · draft PR' [1269,734,63x12]
4. ssrf 'will users abuse this' vs 'what does the fetching box sit n...' [612,1525,152x19]
5. anatomy 'where: { id, orgId }' [577,7855] context (FAQ closed details?)
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

PROBES = [
 ("/guides/ai-penetration-testing", """
() => {
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    const b = el.getBoundingClientRect();
    const dy = b.y + scrollY;
    if (dy > 5050 && dy < 5350 && b.width > 300 && el.scrollWidth > el.clientWidth + 2) {
      const cs = getComputedStyle(el);
      out.push({tag: el.tagName.toLowerCase(), y: Math.round(dy), w: Math.round(b.width),
        scrollW: el.scrollWidth, clientW: el.clientWidth, overflowX: cs.overflowX,
        cls: (el.className||'').toString().slice(0, 80)});
    }
  }
  return out.slice(0, 6);
}
"""),
 ("/guides/cloud-attack-paths", """
() => {
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    const b = el.getBoundingClientRect();
    const dy = b.y + scrollY;
    if (dy > 3550 && dy < 3750 && b.width > 300 && el.scrollWidth > el.clientWidth + 2) {
      const cs = getComputedStyle(el);
      out.push({tag: el.tagName.toLowerCase(), y: Math.round(dy), w: Math.round(b.width),
        scrollW: el.scrollWidth, clientW: el.clientWidth, overflowX: cs.overflowX,
        cls: (el.className||'').toString().slice(0, 80)});
    }
  }
  return out.slice(0, 6);
}
"""),
 ("/", """
() => {
  const grab = (txt) => Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && (el.textContent||'').trim().startsWith(txt)).map(el => {
    const b = el.getBoundingClientRect();
    let det = el.closest('details, [class*=acc], [class*=panel]');
    return {x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
      fs: getComputedStyle(el).fontSize,
      inClosed: det ? getComputedStyle(det).height : null,
      detCls: det ? (det.className||'').toString().slice(0, 60) : null};
  });
  return {demo: grab('demo'), idor: grab('IDOR on /api/orgs/:id/members')};
}
"""),
 ("/platform/cloud", """
() => {
  const grab = (txt) => Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && (el.textContent||'').trim() === txt).map(el => {
    const b = el.getBoundingClientRect();
    const chain = [];
    let n = el;
    for (let k = 0; k < 4 && n.parentElement; k++) { n = n.parentElement;
      chain.push((n.tagName.toLowerCase() + '.' + (n.className||'').toString().slice(0, 50))); }
    return {x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
      fs: getComputedStyle(el).fontSize, chain};
  });
  return {a: grab('analytics'), b: grab('meridian/infra · draft PR')};
}
"""),
 ("/writing/ssrf-the-door-to-your-cloud", """
() => {
  const grab = (txt) => Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && (el.textContent||'').trim().startsWith(txt)).map(el => {
    const b = el.getBoundingClientRect();
    const chain = [];
    let n = el;
    for (let k = 0; k < 5 && n.parentElement; k++) { n = n.parentElement;
      chain.push((n.tagName.toLowerCase() + '.' + (n.className||'').toString().slice(0, 50))); }
    return {x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
      fs: getComputedStyle(el).fontSize, chain};
  });
  return {a: grab('will users abuse this'), b: grab('what does the fetching box sit')};
}
"""),
 ("/writing/anatomy-of-an-idor", """
() => {
  const grab = (txt) => Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && (el.textContent||'').trim().startsWith(txt)).map(el => {
    const b = el.getBoundingClientRect();
    let det = el.closest('details');
    return {x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
      detH: det ? Math.round(det.getBoundingClientRect().height) : null,
      detOpen: det ? det.open : null};
  });
  return {code: grab('where: { id, orgId }'), ans: grab('You test with two accounts you')};
}
"""),
]

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        out = {}
        for route, js in PROBES:
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2500)
            key = route.replace("/", "_").replace("_", "", 1) or "home"
            out[key] = await page.evaluate(js)
            print(f"=== {route}")
            print(json.dumps(out[key], indent=1)[:2200])
            await ctx.close()
        with open(f"{OUT}/deep_probe6.json", "w") as f:
            json.dump(out, f, indent=1)
        await browser.close()

asyncio.run(main())