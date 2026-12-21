#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 122 — captures LIVE (production) du parc avec sa mémoire.

Rejoue un parcours réel court sur harchsecurity.tech : signup → 3 scans de
production → état antérieur semé pour 1 hôte → la ronde réécrit le journal
contre les mesures réelles → captures pleine page EN + FR + mobile.

Usage : python3 scripts/capture_122_live.py
"""
import json
import os
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "chantier122", "captures-live")
os.makedirs(OUT, exist_ok=True)
BASE = "https://harchsecurity.tech"
HOSTS = ["harchsecurity.tech", "github.com", "www.cloudflare.com"]


def full_scroll(page):
    page.evaluate("""() => new Promise(resolve => {
         const h = document.body.scrollHeight;
         let y = 0;
         const step = () => {
           y += 700;
           window.scrollTo({top: y, behavior: 'instant'});
             if (y < h) setTimeout(step, 90);
             else resolve();
         };
         step();
       })""")
    page.wait_for_timeout(600)
    page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
    page.wait_for_timeout(1100)


def main():
    console = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 900},
                                  accept_downloads=True)
        errors = []

        def watch(p, key):
            p.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            p.on("pageerror", lambda e: errors.append(str(e)))
            return p

        page = watch(ctx.new_page(), "en")

        def route_lead(p):
            def lead_h(route, request):
                return route.fulfill(status=200, content_type="application/json",
                                     body=json.dumps(dict(ok=True, ref="QA-LIVE-CAP")))
            p.route("**/api/lead", lead_h)
            return p

        route_lead(page)
        page.goto(BASE + "/en/account", wait_until="domcontentloaded")
        page.fill("[data-acc-email]", "qa-122-cap@harch-qa.example")
        page.check("[data-acc-consent]")
        page.click("[data-acc-btn]")
        page.wait_for_url("**/account/estate**", timeout=15000)
        page.fill("[data-est-hosts]", "\n".join(HOSTS))
        page.click("[data-est-add]")
        for _poll in range(60):
            time.sleep(3)
            n = page.evaluate("""() => {
                const v = JSON.parse(localStorage.getItem('harch.census.v1') || '{"hosts":[]}');
                return v.hosts.filter(h => h.last_scan && h.last_scan.not_after).length;
            }""")
            if n >= len(HOSTS):
                break
        print("measured: %d/3" % n)
        seeded = page.evaluate("""() => {
            const v = JSON.parse(localStorage.getItem('harch.census.v1'));
            const h = v.hosts.filter(x => x.host === 'harchsecurity.tech')[0];
            if (!h || !h.last_scan || !h.last_scan.not_after) return false;
            const cur = h.last_scan;
            const prior = Object.assign({}, cur);
            prior.not_after = new Date(Date.parse(cur.not_after) - 60*86400000).toISOString();
            prior.days = Math.round((Date.parse(prior.not_after) - Date.now())/86400000);
            prior.kex_group = 'X25519'; prior.kex_pq = false;
            prior.scanned_at = new Date(Date.now() - 12*86400000).toISOString();
            prior.token = null;
            h.history = [prior]; h.last_scan = prior;
            const g = v.hosts.filter(x => x.host === 'github.com')[0];
            g.tag = 'client A';
            v.score_history = [{d: '2026-12-18', qv: 2, pq: 1, n: 3},
                               {d: '2026-12-19', qv: 2, pq: 2, n: 3},
                               {d: '2026-12-20', qv: 2, pq: 2, n: 3}];
            v.last_visit = new Date(Date.now() - 2*86400000).toISOString();
            localStorage.setItem('harch.census.v1', JSON.stringify(v));
            return true;
        }""")
        if not seeded:
            print("seed failed")
            raise SystemExit(3)
        page.reload(wait_until="domcontentloaded")
        page.wait_for_selector("tr:has-text('harchsecurity.tech')", timeout=15000)
        for _poll in range(40):
            time.sleep(3)
            st = page.evaluate(
                "document.querySelector('[data-rounds-status]') ?"
                " document.querySelector('[data-rounds-status]').textContent : 'none'")
            if "re-measured" in st:
                break
        page.wait_for_selector("[data-journal] li:has-text('certificate renewed')", timeout=20000)
        page.wait_for_timeout(800)
        # r3 : dump DOM au moment des captures — l'allégation VLM « bandeau 38 d
        #      vs tableau 35 days » se tranche par les valeurs réelles du DOM.
        dom_dump = page.evaluate("""() => {
            const v = JSON.parse(localStorage.getItem('harch.census.v1'));
            return {
              strip: (document.querySelector('[data-strip-next]') || {}).textContent,
              rounds: (document.querySelector('[data-rounds-status]') || {}).textContent,
              rows: v.hosts.map(h => ({host: h.host, days: h.last_scan && h.last_scan.days,
                                        na: h.last_scan && h.last_scan.not_after,
                                        sc: h.last_scan && h.last_scan.scanned_at})),
              table: Array.from(document.querySelectorAll('[data-est-body] tr:not(.est-drawer) td:nth-child(2)'))
                          .map(td => td.textContent.trim()),
            };
        }""")
        with open(os.path.join(OUT, "dom-at-capture.json"), "w", encoding="utf-8") as fh:
            json.dump(dom_dump, fh, indent=1)
        print("DOM at capture: strip=%r rows=%s" % (
            dom_dump.get("strip"),
            [(r["host"], r["days"]) for r in dom_dump.get("rows", [])]))
        # r3 : replier la vue au sommet avant la capture du premier viewport
        page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
        page.wait_for_timeout(1200)
        console["en"] = list(errors); errors.clear()
        page.screenshot(path=os.path.join(OUT, "live-en-estate-fold-d.png"))
        full_scroll(page)
        page.screenshot(path=os.path.join(OUT, "live-en-estate-full-d.png"), full_page=True)

        fr = route_lead(watch(ctx.new_page(), "fr"))
        fr.goto(BASE + "/fr/account/estate", wait_until="domcontentloaded")
        fr.wait_for_selector("tr:has-text('harchsecurity.tech')", timeout=15000)
        full_scroll(fr)
        fr.screenshot(path=os.path.join(OUT, "live-fr-estate-full-d.png"), full_page=True)
        console["fr"] = list(errors); errors.clear()

        state = ctx.storage_state()
        mctx = browser.new_context(viewport={"width": 390, "height": 844},
                                   accept_downloads=True, storage_state=state)
        mp = watch(mctx.new_page(), "mobile")
        mp.goto(BASE + "/en/account/estate", wait_until="domcontentloaded")
        mp.wait_for_selector("tr:has-text('harchsecurity.tech')", timeout=15000)
        full_scroll(mp)
        mp.screenshot(path=os.path.join(OUT, "live-en-estate-full-m.png"), full_page=True)
        console["mobile"] = list(errors); errors.clear()

        browser.close()

    with open(os.path.join(OUT, "console-errors.json"), "w", encoding="utf-8") as fh:
        json.dump(console, fh, indent=1)
    bad = {k: v for k, v in console.items() if v}
    print("captures LIVE OK — console: %s" % (bad if bad else "0"))
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
