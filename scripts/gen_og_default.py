# -*- coding: utf-8 -*-
"""Chantier 56 — regenerate assets/og-default.png with the Lattice-Dots H mark.

1200x630 Open Graph card: ink ground, large nine-dot mark (the H written in
light — seven bright dots, two faint), wordmark and the post-quantum tagline.
Pure Pillow (no network); DejaVu is used because the site fonts
(Figtree/Plex) are webfonts — the card is a fallback social image, it must
simply be clean and legible.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
INK = (12, 12, 12)          # #0c0c0c
IVORY = (243, 241, 236)     # #f3f1ec
GREY = (150, 148, 143)      # muted ivory

F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
F_MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def lattice_dots_h(d, ox, oy, s):
    """Draw the Lattice-Dots H at center (ox, oy), scaled by s (px per
    viewBox unit). Seven bright dots form the H; the two dots outside the
    letter are faint."""
    bright = IVORY + (255,)
    faint = IVORY + (77,)  # ~.3 alpha
    for gx in (7, 16, 25):
        for gy in (7, 16, 25):
            in_h = gx in (7, 25) or gy == 16
            cx, cy = ox + (gx - 16) * s, oy + (gy - 16) * s
            r = (2.8 if in_h else 1.7) * s
            d.ellipse([cx - r, cy - r, cx + r, cy + r],
                      fill=bright if in_h else faint)

def main():
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img, "RGBA")

    # subtle lattice texture on the right margin (faint dot grid, right third)
    for gx in range(24):
        for gy in range(14):
            x, y = 1004 + gx * 18, 52 + gy * 41
            if x > 1170 or y > 580:
                continue
            r = 1.3
            d.ellipse([x - r, y - r, x + r, y + r], fill=IVORY + (24,))
    # a few brighter dots for rhythm, inside the texture band
    for (x, y) in [(1066, 317), (1130, 195), (1022, 476), (1152, 555)]:
        r = 3
        d.ellipse([x - r, y - r, x + r, y + r], fill=IVORY + (90,))

    # the mark, left side
    lattice_dots_h(d, 210, 315, 9.2)

    # wordmark block
    x = 470
    f1 = font(F_BOLD, 74)
    d.text((x, 218), "HARCH", fill=IVORY, font=f1)
    w1 = d.textlength("HARCH", font=f1)
    d.text((x + w1 + 18, 218), "SECURITY", fill=(120, 117, 112), font=f1)
    # tagline — mono, ivory
    f2 = font(F_MONO_B, 25)
    d.text((x, 322), "POST-QUANTUM CRYPTOGRAPHY,", fill=IVORY, font=f2)
    d.text((x, 358), "ENGINEERED END TO END", fill=IVORY, font=f2)
    # rule + detail line
    f3 = font(F_MONO, 20)
    d.line([(x, 435), (x + 560, 435)], fill=IVORY + (48,), width=2)
    d.text((x, 458), "FIPS 203 · 204 · 205 — NIST IR 8547 — free TLS scan", fill=GREY, font=f3)
    d.text((x, 492), "harchsecurity.tech", fill=IVORY + (200,), font=f3)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "site", "src", "harch", "assets", "og-default.png")
    out = os.path.normpath(out)
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()

