"""B3 pointer-responsive probes + extra reference timed probes.

Pointer: at a fixed scroll, mouse.move along a path, capture after each move,
diff vs the pre-move base. Any sustained diff above the autonomous drift
level = pointer-responsive object. Targets: both home heroes (field/chips),
Trident kill-chain stage + runs step buttons, Harch runs accordion rows +
kill-chain stepper tabs.

Extra timed probes (reference family): trident /solutions/enterprise hero
canvas + /products/white-box-pentest operating loop.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b3_common import ev_path, dump, new_context, goto, diff_pct
from b3_timed_frames import timed_probe
from playwright.sync_api import sync_playwright


def pointer_probe(page, site, label, moves, dwell=350):
    """moves: list of (x, y). Captures base + after each move; returns diffs."""
    base = ev_path(f"ptr-{site}-{label}-base.jpg")
    page.screenshot(path=base, type="jpeg", quality=85)
    page.wait_for_timeout(1200)
    base2 = ev_path(f"ptr-{site}-{label}-base2.jpg")
    page.screenshot(path=base2, type="jpeg", quality=85)
    drift = diff_pct(base, base2)
    diffs = {"drift_pct": drift, "moves": []}
    page.mouse.move(0, 0)
    for (x, y) in moves:
        page.mouse.move(x, y)
        page.wait_for_timeout(dwell)
        p = ev_path(f"ptr-{site}-{label}-{x}-{y}.jpg")
        page.screenshot(path=p, type="jpeg", quality=85)
        d = diff_pct(base2, p)
        diffs["moves"].append({"at": [x, y], "diff_pct": d,
                               "net": round(d - drift, 3)})
    return diffs


def main():
    out = {"pointer": [], "extra_timed": []}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        ctx = new_context(browser, "1440x900")

        # --- home heroes, both sites ---
        for site in ["trident", "harch"]:
            page = ctx.new_page()
            goto(page, site, "/")
            r = pointer_probe(page, site, "hero",
                              [(360, 450), (720, 450), (1080, 450),
                               (720, 200), (720, 700), (200, 800), (1240, 300)])
            r["site"] = site
            out["pointer"].append(r)
            print(f"PTR {site} hero: drift={r['drift_pct']} "
                  f"nets={[m['net'] for m in r['moves']]}")

        # --- trident kill-chain stage hover ---
        page = ctx.new_page()
        goto(page, "trident", "/")
        page.evaluate("window.scrollTo(0, 2500)")
        page.wait_for_timeout(900)
        r = pointer_probe(page, "trident", "killchain-stage",
                           [(300, 500), (720, 500), (1100, 500), (720, 640)])
        out["pointer"].append(r)
        print(f"PTR trident killchain: nets={[m['net'] for m in r['moves']]}")

        # --- trident runs: hover the step buttons in the sticky column ---
        page = ctx.new_page()
        goto(page, "trident", "/")
        page.evaluate("window.scrollTo(0, 4200)")
        page.wait_for_timeout(900)
        # buttons inside the sticky composition (right column ol of steps)
        n = page.evaluate("""
          () => { const els = [...document.querySelectorAll('main button, main [role=button], main li[class*=step], main ol li')];
                  return els.length; }""")
        boxes = page.evaluate("""
          () => { const out = [];
            for (const el of document.querySelectorAll('main button, main ol li')) {
              const r = el.getBoundingClientRect();
              if (r.width>60 && r.height>30 && r.top>60 && r.top<860 && r.left>700)
                out.push([Math.round(r.x + r.width/2), Math.round(r.y + r.height/2)]);
            }
            return out.slice(0,4); }""")
        print("trident runs step buttons found:", boxes, "(count)", n)
        if boxes:
            r = pointer_probe(page, "trident", "runs-steps", boxes)
            out["pointer"].append(r)
            print(f"PTR trident runs steps: nets={[m['net'] for m in r['moves']]}")

        # --- harch: hover runs accordion rows + killchain stepper tabs ---
        page = ctx.new_page()
        goto(page, "harch", "/")
        page.evaluate("window.scrollTo(0, 4350)")
        page.wait_for_timeout(900)
        boxes = page.evaluate("""
          () => { const out = [];
            for (const el of document.querySelectorAll('main button')) {
              const r = el.getBoundingClientRect();
              if (r.width>200 && r.height>40 && r.top>60 && r.top<860 && r.left<700)
                out.push([Math.round(r.x + r.width/2), Math.round(r.y + r.height/2)]);
            }
            return out.slice(0,4); }""")
        print("harch runs rows found:", boxes)
        if boxes:
            r = pointer_probe(page, "harch", "runs-rows", boxes)
            out["pointer"].append(r)
            print(f"PTR harch runs rows: nets={[m['net'] for m in r['moves']]}")

        page = ctx.new_page()
        goto(page, "harch", "/")
        page.evaluate("window.scrollTo(0, 2700)")
        page.wait_for_timeout(900)
        boxes = page.evaluate("""
          () => { const out = [];
            for (const el of document.querySelectorAll('main button')) {
              const r = el.getBoundingClientRect();
              if (r.width>120 && r.width<420 && r.height>40 && r.top>60 && r.top<860)
                out.push([Math.round(r.x + r.width/2), Math.round(r.y + r.height/2)]);
            }
            return out.slice(0,4); }""")
        print("harch killchain tabs found:", boxes)
        if boxes:
            r = pointer_probe(page, "harch", "killchain-tabs", boxes)
            out["pointer"].append(r)
            print(f"PTR harch killchain tabs: nets={[m['net'] for m in r['moves']]}")
        ctx.close()

        # --- extra timed probes on the reference family ---
        ctx = new_context(browser, "1440x900")
        page = ctx.new_page()
        for site, label, route, y in [
            ("trident", "t-sol-hero", "/solutions/enterprise", 120),
            ("trident", "t-wb-loop", "/products/white-box-pentest", 1750),
            ("trident", "t-integrations", "/integrations", 700),
        ]:
            try:
                goto(page, site, route)
                r = timed_probe(page, site, label, route, y)
                out["extra_timed"].append(r)
                print(f"OK {site} {label}: 6s={r['autonomous_pct_6s']} "
                      f"bands={r['bands_pct_6s']}")
            except Exception as e:
                print(f"ERR {site} {label}: {e}")
        ctx.close()
        browser.close()

    dump("pointer-probes.json", out)


if __name__ == "__main__":
    main()
