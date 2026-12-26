#!/usr/bin/env python3
"""A2 helper: run z-ai vision CLI on an image, print + save the response."""
import subprocess, sys, os, json, time

INSPECT_PROMPT = (
    "You are a meticulous frontend QA inspector looking at a screenshot of route {route} of "
    "harchsecurity.tech (desktop {vp}px, grayscale near-black/off-white design). "
    "This image is: {what}. "
    "List EVERY visual defect visible: overlapping or colliding text, elements touching that should "
    "have separation, misaligned elements, inconsistent grid columns, cramped or uneven spacing, "
    "truncated words or clipped text, mis-centered icons, asymmetric composition errors, text "
    "colliding with decorative cables/lines/illustrations, broken visual hierarchy, sections that "
    "look unfinished or generic-template. For each defect give approximate position (which section, "
    "left/center/right) and severity (P0 broken / P1 major overlap / P2 noticeable / P3 minor). "
    "Text intentionally rendered over a dark canvas background is design, NOT a defect. "
    "Be exhaustive but only report REAL defects. If none, say 'NO DEFECTS FOUND'."
)

def main():
    img = sys.argv[1]
    route = sys.argv[2] if len(sys.argv) > 2 else "/"
    what = sys.argv[3] if len(sys.argv) > 3 else "the full viewport"
    vp = sys.argv[4] if len(sys.argv) > 4 else "1440"
    prompt = INSPECT_PROMPT.format(route=route, what=what, vp=vp)
    out = f"/tmp/A2-vlm-{os.path.basename(img)}.json"
    attempt = 0
    while True:
        attempt += 1
        r = subprocess.run(["z-ai", "vision", "-p", prompt, "-i", img, "-o", out],
                           capture_output=True, text=True, timeout=240)
        if r.returncode == 0 and "429" not in (r.stdout + r.stderr):
            break
        if attempt >= 6:
            print("VLM giving up after", attempt, "attempts:", r.stderr[-300:])
            sys.exit(1)
        wait = min(20 * attempt, 90)
        print(f"retry {attempt} after {wait}s (429)")
        time.sleep(wait)
    try:
        content = json.load(open(out))["choices"][0]["message"]["content"]
    except Exception as e:
        print("parse error", e, open(out).read()[:400])
        sys.exit(1)
    print(f"### {img} ({what})")
    print(content)

if __name__ == "__main__":
    main()
