"""B3 locator pass — find live section offsets on both sites (desktop+mobile)
so the timed-frame probes sit on the SAME story beats."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b3_common import goto, dump, SITES
from playwright.sync_api import sync_playwright

ROUTES = {
    "trident": ["/", "/how-it-works", "/products/black-box-pentest"],
    "harch": ["/", "/how-it-works", "/solutions/startups", "/platform", "/security"],
}

with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
    for site, routes in ROUTES.items():
        for vp in ["1440x900", "390x844"]:
            from b3_common import new_context
            ctx = new_context(browser, vp)
            page = ctx.new_page()
            for route in routes:
                try:
                    goto(page, site, route)
                    page.evaluate("window.scrollTo(0,0)")
                    page.wait_for_timeout(400)
                    import json
                    from b3_common import heading_map
                    hmap = heading_map(page)
                    doc = page.evaluate("document.documentElement.scrollHeight")
                    dump(f"locate-{site}-{route.replace('/','_').strip('_') or 'home'}-{vp}.json",
                         {"docH": doc, "headings": hmap})
                    print(f"== {site} {route} @{vp} docH={doc}")
                    for h in hmap[:24]:
                        print(f"   {h['tag']:9s} y={h['y']:6d} h={h['h']:5d} {h['text'][:60]}")
                except Exception as e:
                    print(f"ERR {site} {route} @{vp}: {e}")
            ctx.close()
    browser.close()
