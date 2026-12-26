"""B2 — builds the consolidated mobile depth-summary table from the per-route
depth JSONs (chantier 142). Output: evidence/B2/b2-depth-summary.json —
per-route hero depth rows for both sites + the homepages' full per-section
depth census, the numbers the gaps-B2 registry cites."""
import json, glob, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EVID = os.path.normpath(os.path.join(HERE, "..", "evidence", "B2"))


def row_from_section(s):
    dep = s["depth"]
    return {"n": s["n"], "h": s["h"], "heading": s.get("heading"),
            "sh": dep["shadowN"], "gr": dep["gradN"],
            "tr": dep["transformN"], "anim": dep["runAnimN"],
            "cv": dep["canvasN"], "pos": dep["positionedN"],
            "imgs": dep["imgN"], "svg": dep["svgN"],
            "zMax": dep["zIndexMax"], "bd": dep["backdropN"]}


def main():
    out = {"routes": {}, "home_sections": {}}
    for f in sorted(glob.glob(os.path.join(EVID, "b2-depth-*.json"))):
        if "summary" in f:
            continue
        d = json.load(open(f))
        key = f"{d['site']}:{d['route']}:{d['vw']}x{d['vh']}"
        s0 = d["sections"][0] if d["sections"] else {}
        out["routes"][key] = {
            "docH": d["docH"], "heroH": s0.get("h"),
            "hero": row_from_section(s0) if s0 else None,
            "sections": len(d["sections"]),
            "planesHero": s0.get("planes", [])[:6] if s0 else [],
        }
        if d["route"] == "/" and d.get("vw") == 390:
            out["home_sections"][d["site"]] = [
                row_from_section(s) for s in d["sections"]]
    json.dump(out, open(os.path.join(EVID, "b2-depth-summary.json"), "w"),
              indent=1)
    n = len(out["routes"])
    print(f"summary rows: {n} routes -> b2-depth-summary.json")


if __name__ == "__main__":
    main()
