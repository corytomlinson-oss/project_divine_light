"""The launcher icon: a holy greatsword, point down, through a burst of divine
light, on the title screen's violet night sky. Drawn on a 48px grid and
scaled up with nearest-neighbour, so it stays pixel art at any size.

Writes into <out_dir>:
  icon.png            192x192, the full icon (project icon, Android's legacy icon)
  icon_bg_432.png     Android adaptive icon background (sky only)
  icon_fg_432.png     Android adaptive icon foreground (light + sword, kept inside
                      the safe zone: Android crops adaptive icons to a circle or
                      squircle of about the middle two thirds)

Usage: python build_icon.py <out_dir> [preview.png]
"""
import math
import os
import random
import sys

from PIL import Image

N = 48
SKY = [(8, 4, 18), (16, 8, 34), (28, 14, 56), (44, 22, 84), (66, 34, 118)]
GOLD = [(146, 100, 40), (206, 160, 64), (244, 212, 116), (255, 244, 190), (255, 255, 255)]
BLADE = [(104, 126, 176), (156, 178, 214), (226, 238, 255), (255, 255, 255)]
INK = (22, 18, 36)
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def dither(ramp, v, x, y):
    f = max(0.0, min(1.0, v)) * (len(ramp) - 1)
    i = int(f)
    if i < len(ramp) - 1 and f - i > (BAYER[y % 4][x % 4] + 0.5) / 16.0:
        i += 1
    return ramp[i]


def sky(n=N):
    im = Image.new('RGBA', (n, n))
    rng = random.Random(4)
    c = n / 2.0
    for y in range(n):
        for x in range(n):
            d = math.hypot(x + 0.5 - c, y + 0.5 - c) / c
            im.putpixel((x, y), dither(SKY, 0.95 - d * 0.75 + y / n * 0.15, x, y) + (255,))
    for _ in range(n // 3):
        x, y = rng.randrange(n), rng.randrange(n)
        if math.hypot(x - c, y - c) > n * 0.3:
            im.putpixel((x, y), (200, 190, 240, 255) if rng.random() < 0.6 else (255, 236, 160, 255))
    return im


def emblem(n=N, scale=1.0):
    """The light and the sword, centred, on transparency."""
    im = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    c = n / 2.0
    cy = c - 3 * scale  # the light sits a little above centre, at the crossguard
    px = {}
    # rays: eight long, eight short, each a thin wedge
    for k in range(16):
        a = k * math.pi / 8 + math.pi / 16
        ln = (19 if k % 2 == 0 else 13) * scale
        for t in range(int(ln * 4)):
            r = t / 4.0
            w = 1.6 * scale * (1 - r / ln) + 0.3
            for s in (-w, 0, w):
                x = c + math.cos(a) * r - math.sin(a) * s * 0.5
                y = cy + math.sin(a) * r + math.cos(a) * s * 0.5
                px[(int(x), int(y))] = 1 if r > ln * 0.55 else 2
    # the burst itself
    for y in range(n):
        for x in range(n):
            d = math.hypot(x + 0.5 - c, y + 0.5 - cy)
            if d < 8.5 * scale:
                px[(x, y)] = 2 if d > 6.5 * scale else (3 if d > 4 * scale else 4)
    for (x, y), lvl in px.items():
        if 0 <= x < n and 0 <= y < n:
            im.putpixel((x, y), GOLD[lvl] + (255,))
    # the sword, point down
    def rect(x0, y0, x1, y1, col):
        for yy in range(int(y0), int(y1) + 1):
            for xx in range(int(x0), int(x1) + 1):
                if 0 <= xx < n and 0 <= yy < n:
                    im.putpixel((xx, yy), col + (255,))
    s = scale
    mx = int(c) - 1
    tip = int(cy + 20 * s)
    # outline first, then fill
    rect(mx - 2, cy - 2 * s, mx + 3, tip - 3, INK)                 # blade
    for i in range(3):
        rect(mx - 1 + i, tip - 3 + i, mx + 2 - i, tip - 3 + i, INK)
    rect(mx - 1, cy - 2 * s + 1, mx, tip - 4, BLADE[2])
    rect(mx + 1, cy - 2 * s + 1, mx + 2, tip - 4, BLADE[1])
    rect(mx, cy - 2 * s + 1, mx, tip - 5, BLADE[3])                 # the edge's glint
    rect(mx, tip - 3, mx + 1, tip - 2, BLADE[1])
    rect(mx - 8 * s, cy - 4 * s, mx + 9 * s, cy - 1 * s, INK)      # crossguard
    rect(mx - 7 * s, cy - 3 * s, mx + 8 * s, cy - 2 * s, GOLD[1])
    rect(mx - 7 * s, cy - 3 * s, mx + 8 * s, cy - 3 * s, GOLD[2])
    rect(mx - 2, cy - 13 * s, mx + 3, cy - 4 * s, INK)             # grip
    rect(mx - 1, cy - 12 * s, mx + 2, cy - 5 * s, GOLD[0])
    for g in range(int(cy - 11 * s), int(cy - 5 * s), 2):
        rect(mx - 1, g, mx + 2, g, GOLD[1])
    rect(mx - 3, cy - 17 * s, mx + 4, cy - 13 * s, INK)            # pommel
    rect(mx - 2, cy - 16 * s, mx + 3, cy - 14 * s, GOLD[2])
    rect(mx - 1, cy - 16 * s, mx, cy - 16 * s, GOLD[4])
    return im


def up(im, size):
    return im.resize((size, size), Image.NEAREST)


def build(out, preview=None):
    os.makedirs(out, exist_ok=True)
    full = sky()
    full.alpha_composite(emblem())
    up(full, 192).save(os.path.join(out, 'icon.png'))
    # adaptive: 48 grid -> 432 (9x). The emblem shrinks to fit the safe zone.
    up(sky(), 432).save(os.path.join(out, 'icon_bg_432.png'))
    fg = Image.new('RGBA', (N, N), (0, 0, 0, 0))
    small = emblem().resize((32, 32), Image.NEAREST)
    fg.alpha_composite(small, (8, 8))
    up(fg, 432).save(os.path.join(out, 'icon_fg_432.png'))
    if preview:
        # the icon as a launcher shows it: square, circle, small
        pv = Image.new('RGBA', (192 * 3 + 64 * 1 + 40, 192 + 20), (40, 40, 48, 255))
        pv.alpha_composite(up(full, 192), (10, 10))
        adaptive = up(sky(), 432)
        adaptive.alpha_composite(up(fg, 432))
        circ = adaptive.crop((72, 72, 360, 360)).resize((192, 192), Image.NEAREST)
        mask = Image.new('L', (192, 192), 0)
        for y in range(192):
            for x in range(192):
                if (x - 95.5) ** 2 + (y - 95.5) ** 2 <= 96 ** 2:
                    mask.putpixel((x, y), 255)
        pv.paste(circ, (212, 10), mask)
        pv.alpha_composite(up(full, 192).resize((64, 64), Image.LANCZOS), (414, 74))
        pv.save(preview)


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
