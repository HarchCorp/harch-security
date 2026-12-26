"""Chantier 142 — Round-1 deep geometry verification (local build).

Sections probed with DOM geometry (overlap detection + measure checks):
  hero floaters vs console (no unintended overlaps), standards band grid,
  runs accordion, interior routes console-error-free, glimpse strips on
  platform/solutions heroes.
"""
import json, os, sys

from playwright.sync_api import sync_playwright

OUT = "qa/chantier142/evidence/director/r1-deep"
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:3123"

ROUTES = ["/", "/solutions", "/solutions/startups", "/platform",
           "/platform/black-box", "/platform/agents", "/how-it-works",
           "/writing", "/writing/anatomy-of-an-idor", "/guides",
           "/guides/ai-penetration-testing", "/about", "/contact", "/status",
           "/report", "/security"]

FLOATER_JS = r"""
() => {
  // all absolutely-positioned floaters in the hero
  const hero = document.querySelector('section');
  const out = [];
  hero.querySelectorAll('*').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.position === 'absolute' && el.getAttribute('aria-hidden') === 'true') {
      const r = el.getBoundingClientRect();
      if (r.width > 40 && r.height > 30) {
        out.push({cls: el.className.toString().slice(0, 60),
                  x: +r.x.toFixed(0), y: +r.y.toFixed(0),
                  w: +r.width.toFixed(0), h: +r.height.toFixed(0)});
      }
    }
  });
  return out;
}
"""

OVERLAP_JS = r"""
() => {
  // detect text elements overlapping OTHER text elements inside hero
  const hero = document.querySelector('section');
  const texts = [...hero.querySelectorAll('p, span, h1, h2')].filter(e => {
    const r = e.getBoundingClientRect();
    return r.width > 50 && r.height > 10 && e.children.length === 0;
  });
  const bad = [];
  for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
    const a = texts[i].getBoundingClientRect(), b = texts[j].getBoundingClientRect();
    const ox = Math.max(0, Math.min(a.right, b.right) - Math.max(a.x, b.x));
    const oy = Math.max(0, Math.min(a.bottom, b.bottom) - Math.max(a.y, b.y));
    if (ox > 30 && oy > 8 && !texts[i].contains(texts[j]) && !texts[j].contains(texts[i])) {
      bad.push([texts[i].textContent.slice(0, 30), texts[j].textContent.slice(0, 30)]);
    }
  }
  return bad.slice(0, 6);
}
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    res = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        # 1. hero floaters desktop
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        page.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(2500)
        res["floaters"] = page.evaluate(FLOATER_JS)
        res["heroTextOverlaps"] = page.evaluate(OVERLAP_JS)
        # standards band asymmetric grid
        res["standardsBand"] = page.evaluate(
            r"""() => {
              const svgs = [...document.querySelectorAll('svg')];
              const trust = svgs.find(s => (s.getAttribute('aria-label')||'').includes('trust scope'));
              if (!trust) return null;
              const r = trust.getBoundingClientRect();
              const col = trust.closest('div');
              return {w: +r.width.toFixed(0), h: +r.height.toFixed(0),
                      colW: +col.getBoundingClientRect().width.toFixed(0)};
            }"""
        )
        ctx.close()

        # 2. mobile: runs accordion compact + hero glimpse
        ctx = browser.new_context(viewport={"width": 390, "height": 844})
        page = ctx.new_page()
        page.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(2500)
        y = 0
        while y < page.evaluate("document.documentElement.scrollHeight"):
            y += 500
            page.evaluate(f"window.scrollTo(0, {y})")
            page.wait_for_timeout(150)
        res["mobileRuns"] = page.evaluate(
            r"""() => {
              const secs = [...document.querySelectorAll('section')];
              const runs = secs.find(s => s.textContent.includes('Harch runs at every step'));
              const r = runs.getBoundingClientRect();
              return {h: +r.height.toFixed(0),
                      words: runs.textContent.split(/\\s+/).length,
                      // incident strips inside accordion bodies (mobile only render)
                      incidents: [...runs.querySelectorAll('.night')].length};
            }"""
        )
        ctx.close()

        # 3. interior routes: status + console errors
        res["routes"] = {}
        for route in ROUTES:
            ctx = browser.new_context(viewport={"width": 1440, "height": 900})
            page = ctx.new_page()
            errs = []
            page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append(str(e)))
            try:
                page.goto(BASE + route, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(1800)
                h = page.evaluate("document.documentElement.scrollHeight")
                res["routes"][route] = {"docH": h, "errs": errs[:3]}
            except Exception as exc:  # noqa: BLE001
                res["routes"][route] = {"err": str(exc)[:80]}
            ctx.close()
        browser.close()
    with open(f"{OUT}/deep.json", "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "routes"}, indent=1))
    bad = {r: d for r, d in res["routes"].items() if d.get("errs") or d.get("err")}
    print("ROUTES WITH ERRORS:", json.dumps(bad, indent=1)[:400] if bad else "none")


if __name__ == "__main__":
    sys.exit(main())
