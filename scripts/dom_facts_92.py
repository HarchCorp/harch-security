#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 92 — faits DOM (double-pass, eval JSON décodé correctement)."""
import json
import os
import subprocess
import time

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/qa/chantier92/captures"

PAGES = [
    ("en-home", "/en/"), ("en-platform", "/en/platform"),
    ("en-products", "/en/products"), ("en-pqc-assessment", "/en/pqc-assessment"),
    ("en-pqc-scan", "/en/pqc-scan"), ("en-proof", "/en/proof"),
    ("en-crypto-intelligence", "/en/crypto-intelligence"), ("en-method", "/en/method"),
    ("en-contact", "/en/contact"), ("en-about", "/en/about"),
    ("en-pricing", "/en/pricing"),
    ("fr-home", "/fr/"), ("fr-platform", "/fr/platform"),
    ("fr-products", "/fr/products"), ("fr-pqc-assessment", "/fr/pqc-assessment"),
    ("fr-pqc-scan", "/fr/pqc-scan"), ("fr-proof", "/fr/proof"),
    ("fr-contact", "/fr/contact"),
]

JS = ("(()=>{const d=document.documentElement;const ov=[...document.querySelectorAll('*')]"
      ".filter(e=>{const s=getComputedStyle(e);return s.overflowX!=='visible'});"
      "return JSON.stringify({sw:d.scrollWidth,cw:d.clientWidth,sh:d.scrollHeight,"
      "h1:document.querySelectorAll('h1').length,"
      "imgs:document.images.length,"
      "btn:document.querySelectorAll('a.btn,button.btn,[class*=btn]').length})})()")


def ab(*args):
    return subprocess.run(["agent-browser", *args], capture_output=True, text=True, timeout=120)


def main():
    ok = 0
    bad = []
    ab("set", "viewport", "1440", "1000")
    for name, url in PAGES:
        ab("open", BASE + url)
        ab("wait", "--load", "networkidle")
        time.sleep(0.5)
        r = ab("eval", JS)
        raw = (r.stdout or "").strip()
        try:
            facts = json.loads(json.loads(raw))  # double-encoded
        except Exception:
            try:
                facts = json.loads(raw)
            except Exception:
                facts = {"parse_error": (raw or r.stderr or "")[:150]}
        cons = ab("console")
        errs = [l.strip()[:150] for l in (cons.stdout or "").splitlines()
                if l and ("error" in l.lower())]
        facts["console_errors"] = errs[:5]
        overflow = facts.get("sw", 0) > facts.get("cw", 0) + 1
        status = "OVERFLOW" if overflow else ("H1!=1" if facts.get("h1") != 1 else "OK")
        if status == "OK" and not errs:
            ok += 1
        else:
            bad.append((name, status, errs[:2]))
        print("%-24s sw=%s cw=%s h1=%s errs=%d %s" % (
            name, facts.get("sw"), facts.get("cw"), facts.get("h1"),
            len(errs), status if status != "OK" else ""))
        with open("%s/%s.dom.json" % (OUT, name), "w") as f:
            json.dump(facts, f, ensure_ascii=False, indent=1)
    print("== %d/%d clean ==" % (ok, len(PAGES)))
    for b in bad:
        print("ISSUE:", b)


if __name__ == "__main__":
    main()
