#!/usr/bin/env python3
"""Chantier 170 — measure the footer's real contrast after the fix: every
text node in the footer gets its effective color (color × opacity × parent
opacity chain), blended over the night background, and its WCAG ratio."""
import json
from playwright.sync_api import sync_playwright

def lum(r, g, b):
    def f(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = f(r / 255), f(g / 255), f(b / 255)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def ratio(c1, c2):
    l1, l2 = lum(*c1), lum(*c2)
    l1, l2 = max(l1, l2), min(l1, l2)
    return (l1 + 0.05) / (l2 + 0.05)

def parse_rgb(s):
    s = s.strip().replace("rgba", "").replace("rgb", "").strip("() ")
    parts = [float(x) for x in s.split(",")]
    return parts[0], parts[1], parts[2], parts[3] if len(parts) > 3 else 1.0

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto("http://localhost:3000/", wait_until="networkidle")
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    pg.wait_for_timeout(1500)
    data = pg.evaluate("""() => {
      const footer = document.querySelector('footer');
      const out = [];
      const walk = (el, opacityChain) => {
        for (const node of el.childNodes) {
          if (node.nodeType === 3) {
            const t = node.textContent.trim();
            if (t.length < 2) continue;
            const cs = getComputedStyle(node.parentElement);
            out.push({
              text: t.slice(0, 30),
              color: cs.color,
              fontSize: cs.fontSize,
              opacityChain,
            });
          } else if (node.nodeType === 1) {
            const op = parseFloat(getComputedStyle(node).opacity);
            walk(node, opacityChain * (isNaN(op) ? 1 : op));
          }
        }
      };
      walk(footer, 1);
      return out;
    }""")
    b.close()

NIGHT = (12, 13, 16)
print(f"{'text':32} {'px':>5} {'color':18} {'chain':>5} {'ratio':>6}  verdict")
worst = []
for d in data:
    r, g, bl, a = parse_rgb(d["color"])
    chain = d["opacityChain"]
    # blend over night
    er = r * a * chain + NIGHT[0] * (1 - a * chain)
    eg = g * a * chain + NIGHT[1] * (1 - a * chain)
    eb = bl * a * chain + NIGHT[2] * (1 - a * chain)
    rr = ratio((er, eg, eb), NIGHT)
    px = float(d["fontSize"].replace("px", ""))
    # AA: 4.5 normal, 3.0 large (>= 24px, or >= 18.66px bold)
    floor = 3.0 if px >= 24 else 4.5
    verdict = "OK" if rr >= floor else "FAIL"
    if verdict == "FAIL" or rr < 5:
        worst.append((d["text"], px, rr, verdict))
    print(f"{d['text'][:30]:32} {px:5.1f} {d['color']:18} {chain:5.2f} {rr:6.2f}  {verdict}")

print("\nWorst / near-threshold entries:", json.dumps(worst[:12], indent=0))
