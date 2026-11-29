# -*- coding: utf-8 -*-
"""Harch Security — v4 build wrapper.

Runs the base build (build_site.py) then adds the v4 section pages
(pricing, support, compliance, blog hub + posts) and updates the sitemap.
Kept separate from build_site.py so the base build remains untouched.

Run: HARCH_OUT=dist python3 site/src/harch/build_v4.py
"""
import os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
os.environ.setdefault("HARCH_OUT", "dist")

# ---------------------------------------------------------------------------
# Run the base build first (generates all base pages + sitemap to OUT)
# ---------------------------------------------------------------------------
import build_site
build_site.main()

# Re-import what we need for the v4 additions
import template as T
from template import esc, u, page, hero, section, cards, list_block, faq, link_cards
import site_data_core as C
import site_data_sections as SEC

OUT = build_site.OUT
W = build_site.W
BRAND_TAIL = build_site.BRAND_TAIL
cut = build_site.cut

# ---------------------------------------------------------------------------
# v4 renderers (pricing, support, compliance, blog)
# ---------------------------------------------------------------------------
def render_pricing(loc):
    d = SEC.PRICING[loc]; ui = C.UI[loc]
    eyebrow = "How to engage with us" if loc == "en" else "Comment travailler avec nous"
    models_title = "Engagement models" if loc == "en" else "Modèles d'engagement"
    body = hero(loc, eyebrow, d["title"], d["claim"],
                u(loc, "/get-started"), ui["buttons"]["demo"],
                u(loc, "/contact"), ui["buttons"]["contact"])
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    body += section(models_title, cards(d["models"]))
    body += section(d["drivers_title"], list_block(d["drivers"]), cls="alt")
    body += section(d["steps_title"], list_block(d["steps"], numbered=True))
    body += section(ui["sections"]["faq"], faq(d["faq"]), cls="alt")
    return page(loc, "/pricing", d["title"] + BRAND_TAIL[loc],
                cut(d["claim"] + " " + d["intro"]),
                body, [(d["title"], None)])

def render_support(loc):
    d = SEC.SUPPORT[loc]; ui = C.UI[loc]
    eyebrow = "How to reach us" if loc == "en" else "Comment nous joindre"
    channels = "Channels" if loc == "en" else "Canaux"
    body = hero(loc, eyebrow, d["title"], d["claim"],
                u(loc, "/contact"), ui["buttons"]["contact"],
                u(loc, "/services/incident-response"), ui["topbar"]["incident"])
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    body += section(channels, cards(d["cards"]))
    body += section(d["list_title"], list_block(d["items"]), cls="alt")
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    return page(loc, "/support", d["title"] + BRAND_TAIL[loc],
                cut(d["claim"] + " " + d["intro"]),
                body, [(d["title"], None)])

def render_compliance(loc):
    d = SEC.COMPLIANCE[loc]; ui = C.UI[loc]
    eyebrow = "Frameworks & controls" if loc == "en" else "Cadres & contrôles"
    frameworks_title = "Frameworks" if loc == "en" else "Référentiels"
    body = hero(loc, eyebrow, d["title"], d["claim"],
                u(loc, "/get-started"), ui["buttons"]["demo"],
                u(loc, "/contact"), ui["buttons"]["contact"])
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(d["intro"])
    body += section(frameworks_title, cards(d["frameworks"]))
    body += section(d["help_title"], list_block(d["help"]), cls="alt")
    body += section(ui["sections"]["faq"], faq(d["faq"]))
    return page(loc, "/compliance", d["title"] + BRAND_TAIL[loc],
                cut(d["claim"] + " " + d["intro"]),
                body, [(d["title"], None)])

def render_blog_hub(loc):
    ui = C.UI[loc]; h = SEC.BLOG_HUB[loc]
    lc = [(u(loc, "/blog/" + p["slug"]), p[loc]["title"], p[loc]["claim"]) for p in SEC.POSTS]
    lc.append((u(loc, "/resources/glossary"), C.UI[loc]["footer"]["glossary"],
               "Reference definitions for the vocabulary used in these articles." if loc == "en"
               else "Les définitions de référence du vocabulaire employé dans ces articles."))
    body = hero(loc, "Blog" if loc == "en" else "Blog", h["title"], h["claim"],
                u(loc, "/get-started"), ui["buttons"]["demo"],
                u(loc, "/contact"), ui["buttons"]["contact"])
    body += section("Latest articles" if loc == "en" else "Derniers articles", link_cards(lc))
    about = ("Educational notes from the Harch Security team — architecture and operations, written to be useful without being shouted." if loc == "en"
             else "Des notes éducatives de l'équipe Harch Security — architecture et opérations, écrites pour être utiles sans être hurlées.")
    body += '<section class="section prose-sec"><div class="container"><div class="prose"><p>%s</p></div></div></section>' % esc(about)
    desc = ("Harch Security blog: Zero Trust, ransomware defense, security architecture and operations." if loc == "en"
            else "Blog Harch Security : Zero Trust, défense contre le ransomware, architecture et opérations de sécurité.")
    return page(loc, "/blog", h["title"] + BRAND_TAIL[loc], desc,
                body, [(h["title"], "/blog")])

def render_blog_post(loc, p):
    ui = C.UI[loc]; d = p[loc]
    date_label = ("29 November 2026" if loc == "en" else "29 novembre 2026") + " — Harch Security"
    body = hero(loc, "Blog" if loc == "en" else "Blog", d["title"], d["claim"],
                u(loc, "/get-started"), ui["buttons"]["demo"],
                u(loc, "/blog"), ui["buttons"]["view_all"])
    inner = ['<p><em>%s</em></p><p>%s</p>' % (esc(date_label), esc(d["intro"]))]
    for t, x in d["sections"]:
        inner.append('<h2>%s</h2><p>%s</p>' % (esc(t), esc(x)))
    inner.append('<p>%s</p>' % esc(d["close"]))
    body += '<section class="section prose-sec"><div class="container"><div class="prose">%s</div></div></section>' % "".join(inner)
    rel = []
    for path, t_en, t_fr, d_en, d_fr in SEC.POST_RELATED[p["slug"]]:
        rel.append((u(loc, path), t_en if loc == "en" else t_fr, d_en if loc == "en" else d_fr))
    body += section("Related" if loc == "en" else "À lire aussi", link_cards(rel), cls="alt")
    return page(loc, "/blog/" + p["slug"], d["title"] + BRAND_TAIL[loc],
                cut(d["claim"] + " " + d["intro"]),
                body, [("Blog", "/blog"), (d["title"], None)])

# ---------------------------------------------------------------------------
# Build v4 pages
# ---------------------------------------------------------------------------
new_entries = []
for loc in ("en", "fr"):
    W("%s/pricing.html" % loc, render_pricing(loc)); new_entries.append(("/pricing", "0.9"))
    W("%s/support.html" % loc, render_support(loc)); new_entries.append(("/support", "0.8"))
    W("%s/compliance.html" % loc, render_compliance(loc)); new_entries.append(("/compliance", "0.8"))
    W("%s/blog.html" % loc, render_blog_hub(loc)); new_entries.append(("/blog", "0.8"))
    for p in SEC.POSTS:
        W("%s/blog/%s.html" % (loc, p["slug"]), render_blog_post(loc, p))
        new_entries.append(("/blog/" + p["slug"], "0.6"))

# ---------------------------------------------------------------------------
# Update sitemap: insert new URLs before </urlset>
# ---------------------------------------------------------------------------
sm_path = os.path.join(OUT, "sitemap.xml")
with open(sm_path, encoding="utf-8") as f:
    sm = f.read()

lines = []
for path, prio in new_entries:
    en = T.page_url("en", path); fr = T.page_url("fr", path)
    for loc in ("en", "fr"):
        lines.append(" <url>")
        lines.append("  <loc>%s</loc>" % (en if loc == "en" else fr))
        lines.append('  <xhtml:link rel="alternate" hreflang="en" href="%s"/>' % en)
        lines.append('  <xhtml:link rel="alternate" hreflang="fr" href="%s"/>' % fr)
        lines.append('  <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % en)
        lines.append("  <lastmod>%s</lastmod>" % build_site.TODAY)
        lines.append("  <changefreq>weekly</changefreq>")
        lines.append("  <priority>%s</priority>" % prio)
        lines.append(" </url>")

if lines:
    sm = sm.replace("</urlset>", "\n".join(lines) + "\n</urlset>")

with open(sm_path, "w", encoding="utf-8") as f:
    f.write(sm)

print("v4 build complete: %d new pages + sitemap updated" % (len(new_entries) * 2))
