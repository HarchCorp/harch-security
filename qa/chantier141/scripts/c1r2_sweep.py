#!/usr/bin/env python3
"""C1r round-2 mobile geometry sweep driver — runs h141.py geometry for all 31 routes at mobile 390x844."""
import json, subprocess, sys, time

ROUTES = json.load(open("/home/z/my-project/harch-security/qa/chantier141/registry/routes.json"))["routes"]
H141 = "/home/z/my-project/harch-security/qa/chantier141/scripts/h141.py"
LOG = "/home/z/my-project/harch-security/qa/chantier141/evidence/C1r/sweep-run.log"

only = sys.argv[1:] if len(sys.argv) > 1 else None
out_lines = []
for i, r in enumerate(sorted(ROUTES), 1):
    if only and r not in only:
        continue
    t0 = time.time()
    res = subprocess.run([sys.executable, H141, "geometry", "--route", r, "--vp", "mobile"],
                         capture_output=True, text=True, timeout=300)
    dt = time.time() - t0
    # read the written json for the count
    slug = (r.strip("/").replace("/", "-") or "home") + ".mobile"
    try:
        d = json.load(open(f"/home/z/my-project/harch-security/qa/chantier141/evidence/geometry/{slug}.json"))
        n = len(d["issues"])
    except Exception as e:
        n = -1
    line = f"[{i:02d}/31] {r} issues={n} rc={res.returncode} dt={dt:.0f}s"
    print(line, flush=True)
    out_lines.append(line)

with open(LOG, "w") as f:
    f.write("\n".join(out_lines) + "\n")
print("DONE", len(out_lines), "routes")
