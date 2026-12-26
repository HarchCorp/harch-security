"""Chantier 142 — verify C1-05 empirically: does the mega-menu dismiss?

Production probe: open the mega-menu by hover, then
  (a) press Escape -> does openMenu close?
  (b) move mouse out of the header -> does it close after grace?
"""
import json, sys, time

from playwright.sync_api import sync_playwright

OUT = "qa/chantier142/evidence/director/c1-05-verify.json"


def main():
    results = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        page.goto("https://harchsecurity.tech/", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(2500)
        # hover the Platform nav item
        link = page.locator("header nav a", has_text="Platform").first
        link.hover()
        page.wait_for_timeout(400)
        results["menu_open_after_hover"] = page.locator("header [aria-haspopup][aria-expanded='true']").count()
        # (a) Escape
        page.keyboard.press("Escape")
        page.wait_for_timeout(300)
        results["expanded_after_escape"] = page.locator("header [aria-haspopup][aria-expanded='true']").count()
        # reopen then (b) mouse out
        link.hover()
        page.wait_for_timeout(400)
        results["reopened"] = page.locator("header [aria-haspopup][aria-expanded='true']").count()
        page.mouse.move(400, 800)
        page.wait_for_timeout(500)
        results["expanded_after_mouseout"] = page.locator("header [aria-haspopup][aria-expanded='true']").count()
        browser.close()
    with open(OUT, "w") as fh:
        json.dump(results, fh, indent=1)
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    sys.exit(main())
