#!/usr/bin/env python3
"""B3r — entrance layout-shift audit (re-verify round-1: no layout shift
during entrance).

Per route+viewport: install a buffered PerformanceObserver for 'layout-shift'
right after commit; sample docH + header height + h1/hero geometry +
document.fonts.status over 6s; report CLS, docH deltas, geometry deltas.
A shift after t>=1s (post networkidle settle) or CLS>0.1 is a defect lead.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/B3r"
os.makedirs(EV, exist_ok=True)

DESKTOP = ["/", "/solutions", "/solutions/startups", "/solutions/security-teams",
           "/solutions/engineering-teams", "/solutions/enterprise", "/how-it-works",
           "/report", "/writing", "/guides/ai-penetration-testing", "/contact"]
MOBILE = ["/", "/how-it-works", "/guides/ai-penetration-testing"]

OBS_JS = r"""
window.__ls = [];
try {
  new PerformanceObserver((l) => {
    for (const e of l.getEntries()) {
      window.__ls.push({t: Math.round(e.startTime), val: +e.value.toFixed(5),
                         sources: (e.sources||[]).map(s => ({
                           node: s.node ? (s.node.tagName + '.' + (s.node.className||'').toString().slice(0,30)) : null,
                           prev: s.previousRect ? [s.previousRect.x, s.previousRect.y, s.previousRect.width, s.previousRect.height] : null,
                           cur: s.currentRect ? [s.currentRect.x, s.currentRect.y, s.currentRect.width, s.currentRect.height] : null}))
                         .slice(0,3)});
    }
  }).observe({type: 'layout-shift', buffered: true});
} catch (e) { window.__lsErr = String(e); }
"""
SAMPLE_JS = r"""
(() => {
  const hd = document.querySelector('header.site-header, header');
  const h1 = document.querySelector('h1');
  const s0 = document.querySelector('main section');
  const g = (el) => { if (!el) return null; const r = el.getBoundingClientRect();
    return {t: Math.round(r.top + window.scrollY), h: Math.round(r.height), w: Math.round(r.width)}; };
  return {docH: document.documentElement.scrollHeight,
          header: hd ? g(hd) : null, h1: h1 ? g(h1) : null, s0: s0 ? g(s0) : null,
          fonts: document.fonts ? document.fonts.status : null,
          nLS: (window.__ls || []).length};
})()
"""

async def run(p, route, vp):
    slug = (route.strip("/").replace("/", "-") or "home")
    for attempt in (1, 2):
        try:
            browser = await p.chromium.launch(headless=True)
            w, h = (1440, 900) if vp == "desktop" else (390, 844)
            ctx = await browser.new_context(viewport={"width": w, "height": h},
                                            is_mobile=(vp != "desktop"), has_touch=(vp != "desktop"))
            page = await ctx.new_page()
            await page.add_init_script("window.__t0 = performance.now ? 0 : 0;")  # no-op keep timing stable
            await page.goto(BASE + route, wait_until="commit", timeout=45000)
            await page.evaluate(OBS_JS)
            await page.wait_for_load_state("networkidle", timeout=45000)
            samples = []
            for wait_ms in (300, 700, 1000, 1500, 2500, 4000, 6000):
                await page.wait_for_timeout(wait_ms if wait_ms == 300 else wait_ms - {300:0,700:300,1000:700,1500:1000,2500:1500,4000:2500,6000:4000}[wait_ms])
                s = await page.evaluate(SAMPLE_JS)
                s["at_ms"] = wait_ms
                samples.append(s)
            ls = await page.evaluate("window.__ls")
            cls = sum(e["val"] for e in ls)
            await ctx.close(); await browser.close()
            # analysis
            docHs = [s["docH"] for s in samples]
            docH_delta = max(docHs) - min(docHs)
            h1s = [s["h1"]["h"] for s in samples if s["h1"]]
            h1_delta = (max(h1s) - min(h1s)) if h1s else 0
            h1y_delta = 0
            if all(s["h1"] for s in samples):
                ys = [s["h1"]["t"] for s in samples]
                h1y_delta = max(ys) - min(ys)
            late_ls = [e for e in ls if e["t"] > 1500]
            return {"route": route, "vp": vp, "cls": round(cls, 4), "n_ls": len(ls),
                    "docH_first": docHs[0], "docH_last": docHs[-1], "docH_delta": docH_delta,
                    "h1_h_delta": h1_delta, "h1_y_delta": h1y_delta,
                    "late_ls_n": len(late_ls), "late_ls_val": round(sum(e["val"] for e in late_ls), 4),
                    "ls": ls[:12], "samples": samples}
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
            r = await run(p, route, vp)
            if r:
                flag = "OK" if (r["cls"] < 0.02 and r["docH_delta"] <= 2 and r["h1_y_delta"] <= 4) else "LEAD"
                print(f"{route:38} {vp:8} CLS={r['cls']:<8} ls={r['n_ls']:3} lateLS={r['late_ls_n']:3} "
                      f"docH {r['docH_first']}->{r['docH_last']} (d={r['docH_delta']}) "
                      f"h1_dh={r['h1_h_delta']} h1_dy={r['h1_y_delta']} [{flag}]", flush=True)
                results.append(r)
    with open(f"{EV}/entrance.json", "w") as f:
        json.dump(results, f, indent=1)
    print(f"saved {EV}/entrance.json")

if __name__ == "__main__":
    asyncio.run(main())
