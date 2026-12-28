#!/usr/bin/env python3
"""Retake the two mis-framed captures for chantier 178 (the VLM refutation
discipline: fix the CAPTURE, not the page, when the DOM QA already passed)."""
from playwright.sync_api import sync_playwright

BASE = "http://localhost:3111"
OUT = "/home/z/my-project/harch-security/qa/chantier178"

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1600, "height": 1000})
    page = ctx.new_page()

    # 1 — article top: fresh load, capture from the very top (kicker+title+dek+TL;DR)
    page.goto(BASE + "/blog/what-a-pentest-costs", wait_until="networkidle")
    page.wait_for_timeout(1500)
    page.add_style_tag(content="html{scroll-behavior:auto !important}")
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(800)
    # capture through the TL;DR banner: use the banner's own box
    banner = page.locator("text=TL;DR;").first
    if banner.count():
        banner.scroll_into_view_if_needed()
        page.wait_for_timeout(600)
    page.screenshot(path=f"{OUT}/d-article-top.png", clip=None)

    # 2 — blog index: scroll to the article card, capture around it
    page.goto(BASE + "/blog", wait_until="networkidle")
    page.wait_for_timeout(1200)
    card = page.locator("a", has_text="What a penetration test costs").first
    card.scroll_into_view_if_needed()
    page.wait_for_timeout(900)
    # frame the grid: capture a region centered on the card
    box = card.bounding_box()
    page.screenshot(path=f"{OUT}/blog-index.png")
    b.close()
    print("retaken: d-article-top.png, blog-index.png")
