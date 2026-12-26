#!/usr/bin/env python3
"""Run z-ai vision QA inspection over images; save per-image JSON to evidence/A1/vlm/.
Throttled + retry on 429. Usage: a1_vlm.py img1 [img2 ...]"""
import json, os, subprocess, sys, time

PROMPT = ("You are a meticulous frontend QA inspector looking at a MOBILE (390px wide) screenshot "
          "of a page/section of harchsecurity.tech (grayscale design: near-black, off-white, graphite; "
          "hero text over dark dotted canvas IS intentional design; simulated terminal/mock UIs are intentional; "
          "a fixed/sticky site header appearing at an odd height inside a section screenshot is a capture "
          "artifact of the screenshot method, NOT a defect). "
          "List EVERY visual defect visible: overlapping or colliding text, text touching or clipped by container "
          "edges, elements overlapping each other, misaligned elements, broken columns, cramped or inconsistent "
          "spacing, truncated words, mis-centered icons, awkward composition, text over decorative illustration "
          "that hurts readability. For each defect give approximate position (top/middle/bottom, left/center/right) "
          "and severity (P1 major / P2 noticeable / P3 minor). Be exhaustive but ONLY report REAL defects. "
          "If the image is a partial crop of a tall section, judge only what is visible; cut content at top/bottom "
          "edges of the crop is NOT a defect. End with a line 'DEFECTS: n'.")

OUT = "qa/chantier141/evidence/A1/vlm"
TMP = "/tmp/A1-vlm-one.json"

def run(img):
    name = os.path.basename(img).replace('.png', '')
    dst = f"{OUT}/{name}.json"
    if os.path.exists(dst):
        return dst, None
    for attempt in range(5):
        try: os.remove(TMP)
        except OSError: pass
        r = subprocess.run(["z-ai", "vision", "-p", PROMPT, "-i", img, "-o", TMP],
                           capture_output=True, text=True, timeout=240)
        if os.path.exists(TMP):
            data = json.load(open(TMP))
            content = data["choices"][0]["message"]["content"]
            json.dump({"img": img, "content": content}, open(dst, "w"), indent=1)
            return dst, content
        if "429" in (r.stderr + r.stdout):
            wait = 20 * (attempt + 1)
            print(f"  [429 rate-limited on {name}; waiting {wait}s]", flush=True)
            time.sleep(wait)
        else:
            return dst, "FAILED: " + (r.stdout + r.stderr)[-300:]
    return dst, "FAILED after retries (429)"

if __name__ == "__main__":
    for img in sys.argv[1:]:
        dst, content = run(img)
        print(f"\n########## {os.path.basename(img)}", flush=True)
        print(content if content else "(cached — see vlm json)")
        time.sleep(4)
