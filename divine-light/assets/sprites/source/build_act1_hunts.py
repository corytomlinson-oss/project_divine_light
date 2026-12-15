"""Hand-placed battle sprites for the three Act I side-quest hunts (Milestone
24's targets, redrawn in Milestone 33), replacing the recolors that
build_quest_art.py used to make of the Act I enemies.

32x32: a step up from a 24x32 regular (each is fought alone) but small enough
to stand on the Forest Heartlands map, where hunt targets show their battle
sprite (Region._add_quest_spots). Two-frame idle sheets facing right, drawn
with build_act1_bosses.py's canvas.

Usage: python build_act1_hunts.py <out_dir> [preview.png]
"""
from build_act1_bosses import boss, build

SPRITES = {}


def sprite(slug, breathe_row, glow, pal):
    return boss(slug, breathe_row, glow, pal, size=(32, 32), registry=SPRITES)


def blob(c, y0, rows, ch):
    for i, (x0, x1) in enumerate(rows):
        c.span(y0 + i, x0, x1, ch)


def line(c, pts, ch):
    for x, y in pts:
        c.put(x, y, ch)


# Grey Fang: the grey wolf blighting the farmer's field. Ash-pale and gaunt,
# hackles bristling, head low and teeth bared, a torn ear, red eyes.
@sprite('grey_fang', 16, {'E': 'G'}, {
    'P': (196, 200, 208), 'p': (142, 148, 158), 'n': (92, 96, 106), 'd': (58, 60, 70),
    'W': (236, 232, 220), 'M': (120, 30, 40),
    'E': (220, 48, 56), 'G': (255, 150, 130),
    'g': (124, 118, 92),
})
def grey_fang(c):
    # tail, low and bristling
    line(c, [(1, 13), (2, 13), (2, 14), (3, 14), (3, 15), (4, 15), (4, 16), (5, 16)], 'p')
    line(c, [(1, 12), (3, 13), (0, 13)], 'n')
    # body: a lean barrel, back arched, hackles up over the shoulders
    blob(c, 13, [(6, 20), (5, 22), (5, 23), (5, 23), (5, 23), (6, 22), (7, 21), (8, 20)], 'P')
    c.span(13, 6, 20, 'p'); c.span(14, 5, 12, 'p')
    for x in range(15, 22, 2):
        c.put(x, 12, 'p'); c.put(x + 1, 11, 'n')                  # hackles
    c.span(19, 9, 19, 'p'); c.span(20, 10, 18, 'n')                 # belly shadow
    line(c, [(9, 15), (10, 16), (11, 16), (12, 15)], 'n')          # ribs
    line(c, [(13, 16), (14, 17), (15, 17)], 'n')
    # legs: back pair braced, front pair planted
    blob(c, 20, [(6, 8), (6, 8), (5, 7), (5, 7), (5, 7), (5, 7), (4, 7)], 'p')
    blob(c, 20, [(10, 11), (10, 11), (10, 11), (11, 12), (11, 12), (11, 12), (11, 13)], 'n')
    blob(c, 21, [(19, 21), (19, 21), (19, 21), (20, 21), (20, 21), (20, 22)], 'p')
    blob(c, 21, [(16, 17), (16, 17), (16, 17), (16, 17), (16, 17), (16, 18)], 'n')
    # head low and forward, jaws open
    blob(c, 13, [(22, 26), (21, 27), (21, 28), (21, 30), (22, 31), (23, 31)], 'P')
    c.span(13, 22, 26, 'p')
    line(c, [(22, 11), (22, 12), (23, 12), (25, 11), (25, 12), (26, 12)], 'p')  # ears, one torn
    c.put(24, 11, 'd')
    c.put(26, 14, 'E')                                              # eye
    c.put(25, 14, 'd'); c.put(27, 15, 'd')
    blob(c, 19, [(23, 30), (24, 29)], 'p')                          # lower jaw
    c.span(19, 25, 31, 'M')                                         # the open mouth
    c.span(18, 25, 31, 'd')
    for x in (26, 28, 30):
        c.put(x, 19, 'W')                                           # teeth
    c.put(27, 20, 'W'); c.put(29, 20, 'W')
    c.put(31, 16, 'd')                                              # nose


# Wreck Ghoul: whatever was picking at the smith's wrecked cart. A dead farmer
# in rotting, moss-stained clothes and a torn straw hat, sickly skin, red eyes,
# a pitchfork raised; green rot drips from it (its blows poison).
@sprite('wreck_ghoul', 15, {'E': 'G', 'q': 'Q'}, {
    'F': (150, 170, 120), 'f': (104, 122, 84),
    'C': (88, 112, 70), 'c': (56, 76, 46),
    'O': (120, 96, 66), 'o': (82, 62, 42),
    'H': (214, 188, 110), 'h': (160, 132, 70),
    'g': (96, 70, 46), 'S': (170, 176, 184), 's': (110, 114, 124),
    'E': (220, 48, 56), 'G': (255, 150, 130),
    'q': (120, 200, 80), 'Q': (190, 240, 140),
})
def wreck_ghoul(c):
    # legs, shambling: one dragging behind
    blob(c, 22, [(10, 12), (10, 12), (9, 12), (9, 11), (8, 11), (8, 11), (7, 11)], 'o')
    blob(c, 22, [(15, 17), (15, 17), (16, 18), (16, 18), (16, 18), (17, 19), (17, 20)], 'O')
    c.span(28, 6, 11, 'c'); c.span(28, 16, 20, 'c')
    # torso: a moss-rotted shirt under overalls, hunched forward
    blob(c, 11, [(10, 18), (9, 19), (9, 19), (9, 19), (9, 19), (9, 19), (9, 19), (10, 19),
                 (10, 18), (10, 18), (10, 18)], 'C')
    blob(c, 15, [(11, 17), (11, 17), (11, 17), (11, 17), (10, 18), (10, 18), (10, 18)], 'O')
    line(c, [(11, 14), (11, 13), (17, 14), (17, 13)], 'o')          # straps
    for y in range(11, 22):
        c.put(9 if y < 18 else 10, y, 'c')
    line(c, [(13, 17), (14, 18), (15, 19), (12, 20)], 'c')          # rot holes
    # far arm hanging, dripping
    blob(c, 12, [(6, 8), (6, 8), (5, 7), (5, 7), (5, 7), (5, 7)], 'c')
    blob(c, 18, [(5, 7), (5, 6)], 'f')
    # head jutting forward under a torn straw hat
    blob(c, 5, [(14, 19), (13, 20), (13, 20), (14, 20), (14, 19)], 'F')
    c.put(18, 7, 'E')
    c.span(9, 15, 19, 'f'); c.put(16, 9, 'c'); c.put(18, 9, 'c')    # slack jaw
    c.put(13, 7, 'f')
    c.span(4, 11, 22, 'H'); c.span(3, 13, 20, 'h'); c.span(2, 14, 18, 'H')
    c.put(22, 5, 'h'); c.put(11, 5, 'h')                            # frayed brim
    c.put(16, 2, '.'); c.put(17, 3, 'g')                            # a hole in the crown
    # near arm raising the pitchfork
    blob(c, 12, [(19, 21), (20, 22), (21, 23)], 'C')
    blob(c, 14, [(22, 24), (22, 24)], 'F')
    for i in range(22):
        c.put(21 + i // 4, 27 - i, 'g')                             # the shaft, slanting up
    c.span(5, 23, 28, 's')                                          # tines' crossbar
    for x in (23, 25, 27):
        for y in range(1, 5):
            c.put(x + (1 if y < 3 else 0) - 1, y, 'S')
    # rot dripping
    for x, y in [(6, 21), (5, 23), (12, 23), (19, 11), (3, 9), (26, 20)]:
        c.put(x, y, 'q')


# Cutpurse: the thief who ran to the ravine road with the shopkeeper's
# strongbox. Lean, in patched leathers and a hood, a red scarf over the face,
# a knife held low and the stolen box under one arm.
@sprite('cutpurse', 16, {'E': 'G', 'Y': 'y'}, {
    'L': (124, 98, 72), 'l': (86, 66, 48), 'n': (56, 42, 32),
    'R': (178, 52, 50), 'r': (120, 32, 34),
    'F': (212, 168, 128), 'f': (156, 112, 84),
    'S': (210, 216, 226), 's': (130, 136, 150), 'g': (70, 52, 40),
    'B': (110, 76, 44), 'b': (70, 46, 26), 'Y': (228, 188, 86), 'y': (255, 236, 160),
    'E': (240, 230, 200), 'G': (255, 255, 240),
})
def cutpurse(c):
    # legs in a crouched, ready-to-bolt stance
    blob(c, 21, [(9, 11), (8, 11), (8, 10), (7, 10), (7, 10), (6, 9), (6, 9)], 'l')
    blob(c, 21, [(14, 16), (15, 17), (16, 18), (16, 18), (17, 19), (17, 19), (17, 19)], 'L')
    c.span(28, 4, 9, 'n'); c.span(28, 17, 21, 'n')
    # body leaning forward
    blob(c, 11, [(10, 17), (9, 18), (9, 18), (9, 18), (9, 18), (9, 17), (9, 17), (10, 17),
                 (10, 17), (10, 17)], 'L')
    for y in range(11, 21):
        c.put(9 if y < 17 else 10, y, 'l')
    c.span(18, 9, 18, 'n'); c.put(14, 18, 'Y')                      # belt
    line(c, [(12, 13), (13, 14), (12, 15)], 'l')                    # a patch
    # hood and red scarf, only the eyes showing
    blob(c, 3, [(12, 16), (11, 18), (10, 19), (10, 19), (10, 19), (10, 19), (11, 18), (11, 18)], 'L')
    for y in range(4, 11):
        c.put(10 if y < 9 else 11, y, 'l')
    blob(c, 5, [(14, 19), (14, 19)], 'f')
    c.put(17, 6, 'E'); c.put(15, 6, 'n')
    blob(c, 7, [(13, 20), (13, 20), (12, 19)], 'R')                 # scarf over the face
    c.span(9, 12, 18, 'r')
    line(c, [(10, 8), (8, 9), (7, 10), (6, 10)], 'R')               # its tail streaming back
    c.put(7, 11, 'r')
    # far arm clutching the strongbox to his side
    blob(c, 12, [(3, 8)] * 7, 'B')                                  # a squat iron-banded box
    c.span(12, 3, 8, 'Y'); c.span(13, 3, 8, 'b')                    # lid edge
    for y in range(12, 19):
        c.put(3, y, 's'); c.put(8, y, 's')                          # iron corners
    c.span(18, 3, 8, 's')
    c.put(5, 15, 'Y'); c.put(6, 15, 'Y'); c.put(5, 16, 'b'); c.put(6, 16, 'Y')  # the lock
    blob(c, 12, [(8, 9), (8, 9)], 'l')
    # near arm low and forward with the knife
    blob(c, 13, [(18, 20), (19, 21), (20, 22), (21, 23)], 'L')
    c.span(17, 22, 24, 'F')
    c.put(24, 17, 'g'); c.put(25, 17, 'g')
    line(c, [(26, 16), (27, 16), (28, 15), (29, 15)], 'S')
    line(c, [(26, 17), (27, 17), (28, 16)], 's')
    # a coin or two spilling
    for x, y in [(4, 21), (2, 24), (8, 26)]:
        c.put(x, y, 'Y')


if __name__ == '__main__':
    build(SPRITES)
