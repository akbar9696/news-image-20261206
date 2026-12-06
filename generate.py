#!/usr/bin/env python3
"""Draw THE WORLD TODAY - Sunday 6 December 2026 as a 1024x1024 PNG.

One day's world news in one newspaper front page. Every story was first
reported on Sunday 6 December 2026 in at least one time zone, verified
against at least two sources where a second source exists. Stories first
reported on 2-5 December appear only in the DATE-CHECK strip, as
deliberately excluded. Deterministic: two runs write byte-identical PNGs.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 14
CW = W - 2 * MARGIN  # 996

PAPER = (246, 241, 230)
INK = (22, 21, 19)
SOFT = (107, 103, 95)
RULE = (22, 21, 19)
RED = (163, 22, 33)
NAVY = (27, 58, 92)
TEAL = (15, 91, 77)
GOLD = (146, 106, 12)
SKY = (38, 90, 140)
GREEN = (31, 111, 63)
AMBER = (176, 124, 4)
PANEL = (255, 253, 247)
PANEL_LINE = (201, 193, 176)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_O = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"  # no oblique face installed

BAD = []


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(draw, text, fnt, width):
    """Wrap text to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, fnt, width, min_size, path):
    """Shrink font until text fits on one line; record BAD if it cannot."""
    size = fnt.size
    cur = fnt
    while draw.textlength(text, font=cur) > width and size > min_size:
        size -= 1
        cur = ImageFont.truetype(path, size)
    if draw.textlength(text, font=cur) > width:
        BAD.append("overflow: %r" % text)
    return cur


def fit_lines(draw, text, fnt, width, max_lines, min_size, path):
    """Shrink font until text wraps to at most max_lines; record BAD if not."""
    size = fnt.size
    cur = fnt
    lines = tw(draw, text, cur, width)
    while len(lines) > max_lines and size > min_size:
        size -= 1
        cur = ImageFont.truetype(path, size)
        lines = tw(draw, text, cur, width)
    if len(lines) > max_lines:
        BAD.append("overflow-lines: %r" % text)
    return cur, lines


def badge(draw, x, y, label):
    """Draw a certainty chip; returns its right edge."""
    fill = {"OFFICIAL": GREEN, "REPORTED": NAVY, "CLAIM": AMBER}[label]
    fnt = font(SANS_B, 8)
    w = int(draw.textlength(label, font=fnt)) + 8
    draw.rounded_rectangle([x, y, x + w, y + 11], radius=2, fill=fill)
    draw.text((x + 4, y + 1), label, font=fnt, fill=(255, 255, 255))
    return x + w


# ---------------------------------------------------------------- scenes
def scene_spy(d, x, y, s):
    """MI6: night map with markers and a big toll figure."""
    d.rectangle([x, y, x + s, y + s], fill=NAVY)
    for cx, cy, r in ((18, 22, 2), (44, 14, 1), (96, 30, 2), (112, 70, 1),
                      (30, 96, 2), (88, 108, 1), (120, 44, 1), (60, 60, 1)):
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=(255, 255, 255))
    # rough map outline, kept in the upper two-thirds
    pts = [(x + 34, y + 30), (x + 52, y + 22), (x + 78, y + 26),
           (x + 100, y + 38), (x + 96, y + 58), (x + 104, y + 72),
           (x + 84, y + 84), (x + 58, y + 78), (x + 40, y + 82),
           (x + 30, y + 64), (x + 22, y + 48)]
    d.polygon(pts, outline=(255, 255, 255), width=2)
    for cx, cy in ((52, 42), (74, 50), (86, 66), (44, 66)):
        d.ellipse([x + cx - 4, y + cy - 4, x + cx + 4, y + cy + 4],
                  fill=RED, outline=(255, 255, 255), width=1)
    d.rectangle([x, y + s - 30, x + s, y + s], fill=(13, 32, 56))
    f = font(SANS_B, 24)
    d.text((x + 8, y + s - 28), "600K+", font=f, fill=(255, 255, 255))


def scene_rocket(d, x, y, s):
    """NROL-132: Falcon 9 climbing past a satellite."""
    d.rectangle([x, y, x + s, y + s], fill=(12, 20, 38))
    for cx, cy, r in ((14, 18, 2), (40, 30, 1), (70, 12, 1), (110, 24, 2),
                      (100, 60, 1), (20, 70, 1), (52, 96, 1), (118, 100, 2)):
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=(255, 255, 255))
    # satellite top right
    d.rectangle([x + 84, y + 18, x + 112, y + 34], fill=(212, 175, 55))
    d.rectangle([x + 66, y + 22, x + 84, y + 30], fill=SKY)
    d.rectangle([x + 112, y + 22, x + 128, y + 30], fill=SKY)
    # rocket body, diagonal
    d.polygon([(x + 52, y + 118), (x + 66, y + 118), (x + 70, y + 62),
               (x + 59, y + 44), (x + 48, y + 62)], fill=(240, 240, 240))
    d.polygon([(x + 59, y + 44), (x + 70, y + 62), (x + 48, y + 62)],
              fill=RED)
    d.polygon([(x + 48, y + 62), (x + 52, y + 118), (x + 40, y + 108)],
              fill=(180, 180, 180))
    d.polygon([(x + 66, y + 118), (x + 70, y + 62), (x + 82, y + 108)],
              fill=(180, 180, 180))
    # flame
    d.polygon([(x + 52, y + 118), (x + 66, y + 118), (x + 59, y + s - 2)],
              fill=(255, 176, 32))
    d.rectangle([x + 54, y + 84, x + 64, y + 92], fill=NAVY)


def scene_ship(d, x, y, s):
    """South China Sea: coast-guard ship firing a water cannon."""
    d.rectangle([x, y, x + s, y + s], fill=(173, 216, 230))
    d.ellipse([x + 96, y + 10, x + 122, y + 36], fill=(255, 214, 64))
    # water arcs from the cannon, kept inside the scene box
    for r, wd in ((26, 3), (34, 2), (42, 2)):
        d.arc([x + 66 - r, y + 54 - r, x + 66 + r, y + 54 + r],
              start=205, end=335, fill=(255, 255, 255), width=wd)
    d.rectangle([x, y + 96, x + s, y + s], fill=(24, 84, 130))
    d.polygon([(x + 14, y + 96), (x + 118, y + 96), (x + 104, y + 78),
               (x + 26, y + 78)], fill=(40, 40, 40))
    d.rectangle([x + 34, y + 56, x + 66, y + 78], fill=(240, 240, 240))
    d.rectangle([x + 40, y + 62, x + 48, y + 70], fill=NAVY)
    d.rectangle([x + 54, y + 62, x + 60, y + 70], fill=NAVY)
    d.line([x + 66, y + 62, x + 84, y + 52], fill=(40, 40, 40), width=4)
    d.line([x + 84, y + 52, x + 96, y + 44], fill=(40, 40, 40), width=2)
    for wx in (8, 40, 76, 108):
        d.line([x + wx, y + 108, x + wx + 16, y + 108], fill=(255, 255, 255),
               width=2)


def scene_talks(d, x, y, s):
    """Doha Forum: flags, a podium and a warning mark."""
    d.rectangle([x, y, x + s, y + s], fill=(16, 64, 58))
    # three flags on poles
    for fx, fc in ((22, (128, 0, 32)), (58, (255, 255, 255)),
                   (94, (212, 175, 55))):
        d.line([x + fx, y + 18, x + fx, y + 78], fill=(255, 255, 255),
               width=3)
        d.polygon([(x + fx, y + 18), (x + fx + 26, y + 24),
                   (x + fx, y + 30)], fill=fc)
    # podium
    d.polygon([(x + 40, y + 84), (x + 92, y + 84), (x + 86, y + 118),
               (x + 46, y + 118)], fill=(212, 175, 55))
    d.rectangle([x + 58, y + 78, x + 74, y + 84], fill=(240, 240, 240))
    # warning mark
    d.ellipse([x + 96, y + 92, x + 126, y + 122], fill=RED,
              outline=(255, 255, 255), width=2)
    d.text((x + 108, y + 96), "!", font=font(SANS_B, 22),
           fill=(255, 255, 255))


def scene_ball(d, x, y, s):
    """SEC final: football, goalpost and a gold trophy."""
    d.rectangle([x, y, x + s, y + s], fill=(36, 122, 63))
    for gy in (26, 52, 78, 104):
        d.line([x, y + gy, x + s, y + gy], fill=(255, 255, 255), width=2)
    # goalpost
    d.line([x + 16, y + 18, x + 16, y + 66], fill=(255, 214, 64), width=4)
    d.line([x + 116, y + 18, x + 116, y + 66], fill=(255, 214, 64), width=4)
    d.line([x + 16, y + 18, x + 116, y + 18], fill=(255, 214, 64), width=4)
    # football
    d.ellipse([x + 34, y + 74, x + 92, y + 108], fill=(122, 72, 32),
              outline=(255, 255, 255), width=2)
    d.line([x + 48, y + 91, x + 78, y + 91], fill=(255, 255, 255), width=2)
    for lx in (54, 63, 72):
        d.line([x + lx, y + 86, x + lx, y + 96], fill=(255, 255, 255),
               width=2)
    # trophy
    d.polygon([(x + 96, y + 84), (x + 124, y + 84), (x + 120, y + 104),
               (x + 100, y + 104)], fill=(212, 175, 55))
    d.arc([x + 90, y + 84, x + 102, y + 98], start=90, end=270,
          fill=(212, 175, 55), width=3)
    d.arc([x + 118, y + 84, x + 130, y + 98], start=270, end=90,
          fill=(212, 175, 55), width=3)
    d.rectangle([x + 104, y + 104, x + 116, y + 112], fill=(212, 175, 55))
    d.rectangle([x + 98, y + 112, x + 122, y + 116], fill=(212, 175, 55))


SCENES = {"spy": scene_spy, "rocket": scene_rocket,
          "ship": scene_ship, "ball": scene_ball, "talks": scene_talks}


def draw_scene(name, s):
    """Render a TOP scene at its native 130px, then scale to s.

    Scenes are drawn with hard-coded coordinates up to ~130px, so they
    are drawn once on a scratch image and resized (NEAREST keeps the
    flat look) instead of being redrawn at a smaller size.
    """
    tmp = Image.new("RGB", (131, 131), (0, 0, 0))
    td = ImageDraw.Draw(tmp)
    SCENES[name](td, 0, 0, 130)
    return tmp.resize((s, s), Image.NEAREST)


# ---------------------------------------------------------------- map
# Schematic world map ("WHERE IT HAPPENED"): continents as flat blobs
# in equirectangular projection, red numbered pins on the day's main
# story locations. Coordinates are (lon, lat).
MAP_X, MAP_Y, MAP_W, MAP_H = MARGIN, 825, 330, 110


def _mx(lon):
    return MAP_X + (lon + 180.0) / 360.0 * MAP_W


def _my(lat):
    return MAP_Y + (76.0 - lat) / 132.0 * MAP_H


CONTINENTS = [
    [(-168, 65), (-150, 70), (-128, 71), (-108, 68), (-95, 64),
     (-85, 60), (-75, 55), (-70, 45), (-76, 35), (-81, 26),
     (-88, 21), (-97, 16), (-105, 20), (-112, 25), (-117, 32),
     (-124, 40), (-132, 52), (-145, 60), (-158, 58), (-165, 62)],
    [(-80, 10), (-72, 12), (-62, 9), (-52, 4), (-42, -3), (-35, -8),
     (-40, -18), (-48, -27), (-58, -34), (-66, -40), (-71, -35),
     (-73, -25), (-76, -15), (-80, -3)],
    [(-17, 15), (-16, 24), (-10, 30), (-5, 35), (5, 37), (10, 35),
     (20, 32), (30, 31), (35, 28), (43, 12), (51, 10), (48, 2),
     (40, -8), (35, -18), (30, -28), (20, -35), (15, -30), (12, -18),
     (13, -8), (9, 4), (4, 6), (-8, 4), (-14, 8)],
    [(-10, 36), (-8, 43), (-2, 48), (2, 51), (6, 54), (10, 58),
     (18, 56), (22, 58), (28, 60), (32, 64), (42, 68), (55, 68),
     (68, 72), (85, 75), (105, 76), (125, 72), (145, 72), (162, 70),
     (178, 65), (170, 60), (160, 55), (158, 50), (142, 44), (140, 38),
     (130, 34), (127, 33), (122, 30), (120, 22), (110, 18), (105, 8),
     (100, 7), (96, 14), (90, 22), (85, 19), (80, 13), (77, 8),
     (73, 18), (67, 24), (61, 25), (57, 27), (52, 28), (49, 30),
     (44, 34), (41, 38), (36, 36), (30, 36), (26, 38), (22, 40),
     (18, 42), (14, 44), (10, 44), (6, 42), (2, 40), (-2, 37),
     (-6, 36)],
    [(113, -22), (114, -30), (116, -34), (124, -33), (130, -32),
     (136, -35), (140, -38), (146, -39), (150, -37), (153, -32),
     (150, -26), (146, -19), (142, -11), (137, -12), (135, -15),
     (130, -13), (126, -14), (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (-1, 51)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41),
     (143, 43), (141, 44), (139, 40), (137, 37), (133, 34)],
    [(-45, 60), (-38, 62), (-28, 66), (-22, 70), (-28, 74), (-38, 76),
     (-50, 74), (-55, 68), (-52, 63)],
]

# (number, lon, lat, label, label dx, label dy, anchor)
# Label offsets are hand-tuned so no two labels or pins collide.
MAP_PINS = [
    (1, -120.6, 34.6, "Vandenberg", -22, 9, "left"),
    (2, -84.4, 33.7, "Atlanta", 8, -4, "left"),
    (3, -0.1, 51.5, "London", 8, -4, "left"),
    (4, 51.5, 25.3, "Doha", -8, 9, "left"),
    (5, 116.7, 20.7, "Pratas", 8, -4, "left"),
    (6, 115.2, -8.6, "Bali", -14, 11, "left"),
    (7, 125.6, -8.5, "Dili", 14, 11, "left"),
    (8, 77.2, 28.6, "Delhi", -12, -13, "left"),
]


def draw_map(d):
    """Draw the WHERE IT HAPPENED mini world map inside its panel."""
    d.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H],
                fill=(214, 231, 238), outline=PANEL_LINE, width=1)
    land = (150, 172, 150)
    for poly in CONTINENTS:
        pts = [(_mx(lon), _my(lat)) for lon, lat in poly]
        d.polygon(pts, fill=land)
    f_lab = font(SANS_B, 7)
    f_num = font(SANS_B, 7)
    for num, lon, lat, label, dx, dy, anchor in MAP_PINS:
        px, py = int(_mx(lon)), int(_my(lat))
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                  outline=(255, 255, 255), width=1)
        n = str(num)
        d.text((px - d.textlength(n, font=f_num) / 2, py - 4), n,
               font=f_num, fill=(255, 255, 255))
        lx = px + dx
        if anchor == "right":
            lx -= d.textlength(label, font=f_lab)
        d.text((lx, py + dy), label, font=f_lab, fill=INK)


def ten_scene(d, x, y, kind, color):
    """38x38 coloured scene panel with a white pictogram (TEN rows)."""
    d.rectangle([x, y, x + 38, y + 38], fill=color)
    w = (255, 255, 255)
    if kind == "ball":
        d.ellipse([x + 5, y + 5, x + 33, y + 33], outline=w, width=3)
        d.line([x + 19, y + 5, x + 19, y + 33], fill=w, width=2)
        d.line([x + 5, y + 19, x + 33, y + 19], fill=w, width=2)
    elif kind == "trophy":
        d.polygon([(x + 11, y + 6), (x + 27, y + 6), (x + 25, y + 20),
                   (x + 13, y + 20)], fill=w)
        d.rectangle([x + 17, y + 20, x + 21, y + 27], fill=w)
        d.rectangle([x + 11, y + 27, x + 27, y + 31], fill=w)
    elif kind == "chart":
        for bx, bh in ((7, 12), (16, 20), (25, 28)):
            d.rectangle([x + bx, y + 33 - bh, x + bx + 7, y + 33], fill=w)
    elif kind == "capitol":
        d.polygon([(x + 4, y + 16), (x + 19, y + 6), (x + 34, y + 16)],
                  fill=w)
        d.rectangle([x + 7, y + 16, x + 31, y + 33], fill=w)
        for cx in (11, 17, 23):
            d.rectangle([x + cx, y + 20, x + cx + 3, y + 30],
                        fill=color)
    elif kind == "globe":
        d.ellipse([x + 5, y + 5, x + 33, y + 33], outline=w, width=3)
        d.line([x + 5, y + 19, x + 33, y + 19], fill=w, width=2)
        d.arc([x + 12, y + 5, x + 26, y + 33], start=270, end=90, fill=w,
              width=2)
    elif kind == "flag":
        d.line([x + 9, y + 5, x + 9, y + 33], fill=w, width=3)
        d.polygon([(x + 9, y + 5), (x + 32, y + 11), (x + 9, y + 18)],
                  fill=w)
    elif kind == "car":
        d.rectangle([x + 4, y + 19, x + 34, y + 27], fill=w)
        d.polygon([(x + 10, y + 19), (x + 14, y + 11), (x + 25, y + 11),
                   (x + 29, y + 19)], fill=w)
        d.ellipse([x + 8, y + 27, x + 14, y + 33], fill=w)
        d.ellipse([x + 24, y + 27, x + 30, y + 33], fill=w)
    elif kind == "bat":
        d.line([x + 24, y + 5, x + 12, y + 25], fill=w, width=5)
        d.ellipse([x + 6, y + 22, x + 18, y + 34], outline=w, width=3)
    elif kind == "book":
        d.rectangle([x + 6, y + 6, x + 32, y + 32], outline=w, width=3)
        d.line([x + 19, y + 6, x + 19, y + 32], fill=w, width=2)
    else:  # star
        d.polygon([(x + 19, y + 4), (x + 23, y + 14), (x + 34, y + 14),
                   (x + 25, y + 21), (x + 28, y + 32), (x + 19, y + 25),
                   (x + 10, y + 32), (x + 13, y + 21), (x + 4, y + 14),
                   (x + 15, y + 14)], fill=w)


def icon(d, x, y, kind, color):
    """Tiny 16x16 pictogram for a TEN row."""
    if kind == "ball":
        d.ellipse([x + 1, y + 1, x + 15, y + 15], outline=color, width=2)
        d.line([x + 8, y + 2, x + 8, y + 14], fill=color, width=1)
        d.line([x + 2, y + 8, x + 14, y + 8], fill=color, width=1)
    elif kind == "trophy":
        d.polygon([(x + 4, y + 2), (x + 12, y + 2), (x + 11, y + 9),
                   (x + 5, y + 9)], fill=color)
        d.rectangle([x + 7, y + 9, x + 9, y + 12], fill=color)
        d.rectangle([x + 4, y + 12, x + 12, y + 14], fill=color)
    elif kind == "chart":
        for bx, bh in ((2, 5), (6, 9), (10, 13)):
            d.rectangle([x + bx, y + 14 - bh, x + bx + 3, y + 14], fill=color)
    elif kind == "capitol":
        d.rectangle([x + 2, y + 6, x + 14, y + 14], fill=color)
        d.polygon([(x + 1, y + 6), (x + 8, y + 1), (x + 15, y + 6)],
                  fill=color)
    elif kind == "globe":
        d.ellipse([x + 1, y + 1, x + 15, y + 15], outline=color, width=2)
        d.line([x + 1, y + 8, x + 15, y + 8], fill=color, width=1)
        d.arc([x + 4, y + 1, x + 12, y + 15], start=270, end=90, fill=color,
              width=1)
    elif kind == "flag":
        d.line([x + 3, y + 1, x + 3, y + 15], fill=color, width=2)
        d.polygon([(x + 3, y + 1), (x + 14, y + 4), (x + 3, y + 8)],
                  fill=color)
    elif kind == "car":
        d.rectangle([x + 1, y + 8, x + 15, y + 12], fill=color)
        d.polygon([(x + 4, y + 8), (x + 6, y + 4), (x + 11, y + 4),
                   (x + 13, y + 8)], fill=color)
        d.ellipse([x + 3, y + 12, x + 6, y + 15], fill=color)
        d.ellipse([x + 10, y + 12, x + 13, y + 15], fill=color)
    elif kind == "bat":
        d.line([x + 10, y + 1, x + 5, y + 11], fill=color, width=3)
        d.ellipse([x + 2, y + 9, x + 8, y + 15], outline=color, width=2)
    elif kind == "book":
        d.rectangle([x + 2, y + 2, x + 14, y + 14], outline=color, width=2)
        d.line([x + 8, y + 2, x + 8, y + 14], fill=color, width=1)
    else:  # star
        d.polygon([(x + 8, y + 1), (x + 10, y + 6), (x + 15, y + 6),
                   (x + 11, y + 9), (x + 13, y + 14), (x + 8, y + 11),
                   (x + 3, y + 14), (x + 5, y + 9), (x + 1, y + 6),
                   (x + 6, y + 6)], fill=color)


# ---------------------------------------------------------------- data
# TOP 4: (scene, kicker, headline, why, source, badge)
TOP = [
    ("spy", "DEFENCE · UKRAINE",
     "MI6: 600,000+ Russian troops killed in Ukraine",
     "Spy chief Metreweli, in Doha, puts Russian dead at 600,000 and "
     "casualties over 1.6m — the highest Western toll yet.",
     "CNN · AP", "OFFICIAL"),
    ("rocket", "SPACE · USA",
     "SpaceX launches spy satellites NROL-132",
     "Falcon 9 lifts the 16th batch of NRO reconnaissance satellites "
     "from Vandenberg — the base's 81st launch of 2026.",
     "SpaceX · DVIDS", "OFFICIAL"),
    ("ship", "SOUTH CHINA SEA",
     "China fires water cannon at Philippine vessel",
     "Beijing says its coast guard used water cannon on a Philippine "
     "ship that neared its survey vessel east of the Pratas Islands.",
     "Reuters", "REPORTED"),
    ("talks", "MIDDLE EAST · DOHA",
     "Leaders warn of 'no clear exit' from US–Iran war",
     "Doha voices fear the war has no end in sight as the Strait of "
     "Hormuz stays shut; Guterres presses for freedom of navigation.",
     "Ynet · QNC News", "REPORTED"),
]

# TEN: (icon, colour, headline, why, source, badge)
TEN = [
    ("ball", RED, "Barça 4–1 Celta; Raphinha reaches 100 club goals",
     "Raphinha's brace seals an eighth straight win; Barça nine clear of Real Madrid.",
     "Reuters", "REPORTED"),
    ("globe", RED, "Hormuz 'to stay shut until US meets terms'",
     "Tehran links reopening the strait to US concessions; oil and shipping stay on edge.",
     "Dunya", "REPORTED"),
    ("book", GOLD, "Malala gives Rs750m for girls' education",
     "Nobel laureate's fund backs girls' schooling in Pakistan; Rs750m pledged.",
     "Dunya", "OFFICIAL"),
    ("chart", GOLD, "Bali forum closes with a $194bn pipeline",
     "New Asia Forum draws 2,500 delegates; energy takes $124bn, with 30+ MoUs signed.",
     "Newswire · Caixin", "REPORTED"),
    ("capitol", NAVY, "Timor-Leste passes 2027 budget of $2.568bn",
     "Parliament approves it 42–0, with 23 abstentions; non-oil growth put at 4.6%.",
     "Govt of Timor-Leste", "OFFICIAL"),
    ("globe", TEAL, "Doha Forum, day two: Yemen and Libya on agenda",
     "Leaders continue talks on 'Redefining Global Trust'; 6,750 people from 126 nations.",
     "QNC News", "REPORTED"),
    ("flag", RED, "Modi closes police chiefs' summit, heads to Madurai",
     "DGP conference ends in Tirupati; PM to pray at Thiruparankundram at 4.45 p.m.",
     "New Kerala", "REPORTED"),
    ("ball", RED, "SEC final: Georgia v Texas, last title game",
     "No. 1 Bulldogs face No. 3 Longhorns in Atlanta in the 35th and final SEC Championship.",
     "USA Today", "REPORTED"),
    ("car", RED, "F1 finale tonight: Hadjar on maiden pole",
     "Red Bull's Hadjar, 21, starts first in Abu Dhabi; Antonelli beside him on the grid.",
     "Sky Sports", "REPORTED"),
    ("bat", TEAL, "Mushtaq Ali final: Baroda v Andhra today",
     "Andhra chase a first title in Nagpur at 4.30 p.m. IST; Baroda seek a third.",
     "Khel Now", "REPORTED"),
]

# REGIONS: (tag, text, source) — one line each, two columns
REGIONS = [
    ("NBA", "Pistons v Celtics in Cup quarter-final Game 2 today", "Sportradar"),
    ("LA LIGA", "Villarreal 3–1 Sociedad; Rayo 2–1 Levante", "Alfath"),
    ("LA LIGA", "Deportivo win 2–1 at Racing", "Alfath"),
    ("CHESS", "Game 10 today; Sindarov leads Gukesh 5½–3½", "Ferz"),
    ("PAKISTAN", "12th polio case of 2026 found in Bannu", "Dunya"),
    ("FOOTBALL", "Brentford hold Man City 1–1", "Sportradar"),
    ("PAKISTAN", "Imran, Bushra £190m appeals heard on 9 Dec", "Dunya"),
    ("PAKISTAN", "Bushra Bibi refuses eye surgery in prison", "Dunya"),
    ("FOOTBALL", "Forest 0–0 Brighton", "OneFootball"),
    ("PAKISTAN", "Shehbaz offers Islamabad to host Iran–US talks", "Dunya"),
    ("IRAN", "Shehbaz meets Pezeshkian at ECO talks in Tehran", "Dunya"),
    ("EUROPE", "EU, US 'yet to agree' on Russia talks", "VOV"),
    ("ASIA", "Thailand, Cambodia set date for sea survey", "VOV"),
    ("IRAN", "President urges a fresh round of US talks", "VOV"),
    ("INDIA", "Mahaparinirvan Diwas: 71st Ambedkar anniversary", "LearnWithVinod"),
    ("INDIA", "Delhi to get 400 new creche centres", "ANI"),
    ("USA", "Democrats seek Iran-war leverage in shutdown talks", "SimpleLife"),
    ("INDIA", "Top court to hear election-chief pleas on 8 Dec", "Jagran"),
    ("INDIA", "Modi to visit Canada 11–12 Dec for trade deal", "Jagran"),
    ("QATAR", "Doha Forum closes with workshops on Monday", "QNC"),
    ("INDIA", "US reset chance after Democrat midterm surge", "Weekly Blitz"),
    ("EUROPE", "Tyne-Wear derby: Newcastle v Sunderland today", "Reuters"),
    ("QATAR", "Kuwait FM joins world leaders at Doha Forum", "Arab Times"),
]

# BY THE NUMBERS: (big, label)
NUMBERS = [
    ("600,000+", "Russian troops killed, MI6 says"),
    ("$194bn", "Bali investment pipeline"),
    ("100", "Raphinha's Barça goals"),
    ("$2.568bn", "Timor-Leste 2027 budget"),
    ("16th", "NROL spy-satellite batch"),
    ("58", "laps in Abu Dhabi finale"),
]

# DATE-CHECK: (text, date first reported) — deliberately excluded
DATECHECK = [
    ("Fort Hood execution", "5 Dec"), ("China tunnel fire, 26 dead", "5 Dec"),
    ("Saudi stops Houthi missile", "5 Dec"), ("Pakistan mine attack, 8 dead", "5 Dec"),
    ("Kyiv hit, 2 dead", "5 Dec"), ("US F-16 down near Hormuz", "5 Dec"),
    ("Waltz named press secretary", "4 Dec"), ("US jobs −6,000; Nvidia −8%", "4 Dec"),
    ("RBI repo rate to 6%", "4 Dec"), ("Tunisia boat sinks, 23 dead", "4 Dec"),
    ("Henna on UNESCO list", "3 Dec"), ("Chess Game 9: Sindarov 5½–3½", "4 Dec"),
    ("China space-weapon test", "4 Dec"), ("KL Rahul ODI vice-captain", "5 Dec"),
    ("NBA Cup: Spurs, Hawks advance", "5 Dec"), ("Man Utd 3–1 Coventry", "5 Dec"),
    ("Chelsea 3–0 Liverpool", "5 Dec"), ("Putin 'unlikely' at G20 Doral", "4 Dec"),
    ("Lagarde to lead WEF", "4 Dec"), ("Kim back from China trip", "4 Dec"),
    ("Sarov fire, 5 dead", "4 Dec"), ("Fortnite Avengers season", "5 Dec"),
    ("Nvidia 50% H200 claim", "2 Dec"), ("SpiceJet flights in doubt", "5 Dec"),
]


def section_head(d, x, y, w, title, right=""):
    f = font(SANS_B, 11)
    d.text((x, y), title, font=f, fill=INK)
    if right:
        fr = font(SANS, 10)
        d.text((x + w - d.textlength(right, font=fr), y + 1), right,
               font=fr, fill=SOFT)
    d.line([x, y + 15, x + w, y + 15], fill=RULE, width=2)


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    y = MARGIN
    d.line([MARGIN, y, W - MARGIN, y], fill=RULE, width=3)
    f_title = font(SERIF_B, 54)
    t = "THE WORLD TODAY"
    d.text(((W - d.textlength(t, font=f_title)) / 2, y + 4), t, font=f_title,
           fill=INK)
    f_date = font(SERIF_B, 32)
    t = "SUNDAY 6 DECEMBER 2026"
    d.text(((W - d.textlength(t, font=f_date)) / 2, y + 60), t, font=f_date,
           fill=RED)
    # region chips: story counts per bucket (same convention as the
    # 29 Nov winner: each story counted once, culture as a bucket)
    chips = [("N. AMERICA 4", NAVY), ("EUROPE 8", RED),
             ("MIDDLE EAST 8", TEAL), ("SOUTH ASIA 12", (120, 60, 10)),
             ("S.E. ASIA 3", (90, 90, 30)), ("E. ASIA 1", SKY),
             ("CULTURE 1", (100, 60, 110))]
    f_chip = font(SANS_B, 9)
    widths = [int(d.textlength(c[0], font=f_chip)) + 12 for c in chips]
    total = sum(widths) + 6 * (len(chips) - 1)
    cx = (W - total) // 2
    cy = y + 92
    for (label, fill), w in zip(chips, widths):
        d.rounded_rectangle([cx, cy, cx + w, cy + 14], radius=3, fill=fill)
        d.text((cx + 6, cy + 2), label, font=f_chip, fill=(255, 255, 255))
        cx += w + 6
    f_tick = font(SANS_B, 12)
    t = "MI6: 600,000 dead  ·  SpaceX launches NROL-132  ·  China fires water cannon"
    d.text(((W - d.textlength(t, font=f_tick)) / 2, y + 108), t,
           font=f_tick, fill=RED)
    f_tag = font(SANS_O, 10)
    t = "Every story first reported on Sunday 6 December 2026 — in at least one time zone"
    d.text(((W - d.textlength(t, font=f_tag)) / 2, y + 121), t, font=f_tag,
           fill=SOFT)
    d.line([MARGIN, y + 133, W - MARGIN, y + 133], fill=RULE, width=3)

    # ---- TOP 4 (2x2)
    top_y = 151
    pw, ph, gap = 493, 116, 10
    for i, (scene, kicker, head, why, src, bdg) in enumerate(TOP):
        px = MARGIN + (i % 2) * (pw + gap)
        py = top_y + (i // 2) * (ph + 6)
        d.rectangle([px, py, px + pw, py + ph], fill=PANEL,
                    outline=PANEL_LINE, width=1)
        img.paste(draw_scene(scene, ph - 2), (px + 1, py + 1))
        tx = px + ph + 8
        twd = pw - ph - 14
        d.text((tx, py + 6), kicker, font=font(SANS_B, 10), fill=RED)
        fh, lines = fit_lines(d, head, font(SANS_B, 15), twd, 2, 12, SANS_B)
        ly = py + 20
        for ln in lines:
            d.text((tx, ly), ln, font=fh, fill=INK)
            ly += fh.size + 1
        fw, wlines = fit_lines(d, why, font(SANS, 11), twd, 2, 10, SANS)
        for ln in wlines:
            d.text((tx, ly), ln, font=fw, fill=(60, 57, 51))
            ly += fw.size + 1
        sy = py + ph - 16
        fs = font(SANS, 9)
        d.text((tx, sy), src, font=fs, fill=SOFT)
        bw = int(d.textlength(bdg, font=font(SANS_B, 8))) + 8
        badge(d, px + pw - 6 - bw, sy - 1, bdg)

    # ---- THE TEN
    ten_y = 397
    section_head(d, MARGIN, ten_y, CW, "THE TEN",
                 "numbered 1–10 · source + certainty on every story")
    cell_w, cell_h = 493, 41
    for i, (kind, color, head, why, src, bdg) in enumerate(TEN):
        cx = MARGIN + (i % 2) * (cell_w + gap)
        cy = ten_y + 20 + (i // 2) * cell_h
        d.rectangle([cx, cy, cx + cell_w, cy + cell_h - 2], fill=PANEL,
                    outline=PANEL_LINE, width=1)
        d.text((cx + 3, cy + 13), "%d." % (i + 1), font=font(SANS_B, 11),
               fill=SOFT)
        ten_scene(d, cx + 20, cy + 1, kind, color)
        tx = cx + 64
        twd = cell_w - 70
        fh = fit(d, head, font(SANS_B, 12), twd - 62, 10, SANS_B)
        d.text((tx, cy + 2), head, font=fh, fill=INK)
        bw = int(d.textlength(bdg, font=font(SANS_B, 8))) + 8
        badge(d, cx + cell_w - 6 - bw, cy + 3, bdg)
        fw = fit(d, why, font(SANS, 10), twd, 9, SANS)
        d.text((tx, cy + 17), why, font=fw, fill=(60, 57, 51))
        d.text((tx, cy + 30), src, font=font(SANS_O, 8), fill=SOFT)

    # ---- REGIONS
    reg_y = 628
    section_head(d, MARGIN, reg_y, CW, "AROUND THE WORLD",
                 "one line each · region first")
    row_h = 13
    left = REGIONS[:12]
    right = REGIONS[12:]
    for col, items in ((0, left), (1, right)):
        x = MARGIN + col * (cell_w + gap)
        for j, (tag, text, src) in enumerate(items):
            ry = reg_y + 20 + j * row_h
            ft = font(SANS_B, 10)
            d.text((x, ry), tag, font=ft, fill=RED)
            tx = x + int(d.textlength(tag + "  ", font=ft))
            rest = text + " (" + src + ")"
            # width available: column width minus tag width
            avail = (MARGIN + cell_w) - tx if col == 0 else (W - MARGIN) - tx
            fr = fit(d, rest, font(SANS, 10), avail, 8, SANS)
            d.text((tx, ry), rest, font=fr, fill=INK)

    # ---- WHERE IT HAPPENED (mini world map) + BY THE NUMBERS
    num_y = 809
    section_head(d, MARGIN, num_y, MAP_W, "WHERE IT HAPPENED",
                 "pins mark the day's main stories")
    section_head(d, MARGIN + MAP_W + 10, num_y, CW - MAP_W - 10,
                 "BY THE NUMBERS")
    draw_map(d)
    nx0 = MARGIN + MAP_W + 10
    nbw = (CW - MAP_W - 10 - 2 * 6) // 3
    nbh = 52
    for i, (big, label) in enumerate(NUMBERS):
        bx = nx0 + (i % 3) * (nbw + 6)
        by = num_y + 16 + (i // 3) * (nbh + 6)
        d.rectangle([bx, by, bx + nbw, by + nbh], fill=NAVY)
        fb = fit(d, big, font(SANS_B, 16), nbw - 10, 11, SANS_B)
        d.text((bx + (nbw - d.textlength(big, font=fb)) / 2, by + 6), big,
               font=fb, fill=(255, 255, 255))
        fl = fit(d, label, font(SANS, 9), nbw - 8, 8, SANS)
        d.text((bx + (nbw - d.textlength(label, font=fl)) / 2, by + 30),
               label, font=fl, fill=(255, 255, 255))

    # ---- DATE-CHECK
    dc_y = 943
    section_head(
        d, MARGIN, dc_y, CW,
        "DATE-CHECK — BIG STORIES LEFT OUT ON PURPOSE",
        "first reported 2–5 December, not today")
    col_w = CW // 6
    for i, (text, when) in enumerate(DATECHECK):
        col, row = i % 6, i // 6
        x = MARGIN + col * col_w
        y = dc_y + 20 + row * 11
        item = text + " — " + when
        fi = fit(d, item, font(SANS, 8), col_w - 6, 7, SANS)
        d.text((x, y), item, font=fi, fill=SOFT)

    # ---- footer (legend only; sources are named on every story)
    fy = 1008
    d.line([MARGIN, fy, W - MARGIN, fy], fill=RULE, width=2)
    f_leg = font(SANS_B, 9)
    lx = MARGIN
    for label, fill in (("OFFICIAL", GREEN), ("REPORTED", NAVY),
                        ("CLAIM", AMBER)):
        bx = badge(d, lx, fy + 5, label)
        lx = bx + 4
        txt = {"OFFICIAL": "an authority's own word",
               "REPORTED": "carried by named outlets",
               "CLAIM": "one side's word, unverified"}[label]
        ft = font(SANS, 9)
        d.text((lx, fy + 5), txt, font=ft, fill=SOFT)
        lx += int(d.textlength(txt, font=ft)) + 14

    if BAD:
        print("BAD=%d" % len(BAD))
        for b in BAD:
            print("  " + b)
    else:
        print("BAD=0")
    return img


if __name__ == "__main__":
    img = draw()
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)
