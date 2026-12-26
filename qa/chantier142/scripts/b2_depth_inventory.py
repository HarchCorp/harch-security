"""B2 — mobile computed-style DEPTH inventories (chantier 142).

Per top-level section on each route, one pass over every descendant element's
computed style collects the depth system: box-shadows, background gradients,
transforms (incl. the reference's scaled-glimpse scale), z-index planes,
backdrop/filter blur, opacity, text-shadow, pseudo-element gradients, canvases
— plus the hero's full-bleed absolute "planes" stack. Fully-revealed state
(slow-scroll first, per the five-state protocol). Evidence:
  b2-depth-{site}-{slug}-{vp}.json  + section element shots.
"""
import json, sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b2_common import (SITES, VIEWPORTS, ev_path, slow_scroll_to_bottom,
                       slug, open_route, scroll_to_top)

HARCH_ROUTES = ["/", "/solutions", "/solutions/engineering-teams",
                "/solutions/enterprise", "/solutions/security-teams",
                "/solutions/startups", "/platform", "/platform/agents",
                "/platform/black-box", "/platform/cloud",
                "/platform/code-review", "/platform/white-box"]
TRIDENT_ROUTES = ["/", "/products/black-box-pentest",
                  "/products/white-box-pentest", "/products/cloud-security",
                  "/how-it-works", "/solutions/enterprise",
                  "/solutions/startups"]

DEPTH_JS = r"""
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
  const sections = [];
  kids.forEach((el, n) => {
    el.setAttribute('data-b2-sec', String(n));
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    const g = {n, tag: el.tagName.toLowerCase(),
      cls: (typeof el.className === 'string' ? el.className : '')
             .replace(/\s+/g,' ').trim().slice(0,90) || null,
      y: Math.round(r.y + scrollY), h: Math.round(r.height),
      w: Math.round(r.width), bg: cs.backgroundColor};
    const h2 = el.querySelector('h1,h2,h3');
    if (h2) g.heading = (h2.textContent||'').trim().replace(/\s+/g,' ').slice(0,60);
    g.words = (el.textContent||'').trim().split(/\s+/).filter(Boolean).length;
    g.nodes = el.querySelectorAll('*').length;

    // ---- one pass over all descendants: the depth census -------------
    let shadow=0, grad=0, urlImg=0, trans=0, zN=0, backdrop=0, filt=0,
        textSh=0, opac=0, positioned=0, canvasN=0, svgN=0, imgN=0,
        pseudoG=0, radius=0, runAnim=0;
    const shadowS=[], gradS=[], transS=[], zVals=[], planes=[];
    const anims=[];
    for (const d of el.querySelectorAll('*')) {
      const s = getComputedStyle(d);
      if (s.boxShadow !== 'none') {
        shadow++;
        if (shadowS.length < 6) shadowS.push({
          t: d.tagName.toLowerCase(),
          c: (typeof d.className==='string'?d.className:'').replace(/\s+/g,' ').trim().slice(0,40)||null,
          v: s.boxShadow.slice(0,90)});
      }
      const bi = s.backgroundImage;
      if (bi && bi !== 'none') {
        if (bi.indexOf('gradient') >= 0) {
          grad++;
          if (gradS.length < 6) gradS.push({
            t: d.tagName.toLowerCase(),
            c: (typeof d.className==='string'?d.className:'').replace(/\s+/g,' ').trim().slice(0,40)||null,
            v: bi.slice(0,110)});
        } else urlImg++;
      }
      if (s.transform !== 'none') {
        trans++;
        if (transS.length < 6) transS.push({
          t: d.tagName.toLowerCase(),
          c: (typeof d.className==='string'?d.className:'').replace(/\s+/g,' ').trim().slice(0,40)||null,
          v: s.transform.slice(0,80), o: s.transformOrigin});
      }
      const z = s.zIndex;
      if (z !== 'auto' && parseInt(z,10) !== 0) {
        zN++;
        zVals.push(parseInt(z,10));
      }
      if (s.backdropFilter && s.backdropFilter !== 'none') backdrop++;
      if (s.filter && s.filter !== 'none') {
        filt++;
      }
      if (s.textShadow !== 'none') textSh++;
      if (s.opacity !== '' && parseFloat(s.opacity) < 0.99) opac++;
      if (s.position === 'absolute' || s.position === 'fixed') positioned++;
      if (d.tagName === 'CANVAS') canvasN++;
      if (d.tagName === 'SVG') svgN++;
      if (d.tagName === 'IMG') imgN++;
      const br = parseFloat(s.borderRadius);
      if (br > 2) radius++;
      if (s.animationName && s.animationName !== 'none') {
        runAnim++;
        if (anims.length < 8) anims.push(s.animationName.slice(0,40));
      }
      // pseudo-element gradients (vignettes / dot fields often live here)
      if (pseudoG < 40) {
        try {
          const pb = getComputedStyle(d, '::before');
          const pa = getComputedStyle(d, '::after');
          if ((pb.backgroundImage||'').indexOf('gradient') >= 0 ||
              (pa.backgroundImage||'').indexOf('gradient') >= 0) pseudoG++;
        } catch (e) {}
      }
      // hero planes: big absolute blocks = the stacked depth layers
      if ((s.position === 'absolute' || s.position === 'fixed')) {
        const dr = d.getBoundingClientRect();
        if (dr.width >= 200 && dr.height >= 150 && planes.length < 14) {
          planes.push({t: d.tagName.toLowerCase(),
            c: (typeof d.className==='string'?d.className:'').replace(/\s+/g,' ').trim().slice(0,50)||null,
            z: z==='auto'?null:parseInt(z,10), w: Math.round(dr.width),
            h: Math.round(dr.height),
            bg: ((s.backgroundImage||'none') !== 'none') ? String(s.backgroundImage).slice(0,70) : null,
            tr: s.transform !== 'none' ? s.transform.slice(0,40) : null,
            txt: (d.textContent||'').trim().replace(/\s+/g,' ').slice(0,40) || null});
        }
      }
    }
    zVals.sort((a,b)=>b-a);
    g.depth = {shadowN: shadow, shadowS, gradN: grad, gradS, urlImgN: urlImg,
      transformN: trans, transS, zIndexN: zN, zIndexMax: zVals[0] ?? null,
      zIndexTop: zVals.slice(0,8), backdropN: backdrop, filterN: filt,
      textShadowN: textSh, opacityN: opac, positionedN: positioned,
      canvasN, svgN, imgN, pseudoGradN: pseudoG, radiusN: radius,
      runAnimN: runAnim, anims};
    g.planes = planes;
    sections.push(g);
  });
  return {url: location.href, vw: innerWidth, vh: innerHeight,
    docH: document.documentElement.scrollHeight,
    hScroll: document.documentElement.scrollWidth > innerWidth + 1,
    sections};
}
"""

# routes that get full per-section element shots (the rest: hero + JSON only)
SHOT_ROUTES = {"/", "/solutions/enterprise", "/platform/cloud"}


def run(site, routes, vps):
    from playwright.sync_api import sync_playwright
    from b2_common import new_context
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for vp in vps:
            ctx = new_context(browser, vp)
            page = ctx.new_page()
            for route in routes:
                base = f"b2-depth-{site}-{slug(route)}-{vp[0]}"
                try:
                    open_route(page, site, route)
                    # state 1: initial fold
                    page.screenshot(path=ev_path(f"{base}-initial.png"))
                    # state 3: full reveal (slow scroll fires intersections)
                    docH = slow_scroll_to_bottom(page)
                    data = page.evaluate(DEPTH_JS)
                    data["site"] = site; data["route"] = route
                    json.dump(data, open(ev_path(f"{base}.json"), "w"), indent=1)
                    # section element shots (fully revealed)
                    if route in SHOT_ROUTES:
                        for g in data["sections"]:
                            if g["h"] < 140:
                                continue
                            try:
                                loc = page.locator(f"[data-b2-sec='{g['n']}']")
                                loc.scroll_into_view_if_needed()
                                page.wait_for_timeout(250)
                                loc.screenshot(
                                    path=ev_path(f"{base}-sec{g['n']:02d}.png"))
                            except Exception:
                                pass
                    print(f"OK {site} {route} @{vp[0]} docH={docH} "
                          f"secs={len(data['sections'])}")
                except Exception as e:
                    print(f"ERR {site} {route} @{vp[0]}: {e}")
            ctx.close()
        browser.close()


if __name__ == "__main__":
    args = sys.argv[1:]
    site = args[0] if args else "harch"
    if site == "harch":
        routes = HARCH_ROUTES
    elif site == "trident":
        routes = TRIDENT_ROUTES
    else:
        routes = args[1:]
    vps = [v for v in VIEWPORTS if (args[2] if len(args) > 2 else "390x844") == v[0]]
    run(site, routes, vps)
