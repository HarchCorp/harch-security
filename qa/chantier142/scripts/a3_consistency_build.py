"""Chantier 142 — A3 build harch-consistency-map.json (the drift map).

Rolls up qa/chantier142/evidence/A3/drift/harch-*-*.json (13 content-heavy
routes × 3 viewports) + the editorial-route measurements (evidence/A3/editorial)
into one cross-page composition consistency map:
  per route      — hero pattern, reading column, card grammar, seam grammar
  grammar        — the tokens the estate actually shares
  drift          — every place a page breaks the shared grammar
  reference      — Trident's measured grammar for the same dimensions

Usage: python3 a3_consistency_build.py
Output: qa/chantier142/evidence/A3/harch-consistency-map.json
"""
import glob, json, os, re
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
ED = os.path.join(ROOT, "qa", "chantier142", "evidence", "A3", "editorial")
DR = os.path.join(ROOT, "qa", "chantier142", "evidence", "A3", "drift")
OUT = os.path.join(ROOT, "qa", "chantier142", "evidence", "A3", "harch-consistency-map.json")

FAMILY = {
    "/": "home",
    "/how-it-works": "how-it-works",
    "/solutions": "solutions-hub",
    "/solutions/engineering-teams": "solutions-sub",
    "/solutions/enterprise": "solutions-sub",
    "/solutions/security-teams": "solutions-sub",
    "/solutions/startups": "solutions-sub",
    "/platform": "platform-hub",
    "/platform/agents": "platform-sub",
    "/platform/black-box": "platform-sub",
    "/platform/cloud": "platform-sub",
    "/platform/code-review": "platform-sub",
    "/platform/white-box": "platform-sub",
}


def tone_of(bg: str):
    if not bg or bg.startswith("rgba(0, 0, 0, 0"):
        return None  # transparent/pattern — not a tone seam
    m = re.match(r"rgba?\((\d+),\s*(\d+),\s*(\d+)", bg)
    if not m:
        return None
    lum = (int(m[1]) * .2126 + int(m[2]) * .7152 + int(m[3]) * .0722) / 255
    return "dark" if lum < .35 else "light"


def hero_pattern(hero):
    if not hero:
        return None
    grid = (hero.get("grid") or "").strip()
    if grid and " " in grid:
        return "split-asymmetric"
    if grid:
        return "split-single-col"
    return "centered-stack"


def route_record(vw):
    path = os.path.join(DR, f"harch-{vw}.json")  # not used; files per route
    return path


def load(route, vw):
    slug = (route.strip("/") or "home").replace("/", "-")
    fn = os.path.join(DR, f"harch-{slug}-{vw}.json")
    return json.load(open(fn)) if os.path.exists(fn) else None


def seams_analysis(d):
    secs = [s for s in d["sections"] if s["h"] > 30]
    bands = [(b["y"], b["y"] + b["h"], b["size"]) for b in d["pixelBands"]]
    out = []
    for i in range(len(secs) - 1):
        a, b = secs[i], secs[i + 1]
        ta, tb = tone_of(a["bg"]), tone_of(b["bg"])
        if not ta or not tb or ta == tb:
            continue
        boundary = a["y"] + a["h"]
        hit = next((sz for (y0, y1, sz) in bands
                    if abs(y0 - boundary) < 8 or abs(y1 - boundary) < 8), None)
        out.append({"from": ta, "to": tb, "band": hit})
    return out


def build():
    routes = {}
    for route, fam in FAMILY.items():
        recs = {}
        for vw in ("desktop", "laptop", "tablet"):
            d = load(route, vw)
            if not d:
                continue
            hero = d["hero"] or {}
            recs[vw] = {
                "docH": d["docH"],
                "hero": {
                    "pattern": hero_pattern(hero),
                    "h1fs": hero.get("fs"), "h1fw": hero.get("fw"), "h1w": hero.get("w"),
                    "heroH": hero.get("secH"), "grid": (hero.get("grid") or "").replace("\n", " "),
                    "canvas": hero.get("canvas"),
                },
                "column": {"x": d["column"]["x"], "maxW": d["column"]["maxW"]},
                "cards": [
                    {"tpl": c["tpl"].replace("\n", " "), "n": c["n"],
                     "radius": c["cardRadius"], "w": c["w"]}
                    for c in d["cards"][:4]
                ],
                "seams": seams_analysis(d),
                "bands": [b["size"] for b in d["pixelBands"]],
                "footerGap": d["footer"]["gap"],
                "containerH": d["containerH"],
            }
        # summary over desktop
        dd = recs.get("desktop", {})
        missing = [s for s in dd.get("seams", []) if not s["band"]]
        routes[route] = {
            "family": fam,
            "viewports": recs,
            "_missing_bands": len(missing),
        }

    # ------- editorial family records (from a3_editorial.py output) ------
    def ed(slug):
        fn = os.path.join(ED, f"{slug}-desktop.json")
        return json.load(open(fn)) if os.path.exists(fn) else None

    essays = [ed(f"harch-writing-{s}") for s in
              ("anatomy-of-an-idor", "dependency-confusion", "ssrf-the-door-to-your-cloud", "the-offensive-turn")]
    guides = [ed(f"harch-guides-{s}") for s in
               ("ai-penetration-testing", "choosing-an-ai-pentest-vendor", "cloud-attack-paths", "continuous-pentesting")]
    tblogs = [ed(f"trident-blog-{s}") for s in
              ("pkgconf-env-shell-injection", "oracle-bounds-mismatch-vault-freeze", "cisco-cucm-rce")]
    tresp = [ed(f"trident-resources-{s}") for s in ("ai-penetration-testing", "cloud-attack-path-analysis")]

    def fam_summary(rows, key):
        rows = [r for r in rows if r]
        return {
            "n": len(rows),
            "medianCPL": sorted(r["column"]["medianCPL"] for r in rows),
            "medianW": sorted(r["column"]["medianW"] for r in rows),
            "colX": sorted(set(r["column"]["modalX"] for r in rows)),
            "pStyles": rows[0]["column"]["pStyles"][0] if rows and rows[0]["column"]["pStyles"] else None,
            "rails": sorted(set((r["rails"][0]["w"] if r["rails"] else None) for r in rows)),
            "railTop": sorted(set((r["rails"][0]["top"] if r["rails"] else None) for r in rows)),
            "h1": sorted(set((r["hero"] or {}).get("fs") for r in rows)),
            "h2": sorted(set(r["ramp"].get("h2", {}).get("fs") for r in rows if r["ramp"].get("h2"))),
            "h3": sorted(set(r["ramp"].get("h3", {}).get("fs") for r in rows if r["ramp"].get("h3"))),
            "codeChrome": [r["codeBlocks"][0] for r in rows if r["codeBlocks"]][:1],
            "figureWidths": sorted(set(f["w"] for r in rows for f in r["figures"])),
        }

    map_ = {
        "agent": "A3",
        "generated": datetime.now(timezone.utc).isoformat(),
        "source": {
            "drift": "evidence/A3/drift/harch-{route}-{vw}.json (13 routes x 3 viewports)",
            "editorial": "evidence/A3/editorial/{site}-{slug}-{vw}.json (17 routes x 3 viewports)",
            "reference_heroes": "evidence/A3/drift/trident-ref-heroes.json (12 routes)",
        },
        "shared-grammar-observed": {
            "container": "container-h = 1280px max-width on all 13 marketing routes (13/13)",
            "body_reading_column": "672px max-w anchored x=120 on all 13 marketing routes; "
                                    "feature-row text 576px @ x=164 (solutions family); "
                                    "FAQ answers 672px @ x=606 (FaqBlock grid 1fr/1.6fr) on every route that has one",
            "card_grids": "3-col 378-389px and 4-col 288px grids, radius 0px, hairline borders; "
                          "night mockup chrome intentionally rounded 3-6px (window chrome, not card grammar)",
            "seams": "page64 PixelBand at every light<->dark seam on 12/13 interior routes "
                     "(3-4 bands each); homepage uses 7x home160; footer entry flush (gap 0) on all",
            "hero_families": "solutions-sub: paired 2-col (611/532) 64px display + canvas band; "
                             "platform: centered stack 90px (black-box/platform night; agents/code-review light) "
                             "except cloud/white-box split; how-it-works: split 631/505 90px; "
                             "mirrors the reference's own page-by-page hero variance "
                             "(trident products: 90/96/108 centered + one 776/420 split)",
        },
        "routes": routes,
        "editorial-families": {
            "harch-essays": fam_summary(essays, "essays"),
            "harch-guides": fam_summary(guides, "guides"),
            "reference-trident-blog": fam_summary(tblogs, "trident-blog"),
            "reference-trident-resources": fam_summary(tresp, "trident-resources"),
        },
        "drift": [
            {"id": "A3-02", "route": "/how-it-works", "kind": "seam grammar",
             "finding": "3 of 4 light<->dark transitions carry NO PixelBand (night hero strip -> paper body; "
                        "paper -> mid night section; night -> paper-2). All 12 sibling interior routes band "
                        "every tone seam (3-4 page64 bands); the reference's own /how-it-works carries 2.",
             "severity": "V2"},
            {"id": "A3-01", "route": "/writing/* /guides/*", "kind": "reading type scale",
             "finding": "Essay/guide body = Archivo 17px/1.78 in 672/640px columns vs reference blog serif "
                        "21px/1.62 in 680px and resources sans 22px/1.5 in 740px — reference editorial text "
                        "is 24-29% larger at a comparable measure (CPL 65-75 on both sites).",
             "severity": "V2"},
            {"id": "A3-03", "route": "/writing/* /guides/*", "kind": "heading ramp",
             "finding": "Article ramp h1 54.4px / h2 44.6px / h3 20px = ratios 1.22 / 2.23; reference blog "
                        "64/36/24 = 1.78 / 1.5, resources 64/32/20 = 2.0 / 1.6. Harch h2 nearly rivals h1 "
                        "and nothing exists between 20 and 44.6px.",
             "severity": "V2"},
            {"id": "A3-04", "route": "/writing/* vs /guides/*", "kind": "rail + column widths",
             "finding": "Essays rail 232px / column 42rem (672px) / hero right 420px; guides rail 240px / "
                        "column 40rem (640px) / hero right 400px — same layout pattern, two sets of numbers.",
             "severity": "V3"},
            {"id": "A3-05", "route": "/writing/* < lg", "kind": "TOC availability",
             "finding": "Essay rail is hidden lg:block (no TOC at 768px) while the guide reader keeps a "
                        "<details> disclosure of the same TOC — cross-family tablet drift.",
             "severity": "V3"},
            {"id": "A3-06", "route": "/writing/* /guides/*", "kind": "code chrome",
             "finding": "Harch code exhibits: Plex Mono 13px, exhibit-cap label (lang shown), no copy control; "
                        "reference block code carries a language label + Copy control at 14px mono.",
             "severity": "V3"},
            {"id": "A3-07", "route": "/writing/*", "kind": "figure breakout",
             "finding": "Harch exhibits never exceed the column (672/640 = 1.0x measure; hero specimen 420px = "
                        "0.63x). Reference article hero figures break the measure (1000px vs 680 = 1.47x) — "
                        "the editorial breakout gesture is absent from Harch's essays.",
             "severity": "V3"},
            {"id": "A3-08", "route": "/writing /guides (hubs)", "kind": "hub card grammar",
             "finding": "Reference /blog index = 2-col image cards (570px, 1.6/1 cover image, 32px serif h3, "
                        "60ch clamped excerpt). Harch /writing = 3-col text cards (567px, no image layer); "
                        "/guides = manual-row text rows. No visual card layer on either hub.",
             "severity": "V3"},
            {"id": "A3-09", "route": "n/a", "kind": "dismissed-with-ruling",
             "finding": "(a) Editorial footer entry is a hard light->night cut with no band — the reference "
                        "articles do the same (measured gap 0, no band on both). (b) Platform hero tone/split "
                        "variance page-by-page mirrors the reference's own products grammar (90/96/108 + split). "
                        "(c) 3-6px radii on night mockups = window chrome, not card drift. Recorded so they "
                        "are not re-litigated.",
             "severity": "dismissed"},
        ],
        "viewport-notes": {
            "1280x800": "Column/rail geometry identical to desktop (container capped 1280). docH deltas "
                        "< 4% on all 13 routes.",
            "1440x900": "Primary measurement viewport.",
            "768x1024": "Rails un-stick below lg (essays rail hidden, guides -> disclosure); reading "
                         "measure preserved (672px col, CPL 65-74) on both sites' articles.",
        },
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(map_, fh, indent=1, ensure_ascii=False)
    print(f"written {OUT} — routes={len(routes)} drift entries={len(map_['drift'])}")
    for r, v in routes.items():
        if v["_missing_bands"]:
            print(f"  MISSING BANDS: {r}: {v['_missing_bands']}")
    # cleanup keys used internally
    for v in routes.values():
        v.pop("_missing_bands", None)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(map_, fh, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    build()
