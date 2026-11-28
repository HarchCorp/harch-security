#!/usr/bin/env python3
"""Programmatic visual check of rendered PDF pages: blank-page detection + ink coverage."""
import glob, subprocess, re

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

for pdf in sorted(glob.glob('/tmp/render/*.pdf')):
    name = pdf.split('/')[-1]
    # per-page text extraction
    out = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
    pages = out.split('\f')
    blank_text = [i + 1 for i, p in enumerate(pages) if len(p.strip()) < 5]
    # ink coverage via PIL on rasterized jpgs
    ink = {}
    if HAS_PIL:
        base = '/tmp/render/' + name.replace('.pdf', '')
        for jpg in sorted(glob.glob(base + '-*.jpg')):
            pageno = int(re.search(r'-(\d+)\.jpg$', jpg).group(1))
            im = Image.open(jpg).convert('L')
            hist = im.histogram()
            total = sum(hist)
            dark = sum(hist[:128])  # pixels darker than mid-gray
            ink[pageno] = dark / total
    low_ink = sorted([p for p, r in ink.items() if r < 0.01])
    print(f"{name}: text_pages={len(pages)} blank_text_pages={blank_text or 'NONE'}",
          f"min_ink={min(ink.values()):.4f}" if ink else "no-raster", f"low_ink_pages={low_ink or 'NONE'}")
    # first-page should be cover (dark bg -> high ink), body pages light bg
    if 1 in ink:
        print(f"   cover_ink_ratio={ink[1]:.3f} (dark cover expected > 0.5)")
