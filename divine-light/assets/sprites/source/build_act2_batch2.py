"""Hand-placed battle sprites for Act II's mini-bosses, the Ice Knight and the
Act II side-quest hunts (Milestone 33, batch 2), replacing the recolor
stand-ins from build_act2_enemies.py.

Sizes follow the enemy's role: the three mini-bosses are 48x48 like Act I's
escape wardens, the Ice Knight (summoned two at a time beside the Frozen
Sovereign) stays a 24x32 regular, and the four hunts, fought alone, are 40x40.
Two-frame idle sheets facing right, drawn with build_act1_bosses.py's canvas:
spans and pixels, then an automatic outline; wisp characters ('w', 'x') float
free with no outline.

Usage: python build_act2_batch2.py <out_dir> [preview.png]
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


SKIN = {'F': (212, 168, 128), 'f': (156, 112, 84)}

# ================================================================ mini-bosses

# The Frost Warden: an elite knight of the Citadel in pale frost plate, ice
# crystals grown out of his pauldrons, a crest of icicles, a tattered winter
# cape and a great halberd crusted with ice. He freezes a hero solid.
@sprite('frost_warden', (48, 48), 30, {'E': 'G', 'w': 'x', 'V': 'X'}, {
    'P': (214, 230, 244), 'p': (140, 168, 202), 'o': (78, 100, 140), 'n': (46, 60, 92),
    'I': (190, 244, 255), 'i': (110, 190, 236),
    'C': (64, 96, 146), 'c': (38, 58, 100),
    'S': (226, 240, 255), 's': (140, 176, 214), 'g': (78, 62, 72),
    'E': (110, 220, 255), 'G': (230, 255, 255),
    'w': (170, 220, 255), 'x': (250, 255, 255),
})
def frost_warden(c):
    # tattered cape behind, flaring out to the left
    for y in range(14, 44):
        left = 14 - (y - 14) // 3
        c.span(y, left, 20, 'C')
        c.put(left, y, 'c'); c.put(left + 1, y, 'c')
    for x, d in [(5, 2), (7, 1), (9, 3), (11, 1), (13, 2)]:
        for k in range(d):
            c.put(x, 44 + k, 'c')
    # the halberd, planted upright in the front hand
    for y in range(3, 47):
        c.put(37, y, 'g')
    line(c, [(37, 0), (37, 1), (37, 2)], 'S')                    # top spike
    blob(c, 5, [(38, 40), (38, 41), (38, 42), (38, 43), (38, 43), (38, 43), (38, 42), (38, 41), (38, 40)], 'S')
    for y in range(5, 14):
        c.put(38, y, 's')
    line(c, [(43, 8), (43, 9), (43, 10), (42, 6), (42, 12)], 'I')  # frost on the edge
    c.span(8, 34, 36, 's'); c.span(9, 35, 36, 's')                 # back spike
    c.put(36, 14, 'o'); c.put(38, 14, 'o')                         # collar of the head
    # legs: greaves and heavy sabatons
    blob(c, 35, [(16, 21)] * 9, 'p')
    blob(c, 35, [(25, 30)] * 9, 'p')
    for y in range(35, 44):
        c.put(16, y, 'o'); c.put(25, y, 'o'); c.put(21, y, 'P'); c.put(30, y, 'P')
    c.span(38, 16, 21, 'I'); c.span(38, 25, 30, 'I')               # knee guards
    c.span(44, 14, 21, 'o'); c.span(45, 14, 21, 'n')
    c.span(44, 25, 32, 'o'); c.span(45, 25, 32, 'n')
    # torso: breastplate, waist, a skirt of plates
    blob(c, 16, [(15, 31), (15, 31), (15, 31), (15, 31), (15, 31), (16, 30), (16, 30), (16, 30),
                 (17, 29), (17, 29), (17, 29), (17, 29)], 'p')
    for y in range(16, 26):
        c.span(y, 25, 29, 'P')
    for y in range(16, 28):
        c.put(16 if y < 21 else 17, y, 'o')
    blob(c, 28, [(15, 31), (15, 31), (14, 32), (14, 32), (14, 32), (15, 31), (16, 30)], 'o')
    for x in range(16, 31, 3):
        for y in range(28, 34):
            c.put(x, y, 'n')
    c.span(28, 15, 31, 'p')
    # a snowflake rune on the chest, cracked through with violet
    line(c, [(23, 18), (23, 19), (23, 21), (23, 22), (21, 20), (22, 20), (24, 20), (25, 20),
             (21, 18), (25, 18), (21, 22), (25, 22)], 'E')
    c.put(23, 20, 'V'); c.put(22, 23, 'V'); c.put(21, 24, 'v'); c.put(20, 26, 'v')
    # pauldrons with ice crystals growing out of them
    blob(c, 13, [(10, 17), (9, 18), (9, 18), (9, 18), (10, 17), (11, 16)], 'P')
    blob(c, 13, [(28, 35), (27, 36), (27, 36), (27, 36), (28, 35), (29, 34)], 'P')
    c.span(16, 9, 18, 'p'); c.span(16, 27, 36, 'p')
    for x, top in [(10, 9), (12, 7), (14, 10), (29, 9), (31, 6), (33, 8), (35, 10)]:
        for y in range(top, 13):
            c.put(x, y, 'I')
        c.put(x, 12, 'i')
    # back arm, gauntlet at the hip
    blob(c, 19, [(11, 14), (11, 14), (11, 14), (11, 14), (11, 14), (11, 14), (10, 14), (10, 14), (10, 14)], 'o')
    # front arm down to the halberd
    blob(c, 19, [(31, 35), (32, 35), (32, 35), (32, 36), (33, 36)], 'p')
    blob(c, 23, [(35, 39), (35, 39), (35, 39), (36, 38)], 'o')
    c.span(23, 35, 39, 'p')
    # helm: tall, close-faced, a visor slit glowing cold, a crest of icicles
    blob(c, 3, [(20, 26), (19, 27), (19, 28), (19, 28), (19, 28), (19, 28), (19, 28), (19, 28),
                (20, 28), (20, 27), (21, 26)], 'p')
    c.span(3, 20, 26, 'P'); c.span(4, 19, 27, 'P')
    for y in range(4, 13):
        c.put(19 if y < 11 else 20, y, 'o')
    c.span(7, 22, 28, 'K')
    c.put(25, 7, 'E'); c.put(27, 7, 'E')
    for y in (9, 10):
        c.put(25, y, 'o'); c.put(27, y, 'o')                       # breaths
    c.span(13, 20, 27, 'o')                                         # gorget
    for x, top in [(20, 1), (22, 0), (24, 0), (26, 1)]:
        for y in range(top, 3):
            c.put(x, y, 'I')
    for x, y in [(4, 20), (2, 30), (8, 40), (44, 18), (42, 30), (45, 38), (34, 3), (6, 10)]:
        c.put(x, y, 'w')


# The Blazing Sentinel: a temple guardian in bronze desert armor fused with a
# fire elemental. Below the waist it is a column of flame; fire bursts from
# its helm; one hand swings a burning khopesh, the other holds up a fireball.
@sprite('blazing_sentinel', (48, 48), None, {'E': 'G', 'O': 'Y', 'Y': 'O', 'w': 'x'}, {
    'B': (222, 172, 88), 'b': (158, 108, 48), 'n': (96, 60, 30),
    'H': (84, 36, 28), 'h': (48, 20, 20),
    'R': (196, 52, 22), 'O': (255, 132, 32), 'Y': (255, 222, 96),
    'S': (255, 214, 140), 's': (206, 112, 44),
    'E': (255, 246, 170), 'G': (255, 255, 236),
    'w': (255, 140, 40), 'x': (255, 226, 120),
})
def blazing_sentinel(c):
    # a column of flame for legs, ragged tongues licking down
    flame = [(15, 31), (15, 31), (16, 31), (16, 30), (16, 30), (17, 30), (17, 29), (17, 29),
             (18, 29), (18, 28), (19, 28), (19, 27), (20, 27), (20, 26), (21, 26), (21, 25)]
    blob(c, 30, flame, 'R')
    blob(c, 30, [(x0 + 2, x1 - 2) for x0, x1 in flame[:13]], 'O')
    blob(c, 30, [(x0 + 5, x1 - 5) for x0, x1 in flame[:9]], 'Y')
    for i, (x0, x1) in enumerate(flame):
        if i % 3 == 1:
            c.put(x0 - 1, 30 + i, 'R'); c.put(x0 - 2, 29 + i, 'R')
        if i % 3 == 2:
            c.put(x1 + 1, 30 + i, 'R'); c.put(x1 + 2, 29 + i, 'R')
    for x, y in [(19, 46), (23, 47), (25, 46)]:
        c.put(x, y, 'R')
    # torso: bronze breastplate over a charred body
    blob(c, 13, [(16, 30), (15, 31), (15, 31), (15, 31), (15, 31), (15, 31), (16, 30), (16, 30),
                 (16, 30), (17, 29), (17, 29), (17, 29), (16, 30), (15, 31), (15, 31), (15, 31),
                 (16, 30)], 'B')
    for y in range(13, 30):
        c.put(16 if y < 19 else 17, y, 'b')
        c.put(30 if y < 19 else 29, y, 'n')
    c.span(20, 17, 29, 'b')                  # the plates' seam
    line(c, [(21, 21), (22, 22), (23, 22), (24, 23), (25, 24), (22, 24), (26, 21), (27, 22),
             (19, 23), (20, 24)], 'R')       # fire showing through cracks in the bronze
    c.put(22, 23, 'O'); c.put(26, 22, 'O')
    c.span(26, 15, 31, 'n'); c.span(27, 15, 31, 'b')   # belt
    # a sun disc on the breastplate
    blob(c, 14, [(22, 24), (21, 25), (21, 25), (22, 24)], 'O')
    c.put(23, 15, 'Y'); c.put(23, 16, 'Y')
    # shoulder guards
    blob(c, 11, [(12, 17), (11, 18), (11, 18), (12, 17)], 'B')
    blob(c, 11, [(29, 34), (28, 35), (28, 35), (29, 34)], 'B')
    c.span(14, 11, 18, 'b'); c.span(14, 28, 35, 'b')
    # helm with a neck guard; fire bursts from the crown
    blob(c, 2, [(20, 26), (19, 27), (19, 27), (19, 27), (18, 27), (18, 27), (18, 27), (18, 27),
                (18, 26), (19, 26)], 'B')
    c.span(2, 20, 26, 'S')
    for y in range(3, 12):
        c.put(18 if y > 5 else 19, y, 'b')
    blob(c, 5, [(22, 27), (22, 27), (22, 27), (23, 26)], 'h')   # the face: dark, burning eyes
    c.put(24, 6, 'E'); c.put(26, 6, 'E')
    c.put(25, 8, 'R')
    blob(c, 0, [(21, 22), (20, 25)], 'O')
    line(c, [(22, 0), (24, 1)], 'Y')
    for x, y in [(19, 0), (26, 0), (25, -1)]:
        c.put(x, max(y, 0), 'R')
    # back arm raised, a fireball in the palm
    blob(c, 8, [(10, 13), (9, 13), (9, 12), (9, 12), (9, 12)], 'H')
    blob(c, 2, [(8, 11), (6, 13), (6, 13), (6, 13), (6, 13), (8, 11)], 'R')
    blob(c, 3, [(8, 11), (7, 12), (7, 12), (8, 11)], 'O')
    c.put(9, 4, 'Y'); c.put(10, 4, 'Y'); c.put(9, 5, 'Y')
    # front arm out, swinging a burning khopesh
    blob(c, 15, [(31, 35), (32, 36), (33, 37), (34, 38)], 'H')
    blob(c, 17, [(37, 40), (37, 41), (37, 41)], 'B')
    for y in range(12, 18):
        c.put(41, y, 'n')                    # the grip, held upright
    c.span(12, 39, 43, 'b')                  # guard
    # the khopesh: a straight neck, then a great crescent hooking forward
    blob(c, 2, [(43, 45), (42, 46), (41, 47), (41, 47), (41, 47), (41, 43), (41, 43), (41, 42), (41, 42)], 's')
    c.span(2, 43, 45, 'S'); c.span(3, 42, 46, 'S'); c.span(4, 46, 47, 'S'); c.span(5, 46, 47, 'S')
    c.put(46, 6, 'S'); c.put(47, 7, 'S'); c.put(46, 7, 's')
    for y in range(4, 11):
        c.put(41, y, 'S')
    for x, y in [(42, 0), (44, 1), (46, 1), (39, 4), (39, 7), (40, 9), (47, 0)]:
        c.put(x, y, 'O')
    for x, y in [(4, 14), (2, 24), (7, 34), (40, 28), (44, 36), (35, 44), (12, 46), (36, 4)]:
        c.put(x, y, 'w')


# The Admiral's First Mate: a drowned duelist, lean and fast, lunging with a
# rapier; a red bandana, a long sea-coat with gold epaulettes, and lightning
# crackling from the raised off hand. He often acts before Silas.
@sprite('first_mate', (48, 48), 28, {'E': 'G', 'L': 'Z'}, {
    'C': (44, 66, 104), 'c': (26, 40, 68), 'A': (226, 186, 84), 'a': (150, 112, 50),
    'T': (204, 210, 200), 'F': (152, 190, 172), 'f': (98, 132, 122),
    'R': (150, 38, 42), 'r': (92, 22, 30), 'n': (42, 32, 32), 'm': (70, 56, 50),
    'S': (226, 232, 240), 's': (130, 140, 158), 'k': (52, 116, 74),
    'E': (140, 255, 220), 'G': (230, 255, 248),
    'L': (255, 236, 110), 'Z': (255, 255, 230),
})
def first_mate(c):
    # coat tails flaring out behind the lunge
    for y in range(26, 42):
        left = 15 - (y - 26) * 2 // 3
        c.span(y, left, 18, 'C')
        c.put(left, y, 'c'); c.put(left + 1, y, 'c')
    c.span(41, 5, 11, 'c')
    line(c, [(9, 34), (10, 36), (11, 38), (12, 40)], 'k')        # kelp caught in the hem
    # back leg stretched out behind, front leg bent forward
    for i, y in enumerate(range(32, 46)):
        x = 18 - i * 5 // 7
        c.span(y, x, x + 3, 'm')
        c.put(x, y, 'n')
    c.span(45, 6, 10, 'n'); c.span(44, 7, 10, 'n')
    blob(c, 32, [(24, 29), (25, 30), (26, 31), (27, 32), (28, 33), (28, 33), (28, 33), (28, 32),
                 (28, 32), (28, 32), (28, 32), (28, 32)], 'm')
    blob(c, 42, [(27, 34), (27, 35), (27, 35), (28, 35)], 'n')    # boot
    c.span(42, 27, 34, 'm')
    # torso leaning into the lunge: coat, shirt, sash
    blob(c, 15, [(20, 28), (19, 29), (19, 29), (19, 30), (19, 30), (19, 30), (18, 30), (18, 30),
                 (18, 30), (18, 30), (18, 30), (18, 29), (18, 29), (18, 29), (19, 29), (19, 28),
                 (19, 28)], 'C')
    for y in range(16, 28):
        c.span(y, 25, 27, 'T')
    for y in range(15, 32):
        c.put(19 if y < 21 else 18, y, 'c')
    c.span(28, 18, 29, 'R'); c.span(29, 18, 29, 'r')
    c.put(17, 29, 'R'); c.put(16, 30, 'R'); c.put(15, 31, 'r')    # sash tail
    for y in (18, 21, 24):
        c.put(28, y, 'A')                                          # brass buttons
    # gold epaulette on the front shoulder
    blob(c, 14, [(26, 31), (25, 32), (26, 31)], 'A')
    for x in range(26, 32, 2):
        c.put(x, 17, 'a')
    # head: drowned pallor, red bandana knotted, tails streaming back
    blob(c, 6, [(23, 28), (22, 30), (22, 31), (22, 31), (22, 31), (23, 31), (23, 30), (24, 29), (25, 28)], 'F')
    c.put(31, 10, 'f'); c.put(30, 12, 'f'); c.span(13, 26, 29, 'f')   # jaw, nose shadow
    c.put(29, 9, 'E'); c.put(30, 12, 'n')
    c.span(13, 27, 28, 'n')                                        # a thin grin
    blob(c, 4, [(22, 29), (21, 31), (21, 31)], 'R')
    c.span(6, 21, 31, 'r')
    for i, (x, y) in enumerate([(20, 6), (19, 7), (18, 7), (17, 8), (16, 8), (15, 9), (14, 9)]):
        c.put(x, y, 'R'); c.put(x, y + 1, 'r' if i % 2 else 'R')
    c.span(9, 21, 23, 'n'); c.span(10, 21, 22, 'n'); c.put(21, 11, 'n')   # hair at the nape
    # front arm thrust out, the rapier aimed at the party
    blob(c, 17, [(29, 34), (30, 36), (31, 37)], 'C')
    c.span(19, 33, 37, 'c')
    blob(c, 17, [(37, 39), (37, 39), (37, 39)], 'F')
    c.span(16, 37, 40, 'A'); c.put(40, 17, 'A'); c.put(40, 18, 'a')     # cup hilt
    for x in range(41, 48):
        c.put(x, 17 - (x - 41) // 4, 'S')
        if x < 46:
            c.put(x, 18 - (x - 41) // 4, 's')
    # back arm raised, lightning crackling in the hand
    blob(c, 11, [(16, 20), (15, 19), (14, 18), (13, 17), (12, 16)], 'C')
    blob(c, 8, [(11, 13), (10, 13), (10, 13)], 'F')
    line(c, [(11, 7), (12, 6), (12, 5), (11, 4), (11, 3), (12, 2), (13, 1),
             (9, 7), (8, 6), (8, 5), (7, 4), (8, 3), (13, 8), (15, 7), (16, 6)], 'L')
    line(c, [(12, 4), (7, 5), (14, 7)], 'Z')
    for x, y in [(4, 22), (6, 16), (40, 30), (44, 26), (38, 40), (3, 44)]:
        c.put(x, y, 'E' if (x + y) % 2 else 'L')


# ================================================================ the Ice Knight

# The Ice Knight: one of the Frozen Sovereign's summoned knights, armor of
# living ice, a crest of icicles and a long ice blade held in both hands.
@sprite('ice_knight', (24, 32), 19, {'E': 'G', 'w': 'x'}, {
    'I': (214, 244, 255), 'i': (146, 206, 240), 'd': (78, 134, 196), 'n': (44, 72, 122),
    'E': (120, 232, 255), 'G': (240, 255, 255), 'w': (180, 230, 255), 'x': (255, 255, 255),
})
def ice_knight(c):
    # legs, faceted
    blob(c, 21, [(7, 10)] * 8, 'i')
    blob(c, 21, [(13, 16)] * 8, 'i')
    for y in range(21, 29):
        c.put(7, y, 'd'); c.put(13, y, 'd'); c.put(10, y, 'I'); c.put(16, y, 'I')
    c.span(29, 5, 10, 'n'); c.span(29, 13, 18, 'n')
    c.span(24, 7, 10, 'I'); c.span(24, 13, 16, 'I')
    # torso
    blob(c, 11, [(6, 17), (6, 17), (7, 16), (7, 16), (7, 16), (7, 16), (7, 16), (8, 15), (8, 15),
                 (7, 16)], 'i')
    for y in range(11, 21):
        c.put(7 if y < 18 else 8, y, 'd')
        c.span(y, 13, 15, 'I') if y < 16 else None
    c.put(11, 13, 'd'); c.put(12, 14, 'd'); c.put(11, 15, 'd'); c.put(12, 16, 'd')   # facets
    c.span(20, 7, 16, 'n')
    # shoulders, sharp
    blob(c, 10, [(4, 8), (4, 7), (5, 6)], 'I')
    blob(c, 10, [(15, 19), (16, 19), (17, 18)], 'I')
    c.put(4, 9, 'I'); c.put(19, 9, 'I')
    # helm with a crest of icicles and glowing eyes
    blob(c, 3, [(9, 14), (8, 15), (8, 15), (8, 15), (8, 15), (9, 15), (10, 14)], 'i')
    c.span(3, 9, 14, 'I')
    c.span(6, 10, 15, 'n'); c.put(12, 6, 'E'); c.put(14, 6, 'E')
    line(c, [(9, 2), (11, 1), (11, 2), (13, 0), (13, 1), (13, 2), (15, 2)], 'I')
    # arms forward to a two-handed grip, the blade raised up and ahead
    blob(c, 12, [(16, 18), (16, 19), (17, 19), (17, 19)], 'i')
    c.span(15, 11, 17, 'd'); c.span(16, 12, 17, 'd')               # the far arm across to the grip
    c.span(15, 18, 20, 'n'); c.span(16, 18, 20, 'n')                # hands on the grip
    c.put(19, 17, 'n')
    for y in range(1, 14):
        c.put(19, y, 'I'); c.put(20, y, 'i')                        # the ice blade, upright
    c.put(19, 0, 'I')
    c.span(14, 17, 22, 'd')                                        # crossguard
    for x, y in [(2, 22), (21, 22), (3, 4), (20, 26), (1, 14)]:
        c.put(x, y, 'w')


# ================================================================ the hunts

# The Marauder Chief: the dune raiders' leader, broad and bearded in a crimson
# headwrap with a gold band, a heavy scimitar at the ready, and the Sun Disc
# he stole hanging from his belt.
@sprite('marauder_chief', (40, 40), 24, {'E': 'G'}, dict(SKIN, **{
    'R': (176, 38, 44), 'r': (110, 22, 34), 'A': (232, 192, 80), 'a': (164, 122, 48),
    'L': (120, 72, 40), 'l': (78, 46, 28), 'T': (210, 192, 150), 't': (150, 130, 96),
    'n': (52, 38, 32), 'S': (220, 224, 234), 's': (130, 136, 152),
    'E': (255, 214, 90), 'G': (255, 248, 190),
}))
def marauder_chief(c):
    # baggy trousers in a wide stance, boots
    blob(c, 27, [(11, 18), (10, 18), (10, 17), (9, 17), (9, 16), (8, 16), (8, 15), (8, 15), (8, 14), (8, 13)], 'T')
    blob(c, 27, [(21, 28), (21, 29), (22, 29), (22, 30), (23, 30), (23, 31), (24, 31), (24, 31), (25, 31), (25, 31)], 'T')
    for y in range(27, 37):
        c.put(max(8, 11 - (y - 27) // 2), y, 't'); c.put(min(25, 21 + (y - 27) // 2), y, 't')
    c.span(37, 6, 14, 'n'); c.span(38, 5, 14, 'n')
    c.span(37, 25, 33, 'n'); c.span(38, 25, 34, 'n')
    # broad torso: bare chest under an open leather vest
    blob(c, 13, [(12, 27), (11, 28), (10, 29), (10, 29), (10, 29), (11, 28), (11, 28), (11, 28),
                 (12, 27), (12, 27), (12, 27), (12, 27)], 'L')
    blob(c, 14, [(17, 23), (17, 23), (17, 23), (17, 22), (18, 22), (18, 22), (18, 22), (18, 22),
                 (18, 22), (18, 22), (19, 21)], 'F')
    c.put(20, 17, 'f'); c.put(19, 19, 'f'); c.put(21, 19, 'f')    # chest and belly shading
    for y in range(13, 25):
        c.put(11 if y < 20 else 12, y, 'l')
    line(c, [(22, 16), (21, 17), (22, 18)], 'r')                  # an old scar
    # red sash and belt; the Sun Disc hangs from it
    c.span(24, 11, 28, 'R'); c.span(25, 11, 28, 'r'); c.span(26, 12, 27, 'n')
    c.put(10, 25, 'R'); c.put(9, 26, 'R'); c.put(8, 27, 'r')
    blob(c, 25, [(17, 21), (16, 22), (16, 22), (16, 22), (17, 21)], 'A')
    c.put(19, 27, 'E'); c.put(18, 27, 'a'); c.put(20, 27, 'a'); c.put(19, 26, 'E'); c.put(19, 28, 'E')
    # head: headwrap with a gold band, a thick beard
    blob(c, 3, [(17, 22), (16, 24), (16, 25), (16, 25)], 'R')
    c.span(6, 16, 25, 'A')
    blob(c, 7, [(17, 25), (17, 26), (17, 26), (17, 26), (17, 25)], 'F')
    c.put(23, 8, 'n'); c.put(22, 7, 'n'); c.put(24, 7, 'n')       # eye under a heavy brow
    c.put(26, 9, 'f')                                              # nose
    blob(c, 10, [(18, 26), (18, 26), (19, 25), (20, 24)], 'n')     # beard
    c.span(11, 22, 24, 'r')                                        # mouth in the beard
    c.put(17, 9, 'A')                                              # gold earring
    c.put(16, 4, 'R'); c.put(15, 5, 'R'); c.put(14, 6, 'r'); c.put(14, 7, 'R'); c.put(13, 8, 'r')   # wrap tail
    # back arm, fist on the hip
    blob(c, 14, [(7, 10), (6, 10), (6, 9), (6, 9), (6, 9), (7, 9), (7, 10), (8, 11), (8, 11)], 'F')
    for y in range(15, 22):
        c.put(6 if y < 19 else 7, y, 'f')
    c.span(14, 7, 10, 'L')
    # front arm forward, gripping a heavy scimitar raised to strike
    blob(c, 14, [(28, 31), (28, 32), (29, 32), (29, 32), (30, 33), (30, 33)], 'F')
    c.span(14, 28, 31, 'L')
    blob(c, 18, [(31, 34), (31, 34), (32, 34)], 'F')
    c.put(32, 17, 'n'); c.put(33, 16, 'n')                         # grip
    c.span(15, 31, 35, 'a')                                        # guard
    blade = [(34, 14), (34, 13), (35, 12), (35, 11), (36, 10), (36, 9), (37, 8), (37, 7),
             (37, 6), (37, 5), (37, 4), (36, 3)]
    for i, (x, y) in enumerate(blade):
        c.put(x - 1, y, 'S'); c.put(x, y, 'S')
        c.put(x + 1, y, 's' if 3 < i < 11 else 'S') if i > 2 else None   # widening toward the tip
    c.put(35, 2, 'S'); c.put(36, 2, 'S'); c.put(35, 1, 'S')        # the point


# Snowmane: a white wolf the size of a horse, a great shaggy mane frosted
# with ice, eyes like cold coals and frost on its breath.
@sprite('snowmane', (40, 40), 24, {'E': 'G', 'w': 'x'}, {
    'U': (248, 250, 255), 'u': (204, 216, 234), 'd': (140, 158, 190), 'n': (80, 94, 128),
    'I': (170, 230, 255), 'M': (40, 34, 50), 'T': (250, 246, 230), 'r': (150, 60, 84),
    'E': (110, 214, 255), 'G': (230, 255, 255), 'w': (190, 230, 255), 'x': (255, 255, 255),
})
def snowmane(c):
    # bushy tail sweeping down and back
    blob(c, 15, [(5, 8), (3, 8), (2, 7), (1, 6), (1, 6), (1, 5), (2, 5), (2, 5), (3, 5)], 'u')
    for y in range(16, 24):
        c.put(1 if y < 21 else 2, y, 'd')
    c.put(4, 15, 'U'); c.put(3, 16, 'U'); c.put(3, 17, 'U')
    # hind legs (the far one darker), lean
    blob(c, 25, [(7, 11), (8, 11), (9, 11), (9, 11), (9, 11), (8, 10), (8, 10), (8, 10), (8, 10), (7, 10), (7, 10)], 'd')
    blob(c, 24, [(10, 15), (11, 15), (12, 15), (13, 15), (13, 15), (12, 14), (12, 14), (12, 14),
                 (12, 14), (12, 14), (11, 14), (11, 15)], 'u')
    for y in range(26, 35):
        c.put(15 if y < 28 else 14, y, 'U')
    # the body: long and lean, the back lower than the mane
    blob(c, 15, [(8, 22), (7, 24), (6, 25), (6, 25), (6, 25), (7, 25), (7, 25), (8, 24), (9, 24),
                 (10, 23), (12, 22)], 'U')
    for y in range(16, 26):
        c.put(6 if y < 21 else 7 + (y - 21) // 2, y, 'u')
    c.span(24, 11, 23, 'u'); c.span(25, 13, 22, 'd')               # tucked belly
    for x in range(9, 22, 3):
        c.put(x, 15, 'u'); c.put(x + 1, 17, 'u')                   # shaggy fur
    # front legs, long
    blob(c, 25, [(21, 24), (22, 24), (22, 24), (22, 24), (22, 24), (22, 24), (22, 24), (22, 24),
                 (22, 24), (21, 24), (21, 24)], 'd')
    blob(c, 24, [(25, 29), (25, 28), (25, 28), (25, 28), (25, 28), (25, 28), (25, 28), (25, 28),
                 (25, 28), (25, 28), (25, 29), (25, 30)], 'u')
    for y in range(25, 34):
        c.put(28, y, 'U')
    line(c, [(7, 35), (9, 35), (11, 35), (13, 35), (21, 35), (23, 35), (26, 35), (28, 35), (30, 35)], 'n')
    # the great mane: layered tufts around the neck and shoulders, frosted
    blob(c, 4, [(23, 26), (21, 28), (20, 29), (19, 30), (18, 30), (17, 30), (17, 30), (16, 30),
                (16, 30), (16, 30), (17, 30), (17, 30), (18, 30), (19, 29), (20, 29), (21, 28),
                (22, 28), (23, 27), (24, 26)], 'U')
    for k, (x, y) in enumerate([(17, 10), (16, 12), (16, 14), (17, 16), (18, 18), (19, 20), (21, 21), (23, 22)]):
        c.put(x, y, 'd'); c.put(x + 1, y + 1, 'u')                 # tuft edges where the mane falls over the body
    for x0, y0 in [(19, 7), (22, 6), (21, 11), (24, 9), (20, 15), (23, 14), (26, 12), (22, 18), (25, 17)]:
        c.put(x0, y0, 'd'); c.put(x0 + 1, y0 + 1, 'd'); c.put(x0 + 1, y0, 'u'); c.put(x0 + 2, y0 + 1, 'u')
    line(c, [(22, 4), (25, 3), (18, 8), (17, 13), (28, 20), (20, 22)], 'I')
    # head: a long wolf's wedge, ears back, snarling
    blob(c, 4, [(27, 31), (26, 33), (26, 34), (26, 35), (27, 37), (27, 39), (28, 39), (29, 38), (30, 36), (31, 34)], 'U')
    for y in range(5, 13):
        c.put(26 if y < 9 else 27, y, 'u')
    c.put(27, 2, 'U'); c.put(27, 3, 'U'); c.put(28, 1, 'U'); c.put(28, 3, 'u'); c.put(29, 2, 'u')   # ears, laid back
    c.put(30, 2, 'U'); c.put(31, 3, 'U'); c.put(30, 3, 'u')
    c.span(6, 30, 32, 'n'); c.put(31, 7, 'E'); c.put(32, 7, 'E')    # cold eyes under a heavy brow
    c.put(39, 9, 'M')                                              # nose
    c.span(10, 31, 38, 'M'); c.span(11, 32, 37, 'r')               # the snarl
    c.put(37, 10, 'T'); c.put(34, 10, 'T'); c.put(36, 11, 'T'); c.put(33, 11, 'T')   # fangs
    c.span(12, 31, 36, 'u')
    c.span(8, 33, 37, 'u')                                         # muzzle ridge
    for x, y in [(39, 12), (38, 14), (39, 16), (36, 15), (3, 30), (1, 12), (14, 6), (34, 24)]:
        c.put(x, y, 'w')


# The Dune Stalker: a hulking colossus of fused sandstone that rises out of
# the dunes, knuckle-walking on long arms, a carved sun-mask for a face and
# sand pouring from the jagged rocks along its back.
@sprite('dune_stalker', (40, 40), 22, {'E': 'G', 'w': 'x'}, {
    'A': (214, 178, 120), 'a': (164, 128, 82), 'd': (110, 80, 50), 'n': (70, 50, 34),
    'M': (232, 196, 90), 'm': (170, 130, 52),
    'E': (255, 150, 50), 'G': (255, 236, 150),
    'w': (220, 186, 124), 'x': (244, 218, 160),
})
def dune_stalker(c):
    # short hind legs
    blob(c, 29, [(5, 11), (5, 11), (4, 11), (4, 11), (4, 11), (4, 11), (4, 11), (3, 11), (3, 12)], 'a')
    c.span(37, 3, 12, 'n'); c.span(38, 2, 12, 'n')
    blob(c, 30, [(12, 16), (12, 16), (12, 16), (12, 16), (12, 16), (12, 16), (12, 16), (12, 17)], 'd')
    c.span(38, 13, 18, 'n')
    # the hump of the body, hunched forward
    blob(c, 9, [(10, 22), (8, 25), (6, 27), (5, 28), (4, 29), (4, 30), (3, 30), (3, 31), (3, 31),
                (3, 31), (3, 31), (3, 30), (4, 30), (4, 29), (5, 28), (5, 27), (6, 26), (7, 25),
                (8, 23), (9, 20), (10, 17)], 'a')
    for y in range(9, 21):
        c.span(y, 10 + (y - 9) // 4, 22 - (y - 9) // 3, 'A')       # light on the top of the hump
    for y in range(18, 30):
        c.put(3 if y < 24 else 4 + (y - 24) // 2, y, 'd')
    # seams between the fused blocks, and old carved glyphs
    line(c, [(8, 14), (9, 15), (10, 15), (11, 16), (12, 16), (13, 17), (14, 17), (15, 18), (16, 18),
             (17, 19), (18, 19), (19, 20), (20, 21), (21, 21)], 'd')
    line(c, [(16, 9), (16, 10), (15, 11), (15, 12), (25, 14), (26, 15), (26, 16), (6, 22), (7, 23)], 'd')
    line(c, [(11, 20), (11, 21), (12, 22), (10, 22), (19, 24), (20, 24), (20, 25)], 'E')
    # jagged rocks along the spine, sand pouring off them
    for x, top in [(10, 5), (13, 3), (16, 4), (19, 2), (22, 5), (25, 7)]:
        for y in range(top, 10):
            c.put(x, y, 'a'); c.put(x + 1, y, 'd')
        c.put(x, top, 'A')
    # the long front arm, knuckles on the ground
    blob(c, 17, [(27, 31), (27, 32), (28, 32), (28, 32), (28, 32), (28, 32), (29, 32), (29, 33),
                 (29, 33), (29, 33), (29, 33), (29, 34), (29, 34), (28, 35), (28, 35), (28, 35),
                 (28, 35), (28, 35), (29, 34), (29, 34)], 'a')
    for y in range(18, 37):
        c.put(32 if y < 24 else 33, y, 'A')
    c.span(37, 27, 36, 'n'); c.span(38, 26, 36, 'n')
    line(c, [(30, 35), (32, 35)], 'd')                             # knuckles
    # the far arm, behind
    blob(c, 25, [(21, 24), (21, 24), (21, 24), (21, 24), (21, 25), (21, 25), (21, 25), (20, 25),
                 (20, 25), (20, 25), (20, 25), (20, 25)], 'd')
    c.span(37, 19, 26, 'n'); c.span(38, 19, 25, 'n')
    # the head: a stone wedge thrust low and forward, a gold sun crest set in
    # its brow, slit eyes burning under it
    blob(c, 12, [(29, 34), (28, 36), (28, 37), (28, 38), (28, 38), (28, 38), (29, 38), (29, 37), (30, 36)], 'a')
    c.span(12, 29, 34, 'A'); c.span(13, 28, 36, 'A')
    for y in range(13, 21):
        c.put(28 if y < 18 else 29, y, 'd')
    c.span(15, 30, 38, 'd')                                        # heavy brow
    line(c, [(31, 16), (32, 16), (35, 16), (36, 16)], 'E')
    c.put(33, 16, 'K'); c.put(34, 16, 'K'); c.put(37, 16, 'K')
    c.span(19, 31, 37, 'd')                                        # jaw seam
    line(c, [(32, 13), (33, 12), (34, 13), (33, 14)], 'M')         # the sun crest
    line(c, [(33, 10), (31, 11), (35, 11), (30, 13), (36, 13)], 'm')
    c.put(33, 13, 'E')
    for x, y in [(6, 6), (8, 2), (14, 1), (21, 0), (27, 4), (2, 15), (4, 34), (17, 38), (38, 30)]:
        c.put(x, y, 'w')


# The Reef Horror: a mound of flesh grown through with coral and barnacles,
# a single great eye, a jagged mouth and tentacles - one raised to strike.
@sprite('reef_horror', (40, 40), 18, {'E': 'G', 'w': 'x'}, {
    'P': (126, 72, 140), 'p': (84, 44, 100), 'd': (50, 24, 64), 'T': (214, 140, 180), 't': (164, 96, 136),
    'O': (255, 146, 150), 'o': (204, 84, 104), 'B': (226, 224, 206), 'b': (160, 156, 140),
    'k': (56, 128, 100), 'M': (30, 12, 28), 'W': (240, 236, 220),
    'E': (140, 255, 214), 'G': (236, 255, 248), 'w': (170, 230, 230), 'x': (240, 255, 255),
})
def reef_horror(c):
    # coral branches growing out of the top
    for x, top, ch in [(10, 2, 'O'), (13, 0, 'O'), (16, 4, 'o'), (24, 3, 'O'), (27, 1, 'O'), (30, 5, 'o')]:
        for y in range(top, 13):
            c.put(x, y, ch)
    for x, y in [(9, 4), (11, 6), (12, 2), (14, 3), (15, 6), (17, 5), (23, 5), (25, 4), (26, 3),
                 (28, 4), (29, 6), (31, 7), (8, 3), (14, 1), (28, 2)]:
        c.put(x, y, 'O' if (x + y) % 2 else 'o')
    # tentacles spreading to the ground
    for pts in ([(8, 28), (6, 30), (5, 32), (4, 34), (3, 36), (2, 37), (1, 37)],
                [(13, 31), (12, 33), (11, 35), (11, 37), (12, 38)],
                [(26, 31), (27, 33), (28, 35), (29, 37), (31, 38)],
                [(30, 28), (32, 30), (33, 32), (35, 34), (37, 35), (38, 34)]):
        for x, y in pts:
            c.span(y, x, x + 2, 'P'); c.put(x, y + 1, 'T'); c.put(x + 1, y + 1, 't')
    # the body: a lumpy mound
    blob(c, 10, [(12, 28), (10, 30), (9, 31), (8, 32), (7, 32), (7, 33), (6, 33), (6, 33), (6, 33),
                 (6, 33), (6, 33), (6, 33), (7, 33), (7, 32), (7, 32), (8, 32), (8, 31), (9, 30),
                 (10, 30), (11, 29), (12, 28), (14, 26)], 'P')
    for y in range(12, 31):
        c.put(7 if y < 25 else 8, y, 'p'); c.put(8 if y < 25 else 9, y, 'p')
    for y in range(11, 18):
        c.span(y, 14, 26, 'P') if y > 11 else c.span(y, 15, 25, 'T')
    # the great eye
    blob(c, 14, [(18, 23), (16, 25), (16, 25), (16, 25), (16, 25), (18, 23)], 'W')
    blob(c, 15, [(19, 22), (19, 22), (19, 22), (19, 22)], 'E')
    c.put(20, 16, 'M'); c.put(21, 16, 'M'); c.put(20, 17, 'M'); c.put(21, 17, 'M')
    c.span(13, 16, 25, 'd'); c.span(20, 16, 25, 'd')               # lids
    # the jagged mouth below
    blob(c, 23, [(14, 27), (13, 28), (14, 27)], 'M')
    for x in range(14, 28, 2):
        c.put(x, 23, 'W'); c.put(x + 1, 25, 'W')
    # barnacles and weed on the hide
    for x, y in [(10, 16), (11, 17), (9, 21), (29, 14), (30, 15), (28, 20), (12, 28), (27, 27)]:
        c.put(x, y, 'B')
    for x, y in [(10, 17), (30, 16), (12, 29)]:
        c.put(x, y, 'b')
    line(c, [(31, 22), (32, 23), (31, 24), (32, 25), (8, 24), (7, 25), (8, 26)], 'k')
    # a tentacle raised high to strike the party
    for x, y in [(31, 18), (33, 16), (34, 14), (35, 12), (36, 10), (36, 8), (35, 6), (34, 5)]:
        c.span(y, x, x + 2, 'P'); c.put(x, y + 1, 't')
    c.put(33, 4, 'P'); c.put(32, 5, 'P'); c.put(32, 6, 'T')        # its curled tip
    for x, y in [(4, 20), (2, 28), (37, 22), (36, 28), (20, 38), (6, 10), (34, 1)]:
        c.put(x, y, 'w')


if __name__ == '__main__':
    build(SPRITES)
