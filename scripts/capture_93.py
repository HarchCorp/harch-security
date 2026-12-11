#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 93 — captures déterministes des nouvelles zones c93 :
hero rotor, carrousel « The signal », emphase vision, split « left to
secure », cartes dog-ear, colonne « Latest notes » de l'overlay.
Desktop 1440×1000 + mobile 390×844, EN+FR, avec faits DOM."""
import json
import os
import subprocess
import time

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/qa/chantier93/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = [
    ("en-home", "/en/"),
    ("fr-home", "/fr/"),
]

MOBILE = [
    ("en-home-m", "/en/"),
    ("fr-home-m", "/fr/"),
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
    o = ab("eval", "JSON.stringify({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,sh:document.documentElement.scrollHeight,h1:document.querySelectorAll('h1').length})")
    cons = ab("console")
    errs = [l.strip()[:150] for l in (cons.stdout or "").splitlines()
            if l and "error" in l.lower()]
    facts = {"label": label, "url": url, "console_errors": errs[:5]}
    try:
        facts.update(json.loads(json.loads((o.stdout or "").strip())))
    except Exception:
        try:
            facts.update(json.loads((o.stdout or "").strip()))
        except Exception:
            facts["eval_error"] = (o.stderr or o.stdout or "")[:120]
    return facts


def capture(name, url):
    ab("open", BASE + url)
    ab("wait", "--load", "networkidle")
    time.sleep(1.2)
    shot = "%s/%s.png" % (OUT, name)
    ab("screenshot", shot)
    f = dom_facts(name, url)
    with open("%s/%s.dom.json" % (OUT, name), "w") as fh:
        json.dump(f, fh, ensure_ascii=False, indent=1)
    print("  %s (sw=%s, h1=%s, errs=%d)" % (name, f.get("sw"), f.get("h1"),
                                             len(f.get("console_errors", []))))


def zone_shot(name, url, selector, extra_scroll=0):
    """Scroll a zone into view then shoot — for sections below the fold."""
    ab("open", BASE + url)
    ab("wait", "--load", "networkidle")
    time.sleep(0.8)
    ab("scrollintoview", selector)
    time.sleep(0.9)
    if extra_scroll:
        ab("eval", "window.scrollBy(0,%d)" % extra_scroll)
        time.sleep(0.6)
    shot = "%s/%s.png" % (OUT, name)
    ab("screenshot", shot)
    print("  %s" % name)


def main():
    assert wait_ready(), "server not reachable"
    print("== ZONES c93 — desktop 1440x1000 ==")
    ab("set", "viewport", "1440", "1000")
    for name, url in DESKTOP:
        capture(name, url)
    # rotor mid-swap: wait 5s so the second rotor state shows
    ab("open", BASE + "/en/")
    ab("wait", "--load", "networkidle")
    time.sleep(5.2)
    ab("screenshot", "%s/en-home-rotor2.png" % OUT)
    print("  en-home-rotor2 (rotor state 2)")
    # zones below the fold
    zone_shot("en-signal", "/en/", ".c93-signal")
    zone_shot("en-signal-filtered", "/en/", ".c93-signal")  # before filter below
    ab("open", BASE + "/en/")
    ab("wait", "--load", "networkidle")
    time.sleep(0.6)
    ab("eval", "(()=>{const t=document.querySelector('[data-sig-tag=pqc]');if(t){t.click();return t.textContent}return 'missing'})()")
    time.sleep(0.7)
    ab("scrollintoview", ".c93-signal")
    time.sleep(0.5)
    ab("screenshot", "%s/en-signal-pqc.png" % OUT)
    print("  en-signal-pqc (tag filter active)")
    zone_shot("en-vision-emph", "/en/", ".vision-sec")
    zone_shot("en-left-to-secure", "/en/", ".c93-more")
    zone_shot("en-record-cards", "/en/", ".c93-record")
    # overlay open — Latest notes column
    ab("open", BASE + "/en/")
    ab("wait", "--load", "networkidle")
    ab("click", "[data-open-nav]")
    time.sleep(1.2)
    ab("screenshot", "%s/en-chain-news.png" % OUT)
    print("  en-chain-news (overlay + Latest notes)")
    ab("press", "Escape")
    time.sleep(0.6)

    print("== ZONES c93 — mobile 390x844 ==")
    ab("set", "viewport", "390", "844")
    for name, url in MOBILE:
        capture(name, url)
    zone_shot("en-signal-m", "/en/", ".c93-signal")
    zone_shot("en-record-m", "/en/", ".c93-record")
    zone_shot("en-more-m", "/en/", ".c93-more")
    # overlay on mobile (news col hidden by CSS — verify nav-only)
    ab("open", BASE + "/en/")
    ab("wait", "--load", "networkidle")
    ab("click", "[data-open-nav]")
    time.sleep(1.0)
    ab("screenshot", "%s/en-chain-m.png" % OUT)
    print("  en-chain-m")

    ab("set", "viewport", "1440", "1000")
    print("DONE — captures in", OUT)


if __name__ == "__main__":
    main()
