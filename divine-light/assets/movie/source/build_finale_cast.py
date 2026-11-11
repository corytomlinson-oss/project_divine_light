"""Vorath's Void Form and Frank's true form for the ending movie, painted like
the heroes (hires.py).

  vorath_hd.png: seven 160x160 frames, facing right (he is built facing left
      and mirrored, so his light comes from the heroes' side):
      loom_a, loom_b, charge, unleash, stagger, cracked, shatter
  frank_hd.png: five 160x128 frames, facing left, hovering over y=116:
      descend, spread, ward, strain, bless

Usage: python build_finale_cast.py <out_dir> [preview_dir]
"""
import math
import os
import random
import sys

from PIL import ImageOps

from hires import Canvas, add, capsule, ellipse, line, poly, vec, sheet
from build_party_hd import GOLD, SKIN, arm_points, flame, mul, orb

# ---------------------------------------------------------------- Vorath

VOID = [(12, 6, 24), (24, 12, 44), (40, 22, 70), (64, 38, 104), (98, 66, 150)]
PALE = [(120, 104, 150), (170, 156, 200), (222, 214, 240)]
EYE = (255, 90, 200)
VIOLET = (150, 60, 230)
LILAC = (230, 170, 255)

VORATH_FRAMES = ['loom_a', 'loom_b', 'charge', 'unleash', 'stagger', 'cracked', 'shatter']
VORATH = {
    'loom_a':  dict(lean=0, far=(55, 95), near=(-55, -95)),
    'loom_b':  dict(lean=0, bob=2, far=(60, 104), near=(-60, -104)),
    'charge':  dict(lean=-4, far=(140, 172), near=(-140, -172), eyes='wide'),
    'unleash': dict(lean=14, dx=-4, far=(86, 92), near=(68, 98), eyes='wide'),
    'stagger': dict(lean=-18, dx=8, far=(120, 60), near=(-100, -150), eyes='wide', halo='broken', cracks=1),
    'cracked': dict(lean=-22, dx=10, far=(130, 80), near=(-110, -160), eyes='wide', halo='broken', cracks=2),
    'shatter': dict(lean=-26, dx=12, far=(150, 120), near=(-125, -170), eyes='out', halo='broken', cracks=3),
}


def vorath_arm(c, sh, arm):
    el, hand = arm_points(sh, arm, 22, 22)
    c.fill(capsule(sh, el, 6.0, 5.0), VOID)
    c.fill(capsule(el, hand, 5.0, 7.5), VOID)
    cuff = vec(arm[1] + 90, 1)
    c.paint(line(add(hand, mul(cuff, 7)), add(hand, mul(cuff, -7))), VIOLET)
    palm = add(hand, vec(arm[1], 4))
    c.fill(ellipse(palm, 4.4, 4.4), PALE)
    for k in (-28, 0, 28):
        c.fill(capsule(palm, add(palm, vec(arm[1] + k, 12)), 2.0, 0.6), PALE, sep=False)
    return palm


def draw_vorath(name):
    p = VORATH[name]
    c = Canvas(160, 160)
    rng = random.Random(11)
    cx, bob, lean = 84 + p.get('dx', 0), p.get('bob', 0), p['lean']
    waist = (cx, 100 - bob)
    sh = add(waist, vec(180 - lean, 40))
    chest = add(waist, vec(180 - lean, 24))
    hx, hy = head = add(waist, vec(180 - lean * 1.2, 57))
    # the halo: a gold ring and its rays, broken once he's hurt
    broken = p.get('halo') == 'broken'
    hc = (hx + (9 if broken else 3), hy - (5 if broken else 2))
    ring = ellipse(hc, 25, 25) - ellipse(hc, 22, 22)
    if broken:
        ring = {q for q in ring if int(math.degrees(math.atan2(q[1] - hc[1], q[0] - hc[0])) % 360 / 24) % 3 != 1}
    c.fill(ring, GOLD)
    for a in (150, 165, 180, 195, 210):
        if not broken or a != 180:
            c.fill(capsule(add(hc, vec(a, 24)), add(hc, vec(a, 31)), 1.6, 0.6), GOLD)
    far_palm = vorath_arm(c, add(sh, (-12, 3)), p['far'])
    # the robe: a starfield falling to a torn hem, void burning off it
    hw, hem_y = 36, 150 - bob
    teeth = [(cx + hw - i * hw / 4.5, hem_y + (7 if i % 2 else -2)) for i in range(10)]
    robe = poly([add(waist, (-15, 0)), add(waist, (15, 0)), (cx + hw, hem_y - 8)] + teeth + [(cx - hw, hem_y - 8)])
    c.fill(robe, VOID)
    for i in range(9):
        at = (cx - hw + 4 + i * 8, hem_y - 3 + (i % 3))
        flame(c, at, (i % 3 - 1) * 14, 5 + (i * 5 + bob * 3) % 4, VIOLET, LILAC)
    for (x, y) in sorted(robe):
        if rng.random() < 0.02:
            c.paint({(x, y)}, (255, 255, 255) if rng.random() < 0.5 else (170, 150, 230))
    for k in (-9, 9):
        c.paint({q for q in line(add(waist, (k, 2)), (cx + k * 2.6, hem_y - 6)) if q in robe}, VOID[0])
    c.fill(capsule(waist, sh, 16.5, 20.0), VOID)
    body = capsule(waist, sh, 16.5, 20.0)
    for (x, y) in sorted(body):
        if rng.random() < 0.02:
            c.paint({(x, y)}, (255, 255, 255) if rng.random() < 0.5 else (170, 150, 230))
    c.paint({q for q in line(add(waist, (0, 4)), sh) if q in body}, VIOLET)
    for k in (-1, 1):
        flame(c, add(sh, (k * 22, -2)), 180 + k * 16, 11 + bob, VIOLET, LILAC)
    mantle = ellipse(add(sh, (0, 3)), 27, 9, -lean)
    c.fill(mantle, VOID, flat=3)
    c.paint({q for q in mantle if (q[0], q[1] + 1) not in mantle}, VIOLET)
    # the rift in his chest
    c.fill(ellipse(chest, 6.5, 9.5, -lean), [VIOLET], sep=False)
    c.fill(ellipse(chest, 4.5, 7.5, -lean), [(4, 0, 10)], sep=False)
    # hood, the dark inside it, the eyes
    c.fill(poly([(hx + 6, hy - 11), (hx + 20, hy - 2), (hx + 8, hy + 9)]), VOID)
    c.fill(ellipse(head, 13, 14), VOID, sep=False)
    c.fill(ellipse((hx - 3, hy + 2), 8.5, 9.5), [(6, 2, 12)], sep=False)
    eyes = p.get('eyes', 'normal')
    if eyes != 'out':
        s = 4 if eyes == 'wide' else 3
        for ex in (hx - 10, hx - 3):
            c.glow({(round(ex) + i, round(hy) + j) for i in range(4) for j in range(s - 1)}, lambda x, y: EYE + (255,))
            c.glow({(round(ex), round(hy))}, lambda x, y: (255, 255, 255, 255))
    near_palm = vorath_arm(c, add(sh, (11, 3)), p['near'])
    for palm in (far_palm, near_palm):
        flame(c, palm, 180, 7, VIOLET, LILAC)
    # the light breaking him open
    lvl = p.get('cracks', 0)
    if lvl:
        for a in range(0, 360, 40):
            at, ang = chest, a + rng.uniform(-12, 12)
            for _ in range(lvl * 4 + 1):
                nxt = add(at, vec(ang + rng.uniform(-38, 38), rng.uniform(4, 7)))
                seg = line(at, nxt)
                c.glow({(x + i, y + j) for (x, y) in seg for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))
                        if (x + i, y + j) in c.px}, lambda x, y: (255, 226, 130, 255))
                c.glow(seg, lambda x, y: (255, 255, 255, 255))
                at = nxt
        orb(c, chest, 4 + lvl * 4, [(1.0, (255, 200, 90)), (0.72, (255, 240, 180)), (0.45, (255, 255, 255))])
    return ImageOps.mirror(c.image())


# ---------------------------------------------------------------- Frank

WHITE = [(120, 128, 170), (176, 182, 214), (226, 230, 244), (255, 255, 255)]
SASH = [(24, 70, 40), (40, 110, 60), (80, 160, 90)]
BAND = [(120, 16, 26), (196, 30, 44)]
BEARD = [(150, 150, 170), (206, 208, 224), (246, 248, 255)]
FEATHER = [(140, 150, 200), (196, 206, 236), (240, 244, 255), (255, 255, 255)]
SUN = (255, 236, 160)

FRANK_FRAMES = ['descend', 'spread', 'ward', 'strain', 'bless']
# wings: (centre angle, spread, length) for the near and the far wing
FRANK = {
    'descend': dict(air=14, lean=4, arm=(20, 60), far=(30, 70), wing_n=(-120, 80, 48), wing_f=(150, 50, 40), robe=-6),
    'spread':  dict(air=10, lean=-6, arm=(-70, -100), far=(80, 110), wing_n=(-115, 120, 60), wing_f=(125, 90, 54), robe=-2, rays=True),
    'ward':    dict(air=6, lean=14, arm=(85, 90), far=(95, 88), wing_n=(-100, 70, 56), wing_f=(172, 50, 46), robe=-22, ward=True),
    'strain':  dict(air=4, lean=-4, arm=(80, 100), far=(92, 96), wing_n=(-80, 60, 54), wing_f=(-150, 50, 46), robe=-34, ward=True, shed=True),
    'bless':   dict(air=10, lean=0, arm=(170, 182), far=(60, 100), wing_n=(-115, 110, 60), wing_f=(128, 84, 54), robe=-4, star=True),
}


def wing(c, root, centre, spread, length, dim=False):
    ramp = FEATHER[:3] if dim else FEATHER
    n = 11
    for i in range(n):  # long feathers, the lowest first so the top ones overlap
        a = centre + spread / 2.0 - spread * i / (n - 1) if centre < 0 else centre - spread / 2.0 + spread * i / (n - 1)
        ln = length * (0.62 + 0.38 * math.sin(math.pi * (i + 1.5) / (n + 1)))
        tip = add(root, vec(a, ln))
        c.fill(capsule(root, tip, 6.0, 2.6), ramp)
        c.glow(ellipse(tip, 1.6, 1.6), lambda x, y: SUN + (255,))
    for i in range(5):  # the short ones over their roots
        a = centre + spread * (i - 2) / 6.0
        c.fill(capsule(root, add(root, vec(a, length * 0.45)), 6.5, 3.4), ramp, flat=len(ramp) - 1 - (i % 2))


def frank_sleeve(c, sh, arm):
    el, hand = arm_points(sh, arm, 9, 9)
    c.fill(capsule(sh, el, 3.4, 3.6), WHITE)
    c.fill(capsule(el, hand, 3.6, 5.4), WHITE)
    cuff = vec(arm[1] + 90, 1)
    c.paint(line(add(hand, mul(cuff, 5)), add(hand, mul(cuff, -5))), GOLD[3])
    tip = add(hand, vec(arm[1], 3))
    c.fill(ellipse(tip, 2.4, 2.4), SKIN)
    return tip


def draw_frank(name):
    p = FRANK[name]
    c = Canvas(160, 128)
    lean = p['lean']
    hip = (90, 116 - p['air'] - 27)
    chest, sh = add(hip, vec(180 - lean, 13)), add(hip, vec(180 - lean, 18))
    hx, hy = head = add(hip, vec(180 - lean * 0.7, 28))
    if p.get('rays'):
        for a in range(0, 360, 20):
            c.glow(line(add(chest, vec(a, 30)), add(chest, vec(a, 58 if a % 40 else 70))),
                   lambda x, y: SUN + (255,) if (x + y) % 2 else None)
    wing(c, add(sh, (2, 1)), *p['wing_f'], dim=True)
    frank_sleeve(c, add(sh, (-1, 1)), p['far'])
    # the robe, white to a gold hem
    hem = add(hip, vec(p['robe'], 27))
    robe = poly([add(hip, (-6, -2)), add(hip, (6, -2)), add(hem, (10, -9)), add(hem, (13, 0)),
                 add(hem, (4, -2)), add(hem, (-4, 2)), add(hem, (-13, -1)), add(hem, (-9, -10))])
    c.fill(robe, WHITE)
    c.paint({q for q in robe if (q[0], q[1] + 1) not in robe}, GOLD[3])
    for k in (-4, 5):
        c.paint({q for q in line(add(hip, (k, 2)), add(hem, (k * 2, -4))) if q in robe}, WHITE[0])
    c.fill(capsule(add(hip, (0, -1)), chest, 6.0, 6.8), WHITE)
    c.fill(capsule(add(hip, (-6, -1)), add(hip, (6, -1)), 1.8), BAND)                   # his hat's red band, kept
    c.fill(capsule(add(chest, (-6, -3)), add(hip, (5, -4)), 1.9), SASH, sep=False)      # and the green of his coat
    c.fill(ellipse(add(sh, (1, 1)), 7.6, 4.6, -lean), WHITE, flat=3)
    wing(c, add(sh, (5, 1)), *p['wing_n'])
    # head: the same old face and beard, a ring of small suns over it
    halo = ellipse((hx + 2, hy - 1), 11, 11) - ellipse((hx + 2, hy - 1), 9.4, 9.4)
    c.fill(halo, GOLD, flat=4)
    c.fill(ellipse((hx + 1.5, hy - 1), 6.0, 6.2), BEARD)                                # white hair
    c.fill(ellipse((hx - 1, hy), 4.6, 5.0), SKIN, sep=False)
    c.fill(poly([(hx - 6, hy + 1), (hx + 2, hy + 1), (hx + 1, hy + 9), (hx - 4, hy + 14), (hx - 7, hy + 8)]), BEARD, sep=False)
    c.paint({(round(hx - 4), round(hy - 1)), (round(hx - 3), round(hy - 1))}, (150, 236, 255))
    c.paint({(x, round(hy - 5)) for x in range(round(hx - 4), round(hx + 6))}, GOLD[3])
    for i in range(7):
        s = add((hx + 2, hy - 2), vec(120 + i * 20, 16))
        c.glow({(round(s[0]), round(s[1])), (round(s[0]) + 1, round(s[1])), (round(s[0]), round(s[1]) + 1),
                (round(s[0]) - 1, round(s[1])), (round(s[0]), round(s[1]) - 1)}, lambda x, y: SUN + (255,))
    hand = frank_sleeve(c, add(sh, (1, 0)), p['arm'])
    if p.get('ward'):  # the wall of light he holds the Unraveling behind
        at = add(hand, (-8, 0))
        wall = (ellipse(add(at, (26, 0)), 34, 44) - ellipse(add(at, (29, 0)), 34, 44))
        c.glow({q for q in wall if q[0] < at[0] + 6}, lambda x, y: (255, 255, 255, 255) if (x + y) % 3 else SUN + (255,))
    if p.get('shed'):
        rng = random.Random(5)
        for _ in range(12):
            f = (round(hip[0] + 14 + rng.random() * 50), round(hip[1] - 30 + rng.random() * 50))
            c.glow({f, (f[0] + 1, f[1]), (f[0] + 2, f[1] - 1)}, lambda x, y: (240, 244, 255, 255))
    if p.get('star'):
        orb(c, add(hand, (0, -8)), 9, [(1.0, (255, 200, 90)), (0.72, SUN), (0.42, (255, 255, 255))])
        for a in range(0, 360, 45):
            c.glow(line(add(hand, (0, -8)), add(add(hand, (0, -8)), vec(a, 18 if a % 90 == 0 else 12))), lambda x, y: (255, 255, 255, 255))
    return c.image()


if __name__ == '__main__':
    out = sys.argv[1]
    pv = sys.argv[2] if len(sys.argv) > 2 else None
    sheet([draw_vorath(n) for n in VORATH_FRAMES], os.path.join(out, 'vorath_hd.png'),
          os.path.join(pv, 'hd_vorath_v1.png') if pv else None, cols=4, scale=3)
    sheet([draw_frank(n) for n in FRANK_FRAMES], os.path.join(out, 'frank_hd.png'),
          os.path.join(pv, 'hd_frank_v1.png') if pv else None, cols=3, scale=4)
