# -*- coding: utf-8 -*-
"""Harch Security — site builder: renders all pages, sitemap and root files."""

import datetime, os, re
import template as T
from template import (esc, u, page, hero, section, cards, link_cards, list_block, faq, breadcrumb, icon, GROUP_ICON, stats_band)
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
def render_home(loc):
    h = M.HOME[loc]; ui = C.UI[loc]
    body = hero(loc, h["eyebrow"], h["h1"], h["sub"],
                 u(loc, "/get-started"), ui["buttons"]["demo"],
                 u(loc, "/products"), ui["buttons"]["explore"])
    body += stats_band(loc)
    domains = []
    for g in GROUPS:
        gname = GROUPS[g][0 if loc == "en" else 1]
        n = len([p for p in PRODUCTS if p["group"] == g])
        domains.append((u(loc, "/products/" + g), gname, GROUP_INTRO[g][loc == "fr"]))
    body += section(h["pillars_title"], link_cards(domains), sub=h["pillars_sub"], cls="alt")
    sol = [(u(loc, "/solutions/" + s["slug"]), s[loc]["title"], s[loc]["claim"]) for s in SOLUTIONS[:6]]
    sol.append((u(loc, "/solutions"), ui["buttons"]["see_all_solutions"],
                "All eight outcome-driven programs, side by side." if loc == "en" else "Les huit programmes orientés résultats, présentés côte à côte."))
    body += section(C.UI[loc]["nav"]["solutions"], link_cards(sol), sub=h["solutions_intro"])
    srv = [(u(loc, "/services/" + s["slug"]), s[loc]["title"], s[loc]["claim"]) for s in SERVICES[:4]]
    body += section(C.UI[loc]["nav"]["services"], link_cards(srv), sub=h["services_intro"], cls="alt")
    terms = [(u(loc, "/resources/glossary/" + g["slug"]), g[loc]["term"], g[loc]["definition"]) for g in GLOSSARY[:6]]
    body += section(C.UI[loc]["footer"]["glossary"], link_cards(terms), sub=h["glossary_intro"])
    return page(loc, "", "Harch Security — " + C.UI[loc]["topbar"]["tagline"], C.UI[loc]["meta_desc_home"], body, [], is_home=True)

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
    for p in sorted(PRODUCTS, key=lambda x: x[loc]["title"]):
        cards_html.append('<article class="card az-card" data-group="%s"><a href="%s"><span class="card-ico">%s</span><h3>%s</h3><p>%s</p></a></article>' % (
            p["group"], u(loc, "/products/" + p["slug"]), icon(GROUP_ICON[p["group"]]), esc(p[loc]["title"]), esc(p[loc]["claim"])))
    inner = ('<div class="az-bar"><div class="chips">%s</div>'
             '<input class="az-search" type="search" placeholder="%s" data-az-search aria-label="%s"></div>'
             '<div class="grid cards" id="azGrid">%s</div>') % ("".join(chips), esc(ui["search_placeholder"]), esc(ui["search_placeholder"]), "".join(cards_html))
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
        modes = cards(d["modes"])
        note = ('<section class="section alt"><div class="container"><div class="contact-mail"><p>%s</p>'
                '<a class="btn btn-primary" href="mailto:%s">%s</a></div></div></section>') % (
                esc(d["form_note"]), C.SITE["email"], C.SITE["email"])
        body += section("Channels" if loc == "en" else "Canaux", modes) + note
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
<svg viewBox="0 0 32 32" fill="none" aria-hidden="true"><defs><linearGradient id="hxg404" x1="6" y1="4" x2="26" y2="28" gradientUnits="userSpaceOnUse"><stop stop-color="#00E0FF"/><stop offset="1" stop-color="#3D8BFF"/></linearGradient></defs><path d="M16 2.4 27.4 9v14L16 29.6 4.6 23V9Z" fill="url(#hxg404)"/><path d="M11.4 9.8v12.4M20.6 9.8v12.4M11.4 16h9.2" stroke="#05070D" stroke-width="3" stroke-linecap="square"/></svg>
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
    W("README.md", README)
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
    W("README.md", README)

    n_html = len(entries) * 2
    print("HTML pages per locale: %d — total: %d" % (len(entries), n_html))
    print("Sitemap URLs: %d" % (len(entries) * 2))
    import subprocess
    files = int(subprocess.run(["bash", "-c", "find %s -type f | wc -l" % OUT], capture_output=True, text=True).stdout.strip())
    print("Total files written under site/: %d" % files)

if __name__ == "__main__":
    main()
