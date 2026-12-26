"""C2 — horizontal rail swipe behavior at 390 (Harch /how-it-works stepper
strip + /platform tour rail; Trident has no rails — census evidence only).

CDP touch swipe on the rail; scrollLeft timeline before/during/after;
snap census; frame after swipe. Evidence: c2-rail-*.json/png.
"""
import json, sys

sys.path.insert(0, ".")
from c2_common import (mobile_context, cdp, touch_swipe, ev_path, dump, goto)
from playwright.sync_api import sync_playwright

SL_JS = r"""
(el) => {el.setAttribute('data-c2-rail',''); return el.scrollLeft;}
"""

SCROLLLEFT_JS = "() => {const e = document.querySelector('[data-c2-rail]'); return e ? e.scrollLeft : null;}"


def probe_route(browser, site, route, tag):
    ctx = mobile_context(browser, 390, 844)
    page = ctx.new_page(); sess = cdp(page)
    goto(page, site, route)
    out = {"site": site, "route": route, "vp": "390x844"}

    # find visible horizontal rails
    rails = page.evaluate(r"""
    () => {
      const out = [];
      for (const el of document.querySelectorAll('body *')) {
        const cs = getComputedStyle(el);
        if (!/(auto|scroll)/.test(cs.overflowX)) continue;
        if (el.scrollWidth <= el.clientWidth + 8) continue;
        const r = el.getBoundingClientRect();
        if (r.height < 16 || r.width < 60) continue;
        let snap = 'none', a = el;
        while (a && a !== document.body) {
          const s = getComputedStyle(a).scrollSnapType;
          if (s && s !== 'none') {snap = s; break;}
          a = a.parentElement;
        }
        out.push({idx: out.length, cls: (el.className||'').toString()
                  .replace(/\s+/g,' ').slice(0, 70),
                  y: Math.round(r.y), w: Math.round(r.width),
                  h: Math.round(r.height), snap,
                  scrollW: el.scrollWidth, clientW: el.clientWidth});
        if (out.length > 4) break;
      }
      return out;
    }
    """)
    out["rails"] = rails
    # swipe the first non-code rail
    target_idx = next((r["idx"] for r in rails
                       if "code" not in r["cls"]), None)
    if target_idx is None:
        out["swipe"] = "no-rail"
        ctx.close(); return out
    el = page.evaluate_handle(
        "idx => {const els = [...document.querySelectorAll('body *')]"
        ".filter(e => /(auto|scroll)/.test(getComputedStyle(e).overflowX)"
        " && e.scrollWidth > e.clientWidth + 8);"
        "const el = els[idx]; el.setAttribute('data-c2-rail','');"
        "return el.scrollLeft;}", target_idx)
    page.wait_for_timeout(200)
    box = page.evaluate(
        "() => {const e = document.querySelector('[data-c2-rail]');"
        "const r = e.getBoundingClientRect();"
        "return {x: r.x, y: r.y, w: r.width, h: r.height};}")
    before = page.evaluate(SCROLLLEFT_JS)
    page.screenshot(path=ev_path(f"{tag}-{site}-{route.replace('/','_')}-before.png"))
    # swipe left 220px from the rail's right side
    touch_swipe(sess, box["x"] + box["w"] - 40,
                box["y"] + box["h"] / 2, -220, 0, steps=10, hold_ms=80)
    page.wait_for_timeout(150)
    mid = page.evaluate(SCROLLLEFT_JS)
    page.wait_for_timeout(600)  # settle / snap window
    after = page.evaluate(SCROLLLEFT_JS)
    page.screenshot(path=ev_path(f"{tag}-{site}-{route.replace('/','_')}-after.png"))
    # children x-offsets: where did it settle relative to children?
    kids = page.evaluate(
        "() => {const e = document.querySelector('[data-c2-rail]');"
        "return [...e.children].map(c => Math.round("
        "c.getBoundingClientRect().x - e.getBoundingClientRect().x));}")
    out["swipe"] = {"before": before, "mid": mid, "after": after,
                    "childOffsetsAfter": kids[:10]}
    ctx.close()
    return out


def main():
    res = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for site, route in (("harch", "/how-it-works"), ("harch", "/platform"),
                            ("trident", "/how-it-works")):
            try:
                r = probe_route(browser, site, route, "c2-rail")
                res.append(r)
                print(f"OK {site} {route}: rails={len(r['rails'])} "
                      f"swipe={r.get('swipe')}")
            except Exception as e:
                import traceback; traceback.print_exc()
        browser.close()
    dump("c2-rail-summary.json", res)


if __name__ == "__main__":
    main()
