#!/usr/bin/env python3
"""A3 VLM runner with 429-retry backoff. Usage: a3_vlm_run.py <list-file>
list file lines: <png_relative_path>|<vp-label>|<route-label>|<out-json-path>
"""
import json, os, subprocess, sys, time

ROOT = "/home/z/my-project/harch-security"

PROMPT = ("Meticulous frontend QA inspector. This is a {vp} view of route {route} of harchsecurity.tech "
          "(grayscale design: near-black bg, off-white text). List EVERY visual defect you actually see: "
          "awkward squeezed or stretched composition, columns reflowing badly, elements overlapping or touching, "
          "misaligned grids, truncated or clipped text, cramped spacing, hero canvases misplaced over text, "
          "broken asymmetric layouts, headers/nav wrapping badly. Position + severity (P0 broken, P1 major, "
          "P2 noticeable, P3 minor) for each. Only REAL defects — dark hero canvas with text over it is intentional "
          "design; dense terminal aesthetics inside product mockups are intentional.")


def run_one(png, vp, route, out):
    p = PROMPT.format(vp=vp, route=route)
    for attempt in range(8):
        r = subprocess.run(["z-ai", "vision", "-p", p, "-i", png, "-o", out],
                           capture_output=True, text=True, timeout=180)
        if os.path.exists(out):
            try:
                content = json.load(open(out))["choices"][0]["message"]["content"]
                return content
            except Exception:
                pass
        time.sleep(20 * (attempt + 1))
    return None


def main():
    lst = sys.argv[1]
    for line in open(lst):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        png, vp, route, out = line.split("|")
        pngp = f"{ROOT}/{png}"
        outp = f"{ROOT}/{out}"
        if os.path.exists(outp):  # resume support
            print(f"SKIP (exists): {out}")
            continue
        content = run_one(pngp, vp, route, outp + ".tmp")
        if content is None:
            print(f"FAILED: {png}")
            continue
        os.replace(outp + ".tmp", outp)
        print(f"OK: {out}")
        time.sleep(6)


if __name__ == "__main__":
    main()
