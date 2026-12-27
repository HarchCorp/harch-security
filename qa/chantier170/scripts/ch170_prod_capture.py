#!/usr/bin/env python3
"""Chantier 170 — the fresh production round: capture the home sections and
the key interior pages on harchsecurity.tech (desktop 1440 + mobile 390),
saving viewport screenshots for the VLM review."""
import os
from playwright.sync_api import sync_playwright

PROD = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier170/evidence"
os.makedirs(OUT, exist_ok=True)

HOME_SECTIONS = [
    ("hero", 0), ("statement", 1), ("killchain", 2), ("modules", 3),
    ("loop", 4), ("lab", 5), ("samebar", 6), ("footer", -1),
]
# interior pages worth the round
PAGES = [
    "/platform", "/platform/black-box", "/platform/white-box",
    "/platform/code-review", "/platform/cloud", "/platform/agents",
    "/how-it-works", "/lab", "/report", "/console", "/desk", "/demo",
    "/compare", "/solutions/enterprise", "/about", "/contact", "/status",
]

def capture(pw, width, height, tag):
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("response", lambda r: errs.append(f"{r.status} {r.url}") if r.status >= 400 else None)

    # home — scroll through, viewport shots per named offset
    pg.goto(PROD, wait_until="networkidle")
    pg.wait_for_timeout(1200)
    H = pg.evaluate("document.body.scrollHeight")
    vp = height
    n = 0
    for y in range(0, H, vp - 80):
        pg.evaluate(f"window.scrollTo(0, {y})")
        pg.wait_for_timeout(900)  # let Reveal animations settle
        pg.screenshot(path=f"{OUT}/home-{tag}-{n:02d}.png")
        n += 1
    # nav mega-menu open (desktop only)
    if width >= 1024:
        try:
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(400)
            pg.hover("nav >> text=Platform")
            pg.wait_for_timeout(700)
            pg.screenshot(path=f"{OUT}/nav-platform-{tag}.png")
            pg.keyboard.press("Escape")
            pg.hover("nav >> text=Solutions")
            pg.wait_for_timeout(700)
            pg.screenshot(path=f"{OUT}/nav-solutions-{tag}.png")
        except Exception as e:
            errs.append(f"nav: {e}")

    # interior pages — fold + one mid viewport each
    for path in PAGES:
        try:
            pg.goto(PROD + path, wait_until="networkidle")
            pg.wait_for_timeout(900)
            slug = path.strip("/").replace("/", "-") or "home"
            pg.screenshot(path=f"{OUT}/p-{slug}-{tag}-fold.png")
            pg.evaluate(f"window.scrollTo(0, {height})")
            pg.wait_for_timeout(800)
            pg.screenshot(path=f"{OUT}/p-{slug}-{tag}-mid.png")
        except Exception as e:
            errs.append(f"{path}: {e}")

    with open(f"{OUT}/errors-{tag}.txt", "w") as f:
        f.write("\n".join(errs) if errs else "CLEAN")
    b.close()
    print(f"{tag}: captured, errors: {len(errs)}")
    if errs[:5]:
        print("  e.g.", errs[:3])

with sync_playwright() as pw:
    capture(pw, 1440, 900, "d")
    capture(pw, 390, 844, "m")
print("DONE")
