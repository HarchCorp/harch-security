#!/usr/bin/env python3
"""Decode all \\uXXXX escape sequences in gen scripts and print for proofreading."""
import re, sys

files = sys.argv[1:]
pat = re.compile(r'((?:\\u[0-9a-fA-F]{4})+)')
for f in files:
    src = open(f, encoding='utf-8').read()
    print(f"\n########## {f} ##########")
    seen = set()
    for m in pat.finditer(src):
        try:
            decoded = m.group(1).encode().decode('unicode_escape')
        except Exception:
            continue
        if decoded.strip() and decoded not in seen:
            seen.add(decoded)
            print(decoded)
