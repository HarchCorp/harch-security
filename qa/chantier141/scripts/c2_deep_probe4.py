#!/usr/bin/env python3
"""C2 DOM probe 4 — accordion panel open/closed state analysis.
Home steps accordion: is the chips' panel clipped (grid 0fr) while the desc
panel is open (1fr)? Same check on /platform/agents FAQ."""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

HOME_JS = """
() => {
  const out = [];
  for (const panel of document.querySelectorAll('div.acc-panel')) {
    const b = panel.getBoundingClientRect();
    const cs = getComputedStyle(panel);
    const inner = panel.firstElementChild;
    const innerB = inner ? inner.getBoundingClientRect() : null;
    const marker = panel.textContent.trim().slice(0, 30);
    out.push({marker,
      panelY: Math.round(b.y + scrollY), panelH: Math.round(b.height),
      innerH: innerB ? Math.round(innerB.height) : null,
      display: cs.display, gridTemplateRows: cs.gridTemplateRows,
      overflow: cs.overflow, maxHeight: cs.maxHeight, height: cs.height,
      clipped: innerB ? (Math.round(innerB.height) > Math.round(b.height) + 2) : null});
  }
  return out.slice(0, 12);
}
"""

AGENTS_JS = """
() => {
  // FAQ section on /platform/agents: find the two flagged answers
  const grab = (txt) => Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && (el.textContent||'').trim().startsWith(txt)).map(el => {
    const b = el.getBoundingClientRect();
    let panel = el.closest('[class*=acc], details, [class*=faq], [class*=panel]');
    const pb = panel ? panel.getBoundingClientRect() : null;
    const pcs = panel ? getComputedStyle(panel) : null;
    return {y: Math.round(b.y + scrollY), h: Math.round(b.height), w: Math.round(b.width),
      panelY: pb ? Math.round(pb.y + scrollY) : null, panelH: pb ? Math.round(pb.height) : null,
      panelDisp: pcs ? pcs.display : null, panelGrid: pcs ? pcs.gridTemplateRows : null,
      panelCls: panel ? (panel.className||'').toString().slice(0, 70) : null};
  });
  return {a: grab('Yes — planned. Findings are'), b: grab('Because a delivered finding is')};
}
"""

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        out = {}
        for route, js, key in [("/", HOME_JS, "home-acc"), ("/platform/agents", AGENTS_JS, "agents-faq")]:
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2500)
            out[key] = await page.evaluate(js)
            print(f"=== {key}")
            print(json.dumps(out[key], indent=1)[:2600])
            await ctx.close()
        with open(f"{OUT}/deep_probe4.json", "w") as f:
            json.dump(out, f, indent=1)
        await browser.close()

asyncio.run(main())