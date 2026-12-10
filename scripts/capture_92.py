#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 92 — passe perfection : captures déterministes des pages argent
et des couches 91, desktop 1440x1000 + mobile 390x844, EN+FR, états interactifs
(overlay The Chain, filtres A–Z), avec faits DOM (console, overflow, scroll)."""
import json
import os
import subprocess
import time

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/qa/chantier92/captures"
os.makedirs(OUT, exist_ok=True)

# name, url, scroll_selector_or_None (scroll to selector before screenshot)
DESKTOP = [
    ("en-home", "/en/", None),
    ("en-platform", "/en/platform", None),
    ("en-products", "/en/products", None),
    ("en-products-az", "/en/products", "[data-view-az]"),
    ("en-pqc-assessment", "/en/pqc-assessment", None),
    ("en-pqc-scan", "/en/pqc-scan", None),
    ("en-proof", "/en/proof", None),
    ("en-crypto-intelligence", "/en/crypto-intelligence", None),
    ("en-method", "/en/method", None),
    ("en-contact", "/en/contact", None),
    ("en-about", "/en/about", None),
    ("en-pricing", "/en/pricing", None),
    ("fr-home", "/fr/", None),
    ("fr-platform", "/fr/platform", None),
    ("fr-products", "/fr/products", None),
    ("fr-pqc-assessment", "/fr/pqc-assessment", None),
    ("fr-pqc-scan", "/fr/pqc-scan", None),
    ("fr-proof", "/fr/proof", None),
    ("fr-contact", "/fr/contact", None),
]

MOBILE = [
    ("en-home-m", "/en/"),
    ("en-platform-m", "/en/platform"),
    ("en-products-m", "/en/products"),
    ("en-pqc-assessment-m", "/en/pqc-assessment"),
    ("en-pqc-scan-m", "/en/pqc-scan"),
    ("en-contact-m", "/en/contact"),
    ("fr-home-m", "/fr/"),
    ("fr-products-m", "/fr/products"),
]


def ab(*args, timeout=120):
    return subprocess.run(["agent-browser", *args], capture_output=True,
                           text=True, timeout=timeout)


def wait_ready():
    for _ in range(60):
        r = ab("open", BASE + "/robots.txt")
        if r.returncode == 0:
            return True
        time.sleep(0.5)
    return False


def dom_facts(label, url):
    """Console errors + horizontal overflow + scroll dims, via JS eval."""
    r = ab("console")
    errors = []
    try:
        for ln in (r.stdout or "").splitlines():
            ln = ln.strip()
            if ln and ("error" in ln.lower() or "ERR" in ln):
                errors.append(ln[:160])
    except Exception:
        pass
    o = ab("eval", "JSON.stringify({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,sh:document.documentElement.scrollHeight,imgs:document.images.length,h1:document.querySelectorAll('h1').length})"
           )
    facts = {"label": label, "url": url, "console_errors": errors[:5]}
    try:
        facts.update(json.loads((o.stdout or "{}").strip()))
    except Exception:
        facts["eval_error"] = (o.stderr or o.stdout or "")[:120]
    return facts


def capture(name, url, scroll_sel=None, full=False):
    ab("open", BASE + url)
    ab("wait", "--load", "networkidle")
    time.sleep(0.8)
    if scroll_sel:
        ab("scrollintoview", scroll_sel)
        time.sleep(0.9)
    shot = "%s/%s.png" % (OUT, name) + ("" if not full else "")
    if full:
        ab("screenshot", "--full-page", shot)
    else:
        ab("screenshot", shot)
    f = dom_facts(name, url)
    with open("%s/%s.dom.json" % (OUT, name), "w") as fh:
        json.dump(f, fh, ensure_ascii=False, indent=1)
    print("  %s (sw=%s, h1=%s, errs=%d)" % (name, f.get("sw"), f.get("h1"),
                                             len(f.get("console_errors", []))))


def main():
    assert wait_ready(), "server not reachable"
    print("== DESKTOP 1440x1000 ==")
    ab("set", "viewport", "1440", "1000")
    for name, url, sel in DESKTOP:
        capture(name, url, sel)
    # full-page on the 4 core money pages
    for name, url in [("en-home-full", "/en/"), ("en-platform-full", "/en/platform"),
                      ("en-products-full", "/en/products"), ("fr-home-full", "/fr/")]:
        capture(name, url, None, full=True)

    print("== INTERACTIVE STATES ==")
    # The Chain overlay open (desktop)
    ab("open", BASE + "/en/")
    ab("wait", "--load", "networkidle")
    ab("click", "[data-open-nav]")
    time.sleep(1.0)
    ab("screenshot", "%s/en-chain-open.png" % OUT)
    print("  en-chain-open")
    ab("click", "[data-close-nav]") if ab("eval", "!!document.querySelector('[data-close-nav]')").stdout.strip() == "true" else ab("press", "Escape")
    time.sleep(0.5)

    # A-Z view activated on products hub
    ab("open", BASE + "/en/products")
    ab("wait", "--load", "networkidle")
    ab("scrollintoview", "[data-view-az]")
    time.sleep(0.5)
    ab("click", "[data-view-az]")
    time.sleep(0.9)
    ab("screenshot", "%s/en-products-az-active.png" % OUT)
    print("  en-products-az-active")
    # filter chip Identity Security
    chip = ab("eval", "(()=>{const c=[...document.querySelectorAll('.az-chip,[data-filter]')];const id=c.find(x=>/identity/i.test(x.textContent));if(id){id.click();return 'clicked: '+id.textContent.trim()}return 'not found'})()")
    print("  chip:", (chip.stdout or "").strip()[:80])
    time.sleep(0.7)
    ab("screenshot", "%s/en-products-az-filter.png" % OUT)
    print("  en-products-az-filter")

    print("== MOBILE 390x844 ==")
    ab("set", "viewport", "390", "844")
    for name, url in MOBILE:
        capture(name, url)
    # The Chain open on mobile
    ab("open", BASE + "/en/")
    ab("wait", "--load", "networkidle")
    ab("click", "[data-open-nav]")
    time.sleep(1.0)
    ab("screenshot", "%s/en-chain-open-m.png" % OUT)
    print("  en-chain-open-m")

    ab("set", "viewport", "1440", "1000")
    print("DONE — captures in", OUT)


if __name__ == "__main__":
    main()
