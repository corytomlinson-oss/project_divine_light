"""Painter for the ending movie's 16-bit actors (the fall of Vorath).

The walk sheets are 16x32 grids drawn at 2x. The movie's actors are drawn at
native size instead (about 60px tall in a 96x96 frame): shapes posed from
joint angles, shaded along a colour ramp with the light at the upper left,
separated by a dark line where one part crosses another, outlined at the end.
A pose is a dict of angles, so an attack is a list of poses.

Angles: 0 = straight down, 90 = forward (the heroes face left), 180 = up.
"""
import math

from PIL import Image

INK = (22, 18, 36)
LIGHT = (-0.55, -0.83)


def vec(deg, length):
    r = math.radians(deg)
    return (-math.sin(r) * length, math.cos(r) * length)


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _box(pts, pad):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return (int(math.floor(min(xs) - pad)), int(math.floor(min(ys) - pad)),
            int(math.ceil(max(xs) + pad)), int(math.ceil(max(ys) + pad)))


def capsule(a, b, ra, rb=None):
    """A limb: a line from a to b, radius ra at a tapering to rb at b."""
    rb = ra if rb is None else rb
    x0, y0, x1, y1 = _box([a, b], max(ra, rb) + 1)
    dx, dy = b[0] - a[0], b[1] - a[1]
    ll = dx * dx + dy * dy or 1e-9
    out = set()
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            t = max(0.0, min(1.0, ((x - a[0]) * dx + (y - a[1]) * dy) / ll))
            r = ra + (rb - ra) * t
            if (x - a[0] - dx * t) ** 2 + (y - a[1] - dy * t) ** 2 <= r * r:
                out.add((x, y))
    return out


def ellipse(c, rx, ry, rot=0.0):
    r = math.radians(rot)
    cs, sn = math.cos(r), math.sin(r)
    m = max(rx, ry) + 1
    out = set()
    for y in range(int(c[1] - m), int(c[1] + m) + 1):
        for x in range(int(c[0] - m), int(c[0] + m) + 1):
            dx, dy = x - c[0], y - c[1]
            u, v = dx * cs + dy * sn, -dx * sn + dy * cs
            if (u / rx) ** 2 + (v / ry) ** 2 <= 1.0:
                out.add((x, y))
    return out


def poly(pts):
    x0, y0, x1, y1 = _box(pts, 0)
    out = set()
    n = len(pts)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            inside = False
            for i in range(n):
                ax, ay = pts[i]
                bx, by = pts[(i + 1) % n]
                if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax:
                    inside = not inside
            if inside:
                out.add((x, y))
    return out


def line(a, b):
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]))) or 1
    return {(round(a[0] + (b[0] - a[0]) * i / n), round(a[1] + (b[1] - a[1]) * i / n)) for i in range(n + 1)}


class Canvas:
    def __init__(self, w=96, h=96):
        self.w, self.h = w, h
        self.px = {}        # (x, y) -> (r, g, b, a)
        self.free = set()   # glows: no outline, no separation line
        self.front = set()  # glows lit over a body (eyes, cracks): the outline stays off them

    def fill(self, shape, ramp, sep=True, flat=None):
        """Shades `shape` along `ramp` (dark -> light). `flat` picks one tone."""
        if not shape:
            return
        if sep:
            for (x, y) in shape:
                for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    q = (x + d[0], y + d[1])
                    if q not in shape and q in self.px and q not in self.free:
                        self.px[q] = INK + (255,)
        xs = [p[0] for p in shape]
        ys = [p[1] for p in shape]
        cx, cy = (min(xs) + max(xs)) / 2.0, (min(ys) + max(ys)) / 2.0
        ext = max(1.0, (abs(LIGHT[0]) * (max(xs) - min(xs)) + abs(LIGHT[1]) * (max(ys) - min(ys))) / 2.0)
        top = len(ramp) - 1
        for (x, y) in shape:
            if flat is not None:
                lvl = flat
            else:
                u = ((x - cx) * LIGHT[0] + (y - cy) * LIGHT[1]) / ext
                lvl = top / 2.0 + u * top * 0.42
                if (x - 1, y) not in shape or (x, y - 1) not in shape:
                    lvl += 0.9
                if (x + 1, y) not in shape or (x, y + 1) not in shape:
                    lvl -= 0.9
            self.px[(x, y)] = ramp[max(0, min(top, int(round(lvl))))] + (255,)
            self.free.discard((x, y))
            self.front.discard((x, y))

    def paint(self, shape, rgb):
        """Flat detail on top of what's there (no separation line)."""
        for p in shape:
            self.px[p] = rgb + (255,)
            self.free.discard(p)

    def glow(self, shape, rgba_at):
        """Free-floating light. rgba_at(x, y) -> (r, g, b, a) or None."""
        for p in shape:
            c = rgba_at(*p)
            if c:
                if p in self.front or (p in self.px and p not in self.free):
                    self.front.add(p)
                self.px[p] = c
                self.free.add(p)

    def image(self):
        im = Image.new('RGBA', (self.w, self.h), (0, 0, 0, 0))
        solid = {p for p in self.px if p not in self.free or p in self.front}
        for (x, y) in solid:
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = (x + d[0], y + d[1])
                if q not in solid and 0 <= q[0] < self.w and 0 <= q[1] < self.h:
                    im.putpixel(q, INK + (255,))
        for (x, y), c in self.px.items():
            if 0 <= x < self.w and 0 <= y < self.h:
                if (x, y) in self.free and im.getpixel((x, y))[3]:
                    continue  # the outline wins over a glow behind it
                im.putpixel((x, y), c)
        return im


def smear(c, pivot, r0, r1, a_tail, a_head, rgb):
    """A blade's arc of light: bright at a_head, fading back to a_tail."""
    lo, hi = min(a_tail, a_head), max(a_tail, a_head)
    span = (hi - lo) or 1.0
    shape = {}
    for y in range(int(pivot[1] - r1) - 1, int(pivot[1] + r1) + 2):
        for x in range(int(pivot[0] - r1) - 1, int(pivot[0] + r1) + 2):
            dx, dy = x - pivot[0], y - pivot[1]
            d = math.hypot(dx, dy)
            if not r0 <= d <= r1:
                continue
            ang = math.degrees(math.atan2(-dx, dy)) % 360.0
            for a in (ang, ang + 360.0, ang - 360.0):
                if lo <= a <= hi:
                    k = (a - lo) / span if a_head > a_tail else (hi - a) / span  # 1 at the head
                    edge = (d - r0) / (r1 - r0)                                  # 1 at the tip
                    k *= 0.35 + 0.65 * edge
                    # the tail thins out in a dither instead of a soft fade
                    if k < 0.3 and (x + y) % 2:
                        break
                    if k < 0.12:
                        break
                    shape[(x, y)] = k
                    break

    def at(x, y):
        k = shape[(x, y)]
        if k > 0.72:
            return (255, 255, 255, 255)
        if k > 0.45:
            return tuple(int(v + (255 - v) * 0.5) for v in rgb) + (255,)
        return rgb + (255,)
    c.glow(set(shape), at)


def sheet(frames, path, preview=None, cols=4, scale=4, bg=(30, 18, 48)):
    w, h = frames[0].size
    out = Image.new('RGBA', (w * len(frames), h), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        out.paste(f, (i * w, 0))
    out.save(path)
    if preview:
        rows = (len(frames) + cols - 1) // cols
        pv = Image.new('RGBA', (w * cols, h * rows), bg + (255,))
        for i, f in enumerate(frames):
            pv.alpha_composite(f, ((i % cols) * w, (i // cols) * h))
        pv.resize((pv.width * scale, pv.height * scale), Image.NEAREST).save(preview)
