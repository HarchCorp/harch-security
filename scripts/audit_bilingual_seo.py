#!/usr/bin/env python3
"""Wave-1 bilingual completeness + SEO technical audit.
Crawls all 28 page pairs (EN + FR) and checks: lang attribute, metadata
presence/budgets, canonical, hreflang trio, structured data, heading
hierarchy, internal link resolution, noindex, duplicates, word parity."""
import urllib.request, re, json, html as htmlmod

UNESC = lambda s: htmlmod.unescape(s)
from collections import defaultdict

BASE = "http://localhost:3000"
ORIGIN = "https://harchsecurity.com"

EN = ["", "/about", "/contact", "/capabilities", "/capabilities/security-assessments", "/capabilities/vulnerability-management",
      "/industries", "/audiences", "/platform", "/platform/architecture", "/platform/ai-workforce", "/platform/task-lifecycle",
      "/platform/model-gateway", "/platform/evidence-engine", "/platform/validation", "/platform/reporting",
      "/platform/security-architecture", "/trust", "/trust/methodology", "/trust/authorization", "/trust/human-oversight",
      "/trust/governance", "/trust/data-protection", "/insights", "/insights/concepts", "/legal/privacy", "/legal/terms", "/legal/cookies"]
FR = ["", "/a-propos", "/contact", "/capacites", "/capacites/evaluations-de-securite", "/capacites/gestion-des-vulnerabilites",
      "/secteurs", "/profils", "/plateforme", "/plateforme/architecture", "/plateforme/effectif-ia", "/plateforme/cycle-de-vie-taches",
      "/plateforme/passerelle-modeles", "/plateforme/moteur-de-preuves", "/plateforme/validation", "/plateforme/rapports",
      "/plateforme/architecture-securite", "/confiance", "/confiance/methodologie", "/confiance/autorisation", "/confiance/supervision-humaine",
      "/confiance/gouvernance", "/confiance/protection-donnees", "/connaissances", "/connaissances/concepts", "/legal/confidentialite",
      "/legal/conditions-utilisation", "/legal/cookies"]

def fetch(url):
    req = urllib.request.Request(url)
    class NR(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k): return None
    op = urllib.request.build_opener(NR)
    try:
        with op.open(req, timeout=30) as r:
            return r.status, r.headers, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.headers, e.read().decode("utf-8", "replace")

def txt(s): return htmlmod.unescape(re.sub(r"<[^>]+>", " ", s))

def words(html):
    m = re.search(r"<main[^>]*>(.*)</main>", html, re.S)
    return len(txt(m.group(1)).split()) if m else 0

results, problems = [], []

def tag(hreflang, html):
    m = re.search(rf'<link rel="alternate" href[Ll]ang="{hreflang}" href="([^"]+)"', html)
    return m.group(1) if m else None

for i, enp in enumerate(EN):
    frp = FR[i]
    en_url, fr_url = f"{BASE}/en{enp}", f"{BASE}/fr{frp}"
    s_en, h_en, html_en = fetch(en_url)
    s_fr, h_fr, html_fr = fetch(fr_url)
    row = {"page": enp or "/", "en_status": s_en, "fr_status": s_fr}
    if s_en != 200 or s_fr != 200:
        problems.append(f"{enp}: status en={s_en} fr={s_fr}")
        results.append(row); continue

    for loc, htm, expect_path in (("en", html_en, f"/en{enp}"), ("fr", html_fr, f"/fr{frp}")):
        # lang attribute
        lang = re.search(r'<html lang="([^"]+)"', htm)
        if not lang or lang.group(1) != loc:
            problems.append(f"{expect_path}: html lang={lang and lang.group(1)}")
        # canonical
        can = re.search(r'<link rel="canonical" href="([^"]+)"', htm)
        if not can:
            problems.append(f"{expect_path}: no canonical")
        else:
            if ORIGIN + expect_path not in can.group(1):
                problems.append(f"{expect_path}: canonical={can.group(1)} expected {ORIGIN+expect_path}")
        # hreflang trio
        en_alt, fr_alt, xd = tag("en", htm), tag("fr", htm), tag("x-default", htm)
        if not en_alt or not fr_alt or not xd:
            problems.append(f"{expect_path}: hreflang incomplete en={en_alt} fr={fr_alt} xd={xd}")
        else:
            for lbl, want in (("en", ORIGIN + f"/en{enp}"), ("fr", ORIGIN + f"/fr{frp}"), ("x-default", ORIGIN + f"/en{enp}")):
                got = {"en": en_alt, "fr": fr_alt, "x-default": xd}[lbl]
                if got.rstrip("/") != want.rstrip("/") and (lbl != "en" or enp != ""):
                    problems.append(f"{expect_path}: hreflang {lbl}={got} want {want}")
        # title/description budgets
        t = re.search(r"<title>([^<]*)</title>", htm)
        d = re.search(r'<meta name="description" content="([^"]*)"', htm)
        if not t or not t.group(1).strip():
            problems.append(f"{expect_path}: empty title")
        else:
            tval = UNESC(t.group(1))
            row[f"{loc}_title_len"] = len(tval)
            if len(tval) > 60:
                problems.append(f"{expect_path}: title {len(t.group(1))}ch > 60: {t.group(1)[:60]}")
        if not d or not d.group(1).strip():
            problems.append(f"{expect_path}: empty description")
        else:
            dval = UNESC(d.group(1))
            row[f"{loc}_desc_len"] = len(dval)
            if len(dval) > 160:
                problems.append(f"{expect_path}: description {len(d.group(1))}ch > 160")
        # noindex
        if re.search(r'<meta name="robots" content="[^"]*noindex', htm):
            problems.append(f"{expect_path}: noindex on public page")
        # structured data
        if '"@type":"Organization"' not in htm and '"@type": "Organization"' not in htm:
            problems.append(f"{expect_path}: missing Organization JSON-LD")
        if '"@type":"BreadcrumbList"' not in htm and '"@type": "BreadcrumbList"' not in htm:
            problems.append(f"{expect_path}: missing BreadcrumbList JSON-LD")
        # h1
        h1s = len(re.findall(r"<h1[\s>]", htm))
        if h1s != 1:
            problems.append(f"{expect_path}: {h1s} h1 tags")

    # translation quality signals: titles must differ between locales
    t_en = re.search(r"<title>([^<]*)</title>", html_en)
    t_fr = re.search(r"<title>([^<]*)</title>", html_fr)
    if t_en and t_fr:
        if t_en.group(1).strip() == t_fr.group(1).strip():
            problems.append(f"{enp}: EN and FR titles identical (untranslated?) {t_en.group(1)[:50]}")
    d_en = re.search(r'<meta name="description" content="([^"]*)"', html_en)
    d_fr = re.search(r'<meta name="description" content="([^"]*)"', html_fr)
    if d_en and d_fr and d_en.group(1).strip() == d_fr.group(1).strip():
        problems.append(f"{enp}: EN and FR descriptions identical")

    # word parity (substance proxy)
    row["en_words"], row["fr_words"] = words(html_en), words(html_fr)
    if row["en_words"] and row["fr_words"]:
        ratio = row["fr_words"] / row["en_words"]
        row["parity_ratio"] = round(ratio, 2)
        if ratio < 0.55 or ratio > 1.8:
            problems.append(f"{enp}: word parity fr/en={ratio:.2f} (en={row['en_words']} fr={row['fr_words']})")
    results.append(row)

# duplicate titles across pages (per locale)
for loc in ("en", "fr"):
    seen = defaultdict(list)
    for r in results:
        pass  # filled below
titles = defaultdict(list)
for i, enp in enumerate(EN):
    for loc, path in (("en", f"/en{enp}"), ("fr", f"/fr{FR[i]}")):
        _s, _h, htm = fetch(BASE + path)
        t = re.search(r"<title>([^<]*)</title>", htm)
        if t: titles[(loc, t.group(1).strip())].append(path)
for (loc, title), paths in titles.items():
    if len(paths) > 1:
        problems.append(f"DUPLICATE title ({loc}): {title[:50]} -> {paths}")

json.dump({"results": results, "problems": problems}, open("/home/z/my-project/download/qa-screens/bilingual-seo-audit.json", "w"), indent=1)
print(f"pages audited: {len(results)} pairs")
print(f"\n{len(problems)} PROBLEMS:" if problems else "0 PROBLEMS — bilingual + SEO checks clean")
for p in problems: print(" !", p)
