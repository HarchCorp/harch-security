#!/usr/bin/env python3
"""C2r round-2 desktop geometry sweep — aggregate + classify raw geometry issues.

Reads qa/chantier141/evidence/geometry/*.desktop.json (fresh r2 run) and the
r1 backup in evidence/C2r/geometry-r1-backup/, prints per-kind triage tables.
"""
import json, glob, os
from collections import Counter, defaultdict

EV = "/home/z/my-project/harch-security/qa/chantier141/evidence"
R2 = sorted(glob.glob(f"{EV}/geometry/*.desktop.json"))
R1 = f"{EV}/C2r/geometry-r1-backup"


def load(f):
    d = json.load(open(f))
    return d.get("issues", []), d.get("route", os.path.basename(f))


def route_of(f):
    return json.load(open(f)).get("route", "?") or "?"


def main():
    print("### 1. text-overlap-text (r2) — all instances")
    for f in R2:
        iss, route = load(f)
        for i in iss:
            if i["kind"] == "text-overlap-text":
                print(f"  {route:32} a={i['a'][:38]!r:42} b={i['b'][:38]!r:42} rect={i['rect']}")

    print("\n### 2. clipped-text-x (r2)")
    for f in R2:
        iss, route = load(f)
        for i in iss:
            if i["kind"] in ("clipped-text-x", "clipped-text-y"):
                print(f"  {route:32} {i}")

    print("\n### 3. font-too-small below 9px floor (r2)")
    c = Counter()
    for f in R2:
        iss, route = load(f)
        for i in iss:
            if i["kind"] == "font-too-small" and i["fs"] < 9:
                c[(route, i["text"][:30], i["fs"])] += 1
    for (route, text, fs), n in sorted(c.items(), key=lambda kv: kv[0][2]):
        print(f"  {route:32} {text[:30]!r:34} fs={fs} x{n}")

    print("\n### 4. icon-offcenter magnitude histogram (r2)")
    mags = Counter()
    for f in R2:
        iss, route = load(f)
        for i in iss:
            if i["kind"] == "icon-offcenter":
                m = max(abs(i["dx"]), abs(i["dy"]))
                mags["<=3" if m <= 3 else ("4-10" if m <= 10 else ">10")] += 1
    print("  ", dict(mags))
    print("  big ones (m>10):")
    for f in R2:
        iss, route = load(f)
        for i in iss:
            if i["kind"] == "icon-offcenter" and max(abs(i["dx"]), abs(i["dy"])) > 10:
                print(f"    {route:32} host={i['host'][:30]!r:34} dx={i['dx']} dy={i['dy']}")

    print("\n### 5. interactive-overlap distinct text-pairs (r2), top pairs")
    pairs = Counter()
    for f in R2:
        iss, route = load(f)
        for i in iss:
            if i["kind"] == "interactive-overlap":
                pairs[(i["a"][:24], i["b"][:24])] += 1
    for (a, b), n in pairs.most_common(25):
        print(f"  {n:3}x  a={a!r:28} b={b!r:28}")

    print("\n### 6. text-over-decor by decor-tag and text sample (r2)")
    dc = Counter()
    for f in R2:
        iss, route = load(f)
        for i in iss:
            if i["kind"] == "text-over-decor":
                dc[i.get("decor")] += 1
    print("  ", dict(dc))

    print("\n### 7. per-route r1->r2 by kind")
    kinds = ["text-overlap-text", "interactive-overlap", "font-too-small",
             "text-over-decor", "clipped-text-x", "icon-offcenter"]
    hdr = f"  {'route':34}" + "".join(f"{k[:14]:>16}" for k in kinds)
    print(hdr)
    agg = defaultdict(lambda: [0] * len(kinds))
    for f in R2:
        iss, route = load(f)
        b = os.path.join(R1, os.path.basename(f))
        if not os.path.exists(b):
            continue
        iss1, _ = load(b)
        c1, c2 = Counter(i["kind"] for i in iss1), Counter(i["kind"] for i in iss)
        row = agg[route]
        for k_i, k in enumerate(kinds):
            row[k_i] = c2[k] - c1[k]
    for route, row in sorted(agg.items()):
        if any(row):
            print(f"  {route:34}" + "".join(f"{d:+16d}" if d else f"{'·':>16}" for d in row))


if __name__ == "__main__":
    main()
