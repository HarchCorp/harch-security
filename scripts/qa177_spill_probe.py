#!/usr/bin/env python3
"""Probe: which elements spill past 390px on /products/web-app-pentesting."""
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    page = ctx.new_page()
    page.goto("http://localhost:3111/products/web-app-pentesting", wait_until="networkidle")
    page.wait_for_timeout(1500)
    spillers = page.evaluate(
        """() => {
          const out = [];
          const vw = document.documentElement.clientWidth;
          document.querySelectorAll('*').forEach(el => {
            const r = el.getBoundingClientRect();
            if (r.right > vw + 1 || r.left < -1) {
              out.push({
                tag: el.tagName.toLowerCase(),
                cls: (el.className && el.className.toString ? el.className.toString() : '').slice(0, 90),
                left: Math.round(r.left), right: Math.round(r.right), w: Math.round(r.width),
                text: (el.textContent || '').trim().slice(0, 50),
              });
            }
          });
          return out.slice(0, 25);
        }"""
    )
    for s in spillers:
        print(f"{s['tag']:12} L{s['left']:5} R{s['right']:5} W{s['w']:5} | {s['cls'][:70]} | {s['text'][:40]}")
    print(f"total spillers: {len(spillers)}")
    b.close()
