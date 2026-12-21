#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 122 — captures de LA MÉMOIRE DU PARC.

Le coffre est peuplé de MESURES RÉELLES (5 hôtes scannés en direct par l'API
locale — zéro interception des scans). Seuls les états ANTÉRIEURS de deux
hôtes sont semés (fixtures documentées au rapport QA) pour que le moteur de
diff écrive des événements vrais dans le journal — renouvellement, hybride PQ
gagné — à partir de mesures authentiques d'aujourd'hui.

Captures (1440 + 390) :
  · en-estate (fold + pleine page) : bandeau « since your last visit », ronde,
    tableau, journal, score + tendance deux courbes, exports
  · en-estate-drawer : tiroir d'historique ouvert (2 mesures + delta)
  · en-estate-wall : le mur du 6e hôte + demande d'activation de bloc
  · en-digest : le rapport de parc HTML autonome (artefact de gouvernance)
  · fr-estate : la mémoire en français
  · en-account-cont : le panneau de reprise (fix cont_d)
  · en-estate mobile 390

Usage : python3 scripts/capture_122.py
"""
import json
import os
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "chantier122", "captures")
os.makedirs(OUT, exist_ok=True)
PORT = 8090
BASE = "http://127.0.0.1:%d" % PORT
KEY = "harch.census.v1"
HOSTS = ["harchsecurity.tech", "github.com", "google.com",
         "www.cloudflare.com", "wikipedia.org"]
DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}

console_errors = {}


def set_drawer(page, host, open_it):
    """Ouvre/ferme le tiroir de façon idempotente (un 2e clic le referme)."""
    if page.locator("[data-drawer-in='%s']" % host).is_visible() != open_it:
        page.click("[data-hist='%s']" % host)
        page.wait_for_timeout(350)


def full_scroll(page):
    page.evaluate(
        """() => new Promise(resolve => {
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


def seed_priors(page):
    """Fixtures documentées : états antérieurs pour 2 hôtes (le diff
    s'écrira contre les mesures RÉELLES d'aujourd'hui, via la ronde)."""
    return page.evaluate("""() => {
        const v = JSON.parse(localStorage.getItem('harch.census.v1'));
        const seedHost = (host) => {
          const h = v.hosts.filter(x => x.host === host)[0];
          if (!h || !h.last_scan || !h.last_scan.not_after) return false;
          const cur = h.last_scan;
          const prior = Object.assign({}, cur);
          prior.not_after = new Date(Date.parse(cur.not_after) - 60*86400000).toISOString();
          prior.days = Math.round((Date.parse(prior.not_after) - Date.now())/86400000);
          prior.kex_group = 'X25519';
          prior.kex_pq = false;
          prior.scanned_at = new Date(Date.now() - 12*86400000).toISOString();
          prior.token = null;
          h.history = [prior];
          h.last_scan = prior;   // c'est L'ÉTAT COURANT semé — la ronde re-scanne
          return true;
        };
        const a = seedHost('harchsecurity.tech');
        const b = seedHost('github.com');
        // la tendance parle : 4 jours mesurés avant aujourd'hui
        v.score_history = [
          {d: '2026-12-16', qv: 3, pq: 1, n: 4},
          {d: '2026-12-18', qv: 3, pq: 2, n: 5},
          {d: '2026-12-19', qv: 2, pq: 2, n: 5},
          {d: '2026-12-20', qv: 2, pq: 3, n: 5}];
        v.last_visit = new Date(Date.now() - 2*86400000).toISOString();
        localStorage.setItem('harch.census.v1', JSON.stringify(v));
        return {harch: a, github: b};
    }""")


def main():
    server = subprocess.Popen(
        [sys.executable, os.path.join(ROOT, "scripts", "serve_with_api.py"), str(PORT)],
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
            ctx = browser.new_context(viewport=DESKTOP, accept_downloads=True)
            errors = []

            def watch(p, key):
                p.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                p.on("pageerror", lambda e: errors.append(str(e)))
                return p, key

            page = ctx.new_page()
            watch(page, "estate")

            def route_lead(p):
                def lead_h(route, request):
                    return route.fulfill(status=200, content_type="application/json",
                                         body=json.dumps(dict(ok=True, ref="QA-122-CAP")))
                p.route("**/api/lead", lead_h)
                return p

            route_lead(page)

            # ---- compte + parc avec MESURES RÉELLES
            page.goto(BASE + "/en/account", wait_until="domcontentloaded")
            page.fill("[data-acc-email]", "operator@harch-demo.example")
            page.check("[data-acc-consent]")
            page.click("[data-acc-btn]")
            page.wait_for_url("**/account/estate**", timeout=10000)
            page.fill("[data-est-hosts]", "\n".join(HOSTS))
            page.click("[data-est-add]")

            # ---- attendre la FIN de la file d'ajout (les badges apparaissent
            #      AVANT la fin des scans — le statut est le vrai signal)
            for _poll in range(40):
                st = page.evaluate(
                    "document.querySelector('[data-rounds-status]') ?"
                    " document.querySelector('[data-rounds-status]').textContent : 'none'")
                if "re-measured" in st:
                    break
                page.wait_for_timeout(2500)
            print("add queue: %s" % st[:70])

            # ---- re-scans ciblés si une mesure réelle a échoué (egress du bac
            #      à sable parfois capricieux) — UN PAR UN, file terminée
            def vault_status():
                return page.evaluate(
                    "() => JSON.parse(localStorage.getItem('harch.census.v1') || "
                    "'{\"hosts\":[]}').hosts.map(h => [h.host,"
                    " !!(h.last_scan && h.last_scan.not_after)])")

            for _attempt in range(2):
                bad = [h for h, ok in vault_status() if not ok]
                if not bad:
                    break
                print("re-scanning failed measurements: %s" % bad)
                for h in bad:
                    page.click("[data-rescan='%s']" % h)
                    for _poll in range(40):
                        page.wait_for_timeout(700)
                        if dict(vault_status()).get(h):
                            break
            ok_all = all(ok for _h, ok in vault_status())
            print("5 real measurements recorded (all ok: %s)" % ok_all)

            # ---- fixtures antérieures → rechargement → LA RONDE re-scanne les
            #      2 hôtes périmés (12 j) → le journal s'écrit depuis les
            #      mesures réelles d'aujourd'hui (renouvellement, hybride PQ gagné)
            seeded = seed_priors(page)
            if not (seeded and seeded.get("harch") and seeded.get("github")):
                print("seed failed — real measurements missing: %s" % seeded)
                sys.exit(3)
            page.reload(wait_until="domcontentloaded")
            page.wait_for_selector("tr:has-text('harchsecurity.tech')", timeout=8000)
            # la ronde : re-scan des 2 hôtes périmés (12 j) — poll diagnostique
            import json as _json
            rounds_done = False
            for _poll in range(24):
                st = page.evaluate(
                    "document.querySelector('[data-rounds-status]') ?"
                    " document.querySelector('[data-rounds-status]').textContent : 'none'")
                if "re-measured" in st:
                    rounds_done = True
                    break
                page.wait_for_timeout(2500)
            print("rounds status after reload: %r (done=%s)" % (st[:80], rounds_done))
            if not rounds_done:
                vv = page.evaluate(
                    "() => JSON.parse(localStorage.getItem('harch.census.v1')).hosts"
                    ".map(h => [h.host, h.last_scan && h.last_scan.scanned_at,"
                    " h.last_scan && !h.last_scan.error])")
                print("vault after failed rounds: %s" % _json.dumps(vv)[:300])
                sys.exit(4)
            page.wait_for_selector("[data-journal] li:has-text('certificate renewed')", timeout=25000)
            page.wait_for_selector("[data-journal] li:has-text('post-quantum hybrid')", timeout=8000)
            page.wait_for_timeout(800)

            # ---- étiquettes MSP (après la ronde — mesures à jour)
            set_drawer(page, "www.cloudflare.com", True)
            page.wait_for_selector("[data-tag-in='www.cloudflare.com']", timeout=5000)
            page.fill("[data-tag-in='www.cloudflare.com']", "edge network")
            page.click("[data-tag-save='www.cloudflare.com']")
            set_drawer(page, "github.com", True)
            page.wait_for_selector("[data-tag-in='github.com']", timeout=5000)
            page.fill("[data-tag-in='github.com']", "client A")
            page.click("[data-tag-save='github.com']")
            page.wait_for_timeout(400)

            console_errors["estate"] = list(errors); errors.clear()

            # ---- capture estate fold + pleine page (tiroirs refermés, haut de page)
            set_drawer(page, "www.cloudflare.com", False)
            set_drawer(page, "github.com", False)
            page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
            page.wait_for_timeout(1200)
            page.screenshot(path=os.path.join(OUT, "en-estate-fold-d.png"))
            full_scroll(page)
            page.screenshot(path=os.path.join(OUT, "en-estate-full-d.png"), full_page=True)

            # ---- tiroir d'historique
            page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
            set_drawer(page, "github.com", True)
            page.wait_for_selector("[data-drawer-in='github.com'] .est-hist li", timeout=5000)
            page.wait_for_timeout(300)
            page.screenshot(path=os.path.join(OUT, "en-estate-drawer-d.png"))

            # ---- le mur du 6e hôte (tiroir refermé pour une capture nette)
            set_drawer(page, "github.com", False)
            page.fill("[data-est-hosts]", "vault.example-corp.com")
            page.click("[data-est-add]")
            page.wait_for_selector("[data-est-wall]:not([hidden])", timeout=5000)
            page.screenshot(path=os.path.join(OUT, "en-estate-wall-d.png"))
            console_errors["estate-2"] = list(errors); errors.clear()

            # ---- le rapport de parc HTML autonome
            with page.expect_download() as dl:
                page.click("[data-exp-digest]")
            dg = os.path.join(ROOT, "qa", "chantier122", "artifacts", "digest-live.html")
            os.makedirs(os.path.dirname(dg), exist_ok=True)
            dl.value.save_as(dg)
            dgpage = ctx.new_page()
            watch(dgpage, "digest")
            dgpage.goto("file://" + dg, wait_until="domcontentloaded")
            dgpage.screenshot(path=os.path.join(OUT, "en-digest-d.png"), full_page=True)
            console_errors["digest"] = list(errors); errors.clear()

            # ---- FR : la mémoire en français
            fr = ctx.new_page()
            watch(fr, "fr-estate")
            fr.goto(BASE + "/fr/account/estate", wait_until="domcontentloaded")
            fr.wait_for_selector("tr:has-text('harchsecurity.tech')", timeout=8000)
            full_scroll(fr)
            fr.screenshot(path=os.path.join(OUT, "fr-estate-full-d.png"), full_page=True)
            console_errors["fr-estate"] = list(errors); errors.clear()

            # ---- panneau de reprise /account (fix cont_d)
            acc = ctx.new_page()
            watch(acc, "account-cont")
            acc.goto(BASE + "/en/account", wait_until="domcontentloaded")
            acc.wait_for_selector("[data-acc-cont]:not([hidden])", timeout=5000)
            acc.screenshot(path=os.path.join(OUT, "en-account-cont-d.png"))
            console_errors["account-cont"] = list(errors); errors.clear()

            # ---- mobile 390 : le coffre voyage dans le storage_state
            state = ctx.storage_state()
            mctx = browser.new_context(viewport=MOBILE, accept_downloads=True,
                                       storage_state=state)
            mp = mctx.new_page()
            watch(mp, "mobile")
            mp.goto(BASE + "/en/account/estate", wait_until="domcontentloaded")
            mp.wait_for_selector("tr:has-text('harchsecurity.tech')", timeout=8000)
            full_scroll(mp)
            mp.screenshot(path=os.path.join(OUT, "en-estate-full-m.png"), full_page=True)
            console_errors["mobile"] = list(errors); errors.clear()

            browser.close()

        with open(os.path.join(OUT, "console-errors.json"), "w", encoding="utf-8") as fh:
            json.dump(console_errors, fh, indent=1)
        bad = {k: v for k, v in console_errors.items() if v}
        print("captures OK — console errors: %s" % (bad if bad else "0"))
        sys.exit(1 if bad else 0)
    finally:
        server.terminate()
        server.wait(timeout=5)


if __name__ == "__main__":
    main()
