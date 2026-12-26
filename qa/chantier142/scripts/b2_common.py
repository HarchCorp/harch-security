"""Shared harness for B2 — mobile visual-DEPTH audit (chantier 142).

Real Playwright mobile sessions against the LIVE sites (390x844 dsf=2 and
320x568 touch, iPhone UA) — same context grammar as A2's harness so both
agents' numbers stay comparable. Evidence lands in
qa/chantier142/evidence/B2/ continuously.
"""
import json, os

from playwright.sync_api import sync_playwright

SITES = {
    "trident": "https://trident.security",
    "harch": "https://harchsecurity.tech",
}

VIEWPORTS = [
    ("390x844", 390, 844, True),
    ("320x568", 320, 568, True),
]

IPHONE_UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) "
             "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 "
             "Mobile/15E148 Safari/604.1")

HERE = os.path.dirname(os.path.abspath(__file__))
EVID = os.path.normpath(os.path.join(HERE, "..", "evidence", "B2"))


def ev_path(name):
    os.makedirs(EVID, exist_ok=True)
    return os.path.join(EVID, name)


def new_context(browser, vp, dsf=2):
    name, w, h, mob = vp
    kwargs = {"viewport": {"width": w, "height": h}, "device_scale_factor": dsf}
    if mob:
        kwargs.update({"is_mobile": True, "has_touch": True,
                        "user_agent": IPHONE_UA})
    return browser.new_context(**kwargs)


def slow_scroll_to_bottom(page, step=600, dwell=140):
    """Scroll in steps to fire reveal-on-intersection; stay at bottom."""
    total = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < total:
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(dwell)
        y += step
    page.evaluate(f"window.scrollTo(0, {total})")
    page.wait_for_timeout(500)
    return total


def slug(route):
    return (route.replace("/", "_").strip("_") or "home")


def scroll_to_top(page):
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(400)


def open_route(page, site, route):
    """goto + settle; returns nothing."""
    page.goto(SITES[site] + route, wait_until="domcontentloaded",
              timeout=60000)
    page.wait_for_timeout(2500)


def with_context(site, vps, fn):
    """fn(page, vp) per viewport; one browser, one context per vp."""
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        try:
            for vp in vps:
                ctx = new_context(browser, vp)
                page = ctx.new_page()
                fn(page, vp)
                ctx.close()
        finally:
            browser.close()
