"""Vael for the ending movie: the Divine Champion at 16-bit size.

Eight 128x112 frames in one row (feet on y=100, body centred near x=70, facing
left): ready, windup, leap, slash, impact, hold, guard, dash.

Usage: python build_vael_hd.py <out.png> [preview.png]
"""
import sys

from hires import Canvas, add, capsule, ellipse, line, poly, smear, vec, sheet

PEARL = [(84, 90, 128), (124, 130, 162), (176, 182, 206), (228, 230, 242), (255, 255, 255)]
GOLD = [(98, 62, 30), (146, 100, 40), (206, 160, 64), (244, 212, 116), (255, 248, 204)]
CAPE = [(20, 28, 78), (34, 50, 120), (58, 86, 184), (98, 132, 226)]
BLADE = [(104, 126, 176), (156, 178, 214), (226, 238, 255), (255, 255, 255)]
WING = [(150, 120, 72), (212, 182, 112), (250, 238, 190), (255, 255, 236)]
VISOR = (150, 236, 255)
SMEAR = (255, 226, 130)

W, H = 128, 112
GROUND = 100
THIGH, SHIN = 12, 12

FRAMES = ['ready', 'windup', 'leap', 'slash', 'impact', 'hold', 'guard', 'dash']

# x: hip column. air: feet above the ground. lean: torso forward tilt.
# near/far arm: (upper, forearm) absolute angles. sword: hand -> tip.
# legs: (thigh angle, knee bend). cape: where it trails. smear: (tail, head).
POSES = {
    'ready':  dict(x=72, lean=6, arm=(25, 75), sword=152, far=(45, 95), shield=8,
                   leg_n=(14, 8), leg_f=(-14, 6), cape=-12),
    'windup': dict(x=75, lean=-10, arm=(205, 245), sword=258, far=(60, 110), shield=-6,
                   leg_n=(34, 50), leg_f=(-24, 22), cape=-2),
    'leap':   dict(x=70, air=15, lean=18, arm=(170, 190), sword=205, far=(70, 120), shield=20,
                   leg_n=(58, 92), leg_f=(-28, 36), cape=-52),
    'slash':  dict(x=66, air=8, lean=30, arm=(115, 105), sword=98, far=(40, 80), shield=24,
                   leg_n=(46, 34), leg_f=(-42, 24), cape=-64, smear=(214, 98)),
    'impact': dict(x=64, lean=40, arm=(72, 52), sword=38, far=(20, 60), shield=30,
                   leg_n=(58, 62), leg_f=(-52, 6), cape=-72, smear=(150, 38)),
    'hold':   dict(x=64, lean=34, arm=(58, 34), sword=22, far=(20, 60), shield=28,
                   leg_n=(56, 60), leg_f=(-50, 6), cape=-52, smear=(66, 22)),
    'guard':  dict(x=74, lean=-6, arm=(-28, 6), sword=-48, far=(86, 112), shield=0,
                   leg_n=(28, 34), leg_f=(-36, 6), cape=-46),
    'dash':   dict(x=70, lean=28, arm=(-34, -8), sword=252, far=(62, 104), shield=26,
                   leg_n=(62, 74), leg_f=(-46, 12), cape=-68),
}


def leg_points(hip, leg):
    knee = add(hip, vec(leg[0], THIGH))
    return knee, add(knee, vec(leg[0] - leg[1], SHIN))


def draw_leg(c, hip, leg):
    knee, ankle = leg_points(hip, leg)
    c.fill(capsule(hip, knee, 4.4, 3.6), PEARL)
    c.fill(capsule(knee, ankle, 3.5, 2.8), PEARL)
    c.fill(ellipse(knee, 2.5, 2.5), GOLD)
    toe = add(ankle, vec(leg[0] - leg[1] + 80, 5))
    c.fill(capsule(ankle, toe, 2.4, 1.8), GOLD)


def draw(name):
    p = POSES[name]
    c = Canvas(W, H)
    lean = p['lean']
    # the lower foot stands on the ground line (or `air` above it)
    drop = max(leg_points((0, 0), p['leg_n'])[1][1], leg_points((0, 0), p['leg_f'])[1][1])
    hip = (p['x'], GROUND - 2.6 - drop - p.get('air', 0))
    chest = add(hip, vec(180 - lean, 13))
    sh = add(hip, vec(180 - lean, 17))
    head = add(hip, vec(180 - lean * 0.7, 27))

    # cape: from the shoulders out to a ragged hem
    ca = p['cape']
    tip = add(sh, vec(ca, 36))
    side = vec(ca - 90, 1)
    hem = [add(tip, (side[0] * k, side[1] * k)) for k in (11, 6, 1, -5, -10)]
    hem = [add(h, vec(ca, 3 if i % 2 else -2)) for i, h in enumerate(hem)]
    belly = add(add(sh, vec(ca, 18)), (side[0] * 10, side[1] * 10))
    c.fill(poly([add(sh, (1, -4)), belly] + hem + [add(hip, (3, 0))]), CAPE)
    for k in (6, -3):
        fold = line(add(sh, (3, 2)), add(add(tip, (side[0] * k, side[1] * k)), vec(ca, -3)))
        c.paint({q for q in fold if q in c.px}, CAPE[0])

    # far side: leg, then the shield arm
    draw_leg(c, add(hip, (1, 0)), p['leg_f'])
    f_el = add(sh, vec(p['far'][0], 9))
    f_hand = add(f_el, vec(p['far'][1], 8))
    c.fill(capsule(add(sh, (-1, 1)), f_el, 3.2, 2.8), PEARL)
    c.fill(capsule(f_el, f_hand, 2.8, 2.6), PEARL)

    # torso
    c.fill(capsule(add(hip, (0, -1)), chest, 6.0, 7.6), PEARL)
    c.fill(capsule(add(hip, (-5, 0)), add(hip, (5, 0)), 2.4), GOLD)
    c.fill(ellipse(add(chest, vec(90 - lean, 3.5)), 3.0, 3.6), GOLD, sep=False)
    c.paint({(round(chest[0] - 4), round(chest[1] - 1))}, GOLD[4])
    c.fill(poly([add(hip, (-6, 1)), add(hip, (6, 1)), add(hip, (5, 8)), add(hip, (-4, 8))]), PEARL)  # tassets
    c.paint(line(add(hip, (-4, 8)), add(hip, (5, 8))), GOLD[2])

    draw_leg(c, add(hip, (-1, 0)), p['leg_n'])

    # tower shield on the far hand, ahead of the body
    rot = p['shield']
    c.fill(ellipse(f_hand, 8.5, 13.0, rot), GOLD)
    c.fill(ellipse(f_hand, 6.5, 11.0, rot), PEARL, sep=False)
    c.fill(ellipse(f_hand, 2.4, 5.0, rot), GOLD, sep=False)
    c.fill(ellipse(f_hand, 5.0, 1.8, rot), GOLD, sep=False)
    c.paint({(round(f_hand[0] - 1), round(f_hand[1] - 1))}, GOLD[4])

    # helm: winged, crested, a T of light for the visor
    c.fill(ellipse(add(sh, vec(180 - lean, 3)), 4.5, 2.6), GOLD)  # gorget
    hx, hy = head
    for k, (dx, dy) in enumerate(((13, -10), (14, -6), (12, -2))):  # wing feathers, swept back
        c.fill(capsule((hx + 3, hy - 2 + k), (hx + dx, hy + dy), 2.8, 1.0), WING)
    c.fill(ellipse(head, 6.6, 7.2), PEARL)
    c.fill(poly([(hx - 3, hy - 7), (hx + 2, hy - 12), (hx + 10, hy - 9), (hx + 5, hy - 6)]), GOLD)  # crest
    c.paint({(x, round(hy + 6)) for x in range(round(hx - 5), round(hx + 5))}, GOLD[2])
    c.paint({(x, y) for x in range(round(hx - 6), round(hx)) for y in (round(hy - 2), round(hy - 1))}, VISOR)
    c.paint({(x, y) for x in (round(hx - 4), round(hx - 3)) for y in range(round(hy), round(hy + 4))}, VISOR)
    c.paint({(round(hx - 5), round(hy - 2))}, (255, 255, 255))

    # sword arm and the greatsword
    el = add(sh, vec(p['arm'][0], 9))
    hand = add(el, vec(p['arm'][1], 9))
    sa = p['sword']
    if 'smear' in p:
        smear(c, sh, 18, 50, p['smear'][0], p['smear'][1], SMEAR)
    grip0, guard = add(hand, vec(sa, -4)), add(hand, vec(sa, 3))
    across = vec(sa + 90, 1)
    base_a, base_b = add(guard, (across[0] * 2.4, across[1] * 2.4)), add(guard, (-across[0] * 2.4, -across[1] * 2.4))
    neck = add(hand, vec(sa, 33))
    c.fill(poly([base_a, base_b, add(neck, (-across[0] * 2.0, -across[1] * 2.0)), add(hand, vec(sa, 39)),
                 add(neck, (across[0] * 2.0, across[1] * 2.0))]), BLADE)
    c.paint(line(add(hand, vec(sa, 6)), add(hand, vec(sa, 33))), BLADE[3])
    c.fill(capsule(grip0, guard, 1.4), GOLD)
    c.fill(ellipse(grip0, 2.0, 2.0), GOLD)
    c.fill(capsule(add(guard, (across[0] * 6, across[1] * 6)), add(guard, (-across[0] * 6, -across[1] * 6)), 1.7), GOLD)
    c.fill(capsule(add(sh, (1, 0)), el, 3.6, 3.1), PEARL)
    c.fill(capsule(el, hand, 3.1, 2.9), PEARL)
    c.fill(ellipse(hand, 3.3, 3.3), GOLD)
    c.fill(ellipse(add(sh, (1, -1)), 6.8, 5.4, -lean), GOLD)  # pauldron
    c.paint({(round(sh[0] - 2), round(sh[1] - 4)), (round(sh[0] - 1), round(sh[1] - 4))}, GOLD[4])
    return c.image()


if __name__ == '__main__':
    sheet([draw(n) for n in FRAMES], sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
