#!/usr/bin/env python3
"""Fetch homepage metadata for competitor research. Appends results to /tmp/results.json, saves raw HTML to /tmp/pages/."""
import json, re, subprocess, html as htmllib, sys, os
from concurrent.futures import ThreadPoolExecutor

UA = os.environ.get("FETCH_UA", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
TAG_RE = re.compile(r"<[^>]+>")

def clean(s):
    if not s:
        return ""
    s = TAG_RE.sub(" ", s)
    s = htmllib.unescape(s)
    return re.sub(r"\s+", " ", s).strip()

def slug(u):
    return re.sub(r"[^a-zA-Z0-9]+", "_", u)[:80]

def fetch(url):
    out_path = "/tmp/pages/" + slug(url) + ".html"
    try:
        r = subprocess.run(
            ["curl", "-sL", "--compressed", "--connect-timeout", "8",
             "--max-time", "22", "-A", UA,
             "-w", "\n@@META@@%{http_code}|%{url_effective}|%{size_download}",
             "-o", out_path, url],
            capture_output=True, text=True, timeout=32, errors="replace")
        out = r.stdout or ""
    except Exception as e:
        return {"url": url, "error": str(e)}
    if "@@META@@" not in out:
        return {"url": url, "error": "no-output: " + (r.stderr or "")[:120]}
    meta = out[out.rfind("@@META@@") + len("@@META@@"):]
    parts = meta.strip().split("|")
    code, eff = parts[0], parts[1]
    body = ""
    try:
        with open(out_path, encoding="utf-8", errors="replace") as f:
            body = f.read(900000)
    except Exception:
        return {"url": url, "status": code, "final_url": eff, "error": "no-body"}
    res = {"url": url, "status": code, "final_url": eff}
    m = re.search(r"<title[^>]{0,200}>(.{0,400}?)</title>", body, re.I | re.S)
    res["title"] = clean(m.group(1)) if m else ""
    def meta_content(attr, val):
        pats = [
            r"<meta[^>]{0,400}+" + attr + r"=[\"']" + val + r"[\"'][^>]{0,400}+content=[\"'](.{0,600}?)[\"']",
            r"<meta[^>]{0,400}+content=[\"'](.{0,600}?)[\"'][^>]{0,400}+" + attr + r"=[\"']" + val + r"[\"']",
        ]
        for p in pats:
            mm = re.search(p, body, re.I | re.S)
            if mm:
                return clean(mm.group(1))
        return ""
    res["meta_desc"] = meta_content("name", "description")
    res["og_title"] = meta_content("property", "og:title")
    h1s = re.findall(r"<h1[^>]{0,200}>(.{0,400}?)</h1>", body, re.I | re.S)
    res["h1s"] = [clean(x) for x in h1s if clean(x)][:4]
    h2s = re.findall(r"<h2[^>]{0,200}>(.{0,400}?)</h2>", body, re.I | re.S)
    res["h2s"] = [clean(x) for x in h2s if clean(x)][:10]
    hreflangs = re.findall(r"hreflang=[\"']([^\"']+)[\"']", body, re.I)
    res["hreflang"] = hreflangs[:14]
    fams = re.findall(r"family=([^&\"']+)", body)
    res["google_fonts"] = sorted(set(fams))[:8]
    links = re.findall(r"href=[\"']([^#\"']+)[\"']", body)
    kws = ("calcul", "assess", "quiz", "configurator", "trial", "demo", "free-",
           "tool", "academy", "university", "glossary", "lexique", "resource",
           "research", "report", "case-stud", "client", "stories", "careers",
           "job", "contact", "pricing", "tarif", "platform", "blog", "insight",
           "glossar", "whitepaper", "webinar", "ebook", "guides", "service")
    seen, inter = set(), []
    for l in links:
        ll = l.lower()
        if any(k in ll for k in kws):
            if l not in seen:
                seen.add(l)
                inter.append(l)
    res["interesting_links"] = inter[:28]
    low = body.lower()
    h_end = low.find("</header>")
    h_start = low.find("<header")
    navlinks = []
    if h_end > h_start >= 0:
        scope = body[h_start:h_end]
        for mm in re.finditer(r"<a[^>]{0,300}>(.{0,300}?)</a>", scope, re.I | re.S):
            t = clean(mm.group(1))
            if t and len(t) < 45:
                navlinks.append(t)
        res["nav"] = navlinks[:45]
    else:
        cnt = 0
        for mm in re.finditer(r"<a[^>]{0,300}>(.{0,300}?)</a>", body, re.I | re.S):
            t = clean(mm.group(1))
            if t and len(t) < 45:
                navlinks.append(t)
                cnt += 1
            if cnt >= 40:
                break
        res["nav"] = navlinks[:40]
    t = res["title"].lower()
    if any(x in t for x in ("just a moment", "access denied", "attention required", "denied access")):
        res["blocked"] = True
    return res

if __name__ == "__main__":
    urls = sys.argv[1:]
    with ThreadPoolExecutor(max_workers=5) as ex:
        results = list(ex.map(fetch, urls))
    path = "/tmp/results.json"
    existing = []
    if os.path.exists(path):
        try:
            existing = json.load(open(path))
        except Exception:
            existing = []
    existing.extend(results)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(existing, f, ensure_ascii=False, indent=1)
    for r in results:
        print(r.get("status"), "|", r.get("final_url", r.get("error", "?")), "|", (r.get("title", "") or "")[:90])
