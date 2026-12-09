#!/usr/bin/env python3
"""Chantier 91 — phase 3 : mesures DOM de la composition des page-heroes
internes (axes d'alignement réels, tailles, positions) pour trancher les
allégations VLM de la baseline avant de reconstruire la famille.
Sert sur le build local (serve_dev.py 8088)."""
import json, subprocess, sys

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8088"
subprocess.run(["agent-browser", "set", "viewport", "1440", "1000"], capture_output=True)

PAGES = ["/en/", "/en/platform", "/en/pqc", "/en/products",
         "/en/solutions", "/en/industries", "/en/services",
         "/en/resources", "/en/get-started", "/en/pricing",
         "/en/company/about", "/en/contact"]

JS = r"""JSON.stringify((function(){
  const r = (el)=>{ if(!el) return null; const b=el.getBoundingClientRect();
    return {x:Math.round(b.x), y:Math.round(b.y), w:Math.round(b.width), h:Math.round(b.height)}; };
  const gc = (el,prop)=> el ? getComputedStyle(el).getPropertyValue(prop) : null;
  const crumb = document.querySelector('.breadcrumb');
  const hero = document.querySelector('.page-hero') || document.querySelector('.hero');
  const copy = document.querySelector('.page-hero .hero-copy') || document.querySelector('.hero .hero-copy');
  const eye  = document.querySelector('.page-hero .eyebrow') || document.querySelector('.hero .eyebrow');
  const h1   = document.querySelector('.page-hero h1') || document.querySelector('.hero h1');
  const claim= document.querySelector('.page-hero .hero-claim') || document.querySelector('.hero .hero-sub');
  const cta  = document.querySelector('.page-hero .hero-cta') || document.querySelector('.hero .hero-cta');
  const btn1 = cta && cta.querySelector('a');
  const btn2 = cta && cta.querySelectorAll('a')[1];
  const proof= document.querySelector('.page-hero .hero-proof') || document.querySelector('.hero .hero-proof');
  const anchors = document.querySelector('.hero-anchors');
  const cont = hero && hero.querySelector('.container');
  return {
    crumb: r(crumb), hero: r(hero), cont: r(cont), copy: r(copy),
    eye: r(eye), eyeFs: gc(eye,'font-size'), eyeLs: gc(eye,'letter-spacing'),
    h1: r(h1), h1Fs: gc(h1,'font-size'), h1Ff: gc(h1,'font-family'), h1W: gc(h1,'font-weight'),
    claim: r(claim), claimFs: gc(claim,'font-size'),
    cta: r(cta), btn1: r(btn1), btn2: r(btn2),
    btn1Bg: gc(btn1,'background-color'), btn2Bg: gc(btn2,'background-color'),
    proof: r(proof), anchors: r(anchors),
    heroBg: gc(hero,'background-color'),
    scene: document.body.getAttribute('data-scene')
  };
})())"""

report = {}
for p in PAGES:
    subprocess.run(["agent-browser", "open", BASE + p], capture_output=True)
    subprocess.run(["agent-browser", "wait", "--load", "networkidle"], capture_output=True)
    raw = subprocess.run(["agent-browser", "eval", JS], capture_output=True, text=True).stdout.strip()
    try:
        facts = json.loads(json.loads(raw)) if raw.startswith('"') else json.loads(raw)
    except Exception:
        facts = {"parse_error": raw[:200]}
    report[p] = facts
    c = facts if "parse_error" not in facts else {}
    def g(k):
        v = c.get(k)
        return v.get("x") if isinstance(v, dict) else v
    print(p, "| eye.x=%s h1.x=%s claim.x=%s cta.x=%s btn1.x=%s | h1Fs=%s" % (
        g("eye"), g("h1"), g("claim"), g("cta"), g("btn1"),
        c.get("h1Fs")))

out = "/home/z/my-project/harch-security/qa/chantier91/captures/f91/page_hero_geometry.json"
with open(out, "w") as f:
    json.dump(report, f, indent=1, ensure_ascii=False)
print("saved:", out)
