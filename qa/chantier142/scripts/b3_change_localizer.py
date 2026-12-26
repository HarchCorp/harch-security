"""B3 change-localizer: find WHERE the big one-shot changes happened
(h-notes 52%, h-runs-b 15%) — bbox of changed pixels between two frames —
plus a timed probe of trident /solutions/cloud hero canvas."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b3_common import ev_path, dump, diff_pct
from PIL import Image, ImageChops
from b3_timed_frames import timed_probe
from playwright.sync_api import sync_playwright
from b3_common import new_context, goto


def change_bbox(a_path, b_path, tol=12):
    a = Image.open(a_path).convert("RGB")
    b = Image.open(b_path).convert("RGB")
    if a.size != b.size:
        return None
    d = ImageChops.difference(a, b).convert("L")
    bbox = d.point(lambda v: 255 if v > tol else 0).getbbox()
    if not bbox:
        return None
    W, H = a.size
    return {"bbox": list(bbox),
            "w": bbox[2] - bbox[0], "h": bbox[3] - bbox[1],
            "area_pct": round(100.0 * (bbox[2] - bbox[0]) * (bbox[3] - bbox[1]) / (W * H), 1),
            "viewport": [W, H]}


def main():
    out = {}
    # which frames hold the swaps
    for label, frames in [("h-notes", [f"time-harch-h-notes-f{i}.jpg" for i in range(6)]),
                          ("h-runs-b", [f"time-harch-h-runs-b-f{i}.jpg" for i in range(6)]),
                          ("h-killchain", [f"time-harch-h-killchain-f{i}.jpg" for i in range(6)]),
                          ("t-killchain-m", [f"time-trident-t-killchain-m-f{i}.jpg" for i in range(6)])]:
        seq = []
        for i in range(len(frames) - 1):
            bb = change_bbox(ev_path(frames[i]), ev_path(frames[i + 1]))
            seq.append({"i": i, "diff": diff_pct(ev_path(frames[i]), ev_path(frames[i + 1])),
                        "change": bb})
        out[label] = seq
        print(f"== {label}")
        for s in seq:
            c = s["change"]
            print(f"   f{s['i']}→f{s['i']+1}: diff={s['diff']:6} "
                  f"bbox={(c['bbox'] if c else None)} w×h={(c['w'], c['h']) if c else None} "
                  f"area={c['area_pct'] if c else 0}%")

    # trident /solutions/cloud hero canvas (the animated one per notes)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        ctx = new_context(browser, "1440x900")
        page = ctx.new_page()
        r = None
        try:
            goto(page, "trident", "/solutions/cloud")
            page.evaluate("window.scrollTo(0, 60)")
            page.wait_for_timeout(400)
            r = timed_probe(page, "trident", "t-solcloud-hero", "/solutions/cloud", 60)
            print(f"OK trident t-solcloud-hero: 6s={r['autonomous_pct_6s']} bands={r['bands_pct_6s']}")
        except Exception as e:
            print("ERR solcloud:", e)
        ctx.close()
        browser.close()
    out["t-solcloud-hero"] = r
    dump("change-localizer.json", out)


if __name__ == "__main__":
    main()
