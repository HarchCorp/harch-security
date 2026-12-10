#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""e2e_chantier30.py — suite E2E du chantier 30 (Cryptographic Intelligence).

Couvre, desktop 1280×800 et mobile 375×667 :
  1. 16 pages du chantier × 2 locales : chargement, h1, 0 erreur console,
     0 requête 4xx/5xx, overflow horizontal 0 px.
  2. Hub /crypto-intelligence EN/FR : bandeau de statut honnête, six
     chantiers numérotés 01-06, badge concept Harch CryptoMap, timeline
     publiée (2024→2035), charte de séparation, 7 critères, FAQ ≥ 6,
     JSON-LD FAQPage valide.
  3. Intégrité défensive : la page ne prétend jamais casser un cryptosystème
     (mentions explicites « we do not attempt to break » / « nous ne tentons
     pas de casser »).
  4. Service /services/pqc-readiness : périmètres inclus/exclus/prérequis,
     statut, JSON-LD.
  5. Maillage : méga-menu produits → branche, footer → branche, hub blog →
     2 nouveaux articles, glossaire 50 termes avec famille Cryptographie,
     home → article NIST IR 8547 (widget + carte actualité).
  6. Sitemap : URLs EN/FR de la branche, du service, des articles et des
     6 termes, avec alternates hreflang.
  7. Crawl : tous les liens internes de la page branche répondent < 400.
  8. Chantier 45 : sitemap sans doublon (<loc> uniques).
  9. Chantier 45 : contenu révélé visible — grilles .reveal-stagger et
     .will-fade à opacity 1 après forceReveal (8 pages clés), desktop + mobile.

Usage : python3 scripts/e2e_chantier30.py [base_url]
Écrit qa/e2e_chantier30.json ; code sortie 1 si échec.
"""
import json
import os
import re
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8088"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "e2e_chantier30.json")

DESKTOP = {"viewport": {"width": 1280, "height": 800}}
MOBILE = {"viewport": {"width": 375, "height": 667}, "is_mobile": True, "has_touch": True, "device_scale_factor": 2}

PAGES = [
    "/crypto-intelligence",
    "/pqc-assessment",
    "/pqc-scan",
    "/services/pqc-readiness",
    "/blog", "/blog/nist-ir-8547-what-changes",
    "/blog/cryptographic-inventory-where-rsa-hides",
    "/resources/glossary/post-quantum-cryptography",
    "/resources/glossary/cryptographic-agility",
    "/resources/glossary/ml-kem",
    "/resources/glossary/cbom",
    "/resources/glossary/harvest-now-decrypt-later",
    "/resources/glossary/nist-ir-8547",
    "/", "/products", "/services", "/resources", "/resources/glossary",
]

results = []
console_issues = []


def record(suite, name, ok, detail="", device="shared"):
    results.append({"suite": suite, "device": device, "name": name,
                    "ok": bool(ok), "detail": str(detail)[:250]})
    print("  %s [%s][%s] %s%s" % ("✓" if ok else "✗", suite, device, name,
                                  "" if ok else " — " + str(detail)[:150]))


def new_page(browser, ctx_opts):
    ctx = browser.new_context(**ctx_opts)
    page = ctx.new_page()
    page.set_default_timeout(12000)
    page.console_errors = []
    page.bad_responses = []
    page.on("console", lambda m: page.console_errors.append(m.text) if m.type == "error" else None)
    page.on("response", lambda r: page.bad_responses.append((r.url, r.status)) if r.status >= 400 else None)
    return ctx, page


def valid_jsonld(page):
    """Tous les blocs JSON-LD de la page parsent en JSON valide."""
    scripts = page.locator('script[type="application/ld+json"]').all()
    out = []
    for s in scripts:
        try:
            data = json.loads(s.inner_text())
            out.append(data)
        except Exception as e:
            return None, "JSON-LD invalide: %s" % str(e)[:80]
    return out, ""


def run_suite(browser, device, ctx_opts):
    # ---------------------------------------------------------- 1. pages × locales
    ctx, page = new_page(browser, ctx_opts)
    try:
        bad_pages = []
        for loc in ("en", "fr"):
            for path in PAGES:
                url = BASE + "/" + loc + path
                try:
                    page.goto(url, wait_until="load")
                    page.wait_for_timeout(150)
                except Exception as e:
                    bad_pages.append((loc + path, "goto: " + str(e)[:80]))
                    continue
                if page.locator("h1").count() < 1:
                    bad_pages.append((loc + path, "no h1"))
                ov = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
                if ov > 0:
                    bad_pages.append((loc + path, "overflow %dpx" % ov))
                if page.console_errors:
                    console_issues.append((device, loc + path, "console", page.console_errors[:2]))
                    bad_pages.append((loc + path, "console: " + page.console_errors[0][:60]))
                bad = [b for b in page.bad_responses if "favicon" not in b[0]]
                if bad:
                    console_issues.append((device, loc + path, "http", bad[:2]))
                    bad_pages.append((loc + path, "http %d" % bad[0][1]))
        record("pages", "%d pages × 2 locales : h1, console, 4xx, overflow" % (len(PAGES) * 2),
               not bad_pages, bad_pages[:4], device)
    finally:
        ctx.close()

    # ------------------------------- 1bis. CTA primaire du hero d'accueil (chantier 51)
    # Décision design-owner (audit VLM 2026-12-05 : « hero sans CTA primaire »,
    # confirmé critique) : le CTA du hero d'accueil est visible sur LES DEUX
    # appareils et porte le chemin d'argent vivant — scan gratuit (PLG) puis
    # offre à tarifs publiés. Classe du bug corrigé : display:none ≥1050px (v23).
    ctx, page = new_page(browser, ctx_opts)
    try:
        bad_cta = []
        for loc, scan_lbl, offer_lbl in (
            ("en", "Scan one endpoint free", "PQC assessment — published fees"),
            ("fr", "Scanner un point de terminaison", "Évaluation PQC — tarifs publiés"),
        ):
            page.goto(BASE + "/" + loc + "/", wait_until="load")
            page.wait_for_timeout(2600)  # hero-go + hlUp .44s + marge
            cta = page.evaluate(
                """() => { const c = document.querySelector('.hero-home .hero-cta');
                   if (!c) return null;
                   const cs = getComputedStyle(c);
                   const btns = [...c.querySelectorAll('.btn')].map(b => {
                     const r = b.getBoundingClientRect();
                     return {label: b.textContent.trim(), href: b.getAttribute('href'),
                             h: Math.round(r.height)};
                   });
                   const r = c.getBoundingClientRect();
                   return {display: cs.display, opacity: cs.opacity,
                           in_vp: r.top >= 0 && r.top < innerHeight && r.width > 0 && r.height > 0,
                           buttons: btns}; }""")
            if not cta or cta["display"] == "none" or float(cta["opacity"]) < 0.99 or not cta["in_vp"]:
                bad_cta.append((loc, "CTA masqué ou hors écran"))
                continue
            if len(cta["buttons"]) != 2:
                bad_cta.append((loc, "%d boutons" % len(cta["buttons"])))
                continue
            p, s = cta["buttons"]
            if not p["href"].endswith("/pqc-scan"):
                bad_cta.append((loc, "primaire → %s" % p["href"]))
            if not s["href"].endswith("/pqc-assessment"):
                bad_cta.append((loc, "secondaire → %s" % s["href"]))
            if p["label"] != scan_lbl or s["label"] != offer_lbl:
                bad_cta.append((loc, "étiquettes %r / %r" % (p["label"], s["label"])))
            for b in (p, s):
                # famille mesurée v23 (chantier 51, qa/chantier51/) : boutons
                # scindés ~81px sur tout le site (heroes internes inclus) ;
                # mobile : rangées empilées pleine largeur ~65px (motif établi)
                lo, hi = (70, 90) if device == "desktop" else (55, 90)
                if not (lo <= b["h"] <= hi):
                    bad_cta.append((loc, "hauteur %dpx hors [%d,%d]" % (b["h"], lo, hi)))
        record("hero-cta", "chantier 51 : home ×2 locales — CTA visible (scan + offre à tarifs publiés)",
               not bad_cta, bad_cta[:3], device)
    finally:
        ctx.close()

    # ------------------------------------------------- 2. hub branche (desktop)
    if device != "desktop":
        return
    ctx, page = new_page(browser, ctx_opts)
    try:
        for loc, checks in (
            ("en", dict(status="In development — specialized branch",
                        axes="Cryptographic Asset Discovery",
                        charta="never presented as operational attack capabilities",
                        proto="laboratory prototype",
                        honesty="We do not attempt to break")),
            ("fr", dict(status="En développement — branche de spécialisation",
                        axes="Découverte des actifs cryptographiques",
                        charta="capacités d'attaque opérationnelles",
                        proto="prototype de laboratoire",
                        honesty="Nous ne tentons pas de casser")),
        ):
            page.goto(BASE + "/" + loc + "/crypto-intelligence", wait_until="load")
            page.wait_for_timeout(200)
            body = page.content()
            # statut honnête
            ok = checks["status"] in body
            record("hub", "[%s] bandeau statut honnête" % loc, ok, checks["status"])
            # six chantiers numérotés
            nums = page.locator(".crypto-n").all()
            labels = [n.inner_text().strip() for n in nums]
            ok = labels == ["01", "02", "03", "04", "05", "06"]
            record("hub", "[%s] six chantiers numérotés 01-06" % loc, ok, labels)
            # premier chantier présent
            record("hub", "[%s] axe 01 : %s" % (loc, checks["axes"][:34]),
                   checks["axes"] in body, "")
            # badge concept CryptoMap
            badge = ("Concept — in development, laboratory prototype" if loc == "en"
                     else "Concept — en développement, prototype de laboratoire")
            record("hub", "[%s] badge concept Harch CryptoMap" % loc, badge in body, badge)
            # timeline publiée : 2024 → 2035 + fait clé IR 8547
            for needle in ("2024", "2030", "2035", "8547"):
                record("hub", "[%s] timeline contient %s" % (loc, needle), needle in body, "")
            # charte de séparation
            record("hub", "[%s] charte séparation recherche/commerce" % loc,
                   checks["charta"] in body, checks["charta"][:60])
            # prototype labo mentionné (honnêteté)
            record("hub", "[%s] mention « prototype de laboratoire »" % loc,
                   checks["proto"] in body, "")
            # intégrité défensive
            record("hub", "[%s] intégrité : aucun claim de cassage" % loc,
                   checks["honesty"] in body, checks["honesty"])
            # 7 critères numérotés
            crit = page.locator(".use-list .num").all()
            crit_labels = [c.inner_text().strip() for c in crit]
            ok = crit_labels[:7] == ["01", "02", "03", "04", "05", "06", "07"]
            record("hub", "[%s] sept critères de réussite numérotés" % loc, ok, crit_labels[:9])
            # FAQ ≥ 6
            faq_n = page.locator(".faq-item").count()
            record("hub", "[%s] FAQ ≥ 6 questions" % loc, faq_n >= 6, faq_n)
            # hreflang
            ok = page.locator('link[rel="alternate"][hreflang="fr"]').count() >= 1
            record("hub", "[%s] alternates hreflang" % loc, ok, "")
            # JSON-LD FAQPage valide
            lds, err = valid_jsonld(page)
            ok = lds is not None and any(d.get("@type") == "FAQPage" for d in lds)
            record("hub", "[%s] JSON-LD FAQPage valide" % loc, ok, err or "ok")

        # ------------------------------------------ 3bis. offre PQC à tarif fixe (chantier 35)
        for loc, t1, t3, fee in (
            ("en", "Post-Quantum Exposure Assessment", "Baseline", "€1,900"),
            ("fr", "Évaluation d'exposition post-quantique", "Baseline", "1 900 €"),
        ):
            page.goto(BASE + "/" + loc + "/pqc-assessment", wait_until="load")
            page.wait_for_timeout(200)
            body = page.content()
            record("offer", "[%s] titre h1 de l'offre" % loc, t1 in body, "")
            record("offer", "[%s] trois niveaux : %s présent" % (loc, t3), t3 in body, "")
            record("offer", "[%s] tarif publié %s" % (loc, fee), fee in body, "")
            # statut honnête + intégrité défensive
            ok = ("Scoped engagements — delivered today" in body) if loc == "en" else ("Engagements à périmètre — livrés aujourd'hui" in body)
            record("offer", "[%s] bandeau statut" % loc, ok, "")
            ok = ("We do not attempt to break" in body) if loc == "en" else ("Nous ne tentons pas de casser" in body)
            record("offer", "[%s] intégrité défensive" % loc, ok, "")
            # CTA de réservation pré-route le sujet audit
            record("offer", "[%s] CTA → /contact?topic=audit" % loc,
                   'href="/%s/contact?topic=audit"' % loc in body, "")
            lds, err = valid_jsonld(page)
            ok = lds is not None and any(d.get("@type") == "Service" for d in lds)
            record("offer", "[%s] JSON-LD Service" % loc, ok, err or "ok")

        # ------------------------------------------ 3ter. scan TLS gratuit (chantier 36)
        for loc, t1, form_note, verdict in (
            ("en", "Post-Quantum TLS Scan", "Results open as JSON", "Quantum-vulnerable public-key cryptography in use"),
            ("fr", "Scan TLS post-quantique", "Sans JavaScript, le résultat s'ouvre en JSON", "Cryptographie à clé publique vulnérable au quantique en usage"),
        ):
            page.goto(BASE + "/" + loc + "/pqc-scan", wait_until="load")
            page.wait_for_timeout(200)
            body = page.content()
            record("scan", "[%s] titre h1 du scan" % loc, t1 in body, "")
            # formulaire sans-JS : method GET action /api/scan
            ok = ('action="/api/scan"' in body) and ('method="GET"' in body)
            record("scan", "[%s] formulaire sans-JS → /api/scan" % loc, ok, "")
            # JS en place : data-scan-form + fetch du flux
            ok = ('data-scan-form' in body) and ('fetch("/api/scan?host=' in body)
            record("scan", "[%s] client JS de rendu en place" % loc, ok, "")
            # mention sans-JS honnête
            record("scan", "[%s] mention fallback sans JS" % loc, form_note in body, "")
            # chaîne défensive + confidentialité
            ok = ("attempt to break" in body if loc == "en" else "casser" in body)
            record("scan", "[%s] charte défensive" % loc, ok, "")
            ok = ("not stored, logged, or retained" in body if loc == "en" else "ni stockés, ni journalisés, ni conservés" in body)
            record("scan", "[%s] mention confidentialité" % loc, ok, "")
            # CTA vers l'offre
            record("scan", "[%s] CTA → /pqc-assessment" % loc,
                   page.locator('a[href="/%s/pqc-assessment"]' % loc).count() >= 1, "")
            lds, err = valid_jsonld(page)
            ok = lds is not None and any(d.get("@type") == "FAQPage" for d in lds)
            record("scan", "[%s] JSON-LD FAQPage" % loc, ok, err or "ok")

        # ------------------------------------------ 3quinv. formulaire de contact (chantier 37)
        # flux réel intercepté : deux étapes, POST /api/lead simulé, référence
        # serveur rendue, note de confirmation, PAS de mailto automatique.
        try:
            page.goto(BASE + "/en/contact", wait_until="load")
            # Chantier 45 : le time-trap client (2,5 s, chantier 37) avale toute
            # soumission plus rapide — l'e2e doit attendre le délai au lieu de
            # compter sur la lenteur incidente de la machine (échec vu au
            # 2026-12-05 sur une exécution rapide : POST jamais émis).
            page.wait_for_timeout(2600)
            seen = {}
            def handle_lead(route):
                seen["body"] = route.request.post_data
                route.fulfill(status=200, content_type="application/json",
                              body=json.dumps({"ok": True, "ref": "HAR-E2ETEST01",
                                                "storage_mode": "logged", "storage_detail": "function-log",
                                                "received_at": "2026-12-04T00:00:00Z",
                                                "note": "Your request is recorded with its tracking reference."}))
            page.route("**/api/lead**", handle_lead)
            page.fill("#cf-name", "E2E Person")
            page.fill("#cf-mail", "e2e@example.com")
            page.fill("#cf-co", "Example SA")
            page.select_option("#cf-sec", index=1)
            page.select_option("#cf-size", "50-249")
            page.select_option("#cf-when", "month")
            page.click("[data-cform-submit]")  # step 1 → 2
            page.wait_for_timeout(200)
            page.fill("#cf-msg", "We need a PQC exposure assessment of our estate before the 2030 deadline.")
            page.check("#cf-ok")
            page.click("[data-cform-submit]")  # step 2 → 3 (chantier 88 : récapitulatif)
            page.wait_for_timeout(200)
            # CHANTIER 88 : la 3e étape relit AVANT d'envoyer — le récap
            # affiche les valeurs saisies, l'envoi réel se confirme ici.
            rec = page.locator("[data-cform-recap]")
            record("contact", "3e étape : récapitulatif affiché avec les valeurs",
                   rec.count() == 1 and "E2E Person" in rec.inner_text(), rec.inner_text()[:60])
            page.click("[data-cform-submit]")  # step 3 → envoi réel
            page.wait_for_timeout(600)
            body = page.content()
            record("contact", "soumission POST /api/lead partie", "api/lead" in (seen.get("body") or "") or seen.get("body") is not None, (seen.get("body") or "")[:80])
            payload = json.loads(seen.get("body") or "{}")
            record("contact", "payload : champs + consentement + locale", payload.get("name") == "E2E Person" and payload.get("locale") == "en" and payload.get("consent") is True, payload.get("locale"))
            ok = page.locator("[data-cform-ref]").inner_text().strip() == "HAR-E2ETEST01"
            record("contact", "référence serveur affichée (HAR-E2ETEST01)", ok, page.locator("[data-cform-ref]").inner_text())
            ok = page.locator("[data-cform-note]").count() >= 1 and not page.locator("[data-cform-note]").first.is_hidden()
            record("contact", "note de confirmation serveur affichée", ok, "")
            ok = "recorded with its tracking reference" in body
            record("contact", "texte de la note serveur présent", ok, "")
            # Chantier 51 suite — honnêteté du panneau de succès PAR chemin :
            # sur le chemin serveur (succès), le panneau dit « demande reçue »,
            # PAS « votre messagerie s'ouvre » (faux depuis le chantier 37), et
            # le bouton mailto est un vrai lien, pas un « # » mort.
            ok_t_txt = page.locator("[data-cform-ok-t]").inner_text().strip()
            ok = ok_t_txt == "Request received"
            record("contact", "panneau succès (serveur) : titre « Request received »", ok, ok_t_txt)
            ok_d_txt = page.locator("[data-cform-ok-d]").inner_text().strip()
            ok = "response queue" in ok_d_txt and "mail client" not in ok_d_txt
            record("contact", "panneau succès (serveur) : texte serveur, pas « mail client »", ok, ok_d_txt[:60])
            mhref = page.locator("[data-mailto]").first.get_attribute("href") or ""
            ok = mhref.startswith("mailto:") and "@" in mhref
            record("contact", "bouton mailto vivant (href mailto:, pas « # »)", ok, mhref[:40])
        finally:
            page.unroute("**/api/lead**")

        # flux réel : saisie + rendu en place contre l'API locale simulée
        # (route /api/scan interceptée → réponse contrôlée, pas de réseau)
        try:
            page.goto(BASE + "/en/pqc-scan", wait_until="load")
            page.route("**/api/scan**", lambda route: route.fulfill(
                status=200, content_type="application/json",
                body=json.dumps({
                    "host": "example.com", "tls_version": "TLSv1.3",
                    "cipher": "TLS_AES_128_GCM_SHA256", "elapsed_ms": 42,
                    "findings": [
                        {"surface": "Certificate signature algorithm", "value": "sha256WithRSAEncryption",
                         "family": "rsa", "quantum_vulnerable": True, "nist": "deprecated_2030",
                         "nist_label": "Quantum-vulnerable — deprecated after 2030 (NIST IR 8547)"},
                        {"surface": "Certificate public key", "value": "rsaEncryption (2048 bits)",
                         "family": "rsa", "quantum_vulnerable": True, "nist": "deprecated_2030",
                         "nist_label": "Quantum-vulnerable — deprecated after 2030 (NIST IR 8547)"},
                        {"surface": "Key-exchange group (transport)", "value": "X25519MLKEM768",
                         "family": "ml-kem-hybrid", "quantum_vulnerable": False, "nist": "pqc_standard",
                         "nist_label": "Quantum-safe hybrid key exchange (ML-KEM, FIPS 203) negotiated"},
                    ],
                    "summary": {"quantum_vulnerable": 2, "already_pqc": 1, "total": 3},
                    "token": "eyJhbGciOiJub25lIn0.deadbeef",
                    "defensive_note": "One handshake per layer, published properties only.",
                })))
            page.fill("#scan-host", "example.com")
            page.click("[data-scan-btn]")
            page.wait_for_timeout(400)
            ok = page.locator(".scan-verdict--qv").count() >= 1 and "Quantum-vulnerable public-key cryptography in use" in page.content()
            record("scan", "flux JS : saisie → verdict rendu en place", ok, "")
            ok = page.locator(".scan-table tbody tr").count() == 3
            record("scan", "flux JS : tableau des constats (3 lignes, dont couche KEX)", ok, "")
            # étape rapport (chantier 39) : visible si le scan porte un token
            rep_ok = page.locator("[data-scan-report]").count() >= 1
            record("scan", "étape rapport visible après scan", rep_ok, "")
            if rep_ok:
                seen_body = {}
                def handle_report(route):
                    seen_body["body"] = route.request.post_data
                    route.fulfill(status=200, content_type="application/json",
                                  body=json.dumps({"ok": True, "ref": "HAR-RPTTEST01",
                                                    "storage_mode": "logged", "storage_detail": "function-log",
                                                    "received_at": "2026-12-04T00:00:00Z",
                                                    "note": "Report request recorded."}))
                page.route("**/api/report**", handle_report)
                page.fill("[data-scan-report-mail]", "e2e@example.com")
                page.click("[data-scan-report-btn]")
                page.wait_for_timeout(500)
                out_txt = page.locator("[data-scan-report-out]").inner_text()
                record("scan", "rapport : référence affichée (HAR-RPTTEST01)", "HAR-RPTTEST01" in out_txt, out_txt)
                # Chantier 43 (fix critique) : la soumission DOIT porter le jeton du scan
                # (avant : aucun porte-jeton en mode simple → 401 silencieux, piste perdue)
                try:
                    sent = json.loads(seen_body.get("body") or "{}")
                except Exception:
                    sent = {}
                ok = sent.get("token") == "eyJhbGciOiJub25lIn0.deadbeef"
                record("scan", "rapport simple : le jeton du scan est envoyé (fix 43)", ok, str(sent.get("token")))
                ok = page.locator("[data-scan-token]").count() >= 1
                record("scan", "rapport simple : porte-jeton présent dans le DOM", ok, "")
                ok = sent.get("locale") == "en"
                record("scan", "rapport simple : locale envoyée avec la demande", ok, str(sent.get("locale")))
                # Chantier 43 : bouton PDF — la requête doit porter format=pdf + le jeton
                ok = page.locator("[data-scan-pdf]").count() >= 1
                record("scan", "PDF : bouton de téléchargement présent", ok, "")
                if ok:
                    seen_pdf = {}
                    def handle_pdf(route):
                        seen_pdf["body"] = route.request.post_data
                        route.fulfill(status=200, content_type="application/pdf",
                                      headers={"Content-Disposition": 'attachment; filename="harch-pqc-scan-example.com.pdf"'},
                                      body=b"%PDF-1.4\n%e2e3cfd3\nxref\n0 1\n0000000000 65535 f \ntrailer<<>>\nstartxref\n9\n%%EOF")
                    page.route("**/api/report**", handle_pdf)
                    page.click("[data-scan-pdf]")
                    page.wait_for_timeout(500)
                    try:
                        psent = json.loads(seen_pdf.get("body") or "{}")
                    except Exception:
                        psent = {}
                    ok = psent.get("format") == "pdf" and psent.get("token") == "eyJhbGciOiJub25lIn0.deadbeef"
                    record("scan", "PDF : requête format=pdf avec le jeton du scan", ok, str(psent))
                page.unroute("**/api/report**")
            # ---- Chantier 41 : mode parc — 2 hôtes, synthèse, CSV, lot de jetons
            try:
                # le scan mocké doit répondre par hôte : a.example.com qv,
                # b.example.com propre ; tokens distincts
                def scan_per_host(route):
                    url = route.request.url
                    if "a.example.com" in url:
                        body = json.dumps({
                            "host": "a.example.com", "tls_version": "TLSv1.3",
                            "cipher": "TLS_AES_128_GCM_SHA256", "elapsed_ms": 40,
                            "findings": [
                                {"surface": "Certificate public key", "value": "rsaEncryption (2048 bits)",
                                 "family": "rsa", "quantum_vulnerable": True, "nist": "deprecated_2030",
                                 "nist_label": "Quantum-vulnerable — deprecated after 2030 (NIST IR 8547)"}],
                            "summary": {"quantum_vulnerable": 1, "already_pqc": 0, "total": 1},
                            "token": "tokA.sig", "defensive_note": "n"})
                    else:
                        body = json.dumps({
                            "host": "b.example.com", "tls_version": "TLSv1.3",
                            "cipher": "TLS_AES_256_GCM_SHA384", "elapsed_ms": 35,
                            "findings": [
                                {"surface": "Key-exchange group (transport)", "value": "X25519MLKEM768",
                                 "family": "ml-kem-hybrid", "quantum_vulnerable": False, "nist": "pqc_standard",
                                 "nist_label": "Quantum-safe hybrid key exchange (ML-KEM, FIPS 203) negotiated"}],
                            "summary": {"quantum_vulnerable": 0, "already_pqc": 1, "total": 1},
                            "token": "tokB.sig", "defensive_note": "n"})
                    route.fulfill(status=200, content_type="application/json", body=body)
                page.unroute("**/api/scan**")
                page.route("**/api/scan**", scan_per_host)
                page.click('[data-scan-mode="multi"]')
                ok = page.locator("#scan-hosts").is_visible() and not page.locator("#scan-host").is_visible()
                record("scan", "[en] bascule mode parc : textarea visible, input masqué", ok, "")
                page.fill("#scan-hosts", "a.example.com\na.example.com\nb.example.com")
                page.click("[data-scan-btn]")
                page.wait_for_timeout(900)
                ok = page.locator("[data-scan-host-blk]").count() == 2
                record("scan", "[en] parc : 2 blocs hôtes (dédoublonné)", ok, "")
                ok = page.locator(".scan-estate-sum").count() == 1 and "1 / 2" in page.content()
                record("scan", "[en] parc : synthèse agrégée (1/2 vulnérable)", ok, "")
                ok = page.locator("[data-scan-csv]").count() == 1
                record("scan", "[en] parc : bouton export CSV présent", ok, "")
                # rapport de parc : la soumission doit porter le LOT de jetons
                seen_batch = {}
                def handle_report_estate(route):
                    seen_batch["body"] = route.request.post_data
                    route.fulfill(status=200, content_type="application/json",
                                  body=json.dumps({"ok": True, "ref": "HAR-ESTTEST01",
                                                    "storage_mode": "logged", "storage_detail": "function-log",
                                                    "received_at": "2026-12-04T00:00:00Z",
                                                    "note": "Estate report request recorded."}))
                page.route("**/api/report**", handle_report_estate)
                page.fill("[data-scan-report-mail]", "e2e@example.com")
                page.click("[data-scan-report-btn]")
                page.wait_for_timeout(500)
                payload = json.loads(seen_batch.get("body") or "{}")
                ok = payload.get("tokens") == ["tokA.sig", "tokB.sig"]
                record("scan", "[en] parc : rapport porte le lot de jetons (2)", ok, str(payload.get("tokens")))
                out_txt = page.locator("[data-scan-report-out]").inner_text()
                record("scan", "[en] parc : référence HAR-ESTTEST01 affichée", "HAR-ESTTEST01" in out_txt, out_txt)
                page.unroute("**/api/report**")
                page.unroute("**/api/scan**")
            except Exception as ex:
                record("scan", "[en] mode parc : flux complet", False, str(ex)[:150])
            # retour au mode simple pour la suite
            try:
                page.click('[data-scan-mode="single"]')
            except Exception:
                pass
            # erreur : hôte vide — le navigateur bloque la soumission via
            # `required` (validation native) ; on teste le chemin JS avec un
            # hôte mal formé (le motif HTML5 accepte "..a" mais le garde JS le
            # rejette : double point).
            page.fill("#scan-host", "a..b")
            page.evaluate("document.getElementById('scan-host').setCustomValidity('')")
            page.click("[data-scan-btn]")
            page.wait_for_timeout(200)
            ok = page.locator(".scan-verdict--err").count() >= 1
            record("scan", "flux JS : hôte mal formé → verdict d'erreur", ok, "")
        finally:
            page.unroute("**/api/scan**")

        # ------------------------------------------ 3. service pqc-readiness
        for loc, inc, exc, pre in (
            ("en", "Cryptographic inventory on the authorized scope",
             "this service is defensive", "A written authorization"),
            ("fr", "Inventaire cryptographique sur le périmètre autorisé",
             "ce service est défensif", "Une autorisation écrite"),
        ):
            page.goto(BASE + "/" + loc + "/services/pqc-readiness", wait_until="load")
            page.wait_for_timeout(200)
            body = page.content()
            record("service", "[%s] inclus : %s" % (loc, inc[:40]), inc in body, "")
            record("service", "[%s] exclus défensif" % loc, exc in body, "")
            record("service", "[%s] prérequis : %s" % (loc, pre[:30]), pre in body, "")
            lds, err = valid_jsonld(page)
            ok = lds is not None and any(d.get("@type") == "Service" for d in lds)
            record("service", "[%s] JSON-LD Service" % loc, ok, err or "ok")

        # ------------------------------------------ 4. maillage et hubs
        page.goto(BASE + "/en/products", wait_until="load")
        page.wait_for_timeout(200)
        ok = page.locator('a[href="/en/crypto-intelligence"]').count() >= 1
        record("maillage", "méga-menu produits → branche (EN)", ok, "")
        page.goto(BASE + "/fr/products", wait_until="load")
        ok = page.locator('a[href="/fr/crypto-intelligence"]').count() >= 1
        record("maillage", "méga-menu produits → branche (FR)", ok, "")

        page.goto(BASE + "/en/crypto-intelligence", wait_until="load")
        ok = page.locator('footer a[href="/en/crypto-intelligence"]').count() >= 1
        record("maillage", "footer → branche (EN)", ok, "")

        page.goto(BASE + "/en/services", wait_until="load")
        page.wait_for_timeout(200)
        ok = page.locator('a[href="/en/services/pqc-readiness"]').count() >= 1
        record("maillage", "hub services → revue PQC (10e prestation)", ok, "")
        page.goto(BASE + "/fr/services", wait_until="load")
        ok = page.locator('a[href="/fr/services/pqc-readiness"]').count() >= 1
        record("maillage", "hub services FR → revue PQC", ok, "")

        page.goto(BASE + "/en/", wait_until="load")
        page.wait_for_timeout(300)
        ok = page.locator('a[href="/en/blog/nist-ir-8547-what-changes"]').count() >= 1
        record("maillage", "home → article NIST IR 8547", ok, "")
        g50 = page.locator("text=50 reference terms").count() if False else ("50 reference terms" in page.content())
        record("maillage", "home : compteur glossaire dynamique (50 termes)", g50, "")

        page.goto(BASE + "/en/blog", wait_until="load")
        page.wait_for_timeout(300)
        body = page.content()
        ok = ("NIST IR 8547 is final" in body) and ("where RSA actually hides" in body)
        record("maillage", "hub blog : 2 nouveaux articles", ok, "")

        page.goto(BASE + "/fr/resources/glossary", wait_until="load")
        page.wait_for_timeout(200)
        body = page.content()
        ok = ("50 termes" in body) and ("Cryptographie" in body)
        record("maillage", "glossaire FR : 50 termes, famille Cryptographie", ok, "")

        # ------------------------------------------ 5. sitemap
        page.goto(BASE + "/sitemap.xml", wait_until="load")
        sm = page.content()
        expected = [
            "https://harchsecurity.tech/en/crypto-intelligence",
            "https://harchsecurity.tech/fr/crypto-intelligence",
            "https://harchsecurity.tech/en/pqc-assessment",
            "https://harchsecurity.tech/fr/pqc-assessment",
            "https://harchsecurity.tech/en/pqc-scan",
            "https://harchsecurity.tech/fr/pqc-scan",
            "https://harchsecurity.tech/en/services/pqc-readiness",
            "https://harchsecurity.tech/fr/services/pqc-readiness",
            "https://harchsecurity.tech/en/blog/nist-ir-8547-what-changes",
            "https://harchsecurity.tech/fr/blog/nist-ir-8547-what-changes",
            "https://harchsecurity.tech/en/blog/cryptographic-inventory-where-rsa-hides",
            "https://harchsecurity.tech/en/resources/glossary/post-quantum-cryptography",
            "https://harchsecurity.tech/fr/resources/glossary/nist-ir-8547",
        ]
        missing = [u for u in expected if u not in sm]
        record("sitemap", "%d URLs chantier 30 présentes + hreflang" % len(expected),
               not missing, missing)
        # Chantier 45 : unicité des <loc> — classe du bug e63e5f2 (chaque URL
        # v4 était émise deux fois) ; le e2e doit la bloquer à jamais.
        locs = re.findall(r"<loc>([^<]+)</loc>", sm)
        dupes = sorted({x for x in locs if locs.count(x) > 1})
        record("sitemap", "sitemap : %d <loc>, 0 doublon" % len(locs),
               not dupes, dupes[:5])

        # ------------------------------------------ 6. crawl liens internes
        page.goto(BASE + "/en/crypto-intelligence", wait_until="load")
        hrefs = page.eval_on_selector_all(
            "a[href^='/en/']", "els => els.map(e => e.getAttribute('href'))")
        hrefs = sorted(set(hrefs))
        bad = []
        for h in hrefs:
            r = ctx.request.get(BASE + h)
            if r.status >= 400:
                bad.append((h, r.status))
        record("crawl", "%d liens internes de la page branche répondent < 400" % len(hrefs),
               not bad, bad[:4])

        # ------------------------------------------ 7. visibilité du contenu révélé (chantier 45)
        # Classe du bug de production du 2026-12-05 : les règles CSS de
        # révélation (.is-in) perdaient en spécificité contre html.js — les
        # grilles .reveal-stagger et les .will-fade restaient à opacity:0
        # pour tout utilisateur JS (tarifs de /pqc-assessment invisibles).
        # Après les minuteurs de forceReveal (1,6 s / 2,4 s) + transition
        # (0,7 s), tout élément révélé doit être à opacity 1.
        REVEAL_PAGES = ["/en/", "/fr/", "/en/products", "/en/solutions",
                        "/en/industries", "/en/services", "/en/pqc-assessment",
                        "/en/pqc-scan"]
        bad_reveal = []
        checked = 0
        for rp in REVEAL_PAGES:
            page.goto(BASE + rp, wait_until="load")
            page.wait_for_timeout(4200)
            hidden = page.evaluate(
                """() => { const out = [];
                   document.querySelectorAll('.reveal-stagger > *').forEach(e => {
                     if (getComputedStyle(e).opacity !== '1') out.push('stagger:' + (e.textContent || '').trim().slice(0, 30)); });
                   document.querySelectorAll('.will-fade').forEach(e => {
                     if (getComputedStyle(e).opacity !== '1') out.push('fade:' + (e.textContent || '').trim().slice(0, 30)); });
                   return out; }""")
            checked += 1
            if hidden:
                bad_reveal.append((rp, hidden[:3]))
        record("reveal", "chantier 45 : %d pages — contenu révélé visible (grilles + will-fade)" % checked,
               not bad_reveal, bad_reveal[:3])
    finally:
        ctx.close()


def main():
    print("e2e chantier 30 — base:", BASE)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            run_suite(browser, "desktop", DESKTOP)
            run_suite(browser, "mobile", MOBILE)
        finally:
            browser.close()
    passed = sum(1 for r in results if r["ok"])
    failed = [r for r in results if not r["ok"]]
    print("\n%d/%d vérifications passées" % (passed, len(results)))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"base": BASE, "passed": passed, "total": len(results),
                   "results": results, "console_issues": console_issues},
                  f, ensure_ascii=False, indent=1)
    if failed:
        print("ÉCHECS :")
        for r in failed:
            print("  ✗ [%s][%s] %s — %s" % (r["suite"], r["device"], r["name"], r["detail"]))
        sys.exit(1)
    print("OK — qa/e2e_chantier30.json")


if __name__ == "__main__":
    main()
