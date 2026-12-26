"""CHALLENGE 4 — console/page errors on / plus 5 interior routes."""
import json
import sys

sys.path.insert(0, "qa/chantier142/scripts")
from ch_common import BASE, save  # noqa: E402

from playwright.sync_api import sync_playwright  # noqa: E402

ROUTES = ["/", "/how-it-works", "/solutions/enterprise", "/writing",
          "/platform", "/about"]


def main():
    out = {"routes": {}}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for vw, vh, tag in [(1440, 900, "d"), (390, 844, "m")]:
            ctx = browser.new_context(viewport={"width": vw, "height": vh})
            pg = ctx.new_page()
            for r in ROUTES:
                errs, reqs = [], []
                pg.on("pageerror", lambda e: errs.append("PAGEERR:" + str(e)[:140]))
                pg.on("console", lambda m: errs.append("CONSOLE:" + m.text[:140]) if m.type == "error" else None)
                pg.on("response", lambda resp: reqs.append((resp.status, resp.url[-70:])) if resp.status >= 400 else None)
                try:
                    pg.goto(BASE + r, wait_until="domcontentloaded", timeout=60000)
                    pg.wait_for_timeout(2200)
                    pg.evaluate("window.scrollTo(0, 1200)")
                    pg.wait_for_timeout(600)
                except Exception as e:
                    errs.append("NAV:" + repr(e)[:100])
                key = f"{r}@{tag}"
                out["routes"][key] = {"errors": errs[:6], "badResponses": reqs[:6]}
            ctx.close()
        browser.close()
    save("ch_errors.json", out)
    print(json.dumps(out, indent=1)[:3000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
