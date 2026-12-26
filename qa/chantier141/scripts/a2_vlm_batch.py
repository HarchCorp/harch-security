#!/usr/bin/env python3
"""A2 batch VLM inspection driver (resumable).

For each route: run z-ai vision on viewport.png + every section shot s00..sNN,
save raw responses to evidence/A2/vlm/<base>.<stem>.vlm.json, log progress.
Usage: python3 a2_vlm_batch.py /about /contact ... [--vp desktop] [--tag A2]
"""
import json, os, subprocess, sys, time, glob

ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence"
LOG = "/tmp/A2-vlm-progress.log"

INSPECT_PROMPT = (
    "You are a meticulous frontend QA inspector looking at a DESKTOP (1440px) screenshot of route {route} "
    "of harchsecurity.tech (grayscale design: near-black #0c0d10, off-white #f4f4f5, graphite tones). "
    "This image is: {what}. "
    "List EVERY visual defect visible: overlapping or colliding text, elements touching that should have "
    "separation, misaligned elements, inconsistent grid columns, cramped or uneven spacing, truncated words "
    "or clipped text, mis-centered icons, asymmetric composition errors, text colliding with decorative "
    "cables/lines/illustrations/diagram elements, broken visual hierarchy, sections that look unfinished or "
    "generic-template. For each defect give approximate position (which section, left/center/right) and "
    "severity (P0 broken / P1 major overlap / P2 noticeable / P3 minor). "
    "Text intentionally rendered over a dark canvas background is design, NOT a defect; text colliding with "
    "decorative cables/lines/illustrations IS a defect. Console-mock micro-labels below 9px count as P3. "
    "Be exhaustive but only report REAL defects. If none, say 'NO DEFECTS FOUND'."
)

def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")

def vlm(img, route, what, outpath):
    prompt = INSPECT_PROMPT.format(route=route, what=what)
    attempt = 0
    while True:
        attempt += 1
        try:
            r = subprocess.run(["z-ai", "vision", "-p", prompt, "-i", img, "-o", outpath],
                               capture_output=True, text=True, timeout=240)
        except subprocess.TimeoutExpired:
            r = None
        if r and r.returncode == 0 and "429" not in (r.stdout + r.stderr):
            try:
                content = json.load(open(outpath))["choices"][0]["message"]["content"]
            except Exception as e:
                log(f"parse error {outpath}: {e}")
                return None
            time.sleep(6)  # pacing between successful calls
            return content
        if attempt >= 15:
            log(f"GIVING UP {img} after {attempt} attempts: {(r.stderr if r else 'timeout')[-200:]}")
            return None
        wait = min(10 * attempt, 60)
        log(f"retry {attempt} after {wait}s (429/rv={r.returncode if r else 'TO'}) {os.path.basename(img)}")
        time.sleep(wait)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    tag = "A2"
    vp = "desktop"
    for a in sys.argv[1:]:
        if a.startswith("--tag"):
            tag = a.split("=")[1]
        if a.startswith("--vp"):
            vp = a.split("=")[1]
    routes = [a if a.startswith("/") else "/" + a for a in args]
    outdir = f"{EV}/{tag}/vlm"
    os.makedirs(outdir, exist_ok=True)
    for route in routes:
        base = (route.strip("/").replace("/", "-") or "home") + f".{vp}"
        imgs = [f"{EV}/{tag}/{base}.viewport.png"]
        imgs += sorted(glob.glob(f"{EV}/{tag}/{base}.s*.png"))
        for img in imgs:
            stem = os.path.basename(img).replace(f"{base}.", "").replace(".png", "")
            outpath = f"{outdir}/{base}.{stem}.vlm.json"
            if os.path.exists(outpath) and os.path.getsize(outpath) > 50:
                log(f"SKIP (exists) {os.path.basename(img)}")
                continue
            what = "the browser viewport (top 900px of the page)" if stem == "viewport" else f"page section #{stem} (full-width strip)"
            log(f"VLM start {img} [{what}]")
            c = vlm(img, route, what, outpath)
            if c is not None:
                n = len(c)
                log(f"VLM done  {os.path.basename(img)} -> {os.path.basename(outpath)} ({n} chars)")
    log("BATCH COMPLETE " + " ".join(routes))

if __name__ == "__main__":
    main()
