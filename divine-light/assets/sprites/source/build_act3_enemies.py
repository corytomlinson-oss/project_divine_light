"""Hand-placed battle sprites for Act III's enemies (Milestone 33, batch 3),
replacing the recolor stand-ins from build_act2_enemies.py: the four regulars
of the Blighted Reach and the Maw, the Hollow Custodian (the portal key's
frame) and the two Act III side-quest hunts.

Sizes follow the enemy's role: Unraveled Soul and Entropy Shade come three to
a fight and stay 24x32 regulars; the Null Sentinel, a heavy construct fought
in pairs, is 32x40; the Architect's Thrall (an elite that also guards the
Maw's fourth stair) and the two hunts, fought alone, are 40x40; the Hollow
Custodian is 48x48 like Act I's Hollow Warden. Two-frame idle sheets facing
right, drawn with build_act1_bosses.py's canvas: spans and pixels, then an
automatic outline; wisp characters ('w', 'x', 'q', 'Q', ...) float free.

Usage: python build_act3_enemies.py <out_dir> [preview.png]
"""
from build_act1_bosses import boss, build

SPRITES = {}


def sprite(slug, size, breathe_row, glow, pal):
    return boss(slug, breathe_row, glow, pal, size=size, registry=SPRITES)


def blob(c, y0, rows, ch):
    """rows: [(x0, x1), ...] spans from y0 down."""
    for i, (x0, x1) in enumerate(rows):
        c.span(y0 + i, x0, x1, ch)


def line(c, pts, ch):
    for x, y in pts:
        c.put(x, y, ch)


VOID = {'D': (34, 24, 52), 'd': (20, 14, 32)}

# ================================================================ regulars

# Unraveled Soul: what the Maw makes of a hero. A hollow, hooded figure whose
# body comes apart into loose threads below the waist; in its hand a
# blackened echo of a holy sword (it casts Dark Smite and Chaos Bolt), a
# ragged half-halo over the hood, two white eyes.
@sprite('unraveled_soul', (24, 32), None, {'E': 'G', 'w': 'x'}, dict(VOID, **{
    'R': (176, 150, 214), 'r': (112, 88, 156), 'n': (62, 44, 96),
    'T': (226, 206, 255), 't': (150, 120, 210),
    'H': (222, 186, 98), 'h': (140, 104, 60),
    'S': (70, 60, 90), 's': (40, 32, 56),
    'E': (236, 236, 255), 'G': (255, 255, 255),
    'w': (170, 120, 230), 'x': (240, 210, 255),
}))
def unraveled_soul(c):
    # threads hanging loose where the legs should be
    for x, bottom in [(8, 27), (10, 30), (11, 25), (13, 29), (14, 26), (16, 28), (17, 24)]:
        for y in range(20, bottom):
            c.put(x, y, 'T' if (y + x) % 3 else 't')
    # the robe, open and fraying
    blob(c, 11, [(9, 15), (8, 16), (8, 16), (7, 17), (7, 17), (7, 17), (7, 17), (8, 17), (8, 17),
                 (8, 16)], 'R')
    for y in range(11, 21):
        c.put(8 if y > 12 else 9, y, 'n'); c.put(12, y, 'r')
    c.span(20, 8, 16, 'r')
    # hood and face
    blob(c, 4, [(10, 13), (9, 14), (8, 15), (8, 15), (8, 15), (8, 15), (9, 15)], 'R')
    blob(c, 6, [(10, 14), (10, 14), (10, 14), (11, 14)], 'd')
    c.put(11, 7, 'E'); c.put(13, 7, 'E')
    c.put(8, 6, 'n'); c.put(8, 7, 'n'); c.put(8, 8, 'n')
    # a broken half-halo, tarnished gold
    line(c, [(8, 2), (9, 1), (10, 1), (11, 1), (12, 1)], 'H')
    c.put(14, 2, 'h')
    # the far arm hangs, fingers unravelling into threads
    blob(c, 12, [(5, 6), (5, 6), (4, 6), (4, 5), (4, 5)], 'r')
    line(c, [(4, 17), (4, 18), (5, 19), (3, 18), (3, 20)], 't')
    # the near arm holds a darkened sword forward
    blob(c, 12, [(16, 18), (17, 19), (18, 19)], 'R')
    c.put(19, 15, 'h'); c.put(18, 15, 'H'); c.put(20, 15, 'H')      # crossguard
    for y in range(4, 15):
        c.put(19, y, 'S'); c.put(20, y, 's')
    c.put(19, 3, 'S')
    line(c, [(19, 6), (20, 9), (19, 12)], 'V')                      # violet cracks
    for x, y in [(2, 9), (22, 20), (5, 26), (20, 28), (1, 14), (22, 4)]:
        c.put(x, y, 'w')


# Entropy Shade: a smudge of darkness with a hole in the middle of it, a slow
# whirl that drinks the party's power. Thin claws reach out; blue motes of
# stolen mana spiral into the hole.
@sprite('entropy_shade', (24, 32), None, {'E': 'G', 'q': 'Q', 'O': 'o', 'o': 'O'}, dict(VOID, **{
    'P': (78, 60, 110), 'p': (52, 38, 80),
    'O': (150, 90, 220), 'o': (90, 50, 150),
    'E': (255, 120, 200), 'G': (255, 210, 240),
    'C': (120, 100, 150),
    'q': (90, 150, 255), 'Q': (190, 230, 255),
}))
def entropy_shade(c):
    # the shape: a teardrop of shadow, ragged at the bottom
    body = [(10, 13), (9, 14), (8, 15), (7, 16), (6, 17), (5, 18), (5, 18), (4, 19), (4, 19),
            (4, 19), (4, 19), (4, 19), (5, 18), (5, 18), (6, 17), (6, 17), (7, 16), (7, 15),
            (8, 15), (8, 14), (9, 13)]
    blob(c, 5, body, 'P')
    for i, (x0, x1) in enumerate(body):
        c.put(x0, 5 + i, 'p')
    for x, b in [(8, 28), (10, 30), (12, 27), (14, 29)]:
        for y in range(26, b):
            c.put(x, y, 'p')
    # the hole: rings of violet around the void
    blob(c, 11, [(9, 14), (8, 15), (8, 15), (8, 15), (8, 15), (9, 14)], 'O')
    blob(c, 12, [(10, 13), (9, 14), (9, 14), (10, 13)], 'o')
    blob(c, 13, [(10, 13), (10, 13)], 'd')
    c.put(11, 13, 'D')
    # two eyes above it
    c.put(9, 8, 'E'); c.put(14, 8, 'E')
    # claws reaching forward and back
    line(c, [(20, 13), (21, 12), (22, 11), (21, 14), (22, 15)], 'C')
    c.span(13, 18, 20, 'p')
    line(c, [(3, 15), (2, 16), (1, 17), (2, 14), (1, 13)], 'C')
    c.span(15, 3, 4, 'p')
    # stolen mana spiralling in
    for x, y in [(1, 5), (4, 3), (19, 4), (22, 8), (20, 22), (2, 24), (17, 27)]:
        c.put(x, y, 'q')


# Null Sentinel: a construct of void stone from the Maw's walls. A floating
# obelisk body held together by nothing, two blocky hovering fists, and a
# prism eye that shifts colour as it picks which elements to shrug off.
@sprite('null_sentinel', (32, 40), None, {'E': 'Y', 'Y': 'I', 'I': 'E', 'w': 'x'}, {
    'B': (122, 110, 146), 'b': (82, 72, 104), 'n': (48, 42, 66),
    'E': (255, 110, 80), 'Y': (120, 220, 255), 'I': (255, 230, 110),
    'L': (240, 236, 255),
})
def null_sentinel(c):
    def block(x0, y0, x1, y1, ch='B'):
        for y in range(y0, y1 + 1):
            c.span(y, x0, x1, ch)
        c.span(y1, x0, x1, 'n')
        for y in range(y0, y1 + 1):
            c.put(x0, y, 'b')
    # head: a wedge of stone with the prism eye
    block(11, 3, 20, 10)
    c.span(3, 12, 19, 'b'); c.span(2, 13, 18, 'B')
    blob(c, 5, [(14, 17), (13, 18), (13, 18), (14, 17)], 'n')
    blob(c, 6, [(14, 17), (14, 17)], 'E')
    c.put(15, 6, 'L')
    # gap, then the shoulders and core
    block(7, 12, 24, 17)
    block(10, 19, 21, 25)
    blob(c, 20, [(14, 17), (13, 18), (13, 18), (14, 17)], 'v')
    blob(c, 21, [(14, 17), (14, 17)], 'V')                          # the void core
    # tapering base, floating above the ground
    block(12, 27, 19, 30)
    block(14, 32, 17, 34)
    c.put(15, 36, 'b'); c.put(16, 36, 'b')
    # fists hovering apart from the body
    block(1, 15, 5, 22)
    block(26, 15, 30, 22)
    c.span(18, 1, 5, 'n'); c.span(18, 26, 30, 'n')
    # violet seams between the stones
    for x, y in [(9, 11), (22, 11), (12, 18), (19, 18), (13, 26), (18, 26), (15, 31), (6, 18), (25, 18)]:
        c.put(x, y, 'V')
    for x, y in [(3, 3), (28, 4), (2, 30), (29, 32), (22, 37), (8, 36)]:
        c.put(x, y, 'w')


# Architect's Thrall: the Architect's elite, a towering knight in violet-black
# plate etched with glowing geometric lines, a compass-ring halo behind the
# helm and a great iron hammer like a mason's maul.
@sprite("architect's_thrall", (40, 40), 22, {'E': 'G', 'L': 'l', 'w': 'x'}, {
    'P': (92, 74, 120), 'p': (60, 46, 84), 'n': (34, 26, 50),
    'L': (255, 120, 200), 'l': (255, 210, 240),
    'H': (140, 134, 150), 'h': (88, 82, 100), 'g': (62, 46, 40),
    'E': (255, 120, 200), 'G': (255, 220, 245),
    'w': (255, 120, 200), 'x': (255, 200, 235),
})
def architects_thrall(c):
    # the compass ring behind the helm
    for x, y in [(11, 3), (12, 2), (13, 1), (14, 1), (15, 1), (16, 1), (17, 1), (18, 2), (19, 3),
                 (20, 4), (20, 5), (20, 6), (10, 4), (10, 5), (10, 6)]:
        c.put(x, y, 'L')
    line(c, [(15, 0), (15, 2)], 'L')
    # legs
    blob(c, 28, [(11, 15)] * 8, 'p')
    blob(c, 28, [(19, 23)] * 8, 'p')
    for y in range(28, 36):
        c.put(11, y, 'n'); c.put(19, y, 'n')
    c.span(31, 11, 15, 'P'); c.span(31, 19, 23, 'P')
    c.span(36, 9, 15, 'n'); c.span(36, 19, 25, 'n')
    c.span(35, 9, 15, 'p'); c.span(35, 19, 25, 'p')
    # torso, broad and armoured
    blob(c, 12, [(10, 24), (9, 25), (9, 25), (9, 25), (9, 25), (10, 24), (10, 24), (11, 23),
                 (11, 23), (10, 24), (10, 24), (10, 24), (11, 23), (11, 23), (11, 23), (11, 23)], 'P')
    for y in range(12, 28):
        c.put(10 if y < 22 else 11, y, 'p')
    c.span(21, 10, 24, 'n')
    # geometric runes etched on the chest
    line(c, [(17, 14), (16, 15), (18, 15), (15, 16), (19, 16), (16, 17), (18, 17), (17, 18), (17, 16)], 'L')
    line(c, [(13, 23), (14, 24), (15, 25), (19, 23), (20, 24), (21, 25)], 'L')
    # pauldrons, square-cut
    blob(c, 10, [(5, 11), (4, 12), (4, 12), (4, 12), (5, 11)], 'P')
    blob(c, 10, [(23, 29), (22, 30), (22, 30), (22, 30), (23, 29)], 'P')
    c.span(14, 4, 12, 'n'); c.span(14, 22, 30, 'n')
    # far arm down
    blob(c, 15, [(5, 8)] * 8, 'p')
    blob(c, 23, [(5, 8), (5, 8)], 'n')
    # helm: tall, faceless but for a glowing slit
    blob(c, 3, [(13, 18), (12, 19), (12, 19), (12, 19), (12, 19), (12, 19), (12, 19), (13, 18)], 'P')
    for y in range(3, 11):
        c.put(12 if 3 < y < 10 else 13, y, 'p')
    c.span(6, 14, 19, 'n'); c.span(6, 16, 18, 'E')
    c.span(11, 13, 18, 'n')
    # near arm raising the great hammer
    blob(c, 15, [(26, 29), (27, 30), (27, 30), (28, 31)], 'P')
    blob(c, 19, [(29, 32), (29, 32)], 'n')
    for y in range(3, 26):
        c.put(31, y, 'g')
    # the maul's head: a heavy iron block, banded, one face glowing
    blob(c, 1, [(27, 35), (26, 36), (26, 36), (26, 36), (26, 36), (26, 36), (26, 36), (27, 35)], 'H')
    for y in range(1, 9):
        c.put(26 if 1 < y < 8 else 27, y, 'h'); c.put(36 if 1 < y < 8 else 35, y, 'h')
    c.span(3, 26, 36, 'n'); c.span(6, 26, 36, 'n')
    c.span(8, 27, 35, 'h')
    line(c, [(37, 4), (37, 5)], 'L')                                 # the striking face
    c.put(31, 4, 'L'); c.put(31, 5, 'L')
    for x, y in [(2, 6), (37, 12), (3, 28), (36, 30), (6, 2)]:
        c.put(x, y, 'w')


# ================================================================ the Custodian

# The Hollow Custodian: keeper of the ruined shrine west of the Reach's road.
# An empty suit of grey ceremonial armour, grey dust leaking from its seams,
# a long hood and nothing inside but two violet lights; it carries the
# portal key's frame, a great ring of black metal, on its back, and a
# lantern-headed staff whose light has gone the colour of the void.
@sprite('hollow_custodian', (48, 48), 28, {'E': 'G', 'O': 'X', 'w': 'x'}, {
    'A': (176, 170, 180), 'a': (126, 120, 132), 'n': (74, 70, 82),
    'R': (88, 80, 100), 'r': (56, 50, 66),
    'M': (40, 36, 48), 'm': (78, 72, 92),
    'g': (70, 56, 44), 'Y': (200, 170, 96),
    'O': (170, 80, 220), 'U': (230, 220, 210), 'u': (160, 150, 140),
    'E': (200, 120, 255), 'G': (250, 220, 255),
    'w': (180, 174, 186), 'x': (230, 226, 236),
})
def hollow_custodian(c):
    # the ring on its back: black metal, humming
    for y in range(4, 36):
        for x in range(2, 30):
            d = ((x - 15.5) ** 2 + (y - 19.5) ** 2) ** 0.5
            if 12.5 <= d < 15.5:
                c.put(x, y, 'M' if d < 14.5 else 'm')
    for x, y in [(15, 4), (3, 19), (15, 35), (27, 19)]:
        c.put(x, y, 'O')
    # long robe over the legs, ragged hem
    robe = [(14, 29), (13, 30), (13, 30), (13, 30), (12, 31), (12, 31), (12, 31), (11, 32),
            (11, 32), (11, 32), (10, 33), (10, 33), (10, 33), (10, 33)]
    blob(c, 30, robe, 'R')
    for i, (x0, x1) in enumerate(robe):
        c.put(x0, 30 + i, 'r'); c.put(x0 + 1, 30 + i, 'r')
    for x in range(10, 34, 3):
        c.put(x, 44, 'r'); c.put(x + 1, 45, 'r')
    # armour: breastplate and skirt of plates
    blob(c, 15, [(15, 28), (14, 29), (14, 29), (14, 29), (14, 29), (15, 28), (15, 28), (15, 28),
                 (15, 28), (16, 27), (15, 28), (14, 29), (14, 29), (14, 29), (14, 29)], 'A')
    for y in range(15, 30):
        c.put(14 if 15 < y < 20 or y > 25 else 15, y, 'a')
    c.span(24, 15, 28, 'n')
    for x in range(15, 29, 3):
        for y in range(25, 30):
            c.put(x, y, 'a')
    # a cracked sun emblem, and grey dust leaking from the seams
    blob(c, 17, [(20, 22), (19, 23), (19, 23), (20, 22)], 'Y')
    line(c, [(21, 16), (18, 18), (24, 18), (21, 21)], 'Y')
    c.put(21, 18, 'n'); c.put(22, 19, 'n')
    for x, y in [(16, 24), (16, 25), (15, 26), (27, 24), (28, 25), (28, 27)]:
        c.put(x, y, 'u')
    # pauldrons
    blob(c, 12, [(10, 16), (9, 17), (9, 17), (9, 17), (10, 16)], 'A')
    blob(c, 12, [(27, 33), (26, 34), (26, 34), (26, 34), (27, 33)], 'A')
    c.span(16, 9, 17, 'n'); c.span(16, 26, 34, 'n')
    # far arm, a gauntlet open at the side, dust trickling out
    blob(c, 17, [(10, 13)] * 8, 'a')
    blob(c, 25, [(10, 13), (10, 13)], 'n')
    line(c, [(11, 27), (12, 28), (11, 30), (12, 32)], 'u')
    # the hood: long and empty, two violet lights in the dark
    blob(c, 3, [(19, 24), (18, 25), (17, 26), (17, 27), (17, 27), (17, 27), (17, 27), (17, 27),
                (17, 27), (18, 27), (18, 26), (19, 26)], 'R')
    for y in range(4, 15):
        c.put(17 if 4 < y < 13 else 18, y, 'r')
    blob(c, 6, [(20, 26), (19, 26), (19, 26), (19, 26), (20, 26), (21, 25)], 'M')
    c.put(21, 8, 'E'); c.put(24, 8, 'E')
    c.span(14, 19, 26, 'a')                                         # gorget
    # near arm holding the lantern-staff
    blob(c, 17, [(30, 33), (31, 34), (31, 34), (32, 35)], 'a')
    blob(c, 21, [(33, 37), (33, 37), (34, 37)], 'A')
    for y in range(9, 47):
        c.put(38, y, 'g')
    # the lantern at its head, burning void-violet
    blob(c, 2, [(36, 40), (35, 41), (35, 41), (35, 41), (35, 41), (36, 40)], 'n')
    blob(c, 3, [(37, 39), (36, 40), (36, 40), (37, 39)], 'O')
    c.put(38, 4, 'E')
    c.span(1, 37, 39, 'n'); c.put(38, 0, 'n'); c.span(8, 37, 39, 'n')
    # drifting dust
    for x, y in [(6, 42), (4, 38), (44, 30), (43, 40), (8, 46), (34, 44), (45, 12), (30, 2)]:
        c.put(x, y, 'w')


# ================================================================ hunts

# Oathbreaker: a knight of Nordveil who swore to seal the Maw and was swallowed
# by it. Cracked frost plate gone grey, a torn blue tabard, a broken oath-chain
# hanging from his wrist, and a longsword snapped halfway, still raised.
# Pink light where his eyes should be.
@sprite('oathbreaker', (40, 40), 22, {'E': 'G', 'w': 'x'}, {
    'P': (150, 160, 178), 'p': (98, 106, 126), 'n': (56, 60, 78),
    'T': (64, 96, 150), 't': (38, 58, 100),
    'S': (210, 220, 236), 's': (130, 140, 162), 'g': (70, 52, 44), 'Y': (198, 168, 92),
    'C': (120, 116, 110), 'c': (80, 76, 72),
    'E': (255, 120, 200), 'G': (255, 220, 245),
    'w': (255, 140, 210), 'x': (255, 220, 240),
})
def oathbreaker(c):
    # legs, one forward in a fighting stance
    blob(c, 27, [(11, 15), (11, 15), (10, 14), (10, 14), (9, 13), (9, 13), (8, 12), (8, 12), (8, 12)], 'p')
    blob(c, 27, [(19, 23), (20, 24), (20, 24), (21, 25), (21, 25), (22, 26), (22, 26), (22, 26), (22, 26)], 'P')
    c.span(30, 10, 14, 'P'); c.span(30, 20, 24, 's')
    c.span(36, 6, 12, 'n'); c.span(36, 22, 28, 'n')
    # torso with the torn tabard over it
    blob(c, 12, [(11, 23), (10, 24), (10, 24), (10, 24), (10, 24), (11, 23), (11, 23), (11, 23),
                 (11, 23), (11, 23), (11, 23), (10, 24), (10, 24), (11, 23), (12, 22)], 'P')
    for y in range(12, 27):
        c.put(11 if y < 22 else 10, y, 'p')
    blob(c, 15, [(14, 20)] * 13, 'T')
    for y in range(15, 28):
        c.put(14, y, 't')
    line(c, [(15, 28), (17, 29), (19, 28), (20, 29), (16, 30)], 't')     # torn hem
    line(c, [(17, 17), (16, 18), (17, 18), (18, 18), (17, 19), (17, 20)], 'S')  # Nordveil's star, cracked
    line(c, [(18, 20), (19, 22), (18, 23)], 'n')
    c.span(22, 10, 24, 'g'); c.put(17, 22, 'Y')                       # belt
    # pauldrons, one cracked
    blob(c, 10, [(6, 12), (5, 13), (5, 13), (6, 12)], 'P')
    blob(c, 10, [(22, 28), (21, 29), (21, 29), (22, 28)], 'P')
    c.span(13, 5, 13, 'n'); c.span(13, 21, 29, 'n')
    line(c, [(8, 10), (9, 11), (8, 12)], 'n')
    # far arm with the broken oath-chain hanging from the wrist
    blob(c, 14, [(6, 9)] * 8, 'p')
    blob(c, 22, [(6, 9), (6, 9)], 'n')
    line(c, [(7, 24), (6, 25), (7, 26), (6, 27), (7, 28), (6, 29), (5, 31)], 'C')
    line(c, [(7, 25), (6, 26), (6, 28)], 'c')
    # helm: a Nordveil crest, broken off; a visor glowing pink
    blob(c, 2, [(14, 20), (13, 21), (13, 21), (13, 21), (13, 21), (13, 21), (13, 21), (14, 20)], 'P')
    for y in range(2, 10):
        c.put(13 if 2 < y < 9 else 14, y, 'p')
    c.span(5, 15, 21, 'n'); c.put(18, 5, 'E'); c.put(20, 5, 'E')
    c.span(10, 14, 20, 'n')
    line(c, [(16, 1), (17, 0), (18, 1)], 's')                        # crest stub
    # near arm raising the snapped sword
    blob(c, 14, [(25, 28), (26, 29), (27, 30)], 'P')
    blob(c, 11, [(28, 31), (28, 31), (28, 31)], 'p')
    c.span(10, 27, 32, 'Y')                                          # crossguard
    c.put(29, 11, 'g'); c.put(30, 11, 'g')
    for y in range(2, 10):
        c.put(29, y, 'S'); c.put(30, y, 's')
    line(c, [(29, 1), (30, 2)], 's')                                 # the jagged break
    line(c, [(33, 4), (34, 6), (35, 3)], 'S')                        # a falling shard
    for x, y in [(3, 6), (36, 16), (2, 36), (37, 30), (24, 1)]:
        c.put(x, y, 'w')


# Grave Robber: a hunched ghoul of a thief in a tattered grey cloak, a shovel
# over one shoulder and a lantern held out in front, a string of stolen
# lockets around his neck, a grin full of crooked teeth.
@sprite('grave_robber', (40, 40), 22, {'E': 'G', 'L': 'l', 'w': 'x'}, dict(**{
    'C': (120, 112, 104), 'c': (78, 72, 68), 'n': (46, 42, 42),
    'F': (170, 178, 150), 'f': (112, 120, 98),
    'g': (100, 72, 46), 'H': (150, 154, 162), 'h': (96, 98, 108),
    'Y': (212, 180, 90), 'y': (150, 116, 50),
    'L': (255, 200, 110), 'l': (255, 240, 190),
    'T': (230, 220, 180),
    'E': (220, 150, 255), 'G': (255, 230, 255),
    'w': (150, 140, 120), 'x': (200, 190, 170),
}))
def grave_robber(c):
    # shovel slung behind over the far shoulder
    line(c, [(4, 6), (5, 7), (6, 8), (7, 9), (8, 10), (9, 11), (10, 12), (11, 13), (12, 14)], 'g')
    blob(c, 0, [(2, 2), (1, 3), (0, 4), (0, 5), (1, 6), (2, 6), (3, 6)], 'H')
    line(c, [(0, 3), (0, 4), (1, 5), (2, 6)], 'h')
    c.put(4, 5, 'h')
    # cloaked hunched body, cloak dragging behind
    cloak = [(14, 22), (12, 24), (11, 25), (10, 26), (9, 26), (9, 26), (8, 26), (8, 26), (7, 26),
             (7, 26), (6, 25), (6, 25), (5, 25), (5, 24), (4, 24), (4, 23), (3, 23), (3, 22)]
    blob(c, 14, cloak, 'C')
    for i, (x0, x1) in enumerate(cloak):
        c.put(x0, 14 + i, 'c'); c.put(x0 + 1, 14 + i, 'c')
    for x in range(3, 22, 3):
        c.put(x, 32, 'c'); c.put(x + 1, 33, 'c')
    # legs under the hem, bent
    blob(c, 31, [(15, 18), (15, 18), (14, 17), (14, 17), (13, 17)], 'n')
    blob(c, 31, [(21, 24), (22, 25), (22, 25), (23, 26), (23, 27)], 'n')
    c.span(36, 12, 17, 'c'); c.span(36, 22, 28, 'c')
    # head pushed forward under a deep hood, gaunt face, grin
    blob(c, 8, [(18, 25), (17, 27), (16, 28), (16, 29), (16, 29), (16, 29), (17, 29), (18, 28)], 'C')
    for y in range(9, 16):
        c.put(16 if y < 15 else 17, y, 'c')
    blob(c, 10, [(22, 28), (21, 29), (21, 29), (22, 28), (23, 27)], 'F')
    c.put(23, 11, 'E'); c.put(26, 11, 'E')
    c.span(13, 22, 28, 'n')
    for x in (23, 25, 27):
        c.put(x, 13, 'T')
    c.put(29, 12, 'f')                                              # nose
    # the string of stolen lockets
    line(c, [(19, 17), (20, 18), (22, 19), (24, 19), (26, 18)], 'y')
    for x, y in [(20, 19), (23, 20), (25, 20)]:
        c.put(x, y, 'Y')
    # the near arm holds the lantern out ahead
    blob(c, 18, [(26, 29), (27, 30), (28, 32), (30, 33)], 'C')
    blob(c, 20, [(33, 34), (33, 34)], 'F')
    line(c, [(34, 22), (34, 23)], 'n')
    blob(c, 24, [(32, 36), (32, 36), (33, 35), (33, 35), (32, 36)], 'n')
    blob(c, 25, [(33, 35), (33, 35), (33, 35)], 'L')
    c.put(34, 26, 'l')
    for x, y in [(37, 30), (2, 35), (30, 3), (36, 14), (10, 3)]:
        c.put(x, y, 'w')


if __name__ == '__main__':
    build(SPRITES)
