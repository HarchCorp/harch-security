#!/usr/bin/env python3
"""Chantier 178 — browser QA for the pricing article + the pentest band swap.
Checks (tolerance 0): console errors/pageerrors; mobile 390 spill; the market
table (7 rows, 3 columns, no overflow); the line-items table (6 rows); the 4
FAQ details; internal links 200; blog index card; sitemap + feed carry the
URL; the pentest band's third card is now the pricing essay (not lenses).
Output: qa/chantier178/browser.json + captures."""
import json, os, re
from playwright.sync_api import sync_playwright

BASE = "http://localhost:3111"
ART = "/blog/what-a-pentest-costs"
OUT = "/home/z/my-project/harch-security/qa/chantier178"
os.makedirs(OUT, exist_ok=True)

results = {"errors": [], "checks": []}

def check(name, ok, detail=""):
    results["checks"].append({"name": name, "ok": ok, "detail": detail})
    print(f"{'OK  ' if ok else 'FAIL'} · {name}" + (f" — {detail}" if detail and not ok else ""))

with sync_playwright() as p:
    browser = p.chromium.launch()

    # -- mobile 390 --
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    page = ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(BASE + ART, wait_until="networkidle")
    page.wait_for_timeout(1200)
    spill = page.evaluate(
        "() => Math.max(document.documentElement.scrollWidth, document.body.scrollWidth) - document.documentElement.clientWidth"
    )
    check("mobile 390 · 0 console error", len(errs) == 0, "; ".join(errs[:3]))
    check("mobile 390 · 0px horizontal spill", spill == 0, f"{spill}px")
    page.screenshot(path=f"{OUT}/m-article-top.png")
    page.evaluate("window.scrollTo(0, document.body.scrollHeight * 0.30)")
    page.wait_for_timeout(900)
    page.screenshot(path=f"{OUT}/m-article-table.png")
    ctx.close()

    # -- desktop 1600 --
    ctx = browser.new_context(viewport={"width": 1600, "height": 900})
    page = ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(BASE + ART, wait_until="networkidle")
    page.wait_for_timeout(1200)
    check("desktop · 0 console error", len(errs) == 0, "; ".join(errs[:3]))
    page.add_style_tag(content="html{scroll-behavior:auto !important}")

    # the market table: 3 columns, 7 body rows, no overflow
    tables = page.locator("table")
    mt = tables.nth(0)
    check("market table · 7 body rows", mt.locator("tbody tr").count() == 7, str(mt.locator("tbody tr").count()))
    check("market table · 3 header cells", mt.locator("thead th").count() == 3)
    txt = mt.inner_text()
    for needle in ["$4,000–$20,000+", "$30,000–$150,000+", "$10,000–$40,000", "$7,000–$35,000"]:
        check(f"market table · contains {needle}", needle in txt)
    box = mt.bounding_box()
    check("market table · no horizontal overflow", box is not None and box["x"] + box["width"] <= 1600.5, str(box))

    # the line-items table: 6 body rows, 3 columns
    lt = tables.nth(1)
    check("line-items table · 6 body rows", lt.locator("tbody tr").count() == 6, str(lt.locator("tbody tr").count()))
    check("line-items table · 3 header cells", lt.locator("thead th").count() == 3)

    # code-block/table overflow check at stable state (the 175/176 lesson)
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(400)
    over = page.evaluate(
        """() => {
          const vw = document.documentElement.clientWidth;
          let n = 0;
          document.querySelectorAll('main table, main pre, main code').forEach(el => {
            const r = el.getBoundingClientRect();
            if (r.right > vw + 1) n++;
          });
          return n;
        }"""
    )
    check("desktop · no table/code overflow", over == 0, f"{over} elements")

    # the ordered lists: TOC first, then 4 scattering reasons, then 5 questions
    ols = page.locator("main ol")
    check("toc rendered (6 sections)", ols.nth(0).locator("li").count() == 6)
    check("the 5x-apart list · 4 items", ols.nth(1).locator("li").count() == 4)
    check("the five questions · 5 items", ols.nth(2).locator("li").count() == 5)

    # FAQ: 4 details, operable
    faq = page.locator("details")
    check("faq · 4 details", faq.count() == 4, str(faq.count()))
    faq.first.click()
    page.wait_for_timeout(500)
    check("faq · first opens", faq.first.get_attribute("open") is not None)

    # internal links answer 200
    hrefs = page.eval_on_selector_all(
        "main a[href^='/']", "els => els.map(e => e.getAttribute('href'))"
    )
    uniq = sorted(set(hrefs))
    bad = []
    for h in uniq:
        r = page.request.get(BASE + h)
        if r.status != 200:
            bad.append(f"{h}→{r.status}")
    check(f"internal links · {len(uniq)} routes all 200", not bad, "; ".join(bad[:4]))

    # sources: the two guides, external
    srcs = page.eval_on_selector_all(
        "main a[href^='https://']", "els => els.map(e => e.getAttribute('href'))"
    )
    check("sources · invicti linked", any("invicti.com" in s for s in srcs))
    check("sources · firecompass linked", any("firecompass.com" in s for s in srcs))

    page.screenshot(path=f"{OUT}/d-article-top.png")
    mtable = page.locator("table").first
    mtable.scroll_into_view_if_needed()
    page.wait_for_timeout(700)
    page.screenshot(path=f"{OUT}/d-article-table.png")

    # -- blog index carries the card --
    page.goto(BASE + "/blog", wait_until="networkidle")
    page.wait_for_timeout(900)
    card = page.locator("a", has_text="What a penetration test costs")
    check("blog index · the article card present", card.count() >= 1)
    page.screenshot(path=f"{OUT}/blog-index.png")

    # -- sitemap + feed carry the URL --
    sm = page.request.get(BASE + "/sitemap.xml").text()
    check("sitemap · carries /blog/what-a-pentest-costs", "/blog/what-a-pentest-costs" in sm)
    feed = page.request.get(BASE + "/blog/feed.xml").text()
    check("feed · carries the article", "what-a-pentest-costs" in feed)

    # -- pentest band: third card is the pricing essay, lenses gone --
    page.goto(BASE + "/products/pentest", wait_until="networkidle")
    page.wait_for_timeout(900)
    band = page.locator("section", has_text="Read further").last
    btxt = band.inner_text() if band.count() else ""
    check("pentest band · pricing card present", "What a penetration test costs" in btxt)
    check("pentest band · report card kept", "The pentest report, section by section" in btxt)
    check("pentest band · severity card kept", "CVSS 3.1, leg by leg" in btxt)
    check("pentest band · lenses card moved out", "Black box, white box, grey box" not in btxt)
    hrefs2 = page.eval_on_selector_all(
        "section:has-text('Read further') a[href^='/blog/']", "els => els.map(e => e.getAttribute('href'))"
    )
    check("pentest band · pricing href wired", "/blog/what-a-pentest-costs" in hrefs2, str(hrefs2))

    ctx.close()
    browser.close()

passed = sum(1 for c in results["checks"] if c["ok"])
total = len(results["checks"])
print(f"\n{passed}/{total} checks passed")
with open(f"{OUT}/browser.json", "w") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
exit(0 if passed == total else 1)
