#!/usr/bin/env python3
"""Chantier 141 — technical director consolidation.

Scans all nine agents' evidence:
  - evidence/*/vlm/*.json        (VLM inspections: raw {choices} or simplified {img,content})
  - registry/defects-*.json     (recorded defects)
  - evidence/B1|B2|B3/*.json     (interaction + motion findings)
  - evidence/geometry/*.json    (instrument sweep results)
  - evidence/c3-tokens-summary.json, pixel/, typo/, zindex/ (C3 forensics)
Produces: registry/CONSOLIDATED.json + coverage stats printed.
"""
import json, glob, os, re, sys

ROOT = "/home/z/my-project/harch-security/qa/chantier141"
EV = f"{ROOT}/evidence"
REG = f"{ROOT}/registry"


def vlm_content(path):
    try:
        d = json.load(open(path))
    except Exception:
        return None, None
    if "choices" in d:
        try:
            return d["choices"][0]["message"]["content"], "raw"
        except Exception:
            return None, None
    if "content" in d:
        return d["content"], "simple"
    return None, None


def main():
    vlm_findings = []  # (agent, img, content)
    for agent in ["A1", "A2", "A3", "B1", "B2", "B3"]:
        for f in sorted(glob.glob(f"{EV}/{agent}/vlm/*.json")) + sorted(glob.glob(f"{EV}/{agent}/*.vlm.json")):
            c, kind = vlm_content(f)
            if c:
                vlm_findings.append({"agent": agent, "file": f.split(f"evidence/")[-1], "content": c[:3000]})
    # also C-team vlm dirs
    for f in sorted(glob.glob(f"{EV}/vlm-c3/*.json")):
        c, kind = vlm_content(f)
        if c:
            vlm_findings.append({"agent": "C3", "file": f.split("evidence/")[-1], "content": c[:3000]})

    recorded = {}
    for f in sorted(glob.glob(f"{REG}/defects-*.json")):
        agent = os.path.basename(f).replace("defects-", "").replace(".json", "")
        try:
            recorded[agent] = json.load(open(f))["defects"]
        except Exception:
            recorded[agent] = []

    # interaction findings
    inter = []
    for pattern, label in [(f"{EV}/B1/*.interact.json", "B1-interact"), (f"{EV}/B2/*.interact.json", "B2-interact"),
                            (f"{EV}/B2/*.full-audit.json", "B2-fullaudit"), (f"{EV}/B1/b1_*.json", "B1-probe"),
                            (f"{EV}/B3/*.json", "B3-motion")]:
        for f in sorted(glob.glob(pattern)):
            try:
                d = json.load(open(f))
                inter.append({"file": f.split("evidence/")[-1], "label": label, "data": d})
            except Exception:
                pass

    # geometry sweep summary
    geo = {}
    for f in sorted(glob.glob(f"{EV}/geometry/*.json")):
        try:
            d = json.load(open(f))
            slug = os.path.basename(f).replace(".json", "")
            geo[slug] = {"route": d.get("route"), "vp": d.get("viewport"), "n_issues": len(d.get("issues", [])),
                         "kinds": {}}
            for i in d.get("issues", []):
                k = i.get("kind", "?")
                geo[slug]["kinds"][k] = geo[slug]["kinds"].get(k, 0) + 1
        except Exception:
            pass

    out = {"vlm_findings": vlm_findings, "recorded": recorded,
           "interaction": [{ "file": i["file"], "label": i["label"], "keys": list(i["data"].keys()) if isinstance(i["data"], dict) else []} for i in inter],
           "geometry_summary": geo,
           "counts": {"vlm": len(vlm_findings), "recorded": {k: len(v) for k, v in recorded.items()},
                      "geometry_files": len(geo)}}
    with open(f"{REG}/CONSOLIDATED.json", "w") as f:
        json.dump(out, f, indent=1)

    print("VLM inspection outputs:", len(vlm_findings))
    for a in ["A1", "A2", "A3", "B1", "B2", "B3", "C3"]:
        n = sum(1 for v in vlm_findings if v["agent"] == a)
        print(f"  {a}: {n} vlm outputs; recorded defects: {len(recorded.get(a, []))}")
    print("interaction/evidence files:", len(inter))
    print("geometry files:", len(geo))
    nod = [v for v in vlm_findings if "NO DEFECTS FOUND" not in v["content"].upper()]
    print("vlm outputs WITH defect content:", len(nod))


if __name__ == "__main__":
    main()
