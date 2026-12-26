#!/usr/bin/env python3
"""A1r round-2 — re-verify flagged geometry issues after full settle, with attribution.

Takes the geometry JSON produced by h141.py geometry, revisits each issue's
y-band after a 2.2s settle (reveal animations done), re-measures, and reports
which issues SURVIVE (real candidates) vs vanish (reveal ghosts).
For clipped-text it adds overflow-x / text-overflow / scrollability attribution.
Usage: python3 a1r2_verify.py <route> <vp>
"""
import asyncio, json, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
GEOM = "/home/z/my-project/harch-security/qa/chantier141/evidence/geometry"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/A1r/verify"


def slug(route, vp):
    return (route.strip("/").replace("/", "-") or "home") + f".{vp}"


REMEASURE_JS = r"""
(() => {
  // Re-check specific candidate issues, with full attribution.
  const vw = window.innerWidth, vh = window.innerHeight;
  const out = [];
  const isVisible = (el) => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) return false;
    const r = el.getBoundingClientRect();
    return r.width > 2 && r.height > 2 && (r.bottom > 0 && r.top < vh);
  };
  // Element is hidden by an overflow-clipping ancestor (closed drawer /
  // collapsed panel) or inside a CLOSED <details>: measured rects lie,
  // treat as invisible artifact.
  const inClosedDetails = (el) => {
    if (el.closest('summary')) return false;  // summary rows stay visible when closed
    let a = el.parentElement;
    for (let k = 0; k < 8 && a; k++) {
      if (a.tagName === 'DETAILS' && !a.open) return true;
      a = a.parentElement;
    }
    return false;
  };
  const visuallyClipped = (el) => {
    const r = el.getBoundingClientRect();
    let a = el.parentElement;
    for (let k = 0; k < 8 && a; k++) {
      const cs = getComputedStyle(a);
      const ox = cs.overflowX, oy = cs.overflowY;
      if (ox !== 'visible' || oy !== 'visible') {
        const ar = a.getBoundingClientRect();
        if (r.bottom > ar.bottom + 4 || r.top < ar.top - 4 || r.right > ar.right + 4 || r.left < ar.left - 4) {
          return true;
        }
      }
      a = a.parentElement;
    }
    return false;
  };
  const rect = (el) => { const r = el.getBoundingClientRect();
    return {t: r.top + window.scrollY, b: r.bottom + window.scrollY, l: r.left, r: r.right, w: r.width, h: r.height}; };

  // --- clipped-text candidates: all text leaves with scrollW > clientW
  const texts = [];
  for (const el of document.querySelectorAll('body *')) {
    if (!isVisible(el) || el.children.length > 0 || visuallyClipped(el) || inClosedDetails(el)) continue;
    if ((el.textContent || '').trim().length < 2) continue;
    const r = el.getBoundingClientRect();
    if (r.bottom < 0 || r.top > vh) continue;
    if (el.scrollWidth > el.clientWidth + 3) texts.push(el);
  }
  for (const el of texts) {
    const cs = getComputedStyle(el);
    out.push({kind: 'clip-x', text: el.textContent.trim().slice(0, 44),
      scrollW: el.scrollWidth, clientW: el.clientWidth,
      overflowX: cs.overflowX, textOverflow: cs.textOverflow,
      scrollable: cs.overflowX === 'auto' || cs.overflowX === 'scroll',
      designed: cs.textOverflow === 'ellipsis',
      rect: [Math.round(rect(el).l), Math.round(rect(el).t), Math.round(el.getBoundingClientRect().width), Math.round(el.getBoundingClientRect().height)]});
  }

  // --- text-overlap-text candidates (non-nested, unrelated blocks)
  const leaves = [];
  for (const el of document.querySelectorAll('body *')) {
    if (!isVisible(el) || el.children.length > 0 || visuallyClipped(el) || inClosedDetails(el)) continue;
    if ((el.textContent || '').trim().length < 2) continue;
    const r = el.getBoundingClientRect();
    if (r.bottom < 0 || r.top > vh) continue;
    if (r.right <= 0 || r.left >= vw) continue;  // off-canvas horizontally
    leaves.push(el);
  }
  for (let i = 0; i < leaves.length; i++) {
    for (let j = i + 1; j < leaves.length; j++) {
      const a = leaves[i], b = leaves[j];
      if (a.contains(b) || b.contains(a)) continue;
      const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
      const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
      const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (ox > 6 && oy > 6) {
        const pa = a.closest('section'), pb = b.closest('section');
        const sameSec = pa && pb && pa === pb;
        out.push({kind: 'text-overlap', sameSection: !!sameSec,
          a: a.textContent.trim().slice(0, 34), b: b.textContent.trim().slice(0, 34),
          aCls: (a.className||'').toString().slice(0, 40),
          bCls: (b.className||'').toString().slice(0, 40),
          rect: [Math.round(Math.max(ra.left, rb.left)), Math.round(Math.max(ra.top, rb.top) + window.scrollY), Math.round(ox), Math.round(oy)]});
      }
    }
  }
  // dedupe
  const seen = new Set(); const res = [];
  for (const o of out) { const k = JSON.stringify(o); if (!seen.has(k)) { seen.add(k); res.push(o); } }
  return res.slice(0, 120);
})()
"""


async def main():
    route, vp = sys.argv[1], sys.argv[2]
    name = slug(route, vp)
    with open(f"{GEOM}/{name}.json") as f:
        geom = json.load(f)
    # y-bands from original issues (rect[1] is top+scrollY)
    ys = sorted({i["rect"][1] for i in geom["issues"] if i.get("rect")})
    bands = []
    for y in ys:
        if not bands or y - bands[-1] > 400:
            bands.append(y)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390 if vp == "mobile" else 320,
                                                  "height": 844 if vp == "mobile" else 568},
                                         is_mobile=True, has_touch=True,
                                         user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        page = await ctx.new_page()
        await page.goto(BASE + route, wait_until="networkidle", timeout=60000)
        await page.wait_for_timeout(2000)
        surviving = []
        import os
        os.makedirs(OUT, exist_ok=True)
        shot_i = 0
        for y in bands:
            await page.evaluate(f"window.scrollTo(0, {max(0, y - 150)})")
            await page.wait_for_timeout(2300)  # let reveals settle fully
            res = await page.evaluate(REMEASURE_JS)
            for o in res:
                o["bandY"] = y
                surviving.append(o)
            if res:
                await page.screenshot(path=f"{OUT}/{name}.y{y}.png")
                shot_i += 1
        await ctx.close(); await browser.close()
    # dedupe surviving by kind+text
    ded = {}
    for o in surviving:
        k = (o["kind"], o.get("text") or o.get("a"), o.get("b"))
        if k not in ded:
            ded[k] = o
    out = list(ded.values())
    with open(f"{OUT}/{name}.surviving.json", "w") as f:
        json.dump({"route": route, "vp": vp, "bands": len(bands), "surviving": out}, f, indent=1)
    clips = [o for o in out if o["kind"] == "clip-x" and not o["scrollable"] and not o["designed"]]
    scrolls = [o for o in out if o["kind"] == "clip-x" and o["scrollable"]]
    ellips = [o for o in out if o["kind"] == "clip-x" and o["designed"]]
    ovl = [o for o in out if o["kind"] == "text-overlap"]
    print(f"route={route} vp={vp} bands={len(bands)}")
    print(f"  clip-x hard-cut: {len(clips)} | scrollable-code: {len(scrolls)} | ellipsis: {len(ellips)} | text-overlap: {len(ovl)}")
    for o in clips:
        print("  CUT ", o["text"], o["scrollW"], ">", o["clientW"], o["rect"])
    for o in ovl[:20]:
        print("  OVL ", o["a"], "||", o["b"], o["rect"], "sameSec:", o["sameSection"])
    print(f"-> {OUT}/{name}.surviving.json")


asyncio.run(main())
