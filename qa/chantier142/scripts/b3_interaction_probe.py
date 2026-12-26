"""B3 click-driven motion probe (interaction storytelling).

Finds pointer-cursor elements inside a target viewport region, clicks each,
captures before/after (700ms settle), diffs. Detects state-change motion on
interaction (Trident kill-chain stage nodes, runs step buttons, Harch rows).
Distinguishes one-shot state changes (click) from continuous loops.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b3_common import ev_path, dump, new_context, goto, diff_pct
from playwright.sync_api import sync_playwright


def clickable_in_region(page, x0, x1, y0=60, y1=860, limit=4):
    return page.evaluate("""
      ([x0, x1, y0, y1]) => {
        const out = [];
        for (const el of document.querySelectorAll('main *')) {
          const cs = getComputedStyle(el);
          if (cs.cursor !== 'pointer') continue;
          if (cs.pointerEvents === 'none') continue;
          const r = el.getBoundingClientRect();
          if (r.width < 24 || r.height < 14) continue;
          if (r.left < x0 || r.left > x1 || r.top < y0 || r.top > y1) continue;
          out.push([Math.round(r.x + Math.min(r.width/2, 60)),
                    Math.round(r.y + r.height/2)]);
          if (out.length > 40) break;
        }
        return out;
      }""", [x0, x1, y0, y1])


def click_probe(page, site, label, points, region=None):
    res = {"site": site, "label": label, "clicks": []}
    for (i, (x, y)) in enumerate(points[:4]):
        pre = ev_path(f"clk-{site}-{label}-{i}-pre.jpg")
        page.screenshot(path=pre, type="jpeg", quality=85)
        page.wait_for_timeout(1200)
        pre2 = ev_path(f"clk-{site}-{label}-{i}-pre2.jpg")
        page.screenshot(path=pre2, type="jpeg", quality=85)
        drift = diff_pct(pre, pre2)
        try:
            page.mouse.click(x, y)
            page.wait_for_timeout(700)
            post = ev_path(f"clk-{site}-{label}-{i}-post.jpg")
            page.screenshot(path=post, type="jpeg", quality=85)
            d = diff_pct(pre2, post)
            res["clicks"].append({"at": [x, y], "drift_pct": drift,
                                  "after_click_pct": d,
                                  "net": round(d - drift, 3)})
        except Exception as e:
            res["clicks"].append({"at": [x, y], "err": str(e)[:80]})
    return res


def main():
    out = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        ctx = new_context(browser, "1440x900")

        # trident kill-chain stage: click nodes in the 1440x640 stage
        page = ctx.new_page()
        goto(page, "trident", "/")
        page.evaluate("window.scrollTo(0, 2600)")
        page.wait_for_timeout(900)
        pts = clickable_in_region(page, 0, 1440)
        print("trident killchain clickable:", pts[:6])
        if pts:
            r = click_probe(page, "trident", "killchain-stage", pts)
            out.append(r)
            print("trident killchain clicks:",
                  [(c.get("net"), c.get("drift_pct")) for c in r["clicks"]])

        # trident runs: step buttons in sticky composition (right half)
        page.evaluate("window.scrollTo(0, 4200)")
        page.wait_for_timeout(900)
        pts = clickable_in_region(page, 700, 1440)
        print("trident runs clickable:", pts[:6])
        if pts:
            r = click_probe(page, "trident", "runs-steps", pts)
            out.append(r)
            print("trident runs clicks:",
                  [(c.get("net"), c.get("drift_pct")) for c in r["clicks"]])

        # harch runs: click row 02 (pins), then hover the other rows
        page = ctx.new_page()
        goto(page, "harch", "/")
        page.evaluate("window.scrollTo(0, 4350)")
        page.wait_for_timeout(900)
        pts = clickable_in_region(page, 0, 700)
        print("harch runs clickable:", pts[:6])
        if pts:
            r = click_probe(page, "harch", "runs-rows", pts)
            out.append(r)
            print("harch runs clicks:",
                  [(c.get("net"), c.get("drift_pct")) for c in r["clicks"]])
        ctx.close()
        browser.close()
    dump("click-probes.json", out)


if __name__ == "__main__":
    main()
