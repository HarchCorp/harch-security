#!/usr/bin/env python3
"""C3 — cross-route tokens consistency analysis (Chantier 141).

Reads qa/chantier141/evidence/tokens/<slug>.desktop.json for all 31 routes,
groups them by page family, and measures VARIANCE of the shared token set:
  - hero (first section) heading style: fontSize/weight/letterSpacing/lineHeight
  - h1 style + rect
  - h2 (first 4) styles
  - buttons: padding / fontSize / radius / bg
  - container width
  - header height + position
  - section background sequence (night/light alternation, off-token hexes)

Tolerances enforced (per assignment):
  heading size drift      > 2px   (same role, same family)
  button padding drift    > 4px
  letterSpacing drift     > 0.02em (normalized)
  container width drift   > 16px
  header height drift     > 2px
Outputs: qa/chantier141/registry/c3-tokens-summary.json + console tables.
"""
import json, os, re, statistics

ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/tokens"
OUT = f"{ROOT}/qa/chantier141/registry/c3-tokens-summary.json"

FAMILIES = {
    "home":     ["/"],
    "platform": ["/platform", "/platform/agents", "/platform/black-box", "/platform/cloud",
                 "/platform/code-review", "/platform/white-box"],
    "solutions": ["/solutions", "/solutions/engineering-teams", "/solutions/enterprise",
                  "/solutions/security-teams", "/solutions/startups"],
    "writing":  ["/writing", "/writing/anatomy-of-an-idor", "/writing/dependency-confusion",
                 "/writing/ssrf-the-door-to-your-cloud", "/writing/the-offensive-turn"],
    "guides":   ["/guides", "/guides/ai-penetration-testing", "/guides/choosing-an-ai-pentest-vendor",
                 "/guides/cloud-attack-paths", "/guides/continuous-pentesting"],
    "legal":    ["/legal/privacy", "/legal/responsible-disclosure", "/legal/terms"],
    "other":    ["/about", "/contact", "/security", "/status", "/how-it-works", "/report"],
}

# site token families for backgrounds
NIGHT = {"rgb(12, 13, 16)": "#0c0d10"}
LIGHT = {"rgb(244, 244, 245)": "#f4f4f5", "rgb(250, 250, 250)": "#fafafa",
         "rgb(241, 241, 243)": "#f1f1f3"}
GRAPHITE = {"rgb(31, 31, 36)": "#1f1f24", "rgb(20, 20, 24)": "#141418"}
KNOWN_BG = set(NIGHT) | set(LIGHT) | set(GRAPHITE)


def slug(route):
    return (route.strip("/").replace("/", "-") or "home") + ".desktop"


def px(v):
    if v is None:
        return None
    m = re.match(r"(-?[\d.]+)px", v.strip())
    return float(m.group(1)) if m else None


def load(route):
    p = f"{EV}/{slug(route)}.json"
    if not os.path.exists(p):
        return None
    with open(p) as f:
        return json.load(f)


def hero_heading(t):
    secs = t.get("tokens", {}).get("sections") or []
    for s in secs:
        h = s.get("heading")
        if h and h.get("style", {}).get("fontSize"):
            return h["style"]
    return {}


def uniq(vals):
    return sorted({round(v, 3) for v in vals if v is not None})


def spread(vals):
    v = [x for x in vals if x is not None]
    return round(max(v) - min(v), 3) if v else None


def var_stats(items, key_fn, tol, label, route_names):
    """items: list of (route, value). Returns per-family deviation report lines."""
    vals = [v for _, v in items if v is not None]
    if not vals:
        return None
    med = statistics.median(vals)
    out = {"label": label, "median": round(med, 3), "spread": spread(vals),
           "values": [(r, v) for r, v in items if v is not None], "outliers": []}
    for r, v in items:
        if v is not None and abs(v - med) > tol:
            out["outliers"].append({"route": r, "value": v, "deviation": round(v - med, 3)})
    return out


def main():
    routes = [r for fam in FAMILIES.values() for r in fam]
    data = {}
    for r in routes:
        d = load(r)
        if d is None:
            print(f"!! missing tokens for {r}")
            continue
        data[r] = d["tokens"]

    report = {"families": {}, "h1_all": [], "bg_sequences": {}, "findings": []}

    # ---------- H1 across all 31 routes ----------
    print("=" * 100)
    print("H1 — ALL 31 ROUTES (site-scale comparison)")
    print("=" * 100)
    h1s = []
    for r in routes:
        t = data[r]
        h1 = t.get("h1")
        if h1:
            st = h1["style"]
            fs = px(st.get("fontSize"))
            ls = px(st.get("letterSpacing"))
            fw = st.get("fontWeight")
            lh = px(st.get("lineHeight"))
            h1s.append({"route": r, "fs": fs, "fw": fw, "ls_px": ls,
                        "ls_em": round(ls / fs, 4) if fs and ls is not None else None,
                        "lh": lh, "w": h1["rect"]["w"], "h": h1["rect"]["h"]})
    for x in h1s:
        print(f"  {x['route']:<42} fs={x['fs']:<7} fw={x['fw']:<4} ls={x['ls_px']}px ({x['ls_em']}em) lh={x['lh']} w={x['w']} h={x['h']}")
    fs_vals = [x["fs"] for x in h1s]
    if fs_vals:
        med = statistics.median(fs_vals)
        print(f"\n  H1 fontSize median across site = {med}px  spread={spread(fs_vals)}px")
        for x in h1s:
            if abs(x["fs"] - med) > 8:  # site-scale outlier (>8px off modal/median)
                report["findings"].append({
                    "family": "global", "metric": "h1.fontSize", "route": x["route"],
                    "value": x["fs"], "site_median": med, "tolerance": 8,
                    "severity": "P2", "note": f"h1 {x['fs']}px vs site median {med}px"})
                print(f"  >> OUTLIER h1: {x['route']} fs={x['fs']}px (dev {round(x['fs']-med,1)}px)")

    # ---------- per-family variance ----------
    for fam, famroutes in FAMILIES.items():
        print("\n" + "=" * 100)
        print(f"FAMILY: {fam}  ({len(famroutes)} routes)")
        print("=" * 100)
        famrep = {}

        # hero heading style
        hero_fs, hero_fw, hero_ls_em = [], [], []
        for r in famroutes:
            st = hero_heading(data[r])
            fs = px(st.get("fontSize"))
            if fs:
                hero_fs.append((r, fs))
                ls = px(st.get("letterSpacing"))
                hero_ls_em.append((r, round(ls / fs, 4) if ls is not None else None))
            hero_fw.append((r, st.get("fontWeight")))
        for label, items, tol in [("hero heading fontSize", hero_fs, 2),
                                  ("hero heading letterSpacing(em)", hero_ls_em, 0.02)]:
            rep = var_stats(items, lambda x: x, tol, label, famroutes)
            if rep:
                famrep[label] = rep
                vals = [v for _, v in items if v is not None]
                if vals:
                    print(f"  {label:<38} median={rep['median']:<9} spread={rep['spread']}")
                    for o in rep["outliers"]:
                        print(f"     !! DRIFT {o['route']}: {o['value']} (dev {o['deviation']} > tol {tol})")
                        report["findings"].append({"family": fam, "metric": label, "route": o["route"],
                                                   "value": o["value"], "family_median": rep["median"],
                                                   "tolerance": tol, "deviation": o["deviation"]})
        fwset = {fw for _, fw in hero_fw}
        if len(fwset) > 1:
            print(f"  hero heading fontWeight variants: {fwset}")
            report["findings"].append({"family": fam, "metric": "hero.heading.fontWeight",
                                       "values": list(fwset), "severity": "P2"})

        # buttons
        btn_pad_v, btn_pad_h, btn_fs, btn_rad, btn_bg = [], [], [], [], []
        for r in famroutes:
            for b in (data[r].get("buttons") or [])[:8]:
                st = b["style"]
                pv = px(st.get("paddingTop"))
                ph = px(st.get("paddingLeft"))
                if pv is not None:
                    btn_pad_v.append((r, pv))
                if ph is not None:
                    btn_pad_h.append((r, ph))
                fs = px(st.get("fontSize"))
                if fs:
                    btn_fs.append((r, fs))
                rad = st.get("borderRadius")
                m = re.match(r"([\d.]+)px", rad or "")
                if m:
                    btn_rad.append((r, float(m.group(1))))
                btn_bg.append((r, st.get("backgroundColor")))
        for label, items, tol in [("button padTop", btn_pad_v, 4), ("button padLeft", btn_pad_h, 4),
                                  ("button fontSize", btn_fs, 2), ("button radius", btn_rad, 2)]:
            rep = var_stats(items, lambda x: x, tol, label, famroutes)
            if rep:
                famrep[label] = rep
                print(f"  {label:<38} median={rep['median']:<9} spread={rep['spread']} values={uniq([v for _,v in items])}")
                for o in rep["outliers"]:
                    print(f"     !! DRIFT {o['route']}: {o['value']} (dev {o['deviation']} > tol {tol})")
                    report["findings"].append({"family": fam, "metric": label, "route": o["route"],
                                               "value": o["value"], "family_median": rep["median"],
                                               "tolerance": tol, "deviation": o["deviation"]})
        bgs = {bg for _, bg in btn_bg}
        if len(bgs) > 2:
            print(f"  button backgroundColor variants: {sorted(bgs)[:6]}")

        # container width
        cw = [(r, (data[r].get("container") or {}).get("rect", {}).get("w")) for r in famroutes]
        rep = var_stats(cw, lambda x: x, 16, "container width", famroutes)
        if rep:
            famrep["container width"] = rep
            print(f"  container width{'':24} median={rep['median']:<9} spread={rep['spread']} values={uniq([v for _,v in cw])}")
            for o in rep["outliers"]:
                print(f"     !! DRIFT {o['route']}: {o['value']} (dev {o['deviation']} > tol 16)")
                report["findings"].append({"family": fam, "metric": "container width", "route": o["route"],
                                           "value": o["value"], "family_median": rep["median"],
                                           "tolerance": 16, "deviation": o["deviation"]})

        # header
        hh = [(r, px((data[r].get("header") or {}).get("style", {}).get("height"))) for r in famroutes]
        hy = [(r, (data[r].get("header") or {}).get("rect", {}).get("y")) for r in famroutes]
        rep = var_stats(hh, lambda x: x, 2, "header height", famroutes)
        if rep:
            famrep["header height"] = rep
            print(f"  header height{'':27} median={rep['median']:<9} spread={rep['spread']} values={uniq([v for _,v in hh])}")
            for o in rep["outliers"]:
                print(f"     !! DRIFT {o['route']}: {o['value']} (dev {o['deviation']} > tol 2)")
                report["findings"].append({"family": fam, "metric": "header height", "route": o["route"],
                                           "value": o["value"], "family_median": rep["median"],
                                           "tolerance": 2, "deviation": o["deviation"]})
        pos = {p for p in [ (data[r].get('header') or {}).get('style', {}).get('position') for r in famroutes ] if p}
        print(f"  header position variants: {pos}  header y: {uniq([v for _,v in hy])}")

        # bg sequence
        print(f"  bg sequence per route (first 8 sections):")
        for r in famroutes:
            bgs = [s.get("bg") for s in (data[r].get("sections") or [])[:8]]
            report["bg_sequences"].setdefault(fam, {})[r] = bgs
            print(f"    {r:<42} {' > '.join(bgs)}")
        # off-token bg check (global)
        for r in famroutes:
            for i, s in enumerate(data[r].get("sections") or []):
                bg = s.get("bg")
                if bg and bg not in KNOWN_BG and bg != "rgba(0, 0, 0, 0)":
                    print(f"     !! OFF-TOKEN BG {r} s{i:02d}: {bg}")
                    report["findings"].append({"family": fam, "metric": "section bg off-token",
                                               "route": r, "value": bg, "section_index": i,
                                               "severity": "P3"})
        report["families"][fam] = famrep

    # ---------- global header height across ALL routes ----------
    print("\n" + "=" * 100)
    print("HEADER — ALL ROUTES")
    hh = [(r, px((data[r].get("header") or {}).get("style", {}).get("height"))) for r in routes if r in data]
    vals = [v for _, v in hh if v is not None]
    med = statistics.median(vals)
    print(f"  global header height median={med}px spread={spread(vals)} values={uniq(vals)}")
    for r, v in hh:
        if v is not None and abs(v - med) > 2:
            print(f"     !! HEADER DRIFT {r}: {v}px (dev {round(v-med,2)}px)")
            report["findings"].append({"family": "global", "metric": "header height", "route": r,
                                       "value": v, "site_median": med, "tolerance": 2,
                                       "deviation": round(v - med, 2)})

    # global container width
    cw = [(r, (data[r].get("container") or {}).get("rect", {}).get("w")) for r in routes if r in data]
    vals = [v for _, v in cw if v is not None]
    print(f"  global container width values: {uniq(vals)} (spread={spread(vals)})")

    # global h2 first-four sizes
    print("\n  h2 fontSize across routes (first h2 of each route):")
    h2fs = {}
    for r in routes:
        if r not in data:
            continue
        h2s = data[r].get("h2s") or []
        if h2s:
            fs = px(h2s[0]["style"].get("fontSize"))
            h2fs[r] = fs
    if h2fs:
        med = statistics.median([v for v in h2fs.values() if v])
        print(f"    median={med}px spread={spread(list(h2fs.values()))}")
        for r, v in sorted(h2fs.items(), key=lambda kv: kv[1] or 0):
            print(f"      {r:<42} {v}")

    with open(OUT, "w") as f:
        json.dump({"h1s": h1s, "report": report}, f, indent=1)
    print(f"\nsummary -> {OUT}")
    print(f"TOTAL FINDINGS (candidate deviations): {len(report['findings'])}")


if __name__ == "__main__":
    main()
