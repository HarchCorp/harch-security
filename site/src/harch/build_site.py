# -*- coding: utf-8 -*-
"""Harch Security — site builder: renders all pages, sitemap and root files."""

import datetime, json, os, re
import template as T
from template import (esc, u, page, hero, section, cards, link_cards, list_block, faq, breadcrumb, icon, GROUP_ICON, stats_band, promo_cards)
import site_data_core as C
import site_data_misc as M
import site_data_solutions as SOL
import site_data_services as SRV
import site_data_glossary as GL

BASE = os.path.dirname(os.path.abspath(__file__))

def _default_out():
    """Output dir: nearest ancestor holding vercel.json (the repo root when the
    generator lives at site/src/harch/), else <scripts>/../site (sandbox)."""
    d = BASE
    for _ in range(4):
        d = os.path.dirname(d)
        if os.path.isfile(os.path.join(d, "vercel.json")):
            return d
    return os.path.abspath(os.path.join(BASE, "..", "site"))

OUT = os.environ.get("HARCH_OUT") or _default_out()
TODAY = "2026-11-29"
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
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + "…"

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
<g stroke="#0E7A55" stroke-width="1.8">
<circle cx="230" cy="170" r="104" stroke-dasharray="3 7" opacity=".5"/>
<rect x="168" y="112" width="124" height="116" rx="16" fill="#E9F5EE"/>
<path d="M200 160v36M260 160v36M200 178h60" stroke="#0E7A55" stroke-width="7" stroke-linecap="round"/>
<path d="M120 78 176 132M340 78 284 132M120 262 176 208M340 262 284 208" stroke-dasharray="2 6"/>
</g>
<g fill="#fff" stroke="#0E7A55" stroke-width="1.8">
<circle cx="92" cy="62" r="26"/><circle cx="368" cy="62" r="26"/>
<circle cx="92" cy="278" r="26"/><circle cx="368" cy="278" r="26"/>
</g>
<g stroke="#0E7A55" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" fill="none">
<path d="M84 62h16M92 54v16"/>
<path d="M360 70a8 8 0 100-16 10 10 0 0120 4 6 6 0 01-2 12z"/>
<path d="M84 278h16M92 270v16M86 286l12-16"/>
<path d="M362 286h12M362 270h12M362 270l12 16-4-4"/>
</g></svg>""",
 "protect": """<svg viewBox="0 0 460 340" fill="none" aria-hidden="true">
<g stroke="#0E7A55" stroke-width="1.8">
<path d="M230 46l76 30v62c0 46-32 84-76 98-44-14-76-52-76-98V76z" fill="#E9F5EE"/>
<path d="M196 152l24 26 46-52" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M110 286h240" />
<path d="M148 286a82 26 0 01212 0" stroke-dasharray="3 7" opacity=".55"/>
<circle cx="110" cy="286" r="5" fill="#0E7A55"/><circle cx="230" cy="270" r="5" fill="#0E7A55"/><circle cx="350" cy="286" r="5" fill="#0E7A55"/>
</g></svg>""",
 "ai": """<svg viewBox="0 0 460 340" fill="none" aria-hidden="true">
<g stroke="#0E7A55" stroke-width="1.8">
<rect x="170" y="110" width="120" height="120" rx="18" fill="#E9F5EE"/>
<rect x="196" y="136" width="68" height="68" rx="10"/>
<path d="M230 96v14M230 230v14M156 170h14M290 170h14M196 96v14M264 96v14M196 230v14M264 230v14M156 124h14M290 124h14M156 216h14M290 216h14"/>
<path d="M120 60 170 100M340 60 290 100M120 280 170 240M340 280 290 240" stroke-dasharray="2 6"/>
</g>
<g fill="#0E7A55"><circle cx="110" cy="52" r="6"/><circle cx="350" cy="52" r="6"/><circle cx="110" cy="288" r="6"/><circle cx="350" cy="288" r="6"/></g>
<path d="M230 156l5 12 12 2-9 9 2 13-10-6-10 6 2-13-9-9 12-2z" fill="#0E7A55"/></svg>""",
}
_ZZ_ART = ["connect", "protect", "ai"]

# ---------------------------------------------------------------------------
# v8 interaction layer — SOC pulse ticker + diagnostic wizard
PULSE_EVENTS = {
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

def pulse_ticker(loc):
    """Slim always-on watch strip under the header (home only) — CSS marquee,
    paused on hover, marked illustrative."""
    if loc == "fr":
        label = "Veille Harch · 24/7"
        note = "flux illustratif"
        aria = "Exemples de signaux surveillés en continu"
    else:
        label = "Harch watch · 24/7"
        note = "illustrative feed"
        aria = "Examples of continuously monitored signals"
    items = "".join("<li>%s</li>" % esc(x) for x in PULSE_EVENTS[loc])
    return ('<div class="pulse" aria-label="%s">'
            '<p class="pulse-label"><i class="pulse-dot" aria-hidden="true"></i>%s</p>'
            '<div class="pulse-track">'
            '<ul class="pulse-list">%s</ul>'
            '<ul class="pulse-list" aria-hidden="true">%s</ul>'
            '</div>'
            '<p class="pulse-note">%s</p></div>') % (
        esc(aria), esc(label), items, items, esc(note))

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
    return ('<section class="section alt" id="diag"><div class="container">'
            '<div class="section-head"><h2>%s</h2><p class="lede">%s</p></div>'
            '<div class="diag" data-diag>%s'
            '<div class="diag-out" data-diag-out hidden>'
            '<p class="diag-out-k">%s</p><h3 class="diag-out-t"></h3><p class="diag-out-d"></p>'
            '<div class="diag-out-ctas"></div>'
            '<button type="button" class="diag-reset" data-diag-reset>%s</button></div>'
            '<p class="diag-ph" data-diag-ph>%s</p>'
            '</div>'
            '<script type="application/json" data-diag-data>%s</script>'
            '</div></section>') % (
        esc(title), esc(sub), step_html, esc(out_k), esc(reset), esc(ph),
        json.dumps(data, ensure_ascii=False))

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
    h = M.HOME[loc]; ui = C.UI[loc]
    # Hero — Cloudflare-style: accent H1, two CTAs, two resource cards
    if loc == "fr":
        h1 = "Protégez et défendez votre entreprise|sur tous les fronts"
        sub = ("Sécurisez vos réseaux, vos clouds, vos terminaux, vos identités et vos usages de l'IA. "
               "Harch Security conçoit, déploie et opère votre programme de sécurité de bout en bout — "
               "avec une réponse aux incidents 24 h/24, 7 j/7, en français comme en anglais.")
        ed_t = "Un programme de sécurité complet, comparable à aucun autre"
        ed_s = ("Harch couvre vos sept domaines de sécurité — réseau, SASE et Zero Trust, terminaux, opérations, "
                "cloud, identités et IA — avec des produits, des solutions et des services qui se renforcent mutuellement.")
        pillars_t = "Sept domaines, un programme"
        pillars_s = h["pillars_sub"]
        bring_t = "Ce que Harch peut vous apporter"
        bring_s = "Six résultats concrets, et la trajectoire pour les atteindre."
        news_t = "Actualités et ressources"
        news_s = "Notes éducatives et références de l'équipe Harch Security."
        all_az = "Tous les produits (A–Z)"
        all_az_d = "Les 31 capacités classées domaine par domaine."
    else:
        h1 = "Protect and defend your business|on every front"
        sub = ("Secure your networks, clouds, endpoints, identities and AI usage. "
               "Harch Security designs, deploys and operates your end-to-end security program — "
               "with 24/7 incident response, in French and in English.")
        ed_t = "A complete security program, like no other"
        ed_s = ("Harch covers your seven security domains — network, SASE and Zero Trust, endpoint, operations, "
                "cloud, identity and AI — with products, solutions and services that reinforce each other.")
        pillars_t = "Seven domains, one program"
        pillars_s = h["pillars_sub"]
        bring_t = "What Harch can do for you"
        bring_s = "Six concrete outcomes, and the path to reach them."
        news_t = "News and resources"
        news_s = "Educational notes and references from the Harch Security team."
        all_az = "All products (A–Z)"
        all_az_d = "The 31 capabilities, grouped domain by domain."
    n_prods = len(PRODUCTS); n_ind = len(INDUSTRIES)
    if loc == "fr":
        proof = ["%d+ capacités" % n_prods,
                 "%d secteurs" % n_ind,
                 "réponse 24/7",
                 "EN · FR"]
    else:
        proof = ["%d+ capabilities" % n_prods,
                 "%d industries" % n_ind,
                 "24/7 response",
                 "EN · FR"]
    body = pulse_ticker(loc)
    body += hero(loc, None, h1, sub,
                 u(loc, "/get-started"), ui["buttons"]["demo"],
                 u(loc, "/products"), ui["buttons"]["explore"],
                 promo=promo_cards(loc), proof=proof)
    # Editorial intro + big-number stats (Cloudflare-style network pitch)
    body += ('<section class="section editorial"><div class="container">'
             '<div class="section-head head-center"><h2>%s</h2><p class="lede">%s</p></div>'
             '%s</div></section>') % (esc(ed_t), esc(ed_s), stats_band(loc, bare=True))
    # Zigzag rows — connect / protect / develop (Cloudflare pattern)
    body += '<section class="section zz-sec"><div class="container">'
    for i, data in enumerate(ZIGZAG[loc]):
        body += _zigzag_row(loc, i, data)
    body += '</div></section>'
    # Interactive starter wizard — three questions, one recommendation
    body += _diag_module(loc)
    # "What Harch can do for you" — six outcome cards
    if loc == "fr":
        bring = [("Moderniser l'accès à distance", "/solutions/sase-adoption",
                  "Un accès explicite et vérifié à chaque application interne, au principe du moindre privilège."),
                 ("Stopper le ransomware", "/solutions/ransomware-defense",
                  "Casser toute la chaîne d'attaque : accès initial, mouvement latéral, chiffrement massif, extorsion."),
                 ("Moderniser le SOC", "/solutions/soc-modernization",
                  "De la file d'alertes à l'ingénierie de détection : un SOC qui accélère chaque trimestre."),
                 ("Migrer vers le cloud en sécurité", "/solutions/cloud-migration-security",
                  "Migrer vite sans importer les modèles de risque du sur site."),
                 ("Sécuriser l'IA générative", "/solutions/secure-ai-adoption",
                  "Une adoption de l'IA sûre, pour les outils des équipes comme pour les applications publiques."),
                 ("Sécuriser la main-d'œuvre hybride", "/solutions/hybrid-workforce-security",
                  "Un modèle de sécurité qui suit l'utilisateur — bureau, domicile ou aéroport.")]
    else:
        bring = [("Modernize remote access", "/solutions/sase-adoption",
                  "Explicit, verified access to every internal application, on a least-privilege basis."),
                 ("Stop ransomware", "/solutions/ransomware-defense",
                  "Break the whole attack chain: initial access, lateral movement, mass encryption, extortion."),
                 ("Modernize the SOC", "/solutions/soc-modernization",
                  "From alert queue to detection engineering: a SOC that gets faster every quarter."),
                 ("Migrate to the cloud safely", "/solutions/cloud-migration-security",
                  "Move fast without importing on-prem risk models into your cloud estate."),
                 ("Secure generative AI", "/solutions/secure-ai-adoption",
                  "A safe adoption of AI, for internal tools and public-facing applications alike."),
                 ("Secure the hybrid workforce", "/solutions/hybrid-workforce-security",
                  "A security model that follows the user — office, home or airport.")]
    body += section(bring_t, link_cards([(u(loc, h), t, d) for t, h, d in bring]),
                    sub=bring_s)
    # Seven domains grid (2 full rows of cards) + wide A–Z closing card
    domains = []
    for g in GROUPS:
        gname = GROUPS[g][0 if loc == "en" else 1]
        domains.append((u(loc, "/products/" + g), gname, GROUP_INTRO[g][loc == "fr"]))
    az_card = ('<a class="card card-link card-wide" href="%s">'
               '<span class="card-ico">%s</span>'
               '<span class="card-wide-txt"><h3>%s</h3><p>%s</p></span>'
               '<span class="card-more" aria-hidden="true">→</span></a>') % (
               u(loc, "/products"), icon("doc"), esc(all_az), esc(all_az_d))
    domains_grid = link_cards(domains)
    domains_grid = domains_grid[:domains_grid.rfind("</div>")] + az_card + "</div>"
    body += section(pillars_t, domains_grid, sub=pillars_s, cls="alt")
    # Services — six cards, two full rows
    srv = [(u(loc, "/services/" + s["slug"]), s[loc]["title"], s[loc]["claim"]) for s in SERVICES[:6]]
    body += section(C.UI[loc]["nav"]["services"], link_cards(srv), sub=h["services_intro"])
    # News & resources — blog + glossary cards with category badges
    if loc == "fr":
        b1 = "Article"; b2 = "Référence"; read = "Lire l'article"; browse = "Parcourir"
        g_d = "44 termes de référence, définis clairement."
        res_d = "Guides, articles et documents pour démarrer."
    else:
        b1 = "Article"; b2 = "Reference"; read = "Read the article"; browse = "Browse"
        g_d = "44 reference terms, clearly defined."
        res_d = "Guides, articles and documents to get started."
    news_cards = (
        '<div class="term-grid">'
        '<article class="term-card"><a href="%s"><span class="badge">%s</span><h3>%s</h3>'
        '<p>%s</p><span class="promo-link">%s <span aria-hidden="true">→</span></span></a></article>'
        '<article class="term-card"><a href="%s"><span class="badge">%s</span><h3>%s</h3>'
        '<p>%s</p><span class="promo-link">%s <span aria-hidden="true">→</span></span></a></article>'
        '<article class="term-card"><a href="%s"><span class="badge">%s</span><h3>%s</h3>'
        '<p>%s</p><span class="promo-link">%s <span aria-hidden="true">→</span></span></a></article>'
        '</div>') % (
        u(loc, "/blog/zero-trust-five-phases"), esc(b1),
        esc("Zero Trust : cinq phases qui comptent vraiment" if loc == "fr" else "Zero Trust: five phases that actually matter"),
        esc("La trajectoire Zero Trust décrite en cinq phases, sans théorie inutile." if loc == "fr" else "The Zero Trust journey, broken into five phases, without the theory."),
        esc(read),
        u(loc, "/blog/ransomware-defense-fundamentals"), esc(b1),
        esc("Défense contre le ransomware : préparer, détecter, répondre" if loc == "fr" else "Ransomware defense: prepare, detect, respond"),
        esc("Préparer, détecter et répondre — la chaîne complète, étape par étape." if loc == "fr" else "Prepare, detect and respond — the full chain, step by step."),
        esc(read),
        u(loc, "/resources/glossary"), esc(b2),
        esc("Glossaire de la cybersécurité" if loc == "fr" else "Cybersecurity glossary"),
        esc(g_d), esc(browse))
    body += section(news_t, news_cards, sub=news_s, cls="alt")
    home_title = ("Harch Security — sécurité d'entreprise, de bout en bout" if loc == "fr"
                  else "Harch Security — enterprise security, end to end")
    return page(loc, "", home_title, C.UI[loc]["meta_desc_home"], body, [], is_home=True)

def render_products_hub(loc):
    ui = C.UI[loc]
    title = C.UI[loc]["nav"]["products"] + (": A–Z" if loc == "en" else " : A–Z")
    body = hero(loc, "Products" if loc == "en" else "Produits", title if loc == "en" else "Produits : A–Z",
                C.UI[loc]["buttons"]["see_all_products"] + "" if False else ("Complete capability coverage across seven security domains." if loc == "en" else "Une couverture complète sur sept domaines de sécurité."),
                u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/contact"), ui["buttons"]["contact"])
    chips = ['<button class="chip is-on" data-filter="all">%s</button>' % esc(ui["filter_all"])]
    for g in GROUPS:
        chips.append('<button class="chip" data-filter="%s">%s</button>' % (g, esc(GROUPS[g][0 if loc == "en" else 1])))
    cards_html = []
    import unicodedata as _ud
    def _sortkey(t):
        return _ud.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    for p in sorted(PRODUCTS, key=lambda x: _sortkey(x[loc]["title"])):
        cards_html.append('<article class="card az-card" data-group="%s"><a href="%s"><span class="card-ico">%s</span><h3>%s</h3><p>%s</p></a></article>' % (
            p["group"], u(loc, "/products/" + p["slug"]), icon(GROUP_ICON[p["group"]]), esc(p[loc]["title"]), esc(p[loc]["claim"])))
    if loc == "fr":
        n_shown = "%d capacités affichées" % len(PRODUCTS)
        empty_t = "Aucun résultat"
        empty_d = "Aucune capacité ne correspond à ces filtres."
        empty_r = "Réinitialiser les filtres"
    else:
        n_shown = "%d capabilities shown" % len(PRODUCTS)
        empty_t = "No results"
        empty_d = "No capability matches these filters."
        empty_r = "Reset filters"
    inner = ('<div class="az-bar"><div class="chips">%s</div>'
             '<input class="az-search" type="search" placeholder="%s" data-az-search aria-label="%s"></div>'
             '<div class="grid cards" id="azGrid">%s</div>'
             '<p class="az-count" data-az-count aria-live="polite">%s</p>'
             '<div class="az-empty" data-az-empty hidden><h3>%s</h3><p>%s</p>'
             '<button type="button" class="btn btn-outline" data-az-reset>%s</button></div>') % (
        "".join(chips), esc(ui["search_placeholder"]), esc(ui["search_placeholder"]), "".join(cards_html),
        esc(n_shown), esc(empty_t), esc(empty_d), esc(empty_r))
    body += section("Catalogue A–Z" if loc == "fr" else "A–Z catalog", inner, cls="tight")
    return page(loc, "/products", title + BRAND_TAIL[loc],
                "All Harch Security products: network security, SASE and Zero Trust, endpoint and XDR, security operations, cloud security, identity security, AI security." if loc == "en" else "Tous les produits Harch Security : sécurité réseau, SASE et Zero Trust, terminaux et XDR, opérations de sécurité, sécurité du cloud, identités, IA.",
                body, [("Products", "/products")] if loc == "en" else [("Produits", "/products")])

def render_group_hub(loc, gslug):
    gname = GROUPS[gslug][0 if loc == "en" else 1]
    intro = GROUP_INTRO[gslug][loc == "fr"]
    ui = C.UI[loc]
    prods = [p for p in PRODUCTS if p["group"] == gslug]
    body = hero(loc, "Products" if loc == "en" else "Produits", gname, intro,
                u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/products"), ui["buttons"]["see_all_products"])
    lc = [(u(loc, "/products/" + p["slug"]), p[loc]["title"], p[loc]["claim"]) for p in prods]
    body += section(ui["sections"]["in_this_group"], link_cards(lc))
    sols = solutions_using(loc, gslug)
    if not sols:
        sols = [(s[loc]["title"], "/solutions/" + s["slug"]) for s in SOLUTIONS[:4]]
    sol_items = [(u(loc, h), t, "") for t, h in sols]
    body += section(ui["sections"]["related_solutions"], link_cards(sol_items), cls="alt")
    return page(loc, "/products/" + gslug, gname + BRAND_TAIL[loc], intro + (" Complete coverage across %d capabilities." % len(prods) if loc == "en" else " Couverture complète sur %d capacités." % len(prods)),
                body, [("Products" if loc == "en" else "Produits", "/products"), (gname, "/products/" + gslug)])

def render_product(loc, p):
    gname = GROUPS[p["group"]][0 if loc == "en" else 1]
    d = p[loc]; ui = C.UI[loc]
    body = hero(loc, gname, d["title"], d["claim"], u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/contact"), ui["buttons"]["expert"])
    body += section(None if False else "", '<div class="prose"><p>%s</p></div>' % esc(d["intro"]), cls="prose-sec")
    body += section(ui["sections"]["caps"], cards(d["caps"]))
    body += section(ui["sections"]["uses"], list_block(d["uses"]), cls="alt")
    sib = [q for q in PRODUCTS if q["group"] == p["group"] and q["slug"] != p["slug"]][:3]
    rel = [(u(loc, "/products/" + q["slug"]), q[loc]["title"], q[loc]["claim"]) for q in sib]
    if rel:
        body += section(ui["sections"]["related_products"], link_cards(rel))
    sols = solutions_using(loc, p["slug"])
    if sols:
        body += section(ui["sections"]["related_solutions"], link_cards([(u(loc, h), t, "") for t, h in sols]), cls="alt")
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    if p["slug"] in GBY:
        g = GBY[p["slug"]]
        body += section(C.UI[loc]["footer"]["glossary"],
                        '<p class="lede-center"><a class="text-link" href="%s">%s →</a></p>' % (u(loc, "/resources/glossary/" + g["slug"]), (C.UI[loc]["sections"]["what_is"].format(t=g[loc]["term"]))))
    return page(loc, "/products/" + p["slug"], d["title"] + BRAND_TAIL[loc], cut(d["claim"] + " " + d["intro"]),
                body, [("Products" if loc == "en" else "Produits", "/products"), (gname, "/products/" + p["group"]), (d["title"], None)])

def render_solutions_hub(loc):
    ui = C.UI[loc]
    body = hero(loc, "Solutions", C.UI[loc]["nav"]["solutions"],
                "Programs for the outcomes organizations actually pursue." if loc == "en" else "Des programmes pour les résultats réellement poursuivis.",
                u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/contact"), ui["buttons"]["contact"])
    lc = [(u(loc, "/solutions/" + s["slug"]), s[loc]["title"], s[loc]["claim"]) for s in SOLUTIONS]
    body += section("Use cases" if loc == "en" else "Cas d'usage", link_cards(lc))
    ind = [(u(loc, "/industries/" + i["slug"]), i[loc]["title"], i[loc]["claim"]) for i in INDUSTRIES]
    body += section(C.UI[loc]["nav"]["industries"], link_cards(ind), cls="alt")
    return page(loc, "/solutions", C.UI[loc]["nav"]["solutions"] + BRAND_TAIL[loc],
                "Outcome-driven security programs: Zero Trust, SASE, SOC modernization, cloud migration, ransomware defense, hybrid workforce, OT, AI." if loc == "en" else "Programmes de sécurité orientés résultats : Zero Trust, SASE, modernisation SOC, migration cloud, ransomware, main-d'œuvre hybride, OT, IA.",
                body, [("Solutions", "/solutions")])

def render_solution(loc, s):
    d = s[loc]; ui = C.UI[loc]
    body = hero(loc, "Solutions", d["title"], d["claim"], u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/contact"), ui["buttons"]["expert"])
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    body += section(ui["sections"]["caps"], cards(d["caps"]))
    body += section(ui["sections"]["uses"], list_block(d["uses"]), cls="alt")
    rel = resolve_related(loc, s["related"])
    if rel:
        body += section(ui["sections"]["related_products"] if all(x in BY for x in s["related"]) else ui["sections"]["related_products"], link_cards(rel))
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    return page(loc, "/solutions/" + s["slug"], d["title"] + BRAND_TAIL[loc], cut(d["claim"] + " " + d["intro"]),
                body, [("Solutions", "/solutions"), (d["title"], None)])

def render_industries_hub(loc):
    ui = C.UI[loc]
    body = hero(loc, "Industries" if loc == "en" else "Secteurs", C.UI[loc]["nav"]["industries"],
                "Security shaped by sector: threat profile, regulation and operational reality." if loc == "en" else "Une sécurité façonnée par le secteur : profil de menaces, réglementation et réalité opérationnelle.",
                u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/solutions"), ui["buttons"]["see_all_solutions"])
    lc = [(u(loc, "/industries/" + i["slug"]), i[loc]["title"], i[loc]["claim"]) for i in INDUSTRIES]
    body += section("By industry" if loc == "en" else "Par secteur", link_cards(lc))
    return page(loc, "/industries", C.UI[loc]["nav"]["industries"] + BRAND_TAIL[loc],
                "Sector security programs: financial services, healthcare, public sector, retail, manufacturing, energy, education, transportation, SMB." if loc == "en" else "Programmes sectoriels : services financiers, santé, secteur public, retail, industrie, énergie, enseignement, transport, PME.",
                body, [("Industries", "/industries")] if loc == "en" else [("Secteurs", "/industries")])

def render_industry(loc, i):
    d = i[loc]; ui = C.UI[loc]
    body = hero(loc, "Industries" if loc == "en" else "Secteurs", d["title"], d["claim"], u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/contact"), ui["buttons"]["expert"])
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    body += section("Security priorities" if loc == "en" else "Priorités de sécurité", cards(d["priorities"]))
    rel = resolve_related(loc, i["related"])
    body += section(ui["sections"]["related_products"], link_cards(rel), cls="alt")
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    return page(loc, "/industries/" + i["slug"], d["title"] + BRAND_TAIL[loc], cut(d["claim"] + " " + d["intro"]),
                body, [("Industries" if loc == "en" else "Secteurs", "/industries"), (d["title"], None)])

def render_services_hub(loc):
    ui = C.UI[loc]
    body = hero(loc, "Services", C.UI[loc]["nav"]["services"],
                "Professional and managed services that test, operate and respond." if loc == "en" else "Services professionnels et gérés qui testent, opèrent et répondent.",
                u(loc, "/contact"), ui["buttons"]["contact"], u(loc, "/get-started"), ui["topbar"]["get_started"])
    lc = [(u(loc, "/services/" + s["slug"]), s[loc]["title"], s[loc]["claim"]) for s in SERVICES]
    body += section("Service catalog" if loc == "en" else "Catalogue de services", link_cards(lc))
    body += section("Under attack?" if loc == "en" else "Sous attaque ?",
                    '<div class="incident-box"><div><h3>%s</h3><p>%s</p></div><a class="btn btn-light" href="%s">%s</a></div>' % (
                      "24/7 incident response" if loc == "en" else "Réponse aux incidents 24h/24",
                      "If an incident is in progress, contact us — incident mail is triaged first, at any hour." if loc == "en" else "Si un incident est en cours, écrivez-nous — le courrier incident est trié en premier, à toute heure.",
                      u(loc, "/services/incident-response"), ui["topbar"]["under_attack"]), cls="alt")
    return page(loc, "/services", C.UI[loc]["nav"]["services"] + BRAND_TAIL[loc],
                "Security services: 24/7 incident response, MDR, penetration testing, red team, tabletop exercises, compromise assessment, SOC assessment, vCISO, awareness training." if loc == "en" else "Services de sécurité : réponse aux incidents 24h/24, MDR, tests d'intrusion, red team, exercices tabletop, évaluation de compromission, évaluation SOC, vCISO, sensibilisation.",
                body, [("Services", "/services")])

def render_service(loc, s):
    d = s[loc]; ui = C.UI[loc]
    body = hero(loc, "Services", d["title"], d["claim"], u(loc, "/contact"), ui["buttons"]["contact"], u(loc, "/services"), ui["buttons"]["see_all_services"])
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    body += section("Deliverables" if loc == "en" else "Livrables", cards(d["deliver"]))
    body += section("Engagement model" if loc == "en" else "Modalités d'engagement",
                    '<div class="prose"><p>%s</p></div>' % esc(d["process"]), cls="alt")
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    return page(loc, "/services/" + s["slug"], d["title"] + BRAND_TAIL[loc], cut(d["claim"] + " " + d["intro"]),
                body, [("Services", "/services"), (d["title"], None)])

def render_resources_hub(loc):
    ui = C.UI[loc]
    body = hero(loc, "Resources" if loc == "en" else "Ressources", C.UI[loc]["nav"]["resources"],
                "Reference material: the glossary this industry runs on, and how to start." if loc == "en" else "Matériel de référence : le glossaire sur lequel tourne cette industrie, et comment démarrer.",
                u(loc, "/resources/glossary"), ui["footer"]["glossary"], u(loc, "/contact"), ui["buttons"]["contact"])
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
    body = hero(loc, "Resources" if loc == "en" else "Ressources", C.UI[loc]["footer"]["glossary"],
                "Plain definitions of the terms this industry runs on." if loc == "en" else "Des définitions claires des termes sur lesquels tourne cette industrie.",
                u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/resources"), ui["nav"]["resources"] if loc == "en" else ui["nav"]["resources"])
    items = []
    for g in GLOSSARY:
        items.append('<article class="term-card"><a href="%s"><span class="badge">%s</span><h3>%s</h3><p>%s</p></a></article>' % (
            u(loc, "/resources/glossary/" + g["slug"]), esc(g[loc]["category"]), esc(g[loc]["term"]), cut(g[loc]["definition"], 110)))
    body += section(None or "", '<div class="term-grid">%s</div>' % "".join(items), cls="tight")
    return page(loc, "/resources/glossary", C.UI[loc]["footer"]["glossary"] + BRAND_TAIL[loc],
                "Cybersecurity glossary: Zero Trust, SASE, SSE, ZTNA, NGFW, WAF, EDR, XDR, SIEM, SOAR, CSPM, CNAPP and more." if loc == "en" else "Glossaire de la cybersécurité : Zero Trust, SASE, SSE, ZTNA, NGFW, WAF, EDR, XDR, SIEM, SOAR, CSPM, CNAPP et plus.",
                body, [("Resources" if loc == "en" else "Ressources", "/resources"), (C.UI[loc]["footer"]["glossary"], "/resources/glossary")])

def render_glossary_term(loc, g):
    d = g[loc]; ui = C.UI[loc]
    body = hero(loc, "Glossary" if loc == "en" else "Glossaire", ui["sections"]["what_is"].format(t=d["term"]), None,
                u(loc, "/get-started"), ui["buttons"]["demo"], u(loc, "/resources/glossary"), ui["buttons"]["see_all_glossary"])
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p><h2>%s</h2><p>%s</p></div></div></section>' % (
        esc(d["definition"]), esc(ui["sections"]["why_matters"]), esc(d["why"]))
    rel = [(u(loc, "/resources/glossary/" + GBY[r]["slug"]), GBY[r][loc]["term"], GBY[r][loc]["category"]) for r in g["related"] if r in GBY]
    if rel:
        body += section(ui["sections"]["related_terms"], link_cards(rel), cls="alt")
    if g["slug"] in BY:
        p = BY[g["slug"]]
        body += section(ui["sections"]["related_products"], link_cards([(u(loc, "/products/" + p["slug"]), p[loc]["title"], p[loc]["claim"])]))
    return page(loc, "/resources/glossary/" + g["slug"], d["term"] + BRAND_TAIL[loc], cut(d["definition"] + " " + d["why"]),
                body, [("Resources" if loc == "en" else "Ressources", "/resources"), (C.UI[loc]["footer"]["glossary"], "/resources/glossary"), (d["term"], None)])

def render_partners_hub(loc):
    ui = C.UI[loc]
    body = hero(loc, "Partners", C.UI[loc]["nav"]["partners"],
                "Three ways to build on Harch capability: operate, integrate, distribute." if loc == "en" else "Trois façons de bâtir sur la capacité Harch : opérer, intégrer, distribuer.",
                u(loc, "/contact"), ui["buttons"]["contact"], u(loc, "/products"), ui["buttons"]["explore"])
    lc = [(u(loc, "/partners/" + p["slug"]), p[loc]["title"], p[loc]["claim"]) for p in M.PARTNERS]
    body += section("Partner programs" if loc == "en" else "Programmes partenaires", link_cards(lc))
    return page(loc, "/partners", C.UI[loc]["nav"]["partners"] + BRAND_TAIL[loc],
                "Harch Security partner programs: MSSP delivery, technology alliances, resellers and distributors." if loc == "en" else "Programmes partenaires Harch Security : delivery MSSP, alliances technologiques, revendeurs et distributeurs.",
                body, [("Partners", "/partners")] if loc == "en" else [("Partenaires", "/partners")])

def render_partner(loc, p):
    d = p[loc]; ui = C.UI[loc]
    body = hero(loc, "Partners", d["title"], d["claim"], u(loc, "/contact"), ui["buttons"]["contact"], u(loc, "/partners"), C.UI[loc]["nav"]["partners"])
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    body += section("Program" if loc == "en" else "Programme", cards(d["points"]))
    return page(loc, "/partners/" + p["slug"], d["title"] + BRAND_TAIL[loc], cut(d["claim"] + " " + d["intro"]),
                body, [("Partners" if loc == "en" else "Partenaires", "/partners"), (d["title"], None)])

def contact_form(loc, d):
    """Working contact form: inline validation, mailto compose, success state."""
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
        consent = "J'accepte que ces informations soient utilisées pour me répondre."
        send = "Préparer le message"
        note = "Votre messagerie s'ouvre avec le message prérempli — rien n'est envoyé depuis cette page."
        ok_t = "Message prêt"
        ok_d = "Votre messagerie s'ouvre avec le message prérempli. Si rien ne se passe :"
        ok_open = "Ouvrir ma messagerie"; ok_copy = "Copier l'adresse"; copied = "Adresse copiée"
        e_req = "Champ obligatoire"; e_mail = "Adresse e-mail invalide"; e_msg = "Quelques mots de contexte (20 caractères minimum)"
        ph_name = "Prénom et nom"; ph_mail = "prenom.nom@entreprise.com"; ph_co = "Nom de l'entreprise"; ph_msg = "Votre environnement, vos priorités, votre échéance…"
    else:
        h = "Write to us"
        lead = d["form_note"]
        f_name = "Full name"; f_mail = "Work email"; f_co = "Company"
        f_sec = "Sector"; f_top = "Topic"; f_msg = "Message"
        sec_def = "Pick a sector"; top_def = "Pick a topic"
        topics = [("demo", "Demo request"), ("audit", "Audit and advisory"),
                  ("incident", "Live incident"), ("partner", "Partnership"), ("other", "Other")]
        consent = "I agree that this information may be used to reply to me."
        send = "Prepare the message"
        note = "Your mail client opens with the message pre-filled — nothing is sent from this page."
        ok_t = "Message ready"
        ok_d = "Your mail client is opening with the message pre-filled. If nothing happens:"
        ok_open = "Open my mail client"; ok_copy = "Copy the address"; copied = "Address copied"
        e_req = "This field is required"; e_mail = "Invalid email address"; e_msg = "A few words of context (20 characters minimum)"
        ph_name = "First and last name"; ph_mail = "first.last@company.com"; ph_co = "Company name"; ph_msg = "Your environment, your priorities, your timeline…"
    opts = "".join('<option value="%s">%s</option>' % (esc(s), esc(t)) for s, t in ind_titles)
    tops = "".join('<option value="%s">%s</option>' % (v, esc(t)) for v, t in topics)
    strings = json.dumps({"mail": mail, "req": e_req, "mailbad": e_mail, "msgshort": e_msg,
                           "copied": copied, "topics": dict(topics)}, ensure_ascii=False)
    return ('<section class="section" id="contact-form-sec"><div class="container">'
            '<div class="cform-head"><h2>%s</h2><p class="lede">%s</p></div>'
            '<form class="cform" data-contact-form novalidate>'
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
            '<div class="field cform-span"><label for="cf-top">%s</label>'
            '<select id="cf-top" name="topic"><option value="demo">%s</option>%s</select>'
            '<p class="ferr" data-err></p></div>'
            '<div class="field cform-span"><label for="cf-msg">%s <b aria-hidden="true">*</b></label>'
            '<textarea id="cf-msg" name="message" rows="5" required minlength="20" placeholder="%s"></textarea>'
            '<p class="ferr" data-err></p></div>'
            '<div class="field cform-span cform-consent">'
            '<input type="checkbox" id="cf-ok" name="consent" required>'
            '<label for="cf-ok">%s <b aria-hidden="true">*</b></label>'
            '<p class="ferr" data-err></p></div>'
            '</div>'
            '<div class="cform-foot">'
            '<button type="submit" class="btn btn-primary btn-lg">%s</button>'
            '<p class="cform-note">%s</p>'
            '</div>'
            '</form>'
            '<div class="cform-ok" data-form-ok hidden>'
            '<span class="cform-ok-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg></span>'
            '<h3>%s</h3><p>%s</p>'
            '<div class="cform-ok-acts">'
            '<a class="btn btn-primary" data-mailto href="#">%s</a>'
            '<button type="button" class="btn btn-outline" data-copy>%s</button>'
            '</div></div>'
            '<script type="application/json" data-cform-strings>%s</script>'
            '</div></section>') % (
        esc(h), esc(lead),
        esc(f_name), esc(ph_name),
        esc(f_mail), esc(ph_mail),
        esc(f_co), esc(ph_co),
        esc(f_sec), esc(sec_def), opts,
        esc(f_top), esc(topics[0][1]), "".join(tops.split("</option>", 1)[1:]),
        esc(f_msg), esc(ph_msg),
        esc(consent),
        esc(send), esc(note),
        esc(ok_t), esc(ok_d), esc(ok_open), esc(ok_copy),
        strings)


def _company_body(loc, key):
    d = M.COMPANY[key][loc]; ui = C.UI[loc]
    body = hero(loc, "Company" if loc == "en" else "Entreprise", d["title"], d["intro"],
                u(loc, "/contact"), ui["buttons"]["contact"], u(loc, "/get-started"), ui["topbar"]["get_started"])
    if "body" in d:
        blocks = "".join('<div class="prose"><h2>%s</h2><p>%s</p></div>' % (esc(t), esc(x)) for t, x in d["body"])
        body += '<section class="section prose-sec"><div class="container">%s</div></section>' % blocks
    if "values" in d:
        body += section("Principles" if loc == "en" else "Principes", cards(d["values"]), cls="alt")
    if "points" in d:
        body += section("Details" if loc == "en" else "Détails", cards(d["points"]))
    if "apply" in d:
        body += '<section class="section alt"><div class="container"><div class="prose"><p><strong>%s</strong> — <a class="text-link" href="mailto:%s">%s</a></p></div></div></section>' % (
            esc(d["apply"]), C.SITE["email"], C.SITE["email"])
    if key == "contact":
        modes = cards(d["modes"], cls="grid cards cards-2")
        body += section("Channels" if loc == "en" else "Canaux", modes, cls="alt")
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
    body = hero(loc, "Legal" if loc == "en" else "Informations légales", d["title"], None, u(loc, "/contact"), C.UI[loc]["buttons"]["contact"])
    blocks = "".join('<div class="prose"><h2>%s</h2><p>%s</p></div>' % (esc(t), esc(x)) for t, x in d["sections"])
    body += '<section class="section prose-sec"><div class="container">%s</div></section>' % blocks
    path = "/" + key
    return page(loc, path, d["title"] + BRAND_TAIL[loc], d["sections"][0][1], body, [(d["title"], None)])

def render_get_started(loc):
    d = M.GET_STARTED[loc]; ui = C.UI[loc]
    hrefs = {"demo": u(loc, "/contact"), "scope": u(loc, "/contact"), "incident": u(loc, "/services/incident-response")}
    lc = [(hrefs[c[2]], c[0], c[1]) for c in d["cards"]]
    body = hero(loc, "Get started" if loc == "en" else "Démarrer", d["title"], d["claim"], u(loc, "/contact"), ui["buttons"]["contact"])
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    body += section("Three ways to move" if loc == "en" else "Trois façons d'avancer", link_cards(lc))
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
<link rel="canonical" href="https://harchsecurity.tech/en/">
<link rel="alternate" hreflang="en" href="https://harchsecurity.tech/en/">
<link rel="alternate" hreflang="fr" href="https://harchsecurity.tech/fr/">
<link rel="alternate" hreflang="x-default" href="https://harchsecurity.tech/en/">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta http-equiv="refresh" content="0; url=/en/">
</head>
<body>
<script>window.location.replace('/en/');</script>
<a href="/en/">Harch Security — English</a> · <a href="/fr/">Français</a>
</body>
</html>"""

def render_404():
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 — Harch Security</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/assets/css/main.css">
</head>
<body class="body-404">
<main class="wrap-404">
<a class="logo-404" href="/en/" aria-label="Harch Security">
<svg viewBox="0 0 24 24" aria-hidden="true"><defs><linearGradient id="hxg404" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0F8A5F"/><stop offset="1" stop-color="#0A5B41"/></linearGradient></defs><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96z" fill="url(#hxg404)"/><path d="M8.6 8.2v7.6M15.4 8.2v7.6M8.6 12h6.8" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" fill="none"/></svg>
<span>HARCH SECURITY</span></a>
<p class="code-404">404</p>
<h1>Page not found · Page introuvable</h1>
<p>The page you requested does not exist. La page demandée n'existe pas.</p>
<div class="cta-actions">
<a class="btn btn-primary" href="/en/">English site</a>
<a class="btn btn-ghost" href="/fr/">Site en français</a>
<a class="btn btn-ghost" href="/en/contact">Contact</a>
</div>
</main>
</body>
</html>"""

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

ROBOTS = """User-agent: *
Allow: /

Sitemap: https://harchsecurity.tech/sitemap.xml
"""

VERCEL = """{
  "cleanUrls": true,
  "buildCommand": "python3 site/src/harch/build_v4.py",
  "outputDirectory": "dist",
  "redirects": [
    { "source": "/", "has": [{ "type": "header", "key": "accept-language", "value": ".*fr.*" }], "destination": "/fr/", "statusCode": 302 },
    { "source": "/", "destination": "/en/", "statusCode": 302 },
    { "source": "/en", "destination": "/en/", "statusCode": 308 },
    { "source": "/fr", "destination": "/fr/", "statusCode": 308 }
  ],
  "headers": [
    { "source": "/(.*)", "headers": [
      { "key": "X-Content-Type-Options", "value": "nosniff" },
      { "key": "Referrer-Policy", "value": "strict-origin-when-cross-origin" }
    ] }
  ]
}
"""

README = """# Harch Security — harchsecurity.tech

Static bilingual (EN/FR) corporate site for Harch Security, generated from
structured data (see `docs/architecture.md` for the full information
architecture and `docs/ia-research-three-leaders.md` for the research that
informed it).

## Structure

- `index.html` — locale redirect (accept-language aware via `vercel.json`)
- `en/`, `fr/` — locale trees, full parity, hreflang-linked
- Sections: products (7 groups / 31 capabilities), solutions (8), industries
  (9), services (9), resources + glossary (26 terms), partners (3), company,
  get-started
- `sitemap.xml` — all URLs with EN/FR alternates
- `assets/` — shared CSS/JS

## Deployment

Vercel auto-deploys from `main`. `cleanUrls` is enabled; pages are written as
`<path>.html` and served at `<path>`.

## Regenerating

The generator lives in this repo at `site/src/harch/` and emits the tree
deterministically from its data modules:

    cd site/src/harch && python3 build_site.py        # rebuilds the whole tree
    python3 build_dictionary.py                      # regenerates docs/en-fr-dictionary.md

The builder auto-detects the output directory (nearest ancestor containing
`vercel.json`, i.e. the repo root); override with `HARCH_OUT=<dir>`.
The `site/` directory is excluded from deployment via `.vercelignore`.
"""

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
        for key in ("privacy", "terms"):
            W("%s/%s.html" % (loc, key), render_legal(loc, key)); entries.append(("/" + key, "0.3"))
        W("%s/get-started.html" % loc, render_get_started(loc)); entries.append(("/get-started", "0.9"))

    W("index.html", root_redirect())
    W("404.html", render_404())
    W("robots.txt", ROBOTS)
    W("vercel.json", VERCEL)
    # static assets from the generator's own assets/ (shipped with the repo)
    import shutil
    for sub in ("css", "js"):
        src = os.path.join(BASE, "assets", sub)
        dst = os.path.join(OUT, "assets", sub)
        os.makedirs(dst, exist_ok=True)
        for fn in os.listdir(src):
            shutil.copyfile(os.path.join(src, fn), os.path.join(dst, fn))
    # favicon from generator assets
    fav = os.path.join(BASE, "assets", "favicon.svg")
    if os.path.isfile(fav):
        shutil.copyfile(fav, os.path.join(OUT, "favicon.svg"))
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
