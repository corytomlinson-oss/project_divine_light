"""Act II stand-in enemy sprites (Milestone 25b): recolors of existing
hand-placed enemies, so every new enemy has its own file and name until the
Act II art pass (Milestone 27) draws them properly.

Each recolor maps every color's lightness onto a new ramp (keeping the
outline black-violet and keeping glow pixels as glow), so the shading of
the original survives.

    python build_act2_enemies.py      (from this folder)
"""
import colorsys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ENEMIES = HERE.parent / "enemies"
OUTLINE = (26, 20, 32)
GLOWS = {(170, 80, 220), (220, 150, 255)}  # the Unraveling's violet glow, kept


def ramp_recolor(src, dst, dark, light, glow=None, sat_keep=0.25):
    """Every opaque pixel's lightness picks a color between `dark` and
    `light` (RGB); a little of the original saturation/hue survives."""
    im = Image.open(ENEMIES / f"{src}.png").convert("RGBA")
    out = []
    for r, g, b, a in im.getdata():
        if a == 0 or (r, g, b) == OUTLINE:
            out.append((r, g, b, a))
            continue
        if (r, g, b) in GLOWS or (r > 160 and b > 200 and g < 160):
            gc = glow or (r, g, b)
            out.append(gc + (a,))
            continue
        h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        t = min(1.0, max(0.0, (l - 0.08) / 0.8))
        base = tuple(dark[i] + (light[i] - dark[i]) * t for i in range(3))
        orig = (r, g, b)
        mixed = tuple(int(base[i] * (1 - sat_keep * s) + orig[i] * sat_keep * s) for i in range(3))
        out.append(mixed + (a,))
    im.putdata(out)
    im.save(ENEMIES / f"{dst}.png")
    print("wrote", dst, im.size)


ICE_DARK, ICE_LIGHT = (36, 60, 104), (214, 236, 252)
# The regular Act II enemies are hand-placed since Milestone 33: build_act2_regulars.py;
# the mini-bosses, the Ice Knight and the Act II hunts: build_act2_batch2.py.
# The Northern Tundra (README "Tundra Kingdom")
# The Frozen Citadel's guard, boss and the boss's summoned knights
# (the kingdom boss's sprite is hand-placed since Milestone 27: build_act2_bosses.py)

# The Duskara Wastes (25c; README "Desert Kingdom")
SAND_DARK, SAND_LIGHT = (92, 60, 34), (236, 204, 146)
# The Sunken Sanctum's guard and boss
# (the kingdom boss's sprite is hand-placed since Milestone 27: build_act2_bosses.py)

# The Sand Viper: a coiled snake, hand-placed (no Act I enemy reads as one).
SNAKE = [
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "..............kkkk......",
    ".............kGGGGk.....",
    "............kGYGGYGk....",
    "............kGGGGGGk....",
    ".............kGGGGk.....",
    "..............kGGkr.....",
    "..............kGGk.r....",
    ".............kGGgk......",
    "............kGGgk.......",
    "......kkkkkkGGgk........",
    ".....kGGGGGGGGgkkkkk....",
    "....kGgggggGGGGGGGGGk...",
    "....kGkkkkkgggggggGGk...",
    "...kGgk....kkkkkkkgGk...",
    "...kGk..kkkkkkkk..kGk...",
    "...kGgkkGGGGGGGGkkgGk...",
    "....kGGGGggggggGGGGk....",
    ".....kkgggggggggggk.....",
    ".......kkkkkkkkkkk......",
    "........................",
    "........................",
    "........................",
]
PAL = {".": (0, 0, 0, 0), "k": (26, 20, 32, 255), "G": (176, 156, 70, 255), "g": (128, 104, 44, 255),
       "Y": (255, 230, 90, 255), "r": (200, 40, 50, 255)}
frames = []
for shift in (0, 1):
    im = Image.new("RGBA", (24, 32))
    for y, row in enumerate(SNAKE):
        for x, ch in enumerate(row):
            yy = y - shift if y < 19 else y  # the head bobs on frame 2
            if 0 <= yy < 32 and ch != ".":
                im.putpixel((x, yy), PAL[ch])
    frames.append(im)
sheet = Image.new("RGBA", (48, 32))
sheet.paste(frames[0], (0, 0))
sheet.paste(frames[1], (24, 0))
sheet.save(ENEMIES / "sand_viper.png")
print("wrote sand_viper", sheet.size)

# The Selavon Coast (25d; README "Coastal Kingdom")
# The Drowned Fortress's guard and boss
# (the kingdom boss's sprite is hand-placed since Milestone 27: build_act2_bosses.py)

# Act II side-quest hunts (26)

# Act III (28a; README "The Blighted Maw") - void-touched stand-ins until 30
ramp_recolor("void_sentinel", "null_sentinel", (20, 16, 28), (150, 140, 170), glow=(220, 150, 255))
ramp_recolor("corrupted_scholar", "unraveled_soul", (40, 20, 60), (200, 170, 240), glow=(255, 255, 255))
ramp_recolor("shade_wisp", "entropy_shade", (10, 6, 20), (110, 80, 150), glow=(220, 150, 255))
ramp_recolor("cursed_paladin", "architect's_thrall", (24, 10, 36), (160, 110, 200), glow=(255, 120, 200))
ramp_recolor("hollow_warden", "hollow_custodian", (30, 26, 36), (170, 160, 180), glow=(220, 150, 255))

# Act III side-quest hunts (29)
ramp_recolor("cursed_paladin", "oathbreaker", (16, 16, 22), (150, 150, 170), glow=(255, 120, 200))
ramp_recolor("cutpurse", "grave_robber", (40, 36, 34), (180, 170, 150), glow=(220, 150, 255))

# (Vorath is hand-placed since Milestone 30: build_act3_bosses.py)
