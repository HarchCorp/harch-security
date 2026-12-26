#!/usr/bin/env python3
"""Split tall section shots into ~850px bands for detail-preserving VLM inspection."""
import sys, os, glob
from PIL import Image

def bands(src, max_h=850, min_last=280):
    im = Image.open(src)
    w, h = im.size
    if h <= 1400:
        return []
    out = []
    y = 0; n = 0
    while y < h:
        bh = min(max_h, h - y)
        if h - (y + bh) < min_last:  # merge tiny remainder
            bh = h - y
        crop = im.crop((0, y, w, y + bh))
        dst = src.replace('.png', f'.band{n:02d}.png')
        crop.save(dst)
        out.append(dst)
        y += bh; n += 1
    return out

if __name__ == '__main__':
    made = []
    for src in sys.argv[1:]:
        made += bands(src)
    for m in made: print(m)
