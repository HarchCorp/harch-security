#!/usr/bin/env python3
"""Chantier 177 — browser QA for the read-further lattice.
Pages: /products/black-box-pentest, /products/white-box-pentest,
/products/web-app-pentesting. Checks (tolerance 0): console errors/pageerrors;
mobile 390 horizontal spill; the read-further band present with exactly 3
article cards whose hrefs answer 200; the old generic 'Field guides' strip
gone from black-box/white-box; card kicker is the article category; band
position after the FAQ block on web-app. Output: qa/chantier177/browser.json
+ captures."""
import json, os
from playwright.sync_api import sync_playwright

BASE = "http://localhost:3111"
OUT = "/home/z/my-project/harch-security/qa/chantier177"
os.makedirs(OUT, exist_ok=True)

PAGES = {
    "/products/black-box-pentest": {
        "slug": "bb",
        "cards": [
            "/blog/black-box-white-box-grey-box",
            "/blog/anatomy-of-an-idor",
            "/blog/the-severity-argued",
        ],
        "old_strip": "Field guides",
    },
    "/products/white-box-pentest": {
        "slug": "wb",
        "cards": [
            "/blog/black-box-white-box-grey-box",
            "/resources/source-code-assisted-pentest",
            "/blog/dependency-confusion",
        ],
        "old_strip": "Field guides",
    },
    "/products/web-app-pentesting": {
        "slug": "wa",
        "cards": [
            "/blog/anatomy-of-an-idor",
            "/blog/ssrf-the-door-to-your-cloud",
            "/blog/what-a-pentest-report-must-contain",
        ],
        "old_strip": None,
    },
}

results = {"errors": [], "checks": []}

def check(name, ok, detail=""):
    results["checks"].append({"name": name, "ok": ok, "detail": detail})
    print(f"{'OK  ' if ok else 'FAIL'} · {name}" + (f" — {detail}" if detail and not ok else ""))

with sync_playwright() as p:
    browser = p.chromium.launch()

    for route, spec in PAGES.items():
        slug = spec["slug"]

        # -- mobile 390: zero console errors + zero horizontal spill --
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        page = ctx.new_page()
        errs = []
        page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.goto(BASE + route, wait_until="networkidle")
        page.wait_for_timeout(1200)
        spill = page.evaluate(
            "() => Math.max(document.documentElement.scrollWidth, document.body.scrollWidth) - document.documentElement.clientWidth"
        )
        check(f"{slug} · mobile 390 · 0 console error", len(errs) == 0, "; ".join(errs[:3]))
        check(f"{slug} · mobile 390 · 0px horizontal spill", spill == 0, f"{spill}px")
        # scroll to the read-further band and capture it (mobile)
        band = page.locator("section", has_text="Read further").last
        if band.count() > 0:
            band.scroll_into_view_if_needed()
            page.wait_for_timeout(900)  # let Reveal settle (the 170 lesson)
            band.screenshot(path=f"{OUT}/m-{slug}-band.png")
        ctx.close()

        # -- desktop 1600 --
        ctx = browser.new_context(viewport={"width": 1600, "height": 900})
        page = ctx.new_page()
        errs = []
        page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.goto(BASE + route, wait_until="networkidle")
        page.wait_for_timeout(1200)
        check(f"{slug} · desktop · 0 console error", len(errs) == 0, "; ".join(errs[:3]))
        page.add_style_tag(content="html{scroll-behavior:auto !important}")

        # the read-further section exists, exactly once
        bands = page.locator("section", has_text="Read further")
        check(f"{slug} · read-further band present", bands.count() == 1, f"{bands.count()} sections")

        # the old generic strip is gone (black-box/white-box only)
        if spec["old_strip"]:
            body_text = page.locator("body").inner_text()
            gone = "Read the field guides." not in body_text
            check(f"{slug} · old generic 'Field guides' strip gone", gone)

        # the three cards: hrefs present in the band, exactly 3 teasers
        hrefs = page.eval_on_selector_all(
            "section:has-text('Read further') a[href^='/blog/'], section:has-text('Read further') a[href^='/resources/']",
            "els => els.map(e => e.getAttribute('href'))",
        )
        got = [h for h in hrefs if h in spec["cards"]]
        check(
            f"{slug} · the 3 essay cards present",
            sorted(set(got)) == sorted(set(spec["cards"])),
            f"got {sorted(set(got))}",
        )
        check(f"{slug} · exactly 3 cards (no leftovers)", len(hrefs) == 3, f"{len(hrefs)} links")

        # card kicker is the article category, not 'Field guide ·'
        kick = page.eval_on_selector_all(
            "section:has-text('Read further') .kicker",
            "els => els.map(e => e.textContent.trim())",
        )
        no_field_guide = not any("Field guide" in k for k in kick)
        check(f"{slug} · card kickers are article categories", no_field_guide, "; ".join(kick[:6]))

        # the band's hrefs answer 200
        for href in spec["cards"]:
            r = page.request.get(BASE + href)
            check(f"{slug} · {href} answers 200", r.status == 200, f"{r.status}")

        # desktop capture of the band
        band = page.locator("section", has_text="Read further").last
        if band.count() > 0:
            band.scroll_into_view_if_needed()
            page.wait_for_timeout(900)
            band.screenshot(path=f"{OUT}/d-{slug}-band.png")

        # web-app: the band sits after the FAQ block
        if slug == "wa":
            order = page.evaluate(
                """() => {
                  const faq = [...document.querySelectorAll('section')].find(s => s.textContent.includes('The honest answers.'));
                  const band = [...document.querySelectorAll('section')].find(s => s.textContent.includes('Read further'));
                  if (!faq || !band) return 'missing';
                  return faq.compareDocumentPosition(band) & Node.DOCUMENT_POSITION_FOLLOWING ? 'after' : 'before';
                }"""
            )
            check("wa · read-further sits after the FAQ block", order == "after", order)

        ctx.close()

    browser.close()

passed = sum(1 for c in results["checks"] if c["ok"])
total = len(results["checks"])
print(f"\n{passed}/{total} checks passed")
with open(f"{OUT}/browser.json", "w") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
exit(0 if passed == total else 1)
