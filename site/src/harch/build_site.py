# -*- coding: utf-8 -*-
"""Harch Security — site builder: renders all pages, sitemap and root files."""

import datetime, json, os, re
import template as T
from template import (esc, u, page, hero, section, cards, link_cards, list_block, faq, breadcrumb, icon, GROUP_ICON, stats_band, promo_cards)
import site_data_core as C
import site_data_misc as M
import site_data_pqc as PQCD
import site_data_solutions as SOL
import site_data_services as SRV
import site_data_glossary as GL
import site_data_method as METHOD
import site_data_offers as OFF  # chantier 118 — CENSUS + THE_PATH (la carte A→Z)
import viz88 as V88          # chantier 88 — instruments visuels des familles
import site_data_f88 as F88  # chantier 88 — actes/chaînes/phases des familles

BASE = os.path.dirname(os.path.abspath(__file__))

def _default_out():
    """Output dir: dist/ under the nearest ancestor holding vercel.json (the
    repo root when the generator lives at site/src/harch/), else
    <scripts>/../site (sandbox). Before 2026-12-04 this returned the ancestor
    itself: running the documented `python3 site/src/harch/build_site.py`
    dumped the whole site into the repo root and OVERWROTE the root
    vercel.json (the production build config) with the generator's stale
    embedded copy. The ancestor is the project root, never the output."""
    d = BASE
    for _ in range(4):
        d = os.path.dirname(d)
        if os.path.isfile(os.path.join(d, "vercel.json")):
            return os.path.join(d, "dist")
    return os.path.abspath(os.path.join(BASE, "..", "site"))

OUT = os.environ.get("HARCH_OUT") or _default_out()
TODAY = "2026-12-08"
def _ld_jsonld(items):
    """Sérialise une liste d'objets JSON-LD en balises <script>."""
    return "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(o, ensure_ascii=False) for o in items)


BRAND_TAIL = {"en": " | Harch Security", "fr": " | Harch Security"}

def W(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

# ---------------------------------------------------------------------------
PRODUCTS = T.PRODUCTS; GROUPS = T.GROUPS; SOLUTIONS = T.SOLUTIONS
INDUSTRIES = T.INDUSTRIES; SERVICES = T.SERVICES; GLOSSARY = T.GLOSSARY

GROUP_INTRO = {
 "network-security": ("Perimeter, transport and application-layer controls for the networks your business runs on.", "Contrôles de périmètre, transport et couche applicative pour les réseaux sur lesquels tourne votre activité."),
 "sase-zero-trust": ("Cloud-delivered access and data security that follows every user, site and SaaS session.", "Sécurité d'accès et de données délivrée depuis le cloud, suivant chaque utilisateur, site et session SaaS."),
 "endpoint-xdr": ("Prevention, telemetry and cross-layer response on every endpoint and workload.", "Prévention, télémétrie et réponse multi-couches sur chaque terminal et chaque charge de travail."),
 "security-operations": ("Detection, intelligence and response operations that are measured, not asserted.", "Des opérations de détection, renseignement et réponse qui se mesurent au lieu de se déclarer."),
 "cloud-security": ("Posture, workloads, entitlements and runtime across your cloud estates.", "Posture, charges de travail, droits et exécution sur l'ensemble de vos parcs cloud."),
 "identity-security": ("Human and machine identity as the primary control plane of security.", "Les identités humaines et machine comme plan de contrôle principal de la sécurité."),
 "ai-security": ("Governance, runtime defense and posture for secure AI adoption.", "Gouvernance, défense à l'exécution et posture pour une adoption sûre de l'IA."),
}

BY = {}

# CHANTIER 111 — bannières visuelles des familles du glossaire : 13 familles
# regroupées en 9 clusters visuels (images générées /assets/img/, 1920px).
GLX_IMG = {
    "Cryptography": "cat-cryptography.jpg",
    "Identity": "cat-identity.jpg", "Access": "cat-identity.jpg",
    "Network": "cat-network.jpg",
    "Cloud": "cat-cloud.jpg",
    "Endpoint": "cat-endpoint.jpg",
    "Operations": "cat-operations.jpg",
    "Threat": "cat-threat.jpg",
    "Architecture": "cat-architecture.jpg", "Application": "cat-architecture.jpg",
    "Framework": "cat-architecture.jpg", "Concept": "cat-architecture.jpg",
    "Data": "cat-data.jpg",
}

# CHANTIER 112 — médias réels (photos Wikimedia Commons / Openverse, licences
# CC BY / CC0 / PD — manifeste complet : qa/chantier112/media-manifest.json,
# page de crédits /media-credits). Textes alternatifs bilingues par slot.
ALT_IMG = {
    "cat-architecture.jpg": ("Brutalist concrete towers against the sky, monochrome", "Tours de béton brutalistes face au ciel, monochrome"),
    "cat-cloud.jpg": ("Server aisle in a data center, silhouette lighting", "Allée de serveurs dans un centre de données, contre-jour"),
    "cat-cryptography.jpg": ("Quantum computer cryostat in a laboratory", "Cryostat d'un calculateur quantique en laboratoire"),
    "cat-data.jpg": ("Aerial view of server racks in a data hall", "Vue aérienne de baies de serveurs dans une salle"),
    "cat-endpoint.jpg": ("Laptop on a modern office desk", "Ordinateur portable sur un bureau moderne"),
    "cat-identity.jpg": ("Biometric identity verification terminal", "Terminal de vérification d'identité biométrique"),
    "cat-network.jpg": ("Network patch panel with cables in a rack", "Panneau de brassage réseau et câbles en baie"),
    "cat-operations.jpg": ("Operations center with monitor wall and control desks", "Centre d'exploitation avec mur d'écrans et pupitres"),
    "cat-threat.jpg": ("Dark server racks with status LEDs", "Baies de serveurs sombres aux LED d'état"),
    "ind-education.jpg": ("University campus, library building", "Campus universitaire, bâtiment de bibliothèque"),
    "ind-energy-utilities.jpg": ("High-voltage transmission lines across the landscape", "Lignes très haute tension dans le paysage"),
    "ind-financial-services.jpg": ("Financial district towers at dusk", "Tours du quartier financier au crépuscule"),
    "ind-healthcare.jpg": ("Modern operating room under surgical lighting", "Bloc opératoire moderne sous éclairage chirurgical"),
    "ind-manufacturing.jpg": ("Robotic arms on an assembly line", "Bras robotisés sur une ligne d'assemblage"),
    "ind-public-sector.jpg": ("Modern government office building", "Bâtiment administratif moderne"),
    "ind-retail-ecommerce.jpg": ("Fulfillment center aisles with high-visibility staff", "Allées d'un centre logistique, personnel en gilet"),
    "ind-small-medium-business.jpg": ("Small team working on laptops in an office", "Petite équipe sur ordinateurs portables"),
    "ind-transportation-logistics.jpg": ("Container port with gantry cranes", "Port à conteneurs avec portiques"),
    "blog-law-proof.webp": ("Dim library aisle with rows of bound records", "Allée de bibliothèque et registres reliés"),
    "blog-morocco-data.webp": ("Modern building and palm-lined street in Morocco", "Bâtiment moderne et rue plantée de palmiers au Maroc"),
    "blog-nist-8547.webp": ("Macro photograph of quantum computer chip wiring", "Macro des câblages d'une puce de calculateur quantique"),
    "blog-outsourcing.webp": ("Professional working at a laptop with documents", "Professionnel au travail, ordinateur et documents"),
    "blog-passi-verify.webp": ("Technicians inspecting equipment together", "Techniciens inspectant un équipement ensemble"),
    "blog-ransomware.webp": ("Tape library racks for data backup", "Bibliothèque de bandes pour la sauvegarde des données"),
    "blog-rsa-hides.webp": ("Macro of a motherboard and electronic components", "Macro d'une carte mère et de composants électroniques"),
    "blog-zero-trust.webp": ("Bank vault door, close-up of the locking mechanism", "Porte de coffre-fort bancaire, gros plan sur le mécanisme de verrouillage"),
    "band-join.jpg": ("Modern office lounge, shared workspace", "Espace de repos d'un bureau moderne, espace partagé"),
    "careers-hero.jpg": ("Developer focused at a workstation", "Développeur concentré à son poste de travail"),
    "company-about.jpg": ("Modern workspace with desktop computer", "Espace de travail moderne avec ordinateur fixe"),
    "platform-hero.jpg": ("Structured network cabling in a rack", "Câblage réseau structuré en baie"),
    # chantier 113 Wave B — 2 héros Tier 2 neufs (crypto-intelligence, hub PQC)
    "crypto-hero.jpg": ("Enigma cipher machine, rotors and plugboard close-up", "Machine de chiffrement Enigma, rotors et tableau de connexions en gros plan"),
    "pqc-hero.jpg": ("NIST gold ion-trap chip, macro photograph", "Puce dorée de piège à ions du NIST, photographie macro"),
    # chantier 113 — Wave A (home) : 3 photographies réelles neuves + wide NIST
    "interlude-quantum.jpg": ("Technicians installing an IBM Quantum System One cryostat", "Techniciens installant un cryostat IBM Quantum System One"),
    "interlude-cabling.jpg": ("Black server rack being cabled, bundles of gray cables", "Baie de serveurs noire en cours de câblage, faisceaux de câbles gris"),
    "blog-nist-8547-wide.jpg": ("Macro photograph of a quantum processor chip, gold wiring on black", "Macro d'une puce de processeur quantique, câblage doré sur noir"),
}

def media_plate(img, ratio="8/4.6", alt="", loc="en"):
    """Chantier 111 : cadre hairline, ratio fixé (zéro CLS), object-fit cover,
    voile dégradé bas. CHANTIER 112 : photos réelles sous licence libre,
    alt bilingue réel (plus un alt vide), variante responsive srcset
    (-960/-640 générées par scripts/media_process_112.py) et dimensions
    explicites. Le clic ouvre la lightbox v111.G."""
    base = img.rsplit(".", 1)[0]
    ext = img.rsplit(".", 1)[-1]
    if not alt:
        alt = ALT_IMG.get(img, ("", ""))[0 if loc == "en" else 1]
    src = "/assets/img/%s" % img
    srcset = ""
    if ext == "jpg":
        srcset = (' srcset="/assets/img/%s-960.jpg 960w, /assets/img/%s-640.jpg 640w"'
                  ' sizes="(min-width: 760px) 46vw, 96vw"' % (base, base))
    elif ext == "webp":
        srcset = (' srcset="/assets/img/%s.webp 1x, /assets/img/%s-1152.webp 1.5x"' % (base, base))
    return ('<figure class="media-plate" style="aspect-ratio:%s">'
            '<img src="%s"%s alt="%s" loading="lazy" decoding="async">'
            '</figure>') % (ratio, src, srcset, esc(alt))
for p in PRODUCTS: BY[p["slug"]] = p
SBY = {s["slug"]: s for s in SOLUTIONS}
IBY = {i["slug"]: i for i in INDUSTRIES}
VBY = {s["slug"]: s for s in SERVICES}
GBY = {g["slug"]: g for g in GLOSSARY}
PBY = {p["slug"]: p for p in M.PARTNERS}

def resolve_related(loc, slugs):
    out = []
    for s in slugs:
        if s in BY:
            d = BY[s]; out.append((u(loc, "/products/" + s), d[loc]["title"], d[loc]["claim"]))
        elif s in VBY:
            d = VBY[s]; out.append((u(loc, "/services/" + s), d[loc]["title"], d[loc]["claim"]))
        elif s in SBY:
            d = SBY[s]; out.append((u(loc, "/solutions/" + s), d[loc]["title"], d[loc]["claim"]))
        elif s in IBY:
            d = IBY[s]; out.append((u(loc, "/industries/" + s), d[loc]["title"], d[loc]["claim"]))
    return out

def solutions_using(loc, slug):
    return [(s[loc]["title"], "/solutions/" + s["slug"]) for s in SOLUTIONS if slug in s["related"]]

def cut(text, n=165):
    """SEO : coupe à la frontière de mot sous n chars (max effectif n, pas n+1
    avec l'ellipse) — délègue au clip harmonisé du template."""
    import template as _T
    clipped = _T._clip_desc(text, hard=n)
    return clipped if len(clipped) <= n else clipped[:n].rsplit(" ", 1)[0]

# ---------------------------------------------------------------------------
# Chantier 36 : client JS du scanneur (page-scoped, zero dependency).
# Progressive enhancement : le formulaire fonctionne sans JS (GET /api/scan),
# avec JS les résultats se rendent en place. Aucun stockage.
# ---------------------------------------------------------------------------
def _scan_client_js(loc):
    import json as _json
    d = __import__("site_data_scan").SCAN_PAGE[loc]
    strings = dict(
        running=d["form_running"], err_empty=d["err_empty"], err_invalid=d["err_invalid"],
        err_network=d["err_network"], err_dns=d["err_dns"], err_timeout=d["err_timeout"],
        err_refused=d["err_refused"], err_generic=d["err_generic"],
        res_title=d["res_title"], res_for=d["res_for"], res_at=d["res_at"], res_ms=d["res_ms"],
        find_title=d["find_title"], th_surface=d["th_surface"], th_value=d["th_value"],
        th_verdict=d["th_verdict"], note_unknown=d["note_unknown"],
        vq_k=d["res_verdict_quantum"]["k"], vq_t=d["res_verdict_quantum"]["t"], vq_d=d["res_verdict_quantum"]["d"],
        vc_k=d["res_verdict_clean"]["k"], vc_t=d["res_verdict_clean"]["t"], vc_d=d["res_verdict_clean"]["d"],
        ve_k=d["res_verdict_error"]["k"], ve_t=d["res_verdict_error"]["t"],
        rpt_t=d.get("res_report_t", ""), rpt_d=d.get("res_report_d", ""),
        rpt_btn=d.get("res_report_btn", ""), rpt_done=d.get("res_report_done", ""),
        rpt_bad=d.get("res_report_bad", ""), rpt_mail=d.get("res_report_mail", ""),
        est_single=d.get("estate_single", ""), est_multi=d.get("estate_multi", ""),
        est_label=d.get("estate_label", ""), est_ph=d.get("estate_ph", ""),
        est_progress=d.get("estate_progress", ""), est_toomany=d.get("estate_err_toomany", ""),
        est_badhosts=d.get("estate_err_badhosts", ""), est_summary_t=d.get("estate_summary_t", ""),
        est_qv_txt=d.get("estate_qv_txt", ""), est_pq_txt=d.get("estate_pq_txt", ""),
        est_host=d.get("estate_host", ""), est_export=d.get("estate_export", ""),
        loc=loc,
        pdf_btn=d.get("pdf_btn", ""), pdf_run=d.get("pdf_run", ""),
        pdf_bad=d.get("pdf_bad", ""), pdf_note=d.get("pdf_note", ""),
        # Chantier 121 : la ligne de preuve — URL citable + CBOM
        cite_k=d.get("cite_k", ""), cite_t=d.get("cite_t", ""),
        cite_d=d.get("cite_d", ""), cite_copy=d.get("cite_copy", ""),
        cite_copied=d.get("cite_copied", ""), cite_copy_bad=d.get("cite_copy_bad", ""),
        cite_open=d.get("cite_open", ""),
        cbom_btn=d.get("cbom_btn", ""), cbom_run=d.get("cbom_run", ""),
        cbom_bad=d.get("cbom_bad", ""), cbom_note=d.get("cbom_note", ""),
        # Chantier 102 : prochaine étape dans le panneau de résultat
        next_k=d.get("next_k", ""), next_t=d.get("next_t", ""),
        next_d=d.get("next_d", ""), next_b=d.get("next_b", ""),
        next_url="/%s/pqc-assessment" % loc,
        save_k=d.get("save_k", ""), save_t=d.get("save_t", ""),
        save_d=d.get("save_d", ""), save_b=d.get("save_b", ""),
        save_url="/%s/account" % loc,
        # Chantier 123 : le scanner se souvient aussi (scans récents —
        # navigateur local, aucun stockage serveur).
        recent_k=d.get("recent_k", ""), recent_t=d.get("recent_t", ""),
        recent_d=d.get("recent_d", ""), recent_rescan=d.get("recent_rescan", ""),
        recent_add=d.get("recent_add", ""), recent_clear=d.get("recent_clear", ""),
        recent_day=d.get("recent_day", ""), recent_days=d.get("recent_days", ""),
        recent_expired=d.get("recent_expired", ""), recent_expwarn=d.get("recent_expwarn", ""),
        recent_expwarn_1=d.get("recent_expwarn_1", ""),
        recent_report=d.get("recent_report", ""),
        badge_qv=d.get("badge_qv", ""), badge_ok=d.get("badge_ok", ""),
        badge_na=d.get("badge_na", ""),
        estate_url="/%s/account/estate" % loc,
    )
    payload = _json.dumps(strings, ensure_ascii=False)
    js = """
(function () {
  "use strict";
  var S = %s;
  var form = document.querySelector("[data-scan-form]");
  if (!form) return;
  var input = form.querySelector("#scan-host");
  // CHANTIER 118 — pré-remplissage depuis ?host= (les profils d'hôtes de
  // l'Index PQC portent le visiteur vers un re-scan en direct de CE site —
  // la boucle du chemin, étape 9). Nettoyage identique à la soumission.
  try {
    var qh = new URLSearchParams(window.location.search).get("host");
    if (qh && input && !input.value) {
      input.value = String(qh).trim().toLowerCase()
        .replace(/^https?:\\/\\//, "").replace(/\\/$/, "")
        .split(":")[0].split("/")[0];
    }
  } catch (e) {}
  var btn = form.querySelector("[data-scan-btn]");
  var out = document.querySelector("[data-scan-results]");
  function esc(s) {
    var d = document.createElement("div"); d.textContent = String(s == null ? "" : s);
    return d.innerHTML;
  }
  function badgeFor(f) {
    if (f.quantum_vulnerable === true) return '<span class="scan-badge scan-badge--qv">' + esc(S.badge_qv) + '</span>';
    if (f.quantum_vulnerable === false) return '<span class="scan-badge scan-badge--ok">' + esc(S.badge_ok) + '</span>';
    return '<span class="scan-badge scan-badge--na">' + esc(S.badge_na) + '</span>';
  }
  function renderErr(msg) {
    out.hidden = false;
    out.innerHTML = '<div class="scan-verdict scan-verdict--err"><span class="scan-vk">' + esc(S.ve_k) + '</span>'
      + '<h3 class="scan-vt">' + esc(S.ve_t) + '</h3><p class="scan-vd">' + esc(msg) + '</p></div>';
  }
  // Chantier 102 : bloc « prochaine étape » dans le panneau de résultat —
  // le verdict vulnérable vient d'être lu ; l'action suit immédiatement,
  // l'hôte scanné est porté vers l'offre d'évaluation (part du scan).
  function renderNext(hosts, qvCount, totalHosts) {
    if (!S.next_t) return "";
    var hostsArg = hosts.slice(0, 5).join(",");
    var href = S.next_url + "?from=scan&hosts=" + encodeURIComponent(hostsArg)
      + "&qv=" + qvCount + (totalHosts > 1 ? "&hosts_total=" + totalHosts : "");
    return '<div class="scan-next" data-scan-next>'
      + '<div class="scan-next-txt"><p class="scan-next-k">' + esc(S.next_k) + '</p>'
      + '<h3 class="scan-next-t">' + esc(S.next_t) + '</h3>'
      + '<p class="scan-next-d">' + esc(S.next_d) + '</p></div>'
      + '<a class="btn btn-acid" href="' + href + '"><span>' + esc(S.next_b) + '</span></a>'
      + '</div>';
  }
  // CHANTIER 118 — la falaise naturelle : « Sauver ce parc » (étape 3 du chemin,
  // docs/CHANTIER-118/A2Z-MAP.md). Le scan vient de rendre une valeur réelle ;
  // la suite logique est de la CONSERVER — compte Recensement, 5 premiers
  // hôtes gratuits, aucune carte.
  function renderSave(hosts) {
    if (!S.save_t) return "";
    return '<div class="scan-save" data-scan-save>'
      + '<div class="scan-save-txt"><p class="scan-save-k">' + esc(S.save_k) + '</p>'
      + '<h3 class="scan-save-t">' + esc(S.save_t) + '</h3>'
      + '<p class="scan-save-d">' + esc(S.save_d) + '</p></div>'
      + '<a class="btn btn-acid" href="' + S.save_url + '?hosts=' + encodeURIComponent(hosts.join(",")) + '"><span>' + esc(S.save_b) + '</span></a>'
      + '</div>';
  }
  function render(data) {
    var qv = (data.summary && data.summary.quantum_vulnerable) || 0;
    var v = qv > 0 ? {k:S.vq_k, t:S.vq_t, d:S.vq_d, cls:"scan-verdict--qv"} : {k:S.vc_k, t:S.vc_t, d:S.vc_d, cls:"scan-verdict--ok"};
    var rows = (data.findings || []).map(function (f) {
      var label = f.nist_label || (f.nist_label === null ? S.note_unknown : "");
      return '<tr><td>' + esc(f.surface) + '</td><td><code>' + esc(f.value) + '</code></td>'
        + '<td>' + badgeFor(f) + ' <span class="scan-note-txt">' + esc(label) + '</span></td></tr>';
    }).join("");
    var meta = '<p class="scan-meta">' + esc(data.host) + ' — ' + esc(data.tls_version || "?") +
      (data.cipher ? " / " + esc(data.cipher) : "") +
      (data.elapsed_ms != null ? " — " + data.elapsed_ms + " " + esc(S.res_ms) : "") + '</p>';
    out.hidden = false;
    out.innerHTML = '<div class="scan-verdict ' + v.cls + '"><span class="scan-vk">' + esc(v.k) + '</span>'
      + '<h3 class="scan-vt">' + esc(v.t) + '</h3><p class="scan-vd">' + esc(v.d) + '</p></div>'
      + meta
      + renderSave([data.host])
      + '<table class="scan-table"><caption class="scan-tbl-title">' + esc(S.find_title) + '</caption>'
      + '<thead><tr><th>' + esc(S.th_surface) + '</th><th>' + esc(S.th_value) + '</th><th>' + esc(S.th_verdict) + '</th></tr></thead>'
      + '<tbody>' + rows + '</tbody></table>'
      + '<p class="scan-kbv">' + esc(data.defensive_note || "") + '</p>'
      + renderNext([data.host], qv, 1)
      + renderReport(data)
      + renderCite();
    // Chantier 43 (fix) : le jeton doit vivre dans le DOM — sans porte-jeton,
    // la soumission « envoyez-moi ce rapport » partait sans jeton (401 silencieux)
    if (data.token) {
      var hold = document.createElement("i");
      hold.hidden = true;
      hold.setAttribute("data-scan-token", data.token);
      out.insertBefore(hold, out.firstChild);
    }
  }
  function renderReport(data) {
    var tok = data && data.token, toks = data && data.tokens;
    if (!tok && !(toks && toks.length)) return ""; // no token issued — step hidden
    return '<div class="scan-report" data-scan-report>'
      + '<div class="scan-report-head">'
      + '<div><h3 class="scan-report-t">' + esc(S.rpt_t) + '</h3>'
      + '<p class="scan-report-d">' + esc(S.rpt_d) + '</p></div></div>'
      + '<form class="scan-report-form" data-scan-report-form>'
      + '<input type="email" required placeholder="you@company.com" aria-label="' + esc(S.rpt_mail) + '" data-scan-report-mail>'
      + '<button type="submit" class="btn btn-primary" data-scan-report-btn><span>' + esc(S.rpt_btn) + '</span></button>'
      + '</form>'
      + '<div class="scan-report-actions">'
      + '<button type="button" class="btn btn-outline" data-scan-pdf><span>' + esc(S.pdf_btn) + '</span></button>'
      + '<p class="scan-report-note">' + esc(S.pdf_note) + '</p>'
      + '</div>'
      + '<p class="scan-report-out" data-scan-report-out hidden></p>'
      + '<p class="scan-report-out" data-scan-pdf-out hidden></p>'
      + '</div>';
  }
  // CHANTIER 121 — la ligne de preuve : l'URL publique citable + le CBOM.
  // Un scan ne doit pas finir en capture d'écran : le verdict doit pouvoir
  // entrer dans un audit, un ticket ou un message — URL datée d'un côté,
  // artéfact machine-readable de l'autre. Rendu seulement si un jeton vit
  // dans le DOM (les boutons lisent collectTokens()).
  function renderCite() {
    if (!S.cite_t) return "";
    return '<div class="scan-cite" data-scan-cite>'
      + '<div class="scan-cite-txt"><p class="scan-cite-k">' + esc(S.cite_k) + '</p>'
      + '<h3 class="scan-cite-t">' + esc(S.cite_t) + '</h3>'
      + '<p class="scan-cite-d">' + esc(S.cite_d) + '</p></div>'
      + '<div class="scan-cite-row">'
      + '<button type="button" class="btn btn-outline" data-scan-cite-copy><span>' + esc(S.cite_copy) + '</span></button>'
      + '<a class="btn btn-primary" target="_blank" rel="noopener" data-scan-cite-open href="#"><span>' + esc(S.cite_open) + '</span></a>'
      + '<button type="button" class="btn btn-outline" data-scan-cbom><span>' + esc(S.cbom_btn) + '</span></button>'
      + '</div>'
      + '<p class="scan-cite-note">' + esc(S.cbom_note) + '</p>'
      + '<p class="scan-report-out" data-scan-cite-out hidden></p>'
      + '</div>';
  }
  function reportSubmit(ev, tokenOrTokens) {
    ev.preventDefault();
    var mailEl = document.querySelector("[data-scan-report-mail]");
    var out = document.querySelector("[data-scan-report-out]");
    var btn = document.querySelector("[data-scan-report-btn]");
    var mail = (mailEl && mailEl.value || "").trim();
    if (!mail || mail.indexOf("@") < 1) return;
    var lbl = btn && (btn.querySelector("span") || btn);
    var old = lbl ? lbl.textContent : "";
    if (lbl) lbl.textContent = S.rpt_btn + "…";
    if (btn) btn.disabled = true;
    var t0 = Date.now();
    var payload = {email: mail, locale: S.loc || "en",
                   elapsed_ms: Date.now() - (window.__scanAt || t0 - 10000)};
    if (Object.prototype.toString.call(tokenOrTokens) === "[object Array]") {
      payload.tokens = tokenOrTokens;
    } else {
      payload.token = tokenOrTokens;
    }
    fetch("/api/report", {method: "POST",
      headers: {"Content-Type": "application/json", "Accept": "application/json"},
      body: JSON.stringify(payload)
    }).then(function (r) { return r.json().then(function (j) { return {ok: r.ok, j: j}; }); })
      .then(function (p) {
        if (lbl) lbl.textContent = old;
        if (btn) btn.disabled = false;
        if (!out) return;
        out.hidden = false;
        if (p.ok && p.j && p.j.ok) {
          // Chantier 44 : la note du serveur dit la vérité (rapport PDF
          // envoyé automatiquement si configuré, sinon réponse humaine) —
          // on l'affiche telle quelle, repli local sinon.
          var note = (p.j.note && String(p.j.note).length > 10) ? String(p.j.note) : S.rpt_done;
          out.textContent = note + " " + (p.j.ref || "");
          out.classList.add("scan-report-out--ok");
        } else {
          out.textContent = S.rpt_bad;
          out.classList.add("scan-report-out--bad");
        }
      }).catch(function () {
        if (lbl) lbl.textContent = old;
        if (btn) btn.disabled = false;
        if (out) { out.hidden = false; out.textContent = S.rpt_bad; }
      });
  }
  function collectTokens() {
    var toksEl = document.querySelector("[data-scan-tokens]");
    var tokEl = document.querySelector("[data-scan-token]");
    var toks = null, tok = null;
    if (toksEl) { try { toks = JSON.parse(toksEl.getAttribute("data-scan-tokens") || "null"); } catch (e) { toks = null; } }
    if (tokEl) tok = tokEl.getAttribute("data-scan-token");
    return (toks && toks.length) ? toks : tok;
  }
  document.addEventListener("submit", function (ev) {
    var rf = ev.target.closest ? ev.target.closest("[data-scan-report-form]") : null;
    if (rf) reportSubmit(ev, collectTokens());
  });
  // ---------------------------------------------- Chantier 43 : PDF en libre-service
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("[data-scan-pdf]") : null;
    if (!b) return;
    var toks = collectTokens();
    if (!toks) return;
    var lbl = b.querySelector("span") || b;
    var old = lbl ? lbl.textContent : "";
    if (lbl) lbl.textContent = S.pdf_run || old;
    b.disabled = true;
    var payload = {format: "pdf", locale: S.loc || "en"};
    if (Object.prototype.toString.call(toks) === "[object Array]") payload.tokens = toks;
    else payload.token = toks;
    fetch("/api/report", {method: "POST",
      headers: {"Content-Type": "application/json", "Accept": "application/pdf"},
      body: JSON.stringify(payload)
    }).then(function (r) {
      if (!r.ok) throw new Error("http " + r.status);
      var cd = r.headers.get("Content-Disposition") || "";
      var m = /filename="?([^";]+)"?/i.exec(cd);
      return r.blob().then(function (blob) {
        return {blob: blob, name: (m && m[1]) || "harch-pqc-scan.pdf"};
      });
    }).then(function (p) {
      var url = URL.createObjectURL(p.blob);
      var a = document.createElement("a");
      a.href = url; a.download = p.name;
      document.body.appendChild(a); a.click();
      setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 400);
      if (lbl) lbl.textContent = old;
      b.disabled = false;
    }).catch(function () {
      if (lbl) lbl.textContent = old;
      b.disabled = false;
      var o = document.querySelector("[data-scan-pdf-out]");
      if (o) { o.hidden = false; o.textContent = S.pdf_bad; o.classList.add("scan-report-out--bad"); }
    });
  });
  // ---------------------------------------------- Chantier 121 : la ligne de preuve
  // URL citable : copie presse-papiers + ouverture ; CBOM : téléchargement.
  // Le lien est reconstruit depuis le jeton vivant dans le DOM — un scan
  // antérieur ne peut pas être « cité » après expiration (honnêteté).
  function reportUrl() {
    var t = collectTokens();
    if (!t) return null;
    if (Object.prototype.toString.call(t) === "[object Array]") {
      if (t.length !== 1) return null;   // la page citable = un hôte, un URL
      t = t[0];
    }
    return "/api/report?format=html&token=" + encodeURIComponent(t);
  }
  document.addEventListener("click", function (ev) {
    var cp = ev.target.closest ? ev.target.closest("[data-scan-cite-copy]") : null;
    if (cp) {
      var url = reportUrl();
      var o = document.querySelector("[data-scan-cite-out]");
      if (!url) return;
      var abs = window.location.origin + url;
      var done = function () { if (o) { o.hidden = false; o.textContent = S.cite_copied; o.classList.add("scan-report-out--ok"); } };
      var fail = function () { if (o) { o.hidden = false; o.textContent = S.cite_copy_bad + " " + abs; } };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(abs).then(done, fail);
      } else { fail(); }
      var oa = document.querySelector("[data-scan-cite-open]");
      if (oa) oa.href = url;
      return;
    }
    var oa2 = ev.target.closest ? ev.target.closest("[data-scan-cite-open]") : null;
    if (oa2) {
      var u2 = reportUrl();
      if (u2) oa2.href = u2;
      return;
    }
    var cb = ev.target.closest ? ev.target.closest("[data-scan-cbom]") : null;
    if (!cb) return;
    var t = collectTokens();
    if (!t) return;
    var lbl = cb.querySelector("span") || cb;
    var old = lbl ? lbl.textContent : "";
    if (lbl) lbl.textContent = S.cbom_run || old;
    cb.disabled = true;
    var payload = {format: "cbom", locale: S.loc || "en"};
    if (Object.prototype.toString.call(t) === "[object Array]") payload.tokens = t;
    else payload.token = t;
    fetch("/api/report", {method: "POST",
      headers: {"Content-Type": "application/json", "Accept": "application/json"},
      body: JSON.stringify(payload)
    }).then(function (r) {
      if (!r.ok) throw new Error("http " + r.status);
      var cd = r.headers.get("Content-Disposition") || "";
      var m = /filename="?([^";]+)"?/i.exec(cd);
      return r.blob().then(function (blob) {
        return {blob: blob, name: (m && m[1]) || "harch-cbom.json"};
      });
    }).then(function (p) {
      var url = URL.createObjectURL(p.blob);
      var a = document.createElement("a");
      a.href = url; a.download = p.name;
      document.body.appendChild(a); a.click();
      setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 400);
      if (lbl) lbl.textContent = old;
      cb.disabled = false;
    }).catch(function () {
      if (lbl) lbl.textContent = old;
      cb.disabled = false;
      var o = document.querySelector("[data-scan-cite-out]");
      if (o) { o.hidden = false; o.textContent = S.cbom_bad; o.classList.add("scan-report-out--bad"); }
    });
  });
  // ---------------------------------------------------------------- Chantier 41 : mode « parc »
  var mode = "single";
  var modeBtns = Array.prototype.slice.call(document.querySelectorAll("[data-scan-mode]"));
  var area = form.querySelector("#scan-hosts");
  var labelMulti = form.querySelector("[data-scan-label-multi]");
  function setMode(m) {
    mode = m;
    modeBtns.forEach(function (b) { b.classList.toggle("is-on", b.getAttribute("data-scan-mode") === m); });
    if (area) area.hidden = m !== "multi";
    if (labelMulti) labelMulti.hidden = m !== "multi";
    // en mode parc : l'input simple est masqué et désactivé (la validation
    // « required » ne doit pas bloquer la soumission du textarea) ; le
    // bouton d'envoi reste visible dans les deux modes
    input.hidden = m === "multi";
    input.disabled = m === "multi";
    var hostLbl = form.querySelector('label[for="scan-host"]');
    if (hostLbl) hostLbl.hidden = m === "multi";
  }
  modeBtns.forEach(function (b) { b.addEventListener("click", function () { setMode(b.getAttribute("data-scan-mode")); }); });
  function parseHosts(txt) {
    var lines = (txt || "").split(/[\\n,\\s;]+/);
    var hosts = [], bad = [], seen = {};
    lines.forEach(function (l) {
      var h = l.trim().toLowerCase().replace(/^https?:\\/\\//, "").replace(/\\/$/, "").split(":")[0].split("/")[0];
      if (!h) return;
      if (/^[a-z0-9.-]+$/.test(h) && h.indexOf("..") === -1 && !seen[h]) { seen[h] = 1; hosts.push(h); }
      else if (!/^[a-z0-9.-]+$/.test(h) || h.indexOf("..") !== -1) { if (bad.indexOf(h) < 0) bad.push(h); }
    });
    return {hosts: hosts, bad: bad};
  }
  function scanOne(host) {
    return fetch("/api/scan?host=" + encodeURIComponent(host), {headers: {Accept: "application/json"}})
      .then(function (r) { return r.json().then(function (j) { return {ok: r.ok, j: j}; }); });
  }
  function renderEstate(results) {
    // results: [{ok, j}] — un scan peut échouer (DNS, timeout) : le bloc
    // l'affiche honnêtement, les autres continuent
    var good = results.filter(function (p) { return p.ok && p.j && p.j.findings; });
    var blocks = results.map(function (p) {
      if (!p.ok || !p.j || !p.j.findings) {
        var host = (p.j && p.j.host) || p.host || "?";
        return '<div class="scan-host" data-scan-host-blk><h3 class="scan-host-h">'
          + esc(S.est_host) + ' <code>' + esc(host) + '</code></h3>'
          + '<p class="scan-host-err">' + esc(S.ve_t) + '</p></div>';
      }
      var qv = (p.j.summary && p.j.summary.quantum_vulnerable) || 0;
      var v = qv > 0 ? {t: S.vq_t, cls: "scan-host-qp--qv"} : {t: S.vc_t, cls: "scan-host-qp--ok"};
      var rows = (p.j.findings || []).map(function (f) {
        var label = f.nist_label || (f.nist_label === null ? S.note_unknown : "");
        return '<tr><td>' + esc(f.surface) + '</td><td><code>' + esc(f.value) + '</code></td>'
          + '<td>' + badgeFor(f) + ' <span class="scan-note-txt">' + esc(label) + '</span></td></tr>';
      }).join("");
      return '<div class="scan-host" data-scan-host-blk>'
        + '<h3 class="scan-host-h">' + esc(S.est_host) + ' <code>' + esc(p.j.host) + '</code>'
        + '<span class="scan-host-qp ' + v.cls + '">' + esc(v.t) + '</span></h3>'
        + '<table class="scan-table"><thead><tr><th>' + esc(S.th_surface) + '</th><th>' + esc(S.th_value) + '</th><th>' + esc(S.th_verdict) + '</th></tr></thead>'
        + '<tbody>' + rows + '</tbody></table></div>';
    }).join("");
    var tot = good.length;
    var qvHosts = 0, pqHosts = 0;
    good.forEach(function (p) {
      if ((p.j.summary && p.j.summary.quantum_vulnerable) > 0) qvHosts++;
      var kex = (p.j.findings || []).filter(function (f) { return f.surface === "Key-exchange group (transport)" && f.value === "X25519MLKEM768"; });
      if (kex.length) pqHosts++;
    });
    var summary = '<div class="scan-estate-sum"><h3>' + esc(S.est_summary_t) + '</h3><ul class="scan-estate-ul">'
      + '<li><b>' + qvHosts + ' / ' + tot + '</b> ' + esc(S.est_qv_txt) + '</li>'
      + '<li><b>' + pqHosts + ' / ' + tot + '</b> ' + esc(S.est_pq_txt) + '</li></ul>'
      + csvButton(good)
      + '</div>';
    var toks = good.map(function (p) { return p.j.token; }).filter(Boolean);
    var badNote = "";
    if (window.__estateBad && window.__estateBad.length) {
      badNote = '<p class="scan-progress scan-badnote">' + esc(S.est_badhosts) + ' '
        + esc(window.__estateBad.join(", ")) + '</p>';
      window.__estateBad = null;
    }
    // Chantier 102 : même « prochaine étape » côté parc — les hôtes scannés
    // (ceux qui ont répondu) partent vers l'évaluation.
    var goodHosts = good.map(function (p) { return p.j.host; });
    var nextBlk = qvHosts > 0 ? renderNext(goodHosts, qvHosts, tot) : "";
    // CHANTIER 118 — la falaise naturelle côté parc : les hôtes scannés partent
    // vers le compte Recensement (5 premiers gratuits, cf. renderSave).
    var saveBlk = tot > 0 ? renderSave(goodHosts) : "";
    out.hidden = false;
    out.innerHTML = badNote + summary + blocks + nextBlk + saveBlk
      + (toks.length ? renderReport({tokens: toks}) : "")
      + (toks.length ? renderCite() : "");
    // jetons du lot, pour le listener délégué
    var holder = document.createElement("i");
    holder.hidden = true;
    holder.setAttribute("data-scan-tokens", JSON.stringify(toks));
    out.insertBefore(holder, out.firstChild);
    window.__scanAt = Date.now();
  }
  function csvButton(good) {
    if (!good.length) return "";
    return '<button type="button" class="btn btn-outline" data-scan-csv><span>' + esc(S.est_export) + '</span></button>';
  }
  document.addEventListener("click", function (ev) {
    if (!ev.target.closest || !ev.target.closest("[data-scan-csv]")) return;
    var rows = [["host", "surface", "value", "quantum_vulnerable", "nist_verdict"]];
    window.__estateData && window.__estateData.forEach(function (p) {
      (p.j.findings || []).forEach(function (f) {
        rows.push([p.j.host, f.surface, f.value,
                   f.quantum_vulnerable === true ? "yes" : (f.quantum_vulnerable === false ? "no" : "n/a"),
                   f.nist_label || ""]);
      });
    });
    var csv = rows.map(function (r) {
      return r.map(function (c) { return '"' + String(c == null ? "" : c).replace(/"/g, '""') + '"'; }).join(",");
    }).join("\\r\\n");
    var blob = new Blob(["\\ufeff" + csv], {type: "text/csv;charset=utf-8"});
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url; a.download = "harch-pqc-estate.csv";
    document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 400);
  });
  function runEstate(hosts) {
    var lbl = btn.querySelector("span") || btn;
    var oldT2 = lbl.textContent;
    lbl.textContent = S.running; btn.disabled = true;
    out.hidden = false;
    out.innerHTML = '<p class="scan-progress" data-scan-progress>' + esc(S.est_progress) + ' 0/' + hosts.length + '</p>';
    var results = [];
    var chain = Promise.resolve();
    hosts.forEach(function (h, i) {
      chain = chain.then(function () {
        var pg = document.querySelector("[data-scan-progress]");
        if (pg) pg.textContent = S.est_progress + " " + (i + 1) + "/" + hosts.length + " — " + h;
        return scanOne(h).then(function (p) { p.host = h; results.push(p); })
          .catch(function () { results.push({ok: false, host: h, j: {host: h}}); });
      });
    });
    chain.then(function () {
      lbl.textContent = oldT2; btn.disabled = false;
      window.__estateData = results;
      renderEstate(results);
    });
  }
  // -------------------------------------- Chantier 123 : la mémoire courte du scanner
  // Les scans récents vivent dans CE navigateur (localStorage) — jamais
  // côté serveur. La porte du retour anonyme : re-scanner un hôte déjà
  // mesuré, rouvrir son rapport citable (tant que le jeton vit, 6 h), ou
  // rejoindre le compte Recensement. L'expiration du jeton est respectée :
  // un scan ancien ne propose PAS un lien mort (honnêteté 121).
  var RECENT_KEY = "harch.scans.v1", RECENT_CAP = 12, TOKEN_MS = 6 * 3600 * 1000;
  function recentGet() {
    try { var r = JSON.parse(localStorage.getItem(RECENT_KEY) || "null"); }
    catch (e) { return null; }
    return (r && r.v === 1 && r.scans) ? r : null;
  }
  function recentSet(scans) {
    try { localStorage.setItem(RECENT_KEY, JSON.stringify({v: 1, scans: scans})); }
    catch (e) {}
  }
  function remember(data) {
    if (!data || !data.host || data.error || !data.summary) return;
    var scans = (recentGet() || {scans: []}).scans.filter(function (x) { return x.host !== data.host; });
    scans.unshift({host: data.host, qv: data.summary.quantum_vulnerable || 0,
                   not_after: data.not_after || "", tls: data.tls_version || "",
                   token: data.token || null, t: Date.now(),
                   token_exp: data.token ? Date.now() + TOKEN_MS : 0});
    if (scans.length > RECENT_CAP) scans.length = RECENT_CAP;
    recentSet(scans);
    renderRecent();
  }
  function daysTo(na) {
    if (!na) return null;
    var t = Date.parse(na);
    if (isNaN(t)) return null;
    return Math.ceil((t - Date.now()) / 86400000);
  }
  function escA(s) { return esc(s).replace(/"/g, "&quot;"); }
  function renderRecent() {
    var box = document.querySelector("[data-scan-recent]");
    if (!box) return;
    var r = recentGet();
    if (!r || !r.scans.length) { box.hidden = true; box.innerHTML = ""; return; }
    var rows = r.scans.map(function (x) {
      var d = daysTo(x.not_after);
      var dd = (d === null) ? "" : (d < 0 ? S.recent_expired : d + " " + (d === 1 ? S.recent_day : S.recent_days));
      var when = new Date(x.t).toISOString().slice(0, 10);
      var rep = (x.token && x.token_exp && Date.now() < x.token_exp)
        ? ' <a class="text-link" target="_blank" rel="noopener" href="/api/report?format=html&token=' + encodeURIComponent(x.token) + '">' + esc(S.recent_report) + '</a>'
        : "";
      return '<li class="scan-rec-row">'
        + '<div class="scan-rec-host"><code>' + esc(x.host) + '</code>'
        + (x.qv > 0 ? '<span class="scan-badge scan-badge--qv">' + esc(S.badge_qv) + '</span>'
                    : '<span class="scan-badge scan-badge--ok">' + esc(S.badge_ok) + '</span>') + '</div>'
        + '<div class="scan-rec-when">' + esc(when) + ' · ' + esc(dd) + '</div>'
        + '<div class="scan-rec-act">'
        + '<button type="button" class="text-link" data-rec-rescan="' + escA(x.host) + '">' + esc(S.recent_rescan) + '</button>'
        + ' <a class="text-link" href="' + S.estate_url + '?hosts=' + encodeURIComponent(x.host) + '">' + esc(S.recent_add) + '</a>'
        + rep
        + '</div></li>';
    }).join("");
    var warn = 0;
    r.scans.forEach(function (x) {
      var d = daysTo(x.not_after);
      if (d !== null && d >= 0 && d <= 30) warn = warn + 1;
    });
    box.innerHTML = '<p class="scan-rec-k">' + esc(S.recent_k) + '</p>'
      + '<h3 class="scan-rec-t">' + esc(S.recent_t) + '</h3>'
      + (warn ? '<p class="scan-rec-warn">' + warn + " " + esc(warn === 1 ? S.recent_expwarn_1 : S.recent_expwarn) + '</p>' : "")
      + '<ul class="scan-rec-list">' + rows + '</ul>'
      + '<p class="scan-rec-note">' + esc(S.recent_d) + '</p>'
      + '<button type="button" class="text-link" data-rec-clear>' + esc(S.recent_clear) + '</button>';
    box.hidden = false;
  }
  document.addEventListener("click", function (ev) {
    var rs = ev.target.closest ? ev.target.closest("[data-rec-rescan]") : null;
    if (rs && input) {
      setMode("single");
      input.value = rs.getAttribute("data-rec-rescan");
      if (btn) btn.click();
      return;
    }
    var cl = ev.target.closest ? ev.target.closest("[data-rec-clear]") : null;
    if (cl) { recentSet([]); renderRecent(); }
  });

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (mode === "multi") {
      // ---- Chantier 41 : parc — jusqu'à 5 hôtes, séquentiel, progressif
      if (!area || !area.value.trim()) { renderErr(S.err_empty); return; }
      var parsed = parseHosts(area.value);
      if (parsed.hosts.length > 5) { renderErr(S.est_toomany); return; }
      if (!parsed.hosts.length) { renderErr(S.err_invalid); return; }
      // hôtes invalides retirés : on continue avec les valides, en le disant
      // (la note est réaffichée dans le rendu final du parc)
      window.__estateBad = parsed.bad.length ? parsed.bad : null;
      if (parsed.hosts.length) runEstate(parsed.hosts);
      else { renderErr(S.err_invalid); }
      return;
    }
    var host = (input.value || "").trim().toLowerCase();
    if (!host) { renderErr(S.err_empty); return; }
    if (!/^[a-z0-9.-]+$/.test(host) || host.indexOf("..") !== -1) { renderErr(S.err_invalid); return; }
    host = host.replace(/^https?:\\/\\//, "").replace(/\\/$/, "").split(":")[0].split("/")[0];
    var old = btn.querySelector("span") ? btn.querySelector("span") : btn;
    var oldT = old.textContent;
    old.textContent = S.running;
    btn.disabled = true;
    fetch("/api/scan?host=" + encodeURIComponent(host), {headers: {Accept: "application/json"}})
      .then(function (r) { return r.json().then(function (j) { return {ok: r.ok, j: j}; }); })
      .then(function (p) {
        old.textContent = oldT; btn.disabled = false;
        if (!p.ok) {
          var m = {timeout: S.err_timeout, refused: S.err_refused, dns: S.err_dns,
                   invalid: S.err_invalid, network: S.err_network}[p.j && p.j.error] || S.err_generic + (p.j && p.j.detail || p.j && p.j.error || "");
          renderErr(m); return;
        }
        window.__scanAt = Date.now();
        render(p.j);
        remember(p.j);
      })
      .catch(function () { old.textContent = oldT; btn.disabled = false; renderErr(S.err_network); });
  });
  // Chantier 123 : la mémoire courte s'affiche dès l'arrivée — le visiteur
  // qui revient retrouve ses scans passés sans compte, sans cookie serveur.
  renderRecent();
})();
""" % payload
    return js

# ---------------------------------------------------------------------------
# Homepage zigzag illustrations (line art, Harch orange)
ZIGZAG = {
 "fr": [
  ("Connecter", "Connectez vos équipes et vos applications en sécurité",
   "Le SASE préserve la productivité du travail hybride et sécurise les accès de vos équipes — humains comme machines — où qu'elles soient. Prenez la voie rapide vers le Zero Trust, avec un accès vérifié site par site, session par session.",
   "Demander une démo", "/get-started", "En savoir plus", "/solutions/sase-adoption",
   ("Transformation Zero Trust", "/solutions/zero-trust-transformation"),
   ("Sécurité de la main-d'œuvre hybride", "/solutions/hybrid-workforce-security")),
  ("Protéger", "Protégez vos applications et vos opérations, partout",
   "Pare-feu, WAF, anti-DDoS, XDR : protégez vos sites, vos applications et vos API contre les attaques connues comme émergentes — et arrêtez le ransomware sur toute sa chaîne, de l'accès initial au chiffrement massif.",
   "Découvrir les produits", "/products", "En savoir plus", "/solutions/ransomware-defense",
   ("Sécurité réseau", "/products/network-security"),
   ("Terminaux et XDR", "/products/endpoint-xdr")),
  ("Développer", "Adoptez l'IA en toute sécurité",
   "Les modèles et les agents s'invitent partout dans vos outils. Gouvernance, posture et défense à l'exécution : favorisez une adoption sûre de l'IA, pour les outils de vos équipes comme pour vos applications.",
   "Parler à un expert", "/contact", "En savoir plus", "/solutions/secure-ai-adoption",
   ("Sécurité du cloud", "/products/cloud-security"),
   ("Sécurité des identités", "/products/identity-security")),
 ],
 "en": [
  ("Connect", "Connect your teams and applications securely",
   "SASE keeps hybrid work productive while securing access for your people — and your machines — wherever they are. Take the fast path to Zero Trust, with verified access site by site, session by session.",
   "Request a demo", "/get-started", "Learn more", "/solutions/sase-adoption",
   ("Zero Trust transformation", "/solutions/zero-trust-transformation"),
   ("Hybrid workforce security", "/solutions/hybrid-workforce-security")),
  ("Protect", "Protect your applications and operations, everywhere",
   "Firewall, WAF, DDoS protection, XDR: defend your sites, apps and APIs against known and emerging attacks — and stop ransomware across its whole chain, from initial access to mass encryption.",
   "Explore products", "/products", "Learn more", "/solutions/ransomware-defense",
   ("Network security", "/products/network-security"),
   ("Endpoint & XDR", "/products/endpoint-xdr")),
  ("Develop", "Adopt AI safely",
   "Models and agents are moving into every tool you run. Governance, posture and runtime defense: enable a safe adoption of AI, for your teams' tools and your customer-facing applications alike.",
   "Talk to an expert", "/contact", "Learn more", "/solutions/secure-ai-adoption",
   ("Cloud security", "/products/cloud-security"),
   ("Identity security", "/products/identity-security")),
 ],
}

_ZZ_SVGS = {
 "connect": """<svg viewBox="0 0 460 340" fill="none" aria-hidden="true">
<g stroke="#17595A" stroke-width="1.8">
<circle cx="230" cy="170" r="104" stroke-dasharray="3 7" opacity=".5"/>
<rect x="168" y="112" width="124" height="116" rx="16" fill="#DCEBE7"/>
<path d="M200 160v36M260 160v36M200 178h60" stroke="#17595A" stroke-width="7" stroke-linecap="round"/>
<path d="M120 78 176 132M340 78 284 132M120 262 176 208M340 262 284 208" stroke-dasharray="2 6"/>
</g>
<g fill="#fff" stroke="#17595A" stroke-width="1.8">
<circle cx="92" cy="62" r="26"/><circle cx="368" cy="62" r="26"/>
<circle cx="92" cy="278" r="26"/><circle cx="368" cy="278" r="26"/>
</g>
<g stroke="#17595A" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" fill="none">
<path d="M84 62h16M92 54v16"/>
<path d="M360 70a8 8 0 100-16 10 10 0 0120 4 6 6 0 01-2 12z"/>
<path d="M84 278h16M92 270v16M86 286l12-16"/>
<path d="M362 286h12M362 270h12M362 270l12 16-4-4"/>
</g></svg>""",
 "protect": """<svg viewBox="0 0 460 340" fill="none" aria-hidden="true">
<g stroke="#17595A" stroke-width="1.8">
<path d="M230 46l76 30v62c0 46-32 84-76 98-44-14-76-52-76-98V76z" fill="#DCEBE7"/>
<path d="M196 152l24 26 46-52" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M110 286h240" />
<path d="M148 286a82 26 0 01212 0" stroke-dasharray="3 7" opacity=".55"/>
<circle cx="110" cy="286" r="5" fill="#17595A"/><circle cx="230" cy="270" r="5" fill="#17595A"/><circle cx="350" cy="286" r="5" fill="#17595A"/>
</g></svg>""",
 "ai": """<svg viewBox="0 0 460 340" fill="none" aria-hidden="true">
<g stroke="#17595A" stroke-width="1.8">
<rect x="170" y="110" width="120" height="120" rx="18" fill="#DCEBE7"/>
<rect x="196" y="136" width="68" height="68" rx="10"/>
<path d="M230 96v14M230 230v14M156 170h14M290 170h14M196 96v14M264 96v14M196 230v14M264 230v14M156 124h14M290 124h14M156 216h14M290 216h14"/>
<path d="M120 60 170 100M340 60 290 100M120 280 170 240M340 280 290 240" stroke-dasharray="2 6"/>
</g>
<g fill="#17595A"><circle cx="110" cy="52" r="6"/><circle cx="350" cy="52" r="6"/><circle cx="110" cy="288" r="6"/><circle cx="350" cy="288" r="6"/></g>
<path d="M230 156l5 12 12 2-9 9 2 13-10-6-10 6 2-13-9-9 12-2z" fill="#17595A"/></svg>""",
}
_ZZ_ART = ["connect", "protect", "ai"]

# ---------------------------------------------------------------------------
# v8 interaction layer — SOC pulse ticker + diagnostic wizard
PULSE_EVENTS_REMOVED = {
 "fr": ["Accès anormal refusé — MFA manquant",
        "Pièce jointe malveillante isolée",
        "Tentative d'hameçonnage bloquée",
        "Compte compromis neutralisé",
        "Scan de vulnérabilités terminé",
        "Signal d'accès initial détecté — surveillance renforcée",
        "Mise à jour des règles WAF déployée",
        "Nouvelle campagne BEC identifiée"],
 "en": ["Abnormal sign-in blocked — MFA challenge failed",
        "Malicious attachment quarantined",
        "Phishing attempt blocked",
        "Compromised account contained",
        "Vulnerability scan completed",
        "Initial-access signal detected — monitoring raised",
        "WAF rule update deployed",
        "New BEC campaign identified"],
}
_DIAG_SECTORS = [("finance", "financial-services"), ("health", "healthcare"),
                 ("public", "public-sector"), ("industry", "manufacturing"),
                 ("retail", "retail-ecommerce"), ("smb", "small-medium-business")]
_DIAG_PRIORITY = [("remote", "sase-adoption"), ("ransomware", "ransomware-defense"),
                  ("soc", "soc-modernization"), ("cloud", "cloud-migration-security"),
                  ("ai", "secure-ai-adoption"), ("compliance", None)]
_DIAG_SERVICE = {"early": "virtual-ciso", "mid": "penetration-testing", "mature": "tabletop-exercises"}

def _diag_module(loc):
    """Interactive 3-question starter wizard — data-driven from the site modules."""
    ind_by = {i["slug"]: i for i in INDUSTRIES}
    sol_by = {s["slug"]: s for s in SOLUTIONS}
    srv_by = {s["slug"]: s for s in SERVICES}
    if loc == "fr":
        title = "Trouvez votre point de départ"
        sub = "Trois questions, une recommandation. Aucune donnée collectée."
        steps = ["Votre secteur", "Votre priorité", "Votre maturité"]
        out_k = "Recommandation"
        ph = "Complétez les trois questions — votre recommandation s'affiche ici."
        reset = "Recommencer"
        cta1 = "Voir le programme"
        cta2 = "Voir le service"
        sec_ph = "Secteur"
        sec_lead = "Pour votre secteur :"
        compliance_t = "Conformité"
        mat = {
         "early": {"t": "On part de zéro",
                   "d": "Commencez par structurer : cartographie des risques et écarts par rapport au référentiel."},
         "mid": {"t": "Des bases existent",
                 "d": "Vos bases tiennent — testez-les : audit technique ciblé et exercice de réponse."},
         "mature": {"t": "Programme mature",
                   "d": "Maintenez la vigilance : exercices tabletop réguliers et chasse aux menaces."},
        }
    else:
        title = "Find your starting point"
        sub = "Three questions, one recommendation. Zero data collected."
        steps = ["Your sector", "Your priority", "Your maturity"]
        out_k = "Recommendation"
        ph = "Answer the three questions — your recommendation appears here."
        reset = "Start over"
        cta1 = "See the program"
        cta2 = "See the service"
        sec_ph = "Sector"
        sec_lead = "For your sector:"
        compliance_t = "Compliance"
        mat = {
         "early": {"t": "Starting from zero",
                   "d": "Start by structuring: risk mapping and gaps against the framework."},
         "mid": {"t": "Foundations in place",
                 "d": "Your foundations hold — test them: targeted technical audit and a response exercise."},
         "mature": {"t": "Mature program",
                   "d": "Keep the edge: regular tabletop exercises and threat hunting."},
        }
    # option labels
    sector_opts = {}
    for key, slug in _DIAG_SECTORS:
        ind = ind_by.get(slug)
        if ind:
            sector_opts[key] = {"t": ind[loc]["title"], "u": u(loc, "/industries/" + slug)}
    prio_opts = {}
    for key, slug in _DIAG_PRIORITY:
        if slug is None:
            prio_opts[key] = {"t": compliance_t, "s": {"t": compliance_t, "u": u(loc, "/compliance"),
                                                        "d": ""}}
            continue
        s = sol_by.get(slug)
        if s:
            prio_opts[key] = {"t": s[loc]["title"], "s": {"t": s[loc]["title"], "u": u(loc, "/solutions/" + slug),
                                                          "d": s[loc]["claim"]}}
    mat_opts = {}
    for key, slug in _DIAG_SERVICE.items():
        srv = srv_by.get(slug)
        m = dict(mat[key])
        if srv:
            m["v"] = {"t": srv[loc]["title"], "u": u(loc, "/services/" + slug)}
        mat_opts[key] = m
    data = {"sector": sector_opts, "priority": prio_opts, "maturity": mat_opts,
            "strings": {"eyebrow": out_k, "ph": ph, "reset": reset, "cta1": cta1, "cta2": cta2,
                        "sec": sec_ph, "sec_lead": sec_lead}}
    step_html = ""
    groups = [("sector", steps[0], sector_opts), ("priority", steps[1], prio_opts), ("maturity", steps[2], mat_opts)]
    for q, label, opts in groups:
        chips = "".join('<button type="button" class="chip" data-diag-q="%s" data-diag-v="%s">%s</button>'
                        % (q, esc(k), esc(v["t"])) for k, v in opts.items())
        step_html += ('<div class="diag-step"><p class="diag-step-h">%s</p>'
                      '<div class="chips" role="group" aria-label="%s">%s</div></div>') % (
            esc(label), esc(label), chips)
    if loc == "fr":
        ex_k = "Exemples de recommandations"
        ex = [("Finance", "Zero Trust d'abord", "Accès étendu, flux critiques"), ("Santé", "Conformité d'abord", "Données sensibles, exigences fortes"), ("Secteur public", "SOC d'abord", "Menaces soutenues, moyens comptés")]
    else:
        ex_k = "Example recommendations"
        ex = [("Finance", "Zero Trust first", "Broad access, critical flows"), ("Healthcare", "Compliance first", "Sensitive data, hard requirements"), ("Public sector", "SOC first", "Sustained threats, counted means")]
    ex_html = ('<div class="diag-examples"><p class="diag-ex-k">%s</p><div class="diag-ex-grid">%s</div></div>' % (
        esc(ex_k), "".join(
            '<div class="diag-ex-card" tabindex="0"><span class="diag-ex-s">%s</span><b>%s</b><span>%s</span></div>' % (
                esc(s), esc(t), esc(d)) for s, t, d in ex)))
    ph_full = esc(ph)
    return ('<section class="section alt" id="diag"><div class="container">'
            '<div class="section-head"><h2>%s</h2><p class="lede">%s</p></div>'
            '<div class="diag" data-diag>%s'
            '<div class="diag-out" data-diag-out hidden>'
            '<p class="diag-out-k">%s</p><h3 class="diag-out-t"></h3><p class="diag-out-d"></p>'
            '<div class="diag-out-ctas"></div>'
            '<button type="button" class="diag-reset" data-diag-reset>%s</button></div>'
            '<p class="diag-ph" data-diag-ph>%s</p>%s'
            '</div>'
            '<script type="application/json" data-diag-data>%s</script>'
            '</div></section>') % (
        esc(title), esc(sub), step_html, esc(out_k), esc(reset), ph_full, ex_html,
        json.dumps(data, ensure_ascii=False))

def _architecture_section(loc):
    """Interactive architecture explorer — the seven domains of the program,
    stacked as selectable slabs with a live detail panel (home showpiece)."""
    prods_by_group = {}
    for p in PRODUCTS:
        prods_by_group.setdefault(p["group"], []).append(p)
    if loc == "fr":
        kick = "L'architecture du programme"
        title = "Sept domaines qui se renforcent"
        lede = "Chaque domaine du programme Harch renforce les autres — sélectionnez un domaine pour voir son rôle et ses capacités."
        role = "Rôle du domaine"
        caps_l = "Capacités"
        cta = "Explorer ce domaine"
        auto = "Parcours automatique — cliquez pour prendre la main"
    else:
        kick = "The program architecture"
        title = "Seven domains that reinforce each other"
        lede = "Every Harch domain strengthens the others — select a domain to see its role and capabilities."
        role = "Domain role"
        caps_l = "Capabilities"
        cta = "Explore this domain"
        auto = "Auto-tour running — click to take over"
    slabs = []
    panels = []
    for gi, gslug in enumerate(GROUPS):
        gname = GROUPS[gslug][loc == "fr"]
        n = len(prods_by_group.get(gslug, []))
        active = " is-on" if gi == 0 else ""
        slabs.append(
            '<button type="button" class="arch-slab%s" data-arch="%s" id="arch-tab-%s"'
            ' aria-controls="arch-panel-%s" aria-expanded="%s">'
            '%s<span class="arch-slab-txt"><strong>%s</strong><em>%d %s</em></span>'
            '<span class="arch-slab-n" aria-hidden="true">%02d</span></button>' % (
                active, gslug, gslug, gslug, "true" if gi == 0 else "false",
                icon(GROUP_ICON[gslug], "ico arch-slab-ico"), esc(gname), n,
                esc(("capacités" if loc == "fr" else "capabilities")), gi + 1))
        chips = "".join('<a class="arch-chip" href="%s">%s</a>' % (
            u(loc, "/products/" + p["slug"]), esc(p[loc]["title"])) for p in prods_by_group.get(gslug, []))
        panels.append(
            '<div class="arch-panel%s" id="arch-panel-%s" role="region" aria-labelledby="arch-tab-%s"%s>'
            '<p class="arch-panel-k">%s</p><h3>%s</h3><p>%s</p>'
            '<p class="arch-caps-l">%s · %d</p><div class="arch-chips">%s</div>'
            '<a class="btn btn-outline btn-arch" href="%s">%s</a></div>' % (
                " is-on" if gi == 0 else "", gslug, gslug, "" if gi == 0 else ' hidden',
                esc(role), esc(gname), esc(GROUP_INTRO[gslug][loc == "fr"]),
                esc(caps_l), n, chips,
                u(loc, "/products/" + gslug), esc(cta)))
    return ('<section class="arch-sec"><div class="container">'
            '<div class="section-head"><p class="arch-k">%s</p><h2 class="arch-h">%s</h2>'
            '<p class="arch-lede">%s</p></div>'
            '<div class="arch" data-arch data-auto-note="%s">'
            '<div class="arch-stack" role="tablist" aria-label="%s">%s</div>'
            '<div class="arch-panels">%s</div>'
            '</div></div></section>') % (
        esc(kick), esc(title), esc(lede), esc(auto), esc(title), "".join(slabs), "".join(panels))

def _zigzag_row(loc, i, data):
    kicker, h2, p, cta, cta_h, link, link_h, also1, also2 = data
    flip = ' zz-flip' if i % 2 == 1 else ''
    items = ""
    for t, h in (also1, also2):
        if t and h:
            items += '<li><a href="%s">%s</a></li>' % (u(loc, h), esc(t))
    also = ""
    if items:
        see = "Voir aussi" if loc == "fr" else "See also"
        also = '<p class="zz-also"><span>%s</span><ul class="zz-also-list">%s</ul>' % (esc(see), items)
    return ('<div class="zz-row%s">'
            '<div class="zz-copy"><p class="zz-kicker">%s</p><h2>%s</h2><p>%s</p>'
            '<div class="zz-cta"><a class="btn btn-primary" href="%s">%s</a>'
            '<a class="text-link" href="%s">%s <span aria-hidden="true">→</span></a></div>%s</div>'
            '<div class="zz-art">%s</div></div>') % (
            flip, esc(kicker), esc(h2), esc(p), u(loc, cta_h), esc(cta),
            u(loc, link_h), esc(link), also, _ZZ_SVGS[_ZZ_ART[i]])

def render_home(loc):
    """Chantier 55 — la page d'accueil devient la porte du sujet : la
    transition post-quantique. Toutes les affirmations proviennent du
    contenu sourcé du centre de connaissances (site_data_pqc) ; le
    programme général (7 domaines) reste en position secondaire (rail).
    Le CTA primaire reste le chemin d'argent vivant (chantier 51) :
    scan gratuit → offre à tarifs publiés."""
    Q = PQCD.PQC_HUB[loc]; S = PQCD.PQC_SHARED[loc]
    # — hero 3 lignes uppercase (v23), sous-titre mono, preuve mesurée
    # CHANTIER 93 (pattern 1 du référent — titre rotatif cinématique) :
    # la 2e ligne devient un rotateur à 3 états, data-rotatées par JS
    # (reduced-motion : statique). Les mots restent le lexique mesuré du
    # hero v23 — aucun mot nouveau n'est introduit.
    if loc == "fr":
        hero_lines = ["Sécurité", "post-quantique,", "conçue|"]
        hero_rotor = ["post-quantique", "vérifiable", "publiée"]
        # CHANTIER 119 (lentille CISO) : le sous-titre ne redit plus
        # « conçue » (le H1 vient de le dire) et commence par une capitale —
        # l'audit VLM live lisait « starts lowercase, repeats engineered ».
        hero_sub = ["Des normes NIST FIPS 203/204/205 au scan TLS en direct —",
                    "le chemin de migration complet, prix publiés compris."]
        proof = ["FIPS 203 · 204 · 205 — normatisées",
                 "scan TLS gratuit — en direct",
                 "prix publiés — sans appel commercial"]
        hero_cta_primary = "Scanner un point de terminaison"
        # CHANTIER 119 (r2) : « PQC » est épelé au premier contact (l'audit VLM :
        # acronyme jamais développé pour un premier visiteur).
        hero_cta_secondary = "Évaluations post-quantiques — tarifs fixes"
        vision = ("Harch Security est construite autour de la transition que toute "
                  "l'industrie doit maintenant opérer — de RSA et des courbes elliptiques "
                  "vers les normes post-quantiques du NIST. Nous publions le centre de "
                  "connaissances, la méthodologie de migration et les outils qui "
                  "fonctionnent : chaque affirmation sourcée, aucun client inventé, "
                  "aucun passé fabriqué. Le programme de sécurité au complet — sept "
                  "domaines, du réseau à l'IA — reste sur ce site, conçu selon la "
                  "même exigence de preuve.")
        wave_t = "Pourquoi le calendrier a bougé"
        wave_s = ("Juin–décembre 2026 : la migration est passée du sujet de "
                  "planification à l'obligation datée.")
        # chantier 70 : l'ancien bloc de 8 lignes (défaut VLM 69) en 2 paragraphes
        wave_paras = [
            ("Juin–décembre 2026 : la migration est passée du sujet de planification "
             "à l'obligation datée. Trois mouvements dans le registre publié."),
            ("L'Executive Order 14412 fixe les échéances fédérales, NIST IR 8547 rend "
             "les dates générales — dépréciation après 2030, interdiction après 2035, "
             "quelle que soit la taille de clé — et, le 2 décembre, la NSA, la CISA et "
             "l'ONCD demandent d'accélérer immédiatement, progrès de l'IA compris."),
        ]
        std_t = "Les normes qui remplacent RSA et l'ECC"
        act_t = "Passer à l'action"
        prog_t = "Le reste du programme"
        prog_s = ("Le post-quantique est le sujet ; il n'est pas toute la sécurité. "
                  "Les sept domaines couvrent le reste du patrimoine.")
        prog_p = ("Chaque domaine porte sa propre carte de capacités, et chaque page "
                  "porte ses étiquettes d'honnêteté : ce qui est implémenté, ce qui "
                  "est en développement, ce qui est long terme. Le programme se "
                  "parcourt comme le centre : domaine par domaine, preuve après "
                  "preuve.")
        news_t = "Notes et références"
        news_s = "Les notes éducatives de la branche, du registre au terrain."
        read = "Lire la note"
        b1 = "Note"; b2 = "Référence"
        g_d = "%d termes de référence, définis clairement." % len(GL.GLOSSARY)
        d1 = "Le rapport NIST final déprécie RSA et ECDSA après 2030 — voici ce que ça change."
        d2 = "Les certificats sont la fraction visible. Le plan de migration doit trouver le reste."
        t1 = "NIST IR 8547 est final : ce que disent vraiment les échéances 2030 et 2035"
        t2 = "Inventaire cryptographique : où se cache vraiment RSA dans l'entreprise moderne"
        t3 = "Glossaire de la cybersécurité"
        browse = "Parcourir"
        news = (u(loc, "/blog/nist-ir-8547-what-changes"), "Blog",
                "NIST IR 8547 est final : ce que disent vraiment les échéances 2030 et 2035")
    else:
        hero_lines = ["Post-quantum", "security,", "engineered|"]
        hero_rotor = ["security", "verifiable", "published"]
        # CHANTIER 119 (lentille CISO) : capital start, no repeated "engineered",
        # prices mentioned — the sub is a value line, not a subtitle echo.
        hero_sub = ["From the NIST FIPS 203/204/205 standards to a live TLS scan —",
                    "the whole migration path, published prices included."]
        proof = ["FIPS 203 · 204 · 205 — standardized",
                 "free TLS scan — live on this site",
                 "published prices — no sales call"]
        hero_cta_primary = "Scan one endpoint free"
        # CHANTIER 119 (r2) : PQC spelled out — the acronym was never expanded
        # for a first-time buyer (VLM audit).
        hero_cta_secondary = "Post-quantum assessments — fixed fees"
        vision = ("Harch Security is built around the transition the whole industry "
                  "must now make — from RSA and elliptic curves to NIST's "
                  "post-quantum standards. We publish the knowledge center, the "
                  "migration methodology and the working tools: every claim "
                  "sourced, no invented clients, no fabricated track record. The "
                  "broader security program — seven domains, from network to AI — "
                  "stays on this site, engineered to the same standard of proof.")
        wave_t = "Why the schedule moved"
        wave_s = ("June–December 2026: migration went from a planning topic to a "
                  "dated obligation.")
        # chantier 70 : intro découpée (défaut VLM 69 : mur de texte 8 lignes)
        wave_paras = [
            ("June–December 2026: migration went from a planning topic to a dated "
             "obligation. Three moves in the published record."),
            ("Executive Order 14412 set the federal deadlines, NIST IR 8547 made the "
             "retirement dates general — deprecated after 2030, disallowed after 2035, "
             "regardless of key size — and on December 2 the NSA, CISA and ONCD told "
             "organizations to accelerate immediately, AI advances included."),
        ]
        std_t = "The standards that replace RSA and ECC"
        act_t = "Where to start"
        prog_t = "The rest of the program"
        prog_s = ("Post-quantum is the subject; it is not the whole of security. "
                  "The seven domains cover the rest of the estate.")
        prog_p = ("Each domain carries its own map of capabilities, and every page "
                  "carries its honesty labels: what is implemented, what is in "
                  "development, what is long-term. The program reads like the "
                  "knowledge center does — domain by domain, proof after proof.")
        news_t = "Notes and references"
        news_s = "Educational notes from the branch — from the record to the estate."
        read = "Read the note"
        b1 = "Article"; b2 = "Reference"
        g_d = "%d reference terms, clearly defined." % len(GL.GLOSSARY)
        d1 = "The final NIST report deprecates RSA and ECC after 2030 — here is what changes."
        d2 = "Certificates are the visible fraction. The migration plan has to find the rest."
        t1 = "NIST IR 8547 is final: what the 2030 and 2035 deadlines actually say"
        t2 = "Cryptographic inventory: where RSA actually hides in a modern enterprise"
        t3 = "Cybersecurity glossary"
        browse = "Browse"
        news = (u(loc, "/blog/nist-ir-8547-what-changes"), "Blog",
                "NIST IR 8547 is final: what the 2030 and 2035 deadlines actually say")
    # 1 — cinematic hero, CTAs = chemin d'argent vivant (chantier 51)
    # CHANTIER 87 : le terminal devient VIVANT (machine à états, frappe,
    # replay) — la preuve technique du premier écran est un instrument.
    # CHANTIER 93 : rotor = pattern 1 du référent (capture 1.PNG — le titre
    # cyclique « Sovereign AI Systems / for Every Decision »), appliqué à la
    # 2e ligne du H1, JS data-rotaté, reduced-motion statique.
    body = T.hero_home(loc, hero_lines, hero_sub, proof,
                       u(loc, "/pqc-scan"), hero_cta_primary,
                       u(loc, "/pqc-assessment"), hero_cta_secondary,
                       news, art=T.terminal_v26(loc), rotor=hero_rotor)
    # CHANTIER 87 — bande de faits vérifiables : les compteurs VRAIS des
    # artefacts épinglés (viz87.facts_band_data — aucun chiffre non dérivé).
    import viz87 as VZ
    fb = VZ.facts_band_data()
    if loc == "fr":
        facts_l = [("actifs", "enregistrés"), ("impacts", "de dépendance"),
                   ("chemins", "multi-sauts"), ("contraintes", "observées"),
                   ("packages", "de migration"), ("relations", "cartographiées")]
        facts_t = "La matière première, comptée sur le registre épinglé"
        facts_s = "chaque chiffre est lu depuis les artefacts sha256-épinglés — cliquable dans /proof"
    else:
        facts_l = [("assets", "recorded"), ("dependency", "impacts"),
                   ("paths", "multi-hop"), ("constraints", "observed"),
                   ("packages", "migration"), ("relations", "mapped")]
        facts_t = "The raw material, counted off the pinned record"
        facts_s = "every number is read from the sha256-pinned artifacts — clickable in /proof"
    vals = [fb["assets"], fb["impacts"], fb["paths"], fb["constraints"],
            fb["packages"], fb["relations"]]
    facts_html = ('<section class="v26-band v26-band--tight v26-r">'
                  '<div class="container">'
                  '<div class="section-head pqc-head"><div><h2>%s</h2>'
                  '<p class="lede">%s</p></div></div>'
                  '<a class="v26-facts" href="%s">%s</a></div></section>') % (
        esc(facts_t), esc(facts_s), u(loc, "/proof"),
        "".join('<span class="v26-facts__cell"><span class="v26-facts__n">%s</span>'
                 '<span class="v26-facts__l">%s · %s</span>'
                 '<span class="v26-facts__src">%s</span></span>' % (
                     n, esc(l[0]), esc(l[1]), "lab · assessment-1.0.0" if loc == "en" else "lab · assessment-1.0.0")
                 for n, l in zip(vals, facts_l)))
    body += facts_html
    # CHANTIER 93 (pattern 2 du référent, capture 2) — « The signal » :
    # carrousel à étiquettes-filtres, slides edge-peeking, contenu réel
    # (notes publiées + compteurs du registre). Insert immédiatement après
    # la bande de faits : 2e écran = le flux, comme la home du référent.
    # CHANTIER 107 (captures 0042/0043/0045/0046 — directives 1/8/12) : le
    # carrousel passe au pass 107 — flèches ‹ › rectangulaires, première
    # slide plein cadre à carte-titre ancrée, titre en fondu ligne par
    # ligne, frange d'aperçu, slides inactives estompées. Mêmes données
    # réelles (palantir93.signal_data — aucune duplication, aucune
    # fabrication).
    import palantir93 as P93
    import palantir107 as P107
    body += P107.signal_carousel(loc)
    # 2 — vision statement (light) — l'identité, PQC d'abord
    # v25 : raccord sombre→clair en bande de jonction 24 px (numéro mono 02 —
    # le hero est l'écran 1, la vision l'écran 2 du récit home).
    # CHANTIER 93 (pattern 3 du référent, capture 3) : emphase pâle sur le
    # mot-charnière du statement (« every claim sourced » / « chaque
    # affirmation sourcée ») — le même procédé que « AI-driven » en gris pâle
    # dans le grand titre du référent.
    vision_emph = ("chaque affirmation sourcée" if loc == "fr"
                   else "every claim sourced")
    body += T.vision_section(loc, vision, num="02", emph=vision_emph)
    body += P93.build_more(loc)
    body += P93.record_cards(loc)
    # CHANTIER 107 (capture 0048 — directive 11) — « Our software » : index
    # monumental /0.1 /0.2 … des VRAIES familles produits (GROUPS, même
    # numérotation que le hub /products), inséré après les cartes du
    # registre, avant la bande chaîne — l'ordre du référent (0047→0048).
    body += P107.software_index(loc)
    # CHANTIER 87 — 02b · LE RÉCIT CHAÎNÉ : la chaîne cryptographique TSF
    # devient un récit scrollé (v26-chron) ; chaque étape porte UN fait VRAI
    # épinglé. C'est la narration que les concurrents n'ont pas : eux n'ont
    # pas de chaîne réelle à montrer.
    chain_steps = VZ.chain_diagram(loc, "full")
    # Chantier 110 : _chain_facts était français des deux côtés (seul
    # orchestration était loc-aware) — la home EN affichait « 87 actifs ·
    # 2 relations », « 18 impacts · 173 chemins », « 69 contraintes ».
    # Aligné sur le libellé canonique de la salle des instruments
    # (palantir107.iso_scene) : wording identique d'un écran à l'autre.
    _chain_facts = {
        "discovery": ("scans · adapters · inventories" if loc == "en"
                      else "scans · adapters · inventaires", "discovery-1.0.0"),
        "cbom": (("%d assets · %d relations" if loc == "en" else "%d actifs · %d relations")
                 % (fb["assets"], fb["relations"]), "cbom-1.0.0"),
        "assessment": (("%d impacts · %d paths" if loc == "en" else "%d impacts · %d chemins")
                       % (fb["impacts"], fb["paths"]), "assessment-1.0.0"),
        "migration": (("%d constraints · %d packages" if loc == "en" else "%d contraintes · %d packages")
                      % (fb["constraints"], fb["packages"]), "migration-1.0.0"),
        "orchestration": ("gouvernance · dérive · ré-approbation" if loc == "fr"
                          else "governance · drift · re-approval", "orchestration-1.0.0"),
    }
    if loc == "fr":
        chain_t = "La chaîne, de bout en bout"
        chain_s = "ce que chaque couche produit — et ce que la suivante hérite"
    else:
        chain_t = "The chain, end to end"
        chain_s = "what each layer produces — and the next one inherits"
    steps_html = []
    for i, (sid, title, desc) in enumerate(chain_steps):
        fact, engine = _chain_facts[sid]
        steps_html.append(
            '<div class="v26-chron-step"><span class="v26-chron-step__n" aria-hidden="true">%d</span>'
            '<h3 class="v26-chron-step__t">%s</h3>'
            '<p class="v26-chron-step__d">%s</p>'
            '<div class="v26-chron-step__proof"><a class="v26-truth v26-truth--lab">lab</a> '
            '<code class="v26-fp-hex">%s</code></div></div>' % (
                i + 1, esc(title), esc(desc), esc(fact + " · " + engine)))
    chain_html = ('<section class="v26-band v26-r" id="chain"><div class="container">'
                  '<div class="section-head pqc-head"><div><h2>%s</h2>'
                  '<p class="lede">%s</p></div></div>'
                  '<div class="v26-chron">%s</div>'
                  '</div></section>') % (esc(chain_t), esc(chain_s), "".join(steps_html))
    body += chain_html
    # CHANTIER 87 — 02c · LA SALLE DES INSTRUMENTS : les cinq modules réels,
    # chacun un panneau v26 avec sa vérité (lab/live) et son entrée.
    if loc == "fr":
        hall_t = "La salle des instruments"
        hall_s = "cinq modules, chacun relié à des données enregistrées — aucun n'est une maquette"
        mods = [
            ("M1", "Explorateur CBOM", "87 actifs réels, classes d'exposition, provenance par donnée.", "/platform", "lab"),
            ("M2", "Marcheur de chemins", "173 chemins de dépendance, preuve par arête et par saut.", "/platform", "lab"),
            ("M3", "Flux d'approbation", "le cas fondateur rejoué : approbation, dérive, ré-approbation.", "/platform", "lab"),
            ("M4", "Séquenceur de migration", "37 packages, bloqueurs cités, ordre d'exécution.", "/platform", "lab"),
            ("M5", "Scan TLS en direct", "une poignée TLS réelle contre le calendrier NIST — ici, maintenant.", "/pqc-scan", "live"),
        ]
        enter = "Entrer"
        chain_k = "la chaîne :"
    else:
        hall_t = "The instrument hall"
        hall_s = "five modules, each wired to recorded data — none is a mockup"
        mods = [
            ("M1", "CBOM Explorer", "87 real assets, exposure classes, per-datum provenance.", "/platform", "lab"),
            ("M2", "Path Walker", "173 dependency paths, edge-level and hop-level proof.", "/platform", "lab"),
            ("M3", "Approval Flow", "the founder case replayed: approval, drift, re-approval.", "/platform", "lab"),
            ("M4", "Migration Sequencer", "37 packages, cited blockers, execution order.", "/platform", "lab"),
            ("M5", "Live TLS scanner", "one real TLS handshake against the NIST schedule — here, now.", "/pqc-scan", "live"),
        ]
        enter = "Enter"
        chain_k = "the chain:"
    # CHANTIER 107 (capture 0044 — directive 3) : la salle des instruments
    # troque son diagramme plat pour la SCÈNE ISOMÉTRIQUE des 5 couches
    # réelles (pyramide 3D, champ de cubes, pilules-connecteurs à icônes,
    # anneaux --acid pulsés) — repli liste index verticale sur mobile.
    chain_mini = P107.iso_scene(loc)
    hall_cards = "".join(
        '<div class="v26-panel v26-r"><span class="v26-panel__k">%s</span>'
        '<span class="v26-truth v26-truth--%s">%s</span>'
        '<h3 class="v26-panel__t">%s</h3><p>%s</p>'
        '<a class="card-more" href="%s">%s <span aria-hidden="true">↗</span></a></div>' % (
            mid, truth, truth, esc(t), esc(d), u(loc, href), esc(enter))
        for mid, t, d, href, truth in mods)
    hall_html = ('<section class="v26-band v26-r" id="instruments"><div class="container">'
                 '<div class="section-head pqc-head"><div><h2>%s</h2>'
                 '<p class="lede">%s</p></div></div>'
                 '<p class="eyebrow">%s</p><div class="v26-figure__media">%s</div>'
                 '<div class="v26-strip v26-r">%s</div>'
                 '</div></section>') % (
        esc(hall_t), esc(hall_s), esc(chain_k), chain_mini, hall_cards)
    body += hall_html
    # — sections numérotées, système du centre de connaissances (pqc-sec)
    _n = [0]
    def _num(title, inner, cls="", sub=None):
        _n[0] += 1
        sub_html = '<p class="lede">%s</p>' % esc(sub) if sub else ""
        return ('<section class="section reveal pqc-sec %s"><div class="container">'
                '<div class="section-head pqc-head"><span class="pqc-n" aria-hidden="true">%02d</span>'
                '<div><h2>%s</h2>%s</div></div>%s</div></section>') % (
            cls, _n[0], esc(title), sub_html, inner)
    def _prose(paras):
        return '<div class="prose prose--flush">%s</div>' % "".join('<p>%s</p>' % esc(p) for p in paras)
    def _pq(slug):
        return "/pqc" if slug == "hub" else "/pqc/" + slug
    # convention du site (chantier 54, _sources_section) : 4 cartes → grille
    # 2×2 complète, 2 cartes → 2 colonnes — jamais de rangée orpheline en 3
    # colonnes ; 3 cartes → la grille standard de 3.
    def _link_cards(items, more=None):
        cls = "grid cards cards-2" if len(items) in (2, 4) else "grid cards"
        tail = ('<span class="card-more" aria-hidden="true">%s</span>' % esc(more)) if more else '<span class="card-more" aria-hidden="true">↗</span>'
        cells = []
        for href, t, d in items:
            cells.append('<a class="card card-link" href="%s"><span class="card-ico">%s</span>'
                         '<h3>%s</h3><p>%s</p>%s</a>'
                         % (esc(href), icon(T.SECTION_ICON[len(cells) % len(T.SECTION_ICON)]),
                            esc(t), esc(d or ""), tail))
        return '<div class="%s">%s</div>' % (cls, "".join(cells))
    # v115 : libellé localisé de l'affordance des cartes liées (fini la
    # flèche orpheline lue « artefact »).
    _more = "Explorer ↗" if loc == "fr" else "Explore ↗"
    # 3 — 01 · pourquoi maintenant (chantier 70 : intro découpée + preuve
    # structurée). L'ancien bloc de 8 lignes d'un tenant (défaut VLM 69) devient
    # 2 paragraphes courts + le TABLEAU des trois normes — la preuve lisible,
    # pas le mur de texte. La timeline passe de 9-10 entrées à 4 jalons.
    inner = _prose(wave_paras)
    # tableau FIPS — la preuve structurée (maquette 68, bloc 01)
    if loc == "fr":
        fips_rows = [
            ("FIPS 203", "ML-KEM", "échange de clé RSA / ECDH", "final · août 2024"),
            ("FIPS 204", "ML-DSA", "signatures RSA / ECDSA", "final · août 2024"),
            ("FIPS 205", "SLH-DSA", "signatures à sécurité fondée", "final · août 2024"),
        ]
        fips_note = ("Les trois normes sont finales. La question n'est plus "
                     "« quel algorithme » — c'est « où sont les vôtres ».")
        th = ("Norme", "Algorithme", "Remplace", "Statut")
    else:
        fips_rows = [
            ("FIPS 203", "ML-KEM", "RSA / ECDH key exchange", "final · Aug 2024"),
            ("FIPS 204", "ML-DSA", "RSA / ECDSA signatures", "final · Aug 2024"),
            ("FIPS 205", "SLH-DSA", "hash-based signatures", "final · Aug 2024"),
        ]
        fips_note = ("The three standards are final. The question is no longer "
                     "which algorithm — it is where yours are.")
        th = ("Standard", "Algorithm", "Replaces", "Status")
    fips_tbl = ('<div class="fips-wrap"><table class="fips-tbl">'
                '<thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead>'
                '<tbody>%s</tbody></table><p class="fips-note">%s</p></div>') % (
        esc(th[0]), esc(th[1]), esc(th[2]), esc(th[3]),
        "".join('<tr><td class="fips-id">%s</td><td class="fips-alg">%s</td><td>%s</td>'
                '<td class="fips-st">%s</td></tr>' % tuple(esc(x) for x in r) for r in fips_rows),
        esc(fips_note))
    inner += fips_tbl
    # timeline resserrée : 4 jalons lisibles au lieu de 9-10 entrées hétérogènes
    if loc == "fr":
        tl = [
            ("2024", "Normes finales", "FIPS 203/204/205 publiées — la migration a sa base légale technique."),
            ("2026", "L'obligation datée", "EO 14412, NIST IR 8547, appel NSA/CISA/ONCD : accélérer maintenant."),
            ("2030", "Dépréciation", "Les algorithmes vulnérables au quantique sont dépréciés, toute taille de clé."),
            ("2035", "Interdiction", "La cryptographie classique est interdite — la faire tourner devient une constatation d'audit."),
        ]
    else:
        tl = [
            ("2024", "Standards final", "FIPS 203/204/205 published — the migration has its baseline."),
            ("2026", "The dated obligation", "EO 14412, NIST IR 8547, NSA/CISA/ONCD call: accelerate now."),
            ("2030", "Deprecation", "Quantum-vulnerable algorithms deprecated, regardless of key size."),
            ("2035", "Disallowance", "Classical cryptography disallowed — running it becomes a finding."),
        ]
    tl_html = '<div class="tl-home">%s</div>' % "".join(
        '<div class="tl-j"><span class="tl-year">%s</span><div><p class="tl-what">%s</p><p>%s</p></div></div>'
        % (esc(y), esc(w), esc(d)) for y, w, d in tl)
    inner += tl_html
    wave_cards = [("timeline", PQCD.PQC_PAGES["timeline"][loc]["title"],
                   PQCD.PQC_PAGES["timeline"][loc]["claim"]),
                  ("faq", PQCD.PQC_PAGES["faq"][loc]["title"],
                   PQCD.PQC_PAGES["faq"][loc]["claim"])]
    inner += _link_cards([(u(loc, _pq(s)), t, c) for s, t, c in wave_cards], _more)
    body += _num(wave_t, inner, sub=wave_s)
    # 4 — 02 · les normes (fondations du hub — cartes sourcées)
    items = [(u(loc, _pq(slug)), t, d) for slug, t, d in Q["found_cards"]]
    body += _num(std_t, _link_cards(items, _more), cls="alt", sub=Q["found_s"])
    # 5 — 03 · la pratique (roadmap, laboratoire, cloud)
    items = [(u(loc, _pq(slug)), t, d) for slug, t, d in Q["prac_cards"]]
    body += _num(Q["prac_t"], _link_cards(items, _more), sub=Q["prac_s"])
    # 6 — 04 · le contexte entreprise (secteurs)
    items = [(u(loc, _pq(slug)), t, d) for slug, t, d in Q["ent_cards"]]
    body += _num(Q["ent_t"], _link_cards(items, _more), cls="alt", sub=Q["ent_s"])
    # CHANTIER 113 — Wave A : PAUSE ÉDITORIALE 1. Le milieu de home est une
    # suite dense de grilles/cartes (le défaut VLM n°1 du before) ; cette
    # photographie pleine page interrompt la course et ouvre le récit vers
    # les figures du labo : les machines qui casseront RSA s'installent.
    # Photo réelle (IBM Research — installation Fraunhofer du System One,
    # CC BY 2.0), crop VLM-guidé 2,5:1, QC VLM PASS, crédit visible.
    if loc == "fr":
        i1_k = "La partie adverse"
        i1_st = ("Les machines qui casseront RSA et l'ECC s'installent déjà — "
                 "salle après salle, machine après machine.")
        i1_cr = "IBM Quantum System One — installation Fraunhofer · IBM Research · CC BY 2.0"
    else:
        i1_k = "The counterparty"
        i1_st = ("The machines that will break RSA and ECC are being installed now — "
                 "room by room, machine by machine.")
        i1_cr = "IBM Quantum System One — Fraunhofer installation · IBM Research · CC BY 2.0"
    body += T.interlude_band(
        loc, "interlude-quantum.jpg", 1920, 511, i1_k, i1_st, i1_cr,
        "Technicians installing an IBM Quantum System One cryostat",
        "Techniciens installant un cryostat IBM Quantum System One")
    # CHANTIER 87 — 04b · LE LABORATOIRE EN FIGURES : la dataviz des vraies
    # distributions (viz87.py). Les trois figures sont cliquables vers les
    # instruments qui portent ces données (DistBars lie la première à M1).
    exp_svg, exp_counts, exp_total = VZ.exposure_distribution(loc)
    rdy_svg, n_bl, n_pd, n_pk = VZ.readiness_bars(loc)
    dep_svg, n_hops, n_paths = VZ.dependency_mini(loc)
    if loc == "fr":
        lab_t = "Le laboratoire, en figures"
        lab_s = ("les distributions réelles du dataset de référence — pas une "
                 "illustration : chaque figure est calculée depuis l'artefact épinglé au build")
        f1_c = "Distribution d'exposition — %d actifs du dataset lab" % exp_total
        f2_c = "Disponibilité des %d packages de migration" % n_pk
        f3_c = "Un chemin enregistré (%d sauts) parmi %d" % (n_hops, n_paths)
        src_all = "source : artefacts lab sha256-épinglés · re-généré à chaque build"
        go = "explorer dans la salle des instruments ↗"
    else:
        lab_t = "The laboratory, in figures"
        lab_s = ("the real distributions of the reference dataset — not an "
                 "illustration: every figure is computed from the artifact pinned at build")
        f1_c = "Exposure distribution — %d assets of the lab dataset" % exp_total
        f2_c = "Readiness of the %d migration packages" % n_pk
        f3_c = "One recorded path (%d hops) among %d" % (n_hops, n_paths)
        src_all = "source: sha256-pinned lab artifacts · re-generated at every build"
        go = "explore in the instrument hall ↗"
    lab_html = ('<section class="v26-band v26-r" id="figures"><div class="container">'
                '<div class="section-head pqc-head"><div><h2>%s</h2>'
                '<p class="lede">%s</p></div></div>'
                '<div class="v26-grid-2">'
                '<figure class="v26-figure"><div class="v26-figure__media v26-bar-anim" '
                'data-v26-dist-link="[data-module=m1]" data-v26-dist-target="[data-module=m1]">'
                '%s</div><figcaption class="v26-figure__cap"><span>%s</span>'
                '<span>%s</span></figcaption></figure>'
                '<figure class="v26-figure"><div class="v26-figure__media">%s</div>'
                '<figcaption class="v26-figure__cap"><span>%s</span><span>%s</span></figcaption></figure>'
                '</div>'
                '<figure class="v26-figure"><div class="v26-figure__media" style="overflow-x:auto">%s%s</div>'
                '<figcaption class="v26-figure__cap"><span>%s</span><span>%s</span></figcaption></figure>'
                '<a class="card-more" href="%s">%s</a>'
                '</div></section>') % (
        esc(lab_t), esc(lab_s), exp_svg, esc(f1_c), esc(src_all),
        rdy_svg, esc(f2_c), esc(src_all),
        VZ.dep_arrow_defs(), dep_svg, esc(f3_c), esc(src_all),
        u(loc, "/platform"), esc(go))
    body += lab_html
    # 7 — 05 · où commencer : les trois entrées opérationnelles (scan, offre,
    # contact) — RANGÉES liées (chantier 76 : variation de composition sur la
    # course de grilles monotones 03→09 ; contenu inchangé, v24)
    next_rows = "".join(
        '<a class="psvc-row" href="%s"><h3>%s</h3><p>%s</p>'
        '<span class="row-arrow" aria-hidden="true">↗</span></a>'
        % (esc(u(loc, href)), esc(t), esc(d)) for href, t, d in S["next_cards"])
    body += _num(act_t, '<div class="psvc-list">%s</div>' % next_rows, sub=S["next_s"])
    # 7b — CHANTIER 70 (§2.1 commercial) : bénéfices + cas d'usage + différenciation.
    # Ce que le prospect ACHÈTE, montré par la preuve — pas des adjectifs.
    if loc == "fr":
        ben_t = "Ce que vous obtenez"
        ben_s = "Trois livrables concrets, à chaque engagement."
        bens = [
            ("Un inventaire qui trouve tout", "Protocoles, certificats, firmware, bibliothèques tierces : la cartographie complète de votre exposition, pas seulement la fraction visible des certificats."),
            ("Une migration prouvable", "Chaque étape produit sa preuve : inventaires, diffs, vecteurs de test, rapports signés que vos auditeurs peuvent revérifier."),
            ("Un calendrier tenable", "Séquencé par risque réduit par unité d'effort, aligné sur les échéances 2030/2035 — pas un plan-catalogue."),
        ]
        use_t = "Cas d'usage"
        uses = [
            ("Finance et régulé", "L'inventaire crypto exigé par votre superviseur, prêt pour la constatation d'audit — avec la référence réglementaire à l'appui."),
            ("Éditeur logiciel", "La signature de vos livrables migre vers ML-DSA sans casser vos chaînes de distribution — rollback compris."),
            ("Équipementier industriel", "Le firmware en production, là où RSA vit dans des appareils que l'on ne peut pas recompiler."),
        ]
        diff_t = "La différence, vérifiable"
        diffs = [
            ("Preuve plutôt qu'affirmation", "Couverture cartographiée, délai de réponse connu, progression suivie. Nous ne promettons jamais ce qui ne peut pas se vérifier."),
            ("Tarifs publiés", "L'évaluation PQC a des frais publics, sur cette page même — pas un devis derrière un formulaire."),
            ("Aucun passé fabriqué", "Pas de clients inventés, pas de logos de complaisance. Chaque affirmation renvoie au registre publié."),
        ]
        final_k = "Gratuit · 30 secondes · sans compte"
        final_t = "Scannez un point de terminaison. Voyez le problème."
        final_d = ("Le scan vérifie la préparation TLS post-quantique comme nos "
                   "ingénieurs le font — et le rapport est à vous.")
        final_b = "Scanner gratuitement"
    else:
        ben_t = "What you get"
        ben_s = "Three concrete deliverables, on every engagement."
        bens = [
            ("An inventory that finds everything", "Protocols, certificates, firmware, third-party libraries: the full map of your exposure — not just the visible fraction certificates show."),
            ("A migration you can prove", "Every step produces evidence: inventories, diffs, test vectors, signed reports your auditors can re-verify."),
            ("A schedule that holds", "Sequenced by risk reduced per unit of effort, aligned with the 2030/2035 deadlines — not a catalog plan."),
        ]
        use_t = "Use cases"
        uses = [
            ("Finance and regulated", "The crypto inventory your supervisor expects, audit-ready — with the regulatory reference attached."),
            ("Software vendor", "Your release signing moves to ML-DSA without breaking distribution chains — rollback included."),
            ("Industrial equipment maker", "Firmware in production, where RSA lives inside devices you cannot recompile."),
        ]
        diff_t = "The difference, verifiable"
        diffs = [
            ("Evidence over assertion", "Mapped coverage, known response time, tracked progress. We never promise what cannot be verified."),
            ("Published fees", "The PQC assessment has public fees, on this very site — not a quote behind a form."),
            ("No fabricated track record", "No invented clients, no courtesy logos. Every claim points to the published record."),
        ]
        final_k = "Free · 30 seconds · no account"
        final_t = "Scan one endpoint. See the problem."
        final_d = ("The scan checks TLS post-quantum readiness the way our engineers "
                   "do — and the report is yours to keep.")
        final_b = "Run a free scan"
    # les livrables — LISTE À ICÔNES (chantier 76 : la paire de grilles
    # identiques 06/07 se suivait ; « What you get » = des livrables = des
    # lignes — v24 « une liste = un tableau à lignes »). Contenu inchangé.
    ben_rows = "".join('<li><span>%s</span><p><b>%s.</b> %s</p></li>'
                       % (icon(T.SECTION_ICON[i % len(T.SECTION_ICON)], "ico ico-sm"),
                          esc(t), esc(d))
                       for i, (t, d) in enumerate(bens))
    body += _num(ben_t, '<ol class="use-list">%s</ol>' % ben_rows, sub=ben_s)
    body += _num(use_t, _link_cards([(u(loc, "/industries"), t, d) for t, d in uses], _more), cls="alt")
    # la différence — RANGÉES (chantier 76 : trois preuves vérifiables = un
    # tableau à lignes, pas une 4e grille de cartes consécutive)
    diff_rows = "".join(
        '<a class="psvc-row" href="%s"><h3>%s</h3><p>%s</p>'
        '<span class="row-arrow" aria-hidden="true">↗</span></a>'
        % (esc(u(loc, "/method")), esc(t), esc(d)) for t, d in diffs)
    body += _num(diff_t, '<div class="psvc-list">%s</div>' % diff_rows)
    # CHANTIER 113 — Wave A : PAUSE ÉDITORIALE 2. Dernière respiration avant
    # le CTA final : la migration finit en travail physique (câbles, baies,
    # firmware). Photo réelle (Jemimus, CC BY 2.0), recrop VLM-guidé
    # (poteau central exclu), QC VLM PASS, crédit visible.
    if loc == "fr":
        i2_k = "Le travail est physique"
        i2_st = ("La migration finit en travail physique : câbles, baies, "
                 "firmware — et un calendrier qui tient.")
        i2_cr = "Câblage en baie · Jemimus · CC BY 2.0"
    else:
        i2_k = "The work is physical"
        i2_st = ("Migration ends as physical work: cables, racks, firmware — "
                 "and a schedule that holds.")
        i2_cr = "In-rack cabling · Jemimus · CC BY 2.0"
    body += T.interlude_band(
        loc, "interlude-cabling.jpg", 1782, 668, i2_k, i2_st, i2_cr,
        "Black server rack being cabled, bundles of gray cables",
        "Baie de serveurs noire en cours de câblage, faisceaux de câbles gris")
    # 7c — CTA final : UN SEUL chemin d'argent (scan gratuit), maquette 68.
    final_cta = ('<section class="section reveal cta-final">'
                 '<div class="container cta-final-in">'
                 '<p class="eyebrow">%s</p>'
                 '<h2 class="cta-final-t">%s</h2>'
                 '<p class="cta-final-d">%s</p>'
                 '<a class="btn btn-primary btn-lg cta-final-b" href="%s"><span>%s</span></a>'
                 '</div></section>') % (
        esc(final_k), esc(final_t), esc(final_d), u(loc, "/pqc-scan"), esc(final_b))
    body += final_cta
    # 8 — 06 · le reste du programme (position secondaire assumée)
    inner = _prose([prog_p])
    inner += _link_cards([
        (u(loc, "/products"), "Products — seven domains" if loc == "en" else "Produits — sept domaines",
         "31+ capabilities, domain by domain, each page carrying its honesty labels."
         if loc == "en" else
         "31+ capacités, domaine par domaine, chaque page portant ses étiquettes d'honnêteté."),
        (u(loc, "/solutions"), "Solutions — eight paths" if loc == "en" else "Solutions — huit trajectoires",
         "Outcome-first journeys across the estate."
         if loc == "en" else "Des trajectoires orientées résultat sur l'ensemble du patrimoine."),
        (u(loc, "/services"), "Services" if loc == "en" else "Services",
         "Ten engagement models, from assessment to 24/7 response."
         if loc == "en" else "Dix modèles d'engagement, de l'évaluation à la réponse 24/7."),
    ], _more)
    body += _num(prog_t, inner, cls="alt", sub=prog_s)
    # (chantier 55, VLM QA : le rail produits reste sur le hub /products —
    # ici il faisait doublon avec la section numérotée et laissait une bande
    # vide asymétrique ; la présence compacte suffit au positionnement.)
    # 9 — notes et références : le registre derrière la transition
    news_cards = (
        '<div class="term-grid">'
        '<article class="term-card"><a href="%s"><span class="badge badge--acc">%s</span>'
        '<h3>%s</h3><p>%s</p><span class="post-meta"><span>%s</span></span>'
        '<span class="promo-link">%s <span aria-hidden="true">↗</span></span></a></article>'
        '<article class="term-card"><a href="%s"><span class="badge badge--acc">%s</span>'
        '<h3>%s</h3><p>%s</p><span class="post-meta"><span>%s</span></span>'
        '<span class="promo-link">%s <span aria-hidden="true">↗</span></span></a></article>'
        '<article class="term-card"><a href="%s"><span class="badge badge--lav">%s</span>'
        '<h3>%s</h3><p>%s</p>'
        '<span class="promo-link">%s <span aria-hidden="true">↗</span></span></a></article>'
        '</div>') % (
        u(loc, "/blog/nist-ir-8547-what-changes"), esc(b1),
        esc(t1), esc(d1), esc("03 Dec 2026" if loc == "en" else "3 déc. 2026"), esc(read),
        u(loc, "/blog/cryptographic-inventory-where-rsa-hides"), esc(b1),
        esc(t2), esc(d2), esc("03 Dec 2026" if loc == "en" else "3 déc. 2026"), esc(read),
        u(loc, "/resources/glossary"), esc(b2),
        esc(t3), esc(g_d), esc(browse))
    body += section(news_t, news_cards, sub=news_s, cls="alt")
    # 10 — join band
    body += T.join_band(loc)
    home_title = ("Cryptographie post-quantique, conçue avec rigueur" if loc == "fr"
                  else "Post-quantum cryptography, engineered")
    return page(loc, "", home_title, C.UI[loc]["meta_desc_home"], body, [], is_home=True)

def render_products_hub(loc):
    ui = C.UI[loc]
    title = C.UI[loc]["nav"]["products"]  # v23 : titre court à l'échelle référence (4rem)
    # v23 pass 20 : le h1 du hero reprend le titre LONG du référent
    # (« Mission Capabilities » — s'étend sur la moitié gauche du hero).
    h1_title = "Mission capabilities" if loc == "en" else "Capacités de mission"
    if loc == "fr":
        xp_t = "Explorer par domaine"
        xp_s = "Sept domaines, trente et une capacités — sélectionnez un domaine pour voir sa carte et ses capacités."
        az_t = "Catalogue A–Z"
        view_l = "Vue"
        n_shown = "%d capacités affichées" % len(PRODUCTS)
        empty_t = "Aucun résultat"
        empty_d = "Aucune capacité ne correspond à ces filtres."
        empty_r = "Réinitialiser les filtres"
        in_domain = "Dans ce domaine"
        see_domain = "Voir le domaine"
    else:
        xp_t = "Explore by domain"
        xp_s = "Seven domains, thirty-one capabilities — select a domain to see its map and capabilities."
        az_t = "A–Z catalog"
        view_l = "View"
        n_shown = "%d capabilities shown" % len(PRODUCTS)
        empty_t = "No results"
        empty_d = "No capability matches these filters."
        empty_r = "Reset filters"
        in_domain = "In this domain"
        see_domain = "See domain"
    prods_by_group = {}
    for p in PRODUCTS:
        prods_by_group.setdefault(p["group"], []).append(p)
    cap_l = "capabilities" if loc == "en" else "capacités"
    dom_rows = [(GROUPS[g][loc == "fr"], "%d %s" % (len(prods_by_group.get(g, [])), cap_l)) for g in GROUPS]
    # v25 (chantier 84, audit §2.2.7/§3.2.8) : plus d'ancres de domaines dans
    # le hero (duplication mega/raccourcis supprimée — le mega porte
    # l'exploration par domaine) ; la conversion du hub = le scan GRATUIT
    # (ACIDE) ; la branche spécialisée ↗ reste l'unique second lien.
    scan_l = "Free TLS scan" if loc == "en" else "Scan TLS gratuit"
    # CHANTIER 115 — l'étiquette du second lien du hub produits dit enfin
    # sa DESTINATION (audit VLM : « Enter the specialized branch » — a CISO
    # cannot tell what this opens ; meaningless jargon). /pqc est le centre
    # de connaissances PQC : l'étiquette le nomme.
    branch_l = "PQC knowledge center" if loc == "en" else "Centre de connaissances PQC"
    # Chantier 91 phase 3 : l'eyebrow remonte dans le hero — le hub produits
    # était le seul de la famille sans kicker (le VLM baseline lisait un
    # titre orphelin « no eyebrow, no kicker, no subline »).
    prod_eye = "Products" if loc == "en" else "Produits"
    body = hero(loc, prod_eye, h1_title,
                "Complete capability coverage across seven security domains." if loc == "en" else "Une couverture complète sur sept domaines de sécurité.",
                u(loc, "/pqc-scan"), scan_l,
                u(loc, "/pqc"), branch_l,
                scene="real-fiber", hero_cls="page-hero--caps",
                primary_acid=True)
    # CHANTIER 87 — la chaîne TSF en miniature : les 7 domaines se lisent
    # SUR la chaîne cryptographique (le point d'entrée du récit), et la
    # branche spécialisée est le segment qui porte le scan. Positionnement
    # visuel, pas décoratif : où chaque domaine intervient.
    import viz87 as _VZ_P
    # chantier 92 : copie raccourcie — à 390px l'eyebrow complet repliait
    # sur 2 lignes (45 car. mono + marqueur > 345px utiles), le mot replié
    # se collait au marqueur ■. Même information, une seule ligne.
    chain_k = ("the chain every domain serves:" if loc == "en"
               else "la chaîne que chaque domaine sert :")
    body += ('<section class="section v26-r"><div class="container">'
             '<p class="eyebrow">%s</p>'
             '<div class="v26-figure__media">%s</div></div></section>') % (
        esc(chain_k), _VZ_P.chain_diagram(loc, "mini"))
    # Axe 2 : note de statut honnête sur le hub aussi — le catalogue décrit le
    # programme en cours d'ingénierie, pas une offre en exploitation.
    if loc == "fr":
        hub_st = ("Ce catalogue décrit le programme Harch Security en cours d'ingénierie : chaque domaine et "
                  "capacité est spécifié, aucun n'est encore en exploitation commerciale. Les engagements actuels "
                  "se font par notre équipe sur périmètre défini, avec livrables écrits.")
    else:
        hub_st = ("This catalog describes the Harch Security program as it is being engineered: every domain and "
                  "capability is specified; none is in commercial operation yet. Current engagements run through "
                  "our team on a defined scope, with written deliverables.")
    # v25 (audit §2.2.7) : le RÉORDONNEMENT — l'index A–Z passe SOUS le hero
    # (le premier viewport montre l'index, pas le bandeau STATUS qui ne
    # domine plus l'écran) ; la bande honnêteté descend sous l'index.
    status_html = ('<section class="section status-band" aria-label="Status"><div class="container">'
             '<div class="status-in"><span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div></div></section>') % (
        esc(("Statut" if loc == "fr" else "Status")),
        esc(("En développement" if loc == "fr" else "In development")),
        esc(hub_st))
    # v23 pass 16 (SCR-003) : intro asymétrique « 01 / MISSION CAPABILITIES » —
    # index seul à gauche, eyebrow + liste des domaines (icône + sous-titre) à droite.
    # CHANTIER 91 PHASE 4b — la liste des domaines rejoint la famille « /0.1 » :
    # chaque domaine devient une rangée filet indexée, cliquable vers SA page
    # (avant : <li> statique sans lien — le VLM fondateur lisait « numbered
    # 5-step journey cards, the most clichéd pattern » ; ici l'index est
    # navigable et la rangée porte l'icône du domaine).
    if loc == "fr":
        caps_k = "Capacités de mission"
        caps_h = xp_s
        caps_noun = "capacités"
    else:
        caps_k = "Mission capabilities"
        caps_h = xp_s
        caps_noun = "capabilities"
    # CHANTIER 104 (captures 4/5/6 du fondateur) : les sept domaines
    # quittent la liste compacte caps-intro et deviennent des RANGÉES
    # BANDÉES pleine largeur — texte court à gauche, NOM GÉANT à droite
    # (clamp jusqu'à ~9rem), index /0.x mono, alternance papier/papier-2,
    # filigrane glyphe derrière. Toute la bande est cliquable vers SA page.
    grp_txt = {}
    for g in GROUPS:
        prods = prods_by_group.get(g, [])
        n = len(prods)
        if loc == "fr":
            grp_txt[g] = ("%d capacités — spécifiées, en ingénierie." % n)
        else:
            grp_txt[g] = ("%d capabilities — specified, in engineering." % n)
    bands = "".join(
        '<a class="pband" href="%s">'
        '<span class="pband-mark" aria-hidden="true">%s</span>'
        '<div class="pband-a container">'
        '<div class="pband-txt"><p class="eyebrow">/0.%d — %s</p><p>%s</p></div>'
        '<span class="pband-name">%s<span class="pband-n" aria-hidden="true">/0.%d</span></span>'
        '</div></a>'
        % (u(loc, "/products/" + g),
           esc(GROUPS[g][loc == "fr"][0].upper() if loc == "en" else GROUPS[g][0][0].upper()),
           list(GROUPS).index(g) + 1, esc(GROUPS[g][loc == "fr"]),
           esc(grp_txt[g]), esc(GROUPS[g][loc == "fr"]),
           list(GROUPS).index(g) + 1)
        for g in GROUPS)
    caps_bands = ('<section class="section section--flush caps-bands" aria-label="%s">'
                  '<div class="container caps-bands-head">'
                  '<p class="eyebrow">%s</p><h2 class="caps-h2">%s</h2></div>%s</section>') % (
        esc(caps_k), esc(caps_k), esc(caps_h), bands)
    body += caps_bands
    # v25 : la bande honnêteté suit l'index (elle ne domine plus le viewport 1)
    body += status_html
    # Chantier 71 : la page produit pilote (scanner PQC, outil réel) est
    # présentée en tête du hub — c'est la seule capacité EN LIGNE aujourd'hui,
    # elle doit être découvrable ici.
    if loc == "fr":
        feat_k = "En ligne maintenant"
        feat_t = "Scanner post-quantique"
        feat_d = ("La seule capacité déjà en exploitation : le scanner TLS "
                  "gratuit de ce site, une poignée de main par hôte, verdict "
                  "NIST IR 8547. Les trente et une capacités ci-dessous "
                  "restent en ingénierie, avec leurs étiquettes d'honnêteté.")
        feat_b = "Voir la page produit"
    else:
        feat_k = "Live now"
        feat_t = "Post-Quantum Scanner"
        feat_d = ("The one capability already in operation: this site's free "
                  "TLS scanner, one handshake per host, NIST IR 8547 verdict. "
                  "The thirty-one capabilities below remain in engineering, "
                  "each carrying its honesty labels.")
        feat_b = "See the product page"
    body += ('<section class="section"><div class="container">'
             '<div class="offer-strip"><div><p class="offer-k">%s</p>'
             '<h3 class="offer-t">%s</h3><p class="offer-d">%s</p></div>'
             '<a class="btn btn-primary" href="%s"><span>%s</span></a></div>'
             '</div></section>') % (
        esc(feat_k), esc(feat_t), esc(feat_d),
        u(loc, "/products/post-quantum-scanner"), esc(feat_b))

    # ---- Capability Explorer (rail + domain panels)
    rail = []
    panels = []
    for gi, gslug in enumerate(GROUPS):
        gname = GROUPS[gslug][0 if loc == "en" else 1]
        prods = prods_by_group.get(gslug, [])
        active = " is-on" if gi == 0 else ""
        rail.append('<button type="button" class="xp-rail-btn%s" data-xp="%s"'
                    ' id="xp-tab-%s" aria-controls="xp-panel-%s" aria-expanded="%s">'
                    '%s<span class="xp-rail-txt"><strong>%s</strong><em>%d %s</em></span>' % (
                    active, gslug, gslug, gslug, "true" if gi == 0 else "false",
                    icon(GROUP_ICON[gslug], "ico ico-sm xp-rail-ico"), esc(gname), len(prods),
                    esc(("capacités" if loc == "fr" else "capabilities"))))
        cells = "".join(
            '<article class="card xp-card"><a href="%s"><span class="card-ico">%s</span>'
            '<h3>%s</h3><p>%s</p></a></article>' % (
                u(loc, "/products/" + p["slug"]), icon(T.SECTION_ICON[pi % len(T.SECTION_ICON)]),
                esc(p[loc]["title"]), esc(p[loc]["claim"])) for pi, p in enumerate(prods))
        panels.append(
            '<div class="xp-panel%s" id="xp-panel-%s" role="region" aria-labelledby="xp-tab-%s"%s>'
            '<div class="xp-panel-head"><div><p class="xp-panel-k">%s</p><h3>%s</h3></div>'
            '<a class="text-link" href="%s">%s <span aria-hidden="true">→</span></a></div>'
            '<p class="xp-panel-d">%s</p>'
            '<div class="grid cards xp-grid">%s</div></div>' % (
                " is-on" if gi == 0 else "", gslug, gslug, "" if gi == 0 else ' hidden',
                esc(in_domain), esc(gname),
                u(loc, "/products/" + gslug), esc(see_domain),
                esc(GROUP_INTRO[gslug][loc == "fr"]), cells))
    explorer = ('<div class="xp" data-xp-root>'
                '<div class="xp-rail" role="tablist" aria-label="%s">%s</div>'
                '<div class="xp-panels">%s</div></div>') % (
        esc(xp_t), "".join(rail), "".join(panels))
    # ---- A–Z catalog (kept, toggleable)
    chips = ['<button class="chip is-on" data-filter="all">%s</button>' % esc(ui["filter_all"])]
    for g in GROUPS:
        chips.append('<button class="chip" data-filter="%s">%s</button>' % (g, esc(GROUPS[g][0 if loc == "en" else 1])))
    cards_html = []
    import unicodedata as _ud
    def _sortkey(t):
        return _ud.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    _sorted_products = sorted(PRODUCTS, key=lambda x: _sortkey(x[loc]["title"]))
    for pi, p in enumerate(_sorted_products, 1):
        # CHANTIER 91 PHASE 4d — le catalogue A–Z rejoint la famille « /0.1 » :
        # rangées indexées filet-1px (v24 direction-68 : « grilles de cartes
        # uniformes interdites »), index mono épinglé, compteur de domaines à
        # droite — les chips et la recherche gardent leur rôle de filtres.
        cards_html.append(
            '<article class="az-row" data-group="%s"><a href="%s">' % (p["group"], u(loc, "/products/" + p["slug"])) +
            '<span class="az-idx" aria-hidden="true">/%d.%02d</span>' % (0, pi) +
            '<span class="az-main"><h3>%s</h3><p>%s</p></span>' % (esc(p[loc]["title"]), esc(p[loc]["claim"])) +
            '<span class="az-meta"><span class="az-dom">%s</span><span class="az-arrow" aria-hidden="true">↗</span></span>'
            '</a></article>' % esc(GROUPS[p["group"]][0 if loc == "en" else 1])
        )
    az_inner = ('<div class="az-bar"><div class="chips">%s</div>'
             '<input class="az-search" type="search" placeholder="%s" data-az-search aria-label="%s"></div>'
             '<div class="az-list" id="azGrid">%s</div>'
             '<p class="az-count" data-az-count aria-live="polite">%s</p>'
             '<div class="az-empty" data-az-empty hidden><h3>%s</h3><p>%s</p>'
             '<button type="button" class="btn btn-outline" data-az-reset>%s</button></div>') % (
        "".join(chips), esc(ui["search_placeholder"]), esc(ui["search_placeholder"]), "".join(cards_html),
        esc(n_shown), esc(empty_t), esc(empty_d), esc(empty_r))
    # ---- combined section with view toggle
    inner = ('<div class="xp-toggle" role="tablist" aria-label="%s">'
             '<button type="button" class="xp-tg is-on" data-xp-view="xp" role="tab" aria-selected="true">%s</button>'
             '<button type="button" class="xp-tg" data-xp-view="az" role="tab" aria-selected="false">%s</button>'
             '</div>'
             '<div class="xp-view" data-view="xp">%s</div>'
             '<div class="xp-view" data-view="az" hidden>%s</div>') % (
        esc(view_l), esc(xp_t), esc(az_t), explorer, az_inner)
    body += section("", inner, cls="tight")  # v23 pass 16 : l'intro caps-intro porte le titre
    body += T.estate_map(loc)
    # v23 pass 9 (SCR-003) : la référence n'a pas de fil d'Ariane sur le hub —
    # le mega-menu ouvert marque la section active.
    return page(loc, "/products", title + BRAND_TAIL[loc],
                "All Harch Security products: network security, SASE and Zero Trust, endpoint and XDR, security operations, cloud security, identity security, AI security." if loc == "en" else "Tous les produits Harch Security : sécurité réseau, SASE et Zero Trust, terminaux et XDR, opérations de sécurité, sécurité du cloud, identités, IA.",
                body, [])

def _group_compare(loc, gslug, prods):
    """Side-by-side comparison of a domain's first three products — claims and
    capability titles restated verbatim from the data modules (no invention)."""
    if len(prods) < 3:
        return ""
    prods = prods[:3]
    if loc == "fr":
        t = "Comparatif express"
        s = "Trois briques du domaine, côte à côte — chacune avec son rôle et ses capacités propres."
        caps_l = "Capacités couvertes"
        see = "Voir la fiche"
    else:
        t = "At a glance"
        s = "Three building blocks of the domain, side by side — each with its own role and capabilities."
        caps_l = "Capabilities covered"
        see = "See the page"
    cols = []
    for p in prods:
        d = p[loc]
        caps = "".join('<li>%s</li>' % esc(c[0]) for c in d["caps"][:5])
        cols.append(
            '<article class="cmp-col">'
            '<a class="cmp-t" href="%s">%s</a>'
            '<p class="cmp-c">%s</p>'
            '<p class="cmp-h">%s</p>'
            '<ul class="cmp-list">%s</ul>'
            '<a class="cmp-link" href="%s">%s <span aria-hidden="true">→</span></a>'
            '</article>' % (
                u(loc, "/products/" + p["slug"]), esc(d["title"]),
                esc(d["claim"]), esc(caps_l), caps,
                u(loc, "/products/" + p["slug"]), esc(see)))
    return ('<section class="section reveal cmp-sec" id="comparatif"><div class="container">'
            '<div class="section-head"><h2>%s</h2><p class="lede">%s</p></div>'
            '<div class="cmp-grid">%s</div></div></section>') % (
        esc(t), esc(s), "".join(cols))

# Scènes d'ambiance par domaine (protocole v22) : plus d'accent unique ni
# d'acide — chaque hub vit dans sa propre ambiance (sahara / terre / ciel…).
_DOMAIN_SCENE = {
 "network-security": "earth", "sase-zero-trust": "sky", "endpoint-xdr": "terra",
 "security-operations": "night", "cloud-security": "dusk",
 "identity-security": "sahara", "ai-security": "void",
}
_DOMAIN_ACCENT = {
 "network-security": "#c1ae99", "sase-zero-trust": "#97b4ce", "endpoint-xdr": "#9a7c65",
 "security-operations": "#7a8185", "cloud-security": "#baa494",
 "identity-security": "#d8b878", "ai-security": "#e9e4db",
}

def _signature_for_group(loc, gslug):
    """Reference signature: 3-col badge+paragraph | slab diagram | spec panel."""
    prods = [p for p in PRODUCTS if p["group"] == gslug][:3]
    gname = GROUPS[gslug][loc == "fr"]
    accent = _DOMAIN_ACCENT.get(gslug, "#baae9b")
    # Ne pas répéter le lede du hero (GROUP_INTRO) ici : la même phrase
    # apparaissait verbatim en haut de page et dans cette section.
    if loc == "fr":
        para = "La signature du domaine : trois capacités d'ancrage, l'inventaire complet plus bas."
        panel = "Au cœur du domaine"
        items = [(p[loc]["title"], p[loc]["claim"]) for p in prods]
    else:
        para = "The domain's reference signature: three anchor capabilities, the full inventory below."
        panel = "Inside the domain"
        items = [(p[loc]["title"], p[loc]["claim"]) for p in prods]
    return T.signature_section(loc, accent, gname, para, panel, items)

def render_group_hub(loc, gslug):
    gname = GROUPS[gslug][0 if loc == "en" else 1]
    intro = GROUP_INTRO[gslug][loc == "fr"]
    ui = C.UI[loc]
    prods = [p for p in PRODUCTS if p["group"] == gslug]
    body = hero(loc, "Products" if loc == "en" else "Produits", gname, intro,
                u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/products"), ui["buttons"]["see_all_products"], film="3129671")
    # Axe 2 (audit 2026-12-04) : bandeau de statut honnête — les 7 pages de
    # domaine décrivent des capacités (« couverture complète sur N capacités »)
    # et sont les seules pages produits sans étiquette de statut, alors que le
    # hub et les 31 pages capacité en portent une. Même mention que le hub.
    if loc == "fr":
        grp_st = ("Ce domaine fait partie du programme Harch Security en cours d'ingénierie : chaque "
                  "capacité est spécifiée, aucune n'est encore en exploitation commerciale. Les engagements "
                  "actuels se font par notre équipe sur périmètre défini, avec livrables écrits.")
    else:
        grp_st = ("This domain is part of the Harch Security program as it is being engineered: every "
                  "capability is specified; none is in commercial operation yet. Current engagements run "
                  "through our team on a defined scope, with written deliverables.")
    body += ('<section class="section status-band" aria-label="Status"><div class="container">'
             '<div class="status-in"><span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div></div></section>') % (
        esc(("Statut" if loc == "fr" else "Status")),
        esc(("En développement" if loc == "fr" else "In development")),
        esc(grp_st))
    # CHANTIER 88 (WALL 3) — la bande d'identité du domaine : la position sur
    # la chaîne cryptographique + les compteurs réels du catalogue. Le domaine
    # se lit comme la datasheet de ses capacités.
    import viz87 as VZG
    if loc == "fr":
        gid_k = "Position sur la chaîne cryptographique"
    else:
        gid_k = "Position on the cryptographic chain"
    gid = ('<div class="f88-sheet-id v26-r">'
           '<div><p class="f88-sheet-meta-k">%s</p>'
           '<div class="v26-figure__media">%s</div></div>'
           '<div class="f88-sheet-meta">'
           '<span class="v26-truth v26-truth--implemented">%s</span>'
           '<span class="v26-truth">%s</span>'
           '</div></div>') % (
        esc(gid_k), VZG.chain_diagram(loc, "mini"),
        esc("En développement" if loc == "fr" else "In development"),
        esc("%d capacités" % len(prods) if loc == "fr" else "%d capabilities" % len(prods)))
    body += ('<section class="section" style="padding-top:0"><div class="container">%s</div></section>' % gid)
    body += _signature_for_group(loc, gslug)
    lc = [(u(loc, "/products/" + p["slug"]), p[loc]["title"], p[loc]["claim"]) for p in prods]
    body += section(ui["sections"]["in_this_group"], link_cards(lc))
    body += _group_compare(loc, gslug, prods)
    sols = solutions_using(loc, gslug)
    if not sols:
        sols = [(s[loc]["title"], "/solutions/" + s["slug"]) for s in SOLUTIONS[:4]]
    sol_items = [(u(loc, h), t, "") for t, h in sols]
    body += section(ui["sections"]["related_solutions"], link_cards(sol_items), cls="alt")
    return page(loc, "/products/" + gslug, gname + BRAND_TAIL[loc], intro + (" Complete coverage across %d capabilities." % len(prods) if loc == "en" else " Couverture complète sur %d capacités." % len(prods)),
                body, [("Products" if loc == "en" else "Produits", "/products"), (gname, "/products/" + gslug)])

def render_product(loc, p):
    gname = GROUPS[p["group"]][0 if loc == "en" else 1]
    gslug = p["group"]
    d = p[loc]; ui = C.UI[loc]
    _n = len([q for q in PRODUCTS if q["group"] == p["group"]])
    # CHANTIER 88 — la conversion de la datasheet est qualifiée par la
    # capacité elle-même (topic démo/audit selon la criticité du domaine).
    _topic = "audit" if gslug in ("identity-security", "cloud-security") else "demo"
    body = hero(loc, gname, d["title"], d["claim"], u(loc, "/contact") + "?topic=" + _topic, ui["buttons"]["demo"], u(loc, "/pqc-scan"), ("Free TLS scan" if loc == "en" else "Scan TLS gratuit"), film="3129671",
                art=T.domain_art(loc, p["group"], _n))
    # Axe 2 (crédibilité) : bandeau de statut honnête — statut réel du programme,
    # pas de promesse de service en exploitation. Même mention sur les 31 pages.
    if loc == "fr":
        st_k = "Statut"
        st_t = "En développement"
        st_d = ("Cette capacité fait partie du programme Harch Security, en phase d'ingénierie : "
                "l'architecture et les livrables sont définis, l'offre n'est pas encore en exploitation commerciale. "
                "Les premiers engagements se font sur périmètre défini, par notre équipe, avec un pilot évaluable.")
        cap_k = ui["sections"]["caps"]
        cap_sub = "Chaque capacité exposée en datasheet — sélectionnez pour déplier."
        cmp_k = "Comparateur du domaine"
        cmp_sub = ("Les capacités du domaine %s, triables et paginées — colonne par colonne." % gname)
        dep_k = "Carte de dépendances"
        dep_sub = "Les solutions qui mobilisent cette capacité, et ses sœurs du domaine — nœuds cliquables."
        id_k = "Position sur la chaîne cryptographique"
    else:
        st_k = "Status"
        st_t = "In development"
        st_d = ("This capability is part of the Harch Security program, currently in engineering: "
                "architecture and deliverables are defined; the offering is not yet in commercial operation. "
                "First engagements run on a defined scope, delivered by our team, with an evaluable pilot.")
        cap_k = ui["sections"]["caps"]
        cap_sub = "Each capability exposed as a datasheet — select to unfold."
        cmp_k = "Domain comparator"
        cmp_sub = ("The capabilities of the %s domain, sortable and paginated — column by column." % gname)
        dep_k = "Dependency map"
        dep_sub = "The solutions that mobilize this capability, and its domain siblings — clickable nodes."
        id_k = "Position on the cryptographic chain"
    body += ('<section class="section status-band" aria-label="%s">'
             '<div class="container"><div class="status-in">'
             '<span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div>'
             '</div></div></section>') % (esc(st_k), esc(st_k), esc(st_t), esc(st_d))
    # CHANTIER 88 (WALL 3) — la bande d'identité : où cette capacité vit
    # (domaine, rang dans le domaine, chaîne TSF en miniature).
    import viz87 as VZ
    sheet_id = ('<div class="f88-sheet-id v26-r">'
                '<div><p class="f88-sheet-meta-k">%s</p>'
                '<div class="v26-figure__media">%s</div></div>'
                '<div class="f88-sheet-meta">'
                '<span class="v26-truth v26-truth--implemented">%s</span>'
                '<span class="v26-truth">%s · %d</span>'
                '<span class="v26-truth">%s</span>'
                '</div></div>') % (
        esc(id_k), VZ.chain_diagram(loc, "mini"),
        esc(st_t), esc(gname), _n,
        esc(("%d capabilities" if loc == "en" else "%d capacités") % len(d["caps"])))
    body += ('<section class="section" style="padding-top:0"><div class="container">%s</div></section>' % sheet_id)
    body += section(None if False else "", '<div class="prose"><p>%s</p></div>' % esc(d["intro"]), cls="prose-sec")
    # CHANTIER 88 — les capacités deviennent un datasheet dépliable.
    caps_items = "".join(
        '<details class="f88-acc">'
        '<summary>%s</summary>'
        '<div class="f88-acc-body"><p>%s</p></div></details>'
        % (esc(t), esc(x)) for t, x in d["caps"])
    body += section(cap_k, caps_items, sub=cap_sub)
    body += section(ui["sections"]["uses"], list_block(d["uses"]), cls="alt")
    # CHANTIER 88 — le comparateur du domaine : TableExplorer v26 (tri +
    # pagination) sur les capacités sœurs — données réelles du catalogue.
    sib_all = [q for q in PRODUCTS if q["group"] == p["group"]]
    if len(sib_all) > 1:
        if loc == "fr":
            th = ("Capacité", "Domaine", "Résumé", "Capacités", "Mises en œuvre")
            cur_l = "cette page"
        else:
            th = ("Capability", "Domain", "Summary", "Capabilities", "Use cases")
            cur_l = "this page"
        trs = ""
        for q in sib_all:
            qd = q[loc]
            is_cur = q["slug"] == p["slug"]
            nm = ('<a href="%s">%s</a>' % (u(loc, "/products/" + q["slug"]), esc(qd["title"]))) if not is_cur else (
                '<b>%s</b> <i class="v26-fp-hex">%s</i>' % (esc(qd["title"]), esc(cur_l)))
            trs += ('<tr><td>%s</td><td>%s</td><td>%s</td>'
                    '<td data-v="%d">%d</td><td data-v="%d">%d</td></tr>') % (
                nm, esc(gname), esc(cut(qd["claim"], 90)),
                len(qd["caps"]), len(qd["caps"]), len(qd["uses"]), len(qd["uses"]))
        tbl = ('<div class="v26-table-wrap" data-v26-table data-v26-page="8">'
               '<table class="v26-table v26-table--stack">'
               '<thead><tr><th>%s</th><th>%s</th><th>%s</th>'
               '<th data-v26-sort>%s<span class="v26-sort" aria-hidden="true"></span></th>'
               '<th data-v26-sort>%s<span class="v26-sort" aria-hidden="true"></span></th></tr></thead>'
               '<tbody>%s</tbody></table>'
               '<div class="v26-pager" role="navigation" aria-label="%s"></div></div>') % (
            esc(th[0]), esc(th[1]), esc(th[2]), esc(th[3]), esc(th[4]), trs,
            esc("domain comparator pages" if loc == "en" else "pages du comparateur"))
        body += section(cmp_k, tbl, sub=cmp_sub)
    sols = solutions_using(loc, p["slug"])
    sib = [q for q in PRODUCTS if q["group"] == p["group"] and q["slug"] != p["slug"]][:4]
    if sols or sib:
        # f91 fix : solutions_using() rend des chemins sans préfixe de
        # locale — le lien SVG doit passer par u() comme la colonne droite
        # (défaut trouvé par le vérificateur d'intégrité des liens).
        left = [(t, u(loc, h)) for t, h in sols][:4]
        right = [(q[loc]["title"], u(loc, "/products/" + q["slug"])) for q in sib]
        dep = V88.dep_map(loc, d["title"], left, right)
        body += section(dep_k, '<figure class="v26-figure">%s</figure>' % dep,
                        cls="alt", sub=dep_sub)
    if sib:
        rel = [(u(loc, "/products/" + q["slug"]), q[loc]["title"], q[loc]["claim"]) for q in sib[:3]]
        body += section(ui["sections"]["related_products"], link_cards(rel))
    body += section(ui["sections"]["faq"], faq(d["faq"]), cls="alt")
    # Chantier 24 (Axe 5) : FAQPage JSON-LD sur les pages produit à FAQ
    _ld = [{"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}]
    if p["slug"] in GBY:
        g = GBY[p["slug"]]
        body += section(C.UI[loc]["footer"]["glossary"],
                        '<p class="lede-center"><a class="text-link tip" href="%s" data-tip="%s">%s →</a></p>' % (
                            u(loc, "/resources/glossary/" + g["slug"]), esc(g[loc]["definition"]),
                            (C.UI[loc]["sections"]["what_is"].format(t=g[loc]["term"]))))
    return page(loc, "/products/" + p["slug"], d["title"] + BRAND_TAIL[loc], cut(d["claim"] + " " + d["intro"]),
                body, [("Products" if loc == "en" else "Produits", "/products"), (gname, "/products/" + p["group"]), (d["title"], None)],
                ld=_ld_jsonld(_ld))

SOLUTION_FAMILIES = [
    ("access", ("Accès et mobilité", "Access & mobility"),
     ["zero-trust-transformation", "sase-adoption", "hybrid-workforce-security"]),
    ("defend", ("Défendre et répondre", "Defend & respond"),
     ["ransomware-defense", "soc-modernization"]),
    ("build", ("Cloud et innovation", "Cloud & innovation"),
     ["cloud-migration-security", "secure-ai-adoption", "ot-industrial-security"]),
]

def render_solutions_hub(loc):
    ui = C.UI[loc]
    prods_by_group = {}
    for p in PRODUCTS:
        prods_by_group.setdefault(p["group"], []).append(p)
    if loc == "fr":
        exp_t = "Trouvez la solution qui correspond à votre besoin"
        exp_s = "Trois familles de résultats — filtrez pour voir les programmes qui y mènent."
        fam_all = "Tous les programmes"
        by_need = "Par besoin"
        sol_in = "Programmes"
        related_prods = "Capacités mobilisées"
    else:
        exp_t = "Find the solution that matches your need"
        exp_s = "Three outcome families — filter to see the programs that lead there."
        fam_all = "All programs"
        by_need = "By need"
        sol_in = "Programs"
        related_prods = "Capabilities involved"
    fam_rows = [(labels[loc == "en"], "%d programs" % len(slugs) if loc == "en" else "%d programmes" % len(slugs)) for fkey, labels, slugs in SOLUTION_FAMILIES]
    sol_h1 = ("Outcomes that hold, across the whole estate." if loc == "en"
          else "Des résultats qui tiennent, sur tout le patrimoine.")
    # v23 pass 9 (SCR-007) : pas de sous-titre — la référence passe du titre
    # au bouton ; le claim vit dans les sections suivantes.
    # Chantier 91 phase 3 : le hub solutions rejoint la famille f91 — le
    # hero porte eyebrow → H1 → claim → paire CTA comme ses pairs (le VLM
    # lisait « a stub compared to platform/products/pqc »).
    sol_claim = ("Eight outcome programs, assembled from real capabilities — "
                 "each labeled with what is delivered today.") if loc == "en" else (
        "Huit programmes de résultat, assemblés de capacités réelles — "
        "chacun étiqueté avec ce qui est livré aujourd'hui.")
    # v25 (chantier 84) : conversion du hub = « Request a conversation »
    # (ACIDE) — les 8 scénarios se parcourent, la conversation engage.
    conv_l = "Request a conversation" if loc == "en" else "Demander une conversation"
    body = hero(loc, "Solutions", sol_h1,
                sol_claim,
                u(loc, "/contact"), conv_l,
                u(loc, "/get-started"), ("Learn more" if loc == "en" else "En savoir plus"),
                scene="sky", primary_acid=True)
    # Chantier 45 (axe 2) : bandeau de statut honnête sur le hub solutions —
    # même règle que les hubs produits/services (constat de l'audit 2026-12-04 :
    # solutions et secteurs étaient les seules familles sans étiquette).
    if loc == "fr":
        hub_sol_st = ("Les programmes de solution combinent des capacités du programme d'ingénierie Harch Security. "
                      "Les engagements sont livrés aujourd'hui par notre équipe sur un périmètre défini par écrit ; "
                      "les capacités produit intégrées sont spécifiées, pas encore en exploitation commerciale.")
    else:
        hub_sol_st = ("Solution programs combine capabilities from the Harch Security engineering program. "
                      "Engagements are delivered today by our team on a scope defined in writing; the packaged "
                      "capabilities inside are specified, not yet in commercial operation.")
    body += ('<section class="section status-band" aria-label="Status"><div class="container">'
             '<div class="status-in"><span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div></div></section>') % (
        esc("Statut" if loc == "fr" else "Status"),
        esc("Engagements à périmètre — forme programme" if loc == "fr" else "Scoped engagements — program shape"),
        esc(hub_sol_st))
    # v23 (SCR-007) : diagramme isométrique deux couches sous le hero
    body += T.iso_layers(loc)
    body += T.layer_diagram(loc)
    # ---- Solutions Explorer: outcome families + filtered card grid
    fam_of = {}
    for fkey, (fr, en), slugs in SOLUTION_FAMILIES:
        for s in slugs:
            fam_of[s] = fkey
    pills = ['<button type="button" class="chip is-on" data-sol-filter="all">%s <span class="chip-n">%d</span></button>' % (esc(fam_all), len(SOLUTIONS))]
    for fkey, labels, slugs in SOLUTION_FAMILIES:
        pills.append('<button type="button" class="chip" data-sol-filter="%s">%s <span class="chip-n">%d</span></button>' % (
            fkey, esc(labels[loc == "en"]), len(slugs)))
    cards = []
    for s in SOLUTIONS:
        fam = fam_of.get(s["slug"], "")
        cards.append(
            '<article class="card sol-card" data-family="%s">'
            '<a href="%s"><span class="sol-fam sol-fam--%s">%s</span><h3>%s</h3><p>%s</p>'
            '<span class="card-more" aria-hidden="true">%s</span></a></article>' % (
                fam, esc("Explorer →" if loc == "fr" else "Explore →"), u(loc, "/solutions/" + s["slug"]), esc(fam),
                esc(dict((k, l[loc == "en"]) for k, l, _ in SOLUTION_FAMILIES).get(fam, "")),
                esc(s[loc]["title"]), esc(s[loc]["claim"])))
    sol_inner = ('<div class="chips sol-pills" role="group" aria-label="%s">%s</div>'
                 '<div class="grid cards sol-grid" data-sol-grid>%s</div>') % (
        esc(by_need), "".join(pills), "".join(cards))
    # CHANTIER 88 (WALL 3) — le sélecteur de besoin : deux questions, une
    # recommandation DÉTERMINISTE de solutions (matrice de poids publiée
    # dans le HTML — pattern v26, recomptable par le visiteur). Les poids
    # dérivent des familles de résultats réelles (SOLUTION_FAMILIES).
    import json as _json
    if loc == "fr":
        wz_t = "Deux questions, deux solutions recommandées"
        wz_s = "la recommandation est une matrice publiée — recomptez-la vous-même"
        wz_q1 = "Qu'est-ce qui presse en premier ?"
        wz_q2 = "Votre terrain principal ?"
        wz_o1 = [("Accès et travail à distance", "zero-trust-transformation:2,hybrid-workforce-security:2,sase-adoption:1"),
                 ("Incidents et rançongiciel", "ransomware-defense:3,soc-modernization:2"),
                 ("Nouvelles charges (cloud, IA, OT)", "cloud-migration-security:2,secure-ai-adoption:2,ot-industrial-security:2"),
                 ("Rien ne presse, je structure", "zero-trust-transformation:1,soc-modernization:1")]
        wz_o2 = [("Bureaux et collaborateurs", "hybrid-workforce-security:2,sase-adoption:2,zero-trust-transformation:1"),
                ("Parc cloud et données", "cloud-migration-security:3,secure-ai-adoption:1"),
                ("Production et industriel", "ot-industrial-security:3"),
                ("Opérations de sécurité", "soc-modernization:3,ransomware-defense:1")]
        wz_h = "Vos solutions recommandées, recomptées :"
        wz_n = "chaque réponse ajoute ses poids affichés dans le HTML de la page — l'encadré affiche exactement ce recompte dès que vous répondez."
    else:
        wz_t = "Two questions, two recommended solutions"
        wz_s = "the recommendation is a published matrix — recount it yourself"
        wz_q1 = "What presses first?"
        wz_q2 = "Your primary ground?"
        wz_o1 = [("Access and remote work", "zero-trust-transformation:2,hybrid-workforce-security:2,sase-adoption:1"),
                 ("Incidents and ransomware", "ransomware-defense:3,soc-modernization:2"),
                 ("New workloads (cloud, AI, OT)", "cloud-migration-security:2,secure-ai-adoption:2,ot-industrial-security:2"),
                 ("Nothing urgent — structuring", "zero-trust-transformation:1,soc-modernization:1")]
        wz_o2 = [("Offices and workforce", "hybrid-workforce-security:2,sase-adoption:2,zero-trust-transformation:1"),
                ("Cloud estate and data", "cloud-migration-security:3,secure-ai-adoption:1"),
                ("Production and industrial", "ot-industrial-security:3"),
                ("Security operations", "soc-modernization:3,ransomware-defense:1")]
        wz_h = "Your recommended solutions, recounted:"
        wz_n = "every answer adds the weights displayed in the page's HTML — the result box shows exactly that recount once you answer."
    _sol_links = {s["slug"]: u(loc, "/solutions/" + s["slug"]) for s in SOLUTIONS}
    def _wz_step(q, opts):
        return ('<div class="v26-wizard__step"><p class="v26-wizard__q">%s</p>'
                '<div class="v26-wizard__opts">%s</div></div>') % (
            esc(q),
            "".join('<button type="button" class="v26-opt" data-w="%s" '
                    'aria-pressed="false"><span class="v26-opt__box" aria-hidden="true">'
                    '</span><span>%s</span></button>' % (esc(w), esc(a))
                    for a, w in opts))
    _wz_steps = _wz_step(wz_q1, wz_o1) + _wz_step(wz_q2, wz_o2)
    # 108 — les dots portaient ni texte ni nom accessible (boutons vides)
    _wz_step_w = "Step %d of %d" if loc == "en" else "Étape %d sur %d"
    _wz_dots = "".join('<button type="button" class="v26-wizard__dot" aria-label="%s"></button>'
                       % (_wz_step_w % (i + 1, 2)) for i in (0, 1))
    # v115 : état vide explicite de la boîte résultat (allégation VLM
    # « grande zone blanche sans contenu ») — remplacé au premier clic.
    if loc == "fr":
        wz_empty = ("Répondez aux deux questions — le recompte de vos poids "
                    "s'affichera ici, vérifiable dans le HTML de la page.")
    else:
        wz_empty = ("Answer the two questions — the recount of your weights "
                     "appears here, verifiable in the page's HTML.")
    body += ('<section class="section v26-r"><div class="container">'
             '<div class="section-head"><h2>%s</h2><p class="lede">%s</p></div>'
             '<div class="v26-wizard" data-v26-wizard data-v26-links="%s">'
             '<div class="v26-wizard__rail">%s</div>%s'
             '<p class="v26-wizard__res" data-v26-res data-v26-h="%s">%s</p>'
             '<p class="mod-note">%s</p>'
             '</div></div></section>') % (
        esc(wz_t), esc(wz_s), esc(_json.dumps(_sol_links)), _wz_dots, _wz_steps,
        esc(wz_h), esc(wz_empty), esc(wz_n))
    body += section(exp_t, sol_inner, cls="tight", sub=exp_s)
    ind = [(u(loc, "/industries/" + i["slug"]), i[loc]["title"], i[loc]["claim"]) for i in INDUSTRIES]
    # v116 : 10 cartes en 3 colonnes laissaient la 10e orpheline (allégation
    # VLM « SMB isolée sur la rangée ») — 2 colonnes, 5 rangées complètes.
    body += section(C.UI[loc]["nav"]["industries"], link_cards(ind, "Explore →" if loc == "en" else "Explorer →", "grid cards cards-2"), cls="alt")
    return page(loc, "/solutions", C.UI[loc]["nav"]["solutions"] + BRAND_TAIL[loc],
                "Outcome-driven security programs: Zero Trust, SASE, SOC modernization, cloud migration, ransomware defense, hybrid workforce, OT, AI." if loc == "en" else "Programmes de sécurité orientés résultats : Zero Trust, SASE, modernisation SOC, migration cloud, ransomware, main-d'œuvre hybride, OT, IA.",
                body, [])  # v23 pass 10 : pas de fil d'Ariane sur le hub (SCR-007)

def spec_panel_list(items, title):
    """Bordered spec-panel list of related links (reference panel anatomy).
    items: list of (href, title, desc)."""
    cells = "".join(
        '<a class="sig-item" href="%s">'
        '<span class="sig-item-ico" aria-hidden="true">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M9 7h8v8"/></svg></span>'
        '<h4>%s</h4><p>%s</p></a>' % (esc(h), esc(t), esc(d or ""))
        for h, t, d in items)
    return ('<aside class="sig-panel spec-list">'
            '<h3 class="sig-panel-h">%s</h3>%s</aside>') % (esc(title), cells)

def render_solution(loc, s):
    d = s[loc]; ui = C.UI[loc]
    panel_h = ("Capabilities involved" if loc == "en" else "Capacités mobilisées")
    # CHANTIER 88 — le sélecteur de contexte qualifie la conversion :
    # chaque page de solution pré-remplit le sujet du contact.
    _topic = "audit" if s["slug"] in ("ransomware-defense", "soc-modernization",
                                      "zero-trust-transformation") else "demo"
    body = hero(loc, "Solutions", d["title"], d["claim"], u(loc, "/contact") + "?topic=" + _topic, ui["buttons"]["demo"], u(loc, "/get-started"), ui["buttons"]["expert"], film="2278095")
    # Chantier 45 (axe 2) : bandeau de statut honnête — la solution se livre
    # aujourd'hui comme engagement à périmètre ; les capacités produit
    # mobilisées restent en ingénierie (même architecture d'honnêteté que
    # produits/services, fermeture du constat « solutions sans étiquette »).
    if loc == "fr":
        sol_st = ("Ce programme de solution se livre aujourd'hui comme engagement à périmètre défini, "
                  "par notre équipe, avec livrables écrits. Les capacités produit qu'il mobilise sont "
                  "spécifiées dans le programme d'ingénierie, pas encore en exploitation commerciale.")
        mech_k = "Le mécanisme"
        mech_sub = "Trois actes : la situation, le mécanisme, la mise en œuvre"
        act_hint = "Cliquez un acte ou utilisez les flèches du clavier."
    else:
        sol_st = ("This solution program is delivered today as a scoped engagement by our team, with "
                  "written deliverables. The product capabilities it draws on are specified in the "
                  "engineering program, not yet in commercial operation.")
        mech_k = "The mechanism"
        mech_sub = "Three acts: the situation, the mechanism, the deployment"
        act_hint = "Click an act or use the arrow keys."
    body += ('<section class="section status-band" aria-label="Status"><div class="container">'
             '<div class="status-in"><span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div></div></section>') % (
        esc("Statut" if loc == "fr" else "Status"),
        esc("Engagement à périmètre — forme programme" if loc == "fr" else "Scoped engagement — program shape"),
        esc(sol_st))
    # CHANTIER 88 (WALL 3) — la solution se lit comme un mécanisme en trois
    # actes (situation → mécanisme → mise en œuvre), navigable au clavier :
    # fin de la page-prose 84/85. Le corps de chaque acte vient des données
    # du programme (site_data_f88.SOLUTION_ACTS).
    acts = F88.SOLUTION_ACTS.get(s["slug"], {}).get(loc)
    if acts:
        body += section(mech_k, V88.mechanism_flow(loc, acts),
                        cls="tight", sub=mech_sub + " — " + act_hint)
    else:
        body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    # CHANTIER 113 (Wave C) — la page Zero Trust reçoit le diagramme du
    # basculement (périmètre implicite → accès vérifié) : le concept est
    # spatial, un schéma filaire le dit mieux qu'une photo (défaut VLM :
    # « la plus plate des trois — aucun artefact visuel entre le hero et
    # les listes »).
    if s["slug"] == "zero-trust-transformation":
        body += T.zt_shift_diagram(loc)
    # CHANTIER 88 — les capacités deviennent un datasheet dépliable : chaque
    # capacité expose son fonctionnement en accordéon accessible
    # (<details> natif — première dépliée).
    caps_items = "".join(
        '<details class="f88-acc">'
        '<summary>%s</summary>'
        '<div class="f88-acc-body"><p>%s</p></div></details>'
        % (esc(t), esc(x)) for t, x in d["caps"])
    body += section(ui["sections"]["caps"], caps_items, cls="alt",
                    sub=("How each capability contributes to the program." if loc == "en"
                         else "Comment chaque capacité contribue au programme."))
    body += section(ui["sections"]["uses"], list_block(d["uses"]))
    rel = resolve_related(loc, s["related"])
    if rel:
        body += section(ui["sections"]["related_products"], spec_panel_list(rel, panel_h), cls="alt")
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    return page(loc, "/solutions/" + s["slug"], d["title"] + BRAND_TAIL[loc], cut(d["claim"] + " " + d["intro"]),
                body, [("Solutions", "/solutions"), (d["title"], None)])

def render_industries_hub(loc):
    ui = C.UI[loc]
    # chantier 117 : la tranche [:7] contredisait la ligne de preuve
    # « 9 sectors » (le VLM lisait « 9 annoncés, 7 visibles, coupés au
    # bord ») — la console liste les 9 secteurs profilés, comme annoncé.
    ind_rows = [(i[loc]["title"], "profiled" if loc == "en" else "profilé") for i in INDUSTRIES]
    # v25 : conversion du hub secteurs = le scan gratuit (ACIDE).
    scan_l = "Free TLS scan" if loc == "en" else "Scan TLS gratuit"
    body = hero(loc, "Industries" if loc == "en" else "Secteurs", C.UI[loc]["nav"]["industries"],
                "Security shaped by sector: threat profile, regulation and operational reality." if loc == "en" else "Une sécurité façonnée par le secteur : profil de menaces, réglementation et réalité opérationnelle.",
                u(loc, "/pqc-scan"), scan_l, u(loc, "/solutions"), ui["buttons"]["see_all_solutions"],
                art=T.console_art(loc, "Secteurs profilés" if loc == "fr" else "Sectors profiled", ind_rows, live=False), film="4377018",
                proof=["%d sectors" % len(INDUSTRIES) if loc == "en" else "%d secteurs" % len(INDUSTRIES)],
                primary_acid=True)
    # Chantier 45 (axe 2) : bandeau de statut honnête sur le hub secteurs —
    # même règle que les autres hubs (constat de l'audit 2026-12-04).
    if loc == "fr":
        hub_ind_st = ("Les profils sectoriels adaptent le même programme d'ingénierie à la réalité des menaces "
                      "et de la réglementation de chaque secteur. Les engagements se font sur périmètres "
                      "définis, par notre équipe, avec livrables écrits.")
    else:
        hub_ind_st = ("Sector profiles shape the same engineering program to each industry's threat and "
                      "regulatory reality. Engagements are delivered on defined scopes by our team, with "
                      "written deliverables.")
    body += ('<section class="section status-band" aria-label="Status"><div class="container">'
             '<div class="status-in"><span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div></div></section>') % (
        esc("Statut" if loc == "fr" else "Status"),
        esc("Profil sectoriel — livraison à périmètre" if loc == "fr" else "Sector profile — scoped delivery"),
        esc(hub_ind_st))
    lc = [(u(loc, "/industries/" + i["slug"]), i[loc]["title"], i[loc]["claim"]) for i in INDUSTRIES]
    # CHANTIER 88 (WALL 3) — le trieur d'exigences : trois axes (pression
    # réglementaire / criticité opérationnelle / volume de menaces) qui
    # RÉORDONNENT les neuf secteurs. La matrice de poids est PUBLIÉE dans
    # le HTML (pattern v26 : la règle est visible et vérifiable) et
    # étiquetée orientation éditoriale — pas une mesure.
    _RANK_W = {   # (reg, crit, vol) — évaluation éditoriale publique
        "financial-services": (3, 3, 3), "healthcare": (3, 3, 3),
        "public-sector": (3, 3, 2), "retail-ecommerce": (2, 2, 3),
        "manufacturing": (2, 3, 2), "energy-utilities": (3, 3, 2),
        "education": (2, 2, 2), "transportation-logistics": (2, 3, 2),
        "small-medium-business": (1, 2, 2),
    }
    if loc == "fr":
        rk_k = "Trieur d'exigences"
        rk_s = ("Sélectionnez un axe : les secteurs se réordonnent. La matrice "
                "de poids est publiée ci-dessous — orientation éditoriale, pas une mesure.")
        ax_reg, ax_crit, ax_vol = ("Pression réglementaire", "Criticité opérationnelle", "Volume de menaces")
        rk_note = "Poids publiés (réglementaire / criticité / volume) :"
    else:
        rk_k = "Requirement ranker"
        rk_s = ("Pick an axis: the sectors reorder. The weight matrix is "
                "published below — editorial orientation, not a measurement.")
        ax_reg, ax_crit, ax_vol = ("Regulatory pressure", "Operational criticality", "Threat volume")
        rk_note = "Published weights (regulatory / criticality / volume):"
    rk_ctrls = ('<div class="chips" data-f88-rank role="group" aria-label="%s">'
                 '<button type="button" class="chip is-on" data-f88-rank-btn="reg" aria-pressed="true">%s</button>'
                 '<button type="button" class="chip" data-f88-rank-btn="crit" aria-pressed="false">%s</button>'
                 '<button type="button" class="chip" data-f88-rank-btn="vol" aria-pressed="false">%s</button>'
                 '</div><p class="f88-rank-live" data-f88-rank-live data-f88-label="%s"></p>'
                 '<p class="v26-figure__cap">%s %s</p>') % (
        esc(rk_k), esc(ax_reg), esc(ax_crit), esc(ax_vol),
        esc("ranked by" if loc == "en" else "trié par"), esc(rk_note),
        esc(" · ".join("%s %d/%d/%d" % (i[loc]["title"], *_RANK_W[i["slug"]]) for i in INDUSTRIES)))
    rk_cards = "".join(
        '<a class="card sol-card f88-rank-card" data-f88-item data-w-reg="%d" data-w-crit="%d" data-w-vol="%d" href="%s">'
        '<span class="sol-fam">%d · %d · %d</span>'
        '<h3>%s</h3><p>%s</p>'
        '<span class="card-more" aria-hidden="true">%s</span></a>' % (
            _RANK_W[i["slug"]][0], _RANK_W[i["slug"]][1], _RANK_W[i["slug"]][2],
            u(loc, "/industries/" + i["slug"]),
            _RANK_W[i["slug"]][0], _RANK_W[i["slug"]][1], _RANK_W[i["slug"]][2],
            esc(i[loc]["title"]), esc(i[loc]["claim"]),
            esc("Explorer →" if loc == "fr" else "Explore →"))
        for i in INDUSTRIES)
    rk_grid = rk_ctrls + ('<div class="grid cards" data-f88-rank-grid>%s</div>' % rk_cards)
    body += section(rk_k, rk_grid, sub=rk_s)
    body += section("By industry" if loc == "en" else "Par secteur", link_cards(lc), cls="alt")
    # Sector deep-dive previews — real priorities from the data modules
    FEAT_IND = ["financial-services", "healthcare", "public-sector", "manufacturing", "retail-ecommerce", "energy-utilities"]
    if loc == "fr":
        dd_t = "Matrice des secteurs"
        dd_s = "Sélectionnez un secteur pour voir son profil de menaces et ses priorités — chaque secteur a sa page détaillée."
        see = "Voir le programme sectoriel"
        prio_l = "Priorités"
        sel_l = "Secteurs"
        pane_k = "Profil du secteur"
    else:
        dd_t = "Sector matrix"
        dd_s = "Select a sector to see its threat profile and priorities — every sector has its detailed page."
        see = "See the sector program"
        prio_l = "Priorities"
        sel_l = "Sectors"
        pane_k = "Sector profile"
    chips = ['<div class="chips sec-chips" data-sec-chips role="group" aria-label="%s">' % esc(sel_l)]
    panes = []
    for si, ind in enumerate(INDUSTRIES):
        slug = ind["slug"]
        on = " is-on" if si == 0 else ""
        chips.append('<button type="button" class="chip%s" data-sec="%s" aria-pressed="%s">%s</button>'
                     % (on, slug, "true" if si == 0 else "false", esc(ind[loc]["title"])))
        pr = ind[loc].get("priorities", [])[:3]
        pr_html = "".join('<li><b>%s</b><span>%s</span></li>' % (esc(t), esc(d)) for t, d in pr)
        n_prio = len(ind[loc].get("priorities", []))
        panes.append(
            '<div class="sec-pane%s" data-sec-pane="%s"%s>'
            '<div class="sec-pane-main">'
            '<p class="sec-pane-k">%s · %s</p><h3>%s</h3>'
            '<p class="sec-pane-claim">%s</p>'
            '<ul class="sec-pane-list">%s</ul></div>'
            '<aside class="sec-pane-side">'
            '<p class="sec-pane-stat"><b>%d</b>%s</p>'
            '<p class="sec-pane-stat"><b>9</b>%s</p>'
            '<a class="btn btn-outline" href="%s"><span>%s</span></a>'
            '</aside></div>' % (
                " is-on" if si == 0 else "", slug, "" if si == 0 else ' hidden',
                esc(pane_k), esc(ind[loc]["title"]),
                esc(ind[loc]["title"]), esc(ind[loc]["claim"]), pr_html,
                n_prio,
                ("priorités documentées" if loc == "fr" else "documented priorities"),
                ("secteurs servis" if loc == "fr" else "sectors served"),
                u(loc, "/industries/" + slug), esc(see)))
    chips.append("</div>")
    matrix = ('%s<div class="sec-matrix" data-sec-matrix>%s</div>'
              % ("".join(chips), "".join(panes)))
    body += section(dd_t, matrix, cls="alt", sub=dd_s)
    return page(loc, "/industries", C.UI[loc]["nav"]["industries"] + BRAND_TAIL[loc],
                "Sector security programs: financial services, healthcare, public sector, retail, manufacturing, energy, education, transportation, SMB." if loc == "en" else "Programmes sectoriels : services financiers, santé, secteur public, retail, industrie, énergie, enseignement, transport, PME.",
                body, [("Industries", "/industries")] if loc == "en" else [("Secteurs", "/industries")])

def render_industry(loc, i):
    d = i[loc]; ui = C.UI[loc]
    clip = "6534500" if i.get("slug") == "energy-utilities" else "4377018"
    # CHANTIER 88 — la conversion est qualifiée par la menace du secteur.
    _topic = "incident" if i["slug"] == "small-medium-business" else "audit"
    # CHANTIER 111 — bannière visuelle du secteur (générée, 1920px, incrustée
    # propre via media-plate : cadre, cover, voile — plus de page « tout texte »).
    _art = media_plate("ind-%s.jpg" % i["slug"], ratio="8/4.6", loc=loc)
    body = hero(loc, "Industries" if loc == "en" else "Secteurs", d["title"], d["claim"], u(loc, "/contact") + "?topic=" + _topic, ui["buttons"]["demo"], u(loc, "/pqc-scan"), ("Free TLS scan" if loc == "en" else "Scan TLS gratuit"), art=_art)
    # Chantier 45 (axe 2) : bandeau de statut honnête — le profil sectoriel
    # adapte le programme d'ingénierie ; la livraison reste un engagement à
    # périmètre par l'équipe (fermeture du constat « secteurs sans étiquette »).
    if loc == "fr":
        ind_st = ("Ce profil sectoriel adapte le même programme d'ingénierie à la réalité des menaces et de la "
                  "réglementation du secteur. Les engagements se font sur périmètres définis, par notre équipe, "
                  "avec livrables écrits.")
        threat_k = "La chaîne de menace du secteur"
        threat_sub = "Cinq étapes cliquables — chaque étape cite la priorité documentée qui la garde."
        prio_k = "Priorités de sécurité"
        prio_sub = "Le contrôle attendu, développé — sélectionnez pour déplier."
    else:
        ind_st = ("This sector profile shapes the same engineering program to the industry's threat and "
                  "regulatory reality. Engagements are delivered on defined scopes by our team, with "
                  "written deliverables.")
        threat_k = "The sector's threat chain"
        threat_sub = "Five clickable stages — each cites the documented priority that guards it."
        prio_k = "Security priorities"
        prio_sub = "The expected control, expanded — select to unfold."
    body += ('<section class="section status-band" aria-label="Status"><div class="container">'
             '<div class="status-in"><span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div></div></section>') % (
        esc("Statut" if loc == "fr" else "Status"),
        esc("Profil sectoriel — livraison à périmètre" if loc == "fr" else "Sector profile — scoped delivery"),
        esc(ind_st))
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    # CHANTIER 88 (WALL 3) — la chaîne d'attaque sectorielle : cinq étapes
    # cliquables (entrée → point d'appui → mouvement latéral → couche
    # cryptographique → impact), chaque étape citant la priorité
    # DOCUMENTÉE du secteur (INDUSTRY_CTRL_MAP). Menaces publiques du
    # secteur, aucun client, aucun cas inventé.
    chain = F88.INDUSTRY_CHAINS.get(i["slug"], {}).get(loc)
    if chain:
        keys = ["entry", "foothold", "lateral", "crypto", "impact"]
        ctrl_map = F88.INDUSTRY_CTRL_MAP.get(i["slug"], {})
        prios = d["priorities"]
        stages = []
        for ki, (label, sub, body_html) in enumerate(chain):
            key = keys[ki]
            controls = []
            idx = ctrl_map.get(key)
            if idx is not None and 0 <= idx < len(prios):
                t, x = prios[idx]
                controls.append('<span title="%s">%s</span>' % (esc(x), esc(t)))
            stages.append((key, label, sub, body_html, controls))
        body += section(threat_k, V88.attack_chain(loc, stages),
                        cls="tight", sub=threat_sub)
    # CHANTIER 88 — les priorités deviennent la matrice des contrôles
    # attendus : accordéon <details>, première dépliée.
    prio_items = "".join(
        '<details class="f88-acc">'
        '<summary>%s</summary>'
        '<div class="f88-acc-body"><p>%s</p></div></details>'
        % (esc(t), esc(x)) for t, x in d["priorities"])
    body += section(prio_k, prio_items, cls="alt", sub=prio_sub)
    rel = resolve_related(loc, i["related"])
    if rel:
        body += section(ui["sections"]["related_products"], link_cards(rel))
    body += section(ui["sections"]["faq"], faq(d["faq"]), cls="alt")
    return page(loc, "/industries/" + i["slug"], d["title"] + BRAND_TAIL[loc], cut(d["claim"] + " " + d["intro"]),
                body, [("Industries" if loc == "en" else "Secteurs", "/industries"), (d["title"], None)])

SERVICE_JOURNEY = [
    ("frame", ("Cadrage", "Frame"),
     ("Le programme est défini : périmètre, priorités et contraintes, convenus par écrit.",
      "The program is defined: scope, priorities and constraints, agreed in writing."),
     ["virtual-ciso", "soc-assessment"]),
    ("assess", ("Évaluation", "Assess"),
     ("L'existant est testé et mesuré : audit, tests d'intrusion, évaluation de compromission.",
      "The current state is tested and measured: audits, penetration tests, compromise assessment."),
     ["penetration-testing", "compromise-assessment", "soc-assessment"]),
    ("deploy", ("Déploiement", "Deploy"),
     ("Les contrôles retenus sont intégrés à l'environnement réel, sans présupposer d'outils.",
      "The selected controls are integrated into the real environment, without assuming tooling."),
     ["virtual-ciso", "mdr"]),
    ("operate", ("Opération", "Operate"),
     ("Détection et réponse gérées en continu, avec une ligne incident 24 h/24.",
      "Continuously managed detection and response, with a 24/7 incident line."),
     ["mdr", "incident-response"]),
    ("drill", ("Entraînement", "Drill"),
     ("Les équipes s'exercent : tabletop, sensibilisation, retours d'expérience.",
      "Teams rehearse: tabletop exercises, awareness, lessons learned."),
     ["tabletop-exercises", "security-awareness-training"]),
]

def _service_journey(loc):
    """Interactive engagement journey — how the actual services fit together."""
    srv_by = {s["slug"]: s for s in SERVICES}
    if loc == "fr":
        kick = "Le déroulé d'un engagement"
        title = "Comment les services s'articulent"
        lede = "Du cadrage à l'entraînement — sélectionnez une étape pour voir les services concernés."
        svc_l = "Services concernés"
        phase = "Étape"
        map_k = "Les cinq étapes, de bout en bout"
    else:
        kick = "The engagement flow"
        title = "How the services fit together"
        lede = "From framing to drilling — select a step to see the services involved."
        svc_l = "Services involved"
        phase = "Step"
        map_k = "All five steps, end to end"
    steps = []
    panels = []
    for pi, (key, labels, desc, slugs) in enumerate(SERVICE_JOURNEY):
        on = " is-on" if pi == 0 else ""
        steps.append(
            '<button type="button" class="jr-step%s" data-jr="%s" id="jr-tab-%s" '
            'aria-controls="jr-panel-%s" aria-expanded="%s">'
            '<span class="jr-dot" aria-hidden="true">%d</span>'
            '<span class="jr-name">%s</span></button>' % (
                on, key, key, key, "true" if pi == 0 else "false", pi + 1, esc(labels[loc == "en"])))
        chips = "".join(
            '<a class="arch-chip" href="%s">%s</a>' % (u(loc, "/services/" + s), esc(srv_by[s][loc]["title"]))
            for s in slugs if s in srv_by)
        panels.append(
            '<div class="jr-panel%s" id="jr-panel-%s" role="region" aria-labelledby="jr-tab-%s"%s>'
            '<p class="arch-panel-k">%s %d — %s</p><p class="jr-d">%s</p>'
            '<p class="arch-caps-l">%s</p><div class="arch-chips">%s</div></div>' % (
                on, key, key, "" if pi == 0 else ' hidden',
                esc(phase), pi + 1, esc(labels[loc == "en"]), esc(desc[loc == "en"]),
                esc(svc_l), chips))
    # static mini-map of ALL five steps — density even without clicking
    map_cards = []
    for pi, (key, labels, desc, slugs) in enumerate(SERVICE_JOURNEY):
        names = " · ".join(srv_by[s][loc]["title"] for s in slugs if s in srv_by)
        map_cards.append(
            '<div class="jmap-card" tabindex="0"><span class="jmap-n">%02d</span>'
            '<span class="jmap-t">%s</span><span class="jmap-svc">%s</span></div>' % (
                pi + 1, esc(labels[loc == "en"]), esc(names)))
    jmap = ('<div class="jmap"><p class="jmap-k">%s</p><div class="jmap-grid">%s</div></div>'
            % (esc(map_k), "".join(map_cards)))
    return ('<section class="jr-sec"><div class="container">'
            '<div class="section-head"><p class="arch-k">%s</p><h2 class="arch-h">%s</h2>'
            '<p class="arch-lede">%s</p></div>'
            '<div class="jr" data-jr-root>'
            '<div class="jr-track" role="tablist" aria-label="%s">%s<span class="jr-line" aria-hidden="true"></span></div>'
            '<div class="jr-panels">%s</div>'
            '</div>%s</div></section>') % (
        esc(kick), esc(title), esc(lede), esc(title),
        "".join(steps), "".join(panels), jmap)

def render_services_hub(loc):
    ui = C.UI[loc]
    stage_of = {}
    for key, labels, desc, slugs in SERVICE_JOURNEY:
        for sl in slugs:
            stage_of[sl] = labels[loc == "en"]
    svc_rows = [(s[loc]["title"], stage_of.get(s["slug"], "")) for s in SERVICES[:7]]
    # Chantier 71 (mur D) : le hub services cite l'échéance réglementaire PQC
    # une fois — la même date que partout ailleurs sur le site (cohérence
    # transverse : le service pqc-readiness vit dans ce catalogue).
    _svc_claim = ("Professional and managed services that test, operate and respond — "
                  "including post-quantum readiness against the 2030/2035 deadlines."
                  if loc == "en" else
                  "Services professionnels et gérés qui testent, opèrent et répondent — "
                  "dont la préparation post-quantique contre les échéances 2030/2035.")
    body = hero(loc, "Services", C.UI[loc]["nav"]["services"],
                _svc_claim,
                u(loc, "/contact"), ui["buttons"]["contact"], u(loc, "/get-started"), ui["topbar"]["get_started"],
                art=T.console_art(loc, "Services par étape" if loc == "fr" else "Services by stage", svc_rows, live=False), film="1085656",
                proof=["%d services" % len(SERVICES) if loc == "en" else "%d services" % len(SERVICES),
                       "5 stages" if loc == "en" else "5 étapes"],
                primary_acid=True)  # v25 : « Request a conversation » = la conversion (ACIDE)
    body += _service_journey(loc)
    # Chantier 76 : le catalogue — 10 services en RANGÉES (v24 : un catalogue =
    # des lignes). Ferme l'orphelin de la 10e carte en grille 3 colonnes.
    lc_rows = "".join(
        '<a class="psvc-row" href="%s"><h3>%s</h3><p>%s</p>'
        '<span class="row-arrow" aria-hidden="true">↗</span></a>'
        % (esc(u(loc, "/services/" + s["slug"])), esc(s[loc]["title"]), esc(s[loc]["claim"]))
        for s in SERVICES)
    body += section("Service catalog" if loc == "en" else "Catalogue de services",
                    '<div class="psvc-list">%s</div>' % lc_rows)
    # Chantier 76 : le bouton de la boîte incident portait le libellé du topbar
    # (« Under attack? ») — doublon exact du titre de section, libellé sans
    # action (retour VLM). Il mène désormais au contact, action promise par le
    # texte (« contact us — incident mail is triaged first ») ; le service
    # reste atteignable par la rangée du catalogue ci-dessus.
    if loc == "en":
        _ia_h3 = "24/7 incident response"
        _ia_p = ("If an incident is in progress, contact us — incident mail is "
                 "triaged first, at any hour.")
        _ia_b = "Contact us now"
    else:
        _ia_h3 = "Réponse aux incidents 24h/24"
        _ia_p = ("Si un incident est en cours, écrivez-nous — le courrier incident "
                 "est trié en premier, à toute heure.")
        _ia_b = "Nous contacter maintenant"
    body += section("Under attack?" if loc == "en" else "Sous attaque ?",
                    '<div class="incident-box"><div><h3>%s</h3><p>%s</p></div><a class="btn btn-primary" href="%s"><span>%s</span></a></div>' % (
                      esc(_ia_h3), esc(_ia_p),
                      u(loc, "/contact"), esc(_ia_b)), cls="alt")
    return page(loc, "/services", C.UI[loc]["nav"]["services"] + BRAND_TAIL[loc],
                "Security services: 24/7 incident response, MDR, penetration testing, red team, tabletop exercises, compromise assessment, SOC assessment, vCISO, awareness training." if loc == "en" else "Services de sécurité : réponse aux incidents 24h/24, MDR, tests d'intrusion, red team, exercices tabletop, évaluation de compromission, évaluation SOC, vCISO, sensibilisation.",
                body, [("Services", "/services")])

def render_service(loc, s):
    d = s[loc]; ui = C.UI[loc]
    # Chantier 24 (Axe 1) : sur la page IR, le CTA primaire pré-route le sujet
    # « incident » — dans une crise, chaque friction perdue compte.
    if s["slug"] == "incident-response":
        if loc == "fr":
            _ir_cta = "Alerter la réponse — INCIDENT"
        else:
            _ir_cta = "Page the response team — INCIDENT"
        body = hero(loc, "Services", d["title"], d["claim"], u(loc, "/contact") + "?topic=incident", _ir_cta, u(loc, "/services"), ui["buttons"]["see_all_services"], film="1085656")
    else:
        body = hero(loc, "Services", d["title"], d["claim"], u(loc, "/contact"), ui["buttons"]["contact"], u(loc, "/services"), ui["buttons"]["see_all_services"], film="1085656")
    # Axe 2 : statut honnête — le régime décrit (24/7, SLA) est le régime cible
    # du programme ; les engagements actuels sont des périmètres définis.
    if loc == "fr":
        sv_st = ("Le régime de service décrit ici est celui du programme Harch Security en cours "
                 "d'ingénierie. Les engagements actuels se font sur périmètre et calendrier définis "
                 "par écrit ; la couverture continue 24h/24 sera effective à la mise en exploitation.")
    else:
        sv_st = ("The service regime described here is that of the Harch Security program, currently "
                 "in engineering. Today's engagements run on scope and schedule defined in writing; "
                 "round-the-clock coverage becomes effective at commercial operation.")
    body += ('<section class="section status-band" aria-label="Statut"><div class="container">'
             '<div class="status-in"><span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div></div></section>') % (
        esc("Statut" if loc == "fr" else "Status"),
        esc("Régime cible — engagements sur périmètre" if loc == "fr" else "Target regime — scoped engagements"),
        esc(sv_st))
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    # CHANTIER 113 (Wave C) — la page MDR reçoit la ligne 24/7 (télémétrie →
    # détection → investigation → action, boucle continue) : comble le
    # défaut VLM (« gros blanc entre le statut et l'intro — le rythme
    # s'effondre ») par un artefact de service, pas une photo d'équipe
    # (une photo de SOC contredirait « sans construire un SOC »).
    if s["slug"] == "mdr":
        body += T.mdr_line_diagram(loc)
    # CHANTIER 88 (WALL 3) — le canvas de l'engagement : ce qui entre, ce qui
    # se passe, ce qui sort. Trois colonnes réelles (prérequis/rules, étapes
    # du process, livrables) ; la colonne centrale est un stepper navigable
    # (phases découpées du champ process réel — site_data_f88).
    phases = F88.SERVICE_PHASES.get(s["slug"], {}).get(loc)
    pre = [x for x in d.get("rules", {}).get("prerequisites", [])][:6]
    post = [t for t, _x in d.get("deliver", [])][:6]
    if phases:
        if loc == "fr":
            cv_k = "Le canvas de l'engagement"
            cv_s = "L'engagement comme une interface : prérequis à gauche, déroulé au centre, livrables à droite."
        else:
            cv_k = "The engagement canvas"
            cv_s = "The engagement as an interface: prerequisites left, the run center, deliverables right."
        body += section(cv_k, V88.service_canvas(loc, pre, phases, post),
                        cls="tight", sub=cv_s)
    # Chantier 35 : renvoi vers l'offre à tarif fixe depuis la page du service
    # PQC — même méthodologie, périmètre pré-établi, tarif publié.
    if s["slug"] == "pqc-readiness":
        if loc == "fr":
            _ofk = "Tarif publié"
            _oft = "Cette revue existe aussi en trois niveaux à tarif fixe : 1 900 / 4 900 / 12 500 € HT."
            _ofl = "Voir l'offre à tarif fixe"
        else:
            _ofk = "Published fee"
            _oft = "This review is also available as three fixed-fee tiers: €1,900 / €4,900 / €12,500 ex. VAT."
            _ofl = "See the fixed-fee offer"
        body += ('<section class="section" style="padding-top:0"><div class="container">'
                 '<div class="offer-strip"><div><p class="offer-k">%s</p>'
                 '<h3 class="offer-t">%s</h3></div>'
                 '<a class="btn btn-primary" href="%s"><span>%s</span></a></div></div></section>') % (
            esc(_ofk), esc(_oft), u(loc, "/pqc-assessment"), esc(_ofl))
    # Chantier 24 (Axe 3) : maillage contextuel — chaque prestation renvoie
    # à la méthodologie documentée (phases, livrables, règles d'autorisation).
    if loc == "fr":
        _m_link = "Comment cette prestation se déroule — phases, livrables et règles d'engagement"
    else:
        _m_link = "How this engagement runs — phases, deliverables and authorization rules"
    body += ('<section class="section" style="padding-top:0"><div class="container">'
             '<p class="lede-center"><a class="text-link tip" href="%s">%s →</a></p></div></section>'
             ) % (u(loc, "/method"), esc(_m_link))
    # Chantier 24 (Axe 2) : périmètre précis — inclus / exclus / prérequis.
    # La prestation dit ce qu'elle n'est PAS, autant que ce qu'elle est.
    if "rules" in d:
        R = d["rules"]
        if loc == "fr":
            _sc_t = "Périmètre de l'engagement"
            _sc_d = "Ce qui est inclus, ce qui ne l'est pas, et ce qu'il faut en place avant de commencer. Le périmètre réel est toujours révisé et signé avant le travail."
            _inc, _exc, _pre = "Inclus", "Exclu", "Prérequis"
        else:
            _sc_t = "Engagement scope"
            _sc_d = "What is included, what is not, and what must be in place before starting. The binding scope is always reviewed and signed before work begins."
            _inc, _exc, _pre = "Included", "Excluded", "Prerequisites"
        def _scope_col(title, items, cls):
            lis = "".join('<li>%s</li>' % esc(x) for x in items)
            return ('<div class="scope-col %s"><h3>%s</h3><ul>%s</ul></div>' % (cls, esc(title), lis))
        body += section(_sc_t,
                        '<div class="scope-grid">%s%s%s</div>' % (
                            _scope_col(_inc, R["included"], "scope-in"),
                            _scope_col(_exc, R["excluded"], "scope-out"),
                            _scope_col(_pre, R["prerequisites"], "scope-pre")),
                        cls="alt", sub=_sc_d)
    if s["slug"] == "incident-response":
        # reference signature: numbered loop strip, line-art per step
        if loc == "fr":
            kick = "BOUCLE DE RÉPONSE"
            steps = [
             ("01", "Délimiter",
              "L'horloge démarre à votre appel : périmètre d'impact évalué, sévérité posée, preuves figées.",
              "triage"),
             ("02", "Endiguer",
              "Actions séquencées pour arrêter la propagation — comptes, terminaux, segments — en préservant preuves et fonction métier.",
              "contain"),
             ("03", "Éradiquer",
              "Accès de l'attaquant supprimé, persistance éliminée, chemin d'entrée initial refermé.",
              "eradicate"),
             ("04", "Récupérer et durcir",
              "Environnement restauré avec validation, puis revue écrite : chaque constat nourrit les contrôles.",
              "recover"),
            ]
        else:
            kick = "CORE RESPONSE LOOP"
            steps = [
             ("01", "Scope",
              "The clock starts at your call: blast radius assessed, severity called, evidence frozen.",
              "triage"),
             ("02", "Contain",
              "Actions sequenced to stop spread — accounts, endpoints, segments — while preserving evidence and business function.",
              "contain"),
             ("03", "Eradicate",
              "Attacker access removed, persistence eliminated, the initial entry path closed.",
              "eradicate"),
             ("04", "Recover and harden",
              "Environment restored with validation, then a written review: every finding feeds the controls.",
              "recover"),
            ]
        body += T.loop_strip(loc, kick, steps)
        # published response targets — rivals sell promises, we publish numbers
        if loc == "fr":
            rt_k = "OBJECTIFS CONTRACTUELS"
            rt_t = "Des engagements chiffrés, pas des promesses"
            rt_note = "Objectifs d'engagement contractualisables par écrit — ils lient nos interventions dès le premier périmètre, et seront mesurés publiquement à mesure des engagements."
            rt = [
              ("15 min", "Premier humain sur votre pont", "Incident critique : un analyste répond, pas un standard téléphonique."),
              ("1 h", "Évaluation d'endiguement engagée", "Le triage commence : périmètre posé, preuves figées, décideurs briefés."),
              ("1 jour ouvré", "Rapport écrit d'engagement", "Faits horodatés, actions menées, prochaines étapes — par écrit, à chaque fois."),
            ]
        else:
            rt_k = "CONTRACTUAL TARGETS"
            rt_t = "Numbers you can hold us to"
            rt_note = "Engagement targets we contract for in writing — they bind our work from the first scoped engagement, and will be publicly measured as engagements accumulate."
            rt = [
              ("15 min", "First human on your bridge", "Critical incident: an analyst answers, not a switchboard."),
              ("1 hour", "Containment assessment engaged", "Triage underway: scope called, evidence frozen, decision-makers briefed."),
              ("1 business day", "Written engagement report", "Timestamped facts, actions taken, next steps — in writing, every time."),
            ]
        rt_cards = "".join('<article class="card rt-card"><span class="rt-num">%s</span><h3>%s</h3><p>%s</p></article>'
                           % (esc(n), esc(t), esc(d)) for n, t, d in rt)
        body += ('<section class="section section--targets"><div class="container">'
                 '<div class="section-head"><p class="eyebrow">%s</p><h2>%s</h2>'
                 '<p class="lede">%s</p></div>'
                 '<div class="grid cards cards-3">%s</div></div></section>') % (
            esc(rt_k), esc(rt_t), esc(rt_note), rt_cards)
    body += section("Deliverables" if loc == "en" else "Livrables", cards(d["deliver"]))
    body += section("Engagement model" if loc == "en" else "Modalités d'engagement",
                    '<div class="prose"><p>%s</p></div>' % esc(d["process"]), cls="alt")
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    # Chantier 24 (Axe 5) : JSON-LD Service + FAQPage sur chaque prestation
    _ld = [{"@context": "https://schema.org", "@type": "Service",
            "name": d["title"], "description": cut(d["claim"] + " " + d["intro"]),
            "provider": {"@type": "Organization", "name": "Harch Security", "url": "https://harchsecurity.tech/"},
            "areaServed": ["MA", "FR", "Global"],
            "serviceType": "Cybersecurity professional service"}]
    if d.get("faq"):
        _ld.append({"@context": "https://schema.org", "@type": "FAQPage",
                    "mainEntity": [{"@type": "Question", "name": q,
                                    "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]})
    return page(loc, "/services/" + s["slug"], d["title"] + BRAND_TAIL[loc], cut(d["claim"] + " " + d["intro"]),
                body, [("Services", "/services"), (d["title"], None)], ld=_ld_jsonld(_ld))

def render_resources_hub(loc):
    ui = C.UI[loc]
    if loc == "fr":
        lib_t = "Explorer les ressources"
        lib_s = "Glossaire, blog et guides — tout le matériel de référence au même endroit."
        tabs = [("all", "Tout"), ("glossary", "Glossaire"), ("blog", "Blog"), ("start", "Démarrer")]
        search_ph = "Rechercher dans les ressources…"
        g_badge = "Glossaire"; b_badge = "Blog"; s_badge = "Guide"
        read = "Lire"; browse = "Parcourir"
        empty_t = "Aucune ressource trouvée"
        empty_d = "Essayez un autre mot-clé ou changez d'onglet."
        n_l = "%d ressources affichées" % (len(GLOSSARY) + 3)
        g_d = "%d termes de référence, définis clairement." % len(GLOSSARY)
        res_d = "Guides, articles et documents pour démarrer."
    else:
        lib_t = "Explore the resources"
        lib_s = "Glossary, blog and guides — all the reference material in one place."
        tabs = [("all", "All"), ("glossary", "Glossary"), ("blog", "Blog"), ("start", "Get started")]
        search_ph = "Search the resources…"
        g_badge = "Glossary"; b_badge = "Blog"; s_badge = "Guide"
        read = "Read"; browse = "Browse"
        empty_t = "No resources found"
        empty_d = "Try another keyword or switch tabs."
        n_l = "%d resources shown" % (len(GLOSSARY) + 3)
        g_d = "%d reference terms, clearly defined." % len(GLOSSARY)
        res_d = "Guides, articles and documents to get started."
    body = hero(loc, "Resources" if loc == "en" else "Ressources", C.UI[loc]["nav"]["resources"],
                "Reference material: the glossary this industry runs on, and how to start." if loc == "en" else "Matériel de référence : le glossaire sur lequel tourne cette industrie, et comment démarrer.",
                u(loc, "/resources/glossary"), ui["footer"]["glossary"], u(loc, "/contact"), ui["buttons"]["contact"], film="3141207")
    # ---- Library explorer: tabs + live search + unified grid
    def item(href, badge, badge_cls, title, desc, cta, kind):
        return ('<article class="card lib-card" data-lib-kind="%s"><a href="%s">'
                '<span class="badge %s">%s</span><h3>%s</h3><p>%s</p>'
                '<span class="promo-link">%s <span aria-hidden="true">→</span></span></a></article>' % (
                kind, href, badge_cls, esc(badge), esc(title), esc(desc), esc(cta)))
    lib_items = []
    lib_items.append(item(u(loc, "/resources/glossary"), g_badge, "b-g",
        C.UI[loc]["footer"]["glossary"],
        "Des définitions claires des termes sur lesquels tourne cette industrie." if loc == "fr" else "Plain definitions of the terms this industry runs on.", browse, "glossary"))
    lib_items.append(item(u(loc, "/blog"), b_badge, "b-b", "Blog",
        "Des notes éducatives d'architecture et d'opérations sécurité." if loc == "fr" else "Educational notes on security architecture and operations.", read, "blog"))
    for p in __import__("site_data_sections").POSTS:
        lib_items.append(item(u(loc, "/blog/" + p["slug"]), b_badge, "b-b",
            p[loc]["title"], p[loc]["claim"], read, "blog"))
    lib_items.append(item(u(loc, "/get-started"), s_badge, "b-s",
        __import__("site_data_misc").GET_STARTED[loc]["title"],
        __import__("site_data_misc").GET_STARTED[loc]["claim"], browse, "start"))
    for g in GLOSSARY:
        lib_items.append(item(u(loc, "/resources/glossary/" + g["slug"]), g_badge, "b-g",
            g[loc]["term"], cut(g[loc]["definition"], 110), browse, "glossary"))
    tabs_html = "".join('<button type="button" class="chip lib-tab is-on" data-lib="%s">%s</button>' % (
        k, esc(l)) for k, l in [("all", tabs[0][1])] + tabs[1:])
    lib_inner = ('<div class="lib-bar"><div class="chips" role="tablist" aria-label="%s">%s</div>'
                 '<input class="az-search lib-search" type="search" placeholder="%s" data-lib-search aria-label="%s"></div>'
                 '<div class="grid cards lib-grid" data-lib-grid>%s</div>'
                 '<p class="az-count" data-lib-count aria-live="polite">%s</p>'
                 '<div class="az-empty" data-lib-empty hidden><h3>%s</h3><p>%s</p></div>') % (
        esc(lib_t), tabs_html, esc(search_ph), esc(search_ph), "".join(lib_items),
        esc(n_l), esc(empty_t), esc(empty_d))
    body += section(lib_t, lib_inner, cls="tight", sub=lib_s)
    lc = [(u(loc, "/resources/glossary"), C.UI[loc]["footer"]["glossary"],
           "Plain definitions of %d core terms — Zero Trust, SASE, XDR, CNAPP and the rest." % len(GLOSSARY) if loc == "en" else "Des définitions claires de %d termes clés — Zero Trust, SASE, XDR, CNAPP et les autres." % len(GLOSSARY))]
    lc.append((u(loc, "/get-started"), ui["topbar"]["get_started"], M.GET_STARTED[loc]["claim"]))
    lc.append((u(loc, "/blog"), "Blog" if loc == "en" else "Blog",
               "Educational notes on security architecture and operations." if loc == "en"
               else "Des notes éducatives d'architecture et d'opérations sécurité."))
    body += section("Explore" if loc == "en" else "Explorer", link_cards(lc))
    chips = ['<a class="term-chip" href="%s">%s</a>' % (u(loc, "/resources/glossary/" + g["slug"]), esc(g[loc]["term"])) for g in GLOSSARY]
    body += section(C.UI[loc]["footer"]["glossary"], '<div class="term-chips">%s</div>' % "".join(chips), cls="alt")
    return page(loc, "/resources", C.UI[loc]["nav"]["resources"] + BRAND_TAIL[loc],
                "Security reference resources: the cybersecurity glossary and getting started guide." if loc == "en" else "Ressources de référence sécurité : le glossaire de la cybersécurité et le guide de démarrage.",
                body, [("Resources" if loc == "en" else "Ressources", "/resources")])

def render_glossary_index(loc):
    ui = C.UI[loc]
    if loc == "fr":
        gl_t = "Chercher un terme"
        gl_s = "%d termes, %d familles — cherchez, filtrez par initiale ou par famille." % (
            len(GLOSSARY), len(set(g[loc]["category"] for g in GLOSSARY)))
        fam_l = "Familles"
        all_l = "Tout"
        search_ph = "Rechercher un terme…"
        n_l = "%d termes affichés" % len(GLOSSARY)
        empty_t = "Aucun terme trouvé"
        empty_d = "Essayez un autre mot-clé ou réinitialisez les filtres."
        reset_l = "Réinitialiser"
    else:
        gl_t = "Search a term"
        gl_s = "%d terms, %d families — search, filter by initial or family." % (
            len(GLOSSARY), len(set(g[loc]["category"] for g in GLOSSARY)))
        fam_l = "Families"
        all_l = "All"
        search_ph = "Search a term…"
        n_l = "%d terms shown" % len(GLOSSARY)
        empty_t = "No terms found"
        empty_d = "Try another keyword or reset the filters."
        reset_l = "Reset"
    body = hero(loc, "Resources" if loc == "en" else "Ressources", C.UI[loc]["footer"]["glossary"],
                "Plain definitions of the terms this industry runs on." if loc == "en" else "Des définitions claires des termes sur lesquels tourne cette industrie.",
                u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/resources"), ui["nav"]["resources"] if loc == "en" else ui["nav"]["resources"], film="3141207")
    import unicodedata as _ud
    def _init(t):
        c = _ud.normalize("NFKD", t[0]).encode("ascii", "ignore").decode().upper()
        return c if c else "#"
    cats = sorted(set(g[loc]["category"] for g in GLOSSARY))
    letters = sorted(set(_init(g[loc]["term"]) for g in GLOSSARY))
    cat_counts = {}
    for g in GLOSSARY:
        c0 = g[loc]["category"]
        cat_counts[c0] = cat_counts.get(c0, 0) + 1
    cat_chips = ['<button type="button" class="chip lib-tab is-on" data-gl-cat="all">%s <span class="chip-n">%d</span></button>' % (esc(all_l), len(GLOSSARY))]
    cat_chips += ['<button type="button" class="chip lib-tab" data-gl-cat="%s">%s <span class="chip-n">%d</span></button>' % (esc(c), esc(c), cat_counts.get(c, 0)) for c in cats]
    letter_chips = ['<button type="button" class="gl-letter is-on" data-gl-letter="all">·</button>']
    letter_chips += ['<button type="button" class="gl-letter" data-gl-letter="%s">%s</button>' % (l, l) for l in letters]
    items = []
    import unicodedata as _ud2
    def _sortterm(g):
        return _ud2.normalize("NFKD", g[loc]["term"]).encode("ascii", "ignore").decode().lower()
    for g in sorted(GLOSSARY, key=_sortterm):
        items.append('<article class="term-card gl-item" data-gl-cat="%s" data-gl-letter="%s">'
                     '<a href="%s"><span class="badge">%s</span><h3>%s</h3><p>%s</p></a></article>' % (
            esc(g[loc]["category"]), _init(g[loc]["term"]),
            u(loc, "/resources/glossary/" + g["slug"]), esc(g[loc]["category"]),
            esc(g[loc]["term"]), cut(g[loc]["definition"], 110)))
    gl_inner = ('<div class="gl-bar"><input class="az-search gl-search" type="search" placeholder="%s" data-gl-search aria-label="%s">'
                '<div class="gl-letters" role="group" aria-label="A–Z">%s</div></div>'
                '<div class="chips gl-cats" role="group" aria-label="%s">%s</div>'
                '<div class="term-grid" data-gl-grid>%s</div>'
                '<p class="az-count" data-gl-count aria-live="polite">%s</p>'
                '<div class="az-empty" data-gl-empty hidden><h3>%s</h3><p>%s</p>'
                '<button type="button" class="btn btn-outline" data-gl-reset>%s</button></div>') % (
        esc(search_ph), esc(search_ph), "".join(letter_chips),
        esc(fam_l), "".join(cat_chips), "".join(items),
        esc(n_l), esc(empty_t), esc(empty_d), esc(reset_l))
    body += section(gl_t, gl_inner, cls="tight", sub=gl_s)
    return page(loc, "/resources/glossary", C.UI[loc]["footer"]["glossary"] + BRAND_TAIL[loc],
                "Cybersecurity glossary: Zero Trust, SASE, SSE, ZTNA, NGFW, WAF, EDR, XDR, SIEM, SOAR, CSPM, CNAPP and more." if loc == "en" else "Glossaire de la cybersécurité : Zero Trust, SASE, SSE, ZTNA, NGFW, WAF, EDR, XDR, SIEM, SOAR, CSPM, CNAPP et plus.",
                body, [("Resources" if loc == "en" else "Ressources", "/resources"), (C.UI[loc]["footer"]["glossary"], "/resources/glossary")])

def render_glossary_term(loc, g):
    """Chantier 111 — la page-terme quitte son état « sec » (1-3 interactions
    mesurées à l'audit) : bande de métadonnées (famille + copier la définition),
    sections ancrées pour le sommaire flottant v111.D, rail A→Z du glossaire
    complet, paginateur alphonumérique voisin, famille élargie, compteur de
    collection, JSON-LD DefinedTerm. Les infobulles de termes (111.I), la
    rétroaction (111.E) et le partage (111.C) s'appliquent en plus."""
    d = g[loc]; ui = C.UI[loc]
    import unicodedata as _ud
    def _skey(x):
        return _ud.normalize("NFKD", x[loc]["term"]).encode("ascii", "ignore").decode().lower()
    order = sorted(GLOSSARY, key=_skey)
    pos = order.index(g)
    prev_t = order[pos - 1] if pos > 0 else None
    next_t = order[pos + 1] if pos + 1 < len(order) else None
    def _init(t):
        c = _ud.normalize("NFKD", t[0]).encode("ascii", "ignore").decode().upper()
        return c if c else "#"
    letters = sorted(set(_init(x[loc]["term"]) for x in GLOSSARY))
    cur_letter = _init(d["term"])
    if loc == "fr":
        fam_l = "Famille"
        copy_def = "Copier la définition"
        copy_lnk = "Copier le lien du terme"
        a_z = "Le glossaire de A à Z"
        read_more = "Lire la définition complète"
        why_t = ui["sections"]["why_matters"]
        fam_more = "Dans la même famille"
        nav_l = "Termes voisins"
        stats_sub = "Le registre de référence, les deux langues."
        gloss_stats = [("termes", len(GLOSSARY)), ("familles", len(set(x[loc]["category"] for x in GLOSSARY))), ("langues", 2)]
        sfx = {"termes": " termes", "familles": " familles", "langues": " langues"}
    else:
        fam_l = "Family"
        copy_def = "Copy the definition"
        copy_lnk = "Copy this term's link"
        a_z = "The glossary, A to Z"
        read_more = "Read the full definition"
        why_t = ui["sections"]["why_matters"]
        fam_more = "In the same family"
        nav_l = "Neighbouring terms"
        stats_sub = "The reference register, in both languages."
        gloss_stats = [("terms", len(GLOSSARY)), ("families", len(set(x[loc]["category"] for x in GLOSSARY))), ("languages", 2)]
        sfx = {"terms": " terms", "families": " families", "languages": " languages"}
    body = hero(loc, "Glossary" if loc == "en" else "Glossaire",
                ui["sections"]["what_is"].format(t=d["term"]),
                "%s — %s" % (d["category"], cut(d["definition"], 110)),
                u(loc, "/resources/glossary"), ui["buttons"]["see_all_glossary"],
                u(loc, "/get-started"), ui["buttons"]["demo"],
                art=media_plate(GLX_IMG.get(g["en"]["category"], "cat-architecture.jpg"), loc=loc))

    # ---- bande de métadonnées : famille + copier définition + copier lien
    copy_val = esc("%s — %s" % (d["term"], d["definition"]))
    meta = ('<section class="section glx-meta"><div class="container">'
            '<div class="glx-meta-r">'
            '<span class="badge">%s</span>'
            '<button type="button" class="chip chip-btn" data-v111-copy-val="%s">%s</button>'
            '<button type="button" class="chip chip-btn" data-v111-copy-val="%s">%s</button>'
            '</div></div></section>') % (
        esc(d["category"]), copy_val, esc(copy_def),
        esc(T.D + "/" + loc + "/resources/glossary/" + g["slug"]), esc(copy_lnk))
    body += meta

    # ---- définition + pourquoi (ancrées : sommaire flottant v111)
    body += ('<section class="section prose-sec" id="definition"><div class="container"><div class="prose">'
            '<p class="glx-def">%s</p>'
            '<h2 id="why">%s</h2><p>%s</p></div></div></section>') % (
        esc(d["definition"]), esc(why_t), esc(d["why"]))

    # ---- famille élargie (même catégorie, hors terme courant)
    fam = [x for x in order if x[loc]["category"] == d["category"] and x["slug"] != g["slug"]][:4]
    if fam:
        rel_fam = [(u(loc, "/resources/glossary/" + x["slug"]), x[loc]["term"], x[loc]["category"]) for x in fam]
        body += section(fam_more, link_cards(rel_fam), cls="alt", idattr="family")

    # ---- termes liés (données curatées related)
    rel = [(u(loc, "/resources/glossary/" + GBY[r]["slug"]), GBY[r][loc]["term"], GBY[r][loc]["category"]) for r in g["related"] if r in GBY]
    if rel:
        body += section(ui["sections"]["related_terms"], link_cards(rel), idattr="related")

    if g["slug"] in BY:
        p = BY[g["slug"]]
        body += section(ui["sections"]["related_products"], link_cards([(u(loc, "/products/" + p["slug"]), p[loc]["title"], p[loc]["claim"])]), cls="alt", idattr="product")

    # ---- paginateur alphonumérique (voisins A→Z)
    def _pg(x, side):
        return ('<a class="glx-pg-%s" href="%s"><span class="glx-pg-k">%s</span>'
                '<span class="glx-pg-t">%s</span><span class="badge">%s</span></a>') % (
            side, u(loc, "/resources/glossary/" + x["slug"]),
            ("←" if side == "prev" else "→"), esc(x[loc]["term"]), esc(x[loc]["category"]))
    pg = ('<section class="section glx-nav" id="neighbors"><div class="container">'
          '<p class="eyebrow">%s</p><div class="glx-pg">%s%s</div></div></section>') % (
        esc(nav_l), (_pg(prev_t, "prev") if prev_t else ""),
        (_pg(next_t, "next") if next_t else ""))
    body += pg

    # ---- rail A→Z : lettres couvertes par le glossaire, la lettre courante active
    az = "".join(
        ('<a href="%s?letter=%s" class="glx-az-l%s" aria-label="%s">%s</a>' % (
            u(loc, "/resources/glossary"), l,
            " is-cur" if l == cur_letter else "", l, l))
        for l in letters)
    body += ('<section class="section glx-az" id="az"><div class="container">'
             '<p class="eyebrow">%s</p><div class="glx-az-r" role="group" aria-label="A–Z">%s</div>'
             '</div></section>') % (esc(a_z), az)

    # ---- compteur de collection
    stats_html = "".join(
        '<div class="stat"><b data-count="%d">0</b><span>%s%s</span></div>' % (
            n, esc(_k), esc(sfx.get(_k, ""))) for _k, n in gloss_stats)
    body += ('<section class="section glx-count"><div class="container">'
             '<div class="stats stats-bare">%s</div></div></section>') % stats_html

    # SEO : « Définition : » distingue la page glossaire de la page produit
    # homonyme (SIEM, SOAR) — plus de titres dupliqués même-locale.
    gloss_title = (("Definition: " if loc == "en" else "Définition : ") + d["term"] + BRAND_TAIL[loc])
    ld_term = {"@context": "https://schema.org", "@type": "DefinedTerm",
               "name": d["term"], "description": d["definition"],
               "inDefinedTermSet": T.page_url(loc, "/resources/glossary"),
               "url": T.page_url(loc, "/resources/glossary/" + g["slug"])}
    return page(loc, "/resources/glossary/" + g["slug"], gloss_title, cut(d["definition"] + " " + d["why"]),
                body, [("Resources" if loc == "en" else "Ressources", "/resources"), (C.UI[loc]["footer"]["glossary"], "/resources/glossary"), (d["term"], None)],
                ld=[json.dumps(ld_term, ensure_ascii=False)])



# ---------------------------------------------------------------------------
# Chantier 24 (Axe 2) : page /method — méthodologie d'intervention documentée.
# La crédibilité vient de la précision du processus : phases, livrables,
# règles d'autorisation, confidentialité. Aucune référence inventée.
def render_method(loc):
    ui = C.UI[loc]
    L = 0 if loc == "en" else 1
    if loc == "en":
        claim = ("How an engagement runs, from first session to improvement loop — "
                 "phases, deliverables, authorization rules and confidentiality, written down.")
        intro = ("This page documents the way Harch Security engagements operate. It is deliberately "
                 "specific: what happens in each phase, what you receive for each type of work, and the "
                 "rules that govern every action on your estate. If anything here is unclear, that is a "
                 "finding against this page — tell us.")
        ph_t = "The five phases of an engagement"
        ph_d = "Every engagement — assessment, test, managed service or incident — follows the same skeleton. Variations are in the deliverables, not in the rigor."
        dv_t = "What you receive, per type of work"
        dv_d = "Concrete deliverables for each engagement family: format, content and granularity. This is what a contract buys, line by line."
        au_t = "Authorization rules"
        au_d = "What we may do, when, and under whose approval. The framework a management team can hand to its risk committee."
        co_t = "Confidentiality"
        co_d = "What we see, what we keep, what we destroy — and how this site handles yours."
        dl_k = "You receive"
        dl_c = ":"
        ph_n = ["Phase %d" % (i + 1) for i in range(5)]
    else:
        claim = ("Comment se déroule un engagement, de la première session à la boucle d'amélioration — "
                 "phases, livrables, règles d'autorisation et confidentialité, par écrit.")
        intro = ("Cette page documente la manière dont les engagements Harch Security se déroulent. Elle est "
                 "volontairement précise : ce qui se passe à chaque phase, ce que vous recevez pour chaque type "
                 "de travail, et les règles qui gouvernent chaque action sur votre parc. Si quelque chose ici "
                 "est obscur, c'est un constat contre cette page — dites-le-nous.")
        ph_t = "Les cinq phases d'un engagement"
        ph_d = "Tout engagement — évaluation, test, service géré ou incident — suit le même squelette. Les variations sont dans les livrables, pas dans la rigueur."
        dv_t = "Ce que vous recevez, par type de travail"
        dv_d = "Des livrables concrets pour chaque famille d'engagement : format, contenu et granularité. C'est ce qu'un contrat achète, ligne par ligne."
        au_t = "Règles d'autorisation"
        au_d = "Ce que nous pouvons faire, quand, et sous l'approbation de qui. Le cadre qu'une direction peut remettre à son comité des risques."
        co_t = "Confidentialité"
        co_d = "Ce que nous voyons, ce que nous gardons, ce que nous détruisons — et la façon dont ce site traite les vôtres."
        dl_k = "Vous recevez"
        dl_c = " :"
        ph_n = ["Phase %d" % (i + 1) for i in range(5)]

    body = hero(loc, ("Method" if loc == "en" else "Méthode"),
                ("How we work, written down" if loc == "en" else "Notre manière de travailler, par écrit"),
                claim, u(loc, "/contact"), ui["buttons"]["contact"],
                u(loc, "/services"), ui["buttons"]["see_all_services"], scene="terra")
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(intro)

    # --- phases : liste numérotée avec livrable par phase
    ph_html = []
    for i, (key, titles, descs, out) in enumerate(METHOD.PHASES):
        ph_html.append(
            '<article class="m-phase"><div class="m-phase-k">%s</div>'
            '<div class="m-phase-b"><h3>%s</h3><p>%s</p>'
            '<p class="m-phase-out"><b>%s%s</b> %s</p></div></article>'
            % (esc(ph_n[i]), esc(titles[L]), esc(descs[L]), esc(dl_k), esc(dl_c), esc(out[L])))
    body += section(ph_t, '<div class="m-phases">%s</div>' % "".join(ph_html), sub=ph_d)

    # --- livrables par famille : cartes avec 3 livrables détaillés chacun
    dv_html = []
    for row in METHOD.DELIVERABLES:
        fam = row[1]
        cells = "".join(
            '<article class="m-deliv"><h4>%s</h4><p>%s</p><p class="m-deliv-f">%s</p></article>'
            % (esc(t[L]), esc(d[L]), esc(f[L])) for t, d, f in row[2:])
        dv_html.append(
            '<div class="m-deliv-fam"><h3>%s</h3><div class="m-deliv-grid">%s</div></div>'
            % (esc(fam[L]), cells))
    body += section(dv_t, "".join(dv_html), cls="alt", sub=dv_d)

    # --- règles d'autorisation
    au_html = "".join(
        '<article class="card"><h3>%s</h3><p>%s</p></article>' % (esc(t[L]), esc(d[L]))
        for _k, t, d in METHOD.AUTH_RULES)
    body += section(au_t, '<div class="grid cards">%s</div>' % au_html, sub=au_d)
    # CHANTIER 87 — le registre de preuve SUR la page méthode : les batteries
    # rejouables (commandes réelles, résultats réels) + la porte /proof. La
    # crédibilité devient cliquable, pas déclarée.
    if loc == "fr":
        pr_t = "Vérifiez, ne croyez pas"
        pr_s = "les batteries sont rejouables — commandes et résultats, ici"
        rows = [
            ("python3 site/src/harch/build_v4.py", "le site régénère — 330 pages EN/FR, zéro CMS"),
            ("bash scripts/test_build.sh", "parité statique, sitemap, 13/13 URLs"),
            ("python3 scripts/e2e_chantier30.py", "109 vérifications E2E sur le site servi"),
        ]
        pr_b = "Ouvrir le dossier de preuve"
    else:
        pr_t = "Verify, don't take our word"
        pr_s = "the batteries replay — commands and results, right here"
        rows = [
            ("python3 site/src/harch/build_v4.py", "the site regenerates — 330 pages EN/FR, zero CMS"),
            ("bash scripts/test_build.sh", "static parity, sitemap, 13/13 URLs"),
            ("python3 scripts/e2e_chantier30.py", "109 E2E checks on the served site"),
        ]
        pr_b = "Open the proof dossier"
    pr_tbl = ('<table class="v26-ledger"><tbody>%s</tbody></table>') % "".join(
        '<tr><td><code>%s</code></td><td>%s</td></tr>' % (esc(c), esc(d)) for c, d in rows)
    pr_html = ('%s<a class="btn btn-primary" href="%s"><span>%s</span>'
               '<span aria-hidden="true">↗</span></a>') % (
        pr_tbl, u(loc, "/proof"), esc(pr_b))
    body += section(pr_t, pr_html, sub=pr_s, cls="alt")

    # --- confidentialité
    co_html = "".join(
        '<article class="card"><h3>%s</h3><p>%s</p></article>' % (esc(t[L]), esc(d[L]))
        for _k, t, d in METHOD.CONFIDENTIALITY)
    body += section(co_t, '<div class="grid cards">%s</div>' % co_html, cls="alt", sub=co_d)

    return page(loc, "/method",
                ("Method — how engagements run | Harch Security" if loc == "en"
                 else "Méthode — comment se déroulent les engagements | Harch Security"),
                cut(claim + " Phases, deliverables, authorization and confidentiality, documented." if loc == "en"
                    else claim + " Phases, livrables, autorisation et confidentialité, documentés."),
                body, [("Method" if loc == "en" else "Méthode", None)])

def render_partners_hub(loc):
    ui = C.UI[loc]
    # Chantier 24 (Axe 1) : CTA adapté à l'intention — un partenaire n'est pas
    # un client ; le sujet « Partenariat » est présélectionné via ?topic=.
    if loc == "fr":
        _p_cta = "Devenir partenaire"
    else:
        _p_cta = "Become a partner"
    body = hero(loc, "Partners", C.UI[loc]["nav"]["partners"],
                "Three ways to build on Harch capability: operate, integrate, distribute." if loc == "en" else "Trois façons de bâtir sur la capacité Harch : opérer, intégrer, distribuer.",
                u(loc, "/contact") + "?topic=partner", _p_cta, u(loc, "/products"), ui["buttons"]["explore"], film="4377018")
    lc = [(u(loc, "/partners/" + p["slug"]), p[loc]["title"], p[loc]["claim"]) for p in M.PARTNERS]
    body += section("Partner programs" if loc == "en" else "Programmes partenaires", link_cards(lc))
    return page(loc, "/partners", C.UI[loc]["nav"]["partners"] + BRAND_TAIL[loc],
                "Harch Security partner programs: MSSP delivery, technology alliances, resellers and distributors." if loc == "en" else "Programmes partenaires Harch Security : delivery MSSP, alliances technologiques, revendeurs et distributeurs.",
                body, [("Partners", "/partners")] if loc == "en" else [("Partenaires", "/partners")])

def render_partner(loc, p):
    """Chantier 111 — la page partenaire complète son kit : déroulé du
    partenariat en 4 étapes, FAQ du programme (réponses tirées des données
    du programme), croisement vers les autres programmes. Le kit universel
    v111 (sommaire, partage, rétroaction, infobulles) s'ajoute par-dessus."""
    d = p[loc]; ui = C.UI[loc]
    if loc == "fr":
        _pd_cta = "Discuter du programme"
        st_t = "Comment ça se met en place"
        st_d = "Quatre étapes, de la candidature à l'exploitation conjointe."
        st = [("01", "Candidature", "Un message via le formulaire (sujet Partenariat) décrit votre activité et vos clients types — le tri se fait sur le fit, pas sur la taille."),
              ("02", "Revue de correspondance", "Un échange direct sur ce que vous délivrez et ce que la pile Harch exige — quand ce n'est pas le bon moment, nous le disons."),
              ("03", "Enablement", "Les contenus, modèles et appuis du programme : profondeur produit pour l'équipe de delivery, gabarits prêts à l'emploi."),
              ("04", "Exploitation conjointe", "Premiers engagements accompagnés, puis remise des clés — la qualité reste mesurée, pas déclarée.")]
        faq_t = "Questions sur le programme"
        fq = [
          ("Comment démarre-t-on ?", "Par le formulaire de contact, sujet « Partenariat » — ou directement par e-mail. Premier échange : ce que vous délivrez, ce que la pile exige, et si les deux se correspondent."),
          ("Que couvre l'enablement technique ?", d["points"][2][1]),
          ("Où se situe l'économie du programme ?", d["points"][3][1]),
        ]
        cross_t = "Les autres programmes"
        cross_s = "Opérer, intégrer, distribuer — les trois façons de bâtir sur Harch."
    else:
        _pd_cta = "Discuss the program"
        st_t = "How it gets set up"
        st_d = "Four steps, from application to joint operation."
        st = [("01", "Application", "One message through the form (topic: Partnership) describing your practice and typical clients — fit is the filter, not size."),
              ("02", "Fit review", "A direct exchange on what you deliver and what the Harch stack requires — if the timing is wrong, we say so."),
              ("03", "Enablement", "The program's content, templates and support: product depth for the delivery team, ready-to-use patterns."),
              ("04", "Joint operation", "First engagements are accompanied, then the keys are handed over — quality stays measured, not asserted.")]
        faq_t = "Program questions"
        fq = [
          ("How do we start?", "Through the contact form, topic « Partnership » — or directly by email. First exchange: what you deliver, what the stack requires, and whether the two match."),
          ("What does technical enablement cover?", d["points"][2][1]),
          ("Where do the economics sit?", d["points"][3][1]),
        ]
        cross_t = "The other programs"
        cross_s = "Operate, integrate, distribute — three ways to build on Harch."
    body = hero(loc, "Partners", d["title"], d["claim"], u(loc, "/contact") + "?topic=partner", _pd_cta, u(loc, "/partners"), C.UI[loc]["nav"]["partners"], film="4377018")
    body += '<section class="section prose-sec" id="overview"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    body += section("Program" if loc == "en" else "Programme", cards(d["points"]), idattr="program")
    st_html = "".join('<article class="card st-card"><span class="st-k">%s</span><h3>%s</h3><p>%s</p></article>' % (esc(k), esc(t), esc(x)) for k, t, x in st)
    body += section(st_t, '<div class="grid cards cards-2">%s</div>' % st_html, sub=st_d, cls="alt", idattr="steps")
    body += section(faq_t, faq(fq), idattr="faq")
    others = [(u(loc, "/partners/" + o["slug"]), o[loc]["title"], o[loc]["claim"]) for o in M.PARTNERS if o["slug"] != p["slug"]]
    if others:
        body += section(cross_t, link_cards(others), cls="alt", sub=cross_s, idattr="cross")
    return page(loc, "/partners/" + p["slug"], d["title"] + BRAND_TAIL[loc], cut(d["claim"] + " " + d["intro"]),
                body, [("Partners" if loc == "en" else "Partenaires", "/partners"), (d["title"], None)])

def contact_form(loc, d):
    """Working contact form: two-step intake, server-side submission to
    /api/lead (chantier 37), mailto as explicit second-recourse path.
    Chantier 51 suite : le panneau de succès dit la vérité sur CHAQUE chemin —
    reçu serveur (par défaut) ou message préparé via messagerie (recours)."""
    mail = C.SITE["email"]
    ind_titles = [(i["slug"], i[loc]["title"]) for i in INDUSTRIES]
    if loc == "fr":
        h = "Écrivez-nous"
        lead = d["form_note"]
        f_name = "Nom complet"; f_mail = "E-mail professionnel"; f_co = "Entreprise"
        f_sec = "Secteur"; f_top = "Sujet"; f_msg = "Message"
        sec_def = "Choisir un secteur"; top_def = "Choisir un sujet"
        topics = [("demo", "Demande de démo"), ("audit", "Audit et conseil"),
                  ("incident", "Incident en cours"), ("partner", "Partenariat"), ("other", "Autre")]
        consent = "J'accepte que ces informations soient utilisées pour me répondre, conformément à la <a href='/fr/privacy'>politique de confidentialité</a>."
        send = "Envoyer le message"
        next_b = "Continuer"
        back_b = "Retour"
        step1_l = "Votre contexte"
        step2_l = "Votre message"
        step3_l = "Récapitulatif avant envoi"
        note = "Votre demande est transmise à Harch directement (sans client mail) — une confirmation avec votre référence de suivi s'affiche ici."
        # Chantier 51 suite : un panneau de succès par chemin, honnête sur chacun.
        ok_t = "Demande reçue"
        ok_d = "Votre demande a rejoint notre file de réponse — un membre de l'équipe répond sous un jour ouvré. Conservez la référence ci-dessous."
        ok_fb_t = "Message préparé"
        ok_fb_d = "Votre messagerie s'ouvre avec le message prérempli. Si rien ne se passe :"
        ok_mail = "Écrire directement"
        ok_t_fallback = ok_fb_t  # alias lisible côté rendu statique (recours sans JS)
        ok_d_fallback = ok_fb_d
        ok_open = ok_mail
        ok_copy = "Copier l'adresse"; copied = "Adresse copiée"
        e_req = "Champ obligatoire"; e_mail = "Adresse e-mail invalide"; e_msg = "Quelques mots de contexte (20 caractères minimum)"
        ph_name = "Prénom et nom"; ph_mail = "prenom.nom@entreprise.com"; ph_co = "Nom de l'entreprise"; ph_msg = "Votre environnement, vos priorités, votre échéance…"
        # Axe 1 (chantier 24) : qualification + anti-spam + référence de suivi
        f_size = "Taille de l'équipe à sécuriser"
        size_opts = [("1-49", "1 à 49 personnes"), ("50-249", "50 à 249"), ("250-999", "250 à 999"), ("1000+", "1 000 et plus"), ("unknown", "Je ne sais pas encore")]
        f_when = "Votre échéance"
        when_opts = [("now", "Incident en cours / sous 48 h"), ("month", "Sous 1 à 3 mois"), ("quarter", "Ce trimestre / semestre"), ("explore", "En exploration, pas de date")]
        hp_label = "Ne pas remplir ce champ (protection anti-spam)"
        ref_t = "Référence de suivi"
        ref_d = "Conservez cette référence et citez-la dans vos échanges avec nous : elle relie votre demande à votre contexte, sans compte ni donnée stockée."
    else:
        h = "Write to us"
        lead = d["form_note"]
        f_name = "Full name"; f_mail = "Work email"; f_co = "Company"
        f_sec = "Sector"; f_top = "Topic"; f_msg = "Message"
        sec_def = "Pick a sector"; top_def = "Pick a topic"
        topics = [("demo", "Demo request"), ("audit", "Audit and advisory"),
                  ("incident", "Live incident"), ("partner", "Partnership"), ("other", "Other")]
        consent = "I agree that this information may be used to reply to me, as described in the <a href='/en/privacy'>privacy policy</a>."
        send = "Send the message"
        next_b = "Continue"
        back_b = "Back"
        step1_l = "Your context"
        step2_l = "Your message"
        step3_l = "Review before sending"
        note = "Your request is submitted to Harch directly (no mail client needed) — a confirmation with your tracking reference appears here."
        # Chantier 51 suite : one success panel per path, honest on each.
        ok_t = "Request received"
        ok_d = "Your request reached our response queue — a member of the team replies within one business day. Keep the tracking reference below."
        ok_fb_t = "Message prepared"
        ok_fb_d = "Your mail client is opening with the message pre-filled. If nothing happens:"
        ok_mail = "Email us directly"
        ok_t_fallback = ok_fb_t  # readable alias for the static (no-JS recourse) render
        ok_d_fallback = ok_fb_d
        ok_open = ok_mail
        ok_copy = "Copy the address"; copied = "Address copied"
        e_req = "This field is required"; e_mail = "Invalid email address"; e_msg = "A few words of context (20 characters minimum)"
        ph_name = "First and last name"; ph_mail = "first.last@company.com"; ph_co = "Company name"; ph_msg = "Your environment, your priorities, your timeline…"
        # Axe 1 (chantier 24) : qualification + anti-spam + référence de suivi
        f_size = "Team size to secure"
        size_opts = [("1-49", "1 to 49 people"), ("50-249", "50 to 249"), ("250-999", "250 to 999"), ("1000+", "1,000 and more"), ("unknown", "Not sure yet")]
        f_when = "Your timeline"
        when_opts = [("now", "Live incident / within 48 hours"), ("month", "Within 1 to 3 months"), ("quarter", "This quarter / semester"), ("explore", "Exploring, no date yet")]
        hp_label = "Leave this field empty (spam protection)"
        ref_t = "Tracking reference"
        ref_d = "Keep this reference and quote it in your exchanges with us: it ties your request to its context, with no account and no stored data."
    opts = "".join('<option value="%s">%s</option>' % (esc(s), esc(t)) for s, t in ind_titles)
    size_o = "".join('<option value="%s">%s</option>' % (esc(v), esc(t)) for v, t in size_opts)
    when_o = "".join('<option value="%s">%s</option>' % (esc(v), esc(t)) for v, t in when_opts)
    tops = "".join('<option value="%s">%s</option>' % (v, esc(t)) for v, t in topics)  # les 5 options, plus de split hack
    if loc == "fr":
        _lsize, _lwhen, _lref = "Taille d'équipe", "Échéance", "Référence"
    else:
        _lsize, _lwhen, _lref = "Team size", "Timeline", "Reference"
    # CHANTIER 88 — libellés du récapitulatif + étiquettes de champs
    if loc == "fr":
        _rev = "Relire avant d'envoyer"; _rcl = "Vous êtes sur le point d'envoyer :"
        _lname = "Nom"; _lmail = "E-mail"; _lco = "Entreprise"; _lsec = "Secteur"
        _ltopic = "Sujet"; _lmsg = "Message"
    else:
        _rev = "Review before sending"; _rcl = "You are about to send:"
        _lname = "Name"; _lmail = "Email"; _lco = "Company"; _lsec = "Sector"
        _ltopic = "Topic"; _lmsg = "Message"
    strings = json.dumps({"mail": mail, "req": e_req, "mailbad": e_mail, "msgshort": e_msg,
                           "copied": copied, "topics": dict(topics),
                           "sending": ("Envoi…" if loc == "fr" else "Sending…"),
                           "send": send, "next": next_b, "review": _rev,
                           "recap_h": _rcl,
                           "lname": _lname, "lmail": _lmail, "lco": _lco, "lsec": _lsec,
                           "ltopic": _ltopic, "lmsg": _lmsg,
                           "lsize": _lsize, "lwhen": _lwhen, "lref": _lref,
                           # chantier 51 suite : textes par chemin de succès
                           "ok_srv_t": ok_t, "ok_srv_d": ok_d,
                           "ok_fb_t": ok_fb_t, "ok_fb_d": ok_fb_d,
                           "ok_mail": ok_mail}, ensure_ascii=False)
    return ('<section class="section" id="contact-form-sec"><div class="container">'
            '<div class="cform-head"><h2>%s</h2><p class="lede">%s</p></div>'
            '<form class="cform" data-contact-form data-step="1" novalidate>'
            '<ol class="cform-progress" data-cform-progress>'
            '<li class="is-on"><b>1.</b><span>%s</span><i></i></li>'
            '<li><b>2.</b><span>%s</span><i></i></li>'
            '<li><b>3.</b><span>%s</span><i></i></li></ol>'
            '<div class="cform-step" data-step="1">'
            '<div class="cform-grid">'
            '<div class="field"><label for="cf-name">%s <b aria-hidden="true">*</b></label>'
            '<input id="cf-name" name="name" type="text" autocomplete="name" required placeholder="%s">'
            '<p class="ferr" data-err></p></div>'
            '<div class="field"><label for="cf-mail">%s <b aria-hidden="true">*</b></label>'
            '<input id="cf-mail" name="email" type="email" autocomplete="email" required placeholder="%s">'
            '<p class="ferr" data-err></p></div>'
            '<div class="field"><label for="cf-co">%s</label>'
            '<input id="cf-co" name="company" type="text" autocomplete="organization" placeholder="%s">'
            '<p class="ferr" data-err></p></div>'
            '<div class="field"><label for="cf-sec">%s</label>'
            '<select id="cf-sec" name="sector"><option value="">%s</option>%s</select>'
            '<p class="ferr" data-err></p></div>'
            '<div class="field"><label for="cf-size">%s</label>'
            '<select id="cf-size" name="teamsize">%s</select>'
            '<p class="ferr" data-err></p></div>'
            '<div class="field"><label for="cf-when">%s</label>'
            '<select id="cf-when" name="timeline">%s</select>'
            '<p class="ferr" data-err></p></div>'
            '<div class="field cform-span"><label for="cf-top">%s</label>'
            '<select id="cf-top" name="topic">%s</select>'
            '<p class="ferr" data-err></p></div>'
            '</div>'
            # honeypot anti-spam : hors écran, tabindex -1, autocomplete off —
            # un robot le remplit, un humain ne le voit jamais
            '<div class="hp-field" aria-hidden="true"><label for="cf-city">%s</label>'
            '<input id="cf-city" name="city" type="text" tabindex="-1" autocomplete="off"></div>'
            '</div>'
            '<div class="cform-step" data-step="2" hidden>'
            '<div class="cform-grid">'
            '<div class="field cform-span"><label for="cf-msg">%s <b aria-hidden="true">*</b></label>'
            '<textarea id="cf-msg" name="message" rows="6" required minlength="20" placeholder="%s"></textarea>'
            '<p class="ferr" data-err></p></div>'
            '<div class="field cform-span cform-consent">'
            '<input type="checkbox" id="cf-ok" name="consent" required>'
            '<label for="cf-ok">%s <b aria-hidden="true">*</b></label>'
            '<p class="ferr" data-err></p></div>'
            '</div></div>'
            # CHANTIER 88 — la 3e étape : le récapitulatif avant l'envoi
            # (l'engagement se conclut comme il se déroule : relu, par écrit).
            '<div class="cform-step" data-step="3" hidden>'
            '<div class="cform-recap" data-cform-recap tabindex="0" aria-live="polite"></div>'
            '</div>'
            '<div class="cform-foot">'
            '<button type="button" class="btn btn-ghost" data-cform-back hidden><span>%s</span></button>'
            # v25 (chantier 84) : « Send » = l'ACIDE unique de la page contact
            # (la conversion de l'écran — v25-pages.json /en/contact).
            '<button type="submit" class="btn btn-acid btn-lg" data-cform-submit aria-label="%s"><span>%s</span></button>'
            '<p class="cform-note">%s</p>'
            '</div>'
            '</form>'
            '<div class="cform-ok" data-form-ok hidden>'
            '<span class="cform-ok-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg></span>'
            '<h3 data-cform-ok-t>%s</h3><p data-cform-ok-d>%s</p>'
            '<p class="cform-srvnote" data-cform-note hidden></p>'
            '<p class="cform-ref"><span class="cform-ref-k">%s</span> <code class="cform-ref-v" data-cform-ref>—</code></p>'
            '<p class="cform-ref-d">%s</p>'
            '<div class="cform-ok-acts">'
            '<a class="btn btn-primary" data-mailto href="mailto:%s">%s</a>'
            '<button type="button" class="btn btn-outline" data-copy>%s</button>'
            '</div></div>'
            '<script type="application/json" data-cform-strings>%s</script>'
            '</div></section>') % (
        esc(h), esc(lead),
        esc(step1_l), esc(step2_l), esc(step3_l),
        esc(f_name), esc(ph_name),
        esc(f_mail), esc(ph_mail),
        esc(f_co), esc(ph_co),
        esc(f_sec), esc(sec_def), opts,
        esc(f_size), size_o,
        esc(f_when), when_o,
        esc(f_top), tops,
        esc(hp_label),
        esc(f_msg), esc(ph_msg),
        consent,  # contient un lien HTML vers la politique de confidentialité
        esc(back_b),
        # B3 (chantier 70) : nom accessible explicite — le bouton annonce l'envoi
        # du message, quel que soit l'état de son libellé visible
        ("Envoyer le message de contact" if loc == "fr" else "Send the contact message"),
        esc(next_b), esc(note),
        esc(ok_t), esc(ok_d), esc(ref_t), esc(ref_d), esc(mail), esc(ok_open), esc(ok_copy),
        strings)


def _company_body(loc, key):
    d = M.COMPANY[key][loc]; ui = C.UI[loc]
    film_by_key = {"about": "4377018", "careers": "18382358", "newsroom": "38779108", "contact": "19217898"}
    # CHANTIER 112 — les pages entreprises ne sont plus sèches : une vraie
    # photo (Commons, licence libre) incrustée via media-plate au hero.
    _art_key = {"about": "company-about.jpg", "careers": "careers-hero.jpg"}.get(key)
    _art = media_plate(_art_key, ratio="8/4.6", loc=loc) if _art_key else None
    # CHANTIER 115 — le premier écran d'argent : la page contact (point de
    # conversion terminal du parcours d'argent) reçoit la même ligne de
    # preuve que /pricing et /demo — l'audit VLM du parcours : « hero very
    # sparse, no visible trust signal » ; la preuve existe (SLA « réponse
    # sous 1 jour ouvré », absence de traceurs) mais vivait sous le repli.
    _proof = None
    if key == "contact":
        _proof = (["Reply within 1 business day", "No trackers, no third parties", "EN / FR"]
                  if loc == "en" else
                  ["Réponse sous 1 jour ouvré", "Ni traceurs ni tiers", "EN / FR"])
    body = hero(loc, "Company" if loc == "en" else "Entreprise", d["title"], d["intro"],
                u(loc, "/contact"), ui["buttons"]["contact"], u(loc, "/get-started"), ui["topbar"]["get_started"], film=film_by_key.get(key), art=_art, proof=_proof)
    if "body" in d:
        blocks = "".join('<div class="prose"><h2>%s</h2><p>%s</p></div>' % (esc(t), esc(x)) for t, x in d["body"])
        body += '<section class="section prose-sec"><div class="container">%s</div></section>' % blocks
    if "values" in d:
        if key == "about":
            # reference signature: sticky light cards, numbered, on dark page
            if loc == "fr":
                kick = "Quatre principes"
                stack = [
                 ("01", "Le spécifique plutôt que le générique",
                  "Des recommandations liées au parc réel du client, pas aux moyennes du secteur. "
                  "Nous partons des expositions réelles de l'organisation — secteur, parc, maturité — "
                  "et séquençons les contrôles par risque réduit par unité d'effort, pas par catalogue de produits."),
                 ("02", "La preuve plutôt que l'affirmation",
                  "Des programmes mesurés : couverture cartographiée, délai de réponse connu, progression suivie. "
                  "Nous ne promettons jamais ce qui ne peut pas se vérifier."),
                 ("03", "L'architecture plutôt que l'accumulation",
                  "Des contrôles choisis pour leur coopération, pas pour leur démo isolée. "
                  "Sept domaines, un programme : chacun renforce les autres au lieu d'empiler de la complexité."),
                 ("04", "Bilingue par conception",
                  "Anglais et français traités en langues d'exploitation de première classe. "
                  "Documentation, site et services délivrés en parité complète EN/FR : "
                  "les programmes de sécurité ne perdent pas de fidélité en traduction."),
                ]
            else:
                kick = "Four principles"
                stack = [
                 ("01", "Specificity over generality",
                  "Recommendations tied to the client's actual estate, not industry averages. "
                  "We start from the organization's actual exposures — sector, estate, maturity — "
                  "and sequence controls by risk reduced per unit of effort, not by product catalog."),
                 ("02", "Evidence over assertion",
                  "Programs measured: coverage mapped, response time known, improvement tracked. "
                  "Never promising what cannot be verified."),
                 ("03", "Architecture over accumulation",
                  "Controls chosen for how they work together, not how they demo apart. "
                  "Seven domains, one program: each reinforces the others instead of stacking into complexity."),
                 ("04", "Bilingual by design",
                  "English and French treated as first-class operating languages. "
                  "Documentation, site and services delivered with full EN/FR parity — "
                  "security programs do not lose fidelity in translation."),
                ]
            body += T.principles_stack(loc, stack, kick)
            # CHANTIER 88 (WALL 3) — la timeline des chantiers : comment le
            # programme est devenu ce qu'il est, étape vérifiable par étape
            # (faits du dépôt : dates et livrables réels des commits signés).
            if loc == "fr":
                tl_k = "Comment le programme s'est construit"
                tl_s = "Chaque étape est un chantier clos — commit signé, batteries vertes, production vérifiée."
                tl = [
                    ("77", "Discovery Infrastructure", "Déc. 2026", "La base factuelle du programme naît : inventaire, dépendances, preuves d'exécution."),
                    ("78", "Intelligence cryptographique", "Déc. 2026", "Le CBOM : 87 actifs répertoriés, relations prouvées, angles morts hérités nommés."),
                    ("79", "Assessment", "Déc. 2026", "L'exposition évaluée par classes — l'instrument devient mesurable."),
                    ("80", "Migration multi-sauts", "Déc. 2026", "41 paires, 173 chemins explicites : l'ordre d'exécution démontré."),
                    ("81", "Orchestration gouvernée", "Déc. 2026", "Approbations humaines traçables, dérive détectée, ré-approbation rejouée."),
                    ("82", "Gouvernance & intégrité continue", "Déc. 2026", "Sept portes obligatoires, batterie rejouable de bout en bout."),
                    ("83–84", "Design v25 puis site en production", "Déc. 2026", "Le design system « Parcours » puis le site public reconstruit et servi."),
                    ("85", "Modules interactifs", "Déc. 2026", "M1–M4 : les artefacts épinglés deviennent manipulables sur le site."),
                    ("86", "Application frontend", "Déc. 2026", "L'interface opérationnelle du laboratoire, sur le moteur réel."),
                    ("87", "Reconstruction totale", "Déc. 2026", "La couche v26 : terminal vivant, faits vérifiables, dossier /proof."),
                    ("88", "Reconstruction complète des familles", "Déc. 2026", "La direction devient omniprésente : chaque famille reçoit ses instruments."),
                ]
            else:
                tl_k = "How the program was built"
                tl_s = "Every step is a closed chantier — signed commit, green batteries, verified production."
                tl = [
                    ("77", "Discovery Infrastructure", "Dec 2026", "The program's factual base is born: inventory, dependencies, execution proof."),
                    ("78", "Cryptographic intelligence", "Dec 2026", "The CBOM: 87 assets inventoried, relations proven, inherited blind spots named."),
                    ("79", "Assessment", "Dec 2026", "Exposure evaluated by classes — the instrument becomes measurable."),
                    ("80", "Multi-hop migration", "Dec 2026", "41 pairs, 173 explicit paths: the execution order demonstrated."),
                    ("81", "Governed orchestration", "Dec 2026", "Traceable human approvals, drift detected, re-approval replayed."),
                    ("82", "Governance & continuous integrity", "Dec 2026", "Seven mandatory gates, an end-to-end replayable battery."),
                    ("83–84", "Design v25, then the site live", "Dec 2026", "The « Parcours » design system, then the public site rebuilt and served."),
                    ("85", "Interactive modules", "Dec 2026", "M1–M4: the pinned artifacts become manipulable on the site."),
                    ("86", "Application frontend", "Dec 2026", "The lab's operational interface, on the real engine."),
                    ("87", "Total reconstruction", "Dec 2026", "The v26 layer: living terminal, verifiable facts, the /proof dossier."),
                    ("88", "Complete family reconstruction", "Dec 2026", "The direction becomes everywhere: every family receives its instruments."),
                ]
            body += section(tl_k, V88.chron_timeline(loc, tl), cls="alt", sub=tl_s)
        else:
            body += section("Principles" if loc == "en" else "Principes", cards(d["values"]), cls="alt")
    if "points" in d:
        body += section("Details" if loc == "en" else "Détails", cards(d["points"]))
    if key == "newsroom":
        if loc == "fr":
            notes_t = "Dernières notes"
            notes_s = "En attendant les annonces officielles : nos notes éducatives, publiées quand elles sont prêtes."
        else:
            notes_t = "Latest notes"
            notes_s = "While official announcements are pending: our educational notes, published when they are ready."
        import site_data_sections as _SEC
        posts = [(u(loc, "/blog/" + p["slug"]), p[loc]["title"], p[loc]["claim"]) for p in _SEC.POSTS]
        body += section(notes_t, link_cards(posts), cls="alt", sub=notes_s)
    if key == "careers":
        # Chantier 111 — carrières quitte son bloc sec : les disciplines en
        # accordéon cliquable, le processus de candidature en 3 étapes, une
        # FAQ honnête (aucun poste publié — et ça se dit), contact direct.
        if loc == "fr":
            roles_t = "Postes ouverts"
            roles_d = "Aucun poste publié pour l'instant — nous recrutons avec discernement, rôle par rôle. Écrivez-nous : les candidatures spontanées sérieuses reçoivent une réponse."
            roles_cta = "Écrire à l'équipe"
            disc_t = "Nos terrains de recrutement"
            disc_s = "Les disciplines où le jugement fait la différence — ouvrez celle qui vous ressemble."
            app_t = "Postuler, concrètement"
            app_s = "Trois gestes — pas de tunnel de candidature."
            app = [("01", "Le travail dont vous êtes fier", "Un e-mail avec ce que vous avez réellement construit, écrit ou opéré — pas une liste de mots-clés."),
                   ("02", "La réponse", "Chaque candidature sérieuse reçoit une réponse, écrite par un membre de l'équipe, en français ou en anglais."),
                   ("03", "L'échange", "Un entretien de travail sur un cas réel — on raisonne ensemble, pas un QCM de filtrage.")]
            fq = [("Qu'embauchez-vous vraiment ?", d["points"][0][1]),
                  ("À quoi ressemble le quotidien ?", d["points"][1][1]),
                  ("Quelles sont les disciplines ?", d["points"][2][1])]
            faq_t = "Questions de candidature"
        else:
            roles_t = "Open roles"
            roles_d = "No published roles yet — we hire deliberately, role by role. Write to us: serious spontaneous applications get an answer."
            roles_cta = "Write to the team"
            disc_t = "Where we hire"
            disc_s = "The disciplines where judgment makes the difference — open the one that looks like you."
            app_t = "Applying, concretely"
            app_s = "Three moves — no application tunnel."
            app = [("01", "The work you are proud of", "One email with what you actually built, wrote or operated — not a keyword list."),
                   ("02", "The reply", "Every serious application gets an answer, written by a team member, in English or French."),
                   ("03", "The exchange", "A working interview on a real case — we reason together, no screening quiz.")]
            fq = [("What do you actually hire for?", d["points"][0][1]),
                  ("What does the day-to-day look like?", d["points"][1][1]),
                  ("Which disciplines?", d["points"][2][1])]
            faq_t = "Candidate questions"
        body += ('<section class="section" id="open-roles"><div class="container">'
                 '<div class="dd-grid"><article class="dd-card"><h3>%s</h3>'
                 '<p>%s</p>'
                 '<a class="btn btn-primary" href="mailto:%s"><span>%s</span></a></article></div></div></section>') % (
            esc(roles_t), esc(roles_d), C.SITE["email"], esc(roles_cta))
        # disciplines en accordéon <details> (le JS existant ferme les sœurs)
        disc_html = "".join(
            '<details class="dd-disc"><summary><span class="dd-disc-k">%02d</span>%s</summary><p>%s</p></details>'
            % (i + 1, esc(t), esc(x)) for i, (t, x) in enumerate(d["points"]))
        body += section(disc_t, disc_html, sub=disc_s, cls="alt", idattr="disciplines")
        app_html = "".join('<article class="card st-card"><span class="st-k">%s</span><h3>%s</h3><p>%s</p></article>'
                           % (esc(k), esc(t), esc(x)) for k, t, x in app)
        body += section(app_t, '<div class="grid cards cards-2">%s</div>' % app_html, sub=app_s, idattr="apply")
        body += section(faq_t, faq(fq), cls="alt", idattr="faq")
    if "apply" in d:
        body += '<section class="section alt"><div class="container"><div class="prose"><p><strong>%s</strong> — <a class="text-link" href="mailto:%s">%s</a></p></div></div></section>' % (
            esc(d["apply"]), C.SITE["email"], C.SITE["email"])
    if key == "contact":
        modes = cards(d["modes"], cls="grid cards cards-2")
        # Chantier 24 (Axe 1) : chaque canal a son action pré-routée — le
        # visiteur n'a plus à reformuler son intention dans le formulaire.
        if loc == "fr":
            _route_l = "Aller directement au bon sujet :"
            _r1 = "Demande commerciale"
            _r2 = "Incident en cours"
            _r3 = "Partenariat"
            _r4 = "Audit et conseil"
        else:
            _route_l = "Go straight to the right topic:"
            _r1 = "Commercial enquiry"
            _r2 = "Live incident"
            _r3 = "Partnership"
            _r4 = "Audit and advisory"
        body += section("Channels" if loc == "en" else "Canaux",
                        modes + ('<div class="topic-routes"><p class="topic-routes-l">%s</p>'
                                 '<a class="chip-route" href="?topic=demo">%s</a>'
                                 '<a class="chip-route" href="?topic=incident">%s</a>'
                                 '<a class="chip-route" href="?topic=partner">%s</a>'
                                 '<a class="chip-route" href="?topic=audit">%s</a>'
                                 '</div>') % (esc(_route_l), esc(_r1), esc(_r2), esc(_r3), esc(_r4)),
                        cls="alt")
        # Axe 5 (conversion honnête) : bande « ce qui se passe ensuite » —
        # SLA de première réponse vérifiable, aucune statistique inventée,
        # aucun témoignage. Anticipe les objections avant le formulaire.
        if loc == "fr":
            nx_k = "Après votre message"
            nx = [
              ("Réponse sous 1 jour ouvré", "Un membre de l'équipe — pas un robot ni un standard — lit et répond à chaque message entrant, en français ou en anglais."),
              ("Un échange de cadrage, pas un tunnel de vente", "Premier échange de 30 minutes pour comprendre votre environnement et vos priorités. Si nous ne sommes pas le bon fit, nous le disons et orientons ailleurs."),
              ("Incident en cours : immédiat", "Mettez INCIDENT en objet : le message est traité en priorité par la file de réponse, avec rappel immédiat sur les heures ouvrées."),
              ("Vos données restent vôtres", "Le formulaire part directement vers notre serveur : ni traceurs, ni tiers, ni IP ni empreinte d'appareil — seulement les champs que vous remplissez, conservés uniquement pour vous répondre, supprimés sur demande. Les échanges restent entre vous et l'équipe."),
            ]
        else:
            nx_k = "After your message"
            nx = [
              ("Reply within 1 business day", "A member of the team — not a bot, not a switchboard — reads and answers every inbound message, in English or French."),
              ("A scoping exchange, not a sales tunnel", "A 30-minute first exchange to understand your environment and priorities. If we are not the right fit, we say so and point you elsewhere."),
              ("Live incident: immediate", "Put INCIDENT in the subject line: the message is prioritized into the response queue, with immediate callback during business hours."),
              ("Your data stays yours", "The form submits straight to our server: no trackers, no third parties, no IP or device fingerprint — only the fields you fill in, kept solely to reply to you, deleted on request. Exchanges stay between you and the team."),
            ]
        nx_cards = "".join('<article class="card"><span class="card-ico">%s</span><h3>%s</h3><p>%s</p></article>'
                           % (T.icon("mail" if i == 0 else ("users" if i == 1 else ("alert" if i == 2 else "lock"))), esc(t), esc(dd))
                           for i, (t, dd) in enumerate(nx))
        body += ('<section class="section"><div class="container">'
                 '<div class="section-head"><p class="eyebrow">■ %s</p></div>'
                 '<div class="grid cards cards-2">%s</div></div></section>') % (esc(nx_k), nx_cards)
        body += contact_form(loc, d)
    return body

COMPANY_PATH = {"about": "/about", "careers": "/careers", "newsroom": "/newsroom", "contact": "/contact"}
COMPANY_LABEL = {"about": ("Company", "Entreprise"), "careers": ("Company", "Entreprise"), "newsroom": ("Company", "Entreprise"), "contact": ("Company", "Entreprise")}

def render_company(loc, key):
    d = M.COMPANY[key][loc]
    trail = [(COMPANY_LABEL[key][loc == "fr"], "/about" if key == "about" else None)]
    trail = [] if key == "about" else [(COMPANY_LABEL[key][loc == "fr"], None)]
    return page(loc, COMPANY_PATH[key], d["title"] + BRAND_TAIL[loc], cut(d["intro"]),
                _company_body(loc, key), trail + [(d["title"], None)])

def render_legal(loc, key):
    d = M.LEGAL[key][loc]
    body = hero(loc, "Legal" if loc == "en" else "Informations légales", d["title"], None, u(loc, "/contact"), C.UI[loc]["buttons"]["contact"], film="19217898")
    # Chantier 111 — les pages légales sortent de leur état sec (0 interaction
    # mesurée) : bande méta (citer cette page + imprimer), sections ancrées
    # (sommaire flottant v111), documents liés. Le kit universel ajoute le
    # reste (partage, rétroaction, infobulles de termes, raccourcis).
    if loc == "fr":
        cite_l = "Citer cette page"
        print_l = "Imprimer cette page"
        rel_t = "Documents liés"
        rel_s = "Les autres textes qui régissent le site et le travail."
        last_l = "Dernière révision du texte"
    else:
        cite_l = "Cite this page"
        print_l = "Print this page"
        rel_t = "Related documents"
        rel_s = "The other texts that govern the site and the work."
        last_l = "Text last revised"
    body += ('<section class="section glx-meta"><div class="container"><div class="glx-meta-r">'
             '<span class="badge">%s · %s</span>'
             '<button type="button" class="chip chip-btn" data-v111-copy-val="%s">%s</button>'
             '<button type="button" class="chip chip-btn" data-v111-print="1">%s</button>'
             '</div></div></section>') % (
        esc(last_l), esc("2026-12"), esc(T.D + "/" + loc + "/" + key), esc(cite_l), esc(print_l))
    blocks = "".join('<div class="prose" id="sec-%d"><h2>%s</h2><p>%s</p></div>' % (i, esc(t), esc(x))
                     for i, (t, x) in enumerate(d["sections"]))
    body += '<section class="section prose-sec"><div class="container">%s</div></section>' % blocks
    others = [k for k in M.LEGAL if k != key]
    rel = [(u(loc, "/" + o), M.LEGAL[o][loc]["title"], "") for o in others]
    rel.append((u(loc, "/trust"), "Trust center" if loc == "en" else "Centre de confiance", ""))
    rel.append((u(loc, "/contact"), C.UI[loc]["buttons"]["contact"], ""))
    body += section(rel_t, link_cards(rel), cls="alt", sub=rel_s, idattr="related")
    # Chantier 111 — FAQ courte, honnête, composée depuis les sections réelles
    # de la page (aucune promesse inventée) : l'accordéon anime la page et
    # répond aux questions réelles du lecteur pressé.
    if loc == "fr":
        faq_t = "Questions fréquentes sur ce texte"
        if key == "privacy":
            fq = [("Ce site utilise-t-il des cookies ?", d["sections"][3][1]),
                  ("Que deviennent les données du formulaire ?", d["sections"][0][1]),
                  ("Comment faire supprimer mes données ?", d["sections"][2][1])]
        elif key == "responsible-disclosure":
            fq = [("Comment signaler une constatation ?", d["sections"][1][1]),
                  ("Quelle est votre réponse à un rapport ?", d["sections"][2][1]),
                  ("Le scanneur est-il dans le périmètre ?", d["sections"][0][1])]
        else:
            fq = [("Ce contenu est-il un conseil professionnel ?", d["sections"][0][1]),
                  ("Que gouverne exactement ce texte ?", d["sections"][0][1])]
    else:
        faq_t = "Frequently asked questions about this text"
        if key == "privacy":
            fq = [("Does this site use cookies?", d["sections"][3][1]),
                  ("What happens to form data?", d["sections"][0][1]),
                  ("How do I get my data deleted?", d["sections"][2][1])]
        elif key == "responsible-disclosure":
            fq = [("How do I report a finding?", d["sections"][1][1]),
                  ("What is your response commitment?", d["sections"][2][1]),
                  ("Is the scanner in scope?", d["sections"][0][1])]
        else:
            fq = [("Is this content professional advice?", d["sections"][0][1]),
                  ("What exactly does this text govern?", d["sections"][0][1])]
    body += section(faq_t, faq(fq), idattr="faq")
    path = "/" + key
    return page(loc, path, d["title"] + BRAND_TAIL[loc], d["sections"][0][1], body,
                [("Legal" if loc == "en" else "Informations légales", None), (d["title"], None)])

def render_get_started(loc):
    d = M.GET_STARTED[loc]; ui = C.UI[loc]
    hrefs = {"demo": u(loc, "/contact"), "scope": u(loc, "/contact"), "incident": u(loc, "/services/incident-response")}
    lc = [(hrefs[c[2]], c[0], c[1]) for c in d["cards"]]
    # v25 : la porte primaire de get-started = le scan 30 s (ACIDE).
    scan_l = "Scan one endpoint free" if loc == "en" else "Scanner un point de terminaison"
    body = hero(loc, "Get started" if loc == "en" else "Démarrer", d["title"], d["claim"], u(loc, "/pqc-scan"), scan_l, u(loc, "/contact"), ui["buttons"]["contact"], film="3141207", primary_acid=True)
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    # CHANTIER 118 — LE CHEMIN, publié : les dix étapes du parcours que nous
    # dessinons (docs/CHANTIER-118/A2Z-MAP.md §3). Chaque rangée dit ce que le
    # visiteur reçoit — le tunnel entier est sur la page, rien n'est caché.
    _P = OFF.THE_PATH[loc]
    _prows = []
    for _i, (_k, _give, _gain, _href) in enumerate(_P["steps"]):
        _prows.append(
            '<a class="path-row" href="%s">'
            '<span class="path-idx">/%02d</span>'
            '<span class="path-main"><span class="path-k">%s</span>'
            '<span class="path-give">%s</span>'
            '<span class="path-gain">%s</span></span>'
            '<span class="path-arrow" aria-hidden="true">→</span></a>'
            % (u(loc, _href), _i + 1, esc(_k), esc(_give), esc(_gain)))
    body += ('<section class="section" id="path"><div class="container">'
             '<div class="section-head"><h2>%s</h2><p class="lede">%s</p></div>'
             '<div class="path-list">%s</div></div></section>') % (
        esc(_P["title"]), esc(_P["sub"]), "".join(_prows))
    # CHANTIER 87 — l'entonoir interactif : quatre questions, une
    # recommandation DÉTERMINISTE (matrice de poids publiée dans la page :
    # chaque réponse porte ses poids, le résultat les recompte — aucun
    # algorithme caché, aucun profilage, tout se lit dans le HTML).
    if loc == "fr":
        fun_t = "Quatre questions, votre point d'entrée"
        fun_s = "la recommandation est une matrice publiée — recomptez-la vous-même"
        qs = [
            ("Où en êtes-vous ?",
             [("La régulateur ou le calendrier presse", "assessment:2,method:1"),
              ("J'anticipe la transition", "method:2,platform:1"),
              ("Incident en cours", "incident:3")]),
            ("Que savez-vous de votre patrimoine ?",
             [("Rien d'inventoré", "assessment:2,platform:1"),
              ("Une liste partielle de certificats", "assessment:1,method:1"),
              ("Un inventaire complet", "method:2,contact:1")]),
            ("Quel périmètre, aujourd'hui ?",
             [("Un point à tester vite", "scan:2,assessment:1"),
              ("Un système ou une application", "assessment:2"),
              ("Toute l'organisation", "assessment:1,contact:1,method:1")]),
            ("Ce que vous voulez faire d'abord ?",
             [("Voir de mes yeux", "scan:2,platform:1"),
              ("Comprendre la méthode", "method:2"),
              ("Parler à l'équipe", "contact:3")]),
        ]
        res_h = "Votre point d'entrée recompté :"
        note = ("chaque réponse ajoute ses poids affichés dans le HTML de la page — "
                "l'encadré ci-dessus affiche exactement ce recompte dès que vous répondez ; vous pouvez le vérifier.")
    else:
        fun_t = "Four questions, your entry point"
        fun_s = "the recommendation is a published matrix — recount it yourself"
        qs = [
            ("Where are you starting from?",
             [("A regulator or the calendar is pushing", "assessment:2,method:1"),
              ("I am ahead of the transition", "method:2,platform:1"),
              ("Live incident", "incident:3")]),
            ("What do you know about your estate?",
             [("Nothing inventoried", "assessment:2,platform:1"),
              ("A partial list of certificates", "assessment:1,method:1"),
              ("A complete inventory", "method:2,contact:1")]),
            ("What scope, today?",
             [("One endpoint to test fast", "scan:2,assessment:1"),
              ("One system or application", "assessment:2"),
              ("The whole organization", "assessment:1,contact:1,method:1")]),
            ("What do you want to do first?",
             [("See it with my own eyes", "scan:2,platform:1"),
              ("Understand the method", "method:2"),
              ("Talk to the team", "contact:3")]),
        ]
        res_h = "Your entry point, recounted:"
        note = ("every answer adds the weights displayed in the page's HTML — "
                "the result box above shows exactly that recount once you answer; you can verify it.")
    dest_links = {
        "scan": u(loc, "/pqc-scan"), "assessment": u(loc, "/pqc-assessment"),
        "method": u(loc, "/method"), "platform": u(loc, "/platform"),
        "contact": u(loc, "/contact"),
        "incident": u(loc, "/services/incident-response"),
    }
    import json as _json
    def _step(q, opts):
        return ('<div class="v26-wizard__step"><p class="v26-wizard__q">%s</p>'
                '<div class="v26-wizard__opts">%s</div></div>') % (
            esc(q),
            "".join('<button type="button" class="v26-opt" data-w="%s" '
                    'aria-pressed="false"><span class="v26-opt__box" aria-hidden="true">'
                    '</span><span>%s</span></button>' % (esc(w), esc(a))
                    for a, w in opts))
    steps_html = "".join(_step(q, opts) for q, opts in qs)
    # 108 — nom accessible sur les dots (boutons vides sinon)
    dot_w = "Step %d of %d" if loc == "en" else "Étape %d sur %d"
    dots = "".join('<button type="button" class="v26-wizard__dot" aria-current="true" aria-label="%s"></button>'
                    % (dot_w % (i + 1, len(qs))) for i, _ in enumerate(qs))
    # v115 (audit VLM) : la boîte résultat partait VIDE (large champ sans
    # libellé, lu « incompris ») ; état vide explicite, remplacé au premier
    # clic par le recompte (main.js 87.D écrase out.innerHTML).
    if loc == "fr":
        empty_state = ("Répondez aux quatre questions — le recompte de vos poids "
                       "s'affichera ici, vérifiable dans le HTML de la page.")
    else:
        empty_state = ("Answer the four questions — the recount of your weights "
                       "appears here, verifiable in the page's HTML.")
    body += ('<section class="section v26-r"><div class="container">'
             '<div class="section-head"><h2>%s</h2><p class="lede">%s</p></div>'
             '<div class="v26-wizard" data-v26-wizard data-v26-links="%s">'
             '<div class="v26-wizard__rail">%s</div>%s'
             '<p class="v26-wizard__res" data-v26-res data-v26-h="%s">%s</p>'
             '<p class="mod-note">%s</p>'
             '</div></div></section>') % (
        esc(fun_t), esc(fun_s), esc(_json.dumps(dest_links)), dots, steps_html,
        esc(res_h), esc(empty_state), esc(note))
    body += section("Three ways to move" if loc == "en" else "Trois façons d'avancer", link_cards(lc, "Explore ↗" if loc == "en" else "Explorer ↗"))
    # Axe 5 : honnêteté de conversion — la démo montre le programme en cours
    # d'ingénierie (architecture, livrables), pas un service en exploitation.
    if loc == "fr":
        gs_note = ("Ce que vous verrez : l'architecture du programme et ses livrables définis — le programme est "
                   "en phase d'ingénierie, la démonstration porte sur la conception et le plan d'engagement, "
                   "et les premiers périmètres se pilotent par écrit avec notre équipe.")
    else:
        gs_note = ("What you will see: the program's architecture and its defined deliverables — the program is "
                   "in its engineering phase, so the walkthrough covers design and engagement plan, and first "
                   "scopes are piloted in writing with our team.")
    body += ('<section class="section status-band" aria-label="Statut"><div class="container">'
             '<div class="status-in"><span class="status-k">%s</span>'
             '<div><p class="status-t">%s</p><p class="status-d">%s</p></div></div></section>') % (
        esc("Statut" if loc == "fr" else "Status"),
        esc("En développement — démonstrations sur conception" if loc == "fr" else "In development — design walkthroughs"),
        esc(gs_note))
    return page(loc, "/get-started", d["title"] + BRAND_TAIL[loc], cut(d["claim"] + " " + d["intro"]),
                body, [(d["title"], None)])

# ---------------------------------------------------------------------------
def root_redirect():
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Harch Security</title>
<meta name="description" content="Harch Security — one measurable security program, end to end. English and French parity.">
<link rel="canonical" href="https://harchsecurity.tech/en/">
<link rel="alternate" hreflang="en" href="https://harchsecurity.tech/en/">
<link rel="alternate" hreflang="fr" href="https://harchsecurity.tech/fr/">
<link rel="alternate" hreflang="x-default" href="https://harchsecurity.tech/en/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Harch Security">
<meta property="og:title" content="Harch Security">
<meta property="og:description" content="Harch Security — one measurable security program, end to end. English and French parity.">
<meta property="og:url" content="https://harchsecurity.tech/en/">
<meta property="og:image" content="https://harchsecurity.tech/assets/og-default.png">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta http-equiv="refresh" content="0; url=/en/">
</head>
<body>
<main>
<h1>Harch Security</h1>
<p>One measurable security program, end to end — English and French.</p>
<script>window.location.replace('/en/');</script>
<a href="/en/">Harch Security — English</a> · <a href="/fr/">Français</a>
</main>
</body>
</html>"""

def render_404():
    logo = T.logo_svg(dark=True, small=True)
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 — Harch Security</title>
<meta name="description" content="Page not found — return to the Harch Security site in English or French.">
<meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/assets/css/main.css">
</head>
<body class="body-404">
<main class="wrap-404">
<a class="logo-404" href="/en/" aria-label="Harch Security">%s</a>
<p class="eyebrow">404 — Signal lost</p>
<p class="code-404">404</p>
<h1 class="t-page-s">Page not found · Page introuvable</h1>
<p class="tip">The page you requested does not exist. · La page demandée n'existe pas.</p>
<div class="cta-actions">
<!-- v25 (chantier 84) : la route de rattrapage = le SCAN (l'instrument, ACIDE) ;
     home et contact restent disponibles — ton instrument, pas ton catalogue. -->
<a class="btn btn-acid" href="/en/pqc-scan"><span>Free TLS scan</span></a>
<a class="btn btn-outline" href="/en/"><span>English site</span></a>
<a class="btn btn-outline" href="/fr/"><span>Site en français</span></a>
<a class="btn btn-outline" href="/en/contact"><span>Contact</span></a>
</div>
</main>
</body>
</html>""" % logo

def build_sitemap(entries):
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path, prio in entries:
        en = T.page_url("en", path); fr = T.page_url("fr", path)
        for loc in ("en", "fr"):
            out.append(" <url>")
            out.append("  <loc>%s</loc>" % (en if loc == "en" else fr))
            out.append('  <xhtml:link rel="alternate" hreflang="en" href="%s"/>' % en)
            out.append('  <xhtml:link rel="alternate" hreflang="fr" href="%s"/>' % fr)
            out.append('  <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % en)
            out.append("  <lastmod>%s</lastmod>" % TODAY)
            out.append("  <changefreq>weekly</changefreq>")
            out.append("  <priority>%s</priority>" % prio)
            out.append(" </url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"

# Chantier 42 : clé IndexNow (32 hex, publique par protocole, fixe)
INDEXNOW_KEY = "9c2f74e1a5d83b06f41a2c9d6e7b8a04"
ROBOTS = """User-agent: *
Allow: /
# Chantier 44 : the ambient hero videos are heavy fetches that crawlers do
# not need to replay (the poster images carry the visual). This keeps
# search-bot traffic from burning edge requests on multi-megabyte assets.
Disallow: /assets/video/

# CHANTIER 118 (GEO) — explicit AI-crawler policy: every assistant crawler
# is named and allowed. The free scanner IS the marketing machine: being
# in training corpora AND RAG indexes is worth more than any exclusivity.
# Full rationale: docs/CHANTIER-118/A2Z-MAP.md §4.1, harch-seo/01 report.
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Perplexity-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-User
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: Amazonbot
Allow: /
User-agent: CCBot
Allow: /
User-agent: Meta-ExternalAgent
Allow: /

Sitemap: https://harchsecurity.tech/sitemap.xml
"""

# CHANTIER 118 (GEO) — llms.txt à la racine. Rapport 01 : lu par certains
# agents, ignoré par Google — coût ~0, gain marginal, publié sans illusion.
# Les faits sont copiables verbatim : prix publiés, calendrier NIST, périmètre
# défensif, rien n'est stocké d'un scan.
LLMS_TXT = """# Harch Security

> Free no-signup post-quantum TLS scanner + Census account for certificate
> expiry monitoring (first 5 hosts free, then EUR 9/month per block of 25
> hosts) + fixed-fee PQC assessments (Baseline EUR 1,900 / Estate EUR 4,900 /
> Regulated EUR 12,500, VAT excluded). Bilingual EN/FR. Company: Harch Corp.

Harch Security (harchsecurity.tech) measures cryptographic exposure against
the published NIST IR 8547 schedule: RSA and ECC are deprecated after 2030
and disallowed after 2035, at any key size. FIPS 203 (ML-KEM), FIPS 204
(ML-DSA) and FIPS 205 (SLH-DSA) were published on 2024-08-13. The scanner
performs one TLS handshake per layer and reads published properties only —
no probing, no breaking, nothing stored.

Resources:
- [Free TLS scanner, no signup](https://harchsecurity.tech/en/pqc-scan): live identity + transport verdicts, PQC hybrid key-exchange test (X25519MLKEM768)
- [Census account — the one account type](https://harchsecurity.tech/en/account): local-vault estate monitoring, .ics calendar alerts, first 5 hosts free
- [Plans and pricing — every number published](https://harchsecurity.tech/en/pricing)
- [The Harch PQC Index — measured quarterly, not written](https://harchsecurity.tech/en/pqc-index)
- [PQC in European banking — measured](https://harchsecurity.tech/en/pqc-index/banking): 7 banks measured, all 7 on quantum-vulnerable certificates
- [PQC in telecoms — measured](https://harchsecurity.tech/en/pqc-index/telecom) / [news media](https://harchsecurity.tech/en/pqc-index/media) / [retail](https://harchsecurity.tech/en/pqc-index/retail): the same snapshot cut by sector
- [Post-Quantum Exposure Assessment — fixed published fees](https://harchsecurity.tech/en/pqc-assessment)
- [Method](https://harchsecurity.tech/en/method) / [Platform](https://harchsecurity.tech/en/platform) / [Cybersecurity glossary](https://harchsecurity.tech/en/resources/glossary)
- [Scanner TLS gratuit en français](https://harchsecurity.tech/fr/pqc-scan)

Evidence artifacts (Chantier 121): every scan can be cited two ways — a
public report page (GET /api/report?format=html&token=...) rendered from
the HMAC-signed result, and a CycloneDX 1.6 cryptographic bill of materials
(GET /api/report?format=cbom&token=...) listing each algorithm the endpoint
announced, classified against NIST IR 8547. Static machine-readable CBOMs
for the 40 measured Index hosts are published at
https://harchsecurity.tech/cbom/<hostname>.json (e.g.
https://harchsecurity.tech/cbom/lemonde.fr.json).

Quotable facts: every measurement date and methodology is printed on the
public pages; prices are published, fixed, VAT-excluded; scans store
nothing.
"""

# (Chantier 45 : constante README morte supprimée — ~40 lignes jamais lues
#  par le générateur, héritées de l'ère sandbox ; README vivant à la racine.)

# ---------------------------------------------------------------------------
def main():
    pages = {}   # (loc, path) -> renderer callable
    entries = [] # sitemap: (path, priority)

    for loc in ("en", "fr"):
        W("%s/index.html" % loc, render_home(loc)); entries.append(("", "1.0"))
        W("%s/products.html" % loc, render_products_hub(loc)); entries.append(("/products", "0.9"))
        for g in GROUPS:
            W("%s/products/%s.html" % (loc, g), render_group_hub(loc, g)); entries.append(("/products/" + g, "0.8"))
        for p in PRODUCTS:
            W("%s/products/%s.html" % (loc, p["slug"]), render_product(loc, p)); entries.append(("/products/" + p["slug"], "0.8"))
        W("%s/solutions.html" % loc, render_solutions_hub(loc)); entries.append(("/solutions", "0.9"))
        for s in SOLUTIONS:
            W("%s/solutions/%s.html" % (loc, s["slug"]), render_solution(loc, s)); entries.append(("/solutions/" + s["slug"], "0.8"))
        W("%s/industries.html" % loc, render_industries_hub(loc)); entries.append(("/industries", "0.9"))
        for i in INDUSTRIES:
            W("%s/industries/%s.html" % (loc, i["slug"]), render_industry(loc, i)); entries.append(("/industries/" + i["slug"], "0.8"))
        W("%s/services.html" % loc, render_services_hub(loc)); entries.append(("/services", "0.9"))
        for s in SERVICES:
            W("%s/services/%s.html" % (loc, s["slug"]), render_service(loc, s)); entries.append(("/services/" + s["slug"], "0.8"))
        W("%s/resources.html" % loc, render_resources_hub(loc)); entries.append(("/resources", "0.9"))
        W("%s/resources/glossary.html" % loc, render_glossary_index(loc)); entries.append(("/resources/glossary", "0.8"))
        for g in GLOSSARY:
            W("%s/resources/glossary/%s.html" % (loc, g["slug"]), render_glossary_term(loc, g)); entries.append(("/resources/glossary/" + g["slug"], "0.7"))
        W("%s/partners.html" % loc, render_partners_hub(loc)); entries.append(("/partners", "0.8"))
        for p in M.PARTNERS:
            W("%s/partners/%s.html" % (loc, p["slug"]), render_partner(loc, p)); entries.append(("/partners/" + p["slug"], "0.7"))
        for key in ("about", "careers", "newsroom", "contact"):
            W("%s/%s.html" % (loc, key), render_company(loc, key)); entries.append(("/" + key, "0.8"))
        for key in ("privacy", "terms", "responsible-disclosure"):
            W("%s/%s.html" % (loc, key), render_legal(loc, key)); entries.append(("/" + key, "0.3"))
        W("%s/get-started.html" % loc, render_get_started(loc)); entries.append(("/get-started", "0.9"))
        # Chantier 24 (Axe 2) : page méthodologie
        W("%s/method.html" % loc, render_method(loc)); entries.append(("/method", "0.8"))
        # Chantier 58 : style guide (référence interne design system) —
        # HORS sitemap et noindex (la fonction pose les meta robots) ;
        # le générateur vit dans scripts/gen_styleguide_58.py importé
        # comme module pour rester une seule source de vérité.
        import sys as _sys
        _sg_dir = os.path.join(os.path.dirname(BASE), "..", "..", "scripts")
        if _sg_dir not in _sys.path:
            _sys.path.insert(0, os.path.normpath(_sg_dir))
        import gen_styleguide_58 as SG
        W("%s/design-system.html" % loc, SG.build_styleguide(loc))

    W("index.html", root_redirect())
    W("404.html", render_404())
    W("robots.txt", ROBOTS)
    # CHANTIER 118 (GEO) — llms.txt servi à la racine, à côté de robots.txt
    W("llms.txt", LLMS_TXT)
    # Chantier 42 (acquisition) : IndexNow — soumission auto-déclarée des URLs
    # aux moteurs participants (Bing, Yandex, Seznam…), SANS compte : la clé
    # est publique par protocole (le fichier {clé}.txt à la racine prouve la
    # propriété du domaine). Google n'y participe pas — Search Console reste
    # le levier fondateur ; IndexNow ouvre l'autre moitié du réseau dès
    # maintenant. La clé est fixe : la régénérer invaliderait les
    # soumissions précédentes.
    W(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    # Chantier 40 (RFC 9116) : security.txt — canal de divulgation
    # responsable. Pour un éditeur de sécurité, son absence est un signal
    # négatif (mentionné par les clients potentiels et certains référentiels
    # d'évaluation fournisseurs). Contact : le formulaire de contact du site
    # (fonction /api/lead, serveur-side) + l'adresse e-mail du domaine.
    W(".well-known/security.txt",
      "Contact: mailto:amine@harchcorp.com\n"
      "Contact: https://harchsecurity.tech/en/contact\n"
      "Expires: 2027-12-31T23:59:00Z\n"
      "Encryption: https://harchsecurity.tech/.well-known/security.txt\n"
      "Preferred-Languages: en, fr\n"
      "Canonical: https://harchsecurity.tech/.well-known/security.txt\n"
      "Policy: https://harchsecurity.tech/en/responsible-disclosure\n")
    # 2026-12-04 : plus de vercel.json dans la sortie. Le dépôt porte la
    # configuration réelle à sa racine (seule copie lue par Vercel) ; la
    # constante embarquée datait d'avant le correctif buildCommand (pip
    # imageio-ffmpeg) et servait de copie publique trompeuse (/vercel.json)
    # et de piège : un build de base exécuté à la racine écrasait la
    # configuration de production.
    # static assets from the generator's own assets/ (shipped with the repo)
    import shutil
    for sub in ("css", "js", "video", "fonts", "img"):
        src = os.path.join(BASE, "assets", sub)
        dst = os.path.join(OUT, "assets", sub)
        if not os.path.isdir(src):
            continue
        os.makedirs(dst, exist_ok=True)
        for fn in os.listdir(src):
            shutil.copyfile(os.path.join(src, fn), os.path.join(dst, fn))
    # v21 — plus de films : footage retiré du repo (zéro vidéo déployée)
    # favicon + icônes de marque (chantier 57) depuis les assets du générateur
    ogimg = os.path.join(BASE, "assets", "og-default.png")
    if os.path.isfile(ogimg):
        shutil.copyfile(ogimg, os.path.join(OUT, "assets", "og-default.png"))
    fav = os.path.join(BASE, "assets", "favicon.svg")
    if os.path.isfile(fav):
        shutil.copyfile(fav, os.path.join(OUT, "favicon.svg"))
    # chantier 57 — système d'icônes : PNG racine (favicon fallbacks,
    # apple-touch), PNG assets (PWA), SVG marque (marks + lockups)
    for fn in ("favicon-16.png", "favicon-32.png", "apple-touch-icon.png"):
        src = os.path.join(BASE, "assets", fn.replace("apple-touch-icon.png",
                                                      "apple-touch-icon-180.png"))
        if os.path.isfile(src):
            shutil.copyfile(src, os.path.join(OUT, fn))
    for fn in ("icon-192.png", "icon-512.png", "mark-dark.svg", "mark-light.svg",
               "mark-mono.svg", "lockup-dark.svg", "lockup-light.svg",
               "apple-touch-icon-180-white.png"):
        src = os.path.join(BASE, "assets", fn)
        if os.path.isfile(src):
            shutil.copyfile(src, os.path.join(OUT, "assets", fn))
    seen = {}
    for path, prio in entries:
        if path not in seen:
            seen[path] = prio
    entries = sorted(seen.items(), key=lambda kv: kv[0])
    W("sitemap.xml", build_sitemap(entries))

    n_html = len(entries) * 2
    print("HTML pages per locale: %d — total: %d" % (len(entries), n_html))
    print("Sitemap URLs: %d" % (len(entries) * 2))
    import subprocess
    files = int(subprocess.run(["bash", "-c", "find %s -type f | wc -l" % OUT], capture_output=True, text=True).stdout.strip())
    print("Total files written under site/: %d" % files)

if __name__ == "__main__":
    main()
