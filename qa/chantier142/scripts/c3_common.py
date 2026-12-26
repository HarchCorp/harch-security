"""Shared harness for AGENT C3 (forensic challenge audit, chantier 142).

C3 holds CHALLENGE AUTHORITY: every re-measurement here is an independent
instrument run on the live domains — not a re-read of other agents' JSONs.
Evidence to qa/chantier142/evidence/C3/. Scripts prefixed c3_.
"""
import json
import os

from playwright.sync_api import sync_playwright

SITES = {
    "harch": "https://harchsecurity.tech",
    "trident": "https://trident.security",
}

DESKTOP = ("1440x900", 1440, 900)
MOBILE = ("390x844", 390, 844)

# Harch routes for the cross-route token sweep (16 — exceeds the >=12 floor).
HARCH_ROUTES = [
    "/", "/about", "/contact", "/guides", "/guides/ai-penetration-testing",
    "/how-it-works", "/platform", "/platform/agents", "/platform/black-box",
    "/platform/cloud", "/platform/code-review", "/platform/white-box",
    "/solutions", "/solutions/enterprise", "/solutions/security-teams",
    "/solutions/startups", "/writing", "/report", "/security", "/status",
]

# Reference routes (8 — exceeds the >=5 floor).
TRIDENT_ROUTES = [
    "/", "/products", "/products/black-box-pentest",
    "/products/cloud-security", "/how-it-works", "/about",
    "/solutions/enterprise", "/blog",
]

EVID = os.path.join(os.path.dirname(__file__), "..", "evidence", "C3")


def ev_path(name):
    os.makedirs(EVID, exist_ok=True)
    return os.path.join(EVID, name)


def ev(name):
    return os.path.join(EVID, name)


def save(name, data):
    path = ev_path(name)
    with open(path, "w") as f:
        json.dump(data, f, indent=1, sort_keys=False)
    return path


def slow_scroll(page, step=650, dwell=0.12, settle=0.6):
    """Scroll to the bottom in steps to fire reveal-on-intersection."""
    total = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < total:
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(int(dwell * 1000))
        y += step
    page.evaluate(f"window.scrollTo(0, {total})")
    page.wait_for_timeout(int(settle * 1000))
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(300)
    return total


def launch(p, vp_name=None, w=1440, h=900):
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={"width": w, "height": h})
    page = ctx.new_page()
    return browser, ctx, page
