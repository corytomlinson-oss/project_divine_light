"""Vorath's chamber for the ending movie: 320x180, the void turning behind
where he stands (left), a cracked floor running to the horizon at y=128.
Tones are dithered along one violet ramp, like a 16-bit backdrop.

Usage: python build_chamber.py <out.png> [preview.png]
"""
import math
import random
import sys

from PIL import Image, ImageDraw

W, H, HORIZON = 320, 180, 128
EYE = (96, 62)  # the vortex's centre
RAMP = [(8, 4, 18), (16, 8, 34), (28, 14, 56), (44, 22, 84), (66, 34, 118),
        (96, 52, 156), (140, 84, 200), (196, 140, 236), (240, 210, 255)]
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def tone(v, x, y):
    f = max(0.0, min(1.0, v)) * (len(RAMP) - 1)
    i = int(f)
    if i < len(RAMP) - 1 and f - i > (BAYER[y % 4][x % 4] + 0.5) / 16.0:
        i += 1
    return RAMP[i]


def build():
    rng = random.Random(28)
    im = Image.new('RGB', (W, H))
    for y in range(H):
        for x in range(W):
            dx, dy = x - EYE[0], (y - EYE[1]) * 1.25
            d = math.hypot(dx, dy)
            if y < HORIZON:
                swirl = 0.5 + 0.5 * math.sin(3 * math.atan2(dy, dx) + d * 0.09)
                v = 0.08 + 0.2 * y / HORIZON + math.exp(-d / 38.0) * (0.5 + 0.4 * swirl)
                v += 0.1 * swirl * math.exp(-d / 110.0) + 0.2 * math.exp(-(HORIZON - y) / 22.0)
                if d < 9:
                    v = 1.0
            else:
                depth = y - HORIZON
                v = 0.1 + 0.3 * math.exp(-depth / 12.0) * math.exp(-abs(x - EYE[0]) / 110.0)
                slope = (x - EYE[0]) / float(y - 120) * 1.4
                if depth in (2, 5, 9, 14, 21, 30, 41) or abs(slope - round(slope)) < 0.7 / (y - 120):
                    v -= 0.09
                v -= 0.05 * max(0, depth - 36) / 16.0
            im.putpixel((x, y), tone(v, x, y))
    dr = ImageDraw.Draw(im)
    for _ in range(70):  # stars, away from the glow
        x, y = rng.randrange(W), rng.randrange(HORIZON - 30)
        if math.hypot(x - EYE[0], y - EYE[1]) > 70:
            im.putpixel((x, y), RAMP[8] if rng.random() < 0.4 else RAMP[6])
    for x, top, w in ((4, 74, 16), (182, 88, 12), (214, 60, 18), (258, 82, 14), (296, 52, 20)):  # broken pillars
        lit = 0 if x < EYE[0] else 1
        dr.rectangle([x, top, x + w, HORIZON], fill=RAMP[2])
        dr.rectangle([x + (w - 2 if not lit else 0), top, x + (w if not lit else 2), HORIZON], fill=RAMP[5])
        for bx in range(x, x + w + 1, 3):
            dr.line([bx, top - rng.randrange(7), bx + 2, top], fill=RAMP[2], width=3)
        for by in range(top + 9, HORIZON, 13):
            dr.line([x, by, x + w, by], fill=RAMP[1])
        dr.rectangle([x - 2, HORIZON - 4, x + w + 2, HORIZON], fill=RAMP[1])
    for _ in range(9):  # stone torn loose and hanging in the air
        x, y, s = rng.randrange(20, 310), rng.randrange(14, 104), rng.randrange(3, 9)
        if math.hypot(x - EYE[0], y - EYE[1]) < 30:
            continue
        pts = [(x - s, y), (x - s // 2, y - s // 2), (x + s, y - s // 3), (x + s // 2, y + s), (x - s // 3, y + s // 2)]
        dr.polygon(pts, fill=RAMP[1])
        dr.line([pts[1], pts[2]], fill=RAMP[5])
    for _ in range(6):  # veins of the Unraveling in the floor
        x, y = rng.randrange(10, 310), rng.randrange(HORIZON + 6, H - 4)
        for _ in range(rng.randrange(8, 20)):
            nx, ny = x + rng.randrange(-6, 7), y + rng.randrange(-2, 3)
            if HORIZON + 3 < ny < H:
                dr.line([x, y, nx, ny], fill=(150, 60, 230))
                im.putpixel((max(0, min(W - 1, nx)), ny), (230, 170, 255))
            x, y = nx, ny
    return im


if __name__ == '__main__':
    im = build()
    im.save(sys.argv[1])
    if len(sys.argv) > 2:
        im.resize((W * 3, H * 3), Image.NEAREST).save(sys.argv[2])
