"""B1 timed hero captures — animated-depth behavior, 3 frames over 4s.

For each target route (both sites' heroes + solutions/product heroes):
frames at t~0.5s / 2s / 4s (viewport clip), pixel-diff % between consecutive
frames as motion-intensity proxy, plus a census of running animations in the
hero (what moves and how: transform deltas sampled between t0 and t4).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
from b1_common import SITES, ev_path

TARGETS = [
    ("trident", "/", "home"),
    ("trident", "/products", "products"),
    ("trident", "/products/cloud-security", "prod-cloud"),
    ("trident", "/solutions", "solutions"),
    ("harch", "/", "home"),
    ("harch", "/solutions", "solutions"),
    ("harch", "/solutions/startups", "sol-startups"),
    ("harch", "/platform/cloud", "plat-cloud"),
]

ANIM_JS = r"""
() => {
  const root = document.querySelector('main') || document.body;
  const hero = [...root.querySelectorAll('section, header[class*=hero]')][0];
  if (!hero) return null;
  const anims = [];
  for (const n of hero.querySelectorAll('*')) {
    const cs = getComputedStyle(n);
    if (cs.animationName === 'none') continue;
    const r = n.getBoundingClientRect();
    if (r.width < 20 && r.height < 20) continue;
    anims.push({
      t: n.tagName.toLowerCase(),
      cls: (typeof n.className === 'string' ? n.className.split(' ').slice(0, 2).join('.') : '').slice(0, 40),
      name: cs.animationName.slice(0, 44),
      dur: cs.animationDuration, iter: cs.animationIterationCount,
      w: Math.round(r.width), h: Math.round(r.height),
      y: Math.round(r.y + scrollY - hero.getBoundingClientRect().y - scrollY),
      transform: cs.transform !== 'none' ? cs.transform.slice(0, 40) : undefined,
      opacity: cs.opacity !== '1' ? cs.opacity : undefined,
    });
  }
  const canv = hero.querySelector('canvas');
  return {heroH: Math.round(hero.getBoundingClientRect().height), anims,
          canvas: canv ? {w: Math.round(canv.getBoundingClientRect().width),
                          h: Math.round(canv.getBoundingClientRect().height)} : null};
}
"""

TRANSFORM_JS = r"""
() => {
  const root = document.querySelector('main') || document.body;
  const hero = [...root.querySelectorAll('section, header[class*=hero]')][0];
  if (!hero) return [];
  const t = [];
  for (const n of hero.querySelectorAll('*')) {
    const cs = getComputedStyle(n);
    if (cs.animationName === 'none') continue;
    const r = n.getBoundingClientRect();
    if (r.width < 20 && r.height < 20) continue;
    t.push({key: (n.tagName + '.' + (typeof n.className === 'string' ?
      n.className.split(' ')[0] : '')).slice(0, 40),
            y: Math.round(r.y + scrollY), x: Math.round(r.x), w: Math.round(r.width)});
  }
  return t;
}
"""


def diff_pct(p1, p2, thresh=10):
    a, b = Image.open(p1).convert("RGB"), Image.open(p2).convert("RGB")
    if a.size != b.size:
        b = b.resize(a.size)
    d = ImageChops.difference(a, b)
    h = d.histogram()
    # count pixels where any channel diff > thresh
    px = a.size[0] * a.size[1]
    changed = 0
    for i in range(256):
        for ch in (0, 1, 2):
            if i > thresh:
                changed += h[ch * 256 + i]
    return round(100 * min(changed, 3 * px) / (3 * px), 2)


if __name__ == "__main__":
    out = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        ctx = browser.new_context(viewport={"width": 1440, "height": 900},
                                  device_scale_factor=1)
        page = ctx.new_page()
        for site, route, name in TARGETS:
            slug = route.replace("/", "_").strip("_") or "home"
            try:
                page.goto(SITES[site] + route, wait_until="networkidle",
                          timeout=60000)
                page.wait_for_timeout(500)   # t0.5 (settled, animations live)
                t0 = page.screenshot(clip={"x": 0, "y": 0, "width": 1440,
                                           "height": 900},
                                     path=ev_path(f"b1anim-{site}-{slug}-f0.png"))
                x0 = page.evaluate(TRANSFORM_JS)
                page.wait_for_timeout(1500)   # t2
                page.screenshot(clip={"x": 0, "y": 0, "width": 1440,
                                     "height": 900},
                                path=ev_path(f"b1anim-{site}-{slug}-f1.png"))
                page.wait_for_timeout(2000)   # t4
                page.screenshot(clip={"x": 0, "y": 0, "width": 1440,
                                     "height": 900},
                                path=ev_path(f"b1anim-{site}-{slug}-f2.png"))
                x1 = page.evaluate(TRANSFORM_JS)
                info = page.evaluate(ANIM_JS)
                d01 = diff_pct(ev_path(f"b1anim-{site}-{slug}-f0.png"),
                               ev_path(f"b1anim-{site}-{slug}-f1.png"))
                d12 = diff_pct(ev_path(f"b1anim-{site}-{slug}-f1.png"),
                               ev_path(f"b1anim-{site}-{slug}-f2.png"))
                # transform deltas (what physically moved)
                moves = []
                for a, b in zip(x0, x1):
                    if a["key"] == b["key"] and (abs(a["y"] - b["y"]) > 1 or abs(a["x"] - b["x"]) > 1):
                        moves.append({"el": a["key"], "dx": b["x"] - a["x"],
                                      "dy": b["y"] - a["y"], "w": a["w"]})
                rec = {"site": site, "route": route, "diff01": d01, "diff12": d12,
                       "heroH": info["heroH"] if info else None,
                       "canvas": info["canvas"] if info else None,
                       "animCount": len(info["anims"]) if info else 0,
                       "anims": (info["anims"][:18] if info else []),
                       "moves": moves[:12]}
                out[f"{site}-{name}"] = rec
                json.dump(rec, open(ev_path(
                    f"b1anim-{site}-{slug}-1440x900.json"), "w"), indent=1)
                print(f"{site} {route}: diff01={d01}% diff12={d12}% "
                      f"anims={rec['animCount']} canvas={rec['canvas']} "
                      f"moves={len(moves)}")
                for m in moves[:6]:
                    print("    MOVE", m["el"], f"dx={m['dx']} dy={m['dy']} w={m['w']}")
            except Exception as e:
                print(f"ERR {site} {route}: {e}")
        ctx.close(); browser.close()
    json.dump(out, open(ev_path("b1anim-summary.json"), "w"), indent=1)
    print("b1 timed hero done")
