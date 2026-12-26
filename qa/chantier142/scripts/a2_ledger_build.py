"""A2 — build the mobile section-height LEDGER deliverable.

Reads the raw per-viewport home ledgers (both sites), the tail probe
(Trident footer height, Harch duplicated footer) and the deep block probe,
and writes the paired, annotated ledger:
qa/chantier142/evidence/A2/home-mobile-sections.json

Usage: python3 qa/chantier142/scripts/a2_ledger_build.py
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.path.normpath(os.path.join(HERE, "..", "evidence", "A2"))

PAIRS = [
    # (harch ledger idx, trident ledger idx, label)
    (0, 0, "hero"),
    (2, 2, "ways-in / statement"),
    (4, 4, "kill-chain"),
    (6, 6, "runs / operating loop"),
    (8, 8, "notes / research"),
    (10, 10, "about / standards band"),
    (12, 12, "final CTA"),
]

NOTES = {
    "hero": {
        "trident": ("content col 646 (h1 40px/2 lines 181, sub 102, CTAs 110) "
                    "+ 196px strip holding a SCALED console window "
                    "(origin-top-left transform, 338px-wide glimpse cropped "
                    "by the fold) — full mock never renders at mobile"),
        "harch": ("content col 435 (h1 38px, sub 79, CTAs) + FULL ConsoleApp "
                  "mock at w-[calc(100vw-100px)]=290px rendering 948px tall "
                  "(sidebar 95 + findings rows 279/271 + report columns "
                  "602 + status bar 79) + HeroCards"),
        "strategy": ("reference scales the desktop mock down to a cropped "
                     "glimpse strip (196px); Harch ships the whole desktop "
                     "mock which reflows to 948px"),
    },
    "ways-in / statement": {
        "trident": ("h2 32px/600 2 lines 152 + 3 stacked cards 434 each "
                    "(340px square illustration + title row)"),
        "harch": ("h2 28px/500 95 + 3 stacked cards 444 each "
                  "(348px square illustration) — same grammar, tighter pads "
                  "(pt-16/pb-16=64px vs 96/96)"),
        "strategy": "Harch LEANER here — no gap; reference grammar matched",
    },
    "kill-chain": {
        "trident": ("header 276 (h2 32px + sub) + SCALED stage art 173 "
                    "(origin-top-left) + 4 stage rows x192 = 768"),
        "harch": ("header 304 (h2 33.6px + sub 136) + mobile-only figure "
                  "strip 424 (md:hidden) + mobile-only stage accordion 401 "
                  "with full narrative text + finding panel 314 (max-w-4xl "
                  "mock) — three artifacts stacked"),
        "strategy": ("reference: one scaled art + compact stage list; "
                     "Harch: figure strip + accordion + mock panel all "
                     "stacked + 406 words vs reference 141"),
    },
    "runs / operating loop": {
        "trident": ("h2 32px 76 + diagram SVG 452 (order-first at mobile) + "
                    "accordion 594 (ONE open body 172 text-only, 4 closed "
                    "rows 77px)"),
        "harch": ("h2 33.6px 107 + sub-paragraph 109 + accordion 613 "
                  "(open body 208 with tools row + chip) + pipeline panel "
                  "407 (SVG 231 + incident strip 92) + Terminal outcome "
                  "mock 251 + captions — three artifacts stacked"),
        "strategy": ("reference packs one diagram + compact accordion "
                     "(1378px, 210 nodes/65 words); Harch stacks every "
                     "desktop artifact (1841px, 199 nodes/261 words)"),
    },
    "notes / research": {
        "trident": ("header 118 + featured post 818 (h3 30px 72 + figure "
                    "460) + 3 list rows 335"),
        "harch": ("header row 108 + featured panel 963 (article 366 + "
                  "terminal mock 595) + 3-card grid 366"),
        "strategy": ("delta is the taller evidence mock (595 vs 460) + "
                     "denser card grid; near-parity"),
    },
    "about / standards band": {
        "trident": ("trust GRID 1055 (h2 130 + text + 333px object image + "
                    "408px second block w/ 209px svg objects) + paragraph "
                    "216 — object-rich, 1471px total"),
        "harch": ("2 small cards (185 + 188) + centered paragraph 245 + "
                  "112px strip = 890px"),
        "strategy": ("Harch UNDER-packs here: 590px SHORTER than the "
                     "reference — a density deficit (mirror of desktop "
                     "627 vs 796); reference spends height on composed "
                     "objects, not text"),
    },
    "final CTA": {
        "trident": "h2 32px 2 lines 152 + button row, pad 80/80",
        "harch": "h2 30.4px 129 + button row, py clamp ~84/84",
        "strategy": "near-parity (+54)",
    },
    "footer": {
        "trident": ("body-level footer 1725px (grid of 4 nav columns + "
                    "social tiles) outside main"),
        "harch": ("footer rendered TWICE on the homepage (app/page.tsx "
                  "inside div.bg-night AND app/layout.tsx after </main>) — "
                  "1821px x 2 = 3642px of stacked identical footer "
                  "(33 links, 229 words each; a2-footer-dupe.json)"),
        "strategy": ("duplicate-footer defect: +1821px of pure mobile "
                     "excess (~68% of the total +2651px); also +1168px on "
                     "desktop"),
    },
}

VPS = ["390x844", "320x568", "768x1024"]


def main():
    out = {
        "chantier": 142, "agent": "A2",
        "purpose": ("mobile homepage section-height ledger — where the "
                    "+2651px excess vs the reference lives and what the "
                    "reference does instead"),
        "sources": {
            "trident-390": "a2-trident-home-390x844-ledger.json",
            "harch-390": "a2-harch-home-390x844-ledger.json",
            "trident-320": "a2-trident-home-320x568-ledger.json",
            "harch-320": "a2-harch-home-320x568-ledger.json",
            "trident-768": "a2-trident-home-768x1024-ledger.json",
            "harch-768": "a2-harch-home-768x1024-ledger.json",
            "deep-blocks": "a2-deep-blocks-390.json",
            "tail-probe": "a2-tail-probe-390.json",
            "footer-dupe": "a2-footer-dupe.json",
        },
        "viewports": {},
    }
    for vp in VPS:
        t = json.load(open(os.path.join(EV, f"a2-trident-home-{vp}-ledger.json")))
        h = json.load(open(os.path.join(EV, f"a2-harch-home-{vp}-ledger.json")))
        row = {
            "docH_trident": t["docH"], "docH_harch": h["docH"],
            "docH_delta": h["docH"] - t["docH"],
            "sections": [],
        }
        for hi, ti, label in PAIRS:
            hs, ts = h["sections"][hi], t["sections"][ti]
            row["sections"].append({
                "label": label,
                "trident_h": ts["h"], "harch_h": hs["h"],
                "delta": hs["h"] - ts["h"],
                "trident": NOTES[label]["trident"],
                "harch": NOTES[label]["harch"],
                "reference_strategy": NOTES[label]["strategy"],
                "evidence": {
                    "trident_shot": f"a2-trident-home-{vp}-sec{ti:02d}.png",
                    "harch_shot": f"a2-harch-home-{vp}-sec{hi:02d}.png",
                },
            })
        if vp == "390x844":
            tail = json.load(open(os.path.join(EV, "a2-tail-probe-390.json")))
            dupe = json.load(open(os.path.join(EV, "a2-footer-dupe.json")))["390x844"]
            row["sections"].append({
                "label": "footer",
                "trident_h": 1725,
                "harch_h": dupe["footers"][0]["h"] * dupe["count"],
                "delta": dupe["footers"][0]["h"] * dupe["count"] - 1725,
                "trident": NOTES["footer"]["trident"],
                "harch": NOTES["footer"]["harch"],
                "reference_strategy": NOTES["footer"]["strategy"],
                "evidence": {
                    "trident_shot": "a2-tail-probe-390.json (body>footer)",
                    "harch_shot": ("a2-harch-home-390x844-footer-dupe-boundary.png, "
                                   "a2-footer-dupe.json"),
                },
            })
        out["viewports"][vp] = row

    # 390 decomposition: where the excess lives
    v = out["viewports"]["390x844"]
    decomp = []
    for s in v["sections"]:
        decomp.append({"label": s["label"], "delta": s["delta"]})
    decomp.append({"label": "chrome offset (announcement+header)",
                   "delta": 105 - 40})
    out["decomposition_390"] = {
        "total_docH_delta": v["docH_delta"],
        "contributors": decomp,
        "excess_split": {
            "duplicate_footer": 1821,
            "composition": v["docH_delta"] - 1821,
        },
        "composition_only_story": (
            "without the duplicated footer Harch would stand ~12690px vs "
            "11834 (+856): +461 hero full-mock reflow, +463 runs artifact "
            "stacking, +289 kill-chain triple-artifact stacking, +158 "
            "notes mock, +54 CTA, +65 chrome, MINUS 149 ways and 581 "
            "about-band where Harch is leaner than the reference"),
    }
    json.dump(out, open(os.path.join(EV, "home-mobile-sections.json"), "w"),
              indent=1)
    print(f"ledger written: {len(v['sections'])} paired sections @390, "
          f"delta {v['docH_delta']}px = "
          f"{out['decomposition_390']['excess_split']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
