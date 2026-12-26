"""A2 — visual evidence of the DUPLICATED FOOTER on Harch homepage.

app/layout.tsx renders <Footer/> after </main> AND app/page.tsx renders
<Footer/> inside div.bg-night — two stacked footers on the live homepage
(mobile +1821px, ~68% of the +2651px mobile excess). Captures viewport
shots at the footer1/footer2 boundary on mobile and desktop, plus a DOM
count JSON.

Usage: python3 qa/chantier142/scripts/a2_footer_dupe.py
"""
import json, sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a2_common import SITES, ev_path
from playwright.sync_api import sync_playwright


def main():
    out = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for vp_name, w, h, mob in (("390x844", 390, 844, True),
                                   ("1440x900", 1440, 900, False)):
            ctx = browser.new_context(
                viewport={"width": w, "height": h}, device_scale_factor=2,
                is_mobile=mob, has_touch=mob,
                user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X)"
                            if mob else
                            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"))
            page = ctx.new_page()
            page.goto(SITES["harch"] + "/", wait_until="domcontentloaded",
                      timeout=60000)
            page.wait_for_timeout(2500)
            total = page.evaluate("document.documentElement.scrollHeight")
            page.evaluate(f"window.scrollTo(0, {total})")
            page.wait_for_timeout(600)
            info = page.evaluate("""() => {
              const fs = [...document.querySelectorAll('footer')];
              return {count: fs.length, docH: document.documentElement.scrollHeight,
                      footers: fs.map(f => {
                        const r = f.getBoundingClientRect();
                        return {y: Math.round(r.y + scrollY),
                                h: Math.round(r.height),
                                links: f.querySelectorAll('a').length,
                                words: (f.textContent||'').trim().split(/\\s+/).length};
                      })};
            }""")
            out[vp_name] = info
            # boundary shot: first footer's content repeated — scroll to
            # start of footer #2 to show the same nav again
            f2y = info["footers"][-1]["y"] if info["count"] > 1 else 0
            page.evaluate(f"window.scrollTo(0, {f2y - 60})")
            page.wait_for_timeout(400)
            page.screenshot(path=ev_path(
                f"a2-harch-home-{vp_name}-footer-dupe-boundary.png"))
            # footer #1 same-content shot
            f1y = info["footers"][0]["y"]
            page.evaluate(f"window.scrollTo(0, {f1y - 60})")
            page.wait_for_timeout(400)
            page.screenshot(path=ev_path(
                f"a2-harch-home-{vp_name}-footer1-content.png"))
            print(vp_name, json.dumps(info))
            ctx.close()
        browser.close()
    json.dump(out, open(ev_path("a2-footer-dupe.json"), "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
