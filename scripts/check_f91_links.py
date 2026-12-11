# -*- coding: utf-8 -*-
"""Chantier 91 — intégrité des liens internes de la couche f91.

Résolution : URL propres (path sans extension -> path.html ; dir ->
dir/index.html ; path vide -> page courante). Vérifie aussi les ancres.
"""
import os
import re
import sys

DIST = "/home/z/my-project/harch-security/dist"
UA = re.compile(r'href="([^"]+)"')

def resolve(path, cur_file):
    """path: URL interne sans origine ; cur_file: fichier HTML courant."""
    if path == "" or path == "/":
        return os.path.join(DIST, "index.html")
    target = os.path.join(DIST, path.lstrip("/"))
    if os.path.isfile(target):
        return target
    if os.path.isfile(target + ".html"):
        return target + ".html"
    if os.path.isdir(target):
        idx = os.path.join(target, "index.html")
        if os.path.isfile(idx):
            return idx
    return None

dead = []
pages = 0
for root, _dirs, files in os.walk(DIST):
    for fn in files:
        if not fn.endswith(".html"):
            continue
        pages += 1
        full = os.path.join(root, fn)
        html = open(full, encoding="utf-8").read()
        for href in set(UA.findall(html)):
            if href.startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:")):
                continue
            path, _sep, frag = href.partition("#")
            path = path.partition("?")[0]
            target = full if path == "" else resolve(path, full)
            if target is None:
                dead.append((os.path.relpath(full, DIST), href))
                continue
            if frag:
                tgt_html = open(target, encoding="utf-8").read()
                if ('id="%s"' % frag) not in tgt_html and ('id=%s' % frag) not in tgt_html:
                    dead.append((os.path.relpath(full, DIST), href + " (ancre absente)"))

print("pages vérifiées :", pages)
if dead:
    print("LIENS MORTS (%d) :" % len(dead))
    seen = set()
    shown = 0
    for src, href in sorted(dead):
        key = (src.split("/")[0], href)
        if key in seen:
            continue
        seen.add(key)
        print("  ", src, "->", href)
        shown += 1
        if shown >= 40:
            break
    sys.exit(1)
print("0 lien interne mort")
