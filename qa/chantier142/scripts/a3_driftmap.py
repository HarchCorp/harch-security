"""Chantier 142 — A3 cross-page composition consistency map (the drift map).

Harch's 13 content-heavy routes, at 1440×900 (primary), 1280×800 and
768×1024 (secondary):
    /, /how-it-works, /solutions, /solutions/{4}, /platform, /platform/{5}

Per route it measures the composition grammar:
  hero    — h1 size/weight/width, hero section height + paddings, hero grid
            template (asymmetric split?), right-column width, hero canvas,
            hero background treatment
  column  — modal reading-column x/width + ancestor max-widths + container-h
  cards   — card grids (display:grid with >=3 similar children): template,
            gap, card border/radius/bg/padding
  seams   — block-section sequence with tone (light/dark), separator type
            (PixelBand home 160px / page 64px / hairline / nothing + gap px),
            section paddings, footer entry gap

Output: qa/chantier142/evidence/A3/drift/{slug}-{vw}.json (+ full-page shot
at desktop). The roll-up harch-consistency-map.json is built by
a3_consistency_build.py from these.
"""
import argparse, json, os

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(ROOT, "qa", "chantier142", "evidence", "A3", "drift")

VPS = {"laptop": (1280, 800), "desktop": (1440, 900), "tablet": (768, 1024)}

ROUTES = [
    "/",
    "/how-it-works",
    "/solutions",
    "/solutions/engineering-teams",
    "/solutions/enterprise",
    "/solutions/security-teams",
    "/solutions/startups",
    "/platform",
    "/platform/agents",
    "/platform/black-box",
    "/platform/cloud",
    "/platform/code-review",
    "/platform/white-box",
]
BASE = "https://harchsecurity.tech"

DRIFT_JS = r"""
() => {
  const lum = c => { const m = c.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)/); return m ? (+m[1]*.2126 + +m[2]*.7152 + +m[3]*.0722)/255 : null; };
  const main = document.querySelector('main') || document.body;
  const docH = document.documentElement.scrollHeight;

  // ---- block sections: children of main, or of main's wrapper ----------
  let blocks = [...main.children].filter(el => !['SCRIPT','STYLE','NOSCRIPT','LINK'].includes(el.tagName));
  if (blocks.length <= 2 && blocks[0] && blocks[0].getBoundingClientRect().height > docH * 0.6) {
    blocks = [...blocks[0].children].filter(el => !['SCRIPT','STYLE','NOSCRIPT'].includes(el.tagName) && el.getBoundingClientRect().height > 20);
  }
  const sec = blocks.map(el => {
    const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    const l = lum(cs.backgroundColor);
    const h1 = el.querySelector('h1,h2');
    return {tag: el.tagName.toLowerCase(), cls: (el.className||'').toString().replace(/\s+/g,' ').slice(0,80),
            y: +r.y.toFixed(0), h: +r.height.toFixed(0), w: +r.width.toFixed(0),
            bg: cs.backgroundColor, lum: l===null?null:+l.toFixed(2),
            tone: l===null?'clear':(l<.35?'dark':'light'),
            pt: cs.paddingTop, pb: cs.paddingBottom, bgImg: cs.backgroundImage !== 'none',
            head: h1 ? h1.textContent.trim().replace(/\s+/g,' ').slice(0,40) : null};
  }).filter(s => s.h > 30);

  // ---- pixel bands (home 160 / page 64 variants) ----
  const bands = [];
  for (const el of document.querySelectorAll('[aria-hidden="true"]')) {
    const svg = el.querySelector('svg');
    if (svg) { const vb = svg.getAttribute('viewBox') || '';
      if (vb.includes('5280') || vb.includes('4096')) {
        const r = el.getBoundingClientRect();
        bands.push({y: +r.y.toFixed(0), h: +r.height.toFixed(0), size: vb.includes('5280') ? 'home160' : 'page64',
                    brick: (svg.querySelector('path')||{}).getAttribute ? (svg.querySelector('path').getAttribute('fill')||'') : ''});
      } }
  }

  // ---- hero ----
  const h1 = document.querySelector('main h1') || document.querySelector('h1');
  let hero = null;
  const heroSec = sec[0] || null;
  if (h1) {
    const r = h1.getBoundingClientRect(); const cs = getComputedStyle(h1);
    hero = {fs: cs.fontSize, fw: cs.fontWeight, ls: cs.letterSpacing, lh: cs.lineHeight,
            w: +r.width.toFixed(0), h: +r.height.toFixed(0), ff: cs.fontFamily.split(',')[0]};
    let el = h1;
    for (let i = 0; i < 6; i++) { el = el.parentElement; if (!el) break;
      const g = getComputedStyle(el);
      if (g.display.includes('grid')) { hero.grid = g.gridTemplateColumns; hero.gridGap = g.gap; break; } }
    // hero container: the block section containing the h1
    let hs = h1.closest('section, header') || null;
    if (hs) { const hr = hs.getBoundingClientRect(); const hcs = getComputedStyle(hs);
      hero.secH = +hr.height.toFixed(0); hero.secPt = hcs.paddingTop; hero.secPb = hcs.paddingBottom;
      hero.secBg = hcs.backgroundColor; hero.secBgImg = hcs.backgroundImage !== 'none';
      hero.canvas = hs.querySelectorAll('canvas').length;
      const cvs = hs.querySelector('canvas');
      if (cvs) { const cr = cvs.getBoundingClientRect(); hero.canvasW = +cr.width.toFixed(0); hero.canvasH = +cr.height.toFixed(0); }
    }
    // kicker above h1
    let prev = h1.previousElementSibling;
    hero.eyebrow = prev && prev.tagName === 'P' ? prev.textContent.trim().slice(0,40) : null;
  }

  // ---- reading column (modal long-paragraph) ----
  const ps = [...document.querySelectorAll('main p, article p')].filter(p => {
    const t = p.textContent.trim(); if (t.length < 80) return false;
    if (p.closest('nav, footer')) return false;
    const r = p.getBoundingClientRect(); return r.width > 120 && r.height > 10; });
  const groups = {};
  for (const p of ps) { const k = Math.round(p.getBoundingClientRect().x/8)*8; (groups[k]=groups[k]||[]).push(p); }
  const keys = Object.keys(groups).sort((a,b)=>groups[b].length-groups[a].length);
  const colP = keys.length ? groups[keys[0]] : [];
  let maxW = [];
  if (colP.length) { let el = colP[0];
    for (let i=0;i<8 && el;i++) { const mw = getComputedStyle(el).maxWidth; if (mw && mw!=='none') maxW.push(mw); el = el.parentElement; } }
  const ch = document.querySelector('.container-h');
  const containerH = ch ? +ch.getBoundingClientRect().width.toFixed(0) : null;

  // ---- card grids ----
  const cards = [];
  const scan = (el, d) => {
    if (d > 6 || cards.length > 8) return;
    for (const c of el.children) {
      if (['SCRIPT','STYLE','svg','CANVAS','A','P','H2','H3'].includes(c.tagName)) { scan(c, d+1); continue; }
      const cs = getComputedStyle(c); const r = c.getBoundingClientRect();
      if (cs.display.includes('grid') && c.children.length >= 3 && r.width > 320 && r.height > 120) {
        const kids = [...c.children];
        const hts = kids.map(k => k.getBoundingClientRect().height).filter(h => h > 40);
        if (hts.length >= 3) {
          const med = hts.slice().sort((a,b)=>a-b)[Math.floor(hts.length/2)];
          const uniform = hts.every(h => Math.abs(h-med) < med*0.45 + 30);
          const sameTag = new Set(kids.map(k=>k.tagName)).size <= 2;
          if (uniform && sameTag && !c.querySelector('canvas')) {
            const kc = kids.find(k => k.getBoundingClientRect().height > 40);
            const kcs = kc ? getComputedStyle(kc) : null;
            cards.push({tpl: cs.gridTemplateColumns.slice(0,110), gap: cs.gap, n: kids.length,
                        w: +r.width.toFixed(0), h: +r.height.toFixed(0),
                        cardCls: kc ? (kc.className||'').toString().replace(/\s+/g,' ').slice(0,60) : null,
                        cardBorder: kcs ? (kcs.borderTopWidth + ' ' + kcs.borderColor) : null,
                        cardRadius: kcs ? kcs.borderRadius : null, cardBg: kcs ? kcs.backgroundColor : null,
                        cardPad: kcs ? kcs.padding : null});
          }
        }
      }
      scan(c, d+1);
    }
  };
  scan(main, 0);

  // ---- footer entry ----
  const footer = document.querySelector('footer');
  const lastBlock = sec.length ? sec[sec.length-1] : null;
  let footerGap = null, footerBg = null;
  if (footer && lastBlock) { footerGap = +(footer.getBoundingClientRect().top - (lastBlock.y + lastBlock.h)).toFixed(0);
    footerBg = getComputedStyle(footer).backgroundColor; }

  // seams between consecutive blocks
  const seams = [];
  for (let i = 0; i < sec.length - 1; i++) {
    const a = sec[i], b = sec[i+1];
    const boundary = a.y + a.h;
    const band = bands.find(bd => Math.abs(bd.y - boundary) < 8) || null;
    const gap = +(b.y - boundary).toFixed(0);
    seams.push({from: a.tone, to: b.tone, gap,
                band: band ? {size: band.size, h: band.h} : null});
  }

  return {url: location.pathname, docH, vw: {w: innerWidth, h: innerHeight},
          hero, containerH, column: {x: keys.length ? +keys[0] : null, n: colP.length, maxW},
          cards: cards.slice(0,8), sections: sec.slice(0,18), pixelBands: bands.slice(0,14),
          seams, footer: {gap: footerGap, bg: footerBg}};
}
"""


def run(vw_name: str):
    w, h = VPS[vw_name]
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--force-color-profile=srgb"])
        ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=1,
                                  reduced_motion="no-preference")
        page = ctx.new_page()
        for route in ROUTES:
            slug = (route.strip("/") or "home").replace("/", "-")
            base = f"harch-{slug}-{vw_name}"
            try:
                page.goto(BASE + route, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(2500)
                doc_h = page.evaluate("document.documentElement.scrollHeight")
                y = 0
                while y < doc_h:
                    y = min(y + h * 0.6, doc_h)
                    page.evaluate(f"window.scrollTo(0,{y})")
                    page.wait_for_timeout(240)
                page.wait_for_timeout(700)
                data = page.evaluate(DRIFT_JS)
                if vw_name == "desktop":
                    page.screenshot(path=os.path.join(OUT, f"{base}-full.jpeg"),
                                    full_page=True, type="jpeg", quality=62)
                with open(os.path.join(OUT, f"{base}.json"), "w", encoding="utf-8") as fh:
                    json.dump(data, fh, indent=1, ensure_ascii=False)
                print(f"OK {base}: docH={data['docH']} heroGrid={data['hero'].get('grid') if data['hero'] else None} cards={len(data['cards'])} bands={len(data['pixelBands'])} seams={len(data['seams'])}")
            except Exception as exc:  # noqa: BLE001
                print(f"FAIL {base}: {exc}")
        ctx.close()
        browser.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--vw", required=True, choices=list(VPS))
    run(ap.parse_args().vw)
