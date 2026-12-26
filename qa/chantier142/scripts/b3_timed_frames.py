"""B3 timed multi-frame captures — WHAT moves, HOW MUCH, WHEN at FIXED scroll.

For each probe (site, route, scroll-y): settle, then 6 frames at 1.2s spacing
over 6s. Diffs: frame5-vs-frame0 (full viewport + 3 horizontal bands) =
AUTONOMOUS motion intensity while the page is parked. All probes that share
a route are measured inside ONE page load (scroll only, no reload).
"""

import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b3_common import ev_path, dump, new_context, goto
from playwright.sync_api import sync_playwright

# (label, route, scroll_y)
PROBES = {
    "trident": [
        ("t-hero", "/", 0),
        ("t-killchain", "/", 2500),
        ("t-runs-a", "/", 3900),
        ("t-runs-b", "/", 4500),
        ("t-runs-c", "/", 5200),
        ("t-notes", "/", 6350),
        ("t-standards", "/", 7250),
        ("t-hiw-a", "/how-it-works", 900),
        ("t-hiw-b", "/how-it-works", 2200),
        ("t-hiw-c", "/how-it-works", 3600),
        ("t-bb-diagram", "/products/black-box-pentest", 1700),
    ],
    "harch": [
        ("h-hero", "/", 0),
        ("h-killchain", "/", 2700),
        ("h-runs-a", "/", 4350),
        ("h-runs-b", "/", 4900),
        ("h-notes", "/", 5750),
        ("h-hiw-a", "/how-it-works", 900),
        ("h-hiw-b", "/how-it-works", 2200),
        ("h-hiw-c", "/how-it-works", 3900),
        ("h-sol-hero", "/solutions/startups", 150),
        ("h-platform-4ways", "/platform", 1150),
        ("h-security-night", "/security", 2950),
    ],
}

MOBILE_PROBES = {
    "trident": [
        ("t-hero-m", "/", 0),
        ("t-killchain-m", "/", 3150),
        ("t-runs-m", "/", 4750),
    ],
    "harch": [
        ("h-hero-m", "/", 0),
        ("h-killchain-m", "/", 3600),
        ("h-runs-m", "/", 5500),
        ("h-sol-hero-m", "/solutions/startups", 150),
    ],
}

REDUCED_PROBES = [
    ("harch", "h-hero-rm", "/", 0),
    ("harch", "h-killchain-rm", "/", 2700),
    ("harch", "h-runs-rm", "/", 4350),
    ("trident", "t-hero-rm", "/", 0),
    ("trident", "t-runs-rm", "/", 4200),
]

FRAMES = 6
GAP = 1200  # ms between frames


def timed_probe(page, site, label, route, y):
    page.evaluate(f"window.scrollTo(0, {y})")
    page.wait_for_timeout(900)  # let reveals settle at this position
    paths = []
    for i in range(FRAMES):
        p = ev_path(f"time-{site}-{label}-f{i}.jpg")
        page.screenshot(path=p, type="jpeg", quality=85)
        paths.append(p)
        if i < FRAMES - 1:
            page.wait_for_timeout(GAP)
    from b3_common import diff_pct, diff_regions
    full = diff_pct(paths[0], paths[-1])
    bands = diff_regions(paths[0], paths[-1], bands=3)
    adj = []
    for i in range(FRAMES - 1):
        adj.append(diff_pct(paths[i], paths[i + 1]))
    return {
        "site": site, "route": route, "scroll_y": y, "label": label,
        "autonomous_pct_6s": full, "bands_pct_6s": bands,
        "adjacent_pct": adj, "frames": paths,
    }


def run_site(browser, site, probes, vp):
    results = []
    ctx = new_context(browser, vp)
    page = ctx.new_page()
    by_route = {}
    for label, route, y in probes:
        by_route.setdefault(route, []).append((label, y))
    for route, items in by_route.items():
        try:
            goto(page, site, route)
            for label, y in items:
                try:
                    r = timed_probe(page, site, label, route, y)
                    results.append(r)
                    print(f"OK {site} {label} @{vp}: 6s={r['autonomous_pct_6s']}% "
                          f"bands={r['bands_pct_6s']}")
                except Exception as e:
                    print(f"ERR probe {site} {label}: {e}")
        except Exception as e:
            print(f"ERR route {site} {route}: {e}")
    ctx.close()
    return results


def main():
    all_results = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for site, probes in PROBES.items():
            all_results[f"{site}-1440x900"] = run_site(browser, site, probes, "1440x900")
        for site, probes in MOBILE_PROBES.items():
            all_results[f"{site}-390x844"] = run_site(browser, site, probes, "390x844")

        # reduced-motion verification: content visible + motion ~0
        rm_results = []
        ctx = new_context(browser, "1440x900", reduced_motion="reduce")
        page = ctx.new_page()
        for site, label, route, y in REDUCED_PROBES:
            try:
                goto(page, site, route)
                r = timed_probe(page, site, label, route, y)
                # sanity: not a blank/near-empty frame — mean luminance
                from PIL import Image
                im = Image.open(r["frames"][0]).convert("L")
                hist = im.histogram()
                total = sum(hist)
                dark = sum(hist[:8]) / total
                r["dark_pixel_ratio"] = round(dark, 3)
                rm_results.append(r)
                print(f"OK-RM {site} {label}: 6s={r['autonomous_pct_6s']}% "
                      f"dark={r['dark_pixel_ratio']}")
            except Exception as e:
                print(f"ERR-RM {site} {label}: {e}")
        ctx.close()
        all_results["reduced-motion-1440x900"] = rm_results
        browser.close()

    dump("timed-frames.json", all_results)
    print("WROTE timed-frames.json")


if __name__ == "__main__":
    main()
