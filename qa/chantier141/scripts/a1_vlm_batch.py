#!/usr/bin/env python3
"""A1 batch VLM inspector — chantier 141.

Usage:
  python3 qa/chantier141/scripts/a1_vlm_batch.py --route /platform --imgs a.png,b.png [--label vp]
Builds a strict QA prompt, calls `z-ai vision` with multiple -i images, prints the content.
"""
import argparse, json, os, subprocess, sys, tempfile, time

BASE = "/home/z/my-project/harch-security/qa/chantier141/evidence/A1"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--route", required=True)
    ap.add_argument("--imgs", required=True, help="comma-separated basenames in evidence/A1")
    ap.add_argument("--label", default="sections")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    imgs = [x for x in a.imgs.split(",") if x.strip()]
    paths = [os.path.join(BASE, x) for x in imgs]
    for p in paths:
        if not os.path.exists(p):
            print(f"MISSING {p}", file=sys.stderr); sys.exit(2)

    n = len(paths)
    listing = "\n".join(f"  IMAGE {i+1} of {n} = {os.path.basename(p)}" for i, p in enumerate(paths))
    prompt = (
        "You are a meticulous frontend QA inspector. These are MOBILE screenshots (390px viewport width) "
        f"of route {a.route} of harchsecurity.tech, a dark grayscale site (near-black #0c0d10 background, off-white text). "
        f"You are shown {n} consecutive screenshot{'s' if n>1 else ''} of this route, in order:\n{listing}\n"
        "For EACH image (refer to them by their filename), list EVERY visual defect visible: "
        "overlapping or colliding text, text touching or clipped by container edges or borders, elements overlapping each other, "
        "misaligned rows/columns, broken grids, cramped or inconsistent spacing, truncated words, mis-centered icons, "
        "awkward composition, or text sitting on decorative illustration/cables so that readability suffers. "
        "For each defect: image filename, approximate position (top/middle/bottom + left/center/right), a one-line factual description, "
        "and severity (P1 major overlap/broken layout, P2 noticeable spacing/alignment/typography issue, P3 minor polish). "
        "Do NOT report intentional design (dark canvas background behind hero text, decorative grid lines behind content) UNLESS text "
        "actually collides with those decorations and readability suffers. Do NOT invent defects. If an image looks clean, say 'CLEAN'. "
        "Be exhaustive but only report REAL defects you can see."
    )

    out = a.out or os.path.join(BASE, f"vlm-{a.route.replace('/', '_').strip('_') or 'home'}-{a.label}.json")
    slug = a.route.replace('/', '_').strip('_') or 'home'
    cmd = ["z-ai", "vision", "-p", prompt]
    for p in paths:
        cmd += ["-i", p]
    cmd += ["-o", out]
    content = None
    for attempt in range(1, 8):
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if r.returncode == 0 and os.path.exists(out):
            try:
                d = json.load(open(out))
                content = d["choices"][0]["message"]["content"]
                break
            except Exception:
                pass
        wait = 12 * attempt
        print(f"[retry {attempt}] vision call failed (rc={r.returncode}); waiting {wait}s — {r.stderr[:120]}", file=sys.stderr)
        time.sleep(wait)
    if content is None:
        print("VLM call failed after retries", file=sys.stderr); sys.exit(1)
    print(f"\n===== VLM {a.route} [{a.label}] — {n} img(s): {','.join(imgs)} =====")
    print(content)

if __name__ == "__main__":
    main()
