"""B2 — timed 3-frame animation probes on mobile heroes (chantier 142).

At 390x844: for each route's hero, three timed frames (t0 / +900ms / +1800ms)
as element screenshots + a canvas-luminance sampler (three samples of a 12x12
grid per canvas — animating canvases change, static ones don't) + a census of
running CSS animations in the hero. Python-side, PIL measures the pixel delta
between frames (64x64 grayscale mean-abs-diff) so "still alive at 390" is a
number, not an impression. Evidence:
  b2-anim-{site}-{slug}-390x844.json + f0/f1/f2 PNGs.
"""
import json, sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b2_common import ev_path, slug, open_route

HARCH_ROUTES = ["/", "/solutions", "/solutions/engineering-teams",
                "/solutions/enterprise", "/solutions/security-teams",
                "/solutions/startups", "/platform", "/platform/agents",
                "/platform/black-box", "/platform/cloud",
                "/platform/code-review", "/platform/white-box"]
TRIDENT_ROUTES = ["/", "/products/black-box-pentest",
                  "/products/white-box-pentest", "/products/cloud-security",
                  "/how-it-works", "/solutions/enterprise",
                  "/solutions/startups"]

MARK_JS = r"""
() => {
  const SKIP = ['SCRIPT','STYLE','NOSCRIPT','LINK','META'];
  const root = document.querySelector('main') || document.body;
  let kids = [...root.children].filter(el => !SKIP.includes(el.tagName));
  if (kids.length === 1) {
    const only = kids[0];
    if (only.getBoundingClientRect().height > 0.8 * document.documentElement.scrollHeight) {
      kids = [...only.children].filter(el => !SKIP.includes(el.tagName));
    }
  }
  const hero = kids.find(k => k.getBoundingClientRect().height > 250) || kids[0];
  hero.setAttribute('data-b2-hero', '1');
  return {heroH: Math.round(hero.getBoundingClientRect().height)};
}
"""

CANVAS_JS = r"""
() => {
  const hero = document.querySelector('[data-b2-hero]');
  if (!hero) return [];
  return [...hero.querySelectorAll('canvas')].slice(0, 3).map((c, i) => {
    const sample = () => {
      try {
        const ctx = c.getContext('2d');
        if (!ctx) return null;
        let sum = 0, n = 0;
        for (let gx = 0; gx < 12; gx++) {
          for (let gy = 0; gy < 12; gy++) {
            const x = Math.min(c.width - 1,
              Math.round(gx * (c.width - 1) / 11));
            const y = Math.min(c.height - 1,
              Math.round(gy * (c.height - 1) / 11));
            const d = ctx.getImageData(x, y, 1, 1).data;
            sum += 0.2126 * d[0] + 0.7152 * d[1] + 0.0722 * d[2];
            n++;
          }
        }
        return Math.round(sum / n * 10) / 10;  // mean luminance
      } catch (e) { return 'tainted'; }
    };
    return {i, w: c.width, h: c.height, luma: sample()};
  });
}
"""

ANIM_CENSUS_JS = r"""
() => {
  const hero = document.querySelector('[data-b2-hero]');
  if (!hero) return {anims: [], n: 0};
  const names = [];
  for (const d of hero.querySelectorAll('*')) {
    const s = getComputedStyle(d);
    if (s.animationName && s.animationName !== 'none') {
      names.push({cls: (typeof d.className === 'string' ? d.className : '')
                    .replace(/\s+/g, ' ').trim().slice(0, 46) || d.tagName,
                  anim: s.animationName.slice(0, 40),
                  dur: s.animationDuration});
    }
    if (names.length > 14) break;
  }
  return {anims: names, n: names.length};
}
"""


def frame_diff(a_path, b_path):
    """mean-abs-diff on 64x64 grayscale — animation visibility number."""
    try:
        from PIL import Image
        a = Image.open(a_path).convert("L").resize((64, 64))
        b = Image.open(b_path).convert("L").resize((64, 64))
        pa, pb = a.load(), b.load()
        tot = 0
        for y in range(64):
            for x in range(64):
                tot += abs(pa[x, y] - pb[x, y])
        return round(tot / (64 * 64), 2)
    except Exception as e:
        return None


def run(site, routes):
    from playwright.sync_api import sync_playwright
    from b2_common import new_context, VIEWPORTS
    vp = VIEWPORTS[0]
    out_all = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        ctx = new_context(browser, vp)
        page = ctx.new_page()
        for route in routes:
            base = f"b2-anim-{site}-{slug(route)}-{vp[0]}"
            try:
                open_route(page, site, route)
                hero_info = page.evaluate(MARK_JS)
                loc = page.locator("[data-b2-hero]")
                frames, lumas = [], []
                for i in range(3):
                    fp = ev_path(f"{base}-f{i}.png")
                    try:
                        loc.scroll_into_view_if_needed()
                    except Exception:
                        pass
                    page.wait_for_timeout(200)
                    loc.screenshot(path=fp)
                    frames.append(fp)
                    lumas.append(page.evaluate(CANVAS_JS))
                    page.wait_for_timeout(900)
                census = page.evaluate(ANIM_CENSUS_JS)
                diffs = [frame_diff(frames[0], frames[1]),
                         frame_diff(frames[1], frames[2])]
                out = {"site": site, "route": route, "vp": vp[0],
                       "heroH": hero_info["heroH"],
                       "frameDiffs": diffs,
                       "canvases": lumas,
                       "canvasDelta": None, "animCensus": census}
                # canvas luminance deltas per canvas index
                cds = []
                for i in range(3):
                    l0 = lumas[0][i]["luma"] if i < len(lumas[0]) else None
                    l1 = lumas[1][i]["luma"] if i < len(lumas[1]) else None
                    l2 = lumas[2][i]["luma"] if i < len(lumas[2]) else None
                    if isinstance(l0, (int, float)) and isinstance(l1, (int, float)):
                        cds.append(round(abs(l1 - l0) + abs(l2 - l1) if isinstance(l2, (int, float)) else abs(l1 - l0), 2))
                    else:
                        cds.append(None)
                out["canvasDelta"] = cds
                json.dump(out, open(ev_path(f"{base}.json"), "w"), indent=1)
                out_all.append(out)
                print(f"OK {site} {route} diffs={diffs} canvasΔ={cds} "
                      f"anims={census['n']}")
            except Exception as e:
                print(f"ERR {site} {route}: {e}")
        ctx.close()
        browser.close()
    # consolidated anim summary
    path = ev_path("b2-anim-summary.json")
    prev = []
    if os.path.exists(path):
        try:
            prev = [r for r in json.load(open(path)) if r.get("site") != site]
        except Exception:
            prev = []
    json.dump(prev + out_all, open(path, "w"), indent=1)


if __name__ == "__main__":
    args = sys.argv[1:]
    site = args[0] if args else "harch"
    if site == "harch":
        routes = HARCH_ROUTES
    elif site == "trident":
        routes = TRIDENT_ROUTES
    else:
        routes = args[1:]
    run(site, routes)
