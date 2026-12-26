"""B3 scroll-linked probes — is motion tied to SCROLL or to TIME?

Method per probe (site, route, y):
  A1 = capture at y (settled)          A2 = capture 1.2s later (autonomous drift)
  B1 = capture immediately after +200px instant scroll
  B2 = capture 1.2s later
  drift@y = diff(A1,A2); drift@y+200 = diff(B1,B2)
  overlap = diff(A2[200:900], B1[0:700])  — the same page band, after scroll
  scroll_excess = overlap - max(drift)    — >> 0 means scroll-linked motion
Plus: sticky inventory at both positions, and (runs sections) a 200px-step
walk of the track capturing the PINNED composition's element state to see
whether the sticky plane's CONTENT advances with scroll.
"""

import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b3_common import ev_path, dump, new_context, goto, diff_pct, sticky_map
from playwright.sync_api import sync_playwright

SCROLL_PROBES = [
    # site, label, route, y
    ("trident", "s-hero", "/", 0),
    ("trident", "s-killchain", "/", 2500),
    ("trident", "s-runs-a", "/", 3900),
    ("trident", "s-runs-b", "/", 4500),
    ("trident", "s-hiw-a", "/how-it-works", 900),
    ("trident", "s-hiw-b", "/how-it-works", 2200),
    ("harch", "s-hero", "/", 0),
    ("harch", "s-killchain", "/", 2700),
    ("harch", "s-runs-a", "/", 4350),
    ("harch", "s-hiw-a", "/how-it-works", 900),
    ("harch", "s-hiw-b", "/how-it-works", 2200),
    ("harch", "s-sol-hero", "/solutions/startups", 150),
]

# track walks: site, label, route, from, to, step
TRACK_WALKS = [
    ("trident", "w-runs", "/", 3900, 5900, 200),
    ("harch", "w-runs", "/", 4350, 5450, 200),
    ("trident", "w-hiw", "/how-it-works", 900, 4600, 300),
    ("harch", "w-hiw", "/how-it-works", 900, 4400, 300),
]


def snap(page, name):
    p = ev_path(name)
    page.screenshot(path=p, type="jpeg", quality=85)
    return p


def scroll_probe(page, site, label, route, y):
    page.evaluate(f"window.scrollTo(0, {y})")
    page.wait_for_timeout(900)
    a1 = snap(page, f"sc-{site}-{label}-a1.jpg")
    page.wait_for_timeout(1200)
    a2 = snap(page, f"sc-{site}-{label}-a2.jpg")
    page.evaluate(f"window.scrollTo(0, {y + 200})")
    b1 = snap(page, f"sc-{site}-{label}-b1.jpg")  # immediate
    page.wait_for_timeout(1200)
    b2 = snap(page, f"sc-{site}-{label}-b2.jpg")
    vh = page.viewport_size["height"]
    # overlap band: A2 bottom (vh-700..vh) vs B1 top (200..900) — same page band
    ov_h = vh - 200
    overlap = diff_pct(a2, b1, region=(0, 200, page.viewport_size["width"], ov_h))
    # B1's top band equals A2's bottom band geometrically only if we crop
    # B1 rows 0..(vh-200) vs A2 rows 200..vh. diff_pct applies the SAME region
    # to both, so instead compare via two crops:
    from PIL import Image, ImageChops
    ia = Image.open(a2).convert("RGB").crop((0, 200, page.viewport_size["width"], vh))
    ib = Image.open(b1).convert("RGB").crop((0, 0, page.viewport_size["width"], vh - 200))
    if ia.size == ib.size:
        hist = ImageChops.difference(ia, ib).convert("L").histogram()
        overlap2 = round(100.0 * sum(hist[12:]) / (ia.size[0] * ia.size[1]), 3)
    else:
        overlap2 = None
    drift_a = diff_pct(a1, a2)
    drift_b = diff_pct(b1, b2)
    stickies = sticky_map(page)
    return {
        "site": site, "route": route, "y": y, "label": label,
        "drift_pct_at_y": drift_a, "drift_pct_at_y+200": drift_b,
        "overlap_band_pct": overlap2,
        "scroll_excess": round((overlap2 or 0) - max(drift_a, drift_b), 3),
        "sticky_at_y200": [s for s in stickies if s["rect"][1] > -10],
    }


def track_walk(browser, site, label, route, y0, y1, step):
    ctx = new_context(browser, "1440x900")
    page = ctx.new_page()
    out = {"site": site, "route": route, "y0": y0, "y1": y1, "step": step,
           "positions": [], "sticky_content_diffs": [], "overlap_diffs": []}
    try:
        goto(page, site, route)
        page.evaluate(f"window.scrollTo(0, {y0})")
        page.wait_for_timeout(900)
        # sticky composition = tallest sticky el with 300<h<1000
        stickies = sticky_map(page)
        target = None
        for s in stickies:
            h = s["rect"][3]
            if 300 < h < 1000:
                target = s
        if target:
            # locate element by index among sticky els
            idx = [i for i, s in enumerate(stickies) if s is target][0]
            handle = page.evaluate_handle(
                "([n]) => { const els = [...document.querySelectorAll('*')]"
                ".filter(e => { const c = getComputedStyle(e);"
                " return (c.position==='sticky'||c.position==='fixed')"
                " && e.getBoundingClientRect().height > 40; }); return els[n]; }",
                [idx])
        else:
            handle = None
        prev_path = None
        y = y0
        while y <= y1:
            page.evaluate(f"window.scrollTo(0, {y})")
            page.wait_for_timeout(450)
            p = snap(page, f"walk-{site}-{label}-{y}.jpg")
            if prev_path:
                from PIL import Image, ImageChops
                vh = page.viewport_size["height"]
                ia = Image.open(prev_path).convert("RGB").crop((0, step, 1440, vh))
                ib = Image.open(p).convert("RGB").crop((0, 0, 1440, vh - step))
                if ia.size == ib.size:
                    hist = ImageChops.difference(ia, ib).convert("L").histogram()
                    out["overlap_diffs"].append(round(100.0 * sum(hist[12:]) / (ia.size[0] * ia.size[1]), 3))
            # pinned composition state
            if handle:
                try:
                    hp = ev_path(f"walk-{site}-{label}-{y}-sticky.jpg")
                    handle.as_element().screenshot(path=hp)
                    out["positions"].append(
                        {"y": y, "sticky_shot": hp})
                except Exception as e:
                    out["positions"].append({"y": y, "sticky_err": str(e)[:80]})
            else:
                out["positions"].append({"y": y})
            prev_path = p
            y += step
        # diff the pinned composition start vs end
        shots = [q.get("sticky_shot") for q in out["positions"] if q.get("sticky_shot")]
        for i in range(len(shots) - 1):
            out["sticky_content_diffs"].append(diff_pct(shots[i], shots[i + 1]))
        ctx.close()
        return out
    except Exception as e:
        ctx.close()
        out["error"] = str(e)[:200]
        return out


def main():
    results = {"probes": [], "walks": []}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for site, label, route, y in SCROLL_PROBES:
            ctx = new_context(browser, "1440x900")
            page = ctx.new_page()
            try:
                goto(page, site, route)
                r = scroll_probe(page, site, label, route, y)
                results["probes"].append(r)
                print(f"OK {site} {label}: drift={r['drift_pct_at_y']} "
                      f"ovl={r['overlap_band_pct']} excess={r['scroll_excess']}")
            except Exception as e:
                print(f"ERR {site} {label}: {e}")
            ctx.close()
        for site, label, route, y0, y1, step in TRACK_WALKS:
            r = track_walk(browser, site, label, route, y0, y1, step)
            results["walks"].append(r)
            print(f"WALK {site} {label}: overlap={r.get('overlap_diffs')} "
                  f"sticky_diff={r.get('sticky_content_diffs')}")
        browser.close()
    dump("scroll-probes.json", results)


if __name__ == "__main__":
    main()
