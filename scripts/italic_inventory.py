#!/usr/bin/env python3
"""Inventory true single-asterisk italic spans (not part of **) in all
article sources + canon, and list the renderer's consumers."""
import re, glob, os

# find consumers of lib/inline
print("== consumers of @/lib/inline ==")
for root, dirs, files in os.walk("/home/z/my-project/harch-security"):
    dirs[:] = [d for d in dirs if d not in (".next", "node_modules", ".git")]
    for fn in files:
        if fn.endswith((".tsx", ".ts")):
            p = os.path.join(root, fn)
            try:
                src = open(p).read()
            except Exception:
                continue
            if 'lib/inline' in src and 'inline.tsx' not in fn:
                print(" ", p)

# true italics: *text* where neither asterisk is part of **
italic = re.compile(r"(?<!\*)\*(?!\*)([^*\n]+?)(?<!\*)\*(?!\*)")
print("\n== true italic spans per file ==")
total = 0
for f in sorted(glob.glob("/home/z/my-project/harch-security/lib/content/articles/*.ts") +
                glob.glob("/home/z/my-project/harch-security/components/*.ts*")):
    src = open(f).read()
    # only scan the VALUE strings: crude but effective — drop comment lines
    spans = []
    for line in src.splitlines():
        ls = line.strip()
        if ls.startswith("//") or ls.startswith("*") or ls.startswith("/*"):
            continue
        for m in italic.finditer(line):
            spans.append(m.group(0))
    if spans:
        total += len(spans)
        print(f"{os.path.basename(f)}: {len(spans)}")
        for s in spans[:60]:
            print("   ", s)
print(f"\nTOTAL spans that would newly render as <em>: {total}")
