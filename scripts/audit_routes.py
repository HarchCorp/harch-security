#!/usr/bin/env python3
"""Wave-1 route verification: canonical URLs, FR translated slugs,
legacy 301s, root 302 negotiation, sitemaps, robots."""
import json, urllib.request, urllib.error, sys

BASE = "http://localhost:3000"

def fetch(path, method="GET"):
    req = urllib.request.Request(BASE + path, method=method)
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None
    opener = urllib.request.build_opener(NoRedirect)
    try:
        with opener.open(req, timeout=30) as r:
            return r.status, r.headers, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, e.read()

PAGES = [
    ("", "/", 1.0),
    ("/about", "/a-propos", 0.9),
    ("/contact", "/contact", 0.9),
    ("/capabilities", "/capacites", 0.9),
    ("/capabilities/security-assessments", "/capacites/evaluations-de-securite", 0.8),
    ("/capabilities/vulnerability-management", "/capacites/gestion-des-vulnerabilites", 0.8),
    ("/industries", "/secteurs", 0.8),
    ("/audiences", "/profils", 0.8),
    ("/platform", "/plateforme", 0.9),
    ("/platform/architecture", "/plateforme/architecture", 0.8),
    ("/platform/ai-workforce", "/plateforme/effectif-ia", 0.8),
    ("/platform/task-lifecycle", "/plateforme/cycle-de-vie-taches", 0.8),
    ("/platform/model-gateway", "/plateforme/passerelle-modeles", 0.8),
    ("/platform/evidence-engine", "/plateforme/moteur-de-preuves", 0.8),
    ("/platform/validation", "/plateforme/validation", 0.8),
    ("/platform/reporting", "/plateforme/rapports", 0.8),
    ("/platform/security-architecture", "/plateforme/architecture-securite", 0.8),
    ("/trust", "/confiance", 0.7),
    ("/trust/methodology", "/confiance/methodologie", 0.7),
    ("/trust/authorization", "/confiance/autorisation", 0.7),
    ("/trust/human-oversight", "/confiance/supervision-humaine", 0.7),
    ("/trust/governance", "/confiance/gouvernance", 0.7),
    ("/trust/data-protection", "/confiance/protection-donnees", 0.7),
    ("/insights", "/connaissances", 0.7),
    ("/insights/concepts", "/connaissances/concepts", 0.6),
    ("/legal/privacy", "/legal/confidentialite", 0.3),
    ("/legal/terms", "/legal/conditions-utilisation", 0.3),
    ("/legal/cookies", "/legal/cookies", 0.3),
]

failures = []
notes = []

# 1. Canonical EN and FR routes must 200
for en, fr, _ in PAGES:
    code, h, _b = fetch(f"/en{en}")
    if code != 200:
        failures.append(f"EN /en{en} -> {code}")
    frpath = "/fr" if fr == "/" else f"/fr{fr}"
    code, h, _b = fetch(frpath)
    if code != 200:
        failures.append(f"FR {frpath} -> {code}")

# 2. Root negotiation
code, h, _b = fetch("/")
if code != 302:
    failures.append(f"root / -> {code} (expected 302)")
elif not h.get("Location", "").endswith("/en"):
    failures.append(f"root / Location={h.get('Location')}")
else:
    notes.append(f"root / -> 302 {h.get('Location')}")

# FR negotiation via Accept-Language
req = urllib.request.Request(BASE + "/")
req.add_header("Accept-Language", "fr-FR,fr;q=0.9,en;q=0.8")
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None
opener = urllib.request.build_opener(NoRedirect)
try:
    with opener.open(req, timeout=30) as r:
        loc = r.headers.get("Location", "")
        notes.append(f"root / (fr headers) -> {r.status} {loc}")
        if r.status != 302 or not loc.endswith("/fr"):
            failures.append(f"root / with FR Accept-Language -> {r.status} {loc} (expected 302 /fr)")
except urllib.error.HTTPError as e:
    if e.code != 302 or not (e.headers.get("Location") or "").endswith("/fr"):
        failures.append(f"root / with FR headers -> {e.code} {e.headers.get('Location')}")

# 3. Legacy redirects (301, deterministic)
LEGACY = {
    "/company": "/en/about",
    "/knowledge": "/en/insights",
    "/knowledge/concepts": "/en/insights/concepts",
    "/capabilities/methodology": "/en/trust/methodology",
    "/platform/mission-management": "/en/platform/task-lifecycle",
    "/platform/evidence": "/en/platform/evidence-engine",
    "/platform/operational-infrastructure": "/en/platform/security-architecture",
    "/technology": "/en/platform",
    "/methodology": "/en/trust/methodology",
    "/capabilities": "/en/capabilities",
    "/platform": "/en/platform",
    "/trust": "/en/trust",
    "/contact": "/en/contact",
    "/fr/company": "/fr/a-propos",
    "/fr/knowledge": "/fr/connaissances",
    "/fr/knowledge/concepts": "/fr/connaissances/concepts",
    "/fr/capabilities/methodology": "/fr/confiance/methodologie",
    "/fr/platform/mission-management": "/fr/plateforme/cycle-de-vie-taches",
    "/fr/platform/evidence": "/fr/plateforme/moteur-de-preuves",
    "/fr/platform/operational-infrastructure": "/fr/plateforme/architecture-securite",
    "/fr/capabilities": "/fr/capacites",
    "/fr/platform": "/fr/plateforme",
    "/fr/trust": "/fr/confiance",
    "/fr/contact": "/fr/contact",  # identical slug: NO redirect expected
}
for old, new in LEGACY.items():
    code, h, _b = fetch(old)
    loc = h.get("Location", "") if h else ""
    if new == "/fr/contact":
        if code != 200:
            failures.append(f"{old} -> {code} (expected 200 — identical slug already canonical)")
    elif code != 301 or loc != new:
        failures.append(f"{old} -> {code} {loc} (expected 301 {new})")

# 4. Sitemaps
for path in ("/sitemap.xml", "/en/sitemap.xml", "/fr/sitemap.xml", "/robots.txt"):
    code, h, body = fetch(path)
    if code != 200:
        failures.append(f"{path} -> {code}")
        continue
    text = body.decode("utf-8", "replace")
    notes.append(f"{path}: {len(text)} bytes, {h.get('Content-Type','')}")
    if path == "/sitemap.xml":
        for child in ("/en/sitemap.xml", "/fr/sitemap.xml"):
            if child not in text:
                failures.append(f"{path} missing child {child}")
    elif "sitemap" in path:
        locale = "en" if path == "/en/sitemap.xml" else "fr"
        for en, fr, _ in PAGES:
            loc_url = f"https://harchsecurity.com/en{en}" if locale == "en" else f"https://harchsecurity.com/fr{fr}"
            if loc_url not in text:
                failures.append(f"{path} missing <loc>{loc_url}")
        if "xhtml:link" not in text:
            failures.append(f"{path} missing xhtml:link hreflang entries")

# 5. Trailing slash on locale roots and non-roots
code, h, _b = fetch("/en/")
notes.append(f"/en/ -> {code} {h.get('Location','')}")
code, h, _b = fetch("/en/platform/")
notes.append(f"/en/platform/ -> {code} {h.get('Location','')}")

print("=== NOTES ===")
for n in notes:
    print(" *", n)
print()
if failures:
    print(f"=== {len(failures)} FAILURES ===")
    for f in failures:
        print(" !", f)
    sys.exit(1)
print("ALL ROUTE CHECKS PASSED")
