"""Shared harness for B1 (desktop visual-depth audit, chantier 142).

Depth = the computed-style depth system: box-shadows, gradients, filters,
transforms, z-index stacks, blend modes, backdrop filters, running animations,
surface tones and border tones — counted and valued per section, per site,
per viewport. Evidence to qa/chantier142/evidence/B1/.
"""
import json, os
from playwright.sync_api import sync_playwright

SITES = {
    "trident": "https://trident.security",
    "harch": "https://harchsecurity.tech",
}
DESKTOP_VIEWPORTS = [
    ("1920x1280", 1920, 1280),
    ("1440x900", 1440, 900),
    ("1280x800", 1280, 800),
]
EVID = os.path.join(os.path.dirname(__file__), "..", "evidence", "B1")


def ev_path(name):
    os.makedirs(EVID, exist_ok=True)
    return os.path.join(EVID, name)


def slow_scroll_to_bottom(page, step=700, dwell=0.12):
    """Scroll in steps to fire reveal-on-intersection, then back to top."""
    total = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < total:
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(int(dwell * 1000))
        y += step
    page.evaluate(f"window.scrollTo(0, {total})")
    page.wait_for_timeout(600)
    return total


# ---------------------------------------------------------------------------
# Depth inventory: every element inside a root, bucketed by depth property.
# ---------------------------------------------------------------------------
DEPTH_JS = r"""
(i) => {
  const root = document.querySelector('main') || document.body;
  const secs = [...root.querySelectorAll('section, header[class*=hero], footer')];
  const el = secs[i];
  if (!el) return null;
  const box = (r) => ({y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height)});
  const tally = {};            // value -> count
  const push = (k, v) => {
    const key = k + '::' + v;
    tally[key] = (tally[key] || 0) + 1;
  };
  // Tailwind v4 emits dormant shadow slots (transparent 0-offset) before the
  // real shadow; only a non-empty remainder is a visible shadow.
  const DORM = 'rgba(0, 0, 0, 0) 0px 0px 0px 0px';
  const visShadow = (v) => v.split(DORM).join('').replace(/[\s,]/g, '').length > 0;
  const res = {
    sectionIndex: i, ...box(el.getBoundingClientRect()),
    tag: el.tagName.toLowerCase(),
  };
  const stats = {
    els: 0, boxShadow: 0, boxShadowVisible: 0, gradient: 0, bgImage: 0, filter: 0,
    backdrop: 0, transform: 0, zIndexPos: 0, zIndexNeg: 0,
    textShadow: 0, blend: 0, animation: 0, transition: 0,
    svg: 0, img: 0, canvas: 0, video: 0, iframe: 0,
    radiusSet: 0, borderSet: 0, absEls: 0, stickyEls: 0, fixedEls: 0,
    opacityLt1: 0, bgTransparent: 0,
  };
  const gradients = [], shadows = [], filters = [], transforms = [],
        zIndexes = [], animNames = [], blends = [], backdrops = [];
  const bgColors = {}, borderColors = {};
  const all = el.querySelectorAll('*');
  for (const n of [el, ...all]) {
    stats.els++;
    const cs = getComputedStyle(n);
    const t = n.tagName.toLowerCase();
    if (t === 'svg') stats.svg++;
    if (t === 'img') stats.img++;
    if (t === 'canvas') stats.canvas++;
    if (t === 'video') stats.video++;
    if (t === 'iframe') stats.iframe++;
    if (cs.position === 'absolute') stats.absEls++;
    if (cs.position === 'sticky') stats.stickyEls++;
    if (cs.position === 'fixed') stats.fixedEls++;
    if (cs.opacity !== '1') stats.opacityLt1++;
    if (cs.backgroundColor === 'rgba(0, 0, 0, 0)') stats.bgTransparent++;

    if (cs.boxShadow && cs.boxShadow !== 'none') {
      stats.boxShadow++;
      if (visShadow(cs.boxShadow)) {
        stats.boxShadowVisible++;
        shadows.push(cs.boxShadow.split(DORM).join('').replace(/,\s*,\s*/g, ', ').trim().slice(0, 110));
      }
      push('shadow', cs.boxShadow.split(DORM).join('').replace(/,\s*,\s*/g, ', ').trim().slice(0, 80));
    }
    const bi = cs.backgroundImage;
    if (bi && bi !== 'none') {
      stats.bgImage++;
      if (bi.includes('gradient')) {
        stats.gradient++;
        gradients.push(bi.slice(0, 130));
        push('gradient', bi.replace(/\s+/g, ' ').slice(0, 110));
      } else {
        push('bgImage', bi.slice(0, 70));
      }
    }
    if (cs.filter && cs.filter !== 'none') {
      stats.filter++; filters.push(cs.filter.slice(0, 60));
    }
    if (cs.backdropFilter && cs.backdropFilter !== 'none') {
      stats.backdrop++; backdrops.push(cs.backdropFilter.slice(0, 60));
    }
    if (cs.transform && cs.transform !== 'none') {
      stats.transform++; transforms.push(cs.transform.slice(0, 60));
    }
    const zi = cs.zIndex;
    if (zi !== 'auto') {
      const z = parseInt(zi, 10);
      if (!isNaN(z)) {
        if (z > 0) { stats.zIndexPos++; zIndexes.push(z); }
        if (z < 0) { stats.zIndexNeg++; zIndexes.push(z); }
      }
    }
    if (cs.textShadow && cs.textShadow !== 'none') stats.textShadow++;
    if (cs.mixBlendMode && cs.mixBlendMode !== 'normal') {
      stats.blend++; blends.push(cs.mixBlendMode);
    }
    if (cs.animationName !== 'none') {
      stats.animation++; animNames.push(cs.animationName.slice(0, 30));
    }
    if (cs.transitionDuration !== '0s' && cs.transitionProperty !== 'all') {
      stats.transition++;
    }
    if (cs.borderRadius && cs.borderRadius !== '0px') stats.radiusSet++;
    if (parseInt(cs.borderTopWidth || '0', 10) > 0 &&
        cs.borderTopStyle !== 'none') {
      stats.borderSet++;
      const bc = cs.borderTopColor;
      if (bc) borderColors[bc] = (borderColors[bc] || 0) + 1;
    }
    const bgColor = cs.backgroundColor;
    if (bgColor && bgColor !== 'rgba(0, 0, 0, 0)') {
      bgColors[bgColor] = (bgColors[bgColor] || 0) + 1;
    }
  }
  // z-index plane histogram (distinct stack planes)
  const zHist = {};
  for (const z of zIndexes) zHist[z] = (zHist[z] || 0) + 1;
  // dedupe helper keeping counts
  const dedupe = (arr) => {
    const c = {};
    for (const v of arr) c[v] = (c[v] || 0) + 1;
    return Object.entries(c).sort((a, b) => b[1] - a[1]).slice(0, 14)
      .map(([v, n]) => ({v, n}));
  };
  res.stats = stats;
  res.zPlanes = Object.entries(zHist).sort((a, b) => parseInt(a[0]) - parseInt(b[0]))
    .map(([z, n]) => ({z: parseInt(z), n}));
  res.shadows = dedupe(shadows);
  res.gradients = dedupe(gradients);
  res.filters = dedupe(filters);
  res.transforms = dedupe(transforms);
  res.animNames = dedupe(animNames);
  res.blends = dedupe(blends);
  res.backdrops = dedupe(backdrops);
  res.bgColors = Object.entries(bgColors).sort((a, b) => b[1] - a[1]).slice(0, 12)
    .map(([v, n]) => ({v, n}));
  res.borderColors = Object.entries(borderColors).sort((a, b) => b[1] - a[1]).slice(0, 12)
    .map(([v, n]) => ({v, n}));
  res.gradientStops = (() => {
    const stops = {};
    for (const g of res.gradients) {
      const cols = g.v.match(/rgba?\([^)]+\)|#[0-9a-fA-F]{3,8}|white|black/g) || [];
      for (const c of cols) stops[c] = (stops[c] || 0) + 1;
    }
    return Object.entries(stops).sort((a, b) => b[1] - a[1]).slice(0, 16)
      .map(([v, n]) => ({v, n}));
  })();
  return res;
}
"""

# Section indices verified from home-*-home-1440x900-geom.json (A1 evidence).
HOME_SECTIONS = {
    "trident": {"hero": 0, "ways-in": 1, "kill-chain": 2, "runs": 3,
                "notes": 4, "standards": 5, "cta": 6},
    "harch": {"hero": 0, "ways-in": 1, "kill-chain": 2, "runs": 3,
              "notes": 4, "standards": 5, "cta": 6},
}


def depth_inventory(page, site, sections=None):
    if sections is None:
        sections = HOME_SECTIONS[site]
    out = {}
    for name, i in sections.items():
        try:
            out[name] = page.evaluate(DEPTH_JS, i)
        except Exception as e:
            out[name] = {"err": str(e)}
    return out


def new_page(ctx):
    page = ctx.new_page()
    return page


def section_shot(page, site, name, i, vp_name, tag="b1depth"):
    """Element screenshot of one section, fully revealed."""
    root = page.evaluate_handle("document.querySelector('main') || document.body")
    el = page.evaluate_handle(
        "([r, i]) => [...r.querySelectorAll('section, header[class*=hero], footer')][i]",
        [root, i])
    try:
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(400)
        el.screenshot(path=ev_path(f"{tag}-{site}-{name}-{vp_name}.png"))
    except Exception:
        pass
    el.dispose()
    root.dispose()
