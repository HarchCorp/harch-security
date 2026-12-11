#!/usr/bin/env python3
"""diag_mega.py — why isn't the products mega visible at rest?"""
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_context(viewport={"width": 1920, "height": 1040}).new_page()
    pg.goto("http://127.0.0.1:8088/en/products.html", wait_until="networkidle")
    pg.wait_for_timeout(1200)
    info = pg.evaluate("""() => {
      const d = document.querySelector('.nav-item');
      const mega = d ? d.querySelector('.mega') : null;
      const r = mega ? mega.getBoundingClientRect() : null;
      const cs = mega ? getComputedStyle(mega) : null;
      return {
        open: d ? d.open : null,
        detailsHidden: d ? d.hidden : null,
        mega: !!mega,
        rect: r ? {x: r.x, y: r.y, w: r.width, h: r.height} : null,
        opacity: cs ? cs.opacity : null,
        visibility: cs ? cs.visibility : null,
        display: cs ? cs.display : null,
        bodyMegaOpen: document.body.className,
        headerClass: document.querySelector('.header').className,
        scrollY: window.scrollY,
      };
    }""")
    print(info)
    b.close()
