#!/usr/bin/env python3
"""B3r — sticky audit (re-verify round-1: sticky clean).

Per route+viewport: enumerate sticky elements; step-scroll the whole page;
sample each sticky's viewport-top. Flags: jitter (pinned top oscillation),
never-pins (element marked sticky never engages while it has room),
overhang (pinned past parent bottom).

Deep-check /report: TOC rail (sticky top-88) + mobile strip (sticky top-68)
— verify engagement + ancestor overflow chain; save viewport shots showing
TOC present/absent mid-report.
"""
import asyncio, json, os
from collections import Counter
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/B3r"
os.makedirs(EV, exist_ok=True)

DESKTOP = ["/", "/solutions", "/solutions/startups", "/solutions/security-teams",
           "/solutions/engineering-teams", "/solutions/enterprise", "/how-it-works",
           "/report", "/writing", "/guides/ai-penetration-testing", "/contact"]
MOBILE = ["/", "/how-it-works", "/guides/ai-penetration-testing", "/report"]

FIND_JS = r"""
(() => {
  const out = [];
  let n = 0;
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (cs.position === 'sticky') {
      const r = el.getBoundingClientRect();
      out.push({i: n, tag: el.tagName.toLowerCase(),
                cls: (el.getAttribute('class') || '').slice(0, 80),
                cssTop: cs.top, h: Math.round(r.height), w: Math.round(r.width),
                y: Math.round(r.top + window.scrollY),
                parentH: el.parentElement ? Math.round(el.parentElement.getBoundingClientRect().height) : null});
      n++;
    }
  }
  return out.filter(e => e.w > 5 && e.h > 5);
})()
"""

SAMPLE_JS = r"""
(() => {
  const out = [];
  let n = 0;
  for (const el of document.querySelectorAll('body *')) {
    if (getComputedStyle(el).position === 'sticky') {
      const r = el.getBoundingClientRect();
      if (r.width > 5 && r.height > 5) {
        out.push({i: n, top: Math.round(r.top * 10) / 10,
                  parentBottom: el.parentElement ? Math.round(el.parentElement.getBoundingClientRect().bottom + window.scrollY) : null});
      }
      n++;
    }
  }
  return out;
})()
"""

def analyze(meta, series):
    try:
        off = float((meta["cssTop"] or "0px").rstrip("px"))
    except ValueError:
        off = 0.0
    pinned = [(sy, s) for sy, s in series if abs(s["top"] - off) <= 2.5]
    jitter = mode_top = 0
    if pinned:
        tops = Counter(round(s["top"]) for _, s in pinned)
        mode_top = tops.most_common(1)[0][0]
        jitter = sum(1 for _, s in pinned if abs(round(s["top"]) - mode_top) > 1)
    never = len(pinned) == 0
    # has room to pin? element shorter than parent by >10px
    room = meta["parentH"] and meta["parentH"] - meta["h"] > 10
    return {"el": {k: meta[k] for k in ("i", "tag", "cls", "cssTop", "h", "w", "y", "parentH")},
            "pinned": len(pinned), "jitter": jitter, "mode_top": mode_top,
            "never_pins": never, "has_room": room}


REPORT_CHAIN_JS = r"""
(() => {
  const toc = document.querySelector('.sticky.top-\\[88px\\]');
  const strip = document.querySelector('.rp-no-print.lg\\:hidden.sticky');
  const chain = (el) => {
    const out = [];
    let p = el;
    while (p && p !== document.body) {
      const cs = getComputedStyle(p);
      out.push({tag: p.tagName, cls: (p.getAttribute('class') || '').slice(0, 60),
                overflow: cs.overflow + '/' + cs.overflowX + '/' + cs.overflowY, pos: cs.position});
      p = p.parentElement;
    }
    return out.slice(0, 8);
  };
  const g = (el) => el ? {top: Math.round(el.getBoundingClientRect().top),
                          h: Math.round(el.getBoundingClientRect().height)} : null;
  return {toc: g(toc), tocChain: toc ? chain(toc) : null,
          strip: g(strip), stripChain: strip ? chain(strip) : null};
})()
"""


async def run(p, route, vp, deep_report=False):
    slug = (route.strip("/").replace("/", "-") or "home")
    for attempt in (1, 2):
        try:
            browser = await p.chromium.launch(headless=True)
            w, h = (1440, 900) if vp == "desktop" else (390, 844)
            ctx = await browser.new_context(viewport={"width": w, "height": h},
                                            is_mobile=(vp != "desktop"), has_touch=(vp != "desktop"))
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(2500)
            metas = await page.evaluate(FIND_JS)
            doc_h = await page.evaluate("document.documentElement.scrollHeight")
            series = {m["i"]: [] for m in metas}
            step = 80 if doc_h < 7000 else 120
            y = 0
            while y < doc_h:
                await page.evaluate(f"window.scrollTo(0, {y})")
                await page.wait_for_timeout(150)
                samples = await page.evaluate(SAMPLE_JS)
                for s in samples:
                    if s["i"] in series:
                        series[s["i"]].append((y, s))
                y += step
            analysis = [analyze(m, series.get(m["i"], [])) for m in metas]
            extra = None
            if deep_report:
                mid = int(doc_h * 0.45)
                # TOC visible near its natural position
                await page.evaluate("window.scrollTo(0, 700)")
                await page.wait_for_timeout(500)
                await page.screenshot(path=f"{EV}/report.{vp}.toc-at-700.png")
                chainA = await page.evaluate(REPORT_CHAIN_JS)
                await page.evaluate(f"window.scrollTo(0, {mid})")
                await page.wait_for_timeout(600)
                await page.screenshot(path=f"{EV}/report.{vp}.toc-gone-mid.png")
                chainB = await page.evaluate(REPORT_CHAIN_JS)
                extra = {"scroll700": chainA, f"scroll{mid}": chainB}
            await ctx.close(); await browser.close()
            return {"route": route, "vp": vp, "docH": doc_h, "stickies": analysis, "report_deep": extra}
        except Exception as e:
            try:
                await ctx.close(); await browser.close()
            except Exception:
                pass
            print(f"  {route} {vp} attempt{attempt} FAILED {str(e)[:90]}", flush=True)
            await asyncio.sleep(6)
    return None


async def main():
    results = []
    async with async_playwright() as p:
        jobs = [("desktop", r) for r in DESKTOP] + [("mobile", r) for r in MOBILE]
        for vp, route in jobs:
            r = await run(p, route, vp, deep_report=(route == "/report"))
            if r:
                for a in r["stickies"]:
                    flag = []
                    if a["never_pins"] and a["has_room"]:
                        flag.append("NEVER-PINS(room)")
                    if a["jitter"]:
                        flag.append(f"JITTER({a['jitter']})")
                    print(f"{route:38} {vp:8} [{a['el']['tag']}.{a['el']['cls'][:34]:36}] "
                          f"pinned={a['pinned']:3} jitter={a['jitter']} never={a['never_pins']} room={a['has_room']} "
                          f"{' '.join(flag)}", flush=True)
                if r["report_deep"]:
                    print(f"  report deep: {json.dumps(r['report_deep'])[:400]}", flush=True)
                results.append(r)
    with open(f"{EV}/sticky.json", "w") as f:
        json.dump(results, f, indent=1)
    print(f"saved {EV}/sticky.json")

if __name__ == "__main__":
    asyncio.run(main())
