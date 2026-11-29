# -*- coding: utf-8 -*-
"""Harch Security v2 — site generator.
Builds the full EN+FR static site (pages, assets, sitemap, robots, vercel.json, search index)."""
import os, re, sys, html, json, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n import (SITE, COMPANY, NAV, CTA, T, FOOTER, LAUNCH_STATUS, PRODUCT_FAMILIES,
                  SOLUTION_NEEDS, SOLUTION_INDUSTRIES, SERVICES, RESOURCES, COMPANY_LINKS)
from content_core import HOMES, PLATFORM, PRODUCTS_DIR, FAMILIES, DETAILS, DETAIL_PAGES
from content_solutions import (SOLUTIONS_DIR, NEEDS, INDUSTRIES, SERVICES_DIR, SERVICE_PAGES)
from content_resources import (RESOURCES_DIR, BLOG_DIR, ARTICLES, LEARNING_DIR, EXPLAINERS,
                               DOCS_DIR, PARTNERS, PRICING, COMPANY_DIR, COMPANY_PAGES, SUPPORT,
                               SEARCH, LEGAL, NOT_FOUND)
from style import CSS
from app_js import JS

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "site")
OUT = os.path.normpath(OUT)

ROUTES = []          # {path, lang, kind, title, desc, trail, data, file}
def add(path, lang, kind, c, trail, extra=None):
    d = c[lang]
    ROUTES.append({"path": path, "lang": lang, "kind": kind, "title": d["title"],
                   "desc": d["desc"], "trail": trail, "data": d, "extra": extra or {}})

def esc(s): return html.escape(s, quote=True)
def fpath(path):
    """URL path -> relative file path in site tree."""
    if path in ("/en/", "/fr/"):
        return path.strip("/") + "/index.html"
    return path.lstrip("/") + ".html"

# ---------------------------------------------------------------- route assembly
FAM_LABEL = {s: (en, fr) for s, en, fr, _, _ in PRODUCT_FAMILIES}
NEED_LABEL = {s: (en, fr) for s, en, fr in SOLUTION_NEEDS}
IND_LABEL = {s: (en, fr) for s, en, fr in SOLUTION_INDUSTRIES}
SER_LABEL = {s: (en, fr) for s, en, fr in SERVICES}

for lang in ("en", "fr"):
    L = f"/{lang}"
    P = lambda x: f"/{lang}{x}"
    lbl = lambda pair: pair[0] if lang == "en" else pair[1]
    home_trail = [(P("/"), T[lang]["home"])]
    add(P("/"), lang, "home", HOMES, [], {})

    add(P("/platform"), lang, "standard", PLATFORM,
        [(P("/platform"), PLATFORM[lang]["h1"])])

    add(P("/products"), lang, "directory_products", PRODUCTS_DIR,
        [(P("/products"), PRODUCTS_DIR[lang]["h1"])])
    for slug, en, fr, _, _ in PRODUCT_FAMILIES:
        trail = [home_trail[0], (P("/products"), PRODUCTS_DIR[lang]["h1"]), (P(f"/products/{slug}"), lbl(FAM_LABEL[slug]))]
        add(P(f"/products/{slug}"), lang, "standard", FAMILIES[slug], trail, {"family": slug})

    for parent, slugs in DETAILS.items():
        for slug in slugs:
            c = DETAIL_PAGES[slug]
            trail = [home_trail[0], (P("/products"), PRODUCTS_DIR[lang]["h1"]),
                     (P(f"/products/{parent}"), lbl(FAM_LABEL[parent])), (P(f"/products/{parent}/{slug}"), c[lang]["h1"])]
            add(P(f"/products/{parent}/{slug}"), lang, "standard", c, trail, {"family": parent, "detail": slug})

    add(P("/solutions"), lang, "directory_solutions", SOLUTIONS_DIR,
        [(P("/solutions"), SOLUTIONS_DIR[lang]["h1"])])
    for slug, en, fr in SOLUTION_NEEDS:
        trail = [home_trail[0], (P("/solutions"), SOLUTIONS_DIR[lang]["h1"]), (P(f"/solutions/{slug}"), lbl(NEED_LABEL[slug]))]
        add(P(f"/solutions/{slug}"), lang, "standard", NEEDS[slug], trail, {"need": slug})
    for slug, en, fr in SOLUTION_INDUSTRIES:
        trail = [home_trail[0], (P("/solutions"), SOLUTIONS_DIR[lang]["h1"]), (P(f"/solutions/industries/{slug}"), lbl(IND_LABEL[slug]))]
        add(P(f"/solutions/industries/{slug}"), lang, "standard", INDUSTRIES[slug], trail, {"industry": slug})

    add(P("/services"), lang, "directory_services", SERVICES_DIR,
        [(P("/services"), SERVICES_DIR[lang]["h1"])])
    for slug, en, fr in SERVICES:
        trail = [home_trail[0], (P("/services"), SERVICES_DIR[lang]["h1"]), (P(f"/services/{slug}"), lbl(SER_LABEL[slug]))]
        add(P(f"/services/{slug}"), lang, "standard", SERVICE_PAGES[slug], trail, {"service": slug})

    add(P("/resources"), lang, "directory_resources", RESOURCES_DIR,
        [(P("/resources"), RESOURCES_DIR[lang]["h1"])])
    add(P("/blog"), lang, "directory_blog", BLOG_DIR,
        [home_trail[0], (P("/resources"), RESOURCES_DIR[lang]["h1"]), (P("/blog"), BLOG_DIR[lang]["h1"])])
    for slug, c in ARTICLES.items():
        trail = [home_trail[0], (P("/resources"), RESOURCES_DIR[lang]["h1"]), (P("/blog"), BLOG_DIR[lang]["h1"]), (P(f"/blog/{slug}"), c[lang]["h1"])]
        add(P(f"/blog/{slug}"), lang, "article", c, trail)
    add(P("/learning"), lang, "directory_learning", LEARNING_DIR,
        [home_trail[0], (P("/resources"), RESOURCES_DIR[lang]["h1"]), (P("/learning"), LEARNING_DIR[lang]["h1"])])
    for slug, c in EXPLAINERS.items():
        trail = [home_trail[0], (P("/resources"), RESOURCES_DIR[lang]["h1"]), (P("/learning"), LEARNING_DIR[lang]["h1"]), (P(f"/learning/{slug}"), c[lang]["h1"])]
        add(P(f"/learning/{slug}"), lang, "article", c, trail)
    add(P("/docs"), lang, "docs", DOCS_DIR,
        [home_trail[0], (P("/resources"), RESOURCES_DIR[lang]["h1"]), (P("/docs"), DOCS_DIR[lang]["h1"])])

    add(P("/partners"), lang, "standard", PARTNERS, [(P("/partners"), PARTNERS[lang]["h1"])])
    add(P("/pricing"), lang, "pricing", PRICING, [(P("/pricing"), PRICING[lang]["h1"])])

    add(P("/company"), lang, "directory_company", COMPANY_DIR, [(P("/company"), COMPANY_DIR[lang]["h1"])])
    for slug, en, fr in COMPANY_LINKS:
        c = COMPANY_PAGES[slug]
        trail = [home_trail[0], (P("/company"), COMPANY_DIR[lang]["h1"]), (P(f"/company/{slug}"), c[lang]["h1"])]
        add(P(f"/company/{slug}"), lang, "text", c, trail)
    add(P("/support"), lang, "standard", SUPPORT, [(P("/support"), SUPPORT[lang]["h1"])])
    add(P("/search"), lang, "search", SEARCH, [(P("/search"), SEARCH[lang]["h1"])])
    add(P("/legal"), lang, "text", LEGAL, [(P("/legal"), LEGAL[lang]["h1"])])

BY_PATH = {r["path"]: r for r in ROUTES}
ROUTE_PATHS = set(BY_PATH)

# ---------------------------------------------------------------- related links
SOL_FAM = {"zero-trust-migration": ["identity-security", "sase-zero-trust"],
           "ransomware-resilience": ["endpoint-security", "security-operations"],
           "cloud-migration-security": ["cloud-security"],
           "compliance-readiness": ["data-security", "cloud-security"],
           "soc-modernization": ["security-operations"],
           "ai-security": ["application-security", "data-security"]}
IND_FAM = {"financial-services": ["identity-security", "application-security"],
           "healthcare": ["endpoint-security", "network-security"],
           "public-sector": ["identity-security", "data-security"],
           "retail": ["application-security"],
           "manufacturing": ["network-security"],
           "technology": ["cloud-security", "application-security"]}

def link(lang, url, label): return (url, label)

def related_for(r):
    lang, ex, d = r["lang"], r["extra"], r["data"]
    P = lambda x: f"/{lang}{x}"
    L = lambda s, pairs: (pairs[0] if lang == "en" else pairs[1])
    rel = []
    if "family" in ex:
        slug = ex["family"]
        for child in DETAILS.get(slug, []):
            rel.append((P(f"/products/{slug}/{child}"), DETAIL_PAGES[child][lang]["h1"]))
        fam_to_sol = {"identity-security": "zero-trust-migration", "endpoint-security": "ransomware-resilience",
                      "cloud-security": "cloud-migration-security", "security-operations": "soc-modernization",
                      "application-security": "ai-security", "data-security": "compliance-readiness"}
        s2 = fam_to_sol.get(slug)
        if s2:
            pair = NEED_LABEL[s2]
            rel.append((P(f"/solutions/{s2}"), pair[0] if lang == "en" else pair[1]))
        if len(rel) < 4:
            rel.append((P("/services/security-assessment"), SERVICE_PAGES["security-assessment"][lang]["h1"]))
    if "detail" in ex:
        slug = ex["family"]
        rel.insert(0, (P(f"/products/{slug}"), L(slug, FAM_LABEL[slug])))
    if "need" in ex or "industry" in ex:
        key = ex.get("need") or ex.get("industry")
        fams = (SOL_FAM if "need" in ex else IND_FAM)[key]
        for f2 in fams[:2]:
            rel.append((P(f"/products/{f2}"), L(f2, FAM_LABEL[f2])))
        rel.append((P("/services/security-assessment"), SERVICE_PAGES["security-assessment"][lang]["h1"]))
    if "service" in ex:
        slug = ex["service"]
        pairs = [("zero-trust-migration", "Zero Trust migration", "Migration Zero Trust"),
                 ("soc-modernization", "SOC modernization", "Modernisation du SOC"),
                 ("ransomware-resilience", "Ransomware resilience", "Résilience au ransomware"),
                 ("ai-security", "AI security", "Sécurité de l’IA")]
        for s2, e2, f2 in pairs[:2]:
            rel.append((P(f"/solutions/{s2}"), e2 if lang == "en" else f2))
        rel.append((P("/products"), PRODUCTS_DIR[lang]["h1"]))
    if r["kind"] == "article" or r["kind"] in ("article",):
        for s2 in ["what-is-zero-trust", "what-is-xdr", "what-is-sase", "what-is-attack-surface-management"]:
            if r["path"].endswith(s2): continue
            rel.append((P(f"/learning/{s2}"), EXPLAINERS[s2][lang]["h1"]))
            if len(rel) >= 3: break
    if not rel:
        rel = [(P("/platform"), PLATFORM[lang]["h1"]),
               (P("/products"), PRODUCTS_DIR[lang]["h1"]),
               (P("/company/contact-sales"), COMPANY_PAGES["contact-sales"][lang]["h1"])]
    return rel[:6]

# ---------------------------------------------------------------- chrome
def lang_alt(path, lang):
    other = "fr" if lang == "en" else "en"
    if path in ("/en/", "/fr/"):
        return f"/{other}/"
    stripped = path[3:] if path[:3] == f"/{lang}/" else None
    return f"/{other}{path[3:]}"

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="6" fill="#101114"/><path d="M20 16v32M44 16v32M20 32h24" stroke="#c6a15b" stroke-width="5" stroke-linecap="square"/></svg>"""

def brand_mark():
    return f'<svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="6" fill="#c6a15b"/><path d="M20 16v32M44 16v32M20 32h24" stroke="#101114" stroke-width="6" stroke-linecap="square"/></svg>'

def panel(lang, kind):
    P = lambda x: f"/{lang}{x}"
    L = lambda pairs: pairs[0] if lang == "en" else pairs[1]
    t = T[lang]
    if kind == "products":
        fams = [(s, e, f, eb, fb) for s, e, f, eb, fb in PRODUCT_FAMILIES]
        half = (len(fams) + 1) // 2
        col1 = "".join(f'<a href="{P(f"/products/{s}")}"><b>{e if lang=="en" else f}</b><span>{eb if lang=="en" else fb}</span></a>' for s, e, f, eb, fb in fams[:half])
        col2 = "".join(f'<a href="{P(f"/products/{s}")}"><b>{e if lang=="en" else f}</b><span>{eb if lang=="en" else fb}</span></a>' for s, e, f, eb, fb in fams[half:])
        return f'<div class="panel" role="menu"><div class="cols"><div>{col1}</div><div>{col2}</div><div><h5>{t["nav_all_products"]}</h5><a href="{P("/platform")}"><b>{PLATFORM[lang]["h1"]}</b></a><a href="{P("/pricing")}"><b>{PRICING[lang]["h1"]}</b></a></div></div><div class="all"><a href="{P("/products")}">{t["nav_all_products"]} →</a></div></div>'
    if kind == "solutions":
        c1 = "".join(f'<a href="{P(f"/solutions/{s}")}"><b>{e if lang=="en" else f}</b></a>' for s, e, f in SOLUTION_NEEDS)
        c2 = "".join(f'<a href="{P(f"/solutions/industries/{s}")}"><b>{e if lang=="en" else f}</b></a>' for s, e, f in SOLUTION_INDUSTRIES)
        return f'<div class="panel" role="menu"><div class="cols"><div><h5>{t["nav_by_need"]}</h5>{c1}</div><div><h5>{t["nav_by_industry"]}</h5>{c2}</div><div><h5>{t["nav_all_services"]}</h5><a href="{P("/services/managed-detection-response")}"><b>{SERVICES[0][1] if lang=="en" else SERVICES[0][2]}</b></a><a href="{P("/services/incident-response")}"><b>{SERVICES[1][1] if lang=="en" else SERVICES[1][2]}</b></a></div></div><div class="all"><a href="{P("/solutions")}">{t["nav_all_solutions"]} →</a></div></div>'
    if kind == "services":
        ms = SERVICES[0:2]; ps = SERVICES[2:4]
        c1 = "".join(f'<a href="{P(f"/services/{s}")}"><b>{e if lang=="en" else f}</b></a>' for s, e, f in ms)
        c2 = "".join(f'<a href="{P(f"/services/{s}")}"><b>{e if lang=="en" else f}</b></a>' for s, e, f in ps)
        return f'<div class="panel" role="menu"><div class="cols"><div><h5>{t["nav_all_services"]}</h5>{c1}</div><div><h5>&nbsp;</h5>{c2}</div><div><h5>{t["nav_training"]}</h5><a href="{P("/learning")}"><b>{RESOURCES[1][1] if lang=="en" else RESOURCES[1][2]}</b></a></div></div><div class="all"><a href="{P("/services")}">{t["nav_all_services"]} →</a></div></div>'
    if kind == "resources":
        c1 = "".join(f'<a href="{P(f"/{s2}")}"><b>{e if lang=="en" else f}</b></a>' for s2, e, f in RESOURCES)
        feats = list(ARTICLES.items())[:2] + list(EXPLAINERS.items())[:1]
        c2 = "".join(f'<a href="{P(f"/blog/{s2}") if s2 in ARTICLES else P(f"/learning/{s2}")}"><b>{c[lang]["h1"]}</b></a>' for s2, c in feats)
        return f'<div class="panel" role="menu"><div class="cols"><div><h5>{t["nav_all_resources"]}</h5>{c1}</div><div><h5>{t["nav_featured"]}</h5>{c2}</div></div><div class="all"><a href="{P("/resources")}">{t["nav_all_resources"]} →</a></div></div>'
    if kind == "company":
        c1 = "".join(f'<a href="{P(f"/company/{s}")}"><b>{e if lang=="en" else f}</b></a>' for s, e, f in COMPANY_LINKS)
        extra = [(P("/support"), SUPPORT[lang]["h1"]), (P("/partners"), PARTNERS[lang]["h1"]), (P("/legal"), LEGAL[lang]["h1"])]
        c2 = "".join(f'<a href="{u}"><b>{l}</b></a>' for u, l in extra)
        return f'<div class="panel" role="menu"><div class="cols"><div><h5>{FOOTER[lang]["company"]}</h5>{c1}</div><div><h5>{FOOTER[lang]["support"]}</h5>{c2}</div></div></div>'
    return ""

def header(lang, path):
    P = lambda x: f"/{lang}{x}"
    other = "fr" if lang == "en" else "en"
    other_path = lang_alt(path, lang)
    t = T[lang]
    nav = ""
    for item in NAV[lang]:
        url, label, pk = item["url"], item["label"], item.get("panel")
        cur = ' aria-current="page"' if path == url else ""
        if pk:
            nav += f'<div><button class="top" aria-expanded="false" aria-haspopup="true"{cur}>{esc(label)}</button>{panel(lang, pk)}</div>'
        else:
            nav += f'<div><a class="top" href="{url}"{cur}>{esc(label)}</a></div>'
    mob = ""
    for item in NAV[lang]:
        label, url, pk = item["label"], item["url"], item.get("panel")
        if pk:
            mob += f'<details><summary>{esc(label)}</summary><div class="mlist">{panel(lang, pk)}</div></details>'
        else:
            mob += f'<div class="mlist" style="padding:0"><a href="{url}" style="font-size:16px;padding:16px 0;display:block">{esc(label)}</a></div>'
    langs = ""
    for code, nm in ((lang, lang.upper()), (other, other.upper())):
        cls = "on" if code == lang else ""
        tgt = path if code == lang else other_path
        langs += f'<a class="{cls}" hreflang="{code}" href="{tgt}">{nm}</a>'
    search_label = t.get("search_short") or "Search"
    return f'''<header class="hd"><div class="wrap hd-i">
<a class="logo" href="{P("/")}">{brand_mark()}<span>HARCH&nbsp;SECURITY</span></a>
<nav class="main" aria-label="Primary">{nav}</nav>
<div class="hd-act">
<a class="ic" href="{P("/search")}" aria-label="{search_label}">
<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.35-4.35"/></svg><span>{search_label}</span></a>
<span class="langs" aria-label="{t["lang_label"]}">{langs}</span>
<a class="btn btn-gold" href="{P("/company/contact-sales")}">{esc(CTA[lang]["primary"])}</a>
<button class="burger" aria-expanded="false" aria-controls="mobmenu" aria-label="{t["menu"]}">☰ {esc(t["menu"])}</button>
</div></div>
<div class="mob" id="mobmenu">{mob}</div></header>'''

def footer(lang):
    P = lambda x: f"/{lang}{x}"
    f = FOOTER[lang]
    def col(title, links):
        lis = "".join(f'<li><a href="{u}">{esc(l)}</a></li>' for u, l in links)
        return f"<div><h5>{esc(title)}</h5><ul>{lis}</ul></div>"
    fams = [(P(f"/products/{s}"), e if lang == "en" else fr) for s, e, fr, _, _ in PRODUCT_FAMILIES]
    needs = [(P(f"/solutions/{s}"), e if lang == "en" else fr) for s, e, fr in SOLUTION_NEEDS]
    inds = [(P(f"/solutions/industries/{s}"), e if lang == "en" else fr) for s, e, fr in SOLUTION_INDUSTRIES]
    serv = [(P(f"/services/{s}"), e if lang == "en" else fr) for s, e, fr in SERVICES]
    res = [(P(f"/{s}"), e if lang == "en" else fr) for s, e, fr in RESOURCES] + [(P("/search"), SEARCH[lang]["h1"])]
    comp = [(P(f"/company/{s}"), e if lang == "en" else fr) for s, e, fr in COMPANY_LINKS] + \
           [(P("/support"), SUPPORT[lang]["h1"]), (P("/partners"), PARTNERS[lang]["h1"]),
            (P("/pricing"), PRICING[lang]["h1"]), (P("/legal"), LEGAL[lang]["h1"])]
    yr = datetime.date.today().year
    return f'''<footer class="ft"><div class="wrap">
<div class="ft-grid">
<div class="brand"><a class="logo" href="{P("/")}">{brand_mark()}<span>HARCH&nbsp;SECURITY</span></a><p>{esc(f["tagline"])}</p></div>
{col(f["products"], fams[:6])}{col(f["solutions"], needs + inds[:3])}{col(f["services"], serv)}
{col(f["resources"], res)}{col(f["company"], comp)}
</div>
<div class="ft-bot"><span>© {yr} Harch Security. {esc(f["rights"])}</span><a href="{P("/legal")}">{esc(f["legal"])}</a><a href="{lang_alt(f"/{lang}/", lang)}" hreflang="{"fr" if lang=="en" else "en"}">{"Français" if lang=="en" else "English"}</a></div>
</div></footer>'''

def breadcrumbs(lang, trail):
    if not trail: return ""
    t = T[lang]
    lis = ""
    for i, (u, l) in enumerate(trail[:-1]):
        lis += f'<li><a href="{u}">{esc(l)}</a></li>'
    lis += f'<li aria-current="page">{esc(trail[-1][1])}</li>'
    return f'<div class="wrap"><nav class="crumbs" aria-label="{t["breadcrumb_aria"]}"><ol>{lis}</ol></nav></div>'

def status(lang, code):
    if not code: return ""
    s = LAUNCH_STATUS[code]
    cls = "st " + ("avail" if code == "avail" else "dev" if code == "dev" else "road")
    return f'<span class="{cls}"><i></i>{esc(s[lang])}</span>'

def cta_band(lang):
    t = T[lang]
    P = lambda x: f"/{lang}{x}"
    return f'''<section class="cta"><div class="wrap-c">
<h2>{esc(t["cta_band_h"])}</h2><p>{esc(t["cta_band_p"])}</p>
<div class="acts"><a class="btn btn-gold" href="{P("/company/contact-sales")}">{esc(t["cta_band_primary"])}</a>
<a class="btn btn-ghost" href="{P("/company/contact-sales")}">{esc(t["cta_band_secondary"])}</a></div>
</div></section>'''

def related_grid(lang, rel):
    t = T[lang]
    cards = "".join(f'<a class="card" href="{u}"><span class="t">{esc(l)}</span><span class="go">{t["learn_more"]} →</span></a>' for u, l in rel)
    return f'<section class="sec-paper"><div class="wrap-w"><h2>{esc(t["related_h"])}</h2><div class="grid g3">{cards}</div></div></section>'

def faq_block(lang, faqs):
    t = T[lang]
    ds = "".join(f'<details><summary>{esc(q)}</summary><div class="a"><p>{esc(a)}</p></div></details>' for q, a in faqs)
    return f'<section class="sec-light"><div class="wrap-c"><h2>{esc(t["faq_h"])}</h2><div class="faq">{ds}</div></div></section>'

def covers_block(lang, covers, heading=None):
    t = T[lang]
    h = heading or t["what_covers"]
    lis = "".join(f"<li>{esc(c)}</li>" for c in covers)
    return f'<section class="sec-paper"><div class="wrap-w"><h2 class="rv">{esc(h)}</h2><ul class="cov">{lis}</ul></div></section>'

def approach_block(lang, approach):
    t = T[lang]
    return f'<section class="sec-dark"><div class="wrap-c"><h2 class="rv">{esc(t["approach_h"])}</h2><p class="sub">{esc(approach)}</p></div></section>'

def hero(lang, d, trail=None, badge=""):
    t = T[lang]
    eyebrow = trail[-2][1] if trail and len(trail) > 1 else (d.get("h1", ""))
    P = lambda x: f"/{lang}{x}"
    lede = d.get("lede", "")
    return f'''<section class="hero"><div class="wrap-c">
<p class="eyebrow">{esc(eyebrow)}</p>
<h1>{esc(d["h1"])}</h1>
<p class="lede">{esc(lede)}</p>
{badge}
<div class="acts"><a class="btn btn-gold" href="{P("/company/contact-sales")}">{esc(t["cta_band_primary"])}</a>
<a class="btn btn-ghost" href="{P("/platform")}">{esc(PLATFORM[lang]["h1"])}</a></div>
</div></section>'''

# ---------------------------------------------------------------- page kinds
def page_home(lang, r):
    d, t = r["data"], T[lang]
    P = lambda x: f"/{lang}{x}"
    fam_cards = "".join(f'''<a class="card rv" href="{P(f"/products/{s}")}"><span class="t">{e if lang=="en" else fr}</span><span class="d">{eb if lang=="en" else fb}</span><span class="go">{t["learn_more"]} →</span></a>''' for s, e, fr, eb, fb in PRODUCT_FAMILIES)
    sol_cards = "".join(f'<a class="card rv" href="{P(f"/solutions/{s}")}"><span class="t">{e if lang=="en" else fr}</span><span class="go">{t["learn_more"]} →</span></a>' for s, e, fr in SOLUTION_NEEDS)
    sol_cards += "".join(f'<a class="card rv" href="{P(f"/solutions/industries/{s}")}"><span class="t">{e if lang=="en" else fr}</span><span class="go">{t["learn_more"]} →</span></a>' for s, e, fr in SOLUTION_INDUSTRIES)
    serv_cards = "".join(f'<a class="card rv" href="{P(f"/services/{s}")}"><span class="st avail"><i></i>{LAUNCH_STATUS["avail"][lang]}</span><span class="t">{e if lang=="en" else fr}</span><span class="go">{t["learn_more"]} →</span></a>' for s, e, fr in SERVICES)
    fam_lis = "".join(f"<li>{esc(c)}</li>" for c in PLATFORM[lang]["covers"])
    res_cards = "".join(f'<a class="card rv" href="{P(f"/{s}")}"><span class="t">{e if lang=="en" else fr}</span><span class="go">{t["learn_more"]} →</span></a>' for s, e, fr in RESOURCES)
    return f'''<section class="hero"><div class="wrap-c">
<p class="eyebrow">HARCH SECURITY</p>
<h1>{esc(d["h1"])}</h1>
<p class="lede">{esc(d["lede"])}</p>
<div class="acts"><a class="btn btn-gold" href="{P("/company/contact-sales")}">{esc(CTA[lang]["primary"])}</a>
<a class="btn btn-ghost" href="{P("/platform")}">{esc(PLATFORM[lang]["h1"])}</a></div>
</div></section>
<section class="sec-light"><div class="wrap-w"><p class="kicker">{esc(d["pillars_h"])}</p><h2 class="rv">{esc(d["pillars_h"])}</h2><p class="sub">{esc(d["pillars_p"])}</p><div class="grid g3">{fam_cards}</div></div></section>
<section class="sec-paper"><div class="wrap-w"><h2 class="rv">{esc(d["solutions_h"])}</h2><p class="sub">{esc(d["solutions_p"])}</p><div class="grid g3">{sol_cards}</div></div></section>
<section class="sec-dark"><div class="wrap-w"><h2 class="rv">{esc(d["services_h"])}</h2><p class="sub">{esc(d["services_p"])}</p><div class="grid g3">{serv_cards}</div></div></section>
<section class="sec-light"><div class="wrap-w"><h2 class="rv">{esc(d["platform_h"])}</h2><p class="sub">{esc(d["platform_p"])}</p>
<ul class="cov" style="margin-top:var(--s6)">{fam_lis}</ul></div></section>
<section class="sec-paper"><div class="wrap-w"><h2 class="rv">{esc(d["resources_h"])}</h2><p class="sub">{esc(d["resources_p"])}</p><div class="grid g3">{res_cards}</div></div></section>
{cta_band(lang)}'''

def covers_block_raw(lang, covers, _):
    lis = "".join(f"<li>{esc(c)}</li>" for c in covers)
    return f'<ul class="cov">{lis}</ul>'

def page_standard(lang, r):
    d = r["data"]
    parts = [hero(lang, d, r["trail"], status(lang, d.get("status")))]
    intro = d.get("intro")
    if intro:
        parts.append(f'<section class="sec-light"><div class="wrap-c"><p class="lede" style="font-size:20px;color:#3d3a2f">{esc(intro)}</p></div></section>')
    for h, p in d.get("sections", []):
        parts.append(f'<section class="sec-light"><div class="wrap-c"><h2>{esc(h)}</h2><p class="sub">{esc(p)}</p></div></section>')
    if d.get("covers"):
        parts.append(covers_block(lang, d["covers"]))
    if d.get("approach"):
        parts.append(approach_block(lang, d["approach"]))
    if d.get("faq"):
        parts.append(faq_block(lang, d["faq"]))
    parts.append(related_grid(lang, related_for(r)))
    parts.append(cta_band(lang))
    return "".join(parts)

def directory_cards(lang, items, show_status=False):
    out = ""
    for u, l, stt in items:
        badge = status(lang, stt) if show_status and stt else ""
        out += f'<a class="card rv" href="{u}">{badge}<span class="t">{esc(l)}</span><span class="go">{T[lang]["learn_more"]} →</span></a>'
    return out

def page_directory(lang, r):
    d = r["data"]
    P = lambda x: f"/{lang}{x}"
    t = T[lang]
    kind = r["kind"]
    if kind == "directory_products":
        items = [(P(f"/products/{s}"), e if lang == "en" else fr, "dev") for s, e, fr, _, _ in PRODUCT_FAMILIES]
        d2 = r["data"]
        cards = directory_cards(lang, items, show_status=False)
        sub = d["lede"]
    elif kind == "directory_solutions":
        items = [(P(f"/solutions/{s}"), e if lang == "en" else fr, None) for s, e, fr in SOLUTION_NEEDS] + [(P(f"/solutions/industries/{s}"), e if lang == "en" else fr, None) for s, e, fr in SOLUTION_INDUSTRIES]
        cards = directory_cards(lang, items)
        sub = d["lede"]
    elif kind == "directory_services":
        items = [(P(f"/services/{s}"), e if lang == "en" else fr, "avail") for s, e, fr in SERVICES]
        cards = directory_cards(lang, items, show_status=True)
        sub = d["lede"]
    elif kind == "directory_resources":
        items = [(P(f"/{s}"), e if lang == "en" else fr, None) for s, e, fr in RESOURCES]
        cards = directory_cards(lang, items)
        sub = d["lede"]
    elif kind == "directory_blog":
        cards = "".join(f'<a class="card rv" href="{P(f"/blog/{s2}")}"><span class="t">{esc(c[lang]["h1"])}</span><span class="d">{esc(c[lang]["lede"])}</span><span class="go">{t["read_more"]} →</span></a>' for s2, c in ARTICLES.items())
        sub = d["lede"]
    elif kind == "directory_learning":
        cards = "".join(f'<a class="card rv" href="{P(f"/learning/{s}")}"><span class="t">{esc(c[lang]["h1"])}</span><span class="d">{esc(c[lang]["lede"])}</span><span class="go">{T[lang]["read_more"]} →</span></a>' for s, c in EXPLAINERS.items())
        sub = d["lede"]
    else:
        items = [(P(f"/company/{s}"), e if lang == "en" else fr, None) for s, e, fr in COMPANY_LINKS]
        cards = directory_cards(lang, items)
        sub = d["lede"]
    return f'{hero(lang, d, r["trail"])}<section class="sec-light"><div class="wrap-w"><p class="sub" style="margin-bottom:var(--s6)">{esc(sub)}</p><div class="grid g3">{cards}</div></div></section>{cta_band(lang)}'

def page_article(lang, r):
    d = r["data"]
    body = "".join(f"<p>{esc(p)}</p>" for p in d["body"])
    meta = ""
    if "date" in d:
        meta = f'<p class="meta">{esc(d["date"])} · {esc(d["reading"])}</p>'
    return f'''{hero(lang, d, r["trail"])}
<section class="sec-light"><div class="wrap-c art">
{meta}<p class="lede">{esc(d["lede"])}</p>{body}
</div></section>
{related_grid(lang, related_for(r))}{cta_band(lang)}'''

def page_text(lang, r):
    d = r["data"]
    body = "".join(f"<p>{esc(p)}</p>" for p in d["body"])
    return f'{hero(lang, d, r["trail"])}<section class="sec-light"><div class="wrap-c art">{body}</div></section>{cta_band(lang)}'

def page_pricing(lang, r):
    d = r["data"]
    P = lambda x: f"/{lang}{x}"
    t = T[lang]
    tiers = ""
    for name, desc, feats in d["tiers"]:
        lis = "".join(f"<li>{esc(x)}</li>" for x in feats)
        tiers += f'<div class="tier"><h3>{esc(name)}</h3><p class="price-note">{esc(desc)}</p><ul class="what">{lis}</ul><a class="btn btn-gold" style="margin-top:auto;justify-content:center" href="{P("/company/contact-sales")}">{esc(t["cta_band_primary"])}</a></div>'
    return f'{hero(lang, d, r["trail"], status(lang, d.get("status")))}<section class="sec-light"><div class="wrap-w"><div class="grid g3">{tiers}</div></div></section>{approach_block(lang, d["approach"])}{faq_block(lang, d["faq"])}{cta_band(lang)}'

def page_docs(lang, r):
    d = r["data"]
    P = lambda x: f"/{lang}{x}"
    t = T[lang]
    cards = "".join(f'<a class="card rv" href="{P(f"/{s}")}"><span class="t">{e if lang=="en" else fr}</span><span class="go">{t["learn_more"]} →</span></a>' for s, e, fr in RESOURCES)
    return f'{hero(lang, d, r["trail"])}<section class="sec-light"><div class="wrap-w"><p class="sub" style="margin-bottom:var(--s6)">{esc(t["docs_note"])}</p><div class="grid g3">{cards}</div></div></section>{cta_band(lang)}'

def page_search(lang, r):
    d, t = r["data"], T[lang]
    return f'''{hero(lang, d, r["trail"])}
<section class="sec-light"><div class="wrap-c srch">
<input id="searchInput" type="search" placeholder="{esc(t["search_placeholder"])}" autocomplete="off" data-no="{esc(t["search_no_results"])}" disabled>
<p class="hint">{esc(t["search_hint"])}</p>
<ul class="res" id="searchResults"></ul>
</div></section>'''

# ---------------------------------------------------------------- document shell
RENDER = {"home": page_home, "standard": page_standard, "directory_products": page_directory,
          "directory_solutions": page_directory, "directory_services": page_directory,
          "directory_resources": page_directory, "directory_blog": page_directory,
          "directory_learning": page_directory, "directory_company": page_directory,
          "article": page_article, "text": page_text, "pricing": page_pricing,
          "docs": page_docs, "search": page_search}

def render(r):
    lang, kind = r["lang"], r["kind"]
    t = T[lang]
    body = RENDER[kind](lang, r)
    crumb = breadcrumbs(lang, r["trail"]) if r["path"] not in ("/en/", "/fr/") else ""
    other = "fr" if lang == "en" else "en"
    if lang == "en":
        en_url, fr_url = r["path"], lang_alt(r["path"], lang)
    else:
        en_url, fr_url = lang_alt(r["path"], lang), r["path"]
    alts = (f'<link rel="alternate" hreflang="en" href="{SITE}{en_url}">'
            f'<link rel="alternate" hreflang="fr" href="{SITE}{fr_url}">'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}{en_url}">')
    canonical = SITE + r["path"]
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(r["title"])}</title>
<meta name="description" content="{esc(r["desc"])}">
<link rel="canonical" href="{canonical}">
{alts}
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(r["title"])}">
<meta property="og:description" content="{esc(r["desc"])}">
<meta property="og:url" content="{canonical}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/assets/css/main.css">
<script src="/assets/js/main.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{esc(t["skip"])}</a>
{header(lang, r["path"])}
{crumb}
<main id="main">{body}</main>
{footer(lang)}
</body>
</html>'''

# ---------------------------------------------------------------- output
def write(rel, content):
    fp = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as fh:
        fh.write(content)
    return rel

def main():
    written = []
    for r in ROUTES:
        rel = fpath(r["path"])
        written.append(write(rel, render(r)))
    # root negotiation + 404
    written.append(write("index.html", """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Harch Security</title><link rel="canonical" href="/en/"><meta http-equiv="refresh" content="0;url=/en/"><link rel="stylesheet" href="/assets/css/main.css"></head><body><noscript><p><a href="/en/">English</a> · <a href="/fr/">Français</a></p></noscript><script>location.replace(('/fr/' if (navigator.language||'').toLowerCase().indexOf('fr')===0 else '/en/'));</script></body></html>"""))
    written.append(write("404.html", build_404_doc()))
    # assets
    written.append(write("assets/css/main.css", CSS))
    written.append(write("assets/js/main.js", JS))
    written.append(write("favicon.svg", FAVICON))
    # search index
    idx = []
    for r in ROUTES:
        if r["kind"] in ("search",): continue
        kw = " ".join(r["data"].get("covers", []) or [])
        idx.append({"u": r["path"], "t": r["data"].get("h1", r["title"]), "d": r["desc"], "l": r["lang"], "k": kw})
    written.append(write("assets/js/search-index.json", json.dumps(idx, ensure_ascii=False, indent=1)))
    # sitemap
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for r in ROUTES:
        alts = ""
        other = lang_alt(r["path"], r["lang"])
        for code, href in (("en", r["path"] if r["lang"] == "en" else other), ("fr", r["path"] if r["lang"] == "fr" else other)):
            alts += f'<xhtml:link rel="alternate" hreflang="{code}" href="{SITE}{href}"/>'
        xd = r["path"] if r["lang"] == "en" else other   # x-default -> EN version of the page
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{xd}"/>'
        sm.append(f"<url><loc>{SITE}{r['path']}</loc>{alts}</url>")
    sm.append("</urlset>")
    written.append(write("sitemap.xml", "\n".join(sm)))
    written.append(write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n"))
    written.append(write("vercel.json", json.dumps({
        "cleanUrls": True,
        "redirects": [
            {"source": "/", "has": [{"type": "header", "key": "accept-language", "value": "^fr"}], "destination": "/fr/", "statusCode": 302},
            {"source": "/", "destination": "/en/", "statusCode": 302},
            {"source": "/en", "destination": "/en/", "statusCode": 308},
            {"source": "/fr", "destination": "/fr/", "statusCode": 308},
        ]}, indent=2) + "\n"))
    print(f"BUILT {len(written)} files; routes={len(ROUTES)} (en={sum(1 for r in ROUTES if r['lang']=='en')}, fr={sum(1 for r in ROUTES if r['lang']=='fr')})")
    return written

# 404: bilingual-lite page (EN shell, both-locale exits)
def build_404_doc():
    lang, t = "en", T["en"]
    body = f'''<section class="hero"><div class="wrap-c"><p class="eyebrow">404</p><h1>{esc(NOT_FOUND["en"]["h1"])}</h1><p class="lede">{esc(NOT_FOUND["en"]["lede"])} &middot; <a href="/fr/" style="color:var(--gold)">{esc(NOT_FOUND["fr"]["lede"])}</a></p>
<div class="acts"><a class="btn btn-gold" href="/en/">English</a><a class="btn btn-gold" href="/fr/">Français</a><a class="btn btn-ghost" href="/en/products">{esc(t["nav_all_products"])} →</a></div></div></section>'''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(NOT_FOUND["en"]["title"])}</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/assets/css/main.css">
<script src="/assets/js/main.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{esc(t["skip"])}</a>
{header(lang, "/en/")}
<main id="main">{body}</main>
{footer(lang)}
</body>
</html>'''

def qa():
    import glob
    problems = []
    files = [os.path.relpath(p, OUT) for p in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True)]
    en = {f[3:] for f in files if f.startswith("en/")}
    fr = {f[3:] for f in files if f.startswith("fr/")}
    if en != fr:
        problems.append(f"PARITY MISMATCH: en-only={sorted(en - fr)} fr-only={sorted(fr - en)}")
    bad_words = re.compile(r"XXX|TODO|PLACEHOLDER:|\[PLACEHOLDER|lorem ipsum|待补充|【", re.I)
    link_re = re.compile(r'href="(/(?:en|fr)/[^"]*)"')
    ok_paths = set()
    for f in files:
        with open(os.path.join(OUT, f), encoding="utf-8") as fh:
            s_ = fh.read()
        if bad_words.search(s_):
            problems.append(f"PLACEHOLDER in {f}")
        for m in link_re.findall(s_):
            ok_paths.add(m)
    for p in sorted(ok_paths):
        if not os.path.exists(os.path.join(OUT, fpath(p))):
            problems.append(f"DEAD LINK {p}")
    print(f"QA files={len(files)} links={len(ok_paths)} problems={len(problems)}")
    for p in problems[:40]:
        print("  -", p)
    return problems

if __name__ == "__main__":
    main()
    qa()
