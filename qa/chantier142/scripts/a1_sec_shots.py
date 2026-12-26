"""A1 fix pass — section element shots at 1440x900 for both homepages."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from a1_common import SITES, ev_path, slow_scroll_to_bottom

def sec_shots(site, route="/"):
    slug = (route.replace('/', '_').strip('_') or 'home')
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        page.goto(SITES[site] + route, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(2000)
        slow_scroll_to_bottom(page)
        page.evaluate("window.scrollTo(0,0)")
        page.wait_for_timeout(800)
        root = page.evaluate_handle("document.querySelector('main') || document.body")
        idxs = page.evaluate("""
        () => {
          const root = document.querySelector('main') || document.body;
          const cands = [...root.querySelectorAll('section, header[class*=hero], footer')];
          const out = [];
          cands.forEach((el, i) => {
            const r = el.getBoundingClientRect();
            if (r.height >= 160) out.push(i);
          });
          return out;
        }""")
        for i in idxs:
            el = page.evaluate_handle(
                "([root, i]) => [...root.querySelectorAll('section, header[class*=hero], footer')][i]",
                [root, i])
            try:
                el.scroll_into_view_if_needed()
                page.wait_for_timeout(400)
                el.screenshot(path=ev_path(f"home-{site}-{slug}-1440x900-sec{i}.png"))
                print(f"shot {site} sec{i}")
            except Exception as e:
                print(f"skip {site} sec{i}: {e}")
        ctx.close(); b.close()

if __name__ == "__main__":
    for site in ["trident", "harch"]:
        sec_shots(site)
    print("sec shots done")
