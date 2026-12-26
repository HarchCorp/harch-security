#!/usr/bin/env python3
"""A3 triage: summarize capture JSONs — geo issue kinds, doc dims, h-overflow."""
import json, glob, os
from collections import Counter

EV = "/home/z/my-project/harch-security/qa/chantier141/evidence/A3"

rows = []
for f in sorted(glob.glob(f"{EV}/*.json")):
    d = json.load(open(f))
    geo = d.get("geometry", [])
    kinds = Counter(i["kind"] for i in geo)
    meta = d.get("meta", {})
    console_err = len(meta.get("console", [])) + len(meta.get("pageerrors", []))
    failed = len(meta.get("requestfailed", []))
    doc = d.get("doc", {})
    secs = d.get("sections", [])
    # h-overflow value
    hov = [i for i in geo if i["kind"] == "page-h-overflow"]
    hov_s = f"OVERFLOW {hov[0]['scrollW']}>{hov[0]['vw']}" if hov else ""
    rows.append((os.path.basename(f), meta.get("status"), doc.get("w"), doc.get("h"),
                 len(secs), dict(kinds), console_err, failed, hov_s))

for name, status, w, h, nsec, kinds, ce, rf, hov in rows:
    print(f"{name:56s} st={status} docW={w} docH={h} secs={nsec} err={ce} reqfail={rf} {hov}")
    if kinds:
        print(f"   geo: {kinds}")
