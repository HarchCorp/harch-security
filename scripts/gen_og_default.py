# -*- coding: utf-8 -*-
"""Chantier 55 — regenerate assets/og-default.png with the Lattice-H mark.

1200x630 Open Graph card: ink ground, large Lattice-H mark, wordmark and the
post-quantum tagline. Pure Pillow (no network); DejaVu is used because the
site fonts (Figtree/Plex) are webfonts — the card is a fallback social image,
it must simply be clean and legible.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
INK = (12, 12, 12)          # #0c0c0c
IVORY = (243, 241, 236)     # #f3f1ec
ACID = (252, 255, 85)       # #fcff55
GREY = (150, 148, 143)      # muted ivory

F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
F_MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def lattice_h(d, ox, oy, s, dot_alpha=90, stroke_w=None):
    """Draw the Lattice-H at origin (ox, oy) scaled by s (s = unit in px,
    viewBox unit). ox, oy = center of the mark."""
    stroke_w = stroke_w or int(2.7 * s)
    ivory_a = IVORY + (255,)
    dot_a = IVORY + (dot_alpha,)
    # lattice dots (8 around the center)
    for gx in (7, 16, 25):
        for gy in (7, 16, 25):
            if gx == 16 and gy == 16:
                continue
            cx, cy = ox + (gx - 16) * s, oy + (gy - 16) * s
            r = 0.95 * s
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=dot_a)
    # H strokes
    lw = stroke_w
    def line(x1, y1, x2, y2):
        d.line([ox + (x1 - 16) * s, oy + (y1 - 16) * s,
               ox + (x2 - 16) * s, oy + (y2 - 16) * s],
              fill=ivory_a, width=lw)
    # round caps: PIL has no round line caps — emulate with end discs
    def cap(x, y):
        r = lw / 2 - 0.5
        cx, cy = ox + (x - 16) * s, oy + (y - 16) * s
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ivory_a)
    line(7, 7, 7, 25); cap(7, 7); cap(7, 25)
    line(25, 7, 25, 25); cap(25, 7); cap(25, 25)
    line(7, 16, 25, 16); cap(7, 16); cap(25, 16)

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
    # a few accent dots for rhythm, inside the texture band
    for (x, y) in [(1066, 317), (1130, 195), (1022, 476), (1152, 555)]:
        r = 3
        d.ellipse([x - r, y - r, x + r, y + r], fill=ACID + (70,))

    # the mark, left side
    s = 9.2
    ox, oy = 210, 315
    lattice_h(d, ox, oy, s, dot_alpha=90)
    # accent node (diamond), drawn after strokes
    ns = 3.6 * s  # full size like the SVG rect
    half = ns / 2 * 1.414  # rotated square half-diagonal
    d.polygon([(ox, oy - half), (ox + half, oy), (ox, oy + half), (ox - half, oy)], fill=ACID)

    # wordmark block
    x = 470
    f1 = font(F_BOLD, 74)
    d.text((x, 218), "HARCH", fill=IVORY, font=f1)
    w1 = d.textlength("HARCH", font=f1)
    d.text((x + w1 + 18, 218), "SECURITY", fill=(120, 117, 112), font=f1)
    # tagline — mono, acid
    f2 = font(F_MONO_B, 25)
    d.text((x, 322), "POST-QUANTUM CRYPTOGRAPHY,", fill=ACID, font=f2)
    d.text((x, 358), "ENGINEERED END TO END", fill=ACID, font=f2)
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
