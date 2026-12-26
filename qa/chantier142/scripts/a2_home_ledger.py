"""A2 — mobile section-height LEDGER for both homepages.

Runs real mobile/touch contexts (390x844, 320x568 dsf=2; 768x1024 tablet)
against the LIVE https://trident.security/ and https://harchsecurity.tech/,
slow-scrolls to fire reveals, then records the top-level structural ledger
(section heights, paddings, internal child stacks, heading metrics,
node/word densities). Section element screenshots at 390 only.

Usage: python3 qa/chantier142/scripts/a2_home_ledger.py
"""
import json, sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
from a2_common import (SITES, VIEWPORTS, ev_path, new_context, capture_route,
                       slow_scroll_to_bottom, RAMP_JS)
from playwright.sync_api import sync_playwright


def main():
    results = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for site in ("trident", "harch"):
            for vp in VIEWPORTS:
                ctx = new_context(browser, vp)
                page = ctx.new_page()
                r = capture_route(page, site, "/", vp, tag="a2")
                results[f"{site}-{vp[0]}"] = r
                if vp[0] == "390x844":
                    ramp = page.evaluate(RAMP_JS)
                    json.dump(ramp, open(
                        ev_path(f"a2-{site}-home-390x844-ramp.json"), "w"),
                        indent=1)
                ctx.close()
        browser.close()
    json.dump(results, open(ev_path("a2-home-ledgers-raw.json"), "w"), indent=1)
    for k, v in results.items():
        print(f"{k}: docH={v['docH']} sections={len(v['sections'])} "
              f"hScroll={v.get('hScroll')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
