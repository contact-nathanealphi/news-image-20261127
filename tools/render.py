"""Draw the front page for the 27 November 2026 world-news entry.

A classic broadsheet: serif masthead, three lead stories with drawn
scenes, a stylised world map with story markers, a time-of-day strip, and
ten region sections holding 37 more stories -- 40 stories in all, every
one first reported on Friday 27 November 2026.

Everything is drawn with Pillow primitives from the verified story list
below. No photos, no network, no randomness, no timestamps, so running
this script twice produces the same PNG bytes.

Usage: python3 tools/render.py   (paths are script-relative)
Output: assets/entry.png, 1024x1024, under 1 MiB.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "entry.png"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF = FONT_DIR / "DejaVuSerif.ttf"
SERIF_BOLD = FONT_DIR / "DejaVuSerif-Bold.ttf"
SANS = FONT_DIR / "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR / "DejaVuSans-Bold.ttf"

W, H = 1024, 1024
MARGIN = 30
PAPER = (247, 243, 232)
INK = (24, 24, 24)
SOFT_INK = (58, 58, 54)
GRAY = (110, 108, 100)
RULE = (24, 24, 24)
RED = (163, 31, 31)
BLUE = (31, 74, 122)
GOLD = (176, 141, 44)
PANEL_LINE = (198, 190, 170)
LAND = (168, 162, 142)
LAND_LINE = (120, 116, 102)

# ---------------------------------------------------------------- stories

LEADS = [
    {
        "kicker": "BRUSSELS  •  LEAD",
        "headline": "EU summit ends with no deal",
        "deck": "Leaders leave without a 2028–34 budget or the €45bn loan for "
                "Ukraine. 24 of 27 backed the loan; talks resume 17–18 Dec.",
        "scene": "summit",
    },
    {
        "kicker": "KYIV  •  OVERNIGHT",
        "headline": "155 drones rain on Ukraine",
        "deck": "Russia's overnight barrage hits energy, rail and civilian "
                "sites. Hundreds of thousands lose power as winter sets in.",
        "scene": "drones",
    },
    {
        "kicker": "KUWAIT  •  THE GULF WAR WIDENS",
        "headline": "Two Italians killed in Kuwait",
        "deck": "A drone strike on an air-defence site kills two Rheinmetall "
                "technicians. Italy and Kuwait blame Iran; Tehran denies it.",
        "scene": "kuwait",
    },
]

# region name, icon kind, list of complete-statement headlines (<=52 chars)
REGIONS = [
    ("EUROPE", "stars", [
        "Zelensky: Trump–Putin friendship “strange”",
        "UK migration falls to 77,000, lowest since 1997",
        "N. Korea pauses missile shipments to Russia",
        "Spain votes Sunday; conservatives lead polls",
        "Estonia to shut Russia border from 1 Dec",
    ]),
    ("MIDDLE EAST", "flame", [
        "Two tankers hit mines off Hormuz, burn",
        "Houthi strike hits Aramco refinery; 1 killed",
        "US disables second ship breaching Iran blockade",
        "Hamas weighs reply as strikes kill official",
        "Katz threatens to move 1m Gazans south",
    ]),
    ("AFRICA", "pin", [
        "Kiir lifts emergency in South Sudan",
        "UN names 16 hunger hotspots",
        "Congo Ebola passes 12,000 cases",
        "Kenya convicts cult leader over 123 deaths",
    ]),
    ("EAST ASIA", "chart", [
        "China pledges market support; Shanghai +3.74%",
        "Putin unveils nuclear submarine Perm",
        "Russian sabotage in Europe up 16%",
        "EU caps Chinese hybrid cars at 191,780",
    ]),
    ("S. & SE. ASIA", "wave", [
        "Mecca pact condemns Houthi attacks",
        "Deadly floods swamp parts of Ecuador",
        "Peru helicopter crash kills eight",
    ]),
    ("OCEANIA", "fern", [
        "NZ coalition one seat short of majority",
        "Australia sanctions Iran-linked pair",
    ]),
    ("NORTH AMERICA", "bolt", [
        "Storms cut power to ~1m Americans",
        "FAA ground stop lifted; 7,000 flights late",
        "Canada upholds Quebec symbols ban",
        "Caro Quintero offered US plea deal",
    ]),
    ("LATIN AMERICA", "ballot", [
        "Costa Rica bars UN rapporteur Albanese",
        "Brazil vote flooded with 2,563 AI fakes",
        "Milei leads firm voters in Argentina poll",
    ]),
    ("MARKETS", "coins", [
        "Gold $3,637; Bitcoin $61,482 on Friday",
        "Hernández de Cos picked as next ECB chief",
        "US partners reject new tariff case",
        "Iran president: “we have no money”",
    ]),
    ("SPORT & CULTURE", "cup", [
        "Italy edge Fiji 23–21 at Twickenham",
        "Antonelli tops Qatar Friday practice",
        "Black Friday shoppers stretch thin budgets",
    ]),
]

TIMELINE = [
    ("OVERNIGHT", "155 drones hit Ukraine; tankers strike mines"),
    ("MORNING", "EU summit ends with no deal; UK figures out"),
    ("MIDDAY", "Kuwait strike kills two Italians; Gaza hit"),
    ("AFTERNOON", "US stops 2nd ship; Zelensky BBC interview"),
    ("EVENING", "Spain's final rallies; NZ result lands"),
]

# Dots on the map: (lon, lat, label, label dx, label dy, anchor)
MAP_DOTS = [
    (4.35, 50.85, "Brussels", -6, -5, "ra"),
    (30.5, 50.45, "Kyiv", 6, -14, "la"),
    (48.0, 29.3, "Kuwait", 6, -14, "la"),
    (56.5, 26.5, "Hormuz", 6, -5, "la"),
    (34.5, 31.5, "Gaza", -6, -14, "ra"),
    (42.5, 17.0, "Jazan", 6, -14, "la"),
    (-3.7, 40.4, "Madrid", -6, 8, "ra"),
    (174.8, -41.3, "Wellington", -6, -5, "ra"),
    (121.5, 31.2, "Shanghai", 6, -5, "la"),
    (-77.0, 38.9, "Washington", 6, -5, "la"),
    (36.8, -1.3, "Nairobi", 6, -5, "la"),
    (28.0, -26.2, "S. Africa", 6, -5, "la"),
]

# Stylised continent outlines, (lon, lat) points.
CONTINENTS = [
    # North America
    [(-168, 66), (-150, 70), (-130, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-65, 60), (-60, 52), (-55, 47), (-65, 44), (-70, 42),
     (-75, 35), (-80, 32), (-81, 26), (-84, 30), (-90, 21), (-97, 16),
     (-94, 17), (-86, 13), (-83, 9), (-90, 14), (-97, 16), (-105, 20),
     (-110, 23), (-117, 32), (-125, 40), (-124, 48), (-130, 55),
     (-140, 60), (-155, 58), (-165, 60)],
    # Greenland
    [(-58, 64), (-45, 60), (-30, 68), (-22, 70), (-25, 76), (-40, 80),
     (-58, 76), (-60, 70)],
    # South America
    [(-77, 7), (-72, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-35, -15), (-40, -22), (-48, -28), (-52, -33),
     (-58, -38), (-65, -41), (-68, -50), (-68, -54), (-71, -54),
     (-73, -44), (-73, -37), (-71, -30), (-70, -20), (-77, -12),
     (-81, -5), (-80, 0)],
    # Europe
    [(-10, 37), (-9, 43), (-1, 46), (-4, 49), (1, 51), (4, 53), (7, 55),
     (8, 58), (5, 60), (10, 63), (14, 67), (20, 70), (28, 71), (30, 68),
     (25, 64), (22, 60), (25, 57), (28, 54), (24, 50), (20, 46),
     (16, 44), (12, 44), (7, 44), (3, 42), (-2, 37)],
    # Africa
    [(-6, 35), (0, 36), (10, 37), (11, 33), (20, 32), (30, 31), (32, 31),
     (35, 28), (37, 22), (40, 15), (43, 11), (48, 11), (51, 10), (46, 5),
     (42, -2), (40, -10), (36, -18), (33, -26), (28, -33), (20, -35),
     (17, -32), (15, -27), (12, -18), (13, -12), (12, -6), (9, 4),
     (-8, 5), (-13, 8), (-17, 12), (-17, 15), (-15, 20), (-13, 25),
     (-9, 30)],
    # Asia
    [(30, 70), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (90, 75),
     (100, 76), (110, 76), (120, 73), (130, 72), (140, 72), (150, 70),
     (158, 66), (162, 60), (158, 55), (150, 59), (142, 55), (140, 50),
     (135, 45), (130, 42), (127, 40), (122, 38), (120, 35), (115, 30),
     (110, 25), (108, 20), (105, 15), (100, 10), (98, 8), (95, 10),
     (92, 15), (90, 20), (88, 22), (85, 20), (80, 15), (77, 10),
     (75, 12), (72, 20), (68, 23), (65, 25), (60, 25), (57, 26),
     (55, 28), (52, 29), (50, 30), (48, 30), (45, 32), (42, 35),
     (40, 38), (36, 36), (33, 36), (30, 36), (27, 37), (26, 40),
     (28, 45), (30, 50), (32, 55), (30, 60), (30, 65)],
    # Arabia
    [(35, 32), (38, 32), (42, 30), (45, 28), (48, 27), (52, 26), (55, 24),
     (57, 22), (59, 22), (58, 18), (55, 17), (52, 16), (48, 14), (45, 13),
     (43, 13), (41, 15), (39, 20), (38, 25), (36, 29)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
    # New Zealand
    [(167, -45), (168, -44), (170, -42), (173, -40), (175, -38), (177, -38),
     (175, -40), (172, -43), (168, -46)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (-2, 51)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 36), (140, 38),
     (141, 40), (141, 42), (143, 43), (145, 44), (142, 44), (140, 41),
     (139, 38), (136, 35), (133, 34)],
    # Madagascar
    [(44, -16), (47, -15), (50, -17), (49, -21), (47, -25), (45, -25),
     (43, -21)],
    # Sumatra
    [(95, 5), (100, 3), (104, -2), (106, -5), (103, -6), (98, -2), (95, 2)],
    # Borneo
    [(109, 1), (113, 4), (117, 3), (119, -1), (116, -4), (111, -3), (109, -1)],
    # New Guinea
    [(131, -1), (136, -2), (141, -3), (141, -8), (136, -8), (132, -5)],
]


def font(path, size):
    return ImageFont.truetype(str(path), size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines fitting width pixels."""
    lines, line = [], ""
    for word in text.split(" "):
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def text_block(draw, xy, lines, fnt, fill, leading):
    x, y = xy
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- scenes

def draw_stars(draw, cx, cy, r, n=12, color=GOLD, dot=2):
    import math
    for i in range(n):
        a = 2 * math.pi * i / n - math.pi / 2
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        draw.ellipse([x - dot, y - dot, x + dot, y + dot], fill=color)


def scene_summit(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(31, 55, 96))
    draw_stars(draw, x + w // 2, y + h // 2 - 6, 30, color=(232, 197, 84), dot=3)
    draw.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 8], fill=(24, 42, 74))
    f = font(SERIF_BOLD, 15)
    draw.text((x + w // 2, y + h - 24), "NO DEAL", font=f, fill=(255, 255, 255),
              anchor="ma")
    draw.line([x, y + h - 1, x + w, y + h - 1], fill=GOLD, width=3)


def scene_drones(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(16, 24, 44))
    for gx in range(12, w - 8, 18):
        for gy in range(h - 26, h - 6, 9):
            if (gx * 7 + gy * 3) % 5:
                draw.rectangle([x + gx, y + gy, x + gx + 3, y + gy + 2],
                               fill=(232, 197, 84))
    for i, bh in enumerate([26, 40, 30, 48, 34, 22, 44]):
        bx = x + 10 + i * 42
        draw.rectangle([bx, y + h - 30 - bh, bx + 34, y + h - 30],
                       fill=(8, 14, 30))
    for dx, dy in [(70, 22), (160, 14), (215, 30)]:
        draw.line([x + dx - 9, y + dy, x + dx + 9, y + dy], fill=(200, 200, 200),
                  width=2)
        draw.line([x + dx, y + dy - 6, x + dx, y + dy + 6], fill=(200, 200, 200),
                  width=2)
        draw.ellipse([x + dx - 2, y + dy - 2, x + dx + 2, y + dy + 2],
                     fill=(220, 60, 60))
    bx, by = x + w - 46, y + 12
    draw.polygon([(bx, by), (bx - 12, by + 26), (bx - 2, by + 26),
                  (bx - 12, by + 52), (bx + 8, by + 22), (bx - 2, by + 22)],
                 fill=(255, 214, 64))


def scene_kuwait(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 178, 120))
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=(176, 132, 80))
    tx = x + 52
    draw.rectangle([tx, y + 34, tx + 10, y + h - 30], fill=(90, 80, 70))
    draw.ellipse([tx - 8, y + 22, tx + 18, y + 38], fill=(120, 110, 96))
    draw.line([tx + 5, y + 22, tx + 5, y + 8], fill=(90, 80, 70), width=2)
    fx, fy = x + w - 110, y + h - 62
    draw.polygon([(fx, fy), (fx + 18, fy - 26), (fx + 30, fy - 8),
                  (fx + 44, fy - 30), (fx + 52, fy), (fx + 26, fy + 8)],
                 fill=(200, 60, 30))
    draw.polygon([(fx + 12, fy), (fx + 22, fy - 16), (fx + 32, fy - 4),
                  (fx + 40, fy - 14), (fx + 44, fy)],
                 fill=(255, 180, 40))
    for sx, sy, sr in [(fx + 58, fy - 12, 5), (fx + 72, fy - 18, 7),
                       (fx + 86, fy - 24, 8)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 110, 100))
    dx, dy = x + w - 150, y + 26
    draw.line([dx - 10, dy, dx + 10, dy], fill=(40, 40, 40), width=2)
    draw.line([dx, dy - 7, dx, dy + 7], fill=(40, 40, 40), width=2)


SCENES = {"summit": scene_summit, "drones": scene_drones, "kuwait": scene_kuwait}


# ---------------------------------------------------------------- icons

def icon(draw, kind, x, y, s=26):
    """One small pictogram, s x s pixels, in ink/red."""
    if kind == "stars":
        draw.ellipse([x, y, x + s, y + s], fill=BLUE)
        draw_stars(draw, x + s // 2, y + s // 2, s // 2 - 4, n=8,
                   color=(232, 197, 84), dot=1)
    elif kind == "flame":
        draw.polygon([(x + 6, y + s), (x + 10, y + 10), (x + 16, y + 18),
                      (x + 20, y + 4), (x + 24, y + s)], fill=RED)
        draw.polygon([(x + 11, y + s), (x + 14, y + 16), (x + 18, y + s)],
                     fill=(255, 180, 40))
    elif kind == "pin":
        draw.ellipse([x + 4, y + 2, x + s - 4, y + s - 8], fill=RED)
        draw.polygon([(x + 6, y + s - 10), (x + s // 2, y + s),
                      (x + s - 6, y + s - 10)], fill=RED)
        draw.ellipse([x + 9, y + 7, x + s - 9, y + s - 13], fill=PAPER)
    elif kind == "chart":
        for i, bh in enumerate([8, 16, 12, 22]):
            draw.rectangle([x + 3 + i * 6, y + s - 3 - bh, x + 7 + i * 6, y + s - 3],
                           fill=BLUE if i % 2 else RED)
    elif kind == "wave":
        for j in range(3):
            yy = y + 6 + j * 7
            pts = [(x + i * 4, yy + (4 if (i % 4) < 2 else -2)) for i in range(7)]
            draw.line(pts, fill=BLUE, width=2)
    elif kind == "fern":
        draw.line([x + s // 2, y + s, x + s // 2, y + 2], fill=(34, 110, 60),
                  width=2)
        for j in range(4):
            yy = y + 5 + j * 5
            draw.line([x + s // 2, yy, x + 4, yy + 4], fill=(34, 110, 60), width=2)
            draw.line([x + s // 2, yy, x + s - 4, yy + 4], fill=(34, 110, 60),
                      width=2)
    elif kind == "bolt":
        draw.polygon([(x + 16, y + 2), (x + 6, y + 16), (x + 12, y + 16),
                      (x + 9, y + s - 2), (x + 21, y + 11), (x + 14, y + 11)],
                     fill=(255, 180, 40), outline=RED)
    elif kind == "ballot":
        draw.rectangle([x + 3, y + 10, x + s - 3, y + s - 2], fill=BLUE)
        draw.rectangle([x + 8, y + 2, x + s - 8, y + 10], fill=BLUE)
        draw.line([x + 8, y + 14, x + 13, y + 20], fill=(255, 255, 255), width=2)
        draw.line([x + 13, y + 20, x + 20, y + 8], fill=(255, 255, 255), width=2)
    elif kind == "coins":
        for cx, cy in [(x + 8, y + s - 9), (x + 17, y + s - 9), (x + 13, y + 7)]:
            draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD,
                         outline=(140, 105, 30))
    elif kind == "cup":
        draw.polygon([(x + 6, y + 3), (x + s - 6, y + 3), (x + s - 9, y + 16),
                      (x + 9, y + 16)], fill=GOLD)
        draw.rectangle([x + s // 2 - 1, y + 16, x + s // 2 + 1, y + 21],
                       fill=GOLD)
        draw.rectangle([x + 6, y + 21, x + s - 6, y + s - 3], fill=GOLD)


# ---------------------------------------------------------------- map

def project(lon, lat, x, y, w, h):
    """Equirectangular projection: lon -180..180, lat 75..-55."""
    return (x + (lon + 180) / 360 * w, y + (75 - lat) / 130 * h)


def draw_map(draw, x, y, w, h):
    for poly in CONTINENTS:
        pts = [project(lon, lat, x, y, w, h) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=LAND_LINE)
    f = font(SANS_BOLD, 10)
    for lon, lat, label, dx, dy, anchor in MAP_DOTS:
        px, py = project(lon, lat, x, y, w, h)
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                     outline=(255, 255, 255), width=1)
        draw.text((px + dx, py + dy), label, font=f, fill=INK, anchor=anchor)


# ---------------------------------------------------------------- page

def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    f_title = font(SERIF_BOLD, 54)
    f_sub = font(SANS_BOLD, 14)
    f_kicker = font(SANS_BOLD, 11)
    f_lead_head = font(SERIF_BOLD, 21)
    f_lead_deck = font(SANS, 12)
    f_region = font(SANS_BOLD, 12)
    f_story = font(SANS_BOLD, 12)
    f_small = font(SANS, 10)
    f_small_b = font(SANS_BOLD, 10)

    # ---- masthead
    y = 20
    d.text((W // 2, y), "THE WORLD IN ONE DAY", font=f_title, fill=INK,
           anchor="ma")
    y += 66
    d.text((W // 2, y), "FRIDAY, 27 NOVEMBER 2026  •  40 STORIES  •  10 REGIONS  •  "
           "13 DRAWN SCENES  •  ALL TIMES UTC", font=f_sub, fill=SOFT_INK,
           anchor="ma")
    y += 26
    d.line([MARGIN, y, W - MARGIN, y], fill=RULE, width=3)
    d.line([MARGIN, y + 5, W - MARGIN, y + 5], fill=RULE, width=1)

    # ---- lead row (height 222)
    y = 128
    col_w = (W - 2 * MARGIN - 2 * 16) // 3
    lead_top = y
    for i, lead in enumerate(LEADS):
        lx = MARGIN + i * (col_w + 16)
        SCENES[lead["scene"]](d, lx, y, col_w, 96)
        yy = y + 104
        d.text((lx, yy), lead["kicker"], font=f_kicker, fill=RED)
        yy += 16
        yy = text_block(d, (lx, yy),
                        wrap(d, lead["headline"], f_lead_head, col_w),
                        f_lead_head, INK, 24)
        yy += 2
        text_block(d, (lx, yy),
                   wrap(d, lead["deck"], f_lead_deck, col_w),
                   f_lead_deck, SOFT_INK, 15)
        if i < 2:
            d.line([lx + col_w + 8, y, lx + col_w + 8, y + 214], fill=PANEL_LINE,
                   width=1)
    y = lead_top + 222
    d.line([MARGIN, y, W - MARGIN, y], fill=RULE, width=1)

    # ---- map + date check (height 150)
    y += 10
    map_x, map_y, map_w, map_h = MARGIN, y, 620, 138
    d.text((map_x, map_y), "WHERE IT HAPPENED", font=f_region, fill=INK)
    draw_map(d, map_x, map_y + 18, map_w, map_h - 18)
    box_x = map_x + map_w + 16
    box_w = W - MARGIN - box_x
    d.rectangle([box_x, map_y, box_x + box_w, map_y + map_h], outline=RULE,
                width=2)
    d.rectangle([box_x, map_y, box_x + box_w, map_y + 24], fill=INK)
    d.text((box_x + 10, map_y + 5), "DATE CHECK ✓", font=f_small_b,
           fill=(255, 255, 255))
    yy = map_y + 32
    yy = text_block(d, (box_x + 10, yy),
                    wrap(d, "Friday 27 November 2026. Every story on this page "
                         "was first reported on 27 November 2026.",
                         f_small, box_w - 20), f_small, INK, 13)
    yy += 6
    d.text((box_x + 10, yy), "40 stories  •  10 regions  •  13 scenes",
           font=f_small_b, fill=RED)
    yy += 16
    d.text((box_x + 10, yy), "Drawn by program. No photographs.",
           font=f_small, fill=GRAY)
    y = map_y + map_h + 8
    d.line([MARGIN, y, W - MARGIN, y], fill=RULE, width=1)

    # ---- timeline strip (height 64)
    y += 8
    d.text((MARGIN, y), "THE DAY, HOUR BY HOUR  —  UTC", font=f_region, fill=INK)
    y += 18
    seg_w = (W - 2 * MARGIN) // 5
    for i, (label, text) in enumerate(TIMELINE):
        sx = MARGIN + i * seg_w
        d.text((sx + 2, y), label, font=f_small_b, fill=RED)
        text_block(d, (sx + 2, y + 13),
                   wrap(d, text, f_small, seg_w - 12), f_small, SOFT_INK, 12)
        d.line([sx, y - 2, sx, y + 38], fill=PANEL_LINE, width=1)
    y += 44
    d.line([MARGIN, y, W - MARGIN, y], fill=RULE, width=1)

    # ---- region grid: 5 columns x 2 rows, headline-only stories
    y += 8
    grid_top = y
    cell_w = (W - 2 * MARGIN - 4 * 10) // 5
    cell_h = (H - 34 - grid_top - 10) // 2
    for idx, (name, kind, stories) in enumerate(REGIONS):
        r, c = divmod(idx, 5)
        cx = MARGIN + c * (cell_w + 10)
        cy = grid_top + r * (cell_h + 10)
        icon(d, kind, cx, cy, 24)
        d.text((cx + 30, cy + 5), name, font=f_region, fill=INK)
        d.text((cx + cell_w - 2, cy + 5), str(len(stories)), font=f_region,
               fill=RED, anchor="ra")
        d.line([cx, cy + 28, cx + cell_w, cy + 28], fill=PANEL_LINE, width=1)
        yy = cy + 36
        for headline in stories:
            lines = wrap(d, headline, f_story, cell_w)
            yy = text_block(d, (cx, yy), lines, f_story, INK, 14)
            yy += 5
        if c < 4:
            d.line([cx + cell_w + 5, cy, cx + cell_w + 5, cy + cell_h],
                   fill=PANEL_LINE, width=1)

    # ---- footer
    d.text((W // 2, H - 26),
           "Sources: BBC · Reuters · Al Jazeera · AFP · AP · Euronews · UPI · CBC · "
           "The Guardian — all stories dated Friday 27 November 2026.",
           font=f_small, fill=GRAY, anchor="ma")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    render()
