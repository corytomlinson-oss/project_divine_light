"""Ryn, Lyra and Silas for the ending movie, in their Act III forms at 16-bit
size (the Storm Dragon, the Cosmic Conduit, Death's Hand). Same frames as
Vael's sheet (build_vael_hd.py): 128x112, one row of eight, feet on y=100,
facing left.

  ryn:   ready, dash, jab, cross, kick, upper, palm, hold
  lyra:  ready, glide, raise, thrust, channel, unleash, hold, brace
  silas: ready, dash, leap, slash_a, slash_b, plunge, impact, hold

Usage: python build_party_hd.py <out_dir> [preview_dir]
"""
import os
import random
import sys

from hires import Canvas, add, capsule, ellipse, line, poly, smear, vec, sheet

W, H = 128, 112
GROUND = 100
THIGH, SHIN = 12, 12

SKIN = [(128, 78, 62), (172, 112, 84), (226, 168, 128), (246, 204, 170)]
GOLD = [(98, 62, 30), (146, 100, 40), (206, 160, 64), (244, 212, 116), (255, 248, 204)]


def mul(v, k):
    return (v[0] * k, v[1] * k)


def leg_points(hip, leg):
    knee = add(hip, vec(leg[0], THIGH))
    return knee, add(knee, vec(leg[0] - leg[1], SHIN))


def skeleton(p, legs=True):
    """hip, chest, shoulder and head points for a pose."""
    if legs:
        drop = max(leg_points((0, 0), p['leg_n'])[1][1], leg_points((0, 0), p['leg_f'])[1][1]) + 2.6
    else:
        drop = 25
    hip = (p['x'], GROUND - drop - p.get('air', 0))
    lean = p['lean']
    return hip, add(hip, vec(180 - lean, 13)), add(hip, vec(180 - lean, 17)), add(hip, vec(180 - lean * 0.7, 27))


def arm_points(sh, arm, upper=9, fore=9):
    el = add(sh, vec(arm[0], upper))
    return el, add(el, vec(arm[1], fore))


def ribbon(root, ang, length, w0, w1, bend=14):
    """A band trailing from root: hair, a scarf, a sash tail."""
    mid = add(root, vec(ang, length / 2.0))
    tip = add(mid, vec(ang + bend, length / 2.0))
    a, b = vec(ang + 90, 1), vec(ang + bend + 90, 1)
    wm = (w0 + w1) / 2.0
    return poly([add(root, mul(a, w0)), add(mid, mul(a, wm)), add(tip, mul(b, w1)),
                 add(tip, mul(b, -w1)), add(mid, mul(a, -wm)), add(root, mul(a, -w0))])


def cloak(c, sh, hip, ang, length, ramp, spread=11):
    tip = add(sh, vec(ang, length))
    side = vec(ang - 90, 1)
    hem = [add(tip, mul(side, k)) for k in (spread, spread * 0.55, 1, -spread * 0.5, -spread)]
    hem = [add(h, vec(ang, 4 if i % 2 else -3)) for i, h in enumerate(hem)]
    belly = add(add(sh, vec(ang, length / 2.0)), mul(side, spread))
    c.fill(poly([add(sh, (1, -4)), belly] + hem + [add(hip, (3, 0))]), ramp)
    for k in (spread * 0.55, -spread * 0.3):
        fold = line(add(sh, (3, 2)), add(add(tip, mul(side, k)), vec(ang, -4)))
        c.paint({q for q in fold if q in c.px}, ramp[0])


def flame(c, at, ang, size, outer=(255, 140, 40), inner=(255, 224, 120)):
    """A lick of ki (free light) rising from `at` toward `ang`."""
    c.glow(capsule(at, add(at, vec(ang, size)), size * 0.5, 0.6), lambda x, y: outer + (255,))
    c.glow(capsule(at, add(at, vec(ang, size * 0.55)), size * 0.3, 0.4), lambda x, y: inner + (255,))


def orb(c, at, r, rings):
    """Concentric light, outside in: [(radius factor, rgb)]."""
    for k, rgb in rings:
        c.glow(ellipse(at, r * k, r * k), lambda x, y, rgb=rgb: rgb + (255,))


# ---------------------------------------------------------------- Ryn

RED = [(92, 16, 20), (140, 26, 24), (214, 52, 40), (244, 108, 84)]
DARK = [(22, 16, 22), (34, 26, 32), (52, 40, 48), (78, 62, 70)]
HAIR = [(20, 14, 18), (40, 30, 34), (70, 52, 50)]
BAND = (255, 214, 90)

RYN_FRAMES = ['ready', 'dash', 'jab', 'cross', 'kick', 'upper', 'palm', 'hold']
RYN = {
    'ready': dict(x=72, lean=10, arm=(40, 125), far=(25, 105), leg_n=(22, 20), leg_f=(-22, 14), tails=-20),
    'dash':  dict(x=70, lean=34, arm=(-40, 30), far=(60, 110), leg_n=(64, 76), leg_f=(-48, 12), tails=-80),
    'jab':   dict(x=68, lean=22, arm=(88, 90), far=(-20, 60), leg_n=(40, 36), leg_f=(-44, 8), tails=-70, streak='n'),
    'cross': dict(x=66, lean=28, arm=(-30, 70), far=(86, 88), leg_n=(48, 44), leg_f=(-46, 6), tails=-75, streak='f'),
    'kick':  dict(x=70, air=14, lean=-24, arm=(-30, 40), far=(30, 90), leg_n=(96, 0), leg_f=(20, 100), tails=-60, streak='k'),
    'upper': dict(x=68, air=10, lean=-6, arm=(150, 176), far=(0, 70), leg_n=(30, 50), leg_f=(-20, 30), tails=-10, smear=(62, 168)),
    'palm':  dict(x=70, lean=30, arm=(82, 92), far=(96, 86), leg_n=(56, 60), leg_f=(-52, 6), tails=-85, blast=13),
    'hold':  dict(x=70, lean=26, arm=(78, 90), far=(92, 86), leg_n=(54, 58), leg_f=(-50, 6), tails=-50, blast=6),
}


def ryn_leg(c, hip, leg, lit):
    knee, ankle = leg_points(hip, leg)
    c.fill(capsule(hip, knee, 4.8, 4.2), DARK)
    c.fill(capsule(knee, ankle, 4.2, 3.0), DARK)
    c.fill(capsule(add(knee, mul(vec(leg[0] - leg[1], 1), 5)), ankle, 3.2, 2.8), GOLD)  # greave
    toe = add(ankle, vec(leg[0] - leg[1] + 80, 5))
    if lit:
        flame(c, ankle, leg[0] - leg[1] + 200, 7)
    c.fill(capsule(ankle, toe, 2.5, 1.9), GOLD)
    return toe


def ryn_arm(c, sh, arm, p, key):
    el, hand = arm_points(sh, arm)
    back = arm[1] + 180
    if p.get('streak') == key:
        c.glow(capsule(hand, add(hand, vec(back, 30)), 4.5, 0.5), lambda x, y: (255, 140, 40, 255) if (x + y) % 2 else None)
        c.glow(capsule(hand, add(hand, vec(back, 20)), 3.0, 0.5), lambda x, y: (255, 224, 120, 255))
    c.fill(capsule(sh, el, 3.6, 3.2), SKIN)
    flame(c, hand, 190 if 'streak' not in p else back, 8)
    c.fill(capsule(el, hand, 3.6, 3.8), GOLD)
    c.fill(ellipse(hand, 4.2, 4.2), GOLD)
    c.paint({(round(hand[0] - 2), round(hand[1] - 2)), (round(hand[0] - 1), round(hand[1] - 2))}, GOLD[4])
    return hand


def draw_ryn(name):
    p = RYN[name]
    c = Canvas(W, H)
    hip, chest, sh, head = skeleton(p)
    lean = p['lean']
    hx, hy = head
    # headband tails and the sash's ends, behind everything
    for k in (0, 9):
        c.fill(ribbon((hx + 5, hy - 2), p['tails'] - k, 16 + k / 3.0, 1.6, 1.0, 20), [(176, 122, 30), BAND, (255, 240, 160)])
    c.fill(ribbon(add(hip, (4, 0)), p['tails'] * 0.5 - 20, 13, 2.4, 1.6), RED)
    far_hand = ryn_arm(c, add(sh, (-1, 1)), p['far'], p, 'f')
    ryn_leg(c, add(hip, (1, 0)), p['leg_f'], False)
    # gi open over the chest, gold lapel, sash
    c.fill(capsule(add(hip, (0, -1)), chest, 5.8, 7.4), RED)
    front = vec(90 - lean, 1)
    c.fill(capsule(add(add(hip, (0, -3)), mul(front, 3.5)), add(chest, mul(front, 4.5)), 2.6, 3.4), SKIN, sep=False)
    c.paint(line(add(add(hip, (0, -3)), mul(front, 1)), add(add(chest, (0, -3)), mul(front, 1.5))), GOLD[3])
    c.fill(capsule(add(hip, (-5, 0)), add(hip, (5, 0)), 2.6), RED)
    c.paint(line(add(hip, (-6, 0)), add(hip, (6, 0))), GOLD[3])
    toe = ryn_leg(c, add(hip, (-1, 0)), p['leg_n'], name in ('kick', 'dash'))
    if p.get('streak') == 'k':
        c.glow(capsule(toe, add(toe, (34, 2)), 5.0, 0.5), lambda x, y: (255, 140, 40, 255) if (x + y) % 2 else None)
        c.glow(capsule(toe, add(toe, (22, 1)), 3.0, 0.5), lambda x, y: (255, 224, 120, 255))
    # head: hair swept up like a flame, gold at the tips
    c.fill(capsule(add(sh, (0, -2)), head, 2.8), SKIN)
    for dx, dy, r in ((12, -12, 4.4), (15, -4, 4.0), (5, -17, 4.2), (-3, -15, 3.4), (13, 4, 3.2)):
        c.fill(capsule((hx + 2, hy - 2), (hx + dx, hy + dy), r, 1.0), HAIR)
        c.paint({(round(hx + dx), round(hy + dy)), (round(hx + dx * 0.9), round(hy + dy * 0.9))}, GOLD[3])
    c.fill(ellipse(head, 5.6, 6.2), SKIN)
    c.fill(ellipse((hx + 2, hy - 3), 5.6, 4.4), HAIR, sep=False)
    c.paint({(x, round(hy - 2)) for x in range(round(hx - 5), round(hx + 6))}, BAND)
    c.paint({(x, round(hy - 1)) for x in range(round(hx - 5), round(hx + 6))}, (176, 122, 30))
    c.paint({(round(hx - 4), round(hy + 1)), (round(hx - 3), round(hy + 1))}, (255, 244, 170))
    # near arm, sleeve over the shoulder
    if 'smear' in p:
        smear(c, sh, 10, 30, p['smear'][0], p['smear'][1], (255, 160, 60))
    hand = ryn_arm(c, add(sh, (1, 0)), p['arm'], p, 'n')
    c.fill(ellipse(add(sh, (1, 0)), 5.2, 4.6, -lean), RED)
    if 'blast' in p:
        r = p['blast']
        at = ((hand[0] + far_hand[0]) / 2.0 - r - 2, (hand[1] + far_hand[1]) / 2.0)
        orb(c, at, r, [(1.0, (255, 140, 40)), (0.78, (255, 224, 120)), (0.5, (255, 255, 255))])
        for a in (40, 90, 140):
            flame(c, add(at, vec(a + 180, r * 0.8)), a + 180, r * 0.7)
    return c.image()


# ---------------------------------------------------------------- Lyra

ROBE = [(14, 12, 44), (22, 18, 60), (40, 34, 100), (70, 60, 150), (104, 96, 196)]
SILVER = [(86, 94, 150), (130, 140, 200), (210, 220, 255), (255, 255, 255)]
REDHAIR = [(96, 28, 30), (130, 40, 36), (200, 70, 50), (236, 120, 80)]
CRYS = [(50, 110, 190), (80, 160, 230), (150, 230, 255), (235, 252, 255)]
WOOD = [(56, 38, 26), (80, 54, 36), (120, 84, 56)]
STAR = (190, 236, 255)

LYRA_FRAMES = ['ready', 'glide', 'raise', 'thrust', 'channel', 'unleash', 'hold', 'brace']
LYRA = {
    'ready':   dict(x=72, air=3, lean=2, arm=(30, 100), staff=178, far=(10, 40), robe=-4, hair=-20, glow=3),
    'glide':   dict(x=70, air=6, lean=20, arm=(50, 110), staff=150, far=(-30, -10), robe=-30, hair=-72, glow=3),
    'raise':   dict(x=72, air=2, lean=-8, arm=(120, 160), staff=184, far=(140, 170), robe=-6, hair=-30, glow=5),
    'thrust':  dict(x=70, air=5, lean=16, arm=(80, 92), staff=96, far=(60, 100), robe=-22, hair=-62, glow=8),
    'channel': dict(x=72, air=13, lean=-12, arm=(172, 186), staff=104, far=(176, 170), robe=-2, hair=-150, glow=11, wide=4),
    'unleash': dict(x=68, air=8, lean=26, arm=(76, 62), staff=52, far=(-20, 20), robe=-40, hair=-82, glow=9, smear=(176, 52)),
    'hold':    dict(x=68, air=4, lean=22, arm=(66, 50), staff=40, far=(-10, 30), robe=-24, hair=-50, glow=6),
    'brace':   dict(x=74, air=2, lean=-10, arm=(60, 130), staff=170, far=(70, 120), robe=-20, hair=-76, glow=5),
}


def lyra_sleeve(c, sh, arm):
    el, hand = arm_points(sh, arm, 8, 8)
    c.fill(capsule(sh, el, 3.0, 3.2), ROBE)
    c.fill(capsule(el, hand, 3.2, 4.6), ROBE)
    cuff = vec(arm[1] + 90, 1)
    c.paint(line(add(hand, mul(cuff, 4)), add(hand, mul(cuff, -4))), SILVER[2])
    tip = add(hand, vec(arm[1], 3))
    c.fill(ellipse(tip, 2.0, 2.0), SKIN)
    return tip


def draw_lyra(name):
    p = LYRA[name]
    c = Canvas(W, H)
    hip, chest, sh, head = skeleton(p, legs=False)
    lean = p['lean']
    hx, hy = head
    # hair streaming back, its ends alight
    for k, (w, ln) in enumerate(((4.5, 26), (3.4, 20))):
        c.fill(ribbon((hx + 3, hy + k * 3), p['hair'] + k * 14, ln, w, 1.2, -16), REDHAIR)
        end = add(add((hx + 3, hy + k * 3), vec(p['hair'] + k * 14, ln / 2.0)), vec(p['hair'] + k * 14 - 16, ln / 2.0))
        c.glow(ellipse(end, 2.2, 2.2), lambda x, y: (255, 210, 120, 255))
    lyra_sleeve(c, add(sh, (-1, 1)), p['far'])
    # the robe: a starfield from the waist to a silver hem
    wide = 12 + p.get('wide', 0)
    hem = add(hip, vec(p['robe'], 25))
    robe = poly([add(hip, (-5, -2)), add(hip, (5, -2)), add(hem, (wide - 3, -9)), add(hem, (wide, 0)),
                 add(hem, (4, -2)), add(hem, (-4, 2)), add(hem, (-wide, -1)), add(hem, (-wide + 4, -10))])
    c.fill(robe, ROBE)
    rng = random.Random(7)
    for (x, y) in sorted(robe):
        if (x, y + 1) not in robe:
            c.paint({(x, y)}, SILVER[2])
        elif rng.random() < 0.035 and (x, y + 3) in robe:
            c.paint({(x, y)}, (255, 255, 255) if rng.random() < 0.5 else (170, 160, 230))
    c.fill(capsule(add(hip, (0, -1)), chest, 5.0, 5.8), ROBE)
    c.paint(line(add(hip, (-5, -2)), add(hip, (5, -2))), SILVER[1])
    # mantle and the tall collar
    c.fill(ellipse(add(sh, (1, 1)), 7.0, 4.4, -lean), ROBE, flat=3)
    c.paint({(x, y) for (x, y) in ellipse(add(sh, (1, 1)), 7.0, 4.4, -lean) if (x, y + 1) not in ellipse(add(sh, (1, 1)), 7.0, 4.4, -lean)}, SILVER[2])
    c.fill(poly([(sh[0] + 1, sh[1] - 2), (sh[0] + 7, sh[1] - 3), (hx + 7, hy + 1), (hx + 3, hy + 3)]), SILVER)
    # face, hair, the crown of floating crystals
    c.fill(ellipse((hx + 1.5, hy - 1), 6.2, 6.4), REDHAIR)
    c.fill(ellipse((hx - 1, hy + 0.5), 4.6, 5.2), SKIN, sep=False)
    c.fill(poly([(hx - 5, hy - 2), (hx - 3, hy - 6), (hx + 4, hy - 6), (hx + 1, hy - 2)]), REDHAIR, sep=False)
    c.paint({(round(hx - 4), round(hy + 1)), (round(hx - 3), round(hy + 1))}, (140, 230, 255))
    c.paint({(x, round(hy - 6)) for x in range(round(hx - 4), round(hx + 6))}, SILVER[2])
    bob = p.get('air', 0) % 2
    for dx, dy in ((-5, -11), (1, -13), (7, -11)):
        cx, cy = hx + dx, hy + dy - bob
        c.fill(poly([(cx, cy - 3), (cx + 2, cy), (cx, cy + 3), (cx - 2, cy)]), CRYS)
        c.paint({(round(cx), round(cy - 1))}, (255, 255, 255))
    # staff arm; the staff's star burns in front of it all
    el, hand = arm_points(add(sh, (1, 0)), p['arm'], 8, 8)
    hand = add(hand, vec(p['arm'][1], 3))
    sa = p['staff']
    top = add(hand, vec(sa, 30))
    if 'smear' in p:
        smear(c, sh, 22, 46, p['smear'][0], p['smear'][1], STAR)
    c.fill(capsule(add(hand, vec(sa, -15)), top, 1.3), WOOD)
    g = p['glow']
    orb(c, top, g + 3, [(1.0, (70, 110, 220)), (0.75, STAR), (0.4, (255, 255, 255))])
    for a in (0, 90, 180, 270, 45, 135, 225, 315):
        ray = g * (2.0 if a % 90 == 0 else 1.2) + 3
        c.glow(line(top, add(top, vec(a, ray))), lambda x, y: (255, 255, 255, 255))
    c.fill(poly([add(top, (0, -5)), add(top, (3, 0)), add(top, (0, 5)), add(top, (-3, 0))]), CRYS)
    lyra_sleeve(c, add(sh, (1, 0)), p['arm'])
    # motes in orbit
    for i in range(4):
        m = add(chest, vec(i * 90 + g * 17, 20 + (i % 2) * 6))
        c.glow({(round(m[0]), round(m[1]))}, lambda x, y: STAR + (255,))
    return c.image()


# ---------------------------------------------------------------- Silas

CLOAK = [(12, 10, 18), (22, 18, 28), (38, 32, 46), (60, 52, 72), (88, 78, 104)]
BONE = [(110, 100, 92), (160, 150, 136), (220, 212, 196), (250, 246, 236)]
SCARF = [(80, 10, 20), (120, 16, 26), (196, 30, 44), (240, 84, 84)]
STEEL = [(84, 90, 110), (130, 136, 150), (220, 226, 236), (255, 255, 255)]
HORN = [(40, 32, 46), (70, 60, 78), (110, 98, 120)]
BLOOD = (255, 70, 80)

SILAS_FRAMES = ['ready', 'dash', 'leap', 'slash_a', 'slash_b', 'plunge', 'impact', 'hold']
SILAS = {
    'ready':   dict(x=72, lean=22, arm=(20, 70), blade=62, far=(-20, 20), blade_f=-60,
                    leg_n=(30, 36), leg_f=(-30, 14), cloak=-14, scarf=-60),
    'dash':    dict(x=70, lean=44, arm=(-50, -30), blade=250, far=(-60, -40), blade_f=264,
                    leg_n=(66, 78), leg_f=(-50, 10), cloak=-70, scarf=-86),
    'leap':    dict(x=70, air=18, lean=10, arm=(160, 200), blade=222, far=(150, 170), blade_f=190,
                    leg_n=(50, 96), leg_f=(10, 80), cloak=-40, scarf=-30),
    'slash_a': dict(x=68, air=8, lean=30, arm=(100, 80), blade=60, far=(150, 180), blade_f=200,
                    leg_n=(40, 30), leg_f=(-40, 40), cloak=-66, scarf=-80, smear=(200, 60)),
    'slash_b': dict(x=66, air=2, lean=36, arm=(40, 10), blade=-20, far=(95, 75), blade_f=55,
                    leg_n=(50, 50), leg_f=(-46, 10), cloak=-70, scarf=-84, smear=(190, 55)),
    'plunge':  dict(x=70, air=16, lean=50, arm=(60, 40), blade=20, far=(70, 50), blade_f=30,
                    leg_n=(-10, 60), leg_f=(-40, 50), cloak=-120, scarf=-132),
    'impact':  dict(x=68, lean=46, arm=(50, 20), blade=10, far=(60, 30), blade_f=18,
                    leg_n=(62, 70), leg_f=(-56, 6), cloak=-80, scarf=-96, embers=True),
    'hold':    dict(x=68, lean=38, arm=(30, 10), blade=-10, far=(50, 30), blade_f=24,
                    leg_n=(58, 66), leg_f=(-54, 6), cloak=-30, scarf=-50),
}


def silas_leg(c, hip, leg):
    knee, ankle = leg_points(hip, leg)
    c.fill(capsule(hip, knee, 3.8, 3.2), CLOAK)
    c.fill(capsule(knee, ankle, 3.2, 2.4), CLOAK)
    c.paint(line(add(knee, (-2, 2)), add(knee, (2, 2))), (120, 110, 100))  # strap
    c.fill(capsule(ankle, add(ankle, vec(leg[0] - leg[1] + 80, 5)), 2.3, 1.6), CLOAK)


def silas_arm(c, sh, arm, blade):
    el, hand = arm_points(sh, arm)
    # a curved blade: two tapering lengths, the second bent inward
    mid = add(hand, vec(blade, 12))
    tip = add(mid, vec(blade + 26, 11))
    c.fill(capsule(hand, mid, 2.0, 2.2), STEEL)
    c.fill(capsule(mid, tip, 2.2, 0.5), STEEL, sep=False)
    c.fill(capsule(add(hand, vec(blade, -3)), hand, 1.4), HORN)
    c.fill(capsule(sh, el, 3.2, 2.8), CLOAK)
    c.fill(capsule(el, hand, 2.8, 2.6), CLOAK)
    c.fill(ellipse(hand, 2.6, 2.6), HORN)


def draw_silas(name):
    p = SILAS[name]
    c = Canvas(W, H)
    hip, chest, sh, head = skeleton(p)
    lean = p['lean']
    hx, hy = head
    cloak(c, sh, hip, p['cloak'], 36, CLOAK, 13)
    for (x, y) in [q for q in c.px]:  # a red line along the cloak's ragged edge
        if (x + 1, y) not in c.px and (x, y + 1) not in c.px:
            c.paint({(x, y)}, SCARF[1])
    for k in (0, 12):
        c.fill(ribbon(add(sh, (3, -3)), p['scarf'] + k, 24 - k / 2.0, 2.6, 1.4, 18 - k), SCARF)
    if 'smear' in p and name == 'slash_b':
        smear(c, sh, 14, 40, p['smear'][0], p['smear'][1], BLOOD)
    silas_arm(c, add(sh, (-1, 1)), p['far'], p['blade_f'])
    silas_leg(c, add(hip, (1, 0)), p['leg_f'])
    c.fill(capsule(add(hip, (0, -1)), chest, 5.4, 6.6), CLOAK)
    for k in (4, 9):
        at = add(hip, vec(180 - lean, k))
        c.paint(line(add(at, (-5, 0)), add(at, (4, 0))), (120, 110, 100))
    silas_leg(c, add(hip, (-1, 0)), p['leg_n'])
    c.fill(ellipse(add(sh, vec(180 - lean, 2)), 5.6, 3.4), SCARF)
    # hood, horns, the bone mask and its red eyes
    for s in (0, 1):
        root = (hx + 1 + s * 3, hy - 5)
        mid = add(root, (4 + s * 2, -6))
        c.fill(capsule(root, mid, 2.6, 2.0), HORN)
        c.fill(capsule(mid, add(mid, (-3, -6)), 2.0, 0.5), HORN, sep=False)
    c.fill(ellipse((hx + 1, hy), 6.8, 7.2), CLOAK)
    c.fill(poly([(hx + 4, hy - 4), (hx + 12, hy + 1), (hx + 5, hy + 6)]), CLOAK, sep=False)  # the hood's peak
    c.fill(ellipse((hx - 2.5, hy + 1), 3.6, 5.0), BONE, sep=False)
    c.paint({(round(hx - 5), round(hy)), (round(hx - 4), round(hy)), (round(hx - 3), round(hy))}, (255, 40, 50))
    c.paint({(round(hx - 4), round(hy + 3)), (round(hx - 3), round(hy + 4))}, BONE[0])
    c.glow({(round(hx - 2), round(hy - 1)), (round(hx - 1), round(hy - 2))}, lambda x, y: BLOOD + (255,))
    if 'smear' in p and name == 'slash_a':
        smear(c, sh, 14, 40, p['smear'][0], p['smear'][1], BLOOD)
    silas_arm(c, add(sh, (1, 0)), p['arm'], p['blade'])
    c.fill(ellipse(add(sh, (1, 0)), 4.6, 4.0, -lean), CLOAK)
    if p.get('embers'):
        rng = random.Random(3)
        for _ in range(16):
            e = (round(hip[0] - 30 + rng.random() * 30), round(GROUND - rng.random() * 26))
            c.glow({e, (e[0], e[1] - 1)} if rng.random() < 0.4 else {e}, lambda x, y: BLOOD + (255,))
    return c.image()


if __name__ == '__main__':
    out = sys.argv[1]
    pv = sys.argv[2] if len(sys.argv) > 2 else None
    for who, frames, fn in (('ryn', RYN_FRAMES, draw_ryn), ('lyra', LYRA_FRAMES, draw_lyra), ('silas', SILAS_FRAMES, draw_silas)):
        sheet([fn(n) for n in frames], os.path.join(out, who + '_hd.png'),
              os.path.join(pv, 'hd_%s_v1.png' % who) if pv else None)
