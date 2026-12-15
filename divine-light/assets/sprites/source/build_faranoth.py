"""Frank's true form, Faranoth (Milestone 33): the battle sprite that joins
the party in Vorath's third phase, when the merchant's coat falls away.

Drawn as Vorath's counterpart (build_act3_bosses.py): where Vorath has a
broken halo and a robe of void, Faranoth has a whole golden halo and white
robes that fade into light. Frank's beard (silver now) and the red of his hat
band, worn as a sash, keep him recognizable; merchant's scales in one hand
(Balance's Judgment), light gathered in the other.

Matches the movie's celestial Frank (assets/movie/frank_hd.png): wings of
pale feathers tipped with gold, his green coat's colour as a sash, a red belt.

48x48, two-frame idle sheet facing right (the battle flips it to face the
enemies), floating: frame 2 rises 1px, the halo, eyes and the light pulse.
Same canvas as the enemies (build_act1_bosses.py).

Usage: python build_faranoth.py <out_dir> [preview.png]
"""
from build_act1_bosses import boss, build

SPRITES = {}


def blob(c, y0, rows, ch):
    for i, (x0, x1) in enumerate(rows):
        c.span(y0 + i, x0, x1, ch)


def line(c, pts, ch):
    for x, y in pts:
        c.put(x, y, ch)


@boss('faranoth', None, {'H': 'h', 'E': 'G', 'O': 'o', 'y': 'Y'}, {
    'R': (248, 244, 232), 'r': (212, 202, 182), 'n': (164, 150, 128),
    'A': (240, 200, 96), 'a': (178, 134, 56),
    'H': (255, 222, 120), 'h': (255, 250, 214),
    'F': (226, 186, 146), 'f': (172, 130, 98),
    'B': (236, 236, 244), 'b': (178, 180, 198),
    'E': (255, 246, 190), 'G': (255, 255, 255),
    'S': (196, 50, 46), 's': (130, 30, 34),
    'O': (255, 246, 196), 'o': (255, 214, 110),
    'y': (255, 214, 110), 'Y': (255, 250, 210),
    'L': (236, 236, 252), 'l': (176, 178, 214), 'N': (52, 132, 70), 'm': (30, 86, 46),
}, size=(48, 48), registry=SPRITES)
def faranoth(real):
    import math
    # wings of light first, fanned out behind him (feathers from the shoulder)
    def fan(px, py, a0, a1, radius, feathers):
        """A solid fan of feathers from (px, py), angles a0..a1 (degrees,
        0 = right, 90 = up), each feather's length from radius(angle)."""
        for y in range(48):
            for x in range(48):
                dx, dy = x - px, py - y
                d = math.hypot(dx, dy)
                if d < 3:
                    continue
                ang = math.degrees(math.atan2(dy, dx)) % 360
                if not a0 <= ang <= a1:
                    continue
                r = radius(ang)
                if d <= r:
                    real.put(x, y, 'A' if d > r - 1.6 else 'L')
        for k in range(feathers + 1):                        # the feathers' quills
            ang = math.radians(a0 + (a1 - a0) * k / feathers)
            for t in range(4, int(radius(math.degrees(ang))) - 1):
                real.put(round(px + math.cos(ang) * t), round(py - math.sin(ang) * t), 'l')
    # the far wing: a great fan behind him, longest straight back
    fan(19, 18, 88, 212, lambda ang: 21 - abs(ang - 150) / 14 + 1.5 * math.cos(math.radians(ang * 9)), 9)
    # the near wing peeking up over his shoulder
    fan(26, 17, 40, 84, lambda ang: 15 - abs(ang - 62) / 8 + math.cos(math.radians(ang * 12)), 3)

    class Shifted:
        def put(self, x, y, ch):
            real.put(x + 12, y, ch)

        def span(self, y, x0, x1, ch):
            real.span(y, x0 + 12, x1 + 12, ch)
    c = Shifted()
    # the halo, whole: a ring of gold behind the head
    for y in range(0, 17):
        for x in range(4, 26):
            d = ((x - 14.5) ** 2 + (y - 8.0) ** 2) ** 0.5
            if 6.6 <= d < 8.0:
                c.put(x, y, 'H')
    # the robe, flowing out wide, its hem dissolving into light
    robe = [(10, 19), (9, 20), (8, 21), (8, 21), (8, 21), (8, 21), (7, 21), (7, 22), (7, 22),
            (7, 22), (6, 22), (6, 23), (6, 23), (6, 23), (5, 23), (5, 24), (5, 24), (5, 24),
            (4, 24), (4, 25), (4, 25), (4, 25), (4, 25), (4, 25), (4, 26), (4, 26), (4, 26)]
    blob(c, 14, robe, 'R')
    for i, (x0, x1) in enumerate(robe):
        y = 14 + i
        c.put(x0, y, 'r'); c.put(x0 + 1, y, 'r')
        if i > 12:
            c.put(x0 + 2, y, 'r')
    for i in range(12):                                      # his coat's green, as a sash
        x = 9 + i // 3
        c.put(x, 14 + i, 'N'); c.put(x + 1, 14 + i, 'N'); c.put(x + 2, 14 + i, 'm')
    for y in range(25, 41):
        c.put(16, y, 'a')                                   # gold trim down the front
    c.span(40, 4, 26, 'A'); c.span(39, 4, 26, 'r')
    for x in range(4, 27):                                   # the hem fades into light
        if x % 2 == 0:
            c.put(x, 41, 'r')
        if x % 3 == 1:
            c.put(x, 42 + x % 2, 'y')                        # ...and drifts off as motes
        if x % 5 == 2:
            c.put(x, 45, 'y')
    # the belt: the red of his old hat band, its ends trailing
    c.span(26, 8, 21, 'S'); c.span(27, 8, 21, 's')
    blob(c, 27, [(18, 19), (18, 19), (19, 20), (19, 20), (20, 21)], 'S')
    c.put(20, 29, 's'); c.put(21, 31, 's')
    # hair, long and white, falling behind the shoulders
    blob(c, 4, [(11, 14), (10, 15), (9, 13), (9, 12), (9, 12), (9, 12), (9, 12), (9, 12), (9, 12),
                (9, 12), (9, 12), (10, 12), (10, 12)], 'B')
    for y in range(6, 17):
        c.put(9, y, 'b')
    # the face, turned toward the enemy, eyes full of light
    blob(c, 5, [(13, 17), (12, 18), (12, 18), (12, 18), (13, 18), (13, 17)], 'F')
    c.put(12, 7, 'f'); c.put(12, 8, 'f')
    c.span(4, 12, 17, 'B')                                   # hairline
    c.put(16, 7, 'E'); c.put(15, 7, 'b')                     # eye and brow
    c.put(18, 8, 'f')                                        # nose
    # the beard: Frank's, silver now, down over the chest
    blob(c, 9, [(14, 18), (13, 19), (13, 19), (13, 19), (13, 19), (13, 19), (13, 18), (14, 18),
                (14, 18), (14, 17), (15, 17), (15, 16), (15, 16), (16, 16)], 'B')
    c.span(9, 15, 18, 'b')                                   # moustache
    for y in range(12, 21):
        c.put(13 if y < 16 else 14, y, 'b')
    # far arm: a sleeve hanging, holding the merchant's scales
    blob(c, 15, [(7, 9), (6, 9), (5, 9), (5, 8), (4, 8), (4, 8), (3, 7), (3, 7), (3, 7)], 'r')
    c.span(24, 3, 5, 'F')                                    # hand
    c.put(4, 25, 'a'); c.put(4, 26, 'a')                     # the scales' post
    c.span(27, 0, 8, 'A')                                    # beam
    c.put(4, 27, 'H')
    line(c, [(0, 28), (0, 29), (8, 28), (8, 29)], 'a')       # chains
    c.span(30, 0, 2, 'A'); c.span(31, 0, 1, 'a')             # pans, one lower:
    c.span(29, 7, 9, 'A'); c.span(30, 8, 9, 'a')             # the balance tips
    # near arm raised toward the enemy, light gathering over the palm
    blob(c, 15, [(19, 22), (20, 24), (21, 25), (22, 26), (24, 27)], 'R')
    c.span(16, 22, 24, 'r'); c.span(18, 23, 25, 'r')
    blob(c, 13, [(26, 28), (26, 28), (27, 28)], 'F')         # open hand
    c.put(29, 13, 'f')
    blob(c, 7, [(27, 29), (26, 30), (26, 30), (26, 30), (27, 29)], 'o')
    blob(c, 8, [(27, 29), (27, 29), (27, 29)], 'O')
    c.put(28, 9, 'h')
    # motes of light rising around him
    for x, y in [(30, 2), (-10, 36), (29, 24), (31, 36), (24, 44), (-6, 45), (14, 46), (2, 36)]:
        c.put(x, y, 'y')


if __name__ == '__main__':
    build(SPRITES)
