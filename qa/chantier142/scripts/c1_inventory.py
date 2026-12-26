"""C1 interaction & motion-quality inventory (chantier 142).

For every interactive element class (nav, button, card, link, tab,
accordion, input) on both live sites: trigger hover, capture
before/mid/settled frames, extract computed transition/animation
properties (+ pseudo-elements + transitioning descendants), pixel-diff
against a no-hover rest pair, and record button ACTIVE (press) states.
Plus a per-route CSSOM interaction census (:hover / :focus-visible /
:active / transition grammar) and the header dropdown probe.

Usage: python c1_inventory.py <site> [vp] [routes...]
"""

import json
import os
import sys

from playwright.sync_api import sync_playwright

import c1_common as C

CAPS = {"nav": 8, "button": 6, "card": 5, "link": 6, "tab": 6, "accordion": 4, "input": 4}

DEFAULT_ROUTES = {
    "trident": ["/", "/products", "/products/black-box-pentest",
                "/products/cloud-security", "/products/white-box-pentest",
                "/how-it-works", "/solutions/enterprise", "/solutions/startups"],
    "harch": ["/", "/solutions", "/platform", "/how-it-works",
              "/writing", "/guides", "/about", "/contact"],
}


def slug(route):
    return (route or "home").strip("/").replace("/", "_") or "home"


def clip_of(rect, vw, vh, pad=28):
    x, y, w, h = rect
    x0 = max(0, x - pad); y0 = max(0, y - pad)
    x1 = min(vw, x + w + pad); y1 = min(vh, y + h + pad)
    if x1 - x0 < 8 or y1 - y0 < 8:
        return None
    return {"x": int(x0), "y": int(y0), "width": int(x1 - x0), "height": int(y1 - y0)}


def run_route(page, site, route, vp):
    C.goto(page, site, route)
    vw, vh = C.VIEWPORTS[vp]
    inv = page.evaluate(C.TAG_JS, CAPS)
    kept = set(inv["kept"])
    route_key = f"{site}-{slug(route)}-{vp}"
    recs = []

    for e in inv["all"]:
        if e["i"] not in kept:
            continue
        el = page.query_selector(f'[data-c1="{e["i"]}"]')
        if not el:
            print(f"  .. drop e{e['i']:02d} {e['cls']}: no element handle")
            continue
        try:
            el.scroll_into_view_if_needed(timeout=4000)
        except Exception as ex:
            print(f"  .. drop e{e['i']:02d} {e['cls']}: scroll fail {str(ex)[:60]}")
            continue
        # center it in the viewport (scrollIntoView block=center equivalent)
        page.evaluate(
            """([i]) => {
                const el = document.querySelector('[data-c1="'+i+'"]');
                const r = el.getBoundingClientRect();
                window.scrollBy(0, r.y - window.innerHeight * 0.45);
            }""",
            [e["i"]],
        )
        page.wait_for_timeout(750)  # entrance reveals settle
        r = el.bounding_box()
        if not r:
            continue
        clip = clip_of([r["x"], r["y"], r["width"], r["height"]], vw, vh)
        if not clip:
            continue
        base = f"c1h-{route_key}-e{e['i']:02d}-{e['cls']}"
        p_before = f"{base}-before.png"
        p_mid = f"{base}-mid.png"
        p_sett = f"{base}-hover.png"
        try:
            page.screenshot(path=C.ev_path(p_before), clip=clip)
            page.wait_for_timeout(600)
            p_rest2 = f"{base}-rest2.png"
            page.screenshot(path=C.ev_path(p_rest2), clip=clip)
            snap_rest = page.evaluate(C.SNAP_JS, e["i"])
            # hover: move to element center
            page.mouse.move(r["x"] + r["width"] / 2, r["y"] + r["height"] / 2)
            page.wait_for_timeout(150)
            page.screenshot(path=C.ev_path(p_mid), clip=clip)
            page.wait_for_timeout(750)
            page.screenshot(path=C.ev_path(p_sett), clip=clip)
            snap_hover = page.evaluate(C.SNAP_JS, e["i"])
            # active press state — hold mousedown to read :active styles, then
            # release OFF the element so the click lands on an ancestor and no
            # handler/navigation fires.
            snap_active = None
            if e["cls"] in ("button", "tab", "nav", "card"):
                page.mouse.down()
                page.wait_for_timeout(180)
                snap_active = page.evaluate(C.SNAP_JS, e["i"])
                page.mouse.move(6, vh - 30)
                page.wait_for_timeout(80)
                page.mouse.up()
                page.wait_for_timeout(150)
            page.wait_for_timeout(250)
        except Exception as ex:
            print(f"  !! {e['cls']} e{e['i']} failed: {ex}")
            continue
        rest_pct = C.diff_pct(C.ev_path(p_before), C.ev_path(p_rest2))
        hover_pct = C.diff_pct(C.ev_path(p_before), C.ev_path(p_sett))
        mid_pct = C.diff_pct(C.ev_path(p_before), C.ev_path(p_mid))
        if rest_pct is None or hover_pct is None:
            continue
        if hover_pct < 0.05:  # nothing moved at all — drop frame files
            for p in (p_before, p_mid, p_sett, p_rest2):
                os.remove(C.ev_path(p))
        recs.append({
            "i": e["i"], "cls": e["cls"], "tag": e["tag"], "text": e["text"],
            "href": e["href"], "rect": e["rect"],
            "rest_pct": rest_pct, "mid_pct": mid_pct, "hover_pct": hover_pct,
            "net_hover": round(hover_pct - rest_pct, 3),
            "snap_rest": snap_rest, "snap_hover": snap_hover,
            "snap_active": snap_active,
            "shots": (None if hover_pct < 0.05 else
                      {"before": p_before, "mid": p_mid, "hover": p_sett,
                       "rest2": p_rest2}),
        })

    census = page.evaluate(C.CENSUS_JS)
    C.dump(f"c1-inv-{route_key}.json", {
        "site": site, "route": route, "vp": vp,
        "candidates": len(inv["all"]),
        "classes": {c: sum(1 for x in inv["all"] if x["cls"] == c)
                    for c in set(x["cls"] for x in inv["all"])},
        "elements": recs, "css_census": census,
    })
    print(f"  {route_key}: {len(recs)} elements, census hover={census['hover']} "
          f"focusVis={census['focusVisible']} transitions={census['transitionRules']}")
    return recs


def dropdown_probe(page, site, route, vp):
    """Header dropdowns: hover-open + click-open + escape/close behavior."""
    vw, vh = C.VIEWPORTS[vp]
    route_key = f"{site}-{slug(route)}-{vp}"
    out = []
    triggers = page.evaluate("""() => {
      const hdr = document.querySelector('header');
      if (!hdr) return [];
      const els = [...hdr.querySelectorAll('a,button')].filter(el => {
        const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0;
      });
      return els.map((el, k) => {
        const r = el.getBoundingClientRect();
        el.setAttribute('data-c1-dd', String(k));
        return {k, x: Math.round(r.x + r.width / 2), y: Math.round(r.y + r.height / 2),
                text: (el.textContent || '').trim().slice(0, 30),
                aria: el.getAttribute('aria-haspopup'), tag: el.tagName};
      });
    }""")
    for t in triggers:
        rec = {"text": t["text"], "tag": t["tag"], "aria": t["aria"]}
        try:
            page.mouse.move(6, vh - 30); page.wait_for_timeout(300)
            page.screenshot(path=C.ev_path(f"c1dd-{route_key}-{t['k']}-closed.png"),
                            clip={"x": 0, "y": 0, "width": vw, "height": 460})
            st0 = page.evaluate(C.DROPDOWN_STATE_JS)
            page.mouse.move(t["x"], t["y"]); page.wait_for_timeout(150)
            page.screenshot(path=C.ev_path(f"c1dd-{route_key}-{t['k']}-hover-mid.png"),
                            clip={"x": 0, "y": 0, "width": vw, "height": 460})
            page.wait_for_timeout(650)
            page.screenshot(path=C.ev_path(f"c1dd-{route_key}-{t['k']}-hover-open.png"),
                            clip={"x": 0, "y": 0, "width": vw, "height": 460})
            st1 = page.evaluate(C.DROPDOWN_STATE_JS)
            d = C.diff_pct(C.ev_path(f"c1dd-{route_key}-{t['k']}-closed.png"),
                           C.ev_path(f"c1dd-{route_key}-{t['k']}-hover-open.png"))
            rec.update(hover_open_pct=d, hover_state=st1)
            # leave -> closes?
            page.mouse.move(6, vh - 30); page.wait_for_timeout(550)
            st2 = page.evaluate(C.DROPDOWN_STATE_JS)
            rec["closes_on_mouseout"] = (not st2["expanded"]) and (not st2["menus"])
            # click-open
            page.mouse.click(t["x"], t["y"]); page.wait_for_timeout(650)
            page.screenshot(path=C.ev_path(f"c1dd-{route_key}-{t['k']}-click-open.png"),
                            clip={"x": 0, "y": 0, "width": vw, "height": 560})
            st3 = page.evaluate(C.DROPDOWN_STATE_JS)
            page.keyboard.press("Escape"); page.wait_for_timeout(450)
            st4 = page.evaluate(C.DROPDOWN_STATE_JS)
            page.keyboard.press("Escape"); page.wait_for_timeout(250)
            rec.update(click_state=st3, esc_closes=(not st4["expanded"] and not st4["menus"]))
        except Exception as ex:
            rec["err"] = str(ex)[:80]
        out.append(rec)
    C.dump(f"c1-dd-{route_key}.json", {"site": site, "route": route, "triggers": out})
    return out


def main():
    site = sys.argv[1] if len(sys.argv) > 1 else "harch"
    vp = sys.argv[2] if len(sys.argv) > 2 else "1440x900"
    routes = sys.argv[3:] or DEFAULT_ROUTES[site]
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = C.new_context(browser, vp)
        page = ctx.new_page()
        for r in routes:
            print(f"[{site}] {r} @ {vp}")
            try:
                run_route(page, site, r, vp)
            except Exception as ex:
                print(f"  ROUTE FAILED {r}: {ex}")
            if r == routes[0]:
                try:
                    dropdown_probe(page, site, r, vp)
                except Exception as ex:
                    print(f"  DD PROBE FAILED: {ex}")
        ctx.close()
        browser.close()


if __name__ == "__main__":
    main()
