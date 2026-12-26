"""C3-1 — TOKEN TRUTH sweep (chantier 142).

Computed-style token census per route on BOTH sites:
fonts per role (family/size/weight/leading/letter-spacing/transform),
color inventory with usage counts, spacing scale, radii, shadow scale,
z-index bands, easing/duration set, container widths.

Writes per-route censuses + site aggregates:
  evidence/C3/c3tokens-<site>-<slug>.json   (per route)
  evidence/C3/tokens-harch.json, tokens-trident.json (aggregates)
Cross-route drift analysis for Harch is produced by c3_drift.py →
  evidence/C3/tokens-drift.json.

Usage: python c3_tokens.py [harch|trident|both]
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
from c3_common import SITES, HARCH_ROUTES, TRIDENT_ROUTES, ev_path, save

from playwright.sync_api import sync_playwright

CENSUS_JS = r"""
() => {
  const DORM = 'rgba(0, 0, 0, 0) 0px 0px 0px 0px';
  const bump = (o, k, n=1) => { if (k) o[k] = (o[k] || 0) + n; };
  const hasText = (n) => {
    for (const c of n.childNodes)
      if (c.nodeType === 3 && c.textContent.trim()) return true;
    return false;
  };
  const agg = {
    els: 0,
    roles: {},          // role -> token maps
    colors: {bg:{}, text:{}, border:{}},
    spacingVals: {},     // the spacing scale (padding+margin px values)
    gaps: {},
    sectionPads: {},     // "top/bottom" pairs on sections
    radii: {},
    shadows: {},
    z: {},
    easing: {tDur:{}, tFn:{}, aDur:{}, aName:{}},
    maxW: {},
    upper: {sizes:{}, ls:{}, fam:{}, wt:{}},
    fonts: {fam:{}},
  };
  const ROLE_TAGS = new Set(['h1','h2','h3','h4','h5','h6','p','a','button','li','small','td','th','figcaption','blockquote','label','dt','dd','strong','em','span']);
  for (const n of document.body.querySelectorAll('*')) {
    if (!(n instanceof HTMLElement)) continue;
    agg.els++;
    const cs = getComputedStyle(n);
    const tag = n.tagName.toLowerCase();
    const directText = hasText(n);
    const fam = cs.fontFamily.split(',')[0].replace(/["']/g, '').trim();
    bump(agg.fonts.fam, fam);
    if (directText && ROLE_TAGS.has(tag)) {
      const r = agg.roles[tag] || (agg.roles[tag] = {fam:{}, sizes:{}, wts:{}, lh:{}, ls:{}, tf:{}});
      bump(r.fam, fam);
      bump(r.sizes, cs.fontSize);
      bump(r.wts, cs.fontWeight);
      bump(r.lh, cs.lineHeight);
      bump(r.ls, cs.letterSpacing);
      bump(r.tf, cs.textTransform);
    }
    if (directText && cs.textTransform === 'uppercase') {
      bump(agg.upper.sizes, cs.fontSize);
      bump(agg.upper.ls, cs.letterSpacing);
      bump(agg.upper.fam, fam);
      bump(agg.upper.wt, cs.fontWeight);
    }
    bump(agg.colors.bg, cs.backgroundColor);
    if (directText) bump(agg.colors.text, cs.color);
    if (parseInt(cs.borderTopWidth || '0', 10) > 0 && cs.borderTopStyle !== 'none')
      bump(agg.colors.border, cs.borderTopColor);
    bump(agg.spacingVals, cs.paddingTop);
    bump(agg.spacingVals, cs.paddingBottom);
    bump(agg.spacingVals, cs.marginTop);
    bump(agg.spacingVals, cs.marginBottom);
    if (cs.columnGap && cs.columnGap !== 'normal') bump(agg.gaps, cs.columnGap);
    if (cs.borderRadius && cs.borderRadius !== '0px') bump(agg.radii, cs.borderRadius);
    if (cs.boxShadow && cs.boxShadow !== 'none') {
      const v = cs.boxShadow.split(DORM).join('').replace(/,\s*,\s*/g, ', ').trim();
      if (v.replace(/[\s,]/g, '').length > 0) bump(agg.shadows, v.slice(0, 130));
    }
    if (cs.zIndex !== 'auto') {
      const z = parseInt(cs.zIndex, 10);
      if (!isNaN(z)) bump(agg.z, String(z));
    }
    const tp = cs.transitionProperty;
    if (tp && tp !== 'none' && cs.transitionDuration !== '0s') {
      bump(agg.easing.tDur, cs.transitionDuration);
      bump(agg.easing.tFn, cs.transitionTimingFunction);
    }
    if (cs.animationName && cs.animationName !== 'none') {
      bump(agg.easing.aDur, cs.animationDuration);
      bump(agg.easing.aName, cs.animationName);
    }
    if (cs.maxWidth && cs.maxWidth !== 'none') bump(agg.maxW, cs.maxWidth);
    if (tag === 'section') {
      bump(agg.sectionPads, cs.paddingTop + '/' + cs.paddingBottom);
    }
  }
  return agg;
}
"""

DOC_JS = "() => ({docH: document.documentElement.scrollHeight, " \
          "docW: document.documentElement.scrollWidth, " \
          "sections: document.querySelectorAll('main section').length})"


def slug(route):
    r = route.strip("/").replace("/", "-") or "home"
    return r[:40]


def run_site(site, routes):
    base = SITES[site]
    per_route = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        for route in routes:
            url = base + route
            t0 = time.time()
            try:
                page.goto(url, timeout=45000, wait_until="domcontentloaded")
                page.wait_for_timeout(1500)
                census = page.evaluate(CENSUS_JS)
                doc = page.evaluate(DOC_JS)
                census["route"] = route
                census["doc"] = doc
                per_route[route] = census
                save(f"c3tokens-{site}-{slug(route)}.json", census)
                print(f"  {site} {route}: els={census['els']} "
                      f"({time.time()-t0:.1f}s)")
            except Exception as e:
                print(f"  {site} {route}: FAIL {e}")
        browser.close()
    return per_route


def merge_maps(dst, src, limit=40):
    for k, v in src.items():
        if isinstance(v, dict):
            d = dst.setdefault(k, {})
            for kk, vv in v.items():
                d[kk] = d.get(kk, 0) + vv
        # ignore non-maps


def aggregate(site, per_route, limit=40):
    top = lambda d: sorted(d.items(), key=lambda kv: -kv[1])[:limit]
    agg = {
        "site": site,
        "routes": len(per_route),
        "els_total": sum(r.get("els", 0) for r in per_route.values()),
        "roles": {},
        "colors": {},
        "fonts": {},
        "upper": {},
    }
    flat = {"fam": {}}
    for r in per_route.values():
        for role, maps in (r.get("roles") or {}).items():
            dst = agg["roles"].setdefault(role, {})
            for k, vals in maps.items():
                dst.setdefault(k, {})
                for v, n in vals.items():
                    dst[k][v] = dst[k].get(v, 0) + n
        for k in ("bg", "text", "border"):
            for v, n in (r["colors"].get(k) or {}).items():
                d = agg["colors"].setdefault(k, {})
                d[v] = d.get(v, 0) + n
        for v, n in (r["fonts"]["fam"] or {}).items():
            flat["fam"][v] = flat["fam"].get(v, 0) + n
        for k in ("sizes", "ls", "fam", "wt"):
            for v, n in (r["upper"].get(k) or {}).items():
                d = agg["upper"].setdefault(k, {})
                d[v] = d.get(v, 0) + n
    agg["fonts"] = flat
    for k, d in flat["fam"].items():
        pass
    # scalar dimensions: aggregate site-wide
    for dim in ("spacingVals", "gaps", "sectionPads", "radii", "shadows",
                "z", "maxW"):
        d = {}
        for r in per_route.values():
            for v, n in (r.get(dim) or {}).items():
                d[v] = d.get(v, 0) + n
        agg[dim] = {k: dict(top(d))}
        agg[dim] = dict(top(d))
    for k in ("tDur", "tFn", "aDur", "aName"):
        d = {}
        for r in per_route.values():
            for v, n in (r["easing"].get(k) or {}).items():
                d[v] = d.get(v, 0) + n
        agg.setdefault("easing", {})[k] = dict(top(d))
    # trim roles/colors to top values with counts
    for role, maps in agg["roles"].items():
        for k, d in maps.items():
            maps[k] = dict(sorted(d.items(), key=lambda kv: -kv[1])[:limit])
    for k, d in agg["colors"].items():
        agg["colors"][k] = dict(sorted(d.items(), key=lambda kv: -kv[1])[:limit])
    for k in ("sizes", "ls", "fam", "wt"):
        if k in agg["upper"]:
            agg["upper"][k] = dict(sorted(agg["upper"][k].items(),
                                          key=lambda kv: -kv[1])[:limit])
    return agg


def main(which="both"):
    t0 = time.time()
    out = {}
    if which in ("harch", "both"):
        pr = run_site("harch", HARCH_ROUTES)
        out["harch"] = {"per_route_files": [f"c3tokens-harch-{slug(r)}.json"
                                            for r in pr]}
        agg = aggregate("harch", pr)
        agg["routes_list"] = list(pr.keys())
        save("tokens-harch.json", agg)
        print(f"harch aggregate: {len(pr)} routes -> tokens-harch.json")
    if which in ("trident", "both"):
        pr = run_site("trident", TRIDENT_ROUTES)
        out["trident"] = {"per_route_files": [f"c3tokens-trident-{slug(r)}.json"
                                              for r in pr]}
        agg = aggregate("trident", pr)
        agg["routes_list"] = list(pr.keys())
        save("tokens-trident.json", agg)
        print(f"trident aggregate: {len(pr)} routes -> tokens-trident.json")
    print(f"done in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "both")
