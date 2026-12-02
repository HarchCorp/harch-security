#!/usr/bin/env python3
"""Repair locale-prefixed URLs missing the slash after the locale.

Bug: mega-menu/industries links generated as '/enindustries/financial-services'
instead of '/en/industries/financial-services' (and the FR twins), plus the
same concat bug in absolute URLs (og:url, sitemap <loc>).

Fix is idempotent: '/en/...' (slash already present) never matches.
"""
import re
import pathlib
import sys

ROOT = pathlib.Path("/home/z/my-project/site")

# 1) quoted attribute values starting with the locale: href="/enindustries...
attr_pattern = re.compile(r'("/(?:en|fr))(?=[a-z])')
# 2) absolute URLs ending just before the locale: https://host/enindustries...
abs_pattern = re.compile(r'(https?://[^"<> \n]+/(?:en|fr))(?=[a-z])')
# 3) sitemap <loc> entries
loc_pattern = re.compile(r'(<loc>[^<]+/(?:en|fr))(?=[a-z])')

targets = list(ROOT.rglob("*.html")) + [ROOT / "sitemap.xml"]

total = 0
files = 0
for p in targets:
    if not p.is_file():
        continue
    text = p.read_text(encoding="utf-8")
    new = attr_pattern.sub(r"\1/", text)
    new = abs_pattern.sub(r"\1/", new)
    if p.name == "sitemap.xml":
        new = loc_pattern.sub(r"\1/", new)
    if new != text:
        n = (len(attr_pattern.findall(text)) + len(abs_pattern.findall(text))
             + (len(loc_pattern.findall(text)) if p.name == "sitemap.xml" else 0))
        p.write_text(new, encoding="utf-8")
        files += 1
        total += n
        print(f"{p.relative_to(ROOT)}: {n} fixed")

print(f"TOTAL: {total} replacements across {files} files")
