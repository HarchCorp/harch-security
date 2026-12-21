# -*- coding: utf-8 -*-
"""Chantier 118 — build_pqc_index.py : l'Index PQC Harch, MESURÉ.

/pqc-index              — la photographie mesurée (42 sites phares FR/EU/
                          global) : échange de clés hybride post-quantique,
                          TLS, certificats, expiration. Données produites par
                          scripts/measure_pqc_index.py (le scanner de
                          production), commises dans data/pqc-index/ — le
                          build NE SCANNE RIEN (déterministe, hors-ligne).
/tls/<hostname>/        — 40 profils d'hôtes × 2 locales : les faits mesurés
                          pour CE site, datés, + la porte de re-scan gratuite
                          (la boucle du chemin, étape 9).

Pourquoi cette page existe (docs/CHANTIER-118/A2Z-MAP.md §4.2) : une donnée
unique et datée est un aimant à citations — les LLMs et les chercheurs citent
des chiffres, pas des arguments. Les 2 hôtes non mesurés sont NOMMÉS avec
leur erreur : rien n'est inventé, rien n'est masqué.
"""
import datetime as _dt
import json
import os

import template as T
from template import esc, u, page, hero, section
import build_site as B

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
_DATA = os.path.join(_ROOT, "data", "pqc-index", "measurements.json")

_L = {
 "en": dict(
   eyebrow="Measured in the open",
   title="The Harch PQC Index",
   claim="42 flagship websites, scanned with our own free scanner — how many already negotiate post-quantum TLS, and how many still ride certificates the NIST retires after 2030.",
   stats_t="The December 2026 snapshot",
   table_t="The full table",
   method_t="Methodology — read before quoting",
   method=[
     "Every host was scanned by the same public engine that powers our free scanner: one TLS handshake per layer, published properties only, no probing, no breaking.",
     "The post-quantum test is one extra handshake offering ONLY the hybrid group X25519MLKEM768 (FIPS 203): if the server accepts, it performs PQ key exchange today.",
     "Nothing is stored from these scans; the snapshot is dated and is not live. Hosts that did not answer on measurement day are named below with their error — not guessed.",
     "Removal on request: a site owner may ask to leave the table; the row disappears on the next snapshot. The aggregate counts stay honest: the host count drops by name.",
   ],
   not_measured="Not measured on this snapshot —",
   err_dns="did not resolve",
   err_net="did not answer in time",
   th_host="Host",
   th_kex="Key exchange",
   th_tls="TLS",
   th_cert="Certificate",
   th_exp="Expires",
   kex_pq="PQ hybrid ✓",
   kex_classical="classical only",
   kex_none="not probed",
   days="days",
   region_labels={"fr": "France", "eu": "Europe", "global": "Global"},
   cta_scan="Scan your own host — free, no signup",
   cta_census="Keep your whole estate on a counter — Census account",
   source_t="Source of truth",
   source_d=("This page is generated from measurements.json produced by "
             "scripts/measure_pqc_index.py — the same vendored NIST IR 8547 "
             "knowledge base (sha-tracked) that classifies every scan result "
             "on this site."),
   profile_eyebrow="Host profile — measured",
   profile_verdict_qv=("The certificate on this endpoint carries quantum-vulnerable "
                      "public-key cryptography — deprecated after 2030, disallowed "
                      "after 2035 (NIST IR 8547), at any key size."),
   profile_verdict_ok="No quantum-vulnerable finding in the certificate layer of this endpoint.",
   profile_kex_pq=("The transport layer negotiates the quantum-safe hybrid X25519MLKEM768 "
                   "(ML-KEM, FIPS 203) — measured by offering only that group."),
   profile_kex_classical=("The transport layer answered classical groups only on measurement "
                         "day — every connection it accepts uses a quantum-vulnerable KEM "
                         "(NIST IR 8547)."),
   profile_facts_t="What was measured",
   fact_tls="TLS version",
   fact_cipher="Negotiated cipher suite",
   fact_kex="Key-exchange group",
   fact_sig="Certificate signature",
   fact_pub="Certificate public key",
   fact_issuer="Issuer",
   fact_exp="Expires",
   fact_sans="Hostnames in the certificate (SANs)",
   fact_at="Measured",
   fact_days="days to expiry on measurement day",
   recheck_t="Re-scan it now, free",
   recheck_d=("This page is a dated snapshot. The scanner measures any public host "
              "live, in seconds, without an account — the same engine, today's answer."),
   recheck_b="Scan this host live",
   monitor_t="Monitor it with the Census account",
   monitor_d=("One host scanned is a moment; an estate monitored is the product. First 5 "
              "hosts free, then €9/month per block of 25 — published."),
   monitor_b="Open a Census account",
   related_t="Read the terms behind the verdicts",
 ),
 "fr": dict(
   eyebrow="Mesuré au grand jour",
   title="L'Index PQC Harch",
   claim="42 sites phares, scannés avec notre propre scanner gratuit — combien négocient déjà du TLS post-quantique, et combien roulent encore sur des certificats que le NIST met à la retraite après 2030.",
   stats_t="La photographie de décembre 2026",
   table_t="Le tableau complet",
   method_t="Méthodologie — à lire avant de citer",
   method=[
     "Chaque hôte a été scanné par le même moteur public que notre scanner gratuit : une poignée TLS par couche, propriétés publiées seulement, aucun sondage, aucun cassage.",
     "Le test post-quantique est une poignée supplémentaire offrant UNIQUEMENT le groupe hybride X25519MLKEM768 (FIPS 203) : si le serveur accepte, il fait de l'échange de clés PQ aujourd'hui.",
     "Rien n'est stocké de ces scans ; la photographie est datée et n'est pas en direct. Les hôtes qui n'ont pas répondu le jour de la mesure sont nommés ci-dessous avec leur erreur — rien n'est deviné.",
     "Retrait sur demande : un propriétaire de site peut demander à quitter le tableau ; la ligne disparaît à la photographie suivante. Les comptes agrégés restent honnêtes : le décompte des hôtes baisse, nommé.",
   ],
   not_measured="Non mesuré sur cette photographie —",
   err_dns="non résolu",
   err_net="pas répondu à temps",
   th_host="Hôte",
   th_kex="Échange de clés",
   th_tls="TLS",
   th_cert="Certificat",
   th_exp="Expiration",
   kex_pq="Hybride PQ ✓",
   kex_classical="classique seulement",
   kex_none="non sondé",
   days="jours",
   region_labels={"fr": "France", "eu": "Europe", "global": "Monde"},
   cta_scan="Scannez votre propre hôte — gratuit, sans inscription",
   cta_census="Gardez tout votre parc sur un compteur — Compte Recensement",
   source_t="Source de vérité",
   source_d=("Cette page est générée depuis measurements.json produit par "
             "scripts/measure_pqc_index.py — la même base de connaissances "
             "NIST IR 8547 vendorisée (suivie par sha) qui classe chaque "
             "résultat de scan du site."),
   profile_eyebrow="Profil d'hôte — mesuré",
   profile_verdict_qv=("Le certificat de ce point de terminaison porte de la cryptographie à "
                      "clé publique vulnérable au quantique — dépréciée après 2030, interdite "
                      "après 2035 (NIST IR 8547), quelle que soit la taille de clé."),
   profile_verdict_ok="Aucun constat vulnérable au quantique dans la couche certificat de ce point de terminaison.",
   profile_kex_pq=("La couche transport négocie l'hybride post-quantique X25519MLKEM768 "
                   "(ML-KEM, FIPS 203) — mesuré en offrant uniquement ce groupe."),
   profile_kex_classical=("La couche transport n'a répondu qu'aux groupes classiques le jour de "
                         "la mesure — chaque connexion acceptée utilise un KEM vulnérable au "
                         "quantique (NIST IR 8547)."),
   profile_facts_t="Ce qui a été mesuré",
   fact_tls="Version TLS",
   fact_cipher="Suite négociée",
   fact_kex="Groupe d'échange de clés",
   fact_sig="Signature du certificat",
   fact_pub="Clé publique du certificat",
   fact_issuer="Émetteur",
   fact_exp="Expire le",
   fact_sans="Noms d'hôtes dans le certificat (SAN)",
   fact_at="Mesuré le",
   fact_days="jours avant expiration au jour de la mesure",
   recheck_t="Re-scanner maintenant, gratuitement",
   recheck_d=("Cette page est une photographie datée. Le scanner mesure n'importe quel hôte "
              "public en direct, en quelques secondes, sans compte — le même moteur, la "
              "réponse d'aujourd'hui."),
   recheck_b="Scanner cet hôte en direct",
   monitor_t="Le surveiller avec le Compte Recensement",
   monitor_d=("Un hôte scanné est un moment ; un parc surveillé est le produit. 5 premiers "
              "hôtes gratuits, puis 9 €/mois par bloc de 25 — publié."),
   monitor_b="Ouvrir un Compte Recensement",
   related_t="Lire les termes derrière les verdicts",
 ),
}


def _load():
    with open(_DATA, encoding="utf-8") as f:
        return json.load(f)


def _date_fr(iso):
    try:
        d = _dt.datetime.strptime(iso[:10], "%Y-%m-%d")
    except (ValueError, TypeError):
        return iso or ""
    mois = ["", "janvier", "février", "mars", "avril", "mai", "juin",
            "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
    return "%d %s %d" % (d.day, mois[d.month], d.year)


def _date_en(iso):
    try:
        d = _dt.datetime.strptime(iso[:10], "%Y-%m-%d")
    except (ValueError, TypeError):
        return iso or ""
    return d.strftime("%B %d, %Y")


def _date(loc, iso):
    return _date_en(iso) if loc == "en" else _date_fr(iso)


def _kex_cell(loc, h):
    s = _L[loc]
    if h.get("kex_pq") is True:
        return '<span class="idx-kex idx-kex--pq">%s</span>' % esc(s["kex_pq"])
    if h.get("kex_pq") is False:
        return '<span class="idx-kex">%s</span>' % esc(s["kex_classical"])
    return '<span class="idx-kex idx-kex--na">%s</span>' % esc(s["kex_none"])


def _stats(loc, data, ok, pq):
    s = _L[loc]
    n = len(ok)
    tls13 = sum(1 for h in ok if h.get("tls_version") == "TLSv1.3")
    qv = sum(1 for h in ok if (h.get("qv_findings") or 0) > 0)
    days = sorted(h["days_to_expiry"] for h in ok if h.get("days_to_expiry") is not None)
    med = days[len(days) // 2] if days else "—"
    pct = int(round(100.0 * pq / n)) if n else 0
    if loc == "fr":
        cells = [
            ("%d/%d" % (n, len(data["hosts"])), "sites ont répondu le jour de la mesure — les manqués sont nommés"),
            ("%d/%d" % (pq, n), "négocient l'hybride post-quantique (ML-KEM, FIPS 203)"),
            ("%d/%d" % (tls13, n), "servent TLS 1.3 par défaut"),
            ("%d/%d" % (qv, n), "portent un certificat vulnérable au quantique"),
            (str(med), "jours médians avant expiration"),
        ]
    else:
        cells = [
            ("%d/%d" % (n, len(data["hosts"])), "sites answered on measurement day — the misses are named"),
            ("%d/%d" % (pq, n), "negotiate the post-quantum hybrid (ML-KEM, FIPS 203)"),
            ("%d/%d" % (tls13, n), "serve TLS 1.3 by default"),
            ("%d/%d" % (qv, n), "carry a quantum-vulnerable certificate"),
            (str(med), "median days to expiry"),
        ]
    return ('<div class="grid cards idx-stats">%s</div>') % "".join(
        '<article class="card idx-stat"><p class="idx-stat-n">%s</p>'
        '<p class="idx-stat-k">%s</p></article>' % (esc(a), esc(b))
        for a, b in cells)


def _region_table(loc, region, hosts):
    s = _L[loc]
    rows = []
    for h in hosts:
        if not h.get("ok"):
            err = s["err_dns"] if "address" in (h.get("error") or "") else s["err_net"]
            rows.append(
                '<tr><td><code>%s</code></td><td colspan="4" class="idx-na">%s %s</td></tr>'
                % (esc(h["host"]), esc(s["not_measured"]), esc(err)))
            continue
        days = h.get("days_to_expiry")
        days = "—" if days is None else str(days)
        rows.append(
            '<tr><td><a class="idx-host" href="%s">%s</a></td>'
            '<td>%s</td><td>%s</td>'
            '<td>%s · %s</td>'
            '<td>%s %s</td></tr>'
            % (u(loc, "/tls/" + h["host"]), esc(h["host"]),
               _kex_cell(loc, h),
               esc(h.get("tls_version") or "?"),
               esc(h.get("cert_pubkey") or "?"), esc(h.get("cert_sig") or "?"),
               esc(days), esc(s["days"])))
    return ('<div class="est-table-wrap"><table class="est-table idx-table">'
            '<thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead>'
            '<tbody>%s</tbody></table></div>') % (
        esc(s["th_host"]), esc(s["th_kex"]), esc(s["th_tls"]),
        esc(s["th_cert"]), esc(s["th_exp"]), "".join(rows))


def render_index(loc):
    data = _load()
    s = _L[loc]
    ok = [h for h in data["hosts"] if h.get("ok")]
    pq = sum(1 for h in ok if h.get("kex_pq") is True)
    date_txt = _date(loc, data["measured_at"])
    body = hero(loc, s["eyebrow"], s["title"],
                (s["claim"] + " " + ("Measured %s." % date_txt if loc == "en" else "Mesuré le %s." % date_txt)),
                u(loc, "/pqc-scan"), s["cta_scan"],
                u(loc, "/account"), s["cta_census"], primary_acid=True)
    body += ('<section class="section reveal"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>%s</div></section>') % (
        esc(s["stats_t"]), _stats(loc, data, ok, pq))
    for region in ("fr", "eu", "global"):
        hosts = [h for h in data["hosts"] if h.get("region") == region]
        if not hosts:
            continue
        body += ('<section class="section reveal%s"><div class="container">'
                 '<div class="section-head"><h2>%s</h2></div>%s</div></section>') % (
            " alt" if region != "fr" else "", esc(s["region_labels"][region]),
            _region_table(loc, region, hosts))
    body += ('<section class="section reveal"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>'
             '<div class="prose">%s%s</div></div></section>') % (
        esc(s["method_t"]),
        "".join("<p>%s</p>" % esc(x) for x in s["method"]),
        '<p class="mod-note">%s</p>' % esc(s["source_d"]))
    ld = [{
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": "The Harch PQC Index — %s" % date_txt,
        "description": ("Post-quantum TLS readiness of %d flagship European websites: "
                        "hybrid X25519MLKEM768 key exchange, TLS versions, certificate "
                        "algorithms and expiry, measured by Harch Security on %s."
                        % (len(data["hosts"]), date_txt)),
        "creator": {"@type": "Organization", "name": "Harch Security",
                    "url": "https://harchsecurity.tech"},
        "temporalCoverage": data["measured_at"][:10],
        "measurementTechnique": "One TLS handshake per layer, published properties only; PQ probe offering only X25519MLKEM768 (FIPS 203).",
        "url": "https://harchsecurity.tech%s" % u(loc, "/pqc-index"),
    }]
    return page(loc, "/pqc-index",
                s["title"] + B.BRAND_TAIL[loc],
                B.cut(s["claim"] + " Measured " + date_txt + "."),
                body, [(s["title"], None)], ld=B._ld_jsonld(ld))


def _profile_body(loc, h, data):
    s = _L[loc]
    date_txt = _date(loc, data["measured_at"])
    facts = [
        (s["fact_tls"], h.get("tls_version") or "?"),
        (s["fact_cipher"], h.get("cipher") or "?"),
        (s["fact_kex"], "%s%s" % (h.get("kex_group") or "?",
                                  " — PQ ✓" if h.get("kex_pq") is True else "")),
        (s["fact_sig"], h.get("cert_sig") or "?"),
        (s["fact_pub"], h.get("cert_pubkey") or "?"),
        (s["fact_issuer"], h.get("issuer") or "?"),
        (s["fact_exp"], "%s (%d %s)" % (h.get("not_after") or "?",
                                        h.get("days_to_expiry", 0), s["days"])),
        (s["fact_sans"], str(h.get("sans_count") or 0)),
        (s["fact_at"], date_txt),
    ]
    facts_html = ('<div class="est-table-wrap"><table class="est-table">'
                  '<tbody>%s</tbody></table></div>') % "".join(
        '<tr><th scope="row">%s</th><td><code>%s</code></td></tr>' % (esc(k), esc(v))
        for k, v in facts)
    # verdict — lu depuis les mesures, pas écrit à la main
    qv = (h.get("qv_findings") or 0) > 0
    verdict = s["profile_verdict_qv"] if qv else s["profile_verdict_ok"]
    kex_note = (s["profile_kex_pq"] if h.get("kex_pq") is True
                else (s["profile_kex_classical"] if h.get("kex_pq") is False else ""))
    body = hero(loc, s["profile_eyebrow"], h["host"],
                (verdict + " " + kex_note).strip(),
                u(loc, "/pqc-scan") + "?host=" + h["host"], s["recheck_b"],
                u(loc, "/account"), s["monitor_b"], primary_acid=True)
    # NB : le CTA « scanner en direct » du hero mène à la page scanner ; la
    # page scanner pré-remplit ?host= côté client (le champ lit l'URL).
    body += ('<section class="section reveal"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>%s</div></section>') % (
        esc(s["profile_facts_t"]), facts_html)
    body += ('<section class="section reveal alt"><div class="container">'
             '<div class="offer-strip"><div><p class="offer-k">%s</p>'
             '<h3 class="offer-t">%s</h3><p class="offer-d">%s</p></div>'
             '<a class="btn btn-acid" href="%s"><span>%s</span></a></div>'
             '</div></section>') % (
        esc(s["eyebrow"]), esc(s["recheck_t"]), esc(s["recheck_d"]),
        u(loc, "/pqc-scan") + "?host=" + h["host"], esc(s["recheck_b"]))
    body += ('<section class="section reveal"><div class="container">'
             '<div class="offer-strip"><div><p class="offer-k">%s</p>'
             '<h3 class="offer-t">%s</h3><p class="offer-d">%s</p></div>'
             '<a class="btn btn-outline" href="%s"><span>%s</span></a></div>'
             '</div></section>') % (
        esc(s["eyebrow"]), esc(s["monitor_t"]), esc(s["monitor_d"]),
        u(loc, "/account") + "?hosts=" + h["host"], esc(s["monitor_b"]))
    # glossaire : les deux termes qui existent réellement (vérifiés — la
    # batterie de liens morts sanctionne toute invention)
    body += ('<section class="section reveal alt"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>'
             '<div class="chips">'
             '<a class="chip" href="%s">post-quantum cryptography</a>'
             '<a class="chip" href="%s">ML-KEM · FIPS 203</a>'
             '<a class="chip" href="%s">%s</a>'
             '</div></div></section>') % (
        esc(s["related_t"]),
        u(loc, "/resources/glossary/post-quantum-cryptography"),
        u(loc, "/resources/glossary/ml-kem"),
        u(loc, "/pqc-index"), esc(s["title"]))
    return body


def render_profile(loc, h, data):
    s = _L[loc]
    date_txt = _date(loc, data["measured_at"])
    title = "%s — TLS & post-quantum profile" % h["host"] if loc == "en" \
        else "%s — profil TLS & post-quantique" % h["host"]
    desc = ("%s: TLS %s, %s, certificate %s, expires %s (%d days). Measured by Harch Security on %s — free re-scan."
            % (h["host"], h.get("tls_version") or "?", h.get("kex_group") or "kex not probed",
               h.get("cert_pubkey") or "?", h.get("not_after") or "?",
               h.get("days_to_expiry") or 0, date_txt))
    if loc == "fr":
        desc = ("%s : TLS %s, %s, certificat %s, expire le %s (%d jours). Mesuré par Harch Security le %s — re-scan gratuit."
                % (h["host"], h.get("tls_version") or "?", h.get("kex_group") or "échange non sondé",
                   h.get("cert_pubkey") or "?", h.get("not_after") or "?",
                   h.get("days_to_expiry") or 0, date_txt))
    body = _profile_body(loc, h, data)
    return page(loc, "/tls/" + h["host"],
                title + B.BRAND_TAIL[loc], B.cut(desc), body,
                [(s["title"], "/pqc-index"), (h["host"], None)])


def build():
    """Écrit /pqc-index + 40 profils × 2 locales. Entrées sitemap retournées
    (l'index à 0.9, chaque profil à 0.7 — hreflang géré par le mécanisme v4)."""
    data = _load()
    entries = [("/pqc-index", "0.9")]
    for loc in ("en", "fr"):
        B.W("%s/pqc-index.html" % loc, render_index(loc))
        for h in data["hosts"]:
            if not h.get("ok"):
                continue  # honnête : pas de page pour un hôte non mesuré
            B.W("%s/tls/%s.html" % (loc, h["host"]), render_profile(loc, h, data))
            if loc == "en":
                entries.append(("/tls/" + h["host"], "0.7"))
    print("Chantier 118 — PQC Index: /pqc-index + %d host profiles × 2 locales"
          % len([h for h in data["hosts"] if h.get("ok")]))
    return entries
