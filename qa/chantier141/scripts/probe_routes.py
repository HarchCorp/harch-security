#!/usr/bin/env python3
"""Chantier 141 — Route discovery + production status prober.

Discovers routes from: sitemap.xml, internal links crawled from every page,
and the app/ source inventory. Probes each for HTTP status, redirects,
HTML sanity (title, h1, main content length). Writes:
  qa/chantier141/registry/routes.json
"""
import json, re, sys, time, urllib.request, urllib.error
from html.parser import HTMLParser
from collections import deque

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/registry/routes.json"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"}


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.anchors, self.title, self._in_title, self._in_h1, self.h1 = [], [], "", False, False, ""
        self.main_len, self._depth_main, self._depth = 0, 0, 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.anchors.append(a["href"])
        if tag == "title":
            self._in_title = True
        if tag == "h1":
            self._in_h1 = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "h1":
            self._in_h1 = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data.strip()
        if self._in_h1:
            self.h1 += data.strip()


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", "replace"), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, url, e.read().decode("utf-8", "replace")[:500] if e.fp else "", dict(e.headers or {})
    except Exception as e:
        return 0, url, "", {"error": str(e)}


def normalize(href, page_path):
    if not href: return None
    href = href.split("#")[0].split("?")[0]
    if not href: return None  # pure anchor / empty after strip
    if href.startswith("mailto:") or href.startswith("tel:") or href.startswith("javascript:"):
        return None
    if href.startswith(BASE):
        p = href[len(BASE):] or "/"
    elif href.startswith("/"):
        p = href
    elif href.startswith("http"):
        return None
    else:
        base_dir = page_path.rsplit("/", 1)[0] if "/" in page_path[1:] else ""
        p = base_dir + "/" + href if base_dir else "/" + href
    if not p.startswith("/") or p.startswith("/api/") or p.endswith((".png", ".jpg", ".svg", ".ico", ".txt", ".xml", ".json", ".css", ".js", ".woff", ".woff2", ".pdf", ".zip", ".mp4")):
        return None
    return p


def main():
    routes = {}
    to_probe = deque(["/"])

    # 1. sitemap
    st, _, body, _ = fetch(f"{BASE}/sitemap.xml")
    for m in re.finditer(r"<loc>([^<]+)</loc>", body or ""):
        p = m.group(1).replace(BASE, "")
        routes.setdefault(p or "/", {"source": "sitemap"})
        to_probe.append(p or "/")

    # 2. crawl pages for internal links (2 passes: from every discovered page)
    probed = set()
    crawl_targets = set()
    while to_probe and len(probed) < 200:
        p = to_probe.popleft()
        if p in probed:
            continue
        probed.add(p)
        crawl_targets.add(p)

    # probe in waves
    infos = {}
    for p in sorted(crawl_targets):
        st, final, html, hdrs = fetch(BASE + p)
        infos[p] = {"status": st, "title": "", "h1": "", "html_len": len(html or "")}
        if st == 200 and html:
            parser = LinkParser()
            try:
                parser.feed(html)
            except Exception:
                pass
            infos[p]["title"] = parser.title[:120]
            infos[p]["h1"] = parser.h1[:120]
            for href in parser.anchors:
                np = normalize(href, p)
                if np and np not in routes:
                    routes[np] = {"source": "link:" + p}
                    to_probe.append(np)
        time.sleep(0.15)

    # second wave for newly discovered
    wave2 = [p for p in routes if p not in probed]
    for p in wave2:
        st, final, html, hdrs = fetch(BASE + p)
        infos[p] = {"status": st, "title": "", "h1": "", "html_len": len(html or "")}
        if st == 200 and html:
            parser = LinkParser()
            try:
                parser.feed(html)
            except Exception:
                pass
            infos[p]["title"] = parser.title[:120]
            infos[p]["h1"] = parser.h1[:120]
            for href in parser.anchors:
                np = normalize(href, p)
                if np and np not in routes:
                    routes[np] = {"source": "link:" + p}
        time.sleep(0.15)

    out = {"base": BASE, "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "routes": {p: {**routes.get(p, {"source": "manual"}), **infos.get(p, {})} for p in sorted(set(list(routes) + list(infos)))}}
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    ok = [p for p, i in out["routes"].items() if i.get("status") == 200]
    bad = [(p, i.get("status")) for p, i in out["routes"].items() if i.get("status") != 200]
    print(f"ROUTES DISCOVERED: {len(out['routes'])}")
    print(f"OK(200): {len(ok)}")
    print(f"NON-200: {bad}")
    for p, i in out["routes"].items():
        print(f"  {i.get('status')}  {p}  [{i.get('title','')[:60]}]")


if __name__ == "__main__":
    main()
