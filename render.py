#!/usr/bin/env python3
"""Render entry.png for the news-image-20261204 make.fun entry (v2: world map + pins).

One-image summary of Friday 4 December 2026 world news: masthead, date bar,
top-story ticker, a stylised world map with numbered pins for 11 locations,
a pin legend, and a three-column wire brief for the rest of the day.
Deterministic: fixed layout, system fonts, no randomness, no network.
The shipped main.py is standard-library only (the grader has no PIL);
this file is the drawing program that produced the committed entry.png.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (26, 26, 26)
PAPER = (250, 248, 243)
RULE = (26, 26, 26)
RED = (178, 24, 36)
GREY = (92, 92, 92)
CARD = (255, 255, 255)
OCEAN = (185, 205, 219)
LAND = (238, 233, 216)
LANDLINE = (122, 106, 79)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def T(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)


def TW(s, font):
    return d.textlength(s, font=font)


# ---------------- masthead ----------------
T(512, 8, "THE GLOBAL WIRE", F(FS, 54), anchor="ma")
T(512, 66, "One image, one day: the world on Friday 4 December 2026", F(FR, 15), GREY, "ma")
d.rectangle([0, 92, W, 128], fill=INK)
T(512, 110, "FRIDAY  4  DECEMBER  2026", F(FB, 25), (255, 255, 255), "mm")
T(28, 110, "Vol. 1  No. 4", F(FR, 13), (200, 200, 200), "lm")
T(996, 110, "29 stories · 6 continents", F(FR, 13), (200, 200, 200), "rm")

# ---------------- top story ticker ----------------
T(28, 146, "TOP STORY", F(FB, 15), RED, "lm")
T(140, 146, "SAROV, RUSSIA - Blast at a nuclear weapons centre kills five scientists;", F(FB, 14.5), INK, "lm")
T(140, 166, "Moscow blames falling drone debris. The victims are named as Polyakov, Vetrov,", F(FR, 13.5), INK, "lm")
T(140, 184, "Samarin, Kolesnikov and Bragin; the centre director is among the injured.", F(FR, 13.5), INK, "lm")
d.line([24, 200, 1000, 200], fill=RULE, width=2)

# ---------------- world map ----------------
MX0, MY0, MX1, MY1 = 24, 208, 1000, 540
LON0, LON1 = -180.0, 180.0
LAT1, LAT0 = 80.0, -62.0  # top, bottom


def proj(lon, lat):
    x = MX0 + (lon - LON0) / (LON1 - LON0) * (MX1 - MX0)
    y = MY0 + (LAT1 - lat) / (LAT1 - LAT0) * (MY1 - MY0)
    return (x, y)


d.rectangle([MX0, MY0, MX1, MY1], fill=OCEAN)
for lon in range(-150, 180, 30):  # graticule
    x, _ = proj(lon, 0)
    d.line([x, MY0, x, MY1], fill=(168, 192, 208), width=1)
for lat in range(-60, 80, 20):
    _, y = proj(0, lat)
    d.line([MX0, y, MX1, y], fill=(168, 192, 208), width=1)

# Stylised continent outlines (lon, lat), hand-drawn for a flat newspaper map.
LANDS = [
    # North America (clean clockwise loop: north coast, east coast, Gulf,
    # Panama, then back up the Pacific coast)
    [(-165, 60), (-155, 59), (-146, 61), (-140, 64), (-136, 69), (-126, 70), (-114, 68),
     (-103, 68), (-95, 69), (-90, 68), (-85, 67), (-82, 64), (-84, 60), (-88, 57), (-90, 54),
     (-88, 51), (-84, 50), (-80, 51), (-77, 53), (-74, 56), (-70, 58), (-66, 59), (-62, 56),
     (-60, 52), (-63, 49), (-65, 46), (-67, 44), (-69, 44), (-70, 42), (-72, 41), (-74, 39),
     (-75, 37), (-77, 35), (-79, 33), (-80, 31), (-81, 28), (-80, 25), (-82, 23), (-85, 21),
     (-89, 21), (-92, 19), (-95, 17), (-93, 15), (-89, 14), (-86, 12), (-83, 10), (-79, 9),
     (-81, 11), (-84, 12), (-87, 14), (-90, 14), (-94, 15), (-97, 16), (-98, 19), (-101, 21),
     (-104, 23), (-106, 25), (-108, 28), (-110, 30), (-112, 32), (-115, 33), (-118, 34),
     (-121, 36), (-123, 39), (-124, 43), (-125, 46), (-127, 49), (-130, 52), (-133, 55),
     (-137, 58), (-143, 60), (-150, 61), (-157, 60), (-162, 59)],
    # Baja California & Cuba
    [(-109, 23), (-110, 24), (-112, 27), (-114, 30), (-115, 32), (-113, 31), (-111, 28), (-109, 25)],
    [(-85, 23), (-80, 23), (-75, 20), (-74, 20), (-79, 22), (-84, 22)],
    # Greenland
    [(-46, 60), (-42, 63), (-36, 66), (-28, 68), (-21, 70), (-19, 74), (-24, 78), (-32, 80),
     (-44, 80), (-52, 77), (-56, 72), (-54, 66), (-52, 62)],
    # South America
    [(-78, 7), (-72, 12), (-64, 10), (-58, 8), (-52, 5), (-50, 0), (-44, -3), (-38, -5),
     (-35, -8), (-39, -13), (-40, -20), (-46, -24), (-50, -29), (-54, -34), (-58, -38),
     (-62, -39), (-63, -42), (-65, -45), (-66, -48), (-67, -51), (-69, -53), (-71, -54),
     (-73, -50), (-74, -44), (-73, -37), (-72, -31), (-70, -22), (-70, -18), (-74, -15),
     (-77, -11), (-79, -7), (-81, -4), (-80, 0), (-78, 3)],
    # Africa
    [(-6, 35), (0, 36), (9, 37), (11, 34), (19, 32), (28, 31), (32, 31), (34, 28), (37, 23),
     (39, 19), (41, 15), (43, 12), (48, 11), (51, 12), (46, 6), (42, -1), (40, -7), (40, -13),
     (37, -19), (34, -24), (30, -30), (24, -34), (19, -35), (17, -32), (15, -28), (13, -19),
     (12, -13), (13, -6), (10, -2), (9, 4), (5, 5), (-1, 5), (-7, 4), (-12, 8), (-16, 12),
     (-17, 15), (-16, 20), (-15, 25), (-13, 28), (-10, 31)],
    # Madagascar
    [(44, -16), (47, -13), (50, -15), (49, -19), (47, -23), (45, -25), (44, -22), (43, -18)],
    # Europe
    [(-10, 36), (-9, 40), (-9, 43), (-3, 44), (-1, 46), (-3, 48), (-1, 49), (0, 51), (3, 52),
     (5, 53), (7, 54), (8, 56), (7, 57), (10, 58), (12, 56), (18, 56), (20, 54), (23, 55),
     (24, 58), (27, 59), (29, 60), (28, 64), (25, 68), (22, 70), (16, 69), (12, 65), (11, 62),
     (7, 61), (5, 59), (5, 58), (8, 57), (10, 55), (14, 54), (18, 52), (22, 51), (24, 50),
     (28, 48), (30, 46), (29, 44), (27, 41), (23, 40), (22, 38), (23, 36), (25, 36), (27, 38),
     (28, 41), (26, 44), (22, 45), (18, 44), (14, 45), (12, 44), (15, 41), (18, 40), (17, 38),
     (16, 39), (14, 41), (11, 44), (8, 44), (6, 43), (3, 42), (0, 39), (-1, 38), (-2, 37)],
    # Britain & Ireland
    [(-5, 50), (-3, 52), (-4, 54), (-3, 56), (-4, 58), (-6, 58), (-7, 55), (-6, 53), (-5, 51)],
    [(-10, 52), (-8, 55), (-6, 55), (-7, 53), (-9, 52)],
    # Asia (incl. Arabia, India, SE Asia)
    [(30, 41), (36, 41), (40, 43), (44, 46), (47, 50), (46, 55), (42, 60), (38, 64), (45, 66),
     (55, 68), (66, 69), (75, 72), (85, 73), (95, 76), (104, 77), (112, 74), (122, 73), (132, 71),
     (142, 72), (152, 70), (162, 69), (172, 66), (179, 65), (179, 62), (168, 61), (160, 60),
     (158, 55), (156, 51), (150, 50), (143, 49), (141, 45), (140, 40), (136, 36), (131, 34),
     (129, 33), (126, 38), (122, 38), (120, 34), (121, 30), (122, 27), (119, 24), (113, 22),
     (109, 20), (108, 16), (106, 10), (104, 8), (101, 9), (99, 13), (97, 15), (94, 17),
     (92, 16), (91, 22), (89, 22), (87, 21), (85, 19), (81, 16), (80, 14), (77, 8), (76, 10),
     (73, 16), (72, 20), (69, 22), (66, 25), (61, 25), (58, 26), (54, 27), (51, 29), (49, 30),
     (50, 26), (54, 25), (57, 24), (59, 22), (58, 21), (55, 17), (52, 15), (48, 14), (44, 12),
     (43, 12), (41, 15), (39, 20), (37, 25), (35, 29), (36, 32), (36, 36), (33, 36), (30, 36),
     (28, 37), (30, 39)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 36), (141, 39), (142, 43), (143, 44),
     (141, 42), (139, 38), (136, 35), (133, 34), (131, 33)],
    # Indonesia / New Guinea (simplified islands)
    [(95, 5), (99, 2), (103, -2), (106, -5), (103, -4), (98, 1), (95, 3)],
    [(109, 1), (112, 3), (116, 5), (119, 3), (118, -1), (114, -3), (110, -2)],
    [(106, -6), (111, -6), (114, -7), (114, -9), (107, -8)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (146, -9), (141, -7), (136, -6), (132, -3)],
    # Australia
    [(113, -22), (114, -27), (115, -32), (117, -35), (123, -34), (129, -32), (133, -32),
     (135, -35), (138, -35), (140, -38), (144, -38), (147, -38), (150, -37), (152, -33),
     (153, -29), (153, -25), (150, -22), (146, -19), (143, -15), (142, -11), (141, -15),
     (139, -18), (136, -15), (135, -12), (133, -11), (130, -12), (127, -14), (123, -17),
     (119, -20), (115, -21)],
    # New Zealand
    [(167, -45), (170, -43), (172, -41), (174, -39), (176, -38), (175, -40), (173, -42),
     (170, -44), (168, -46)],
]
for poly in LANDS:
    pts = [proj(lon, lat) for lon, lat in poly]
    d.polygon(pts, fill=LAND, outline=LANDLINE, width=1)

# pins: (lon, lat)
PINS = [
    (-112.1, 33.4),   # 1 Phoenix
    (-77.0, 38.9),    # 2 Washington
    (-82.4, 23.1),    # 3 Havana
    (-0.1, 51.5),     # 4 London
    (43.2, 55.0),     # 5 Sarov
    (34.3, 31.4),     # 6 Gaza
    (54.4, 24.4),     # 7 Abu Dhabi
    (116.4, 39.9),    # 8 Beijing
    (127.0, 37.6),    # 9 Seoul
    (138.0, -3.0),    # 10 Papua
    (151.2, -33.9),   # 11 Sydney
]
for i, (lon, lat) in enumerate(PINS, 1):
    x, y = proj(lon, lat)
    d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=RED, outline=(255, 255, 255), width=3)
    T(x, y + 1, str(i), F(FB, 13), (255, 255, 255), "mm")
d.rectangle([MX0, MY0, MX1, MY1], outline=RULE, width=2)
T(MX1 - 8, MY1 - 8, "Pins mark where the day happened", F(FR, 11), (70, 80, 90), "rs")

# ---------------- pin legend ----------------
LEGEND = [
    "PHOENIX - TSMC's $100bn Arizona push",
    "WASHINGTON - jobs shrink; Bolton jailed",
    "HAVANA - US drops leaflets over Cuba",
    "LONDON - fake Burnham-Macron call",
    "SAROV - nuclear centre blast kills 5",
    "GAZA - 500-troop force in 60 days",
    "ABU DHABI - F1 title showdown set",
    "BEIJING - Kim Jong Un visits China",
    "SEOUL - Yoon sentence cut to 19 yrs",
    "PAPUA - unrest death toll hits 62",
    "SYDNEY - 39C heat, total fire ban",
    "+ 17 more in the wires below",
]
LX = [28, 356, 684]
for i, s in enumerate(LEGEND):
    cx = LX[i % 3]
    cy = 552 + (i // 3) * 24
    d.ellipse([cx, cy - 8, cx + 16, cy + 8], fill=RED)
    T(cx + 8, cy + 1, str(i + 1) if i < 11 else "+", F(FB, 10), (255, 255, 255), "mm")
    T(cx + 22, cy, s, F(FB, 11.5), INK, "lm")
d.line([24, 644, 1000, 644], fill=RULE, width=2)

# ---------------- the wires ----------------
T(28, 658, "THE WIRES - THE REST OF THE DAY IN BRIEF", F(FB, 15), INK, "lm")
WIRES = [
    ("SEOUL TALKS", "Nvidia's Jensen Huang meets President Lee and business leaders in Seoul; AI tie-ups expected."),
    ("HISTORY", "Trump pardons jazz legend Billie Holiday, 66 years after her death, at the White House."),
    ("CALIFORNIA", "Trump and Newsom to share a stage at the Reagan Forum on 5 December, organisers confirm."),
    ("MADRID", "Exiled Venezuelan opposition figure Edmundo Gonzalez returns home after 15 months."),
    ("NEW YORK", "Wall Street's top regulator floats all-night stock trading; decision due within months."),
    ("THE HAGUE", "ICC judges set the Duterte crimes-against-humanity trial to open on 14 September 2027."),
    ("YANGON", "Protests at the ICJ as Myanmar answers the Rohingya genocide case; ruling due in 2027."),
    ("SEOUL", "Korea's Operation Whale: the navy hunts a live WWII-era mine found off Busan harbour."),
    ("KYIV", "Ukraine says Russian military losses have passed 1.3 million since the 2022 invasion."),
    ("BEIRUT", "Israel strikes Hezbollah targets in south Beirut; Lebanon reports 14 people killed."),
    ("BAGHDAD", "Thousands at Friday prayers call on the next government to resist US pressure on Iraq."),
    ("BANJUL", "Gambia's parliament backs marble voting for the 2026 election, rejecting paper ballots."),
    ("BOUGAINVILLE", "Independence vote counting begins; result due 19 December after a peaceful poll."),
    ("PARIS", "France hands back the remains of 13 Malagasy resistance fighters killed in 1947."),
    ("OTTAWA", "Carney keeps Canada's 2035 climate target but drops the oil and gas emissions cap."),
    ("GABORONE", "Botswana's 2,488-carat Star diamond goes on display ahead of a planned 2027 sale."),
    ("ANTARCTICA", "Satellites count 220,000 Mawson Coast penguins; the colony is stable, researchers say."),
]
COLS = [WIRES[0:6], WIRES[6:12], WIRES[12:17]]
for ci, col in enumerate(COLS):
    x = 28 + ci * 328
    y = 682
    for tag, body in col:
        T(x, y, tag, F(FB, 11), RED)
        words, lines, cur = body.split(), [], ""
        for w_ in words:
            if TW(cur + " " + w_, F(FR, 11.5)) > 308 and cur:
                lines.append(cur)
                cur = w_
            else:
                cur = (cur + " " + w_).strip()
        if cur:
            lines.append(cur)
        for li, ln in enumerate(lines[:2]):
            T(x, y + 14 + li * 13, ln, F(FR, 11.5))
        y += 47

# ---------------- footer ----------------
d.line([24, 972, 1000, 972], fill=RULE, width=2)
T(512, 984, "Sources: BBC News, Reuters and Al Jazeera reports dated 4 December 2026. Every item was reported that day.", F(FR, 11.5), GREY, "ma")
T(512, 1002, "Drawn in code for make.fun news-image-20261204 - no photographs; map is a stylised outline, not to scale.", F(FR, 11.5), GREY, "ma")

img.save("/output/entry.png", optimize=True)
print("saved /output/entry.png")
