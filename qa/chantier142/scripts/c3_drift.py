"""C3 — tokens-drift builder + targeted DOM probes (chantier 142).

Part 1 (browser): on a handful of Harch routes, resolve WHICH elements carry
the suspicious token values (h2 44.64 vs 48.96; the 47.952/48px oddities on
`/`; /status h1 63.2px vs the 64px family; the 13px off-grid spacing).
Part 2 (pure python): cross-route drift analysis over the per-route token
censuses -> tokens-drift.json (Harch cross-route drift + cross-site summary).
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from c3_common import SITES, ev, ev_path, save

from playwright.sync_api import sync_playwright

FAMILIES = {
    "solutions-children": ["/solutions/enterprise", "/solutions/security-teams",
                            "/solutions/startups"],
    "platform-children": ["/platform/agents", "/platform/black-box",
                          "/platform/cloud", "/platform/code-review",
                          "/platform/white-box"],
    "hubs": ["/solutions", "/platform"],
    "editorial": ["/writing", "/guides/ai-penetration-testing"],
    "interior-misc": ["/about", "/contact", "/how-it-works", "/report",
                      "/security", "/status"],
    "home": ["/"],
}

PROBE_JS = r"""
() => {
  const out = {h2: [], h1: [], sp13: [], upper9: []};
  for (const n of document.body.querySelectorAll('h2')) {
    const cs = getComputedStyle(n);
    out.h2.push({size: cs.fontSize, cls: (n.className||'').toString().slice(0,90),
                 txt: n.textContent.trim().slice(0,60)});
  }
  for (const n of document.body.querySelectorAll('h1')) {
    const cs = getComputedStyle(n);
    out.h1.push({size: cs.fontSize, cls: (n.className||'').toString().slice(0,90),
                 txt: n.textContent.trim().slice(0,60)});
  }
  for (const n of document.body.querySelectorAll('*')) {
    if (!(n instanceof HTMLElement)) continue;
    const cs = getComputedStyle(n);
    if (cs.paddingTop === '13px' || cs.paddingBottom === '13px' ||
        cs.marginTop === '13px' || cs.marginBottom === '13px')
      out.sp13.push({tag: n.tagName.toLowerCase(),
                     cls: (n.className||'').toString().slice(0,90)});
  }
  for (const n of document.body.querySelectorAll('*')) {
    if (!(n instanceof HTMLElement)) continue;
    const cs = getComputedStyle(n);
    if (cs.textTransform === 'uppercase' && cs.fontSize === '9px') {
      let hasText = false;
      for (const c of n.childNodes)
        if (c.nodeType === 3 && c.textContent.trim()) hasText = true;
      if (hasText)
        out.upper9.push({tag: n.tagName.toLowerCase(),
                         cls: (n.className||'').toString().slice(0,80),
                         txt: n.textContent.trim().slice(0,40)});
    }
  }
  return out;
}
"""

PROBE_ROUTES = ["/", "/status", "/solutions/startups", "/writing",
                "/solutions", "/platform/agents"]


def run_probes():
    base = SITES["harch"]
    results = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        for route in PROBE_ROUTES:
            try:
                page.goto(base + route, timeout=45000,
                          wait_until="domcontentloaded")
                page.wait_for_timeout(1200)
                results[route] = page.evaluate(PROBE_JS)
                print(f"  probe {route}: h2={len(results[route]['h2'])} "
                      f"sp13={len(results[route]['sp13'])} "
                      f"upper9={len(results[route]['upper9'])}")
            except Exception as e:
                print(f"  probe {route}: FAIL {e}")
        browser.close()
    save("c3drift-probes.json", results)
    return results


def load_censuses(site):
    files = glob.glob(ev(f"c3tokens-{site}-*.json"))
    censuses = {}
    for f in files:
        d = json.load(open(f))
        censuses[d["route"]] = d
    return censuses


def fmt_entry(counts):
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))


def analyze():
    cens = load_censuses("harch")
    drift = {"site": "harch", "routes": len(cens), "findings": [],
              "cross_route": {}}

    # -- per-dimension cross-route values ------------------------------
    def role_dims(role, dim):
        out = {}
        for route, c in cens.items():
            vals = ((c.get("roles") or {}).get(role) or {}).get(dim) or {}
            for v, n in vals.items():
                out.setdefault(v, []).append((route, n))
        return out

    for role in ("h1", "h2", "h3", "p", "a", "button"):
        drift["cross_route"][role] = {}
        for dim in ("fam", "sizes", "wts", "ls", "tf"):
            m = role_dims(role, dim)
            drift["cross_route"][role][dim] = {
                v: {"n": sum(n for _, n in routes), "routes": len(routes)}
                for v, routes in m.items()}

    # -- within-family drift -------------------------------------------
    def fam_role_sizes(fam_routes, role):
        sizes = {}
        for route in fam_routes:
            c = cens.get(route)
            if not c:
                continue
            for v, n in ((c["roles"].get(role) or {}).get("sizes") or {}).items():
                sizes.setdefault(v, []).append(route)
        return sizes

    for fam, routes in FAMILIES.items():
        for role in ("h1", "h2", "h3"):
            sizes = fam_role_sizes(routes, role)
            if len(sizes) > 1:
                px = sorted(float(s[:-2]) for s in sizes if s.endswith("px"))
                spread = (px[-1] - px[0]) if px else 0
                drift["findings"].append({
                    "kind": "font-size-drift", "family": fam, "role": role,
                    "sizes": {k: v for k, v in sizes.items()},
                    "spread_px": round(spread, 2),
                    "tolerance_px": 2,
                    "flag": spread > 2,
                })

    # -- odd single-occurrence values ---------------------------------
    odd = []
    for role in ("h1", "h2", "h3"):
        m = role_dims(role, "sizes")
        for v, routes in m.items():
            total_routes = len(routes)
            if total_routes == 1 and v not in ("19px", "22px"):  # mock labels
                odd.append({"role": role, "size": v,
                            "route": routes[0][0], "n": routes[0][1]})
    drift["odd_single_route_values"] = odd

    # -- spacing scale sanity ------------------------------------------
    all_sp = {}
    for route, c in cens.items():
        for v, n in (c.get("spacingVals") or {}).items():
            all_sp[v] = all_sp.get(v, 0) + n
    px_keys = {v for v in all_sp if v.endswith("px") and float(v[:-2]) > 0}
    off_grid = sorted((k for k in px_keys if float(k[:-2]) % 4 != 0),
                       key=lambda k: -all_sp[k])
    drift["spacing_scale"] = {
        "distinct_positive_px": len(px_keys),
        "positive_px_values": sorted(float(k[:-2]) for k in px_keys),
        "off_4px_grid": [float(k[:-2]) for k in off_grid],
        "uses_of_off_grid": {k: all_sp[k] for k in off_grid},
    }

    # -- radius scale ----------------------------------------------------
    radii = {}
    for route, c in cens.items():
        for v, n in (c.get("radii") or {}).items():
            radii[v] = radii.get(v, 0) + n
    drift["radius_scale"] = fmt_entry(radii)

    # -- shadow scale ----------------------------------------------------
    shadows = {}
    for route, c in cens.items():
        for v, n in (c.get("shadows") or {}).items():
            shadows[v] = shadows.get(v, 0) + n
    import re
    alphas = []
    for v, n in shadows.items():
        for a in re.findall(r"rgba?\([^)]*?([\d.]+)\)", v):
            pass
    # alpha extraction: last number in each rgba(...) where present
    alphas = []
    for v in shadows:
        for m in re.findall(r"rgba\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*,\s*([\d.]+)\s*\)", v):
            alphas.append(float(m))
    drift["shadow_scale"] = {
        "distinct_values": len(shadows),
        "usage": fmt_entry(shadows),
        "alpha_min": min(alphas) if alphas else None,
        "alpha_max": max(alphas) if alphas else None,
        "alpha_avg": round(sum(alphas) / len(alphas), 3) if alphas else None,
        "blur_px_min": min([int(m.group(1)) for v in shadows
                             for m in [re.search(r"0px (\d+)px", v)] if m] or [0]),
    }

    # -- z bands ---------------------------------------------------------
    z = {}
    for route, c in cens.items():
        for v, n in (c.get("z") or {}).items():
            z[int(v)] = z.get(int(v), 0) + n
    drift["z_bands"] = sorted(z.items())

    # -- easing / durations ----------------------------------------------
    eas = {}
    for route, c in cens.items():
        for v, n in (c.get("easing") or {}).get("tFn", {}).items():
            for fn in v.split(", "):
                eas[fn] = eas.get(fn, 0) + n
    drift["easing_functions"] = fmt_entry(eas)

    # -- uppercase micro-label grammar ------------------------------------
    up = {}
    for route, c in cens.items():
        for v, n in (c.get("upper") or {}).get("sizes", {}).items():
            up[v] = up.get(v, 0) + n
    ls = {}
    for route, c in cens.items():
        for v, n in (c.get("upper") or {}).get("ls", {}).items():
            ls[v] = ls.get(v, 0) + n
    drift["uppercase_labels"] = {
        "sizes": fmt_entry(up), "letter_spacing": fmt_entry(ls),
        "floor_px": min([float(k[:-2]) for k in up if k.endswith("px")] or [0]),
    }

    # -- cross-site summary (Harch vs Trident) ---------------------------
    t = json.load(open(ev("tokens-trident.json")))
    def famof(site_agg):
        return {k: v for k, v in site_agg["fonts"]["fam"].items()}
    def topkeys(d, n=6):
        return sorted(d.items(), key=lambda kv: -kv[1])[:n]
    t_shadow = t["shadows"]
    t_alphas = []
    import re as _re
    for v in t_shadow:
        for m in _re.findall(r"rgba\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*,\s*([\d.]+)\s*\)", v):
            t_alphas.append(float(m))
    h_alphas = [a for a in alphas]
    drift["cross_site"] = {
        "harch": {
            "font_families": topkeys(json.load(open(ev("tokens-harch.json")))["fonts"]["fam"], 5),
            "radius_modal": topkeys(radii, 3),
            "shadows_distinct": len(shadows),
            "shadow_alpha_avg": round(sum(h_alphas) / len(h_alphas), 3),
            "z_bands": sorted(z.keys()),
        },
        "trident": {
            "font_families": topkeys(t["fonts"]["fam"], 6),
            "radius_modal": topkeys(t["radii"], 3),
            "shadows_distinct": len(t_shadow),
            "shadow_alpha_avg": round(sum(t_alphas) / len(t_alphas), 3)
            if t_alphas else None,
            "z_bands": sorted(int(k) for k in t["z"].keys()),
        },
    }
    return drift


def main():
    import os
    probe_file = ev("c3drift-probes.json")
    if os.path.exists(probe_file):
        probes = json.load(open(probe_file))
        print(f"part 1: reusing saved DOM probes ({len(probes)} routes)")
    else:
        print("part 1: DOM probes on suspicious tokens")
        probes = run_probes()
    print("part 2: cross-route drift analysis")
    drift = analyze()
    drift["probes"] = {k: {kk: (vv[:8] if isinstance(vv, list) else vv)
                            for kk, vv in v.items()}
                        for k, v in probes.items()}
    save("tokens-drift.json", drift)
    print(f"findings: {len(drift['findings'])}; saved tokens-drift.json")


if __name__ == "__main__":
    main()
