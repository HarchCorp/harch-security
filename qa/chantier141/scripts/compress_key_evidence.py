#!/usr/bin/env python3
"""Compress curated key evidence images into qa/chantier141/evidence/key/."""
import os
from PIL import Image

KEY = [
    "qa/chantier141/evidence/verify/home-console-full.png",
    "qa/chantier141/evidence/verify/enterprise-metrics.png",
    "qa/chantier141/evidence/verify/writing-plate-tablet.png",
    "qa/chantier141/evidence/fixcheck/blackbox.desktop.png",
    "qa/chantier141/evidence/fixcheck/enterprise.desktop.png",
    "qa/chantier141/evidence/fixcheck/contact.desktop.png",
    "qa/chantier141/evidence/fixcheck/codereview.mobile.png",
    "qa/chantier141/evidence/fixcheck/whitebox.mobile.png",
    "qa/chantier141/evidence/fixcheck/writing.mobile.png",
    "qa/chantier141/evidence/fixcheck/contact-select.png",
]
os.chdir("/home/z/my-project/harch-security")
os.makedirs("qa/chantier141/evidence/key", exist_ok=True)
for p in KEY:
    if not os.path.exists(p):
        print("missing:", p)
        continue
    base = os.path.basename(p).rsplit(".", 1)[0]
    out = f"qa/chantier141/evidence/key/{base}.jpg"
    im = Image.open(p).convert("RGB")
    w, h = im.size
    if w > 1100:
        im = im.resize((1100, int(h * 1100 / w)), Image.LANCZOS)
    im.save(out, "JPEG", quality=82, optimize=True)
    print(f"{base}: {os.path.getsize(p)//1024}KB -> {os.path.getsize(out)//1024}KB")
