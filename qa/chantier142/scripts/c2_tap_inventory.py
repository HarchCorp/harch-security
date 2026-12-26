"""C2 — per-route mobile interaction inventory (390x844).

Per route: tappable census (size vs 44px, transition motion profile),
horizontal rails detection (scrollWidth vs clientWidth, snap-type),
sticky/fixed census (header + any bottom-anchored CTA), tap-highlight.
Coverage per briefing. Evidence: c2-inv-{site}-{route}-390.json.
"""
import json, sys

sys.path.insert(0, ".")
from c2_common import (mobile_context, cdp, touch_tap, ev_path, dump, goto,
                       TAPPABLES_JS, slug)
from playwright.sync_api import sync_playwright

ROUTES = {
    "harch": ["/", "/solutions/enterprise", "/solutions/startups",
              "/platform", "/platform/agents", "/how-it-works", "/guides",
              "/writing", "/contact"],
    "trident": ["/", "/products/black-box-pentest",
                "/products/cloud-security", "/how-it-works",
                "/solutions/enterprise"],
}

RAILS_JS = r"""
() => {
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (!/(auto|scroll)/.test(cs.overflowX)) continue;
    if (el.scrollWidth <= el.clientWidth + 8) continue;
    const r = el.getBoundingClientRect();
    if (r.height < 16 || r.width < 60) continue;
    // nearest ancestor with scroll-snap
    let snap = 'none', a = el;
    while (a && a !== document.body) {
      const s = getComputedStyle(a).scrollSnapType;
      if (s && s !== 'none') { snap = s; break; }
      a = a.parentElement;
    }
    out.push({tag: el.tagName.toLowerCase(),
              cls: (typeof el.className === 'string' ? el.className : '')
                    .replace(/\s+/g,' ').trim().slice(0, 80),
              w: Math.round(r.width), h: Math.round(r.height),
              y: Math.round(r.y),
              scrollW: el.scrollWidth, clientW: el.clientWidth,
              snap, snapAlign: getComputedStyle(el).scrollSnapAlign,
              kids: el.children.length,
              scrollable: true});
    if (out.length > 12) break;
  }
  return out;
}
"""

STICKY_JS = r"""
() => {
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (cs.position !== 'sticky' && cs.position !== 'fixed') continue;
    const r = el.getBoundingClientRect();
    if (r.width < 40 || r.height < 8) continue;
    out.push({pos: cs.position, top: cs.top, bottom: cs.bottom,
              z: cs.zIndex,
              cls: (typeof el.className === 'string' ? el.className : '')
                    .replace(/\s+/g,' ').trim().slice(0, 70),
              h: Math.round(r.height),
              y: Math.round(r.y),
              // bottom-anchored CTA heuristic
              bottomAnchored: cs.position === 'fixed' &&
                              parseFloat(cs.bottom || '0') < 40 &&
                              r.height < 120});
    if (out.length > 14) break;
  }
  return out;
}
"""


def probe_route(browser, site, route):
    ctx = mobile_context(browser, 390, 844)
    page = ctx.new_page()
    goto(page, site, route)
    inv = page.evaluate(TAPPABLES_JS)
    rails = page.evaluate(RAILS_JS)
    sticky = page.evaluate(STICKY_JS)
    # transition census among tappables
    durs = []
    for t in inv["tappables"]:
        for d in (t.get("trDur") or "").split(","):
            if d and d != "0s":
                durs.append(d)
    out = {
        "site": site, "route": route, "vp": "390x844",
        "tappables": inv["count"], "sub44": inv["small"],
        "withTransition": len(durs),
        "sub44List": [
            {"text": t["text"], "tag": t["tag"], "h": t["h"], "w": t["w"],
             "y": t["y"]}
            for t in inv["tappables"] if not t["tapOK"]][:18],
        "tapHighlightAny": any((t.get("tapHighlight") or "") not in
                                ("", "transparent", "rgba(0, 0, 0, 0)")
                                for t in inv["tappables"]),
        "touchActions": sorted({t.get("touchAction") for t in inv["tappables"]}),
        "rails": rails,
        "sticky": sticky,
    }
    dump(f"c2-inv-{site}-{slug(route)}-390.json", out)
    ctx.close()
    return out


def main():
    summary = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for site, routes in ROUTES.items():
            for route in routes:
                try:
                    r = probe_route(browser, site, route)
                    summary.append(r)
                    print(f"OK {site} {route}: taps={r['tappables']} "
                          f"sub44={r['sub44']} rails={len(r['rails'])} "
                          f"sticky={len(r['sticky'])}")
                except Exception as e:
                    print(f"ERR {site} {route}: {e}")
        browser.close()
    dump("c2-inv-summary.json", summary)


if __name__ == "__main__":
    main()
