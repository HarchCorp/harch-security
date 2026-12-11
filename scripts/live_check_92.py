#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 92 — checklist post-push sur PRODUCTION (harchsecurity.tech).
Capture les 6 zones corrigées en live + faits DOM."""
import json
import os
import subprocess
import time

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/qa/chantier92/captures/live"
os.makedirs(OUT, exist_ok=True)


def ab(*args):
    return subprocess.run(["agent-browser", *args], capture_output=True,
                          text=True, timeout=180)


def main():
    # 1. theme toggle live (dark + light)
    ab("set", "viewport", "1440", "1000")
    ab("open", BASE + "/en/")
    ab("wait", "--load", "networkidle")
    time.sleep(4)
    r = ab("eval", "(()=>{const b=document.querySelector('.theme-toggle');if(!b)return 'NO TOGGLE';const sun=b.querySelector('.theme-toggle-sun');const cs=sun?getComputedStyle(sun).display:'?';return JSON.stringify({sun:cs,dot:!!b.querySelector('.theme-toggle-dot'),title:b.getAttribute('title')})})()")
    print("toggle-dark:", (r.stdout or '').strip()[:140])
    ab("screenshot", OUT + "/live-en-home.png")
    ab("click", ".theme-toggle")
    time.sleep(1)
    r = ab("eval", "(()=>{const b=document.querySelector('.theme-toggle');const m=b.querySelector('.theme-toggle-moon');return JSON.stringify({theme:document.documentElement.getAttribute('data-theme'),moon:getComputedStyle(m).display})})()")
    print("toggle-light:", (r.stdout or '').strip()[:120])
    ab("screenshot", OUT + "/live-en-home-light.png")
    ab("click", ".theme-toggle")
    time.sleep(0.6)

    # 2. chain desktop live
    ab("open", BASE + "/en/products")
    ab("wait", "--load", "networkidle")
    time.sleep(1.5)
    r = ab("eval", "(()=>{const p=document.querySelector('.viz--chain-mini path.viz-link');const r2=document.querySelectorAll('.viz--chain-mini rect')[1].getBBox();const b=p.getBBox();return JSON.stringify({arrow:[Math.round(b.x),Math.round(b.width)],box2x:Math.round(r2.x)})})()")
    print("chain-geometry:", (r.stdout or '').strip()[:120])
    ab("scrollintoview", ".chain-wrap")
    time.sleep(0.8)
    ab("screenshot", OUT + "/live-en-products-chain.png")

    # 3. FR assessment anchor live
    ab("open", BASE + "/fr/pqc-assessment")
    ab("wait", "--load", "networkidle")
    time.sleep(1)
    r = ab("eval", "(()=>{const a=document.querySelector('.hero-anchors a');const c=document.querySelector('.hero-cta');return JSON.stringify({ax:Math.round(a.getBoundingClientRect().x),cx:Math.round(c.getBoundingClientRect().x)})})()")
    print("anchor-align:", (r.stdout or '').strip()[:100])
    ab("screenshot", OUT + "/live-fr-assessment.png")

    # 4. mobile chain list live
    ab("set", "viewport", "390", "844")
    ab("open", BASE + "/fr/products")
    ab("wait", "--load", "networkidle")
    time.sleep(1.5)
    r = ab("eval", "(()=>{const m=document.querySelector('.chain-m');const t=m.querySelector('.chain-m-t');return JSON.stringify({list:getComputedStyle(m).display,fs:getComputedStyle(t).fontSize,sw:document.documentElement.scrollWidth})})()")
    print("chain-mobile:", (r.stdout or '').strip()[:120])
    ab("scrollintoview", ".chain-wrap")
    time.sleep(0.8)
    ab("screenshot", OUT + "/live-fr-products-chain-m.png")

    # 5. terminal foot live
    ab("set", "viewport", "1440", "1000")
    ab("open", BASE + "/en/")
    ab("wait", "--load", "networkidle")
    time.sleep(4)
    r = ab("eval", "(()=>{const f=document.querySelector('.v26-term__foot');return JSON.stringify({h:Math.round(f.getBoundingClientRect().height),note:f.querySelector('span').textContent.slice(0,40)})})()")
    print("terminal-foot:", (r.stdout or '').strip()[:120])
    ab("screenshot", OUT + "/live-terminal.png")

    # 6. console errors on live home
    c = ab("console")
    errs = [l for l in (c.stdout or "").splitlines() if "error" in l.lower()]
    print("console-errors:", len(errs))
    print("LIVE CHECK DONE")


if __name__ == "__main__":
    main()
