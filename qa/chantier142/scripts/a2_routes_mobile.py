"""A2 — secondary-route mobile sweep at 390 (composition ledger only).

Harch estate: solutions, platform, how-it-works, writing, guides, about,
contact, legal/terms. Reference: products hub + black-box + white-box
product pages, how-it-works, blog, resources, about, solutions sample.
Each route: initial + mid screenshots, section ledger, docH.

Usage: python3 qa/chantier142/scripts/a2_routes_mobile.py
"""
import json, sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a2_common import SITES, VIEWPORTS, new_context, capture_route, ev_path
from playwright.sync_api import sync_playwright

ROUTES = {
    "harch": ["/solutions", "/platform", "/how-it-works", "/writing",
              "/guides", "/about", "/contact", "/legal/terms"],
    "trident": ["/products", "/products/black-box-pentest",
                "/products/white-box-pentest", "/how-it-works", "/blog",
                "/resources", "/about", "/solutions/enterprise"],
}


def main():
    vp = VIEWPORTS[0]  # 390x844 mobile touch
    res = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        ctx = new_context(browser, vp)
        page = ctx.new_page()
        for site, routes in ROUTES.items():
            for route in routes:
                try:
                    r = capture_route(page, site, route, vp, tag="a2",
                                      shots=False)
                    res[f"{site}{route}"] = {
                        "docH": r["docH"],
                        "sections": [
                            {k: s.get(k) for k in
                             ("n", "tag", "id", "cls", "y", "h", "w",
                              "padT", "padB", "heading", "words", "nodes")}
                            for s in r["sections"]]}
                    print(f"OK {site} {route} docH={r['docH']} "
                          f"secs={len(r['sections'])}")
                except Exception as e:
                    print(f"ERR {site} {route}: {e}")
        ctx.close()
        browser.close()
    json.dump(res, open(ev_path("a2-routes-mobile-390.json"), "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
