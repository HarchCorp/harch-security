#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 100 — inventaire des classes CSS réellement émises par le build.
Le restart doit styler CHAQUE classe : aucune page ne doit perdre son style.
Sortie : qa/chantier100/class_inventory.json (compte par classe + pages)."""
import json
import os
import re
from collections import defaultdict

DIST = "/home/z/my-project/dist"
OUT = "/home/z/my-project/qa/chantier100"
os.makedirs(OUT, exist_ok=True)

CLASS_RE = re.compile(r'class="([^"]+)"')


def main():
    counts = defaultdict(int)
    pages = defaultdict(set)
    n_files = 0
    for root, _dirs, files in os.walk(DIST):
        for fn in files:
            if not fn.endswith(".html"):
                continue
            n_files += 1
            path = os.path.join(root, fn)
            try:
                html = open(path, encoding="utf-8").read()
            except Exception:
                continue
            rel = os.path.relpath(path, DIST)
            for m in CLASS_RE.finditer(html):
                for c in m.group(1).split():
                    counts[c] += 1
                    if len(pages[c]) < 3:
                        pages[c].add(rel)
    top = sorted(counts.items(), key=lambda kv: -kv[1])
    with open("%s/class_inventory.json" % OUT, "w") as f:
        json.dump({"files": n_files, "classes": dict(top),
                   "sample_pages": {k: sorted(v) for k, v in pages.items()}},
                  f, ensure_ascii=False, indent=1)
    print("files: %d · distinct classes: %d" % (n_files, len(counts)))
    print("top 40:")
    for c, n in top[:40]:
        print("  %-28s %d" % (c, n))


if __name__ == "__main__":
    main()
