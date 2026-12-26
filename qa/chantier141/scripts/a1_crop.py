#!/usr/bin/env python3
"""a1_crop.py — crop a region of a screenshot for closer VLM inspection.
Usage: a1_crop.py <img> <x> <y> <w> <h> <out>
"""
import sys
from PIL import Image

img, x, y, w, h, out = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
im = Image.open(img)
# clamp
x = max(0, min(x, im.width)); y = max(0, min(y, im.height))
w = min(w, im.width - x); h = min(h, im.height - y)
im.crop((x, y, x + w, y + h)).save(out)
print(f"cropped {img} ({x},{y},{w},{h}) -> {out}")
