#!/usr/bin/env python3
"""B3 — scroll-reveal audit (memory-safe): 300px steps to page bottom.
Per [data-reveal] element classify:
  BEFORE-REACH (revealed while still below viewport — good)
  AT-REACH     (revealed as it enters — good)
  LATE         (revealed only after fully scrolled past — timing defect)
  NEVER        (never got .is-in by page bottom — P1 candidate)
Plus: layout-shift detection (section layoutTop changes across steps),
docH stability, footer/CTA state at page end, strip screenshots.

One browser per route; retries once. Output: evidence/B3/<slug>.scroll.json
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/B3"
VP = (1440, 900)
STEP = 300

ROUTES = ["/", "/solutions", "/solutions/startups", "/solutions/security-teams",
          "/solutions/enterprise", "/solutions/engineering-teams", "/how-it-works",
          "/report", "/writing", "/guides/ai-penetration-testing", "/contact"]

INIT_JS = r"""
(() => Array.from(document.querySelectorAll('[data-reveal]')).map((el, i) => ({
  i, is_in: el.classList.contains('is-in'),
  text: (el.textContent || '').trim().slice(0, 50)})))()
"""

STEP_JS = r"""
(() => {
  // sections layout positions (transform-independent via offsetTop chain)
  const secs = Array.from(document.querySelectorAll('main section, footer section'));
  const secPos = secs.map(s => { let t = 0, e = s; while (e) { t += e.offsetTop; e = e.offsetParent; }
    return {t, h: s.offsetHeight, cls: (s.className||'').toString().slice(0,40)}; });
  // full reveal snapshot (small: ~30 els): is_in + rectTop
  const rev = Array.from(document.querySelectorAll('[data-reveal]')).map((el, i) => ({
    i, in_: el.classList.contains('is-in'),
    rt: Math.round(el.getBoundingClientRect().top)}));
  return {docH: document.documentElement.scrollHeight, secPos, rev};
})()
"""

END_JS = r"""
(() => {
  const els = Array.from(document.querySelectorAll('[data-reveal]'));
  return els.map((el, i) => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    return {i, is_in: el.classList.contains('is-in'),
            opacity: cs.opacity, transform: cs.transform.slice(0, 40),
            text: (el.textContent || '').trim().slice(0, 50),
            rectTop: Math.round(r.top), rectH: Math.round(r.height)};
  });
})()
"""

async def scroll_route(p, route):
    slug = (route.strip("/").replace("/", "-") or "home")
    browser = await p.chromium.launch(headless=True)
    try:
        ctx = await browser.new_context(viewport={"width": VP[0], "height": VP[1]})
        page = await ctx.new_page()
        await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        init = await page.evaluate(INIT_JS)
        doc_h = await page.evaluate("document.documentElement.scrollHeight")
        vh = VP[1]
        step_records, reveal_events, y, n = [], {}, 0, 0
        while y < doc_h:
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(420)
            rec = await page.evaluate(STEP_JS)
            rec["scrollY"] = y
            for e in rec.pop("rev"):
                if e["in_"] and e["i"] not in reveal_events:
                    reveal_events[e["i"]] = {"scrollY": y, "rectTop": e["rt"], "via": "observed-in"}
            step_records.append(rec)
            if n % 9 == 0:
                await page.screenshot(path=f"{EV}/{slug}.st{n:04d}.png")
            y += STEP
            n += 1
        await page.evaluate(f"window.scrollTo(0, {doc_h})")
        await page.wait_for_timeout(1100)
        final_state = await page.evaluate(END_JS)
        await page.screenshot(path=f"{EV}/{slug}.bottom.png")
        footer = await page.evaluate("""(() => {
          const f = document.querySelector('footer');
          if (!f) return null;
          const r = f.getBoundingClientRect();
          return {h: Math.round(r.height), top: Math.round(r.top),
                  text: (f.textContent||'').trim().slice(0, 60)};
        })()""")
        await ctx.close()
    finally:
        await browser.close()

    # reveal step for already-in at load elements
    for e in init:
        if e["is_in"]:
            reveal_events[e["i"]] = {"scrollY": 0, "rectTop": None, "via": "at-load"}
    classifications = []
    for e in final_state:
        ev = reveal_events.get(e["i"])
        if not ev:
            classifications.append({**e, "class": "NEVER"})
        elif ev["rectTop"] is None:
            classifications.append({**e, "class": "AT-LOAD"})
        elif ev["rectTop"] > vh:
            classifications.append({**e, "class": "BEFORE-REACH", **ev})
        elif ev["rectTop"] >= -(e.get("rectH", 0) or 0):
            classifications.append({**e, "class": "AT-REACH", **ev})
        else:
            classifications.append({**e, "class": "LATE", **ev})
    never = [c for c in classifications if c["class"] == "NEVER"]
    shifts = []
    prev = None
    for rec in step_records:
        if prev is not None:
            for a, b in zip(prev["secPos"], rec["secPos"]):
                if abs(a["t"] - b["t"]) > 2:
                    shifts.append({"atScrollY": rec["scrollY"], "cls": b["cls"],
                                   "from": a["t"], "to": b["t"], "delta": b["t"] - a["t"]})
        prev = rec
    docH_set = set(r["docH"] for r in step_records)
    out = {"route": route, "reveals_total": len(final_state),
           "classes": [c["class"] for c in classifications],
           "classification": classifications, "never_reveal": never,
           "layout_shifts": shifts[:60], "docH_distinct": sorted(docH_set),
           "footer": footer, "init": init, "n_steps": n}
    with open(f"{EV}/{slug}.scroll.json", "w") as f:
        json.dump(out, f, indent=1)
    return out

async def main():
    os.makedirs(EV, exist_ok=True)
    from collections import Counter
    async with async_playwright() as p:
        for route in ROUTES:
            ok = False
            for attempt in (1, 2):
                try:
                    r = await scroll_route(p, route)
                    cnt = Counter(r["classes"])
                    print(f"{route:42} reveals={r['reveals_total']:3} {dict(cnt)} "
                          f"shifts={len(r['layout_shifts'])} docHdistinct={r['docH_distinct']}")
                    ok = True
                    break
                except Exception as e:
                    print(f"{route:42} attempt{attempt} FAILED {str(e)[:90]}")
                    await asyncio.sleep(8)
            if not ok:
                print(f"{route:42} GIVING UP")

if __name__ == "__main__":
    asyncio.run(main())
