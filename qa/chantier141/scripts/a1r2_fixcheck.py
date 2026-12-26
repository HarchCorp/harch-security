#!/usr/bin/env python3
"""A1r round-2 — verify round-1 fixes on production (commit c4aa9d5) at mobile/narrow.

Fix families to verify:
  F1 hero windows (X001-X004/X014): fixed-height crop removed on /platform/{white-box,
     black-box, code-review, agents} — window must show the FULL mock (no clipped children).
  F2 CTA h2 (X022): / FinalCta h2 clamp floor lowered 2.2rem -> 1.9rem; must no
     longer sit edge-to-edge at 390px (left/right inset > 0, fs <= 31px).
  F3 accordion numbers (X023): RunsSection rows got pl-1 and body pl-[50px].
Outputs JSON -> qa/chantier141/evidence/A1r/fixcheck.json
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/A1r/fixcheck.json"

PLATFORM_ROUTES = ["/platform/white-box", "/platform/black-box",
                   "/platform/code-review", "/platform/agents"]

# F1 — hero window clip audit: find overflow-hidden windows in the hero
# (first main section), measure inner content vs window box, count children
# escaping the box by >4px (threshold above measurement noise).
WIN_JS = r"""
(() => {
  const hero = document.querySelector('main section');
  const wins = Array.from((hero||document).querySelectorAll('div')).filter(e => {
    const cs = getComputedStyle(e);
    return (cs.overflow === 'hidden' || cs.overflowY === 'hidden') &&
           e.getBoundingClientRect().height > 200 &&
           e.querySelector('svg, .code-block, pre, table, .night, canvas') !== null;
  });
  const out = [];
  for (const w of wins) {
    const wr = w.getBoundingClientRect();
    let worst = 0, worstTxt = null, n = 0;
    for (const child of w.querySelectorAll('*')) {
      const r = child.getBoundingClientRect();
      if (r.height < 3 || r.width < 3) continue;
      const esc = r.bottom - wr.bottom;
      if (esc > 4) { n++; if (esc > worst) { worst = esc; worstTxt = (child.textContent||'').trim().slice(0,40); } }
    }
    // inner natural height: last child bottom vs window bottom
    let innerBottom = 0;
    for (const child of w.children) { const r = child.getBoundingClientRect(); innerBottom = Math.max(innerBottom, r.bottom); }
    out.push({winH: Math.round(wr.height), winCls: (w.className||'').toString().slice(0,60),
              clippedChildren: n, worstClip: Math.round(worst), worstClipText: worstTxt,
              innerOverhang: Math.round(innerBottom - wr.bottom)});
  }
  return out;
})()
"""

# F2/F3 — home CTA h2 + accordion rows
CTA_JS = r"""
(() => {
  const out = {};
  const h2s = Array.from(document.querySelectorAll('main h2'));
  const cta = h2s.find(h => /Could an agent break into your app/.test(h.textContent||''));
  if (cta) {
    const cs = getComputedStyle(cta);
    const r = cta.getBoundingClientRect();
    const sec = cta.closest('section').getBoundingClientRect();
    out.cta = {fs: cs.fontSize, lineHeight: cs.lineHeight,
               leftInset: Math.round(r.left - sec.left), rightInset: Math.round(sec.right - r.right),
               vw: window.innerWidth,
               rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
               edges: [Math.round(r.left), Math.round(window.innerWidth - r.right)]};
  }
  // accordion rows — button with aria-expanded inside the runs section
  const rows = [];
  for (const b of document.querySelectorAll('main button[aria-expanded]')) {
    const t = (b.textContent||'').trim();
    if (!/^0\d/.test(t)) continue;
    const num = b.querySelector('span, div, p');
    const r = b.getBoundingClientRect();
    const sec = b.closest('section').getBoundingClientRect();
    const padL = getComputedStyle(b).paddingLeft;
    const numRect = num ? num.getBoundingClientRect() : null;
    rows.push({num: (num?num.textContent:'').trim().slice(0,2),
               btnPadL: padL,
               btnLeft: Math.round(r.left), sectionLeft: Math.round(sec.left),
               numLeft: numRect ? Math.round(numRect.left) : null,
               numW: numRect ? Math.round(numRect.width) : null});
  }
  out.accordionRows = rows;
  // expanded body indent vs number block
  const panels = document.querySelectorAll('.acc-panel');
  out.accPanels = Array.from(panels).map(p => {
    const body = p.querySelector('p');
    if (!body) return null;
    const br = body.getBoundingClientRect();
    return {bodyPadL: getComputedStyle(body).paddingLeft, bodyLeft: Math.round(br.left)};
  }).filter(Boolean);
  return out;
})()
"""


async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for vp, w, h in [("mobile", 390, 844), ("narrow", 320, 568)]:
            ctx = await browser.new_context(viewport={"width": w, "height": h},
                                            is_mobile=True, has_touch=True,
                                            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
            page = await ctx.new_page()

            # F1 — platform hero windows
            wins = {}
            for route in PLATFORM_ROUTES:
                await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
                await page.wait_for_timeout(2500)
                wins[route] = await page.evaluate(WIN_JS)
            res[f"{vp}_hero_windows"] = wins

            # F2 + F3 — home CTA + accordion
            await page.goto(BASE + "/", wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2500)
            # open accordion rows first so panels exist for measurement
            for b in await page.query_selector_all("main button[aria-expanded]"):
                try:
                    await b.click(); await page.wait_for_timeout(150)
                except Exception:
                    pass
            res[f"{vp}_home"] = await page.evaluate(CTA_JS)
            await ctx.close()
        await browser.close()

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    # console summary
    for key in ("mobile_hero_windows", "narrow_hero_windows"):
        print(f"== {key}")
        for route, wins in res[key].items():
            for win in wins:
                flag = "CLIP!" if (win["clippedChildren"] or win["innerOverhang"] > 4) else "ok"
                print(f"  {route}: winH={win['winH']} clipped={win['clippedChildren']} worst={win['worstClip']} "
                      f"overhang={win['innerOverhang']} [{flag}] {win['worstClipText'] or ''}")
    for key in ("mobile_home", "narrow_home"):
        h = res[key]
        print(f"== {key}")
        print("  cta:", json.dumps(h.get("cta")))
        print("  rows:", json.dumps(h.get("accordionRows"))[:400])
        print("  panels:", json.dumps(h.get("accPanels"))[:300])
    print(f"-> {OUT}")


asyncio.run(main())
