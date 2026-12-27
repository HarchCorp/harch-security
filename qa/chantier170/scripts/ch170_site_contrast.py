#!/usr/bin/env python3
"""Chantier 170 r2 — site-wide sweep: small text (< 18.66px) on NIGHT
sections whose effective contrast fails WCAG AA 4.5:1, across key pages."""
from playwright.sync_api import sync_playwright

PAGES = ["/", "/platform", "/platform/black-box", "/how-it-works", "/lab",
         "/report", "/desk", "/demo", "/status", "/security", "/compare"]

def lum(r, g, b):
    def f(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r / 255) + 0.7152 * f(g / 255) + 0.0722 * f(b / 255)

def ratio(c1, c2):
    l1, l2 = lum(*c1), lum(*c2)
    l1, l2 = max(l1, l2), min(l1, l2)
    return (l1 + 0.05) / (l2 + 0.05)

def oklab_to_rgb(L, a, b):
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_**3, m_**3, s_**3
    lr = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    lg = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    lb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    def g(c):
        c = max(0.0, min(1.0, c))
        return round(255 * (c ** (1 / 2.4) * 1.055 - 0.055)) if c > 0.0031308 else round(255 * c * 12.92)
    return g(lr), g(lg), g(lb)

def parse_rgb(s):
    s = s.strip()
    if s.startswith("#"):
        h = s[1:]
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0
    if s.startswith("oklab"):
        body = s.replace("oklab", "").strip("() ")
        parts = body.split("/")
        L, a, b = [float(x) for x in parts[0].split()[:3]]
        alpha = float(parts[1]) if len(parts) > 1 else 1.0
        r, g, bl = oklab_to_rgb(L, a, b)
        return r, g, bl, alpha
    s = s.replace("rgba", "").replace("rgb", "").strip("() ")
    p = [float(x) for x in s.split(",")]
    return p[0], p[1], p[2], p[3] if len(p) > 3 else 1.0

JS = """() => {
  const cv = document.createElement('canvas').getContext('2d');
  const toRgb = (c) => { cv.fillStyle = '#000'; cv.fillStyle = c; return cv.fillStyle; };
  const opaque = (c) => {
    // resolve a computed background-color to [r,g,b] if fully opaque, else null
    const s = toRgb(c);
    if (s.startsWith('#')) return s;
    const m = s.match(/rgba?\\(([\\d.]+),\\s*([\\d.]+),\\s*([\\d.]+)(?:,\\s*([\\d.]+))?\\)/);
    if (!m) return null;
    if (m[4] !== undefined && parseFloat(m[4]) < 0.94) return null;
    return `rgb(${Math.round(m[1])}, ${Math.round(m[2])}, ${Math.round(m[3])})`;
  };
  const out = [];
  const nights = document.querySelectorAll('main .night, footer');
  for (const sec of nights) {
    const walk = (el, chain, bg) => {
      // resolve this element's own background if opaque
      const ownBg = opaque(getComputedStyle(el).backgroundColor);
      const effBg = ownBg || bg;
      for (const n of el.childNodes) {
        if (n.nodeType === 3) {
          const t = n.textContent.trim();
          if (t.length < 2) continue;
          const cs = getComputedStyle(n.parentElement);
          // skip text inside elements with their own opaque bg (buttons etc.)
          const parentBg = opaque(cs.backgroundColor);
          out.push({ text: t.slice(0, 28), color: toRgb(cs.color), fs: cs.fontSize,
                     fw: cs.fontWeight, chain, bg: parentBg || effBg,
                     cls: n.parentElement.className.toString().slice(0,60) });
        } else if (n.nodeType === 1 && n.tagName !== 'SCRIPT' && n.tagName !== 'STYLE') {
          const op = parseFloat(getComputedStyle(n).opacity);
          walk(n, chain * (isNaN(op) ? 1 : op), effBg);
        }
      }
    };
    walk(sec, 1, 'rgb(12, 13, 16)');
  }
  return out;
}"""

NIGHT = (12, 13, 16)
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    report = {}
    for path in PAGES:
        pg.goto("http://localhost:3000" + path, wait_until="networkidle")
        pg.wait_for_timeout(700)
        # scroll through to render lazy sections
        pg.evaluate("""async () => {
          const H = document.body.scrollHeight;
          for (let y = 0; y <= H; y += 700) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); }
        }""")
        data = pg.evaluate(JS)
        fails = []
        for d in data:
            bg = d["bg"]
            if bg.startswith("#"):
                bh = bg[1:]
                if len(bh) == 3:
                    bh = "".join(c * 2 for c in bh)
                bgc = (int(bh[0:2], 16), int(bh[2:4], 16), int(bh[4:6], 16))
            elif bg.startswith("rgb"):
                p = [float(x) for x in bg.strip("rgb() ").split(",")]
                bgc = (p[0], p[1], p[2])
            else:
                continue
            r, g, bl, a = parse_rgb(d["color"])
            chain = d["chain"]
            er = r * a * chain + bgc[0] * (1 - a * chain)
            eg = g * a * chain + bgc[1] * (1 - a * chain)
            eb = bl * a * chain + bgc[2] * (1 - a * chain)
            rr = ratio((er, eg, eb), bgc)
            px = float(d["fs"].replace("px", ""))
            bold = float(d["fw"]) >= 700
            large = px >= 24 or (px >= 18.66 and bold)
            floor = 3.0 if large else 4.5
            if rr < floor - 0.02:
                fails.append((d["text"], px, round(rr, 2), d["cls"], bg))
        report[path] = fails
        print(f"{path:28} fails: {len(fails)}")
        for f in fails[:6]:
            print(f"    {f[0]!r:32} {f[1]:5.1f}px {f[2]:5.2f}:1  .{f[3][:44]}")
    b.close()
