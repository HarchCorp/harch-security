#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 108 — évaluation globale, AGRÉGATION de la batterie de rendu.

Consolide qa/chantier108/render_*.jsonl (6 passes : 3 viewports × 2 locales,
332 pages × 3 = 996 chargements) en un rapport unique :
- pages avec erreurs console / pageerror / réponses 4xx / requêtes échouées ;
- débordements horizontaux par viewport ;
- distribution des temps (domContentLoaded, load, wall) + 10 plus lents ;
- poids transférés par page (doc/css/js/img/font/media) + 10 plus lourds ;
- nœuds DOM + 10 plus élevés.

Sortie : qa/chantier108/render_summary.json + synthèse console.
"""
import glob
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "qa", "chantier108")
OUT = os.path.join(SRC, "render_summary.json")

rows = []
for f in sorted(glob.glob(os.path.join(SRC, "render_*.jsonl"))):
    for line in open(f, encoding="utf-8"):
        if line.strip():
            rows.append(json.loads(line))

by_page = {}
for r in rows:
    p = by_page.setdefault(r["url"], {"vps": {}})
    v = r["vp"]
    rec = {}
    for k in ("console", "pageerror", "resp_4xx", "req_failed", "load_error", "measure_error"):
        if r.get(k):
            rec[k] = r[k]
    for k in ("sw", "cw", "nodes", "dcl", "load", "wall_ms", "bytes", "nreq"):
        if k in r:
            rec[k] = r[k]
    p["vps"][v] = rec

issues = {
    "console_pages": [], "pageerror_pages": [], "resp4xx_pages": [],
    "failed_pages": [], "overflow": {}, "load_errors": [],
}
for url, p in by_page.items():
    for vp, rec in p["vps"].items():
        if rec.get("console"):
            issues["console_pages"].append({"url": url, "vp": vp, "msgs": rec["console"][:4]})
        if rec.get("pageerror"):
            issues["pageerror_pages"].append({"url": url, "vp": vp, "msgs": rec["pageerror"][:3]})
        if rec.get("resp_4xx"):
            issues["resp4xx_pages"].append({"url": url, "vp": vp, "resp": rec["resp_4xx"][:5]})
        if rec.get("req_failed"):
            issues["failed_pages"].append({"url": url, "vp": vp, "f": rec["req_failed"][:5]})
        if rec.get("load_error"):
            issues["load_errors"].append({"url": url, "vp": vp, "e": rec["load_error"]})
        sw, cw = rec.get("sw"), rec.get("cw")
        if sw and cw and sw > cw:
            issues["overflow"].setdefault(vp, []).append({"url": url, "sw": sw, "cw": cw})

loads = [(r.get("load"), r["url"], r["vp"]) for r in rows if r.get("load")]
walls = [(r.get("wall_ms"), r["url"], r["vp"]) for r in rows if r.get("wall_ms")]
nodes = [(r.get("nodes"), r["url"], r["vp"]) for r in rows if r.get("nodes")]

def stats(vals):
    if not vals:
        return None
    s = sorted(vals)
    n = len(s)
    return {"n": n, "min": s[0], "p50": s[n // 2], "p90": s[int(n * .9)], "max": s[-1]}

weight = []
for url, p in by_page.items():
    for vp, rec in p["vps"].items():
        b = rec.get("bytes")
        if b:
            tot = sum(b.values())
            weight.append((tot, url, vp, b))
weight.sort(reverse=True)

summary = {
    "chargements": len(rows),
    "pages_uniques": len(by_page),
    "issues": issues,
    "timing_ms": {"load": stats([x[0] for x in loads]), "wall": stats([x[0] for x in walls])},
    "top10_lents": [(x[0], x[1], x[2]) for x in sorted(loads, reverse=True)[:10]],
    "top10_lourds": [(x[0], x[1], x[2], x[3]) for x in weight[:10]],
    "nodes_stats": stats([x[0] for x in nodes]),
    "top10_nodes": [(x[0], x[1]) for x in sorted(nodes, reverse=True)[:10]],
}
json.dump(summary, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

print("chargements:", summary["chargements"], "| pages:", summary["pages_uniques"])
print("console:", len(issues["console_pages"]), "| pageerror:", len(issues["pageerror_pages"]),
      "| 4xx:", len(issues["resp4xx_pages"]), "| reqfailed:", len(issues["failed_pages"]),
      "| load_error:", len(issues["load_errors"]))
for vp, lst in issues["overflow"].items():
    print("OVERFLOW", vp, ":", len(lst), lst[:6])
for it in issues["console_pages"][:8]:
    print("  console:", it["url"], it["vp"], str(it["msgs"])[:220])
for it in issues["pageerror_pages"][:6]:
    print("  pageerror:", it["url"], it["vp"], str(it["msgs"])[:200])
for it in issues["resp4xx_pages"][:8]:
    print("  4xx:", it["url"], it["vp"], str(it["resp"])[:200])
for it in issues["failed_pages"][:8]:
    print("  failed:", it["url"], it["vp"], str(it["f"])[:180])
print("timings load:", summary["timing_ms"]["load"])
print("top lents:", [(x[0], x[1]) for x in summary["top10_lents"][:6]])
print("top lourds:", [(x[0], x[1]) for x in summary["top10_lourds"][:6]])
print("top nodes:", summary["top10_nodes"][:6])
print("→", OUT)
