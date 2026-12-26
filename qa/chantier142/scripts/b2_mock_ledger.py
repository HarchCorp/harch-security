"""B2 — mock-proportion LEDGER at mobile (chantier 142).

For every audited route's hero (both sites, 390x844 + 320x568 subset):
find the mock units (console windows, terminal/PR/estate mocks, canvases,
scaled illustrations), and measure each one's NATURAL size (offsetHeight,
pre-transform) vs RENDERED rect (post-transform, post-crop) vs the VIEWPORT
height. This is the mock-scale discipline ledger: the reference's scaled
glimpse strips vs Harch's full reflowed mocks. Also inventories the hero's
canvases (rendered size + backing size) and the scaled-glimpse grammar
(transform scale, origin, crop container). Evidence:
  b2-mock-{site}-{slug}-{vp}.json + b2-mock-hero-{site}-{slug}-{vp}.png
  consolidated: b2-mock-scale-ledger.json
"""
import json, sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b2_common import (VIEWPORTS, ev_path, slow_scroll_to_bottom,
                       slug, open_route)

HARCH_ROUTES = ["/", "/solutions", "/solutions/engineering-teams",
                "/solutions/enterprise", "/solutions/security-teams",
                "/solutions/startups", "/platform", "/platform/agents",
                "/platform/black-box", "/platform/cloud",
                "/platform/code-review", "/platform/white-box"]
TRIDENT_ROUTES = ["/", "/products/black-box-pentest",
                  "/products/white-box-pentest", "/products/cloud-security",
                  "/how-it-works", "/solutions/enterprise",
                  "/solutions/startups"]

MOCK_JS = r"""
() => {
  const SKIP = ['SCRIPT','STYLE','NOSCRIPT','LINK','META'];
  const root = document.querySelector('main') || document.body;
  let kids = [...root.children].filter(el => !SKIP.includes(el.tagName));
  if (kids.length === 1) {
    const only = kids[0];
    if (only.getBoundingClientRect().height > 0.8 * document.documentElement.scrollHeight) {
      kids = [...only.children].filter(el => !SKIP.includes(el.tagName));
    }
  }
  // hero = the first section taller than 250px (skips thin nav strips)
  const hero = kids.find(k => k.getBoundingClientRect().height > 250) || kids[0];
  const hr = hero.getBoundingClientRect();
  const KEY = new RegExp('mock|console|terminal|window|chat|editor|report|wizard|graph|map|ledger|review|pr-|deal|scan|attack|estate|engagement|situation|hero-|canvas|frame|card-|preview|screenshot|demo', 'i');

  const parseMatrix = (tr) => {
    if (!tr || tr === 'none' || tr.indexOf('matrix') < 0) return null;
    const m = tr.match(/matrix\(([^)]+)\)/);
    if (!m) return null;
    const v = m[1].split(',').map(Number);
    return {sx: v[0], sy: v[3], tx: v[4], ty: v[5]};
  };

  // candidates: big elements that read as artifacts
  const cands = [];
  for (const d of hero.querySelectorAll('*')) {
    const oh = d.offsetHeight, ow = d.offsetWidth;
    if (oh < 140 || ow < 120) continue;
    const s = getComputedStyle(d);
    const mt = parseMatrix(s.transform);
    const isMedia = ['CANVAS','SVG','IMG','FIGURE','VIDEO'].includes(d.tagName);
    const cls = typeof d.className === 'string' ? d.className : '';
    const keyed = KEY.test(cls);
    const shadowed = s.boxShadow !== 'none';
    const chromed = parseFloat(s.borderRadius) > 2 && s.overflow === 'hidden';
    const scaled = mt && (Math.abs(mt.sx) < 0.95 || Math.abs(mt.sy) < 0.95);
    if (!(isMedia || keyed || shadowed || chromed || scaled)) continue;
    cands.push({el: d, oh, ow, s, mt, isMedia, keyed, shadowed, scaled});
  }
  // outermost mock units: drop candidates contained in another candidate
  const outer = cands.filter(c =>
    !cands.some(o => o !== c && o.el.contains(c.el)));
  const units = outer.slice(0, 8).map(c => {
    const r = c.el.getBoundingClientRect();
    // nearest overflow-hidden ancestor that crops it (the glimpse strip)
    let crop = null, p = c.el.parentElement;
    for (let i = 0; i < 4 && p && p !== hero; i++, p = p.parentElement) {
      const ps = getComputedStyle(p);
      if ((ps.overflow === 'hidden' || ps.overflowY === 'hidden') &&
          p.getBoundingClientRect().height < c.oh - 4) {
        crop = {h: Math.round(p.getBoundingClientRect().height),
                w: Math.round(p.getBoundingClientRect().width)};
        break;
      }
    }
    return {
      tag: c.el.tagName.toLowerCase(),
      cls: (typeof c.el.className === 'string' ? c.el.className : '')
              .replace(/\s+/g,' ').trim().slice(0,64) || null,
      keyed: c.keyed, isMedia: c.isMedia,
      naturalW: c.ow, naturalH: c.oh,
      renderW: Math.round(r.width), renderH: Math.round(r.height),
      scale: c.mt ? Math.round(c.mt.sx * 100) / 100 : null,
      transform: c.s.transform.slice(0, 60),
      transformOrigin: c.s.transformOrigin,
      shadow: c.shadowed ? c.s.boxShadow.slice(0, 80) : null,
      radius: c.s.borderRadius, bg: c.s.backgroundColor,
      crop: crop,
      vhRatio: Math.round(r.height / innerHeight * 100) / 100,
      containsCanvas: c.el.querySelector('canvas') ? true : false,
    };
  });
  // canvases in hero: rendered size vs backing size (still alive at 390?)
  const canvases = [...hero.querySelectorAll('canvas')].slice(0, 4).map(c => {
    const r = c.getBoundingClientRect();
    return {renderW: Math.round(r.width), renderH: Math.round(r.height),
            backingW: c.width, backingH: c.height,
            display: getComputedStyle(c).display};
  });
  // the scaled glimpses: any element with scale < 0.95 (the reference grammar)
  const glimpses = [];
  for (const d of hero.querySelectorAll('*')) {
    const s = getComputedStyle(d);
    const mt = parseMatrix(s.transform);
    if (mt && (Math.abs(mt.sx) < 0.95 || Math.abs(mt.sy) < 0.95) &&
        d.offsetHeight > 200) {
      const r = d.getBoundingClientRect();
      if (r.width < 40 || r.height < 40) continue;
      glimpses.push({tag: d.tagName.toLowerCase(),
        cls: (typeof d.className === 'string' ? d.className : '')
                .replace(/\s+/g,' ').trim().slice(0,64) || null,
        scale: Math.round(mt.sx * 100) / 100, origin: s.transformOrigin,
        naturalW: d.offsetWidth, naturalH: d.offsetHeight,
        renderW: Math.round(r.width), renderH: Math.round(r.height)});
    }
    if (glimpses.length >= 5) break;
  }
  // hero depth mini-census
  let shadows = 0, grads = 0, zIndexed = 0;
  for (const d of hero.querySelectorAll('*')) {
    const s = getComputedStyle(d);
    if (s.boxShadow !== 'none') shadows++;
    if ((s.backgroundImage || '').indexOf('gradient') >= 0) grads++;
    if (s.zIndex !== 'auto' && parseInt(s.zIndex, 10) > 0) zIndexed++;
  }
  return {heroH: Math.round(hr.height), heroW: Math.round(hr.width),
          vh: innerHeight, units, canvases, glimpses,
          census: {shadows, grads, zIndexed}};
}
"""


def run(site, routes, vps):
    from playwright.sync_api import sync_playwright
    from b2_common import new_context
    ledger = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for vp in vps:
            ctx = new_context(browser, vp)
            page = ctx.new_page()
            for route in routes:
                base = f"b2-mock-{site}-{slug(route)}-{vp[0]}"
                try:
                    open_route(page, site, route)
                    # reveal hero internals (counts as fully-revealed state)
                    page.evaluate("window.scrollTo(0, 0)")
                    page.wait_for_timeout(800)
                    data = page.evaluate(MOCK_JS)
                    data.update({"site": site, "route": route, "vp": vp[0]})
                    # hero strip shot (the fold as the phone shows it)
                    try:
                        page.screenshot(path=ev_path(f"{base}-fold.png"))
                    except Exception:
                        pass
                    json.dump(data, open(ev_path(f"{base}.json"), "w"),
                              indent=1)
                    top = data["units"][0] if data["units"] else {}
                    print(f"OK {site} {route} @{vp[0]} hero={data['heroH']} "
                          f"mock(nat/render/vh)="
                          f"{top.get('naturalH')}/{top.get('renderH')}/"
                          f"{top.get('vhRatio')} glimpses={len(data['glimpses'])}")
                    ledger.append(data)
                except Exception as e:
                    print(f"ERR {site} {route} @{vp[0]}: {e}")
            ctx.close()
        browser.close()
    # consolidated ledger (merge with the other site's if present)
    out = []
    for d in ledger:
        u = d["units"][0] if d["units"] else None
        out.append({
            "site": d["site"], "route": d["route"], "vp": d["vp"],
            "heroH": d["heroH"], "mockUnits": len(d["units"]),
            "topMock": ({"naturalH": u["naturalH"], "renderH": u["renderH"],
                         "vhRatio": u["vhRatio"], "scale": u["scale"],
                         "crop": u["crop"]} if u else None),
            "glimpses": d["glimpses"], "canvases": d["canvases"],
            "census": d["census"]})
    path = ev_path("b2-mock-scale-ledger.json")
    prev = []
    if os.path.exists(path):
        try:
            prev = [r for r in json.load(open(path))
                    if (r.get("site"), r.get("vp")) != (site, vps[0][0])]
        except Exception:
            prev = []
    json.dump(prev + out, open(path, "w"), indent=1)
    print(f"ledger: {path} ({len(prev) + len(out)} entries)")


if __name__ == "__main__":
    args = sys.argv[1:]
    site = args[0] if args else "harch"
    if site == "harch":
        routes = HARCH_ROUTES
    elif site == "trident":
        routes = TRIDENT_ROUTES
    else:
        routes = args[1:]
    vps = [v for v in VIEWPORTS
           if (args[2] if len(args) > 2 else "390x844") == v[0]]
    run(site, routes, vps)
