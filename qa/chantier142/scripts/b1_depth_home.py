"""B1 homepage depth inventory — both sites, 3 desktop viewports.

For each named homepage section (hero, ways-in, kill-chain, runs, notes,
standards, cta): computed-style depth inventory (shadows, gradients, filters,
transforms, z-planes, animations, surface tones, border tones) after full
scroll reveal. Evidence JSON per site x viewport; section PNGs at 1440x900.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from b1_common import (SITES, DESKTOP_VIEWPORTS, ev_path, slow_scroll_to_bottom,
                       depth_inventory, section_shot)

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    results = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for site in (["trident", "harch"] if which in ("all",) else [which]):
            for vp_name, w, h in DESKTOP_VIEWPORTS:
                ctx = browser.new_context(viewport={"width": w, "height": h},
                                          device_scale_factor=1)
                page = ctx.new_page()
                try:
                    page.goto(SITES[site] + "/", wait_until="networkidle",
                              timeout=60000)
                    page.wait_for_timeout(2500)
                    doc_h = slow_scroll_to_bottom(page)
                    page.evaluate("window.scrollTo(0, 0)")
                    page.wait_for_timeout(900)
                    inv = depth_inventory(page, site)
                    inv["_meta"] = {"vp": vp_name, "docH": doc_h}
                    results[f"{site}-{vp_name}"] = inv
                    json.dump(inv, open(ev_path(
                        f"b1depth-{site}-home-{vp_name}.json"), "w"), indent=1)
                    if vp_name == "1440x900":
                        for name, i in [("hero", 0), ("kill-chain", 2),
                                         ("runs", 3), ("notes", 4),
                                         ("standards", 5), ("cta", 6)]:
                            section_shot(page, site, name, i, vp_name)
                    # compact print
                    for name, d in inv.items():
                        if name == "_meta" or not isinstance(d, dict):
                            continue
                        s = d.get("stats", {})
                        print(f"{site} {vp_name} {name}: els={s.get('els')} "
                              f"shadowVis={s.get('boxShadowVisible')} "
                              f"grad={s.get('gradient')} "
                              f"filter={s.get('filter')} transform={s.get('transform')} "
                              f"z+={s.get('zIndexPos')} z-={s.get('zIndexNeg')} "
                              f"anim={s.get('animation')} svg={s.get('svg')} "
                              f"canvas={s.get('canvas')} abs={s.get('absEls')}")
                except Exception as e:
                    print(f"ERR {site} {vp_name}: {e}")
                ctx.close()
        browser.close()
    json.dump(results, open(ev_path("b1depth-home-summary.json"), "w"),
              indent=1, default=str)
    print("b1 depth home done")
