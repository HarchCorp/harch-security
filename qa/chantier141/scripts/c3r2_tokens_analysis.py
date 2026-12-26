#!/usr/bin/env python3
"""C3r2 — cross-route token drift analysis at desktop.
Tolerances (briefing): heading size ±2px, button padding ±4px, tracking ±0.02em,
container ±16px, header ±2px."""
import json, os, glob
from collections import Counter, defaultdict

EV = "qa/chantier141/evidence/tokens"
routes = json.load(open("qa/chantier141/registry/routes.json"))["routes"].keys()

def slug(p):
    return (p.strip("/").replace("/", "-") or "home") + ".desktop"

def fam(r):
    parts = r.strip("/").split("/")
    if r == "/": return "home"
    if parts[0] in ("about", "contact", "how-it-works", "report", "security", "status"): return parts[0]
    if parts[0] in ("guides", "writing", "legal", "platform", "solutions"):
        return parts[0] + ("-index" if len(parts) == 1 else "-article" if parts[0] in ("guides","writing") else "-sub")
    return r

data = {}
for r in routes:
    f = f"{EV}/{slug(r)}.json"
    if os.path.exists(f):
        data[r] = json.load(open(f))["tokens"]

def px(v):
    try: return round(float(v.rstrip("px")), 2)
    except Exception: return None

print(f"{len(data)} routes token-loaded")

# --- H1 drift ---
print("\n== H1 per family ==")
fams = defaultdict(list)
for r, t in data.items():
    if t.get("h1"):
        fams[fam(r)].append((r, px(t["h1"]["style"]["fontSize"]), t["h1"]["style"]["fontWeight"],
                             t["h1"]["style"]["letterSpacing"], t["h1"]["style"]["lineHeight"]))
for f_, rows in sorted(fams.items()):
    fss = Counter(x[1] for x in rows)
    print(f" {f_:22}", " | ".join(f"{r.split('/')[-1][:18]}: fs={fs} fw={fw} ls={ls}" for r, fs, fw, ls, lh in rows))
    if len(set(x[1] for x in rows)) > 1:
        mode = fss.most_common(1)[0][0]
        for r, fs, fw, ls, lh in rows:
            if fs and abs(fs - mode) > 2:
                print(f"   !! DRIFT {r}: h1 fs {fs} vs family mode {mode} (Δ{round(fs-mode,1)}px)")

# --- H2 (section headings) ---
print("\n== H2 (section headings, first per route) ==")
fams2 = defaultdict(list)
for r, t in data.items():
    secs = t.get("sections") or []
    for s in secs:
        h = s.get("heading")
        if h and px(h["style"]["fontSize"]) and px(h["style"]["fontSize"]) > 20:
            fams2[fam(r)].append((r, px(h["style"]["fontSize"]), h["style"]["letterSpacing"]))
            break
for f_, rows in sorted(fams2.items()):
    vals = Counter(x[1] for x in rows)
    print(f" {f_:22}", dict(vals))
    if len(vals) > 1:
        mode = vals.most_common(1)[0][0]
        for r, fs, ls in rows:
            if fs and abs(fs - mode) > 2:
                print(f"   !! DRIFT {r}: first-h2 fs {fs} vs mode {mode} (Δ{round(fs-mode,1)}px)")

# --- buttons ---
print("\n== Buttons site-wide (primary grammar) ==")
btns = []
for r, t in data.items():
    for b in t.get("buttons") or []:
        if px(b["style"]["fontSize"]) and b["rect"]["h"] > 30:
            btns.append((r, b["text"][:18], px(b["style"]["paddingTop"]), px(b["style"]["paddingBottom"]),
                         px(b["style"]["paddingLeft"]), px(b["style"]["fontSize"]), b["style"]["borderRadius"],
                         b["style"]["letterSpacing"]))
padT = Counter(x[2] for x in btns); padL = Counter(x[4] for x in btns); fsC = Counter(x[5] for x in btns)
print(f" padT modes: {dict(Counter(x[2] for x in btns).most_common(5))}")
print(f" padL modes: {dict(Counter(x[4] for x in btns).most_common(5))}")
print(f" fs modes:   {dict(fsC.most_common(5))}")
modeT = padT.most_common(1)[0][0]; modeL = padL.most_common(1)[0][0]
for r, txt, pt, pb, pl, fs, rad, ls in btns:
    flags = []
    if pt is not None and abs(pt - modeT) > 4: flags.append(f"padT {pt} vs {modeT}")
    if pl is not None and abs(pl - modeL) > 4: flags.append(f"padL {pl} vs {modeL}")
    if flags:
        print(f"   !! {r} [{txt}] {'; '.join(flags)}")

# --- containers ---
print("\n== First-section inner container width per route ==")
conts = []
for r, t in data.items():
    c = t.get("container")
    if c: conts.append((r, c["rect"]["w"]))
for r, w in conts:
    print(f"  {r:42} w={w}")
modeW = Counter(w for _, w in conts).most_common(1)[0][0]
for r, w in conts:
    if abs(w - modeW) > 16 and w != modeW:
        print(f"   !! CONTAINER DRIFT {r}: {w} vs mode {modeW} (Δ{w-modeW}px)")

# --- header ---
print("\n== Header per route ==")
hdrs = [(r, t["header"]["rect"]["h"]) for r, t in data.items() if t.get("header")]
modeH = Counter(h for _, h in hdrs).most_common(1)[0][0]
print(" modes:", dict(Counter(h for _, h in hdrs).most_common(4)))
for r, h in hdrs:
    if abs(h - modeH) > 2:
        print(f"   !! HEADER DRIFT {r}: {h} vs {modeH}")

# --- section paddings per family ---
print("\n== Section paddingTop modes per family (flag outliers > 8px from family mode) ==")
pads = defaultdict(list)
for r, t in data.items():
    for s in t.get("sections") or []:
        pt = px(s["padding"]["paddingTop"])
        if pt is not None and pt > 0:
            pads[fam(r)].append((r, pt))
for f_, rows in sorted(pads.items()):
    mode = Counter(x[1] for x in rows).most_common(1)[0][0]
    out = [x for x in rows if abs(x[1] - mode) > 8]
    print(f" {f_:22} mode={mode} n={len(rows)} outliers={len(out)}")
    for r, pt in out[:8]:
        print(f"    - {r}: padT={pt}")
