#!/usr/bin/env python3
"""Same spill probe, against production — is the wa spill pre-existing?"""
import sys
from playwright.sync_api import sync_playwright

target = sys.argv[1] if len(sys.argv) > 1 else "https://harchsecurity.tech/products/web-app-pentesting"
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    page = ctx.new_page()
    page.goto(target, wait_until="networkidle")
    page.wait_for_timeout(1500)
    res = page.evaluate(
        """() => {
          const vw = document.documentElement.clientWidth;
          const spill = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth) - vw;
          const culprits = [];
          document.querySelectorAll('body *').forEach(el => {
            const r = el.getBoundingClientRect();
            if (r.right > vw + 1 && r.width < vw) {  // real content spill, not decorative wide bg
              const p = el.closest('section');
              culprits.push({
                tag: el.tagName.toLowerCase(),
                cls: (el.className || '').toString().slice(0, 60),
                right: Math.round(r.right),
                section: p ? (p.querySelector('.kicker') ? p.querySelector('.kicker').textContent.trim() : '?') : 'none',
              });
            }
          });
          return {spill, n: culprits.length, first: culprits.slice(0, 8)};
        }"""
    )
    print(f"target: {target}")
    print(f"page spill: {res['spill']}px · content culprits: {res['n']}")
    for c in res["first"]:
        print(f"  {c['tag']:8} R{c['right']:5} in section '{c['section'][:40]}' | {c['cls'][:50]}")
    b.close()
