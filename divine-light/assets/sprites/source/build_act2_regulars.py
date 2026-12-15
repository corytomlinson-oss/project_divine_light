"""Hand-placed battle sprites for Act II's regular enemies (Milestone 33,
batch 1), replacing the recolor stand-ins from build_act2_enemies.py.

24x32 two-frame idle sheets facing right, like the Act I dungeon enemies
(build_act1_enemies.py), drawn with the same canvas: spans and pixels, then
an automatic outline. Wisp characters ('w', 'x') float free with no outline;
each sprite recolors them (snow, embers, sea spray).

Usage: python build_act2_regulars.py <out_dir> [preview.png]
"""
from build_act1_bosses import boss, build

REGULARS = {}
SIZE = (24, 32)


def enemy(slug, breathe_row, glow, pal):
    return boss(slug, breathe_row, glow, pal, size=SIZE, registry=REGULARS)


def blob(c, y0, rows, ch):
    """rows: [(x0, x1), ...] spans from y0 down."""
    for i, (x0, x1) in enumerate(rows):
        c.span(y0 + i, x0, x1, ch)


SKIN = {'F': (212, 168, 128), 'f': (156, 112, 84)}

# ============================================================ the Northern Tundra

# Frost Wraith: a hooded shroud of frost that trails off into a wisp, two
# cold eyes in the dark of the hood, an icy claw reaching out.
@enemy('frost_wraith', None, {'E': 'G', 'w': 'x'}, {
    'S': (222, 238, 250), 's': (150, 182, 220), 'd': (70, 94, 140), 'n': (30, 40, 70),
    'E': (110, 220, 255), 'G': (230, 255, 255),
    'w': (170, 214, 250), 'x': (240, 250, 255),
})
def frost_wraith(c):
    blob(c, 3, [(10, 13), (9, 15), (8, 16), (8, 16), (8, 16), (8, 16), (8, 16), (8, 16), (7, 17),
                (6, 17), (6, 17), (6, 17), (6, 17), (6, 17), (6, 17), (7, 17), (7, 16), (7, 16),
                (8, 15), (8, 14), (7, 13), (6, 12), (5, 10), (4, 8), (3, 6), (3, 4)], 's')
    for y in range(4, 24):          # light falls on the hood and the front edge
        c.put(15 if y < 12 else 16, y, 'S')
    c.span(4, 10, 13, 'S'); c.span(5, 10, 12, 'S')
    for y in range(8, 24):
        c.put(7 if y < 12 else 6, y, 'd')
    blob(c, 6, [(11, 16), (11, 16), (11, 16), (12, 16)], 'n')  # the dark of the hood
    c.put(13, 7, 'E'); c.put(15, 7, 'E')
    c.put(14, 9, 'd')
    for x in (9, 12, 15):            # ragged hem lines
        c.put(x, 21, 'd')
    # the reaching arm and its icy claws
    blob(c, 13, [(17, 19), (17, 20), (18, 20)], 's')
    c.put(18, 13, 'S')
    c.put(21, 12, 'E'); c.put(21, 14, 'E'); c.put(22, 13, 'E'); c.put(21, 13, 'S')
    # the far arm, a stub of shroud
    blob(c, 14, [(4, 6), (3, 6), (4, 5)], 'd')
    for x, y in [(2, 22), (8, 28), (1, 27), (11, 26), (19, 20), (20, 6), (4, 10)]:
        c.put(x, y, 'w')


# Corrupted Knight: Nordveil's fallen soldier in black iron, a horned helm
# with a violet visor, a sword raised behind and a tower shield in front.
@enemy('corrupted_knight', 19, {'V': 'X'}, {
    'P': (132, 126, 156), 'p': (82, 76, 100), 'o': (46, 42, 60),
    'S': (206, 212, 228), 's': (126, 132, 150), 'T': (104, 34, 46), 'g': (60, 44, 34),
})
def corrupted_knight(c):
    # sword, raised behind the helm
    for y in range(1, 12):
        c.put(4, y, 'S'); c.put(5, y, 's')
    c.span(12, 2, 7, 'p')            # crossguard
    c.put(4, 13, 'g'); c.put(5, 13, 'g')
    # legs and boots
    blob(c, 22, [(7, 9), (7, 9), (7, 9), (6, 9), (6, 9), (6, 9), (6, 9)], 'p')
    blob(c, 22, [(12, 14), (12, 14), (12, 14), (12, 15), (12, 15), (12, 15), (12, 15)], 'p')
    c.span(29, 5, 10, 'o'); c.span(29, 12, 17, 'o')
    c.put(7, 25, 'P'); c.put(13, 25, 'P')
    # torso and tabard
    blob(c, 11, [(6, 15), (5, 16), (6, 15), (6, 15), (7, 14), (7, 14), (7, 14), (7, 14), (7, 14),
                 (7, 14), (7, 14)], 'p')
    blob(c, 11, [(5, 8), (4, 8), (5, 7)], 'P')   # back pauldron
    for y in range(13, 22):
        c.span(y, 9, 11, 'T')
    c.put(10, 15, 'V'); c.put(10, 18, 'v')       # a crack of the Unraveling
    c.span(21, 7, 14, 'o')                        # belt
    c.span(14, 5, 6, 'p'); c.span(13, 5, 6, 'p')  # arm up to the sword
    # helm with horns and visor
    blob(c, 3, [(9, 13), (8, 14), (8, 14), (8, 14), (8, 14), (8, 14), (9, 13), (10, 12)], 'p')
    c.span(4, 9, 13, 'P')
    c.span(6, 10, 14, 'K'); c.put(12, 6, 'V'); c.put(14, 6, 'V')
    c.put(8, 2, 'o'); c.put(7, 1, 'o'); c.put(14, 2, 'o'); c.put(15, 1, 'o')
    # tower shield in front
    blob(c, 11, [(15, 20), (15, 21), (15, 21), (15, 21), (15, 21), (15, 21), (15, 21), (15, 21),
                 (15, 21), (15, 21), (15, 21), (16, 20), (17, 19)], 'o')
    for y in range(12, 23):
        c.put(21, y, 'p')
    c.span(11, 15, 20, 'p')
    c.put(18, 14, 'V'); c.put(17, 15, 'V'); c.put(18, 15, 'V'); c.put(19, 15, 'V'); c.put(18, 16, 'V')
    c.put(18, 17, 'v'); c.put(18, 18, 'v')


# Tundra Troll: a hunched brute in a white fur mantle, pale blue hide, tusks,
# a long arm to the ground and an ice-crusted club over the shoulder.
@enemy('tundra_troll', 16, {'E': 'G'}, {
    'F': (156, 182, 196), 'f': (104, 128, 146), 'U': (236, 240, 246), 'u': (178, 188, 206),
    'T': (250, 246, 226), 'E': (90, 210, 255), 'G': (220, 250, 255),
    'C': (112, 82, 58), 'c': (72, 52, 38), 'B': (206, 238, 255),
})
def tundra_troll(c):
    # a great club over the back shoulder, its head crusted with ice
    for i, y in enumerate(range(5, 13)):
        x = 3 + i // 3
        c.span(y, x, x + 1, 'C')
        c.put(x, y, 'c')
    blob(c, 0, [(1, 4), (0, 5), (0, 5), (0, 5), (1, 4), (2, 4)], 'C')
    c.put(1, 1, 'c'); c.put(3, 3, 'c'); c.put(1, 4, 'c')
    c.put(1, 0, 'B'); c.put(2, 0, 'B'); c.put(0, 1, 'B'); c.put(4, 1, 'B'); c.put(5, 2, 'B'); c.put(0, 3, 'B')
    # legs
    blob(c, 24, [(5, 8), (5, 8), (4, 8), (4, 8), (4, 8)], 'f')
    blob(c, 24, [(12, 15), (12, 15), (12, 15), (12, 16), (12, 16)], 'f')
    c.span(29, 3, 9, 'F'); c.span(29, 12, 17, 'F')
    # body, hunched forward
    blob(c, 11, [(4, 16), (3, 17), (3, 17), (3, 17), (3, 17), (3, 17), (3, 17), (4, 17), (4, 16),
                 (4, 16), (5, 16), (5, 15), (5, 15), (5, 15)], 'F')
    for y in range(13, 24):
        c.put(4 if y < 19 else 5, y, 'f')
    c.span(18, 7, 13, 'f')           # belly fold
    # fur mantle
    blob(c, 9, [(4, 13), (3, 14), (3, 14), (3, 14), (4, 14)], 'U')
    for x in range(4, 16, 2):
        c.put(x, 13, 'u')
    c.put(5, 14, 'u'); c.put(9, 14, 'u'); c.put(13, 14, 'u')
    # head thrust forward, low between the shoulders, out past the mantle
    blob(c, 8, [(15, 19), (14, 21), (14, 22), (14, 22), (15, 22), (15, 21), (16, 20)], 'F')
    c.span(9, 15, 21, 'f')           # heavy brow
    c.put(19, 10, 'E'); c.put(20, 10, 'E')
    c.put(22, 11, 'f')               # nose
    c.span(13, 17, 21, 'K')          # the mouth
    c.put(18, 12, 'T'); c.put(18, 11, 'T'); c.put(21, 12, 'T')   # tusks, up from the jaw
    c.put(14, 10, 'f'); c.put(13, 9, 'F')                        # ear
    # the long front arm
    blob(c, 13, [(16, 18), (17, 19), (17, 19), (17, 19), (17, 19), (17, 19), (18, 20), (18, 20),
                 (18, 20), (18, 21), (18, 21), (18, 21)], 'F')
    for y in range(14, 25):
        c.put(17 if y < 19 else 18, y, 'f')
    c.span(25, 18, 21, 'f')
    # back arm holding the club
    blob(c, 11, [(4, 6), (4, 6), (5, 7)], 'f')


# Blizzard Hawk: a great white hawk mid-swoop, wings raised, cold blue eyes,
# talons out.
@enemy('blizzard_hawk', None, {'E': 'G', 'w': 'x'}, {
    'H': (242, 246, 252), 'h': (190, 200, 218), 'n': (118, 128, 152), 'B': (236, 196, 80),
    'b': (176, 132, 48), 'E': (80, 200, 255), 'G': (210, 245, 255),
    'w': (210, 230, 250), 'x': (255, 255, 255),
})
def blizzard_hawk(c):
    # far wing, raised up and back
    blob(c, 3, [(3, 4), (2, 6), (2, 8), (3, 9), (4, 10), (5, 11), (6, 11), (7, 12), (8, 12)], 'h')
    for y, x in [(4, 2), (6, 3), (8, 4), (10, 6)]:
        c.put(x, y, 'n')
    # body
    blob(c, 11, [(8, 14), (7, 15), (7, 16), (7, 16), (8, 16), (8, 16), (9, 15), (9, 15), (10, 14)], 'H')
    for y in range(13, 19):
        c.put(8 if y < 15 else 9, y, 'h')
    for y in (14, 16, 18):
        c.span(y, 11, 13, 'h')       # breast barring
    # head and beak
    blob(c, 7, [(14, 17), (13, 18), (13, 18), (13, 18), (14, 17)], 'H')
    c.put(16, 8, 'E')
    c.span(8, 13, 14, 'n')           # dark eye stripe
    c.put(19, 9, 'B'); c.put(19, 10, 'b'); c.put(20, 10, 'b')
    # near wing, raised high
    blob(c, 1, [(19, 20), (17, 21), (16, 22), (15, 22), (14, 21), (13, 20), (12, 19), (11, 18),
                (11, 17), (10, 16)], 'H')
    for y, x0, x1 in [(2, 20, 21), (3, 21, 22), (4, 21, 22)]:
        c.span(y, x0, x1, 'n')
    for y in range(5, 11):
        c.put(21 - (y - 5) // 2, y, 'h')
    for y, x0, x1 in [(6, 16, 18), (8, 14, 16)]:
        c.span(y, x0, x1, 'h')       # wing barring
    c.put(14, 7, 'n'); c.put(15, 7, 'n')   # a fierce brow over the eye
    # tail fan and talons
    blob(c, 20, [(8, 13), (7, 13), (6, 12), (6, 11)], 'h')
    c.put(6, 23, 'n'); c.put(9, 23, 'n')
    c.put(13, 20, 'B'); c.put(14, 21, 'B'); c.put(15, 21, 'b'); c.put(12, 21, 'B'); c.put(12, 22, 'b')
    for x, y in [(2, 16), (18, 24), (4, 27), (21, 14), (14, 28), (1, 11)]:
        c.put(x, y, 'w')


# ============================================================= the Duskara Wastes

# Dust Golem: sandstone blocks held together by a burning rune, sand
# trickling from its cracks. Earth can't hurt it.
@enemy('dust_golem', 14, {'E': 'G', 'w': 'x'}, {
    'A': (222, 190, 136), 'a': (170, 136, 88), 'd': (112, 82, 52),
    'E': (255, 160, 50), 'G': (255, 232, 140),
    'w': (214, 180, 120), 'x': (240, 214, 160),
})
def dust_golem(c):
    # legs
    blob(c, 22, [(6, 10)] * 7, 'a')
    blob(c, 22, [(13, 17)] * 7, 'a')
    c.span(22, 6, 10, 'A'); c.span(22, 13, 17, 'A')
    c.span(29, 5, 10, 'd'); c.span(29, 13, 18, 'd')
    # body block
    blob(c, 9, [(5, 18)] * 13, 'a')
    for y in range(9, 22):
        c.span(y, 6, 8, 'A')
    c.span(14, 5, 18, 'd')           # seam between blocks
    c.put(12, 10, 'd'); c.put(13, 11, 'd'); c.put(12, 12, 'd')   # cracks
    c.put(9, 17, 'd'); c.put(10, 18, 'd'); c.put(16, 19, 'd')
    c.put(12, 16, 'E'); c.put(11, 17, 'E'); c.put(12, 17, 'G'); c.put(13, 17, 'E'); c.put(12, 18, 'E')
    # head block
    blob(c, 3, [(9, 15)] * 6, 'a')
    c.span(3, 9, 15, 'A')
    c.span(5, 11, 15, 'K'); c.put(12, 5, 'E'); c.put(14, 5, 'E')
    # arms: great stone fists
    blob(c, 9, [(18, 21), (18, 21), (19, 21), (19, 21), (19, 21), (19, 21), (19, 21), (19, 21),
                (18, 22), (18, 22), (18, 22), (19, 22)], 'a')
    c.span(17, 18, 22, 'A')
    blob(c, 9, [(2, 5), (2, 5), (2, 4), (2, 4), (2, 4), (2, 4), (2, 4), (1, 4), (1, 4), (1, 5),
                (2, 5)], 'a')
    c.span(17, 1, 4, 'A')
    for x, y in [(20, 22), (21, 25), (20, 28), (3, 21), (2, 24), (11, 27)]:
        c.put(x, y, 'w')


# Scorched Mage: a sun-burnt robe smouldering at the hem, a hood with nothing
# but embers inside, fire cupped in one hand.
@enemy('scorched_mage', None, {'E': 'G', 'w': 'x'}, {
    'R': (132, 44, 30), 'r': (84, 26, 22), 'o': (184, 92, 40), 'E': (255, 150, 40),
    'G': (255, 236, 130), 'w': (255, 140, 40), 'x': (255, 220, 120),
})
def scorched_mage(c):
    # pointed hood, slumped back
    blob(c, 2, [(6, 7), (6, 9), (7, 11), (8, 13), (8, 14), (8, 14), (8, 15), (8, 15), (8, 15)], 'R')
    c.span(4, 7, 9, 'o')             # scorched band on the hood
    blob(c, 6, [(11, 15), (11, 15), (11, 15)], 'K')   # dark of the hood
    c.put(13, 7, 'E'); c.put(15, 7, 'E')
    # robe widening to the ground
    blob(c, 11, [(7, 15), (7, 15), (6, 15), (6, 16), (6, 16), (5, 16), (5, 16), (5, 17), (5, 17),
                 (4, 17), (4, 17), (4, 18), (4, 18), (3, 18), (3, 18), (3, 19), (3, 19)], 'R')
    for y in range(11, 28):
        c.put(7 if y < 16 else (5 if y < 22 else 4), y, 'r')
    for y in range(13, 28, 3):
        c.put(12, y, 'r')            # folds
    # smouldering hem
    for x in range(3, 20):
        c.put(x, 28, 'r' if x % 3 else 'E')
    c.put(5, 27, 'E'); c.put(11, 27, 'o'); c.put(16, 27, 'E')
    # arm out, fire in the palm
    blob(c, 13, [(15, 18), (15, 19), (16, 19)], 'R')
    c.span(13, 15, 18, 'o')
    blob(c, 10, [(20, 21), (19, 22), (19, 22), (20, 21)], 'E')
    c.put(20, 11, 'G'); c.put(21, 12, 'G')
    for x, y in [(21, 7), (23, 9), (18, 6), (2, 25), (1, 20), (20, 24)]:
        c.put(x, y, 'w')


# Dune Marauder: a veiled raider in a headwrap, red sash, a curved blade
# raised and a sack of stolen goods on the back.
@enemy('dune_marauder', 17, {'V': 'X'}, dict(SKIN, **{
    'T': (228, 210, 166), 't': (170, 148, 106), 'n': (64, 50, 44), 'L': (124, 74, 42),
    'l': (82, 48, 30), 'R': (176, 42, 44), 'S': (214, 218, 228), 's': (130, 136, 152),
    'U': (166, 134, 84), 'u': (112, 88, 54),
}))
def dune_marauder(c):
    # loot sack on the back
    blob(c, 10, [(2, 5), (1, 6), (1, 6), (1, 6), (1, 6), (2, 5)], 'U')
    c.put(2, 12, 'u'); c.put(3, 14, 'u'); c.span(9, 3, 4, 'u')
    # legs in a wide stance
    for y, x0, x1 in [(22, 7, 9), (23, 6, 9), (24, 5, 8), (25, 5, 8), (26, 4, 7), (27, 4, 7), (28, 4, 7)]:
        c.span(y, x0, x1, 't')
    for y, x0, x1 in [(22, 12, 14), (23, 12, 15), (24, 13, 15), (25, 13, 16), (26, 14, 16), (27, 14, 16), (28, 14, 16)]:
        c.span(y, x0, x1, 't')
    c.span(29, 2, 7, 'l'); c.span(29, 14, 18, 'l')
    # torso: vest over a light shirt, red sash
    blob(c, 11, [(7, 14), (6, 15), (6, 15), (6, 15), (7, 14), (7, 14), (7, 14), (7, 14), (7, 14),
                 (7, 14), (7, 14)], 'L')
    for y in range(12, 19):
        c.span(y, 10, 11, 'T')
    c.span(19, 7, 14, 'R'); c.span(20, 7, 14, 'R')
    c.put(6, 21, 'R'); c.put(5, 22, 'R')     # sash tail
    # head: wrap and veil, only the eyes show
    blob(c, 3, [(9, 13), (8, 14), (8, 14), (8, 14), (8, 14), (8, 14), (9, 14), (9, 13)], 'T')
    c.span(4, 8, 14, 't')
    c.span(6, 10, 14, 'F'); c.put(12, 6, 'V'); c.put(14, 6, 'n')
    blob(c, 7, [(10, 14), (10, 14), (11, 13)], 't')   # veil, the same cloth as the wrap
    c.put(13, 8, 'T'); c.put(12, 9, 'T')               # its folds
    c.put(7, 5, 't'); c.put(6, 6, 't'); c.put(6, 7, 't')   # wrap tail
    # front arm up with the scimitar
    blob(c, 12, [(15, 16), (15, 17), (16, 17)], 'L')
    c.span(11, 16, 17, 'F')
    c.put(18, 10, 'l'); c.put(18, 11, 'l')
    for i, (x, y) in enumerate([(18, 9), (19, 8), (19, 7), (20, 6), (20, 5), (21, 4), (21, 3), (22, 2)]):
        c.put(x, y, 'S'); c.put(x - 1, y, 's')
    c.span(10, 17, 20, 's')          # guard


# ============================================================== the Selavon Coast

# Sea Specter: a drowned sailor's ghost - a skull under a ragged hood, kelp
# trailing from the shroud, a dead lantern still burning sea-green.
@enemy('sea_specter', None, {'E': 'G', 'w': 'x'}, {
    'S': (156, 236, 220), 's': (80, 164, 156), 'd': (34, 86, 96), 'g': (44, 112, 72),
    'B': (222, 228, 214), 'b': (150, 158, 146), 'E': (120, 255, 210), 'G': (220, 255, 240),
    'L': (90, 70, 40), 'w': (150, 230, 220), 'x': (220, 255, 250),
})
def sea_specter(c):
    blob(c, 3, [(9, 13), (8, 15), (7, 16), (7, 16), (7, 16), (7, 16), (7, 16), (6, 16), (6, 17),
                (5, 17), (5, 17), (5, 17), (5, 17), (5, 17), (6, 17), (6, 16), (6, 16), (7, 15),
                (7, 15), (6, 14), (5, 13), (4, 11), (3, 9), (3, 6)], 's')
    for y in range(4, 24):
        c.put(14 if y < 12 else 15, y, 'S')
    for y in range(8, 24):
        c.put(6 if y < 12 else 5, y, 'd')
    # skull in the hood
    blob(c, 6, [(10, 14), (10, 15), (10, 15), (11, 14)], 'B')
    c.put(12, 7, 'K'); c.put(14, 7, 'K')
    c.put(12, 7, 'E'); c.put(14, 7, 'E')
    c.span(9, 11, 14, 'b'); c.put(12, 9, 'K'); c.put(14, 9, 'K')
    # kelp strands
    for x, y0 in [(8, 14), (11, 17), (13, 15)]:
        for y in range(y0, y0 + 6):
            c.put(x + (1 if (y // 2) % 2 else 0), y, 'g')
    # arm holding the lantern out
    blob(c, 12, [(16, 19), (16, 19)], 's')
    c.put(20, 11, 'L'); c.put(20, 12, 'L')
    blob(c, 13, [(19, 21), (19, 21), (19, 21)], 'L')
    c.put(20, 14, 'E')
    c.span(16, 19, 21, 'L')
    for x, y in [(2, 24), (9, 28), (12, 27), (22, 18), (18, 7), (1, 18)]:
        c.put(x, y, 'w')


# Coral Brute: a hulking thing grown over with coral and shell, eyes on
# stalks, one arm ending in a great pincer. Ice can't hurt it.
@enemy('coral_brute', 15, {'E': 'G'}, {
    'C': (226, 118, 108), 'c': (158, 70, 72), 'd': (98, 40, 52), 'O': (255, 184, 162),
    'P': (236, 210, 186), 'E': (255, 240, 120), 'G': (255, 255, 220), 'k': (70, 140, 140),
})
def coral_brute(c):
    # legs, thick and bowed
    blob(c, 23, [(4, 8), (4, 8), (3, 7), (3, 7), (3, 7), (3, 7)], 'c')
    blob(c, 23, [(12, 16), (12, 16), (13, 17), (13, 17), (13, 17), (13, 17)], 'c')
    c.span(29, 2, 8, 'd'); c.span(29, 12, 18, 'd')
    # shell body
    blob(c, 9, [(5, 14), (4, 16), (3, 17), (3, 17), (3, 17), (3, 17), (3, 17), (3, 17), (3, 17),
                (4, 16), (4, 16), (4, 16), (5, 15), (5, 15)], 'C')
    for y in range(11, 22, 3):
        c.span(y, 5, 15, 'c')        # shell plates
    c.span(19, 6, 13, 'P'); c.span(20, 6, 13, 'P')   # pale underbelly
    # coral growing on the shoulders
    for x, y0, h in [(4, 5, 4), (6, 3, 6), (8, 6, 3), (14, 4, 5), (16, 6, 3)]:
        for y in range(y0, y0 + h):
            c.put(x, y, 'O')
    c.put(5, 6, 'O'); c.put(7, 4, 'O'); c.put(13, 5, 'O'); c.put(15, 5, 'O')
    c.put(10, 14, 'k'); c.put(7, 16, 'k'); c.put(13, 12, 'k')   # barnacles and weed
    # eyes on stalks
    c.put(11, 7, 'c'); c.put(11, 8, 'c'); c.put(13, 7, 'c'); c.put(13, 8, 'c')
    c.put(11, 6, 'E'); c.put(13, 6, 'E')
    # the pincer arm
    blob(c, 12, [(17, 19), (17, 20), (18, 20), (18, 20)], 'c')
    blob(c, 9, [(19, 22), (19, 23), (20, 23)], 'C')   # upper claw
    blob(c, 16, [(19, 22), (20, 23), (21, 22)], 'C')  # lower claw
    c.span(12, 21, 23, '.'); c.span(13, 21, 23, '.')  # the gap between them
    c.span(14, 21, 22, '.'); c.span(15, 22, 23, '.')
    c.put(19, 13, 'C'); c.put(19, 14, 'C'); c.put(19, 15, 'C')
    # the far arm, a stubby claw
    blob(c, 13, [(1, 3), (1, 3), (0, 2)], 'c')


# Tidal Witch: kelp-dark hair streaming back, a crown of shells, a robe the
# color of deep water and a driftwood staff with a living orb of sea.
@enemy('tidal_witch', 17, {'E': 'G'}, {
    'F': (176, 214, 222), 'f': (118, 160, 176), 'g': (36, 112, 96), 'h': (22, 72, 64),
    'R': (34, 86, 120), 'r': (20, 52, 80), 'O': (250, 226, 206), 'C': (130, 104, 72), 'c': (86, 66, 44),
    'E': (130, 255, 236), 'G': (230, 255, 252),
})
def tidal_witch(c):
    # hair streaming back behind her
    blob(c, 4, [(7, 12), (5, 12), (4, 11), (3, 10), (3, 9), (2, 9), (2, 8), (2, 8), (3, 8), (3, 7),
                (4, 7), (4, 6), (5, 6)], 'g')
    for y in range(6, 17):
        c.put(4 + (y % 3), y, 'h')
    # robe
    blob(c, 12, [(8, 14), (8, 14), (7, 15), (7, 15), (7, 15), (6, 15), (6, 16), (6, 16), (5, 16),
                 (5, 17), (5, 17), (4, 17), (4, 18), (4, 18), (3, 18), (3, 19), (3, 19)], 'R')
    for y in range(13, 29):
        c.put(8 if y < 18 else (6 if y < 23 else 4), y, 'r')
    c.span(28, 3, 19, 'r')
    for x in range(4, 19, 3):
        c.put(x, 27, 'g')            # kelp at the hem
    # face, turned toward the party
    blob(c, 5, [(10, 13), (9, 14), (9, 14), (9, 14), (10, 14), (10, 13)], 'F')
    c.put(9, 7, 'f'); c.put(9, 8, 'f')
    c.put(12, 7, 'E'); c.put(14, 9, 'f'); c.put(12, 10, 'f')
    c.span(11, 10, 13, 'F')          # neck
    # shell crown
    c.put(9, 4, 'O'); c.put(11, 3, 'O'); c.put(13, 4, 'O'); c.span(4, 10, 13, 'O')
    # arm out to the staff
    blob(c, 13, [(14, 17), (15, 18)], 'R')
    c.put(18, 14, 'F'); c.put(19, 14, 'F')
    for y in range(6, 30):
        c.put(19, y, 'C')
    c.put(19, 29, 'c'); c.put(20, 8, 'c'); c.put(18, 10, 'c')
    blob(c, 2, [(18, 20), (17, 21), (17, 21), (18, 20)], 'E')   # the sea orb
    c.put(18, 3, 'G'); c.put(19, 4, 'G')


# Storm Gull: a big grey-backed gull gliding on wings that crackle with
# lightning, hooked beak open.
@enemy('storm_gull', None, {'E': 'G'}, {
    'H': (242, 244, 248), 'h': (168, 176, 192), 'n': (78, 82, 96), 'm': (40, 40, 50),
    'B': (240, 200, 70), 'b': (200, 80, 50), 'E': (255, 232, 90), 'G': (255, 255, 220),
})
def storm_gull(c):
    # far wing, angled up and back
    blob(c, 6, [(1, 3), (1, 5), (2, 7), (3, 9), (4, 10), (6, 11), (8, 12)], 'h')
    c.put(1, 6, 'm'); c.put(1, 7, 'm'); c.put(2, 8, 'm')
    # body
    blob(c, 12, [(7, 15), (6, 16), (6, 17), (7, 17), (8, 16), (9, 15)], 'H')
    c.span(13, 7, 12, 'h')           # grey back
    c.span(12, 8, 12, 'h')
    # tail
    blob(c, 13, [(3, 6), (2, 6), (3, 6)], 'H')
    c.put(2, 14, 'm')
    # head and beak
    blob(c, 9, [(15, 18), (14, 19), (14, 19), (15, 18)], 'H')
    c.put(17, 10, 'K')
    c.span(10, 20, 21, 'B'); c.put(22, 11, 'B'); c.put(20, 11, 'b'); c.put(21, 11, 'B')
    # near wing, spread wide and slightly down
    blob(c, 15, [(9, 15), (10, 17), (11, 19), (13, 21), (15, 22), (17, 23)], 'h')
    c.span(16, 10, 16, 'n')
    c.put(21, 19, 'm'); c.put(22, 19, 'm'); c.put(23, 20, 'm'); c.put(22, 20, 'm')
    # lightning along the wing edges
    for x, y in [(12, 21), (14, 22), (16, 21), (18, 22), (20, 23), (5, 12), (7, 13)]:
        c.put(x, y, 'E')
    c.put(10, 22, 'E'); c.put(11, 23, 'E'); c.put(13, 24, 'E'); c.put(19, 25, 'E'); c.put(20, 26, 'E')
    # feet tucked
    c.put(11, 18, 'B'); c.put(12, 18, 'B')


if __name__ == '__main__':
    build(REGULARS)
