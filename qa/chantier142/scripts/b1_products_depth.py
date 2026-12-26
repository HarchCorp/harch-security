"""B1 product/solutions page depth — object illustration + hero depth.

Trident /products + 7 /products/* vs Harch /platform + 5 children and
/solutions + 4 children, at 1440x900 (primary desktop audit viewport).
Per route: hero-section depth inventory (section 0) + whole-page depth totals
+ object-illustration census (svg/img/canvas in hero) + page screenshot.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from b1_common import SITES, ev_path, slow_scroll_to_bottom, DEPTH_JS

ROUTES = {
    "trident": ["/products", "/products/web-app-pentesting",
                "/products/black-box-pentest", "/products/white-box-pentest",
                "/products/pentest", "/products/cloud-security",
                "/products/pr-review", "/products/agents"],
    "harch": ["/platform", "/platform/cloud", "/platform/code-review",
              "/platform/white-box", "/platform/black-box", "/platform/agents",
              "/solutions", "/solutions/startups", "/solutions/enterprise",
              "/solutions/security-teams", "/solutions/engineering-teams"],
}

PAGE_JS = r"""
() => {
  const root = document.querySelector('main') || document.body;
  const DORM = 'rgba(0, 0, 0, 0) 0px 0px 0px 0px';
  const vis = (v) => v.split(DORM).join('').replace(/[\s,]/g, '').length > 0;
  const t = {els: 0, shadowVis: 0, gradient: 0, filter: 0, backdrop: 0,
             transform: 0, zIndexPos: 0, zIndexNeg: 0, animation: 0,
             svg: 0, img: 0, canvas: 0, absEls: 0, textShadow: 0, blend: 0};
  const shadows = [], gradients = [];
  for (const n of root.querySelectorAll('*')) {
    t.els++;
    const cs = getComputedStyle(n);
    const tag = n.tagName.toLowerCase();
    if (tag === 'svg') t.svg++;
    if (tag === 'img') t.img++;
    if (tag === 'canvas') t.canvas++;
    if (cs.position === 'absolute') t.absEls++;
    if (cs.boxShadow && cs.boxShadow !== 'none' && vis(cs.boxShadow)) {
      t.shadowVis++;
      shadows.push(cs.boxShadow.split(DORM).join('').replace(/,\s*,\s*/g, ', ').trim().slice(0, 90));
    }
    const bi = cs.backgroundImage;
    if (bi && bi !== 'none' && bi.includes('gradient')) {
      t.gradient++;
      gradients.push(bi.replace(/\s+/g, ' ').slice(0, 90));
    }
    if (cs.filter && cs.filter !== 'none') t.filter++;
    if (cs.backdropFilter && cs.backdropFilter !== 'none') t.backdrop++;
    if (cs.transform && cs.transform !== 'none') t.transform++;
    if (cs.zIndex !== 'auto') {
      const z = parseInt(cs.zIndex, 10);
      if (!isNaN(z)) { if (z > 0) t.zIndexPos++; if (z < 0) t.zIndexNeg++; }
    }
    if (cs.animationName !== 'none') t.animation++;
    if (cs.textShadow !== 'none') t.textShadow++;
    if (cs.mixBlendMode !== 'normal') t.blend++;
  }
  const dedupe = (arr) => {
    const c = {};
    for (const v of arr) c[v] = (c[v] || 0) + 1;
    return Object.entries(c).sort((a, b) => b[1] - a[1]).slice(0, 10)
      .map(([v, n]) => ({v, n}));
  };
  return {docH: document.documentElement.scrollHeight, stats: t,
          shadows: dedupe(shadows), gradients: dedupe(gradients)};
}
"""

if __name__ == "__main__":
    out = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        ctx = browser.new_context(viewport={"width": 1440, "height": 900},
                                  device_scale_factor=1)
        page = ctx.new_page()
        for site, routes in ROUTES.items():
            for route in routes:
                slug = route.strip("/").replace("/", "_") or "home"
                try:
                    page.goto(SITES[site] + route, wait_until="networkidle",
                              timeout=60000)
                    page.wait_for_timeout(2400)
                    slow_scroll_to_bottom(page)
                    page.evaluate("window.scrollTo(0, 0)")
                    page.wait_for_timeout(800)
                    hero = page.evaluate(DEPTH_JS, 0)   # section 0 = hero
                    whole = page.evaluate(PAGE_JS)
                    page.screenshot(path=ev_path(
                        f"b1prod-{site}-{slug}-1440x900-top.png"))
                    keys = ("w", "h", "stats", "shadows", "gradients",
                            "zPlanes", "animNames")
                    rec = {"site": site, "route": route,
                           "hero": {k: hero[k] for k in keys if k in hero},
                           "heroStats": hero.get("stats"),
                           "whole": whole}
                    out[f"{site}{route}"] = rec
                    json.dump(rec, open(ev_path(
                        f"b1prod-{site}-{slug}-1440x900.json"), "w"), indent=1)
                    hs, ws = hero.get("stats", {}), whole["stats"]
                    print(f"{site} {route}: heroH={hero.get('h')} "
                          f"hero[sh={hs.get('boxShadowVisible')} grad={hs.get('gradient')} "
                          f"svg={hs.get('svg')} img={hs.get('img')} canvas={hs.get('canvas')} "
                          f"anim={hs.get('animation')} abs={hs.get('absEls')}] "
                          f"page[sh={ws.get('shadowVis')} grad={ws.get('gradient')} "
                          f"svg={ws.get('svg')} img={ws.get('img')} anim={ws.get('animation')} "
                          f"abs={ws.get('absEls')} z+={ws.get('zIndexPos')}]")
                except Exception as e:
                    print(f"ERR {site} {route}: {e}")
        ctx.close(); browser.close()
    print("b1 products depth done")
