#!/usr/bin/env python3
"""B3 — sticky/pinned element audit: 60px steps through each sticky element's range.
Records (scrollY, rectTop, parentBottom) per sticky element per step; flags:
  - jitter: while pinned, rectTop oscillates (>1px off modal pinned top)
  - never-pins: element marked sticky never engages
  - stuck-past-parent: element still pinned after parent bottom passed (overflow bug)

Output: evidence/B3/<slug>.sticky.json
"""
import asyncio, json, os
from collections import Counter
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/B3"
VP = (1440, 900)

RICH = ["/", "/how-it-works", "/report", "/guides/ai-penetration-testing"]
REST = ["/solutions", "/solutions/startups", "/solutions/security-teams",
        "/solutions/enterprise", "/solutions/engineering-teams", "/writing", "/contact"]

FIND_JS = r"""
(() => {
  const out = [];
  const all = document.querySelectorAll('body *');
  let n = 0;
  for (const el of all) {
    const cs = getComputedStyle(el);
    if (cs.position === 'sticky') {
      const r = el.getBoundingClientRect();
      if (r.width > 5 && r.height > 5) {
        const pr = el.parentElement ? el.parentElement.getBoundingClientRect() : null;
        out.push({i: n, tag: el.tagName.toLowerCase(),
                  cls: (el.getAttribute('class') || '').slice(0, 70),
                  cssTop: cs.top, h: Math.round(r.height), w: Math.round(r.width),
                  y: Math.round(r.top + window.scrollY),
                  parentBottom: pr ? Math.round(pr.bottom + window.scrollY) : null});
      }
      n++;
    }
  }
  return out;
})()
"""

SAMPLE_JS = r"""
(() => {
  const out = [];
  const all = document.querySelectorAll('body *');
  let n = 0;
  for (const el of all) {
    const cs = getComputedStyle(el);
    if (cs.position === 'sticky') {
      const r = el.getBoundingClientRect();
      if (r.width > 5 && r.height > 5) {
        const pr = el.parentElement ? el.parentElement.getBoundingClientRect() : null;
        out.push({i: n, top: Math.round(r.top), bottom: Math.round(r.bottom),
                  parentBottom: pr ? Math.round(pr.bottom + window.scrollY) : null,
                  h: Math.round(r.height)});
      }
      n++;
    }
  }
  return out;
})()
"""

def analyze(el_meta, series):
    """series: list of (scrollY, sample_dict) for this sticky index."""
    try:
        off = float((el_meta["cssTop"] or "0px").replace("px", "") or 0)
    except ValueError:
        off = 0.0
    pinned = [(sy, s) for sy, s in series if abs(s["top"] - off) <= 2.5]
    jitter = 0
    mode_top = None
    if pinned:
        tops = Counter(round(s["top"]) for _, s in pinned)
        mode_top = tops.most_common(1)[0][0]
        jitter = sum(1 for _, s in pinned if abs(round(s["top"]) - mode_top) > 1)
    # pinned past parent bottom?
    overhang = 0
    for sy, s in pinned:
        if s["parentBottom"] is not None and s["bottom"] > s["parentBottom"] + 2:
            overhang += 1
    never_pins = len(pinned) == 0
    release = None
    if pinned:
        last_pin_sy = pinned[-1][0]
        after = [(sy, s) for sy, s in series if sy > last_pin_sy + 240]
        if after:
            # element should scroll away (top decreasing) once parent ends
            tops_after = [s["top"] for _, s in after[:6]]
            release = {"lastPinScrollY": last_pin_sy, "topsAfter": tops_after,
                       "decreasing": all(tops_after[i] >= tops_after[i+1] for i in range(len(tops_after)-1)) if len(tops_after) > 1 else None}
    return {"el": el_meta, "stickyOffset": off, "pinned_samples": len(pinned),
            "jitter_samples": jitter, "mode_top": mode_top, "never_pins": never_pins,
            "pinned_past_parent": overhang, "release": release}

async def sticky_route(p, route, step):
    slug = (route.strip("/").replace("/", "-") or "home")
    browser = await p.chromium.launch(headless=True)
    try:
        ctx = await browser.new_context(viewport={"width": VP[0], "height": VP[1]})
        page = await ctx.new_page()
        await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        metas = await page.evaluate(FIND_JS)
        doc_h = await page.evaluate("document.documentElement.scrollHeight")
        series = {m["i"]: [] for m in metas}
        y = 0
        while y < doc_h:
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(160)
            samples = await page.evaluate(SAMPLE_JS)
            for s in samples:
                if s["i"] in series:
                    series[s["i"]].append((y, s))
            y += step
        await ctx.close()
    finally:
        await browser.close()
    analysis = [analyze(m, series.get(m["i"], [])) for m in metas]
    out = {"route": route, "step": step, "docH": doc_h, "stickies": analysis}
    with open(f"{EV}/{slug}.sticky.json", "w") as f:
        json.dump(out, f, indent=1)
    return out

async def main():
    os.makedirs(EV, exist_ok=True)
    async with async_playwright() as p:
        for route in RICH:
            for attempt in (1, 2):
                try:
                    r = await sticky_route(p, route, 60)
                    print(f"{route:42} " + " | ".join(
                        f"[{a['el']['tag']}.{a['el']['cls'][:28]}] pinned={a['pinned_samples']} jitter={a['jitter_samples']} never={a['never_pins']} overhang={a['pinned_past_parent']}"
                        for a in r["stickies"]))
                    break
                except Exception as e:
                    print(f"{route:42} attempt{attempt} FAILED {str(e)[:90]}")
                    await asyncio.sleep(8)
        for route in REST:
            for attempt in (1, 2):
                try:
                    r = await sticky_route(p, route, 120)
                    print(f"{route:42} " + " | ".join(
                        f"[{a['el']['tag']}.{a['el']['cls'][:28]}] pinned={a['pinned_samples']} jitter={a['jitter_samples']} never={a['never_pins']} overhang={a['pinned_past_parent']}"
                        for a in r["stickies"]))
                    break
                except Exception as e:
                    print(f"{route:42} attempt{attempt} FAILED {str(e)[:90]}")
                    await asyncio.sleep(8)

if __name__ == "__main__":
    asyncio.run(main())
