#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Probe : why don't the rounds fire after the seeded reload?"""
import json
import os
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8090
BASE = "http://127.0.0.1:%d" % PORT

server = subprocess.Popen([sys.executable, os.path.join(ROOT, "scripts", "serve_with_api.py"), str(PORT)],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try:
            import urllib.request
            urllib.request.urlopen(BASE + "/en/", timeout=1).read(64)
            break
        except Exception:
            time.sleep(0.2)

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_context(viewport={"width": 1440, "height": 900}).new_page()
        page.goto(BASE + "/en/account", wait_until="domcontentloaded")
        page.evaluate(r"""() => {
            localStorage.setItem('harch.census.v1', JSON.stringify({
              v: 2, email: 'probe@x.example', name: 'probe',
              created_at: new Date().toISOString(),
              last_visit: new Date(Date.now() - 2*86400000).toISOString(),
              journal: [], score_history: [{d:'2026-12-19',qv:1,pq:1,n:1},{d:'2026-12-20',qv:1,pq:1,n:1}],
              hosts: [{host: 'harchsecurity.tech', tag: '', added_at: new Date().toISOString(),
                       last_scan: {not_after: '2027-03-05T01:41:02Z', days: 74,
                                   tls: 'TLSv1.3', cipher: 'TLS_AES_128_GCM_SHA256',
                                   kex_group: 'X25519', kex_pq: false, qv: 1,
                                   issuer: 'Let\'s Encrypt', subject: 'x',
                                   scanned_at: new Date(Date.now() - 12*86400000).toISOString(),
                                   elapsed_ms: 200, token: null},
                       history: []}]
            }));
        }""")
        page.goto(BASE + "/en/account/estate", wait_until="domcontentloaded")
        for i in range(20):
            time.sleep(2)
            st = page.evaluate("document.querySelector('[data-rounds-status]') ? document.querySelector('[data-rounds-status]').textContent : 'none'")
            vault = page.evaluate("""() => {
                const v = JSON.parse(localStorage.getItem('harch.census.v1'));
                return JSON.stringify({sc: v.hosts[0].last_scan.scanned_at,
                                       hist: v.hosts[0].history.length,
                                       not_after: v.hosts[0].last_scan.not_after,
                                       err: v.hosts[0].last_scan.error || null,
                                       journal: v.journal.map(e => e.k)});
            }""")
            print("t=%2ds status=%r vault=%s" % ((i + 1) * 2, st[:70], vault[:200]))
        browser.close()
finally:
    server.terminate()
    server.wait(timeout=5)
