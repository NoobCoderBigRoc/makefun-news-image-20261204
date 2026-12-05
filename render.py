#!/usr/bin/env python3
"""Render the front page for Friday 4 December 2026.

Draws a newspaper front page at 2x supersampling with PIL flat
illustrations, then downscales to 1024x1024 and writes entry.png
next to this file. Deterministic: no randomness, no timestamps,
fixed fonts, fixed palette.
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersampling factor
W = 1024 * S

INK = (26, 23, 18)
PAPER = (246, 239, 221)
CARD = (255, 253, 246)
RED = (179, 35, 27)
BLUE = (29, 78, 137)
GRAY = (96, 90, 78)
LIGHT = (232, 222, 196)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF_B = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Regular.ttf")
SANS_B = os.path.join(FONT_DIR, "liberation", "LiberationSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "liberation", "LiberationSans-Regular.ttf")
SANS_I = os.path.join(FONT_DIR, "liberation", "LiberationSans-Italic.ttf")


def F(path, size):
    return ImageFont.truetype(path, int(size * S))


def X(v):
    return int(v * S)


def wrap(d, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, fill, maxw, lh, max_lines=None):
    lines = wrap(d, text, font, X(maxw))
    if max_lines:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        d.text((X(x), X(y + i * lh)), ln, font=font, fill=fill)
    return y + len(lines) * lh


def centered(d, cx, y, text, font, fill):
    w = d.textlength(text, font=font)
    d.text((X(cx) - w / 2, X(y)), text, font=font, fill=fill)


def rect(d, box, **kw):
    d.rectangle([X(box[0]), X(box[1]), X(box[2]), X(box[3])], **kw)


def line(d, pts, **kw):
    d.line([(X(a), X(b)) for a, b in pts], **kw)


def ellipse(d, box, **kw):
    d.ellipse([X(box[0]), X(box[1]), X(box[2]), X(box[3])], **kw)


def poly(d, pts, **kw):
    d.polygon([(X(a), X(b)) for a, b in pts], **kw)


# ------------------------------------------------------------------
# Flat illustrations. Each draws inside the box (x, y, w, h) in units.
# ------------------------------------------------------------------

def ill_sarov(d, x, y, w, h):
    sky = (250, 226, 178)
    rect(d, (x, y, x + w, y + h), fill=sky)
    # explosion burst behind the towers
    cx, cy = x + w * 0.72, y + h * 0.34
    for r, col in ((30, (232, 90, 30)), (21, (245, 140, 40)), (13, (252, 196, 60))):
        poly(d, [(cx + r, cy), (cx + r * 0.3, cy - r * 0.3), (cx, cy - r),
                 (cx - r * 0.3, cy - r * 0.3), (cx - r, cy),
                 (cx - r * 0.3, cy + r * 0.3), (cx, cy + r),
                 (cx + r * 0.3, cy + r * 0.3)], fill=col)
    # smoke
    for sx, sy, sr in ((0.30, 0.20, 11), (0.38, 0.13, 8), (0.80, 0.16, 9)):
        ellipse(d, (x + w * sx - sr, y + h * sy - sr, x + w * sx + sr, y + h * sy + sr),
                fill=(150, 144, 132))
    ground = y + h * 0.78
    rect(d, (x, ground, x + w, y + h), fill=(110, 96, 74))
    # factory block
    rect(d, (x + w * 0.06, ground - h * 0.34, x + w * 0.52, ground), fill=(84, 92, 108))
    for i in range(4):
        rect(d, (x + w * (0.10 + i * 0.10), ground - h * 0.26,
                 x + w * (0.16 + i * 0.10), ground - h * 0.16), fill=(250, 214, 120))
    # dome
    d.pieslice([X(x + w * 0.16), X(ground - h * 0.62), X(x + w * 0.44), X(ground - h * 0.06)],
               180, 360, fill=(52, 110, 150))
    # cooling towers
    for tx in (0.58, 0.78):
        poly(d, [(x + w * tx, ground), (x + w * (tx + 0.03), ground - h * 0.42),
                  (x + w * (tx + 0.13), ground - h * 0.42), (x + w * (tx + 0.16), ground)],
             fill=(196, 190, 178))
        ellipse(d, (x + w * (tx + 0.03), ground - h * 0.47, x + w * (tx + 0.13),
                    ground - h * 0.37), fill=(226, 220, 206))
    # atom symbol on the factory
    ax, ay = x + w * 0.29, ground - h * 0.10
    ellipse(d, (ax - 3, ay - 3, ax + 3, ay + 3), fill=(255, 240, 180))


def ill_tsmc(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), fill=(250, 231, 188))  # desert sky
    ellipse(d, (x + w * 0.86, y + h * 0.06, x + w * 0.98, y + h * 0.30), fill=(248, 176, 60))
    ground = y + h * 0.80
    rect(d, (x, ground, x + w, y + h), fill=(214, 164, 102))
    # fab building
    rect(d, (x + w * 0.05, ground - h * 0.44, x + w * 0.55, ground), fill=(238, 242, 246))
    rect(d, (x + w * 0.05, ground - h * 0.44, x + w * 0.55, ground - h * 0.34), fill=BLUE)
    for i in range(5):
        rect(d, (x + w * (0.09 + i * 0.09), ground - h * 0.28,
                 x + w * (0.15 + i * 0.09), ground - h * 0.10), fill=(140, 190, 225))
    # crane
    cx0 = x + w * 0.60
    line(d, [(cx0, ground), (cx0, y + h * 0.10)], fill=(200, 90, 40), width=X(3))
    line(d, [(cx0, y + h * 0.10), (x + w * 0.95, y + h * 0.10)], fill=(200, 90, 40), width=X(3))
    line(d, [(x + w * 0.76, y + h * 0.10), (x + w * 0.76, ground - h * 0.52)],
         fill=(120, 110, 95), width=X(1.5))
    # the chip
    cs = h * 0.62
    chx, chy = x + w * 0.70, ground - cs * 0.72 - 6
    rect(d, (chx, chy, chx + cs, chy + cs * 0.72), fill=(30, 44, 66))
    for i in range(4):
        px = chx + cs * (0.14 + i * 0.22)
        line(d, [(px, chy - 5), (px, chy)], fill=(30, 44, 66), width=X(2.5))
        line(d, [(px, chy + cs * 0.72), (px, chy + cs * 0.72 + 5)], fill=(30, 44, 66), width=X(2.5))
    fnt = F(SANS_B, 10.5)
    tw = d.textlength("$100BN", font=fnt)
    d.text((X(chx + cs / 2) - tw / 2, X(chy + cs * 0.16)), "$100BN", font=fnt, fill=(255, 214, 90))


def ill_gaza(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), fill=(246, 224, 170))
    ellipse(d, (x + w * 0.05, y + h * 0.05, x + w * 0.20, y + h * 0.32), fill=(248, 176, 60))
    ground = y + h * 0.82
    rect(d, (x, ground, x + w, y + h), fill=(206, 172, 116))
    # tents
    for tx, col in ((0.10, (250, 250, 246)), (0.38, (214, 228, 240)), (0.64, (250, 250, 246))):
        bx = x + w * tx
        poly(d, [(bx, ground), (bx + w * 0.13, ground - h * 0.34), (bx + w * 0.26, ground)],
             fill=col, outline=INK)
        poly(d, [(bx + w * 0.10, ground), (bx + w * 0.13, ground - h * 0.20),
                  (bx + w * 0.16, ground)], fill=(120, 110, 95))
    # flag poles with small flags (the five contributing nations, abstract colours)
    cols = [(200, 40, 40), (30, 120, 60), (40, 80, 170), (240, 190, 40), (150, 40, 120)]
    for i, col in enumerate(cols):
        px = x + w * (0.16 + i * 0.17)
        line(d, [(px, ground - h * 0.52), (px, ground)], fill=INK, width=X(1.5))
        poly(d, [(px, ground - h * 0.52), (px + w * 0.09, ground - h * 0.47),
                  (px, ground - h * 0.42)], fill=col)


def ill_papua(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), fill=(206, 230, 196))
    # mountains
    poly(d, [(x, y + h * 0.62), (x + w * 0.30, y + h * 0.16), (x + w * 0.58, y + h * 0.62)],
         fill=(74, 128, 84))
    poly(d, [(x + w * 0.38, y + h * 0.62), (x + w * 0.68, y + h * 0.10), (x + w, y + h * 0.62)],
         fill=(56, 108, 70))
    # smoke plume over the far ridge
    for sx, sy, sr in ((0.78, 0.30, 7), (0.83, 0.22, 9), (0.89, 0.14, 11)):
        ellipse(d, (x + w * sx - sr, y + h * sy - sr, x + w * sx + sr, y + h * sy + sr),
                fill=(140, 136, 128))
    poly(d, [(x + w * 0.72, y + h * 0.52), (x + w * 0.79, y + h * 0.34),
              (x + w * 0.86, y + h * 0.52)], fill=(232, 100, 40))
    ground = y + h * 0.86
    rect(d, (x, ground, x + w, y + h), fill=(96, 142, 84))
    # houses
    for hx in (0.08, 0.30, 0.55):
        bx = x + w * hx
        rect(d, (bx, ground - h * 0.20, bx + w * 0.16, ground), fill=(238, 226, 196))
        poly(d, [(bx - w * 0.02, ground - h * 0.20), (bx + w * 0.08, ground - h * 0.34),
                  (bx + w * 0.18, ground - h * 0.20)], fill=(150, 84, 48))
    # palm
    px = x + w * 0.88
    line(d, [(px, ground), (px + w * 0.02, ground - h * 0.42)], fill=(110, 84, 52), width=X(2.5))
    for a in (-0.9, -0.4, 0.1, 0.6):
        import math
        ex = px + w * 0.02 + math.cos(a - 1.2) * w * 0.10
        ey = ground - h * 0.42 + math.sin(a - 1.2) * h * 0.16 - h * 0.04
        line(d, [(px + w * 0.02, ground - h * 0.42), (ex, ey)], fill=(56, 128, 70), width=X(2))


def ill_sydney(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), fill=(190, 224, 246))
    # big sun
    scx, scy = x + w * 0.80, y + h * 0.30
    ellipse(d, (scx - w * 0.13, scy - h * 0.26, scx + w * 0.13, scy + h * 0.26), fill=(250, 166, 40))
    ellipse(d, (scx - w * 0.09, scy - h * 0.18, scx + w * 0.09, scy + h * 0.18), fill=(252, 196, 70))
    fnt = F(SANS_B, 17)
    tw = d.textlength("39°", font=fnt)
    d.text((X(scx) - tw / 2, X(scy - h * 0.13)), "39°", font=fnt, fill=(160, 60, 10))
    # water
    wy = y + h * 0.74
    rect(d, (x, wy, x + w, y + h), fill=(64, 138, 196))
    for i in range(3):
        line(d, [(x + w * (0.06 + i * 0.3), wy + h * 0.10), (x + w * (0.22 + i * 0.3), wy + h * 0.10)],
             fill=(190, 226, 250), width=X(1.5))
    # opera house sails: pointed shell polygons on a podium
    base = wy + 2
    for i, sh in enumerate((0.40, 0.54, 0.38)):
        bx = x + w * (0.10 + i * 0.16)
        poly(d, [(bx, base), (bx + w * 0.05, base - h * sh), (bx + w * 0.20, base)],
             fill=(252, 250, 244), outline=(120, 116, 104))
    rect(d, (x + w * 0.06, base, x + w * 0.62, base + h * 0.05), fill=(90, 84, 74))


# ------------------------------------------------------------------
# Page layout
# ------------------------------------------------------------------

def card(d, x, y, w, h, ill, kicker, headline, body, head_size, body_size):
    rect(d, (x, y, x + w, y + h), fill=CARD, outline=INK, width=X(1.4))
    ill_h = 76 if w > 400 else 56
    ill(d, x + 7, y + 7, w - 14, ill_h)
    rect(d, (x + 7, y + 7, x + w - 7, y + 7 + ill_h), outline=INK, width=X(1))
    ky = y + ill_h + 10
    d.text((X(x + 10), X(ky)), kicker, font=F(SANS_B, 11.5), fill=RED)
    hy = para(d, x + 10, ky + 14, headline, F(SANS_B, head_size), INK, w - 20,
              head_size * 1.18, max_lines=2)
    para(d, x + 10, hy + 3, body, F(SANS, body_size), (52, 48, 42), w - 20,
         body_size * 1.28, max_lines=3)


WIRE = [
    # column 1 — the Americas, economy and tech
    ("US JOBS SHOCK", "Payrolls fell 6,000 in November; jobless rate 4.0%, days before the Fed meets."),
    ("TRUMP DEFENDS NVIDIA BOSS", "Huang backed a day after his Senate grilling over AI chip sales."),
    ("BOLTON JAILED SIX MONTHS", "Ex-Trump adviser sentenced for sharing classified diary entries with family."),
    ("BILLIE HOLIDAY PARDONED", "Trump posthumously pardons the jazz legend, nearly 80 years on."),
    ("'PEACE THROUGH STRENGTH'", "Trump keynote opens Reagan defence forum; protesters clash outside."),
    ("CUBA PROTESTS LEAFLET PLANE", "Havana condemns a leaflet drop as a violation of its airspace."),
    ("GONZALEZ COMES HOME", "Venezuela's exiled opposition leader lands after 27 months in Spain."),
    ("WALL STREET GOES ALL NIGHT", "Exchange plans overnight share trading, the BBC reports."),
    # column 2 — Europe and Asia
    ("KIM'S ARMOURED TRAIN HOME", "First China state visit ends in pomp; Beijing courts Pyongyang."),
    ("YOON SENTENCE CUT TO 23 YRS", "Seoul appeal court trims the ex-president's term over drone flights."),
    ("DUTERTE TAKES THE STAND", "Philippine VP testifies for the first time at her impeachment trial."),
    ("MYANMAR MARCHES ON ICJ", "Monk-led crowds protest the genocide ruling over the Rohingya."),
    ("OPERATION WHALE REVEALED", "Kyiv: 37 settlements and 875 sq km freed in a 10-month push."),
    ("RECORD RUSSIAN LOSSES", "Ukraine claims 68,104 Russian casualties in November alone."),
    ("FAKE MACRON CALL SLAMMED", "London and Paris denounce the Kremlin's bogus Burnham transcript."),
    ("CANADA DROPS 2030 TARGET", "Carney: emissions on track for a 25% cut; projects bill passes."),
    # column 3 — Middle East, Africa, Oceania, culture and sport
    ("BEIRUT SOLDIERS WOUNDED", "Grenade and gun attack near a Hezbollah protest on the airport road."),
    ("BAGHDAD FILLS TAHRIR SQUARE", "Huge Sadr-called prayer backs the PM's anticorruption drive."),
    ("GAMBIA'S MARBLE BALLOT", "Voters ready to drop glass marbles in drums to pick a president."),
    ("BOUGAINVILLE BID REJECTED", "PNG MPs vote 81-25 against independence; self-rule offered instead."),
    ("FRANCE SENDS SIX HOME", "Remains from the 1892 Paris 'human zoo' returned to French Guiana."),
    ("BOTSWANA STAR ON TOUR", "Giant diamond to tour the world before it is cut and auctioned."),
    ("F1 FINALE OPENS, ABU DHABI", "Friday practice starts the title-decider weekend in the Gulf."),
    ("PENGUINS OF MAWSON", "Rare visit to the Taylor emperor colony: 12 people a year allowed."),
]


def wire_column(d, x, y, w, items):
    cy = y
    for i, (title, summary) in enumerate(items):
        rect(d, (x, cy + 3, x + 6, cy + 9), fill=RED)
        d.text((X(x + 11), X(cy)), title, font=F(SANS_B, 12), fill=INK)
        ny = para(d, x + 11, cy + 14, summary, F(SANS, 11), (52, 48, 42),
                  w - 11, 13.5, max_lines=2)
        cy = max(ny + 2, cy + 43)
        if i < len(items) - 1:
            line(d, [(x, cy - 3), (x + w, cy - 3)], fill=LIGHT, width=X(1))
    return cy


def build():
    img = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(img)

    # outer frame
    rect(d, (10, 10, 1014, 1014), outline=INK, width=X(2.2))
    rect(d, (16, 16, 1008, 1008), outline=INK, width=X(0.7))

    # masthead
    centered(d, 512, 24, "W O R L D   N E W S   I N   O N E   P I C T U R E",
             F(SANS_B, 12), GRAY)
    centered(d, 512, 40, "THE GLOBAL WIRE", F(SERIF_B, 57), INK)
    line(d, [(28, 104), (996, 104)], fill=INK, width=X(2.6))
    line(d, [(28, 109), (996, 109)], fill=INK, width=X(0.8))

    # date bar — the day, as large and explicit as it gets
    rect(d, (28, 116, 996, 172), fill=INK)
    centered(d, 512, 126, "FRIDAY 4 DECEMBER 2026", F(SERIF_B, 41), (255, 252, 240))
    centered(d, 512, 178,
             "29 STORIES  •  SIX CONTINENTS  •  POLITICS  •  ECONOMY  •  TECHNOLOGY  •  CLIMATE  •  SPORT  •  CULTURE",
             F(SANS_B, 12.5), RED)

    # top stories, row 1: two large cards
    card(d, 28, 194, 474, 202, ill_sarov, "RUSSIA — SAROV",
         "BLAST AT NUCLEAR CENTRE KILLS FIVE",
         "Powder charge exploded at the Sarov weapons centre on Thursday evening. "
         "Radiation normal, officials say.",
         20, 13)
    card(d, 522, 194, 474, 202, ill_tsmc, "ARIZONA — CHIPS",
         "TSMC BREAKS GROUND: $100BN MORE FOR PHOENIX",
         "CEO C.C. Wei joined President Trump at the fifth-phase groundbreaking. "
         "Trump put TSMC's total US investment at $365 billion.",
         20, 13)

    # top stories, row 2: three cards
    card(d, 28, 408, 314, 170, ill_gaza, "GAZA — MIDDLE EAST",
         "GAZA FORCE: 500 TROOPS WITHIN 60 DAYS",
         "US-led force from five nations starts with a Rafah pilot approved by Israel.",
         16.5, 11.5)
    card(d, 355, 408, 314, 170, ill_papua, "INDONESIA — PAPUA",
         "PAPUA UNREST TOLL HITS 62 DEAD",
         "Police: most of the dead are civilians; 69 injured, 11,111 displaced in days of riots.",
         16.5, 11.5)
    card(d, 682, 408, 314, 170, ill_sydney, "AUSTRALIA — CLIMATE",
         "SYDNEY BAKES AT 39°C, FIRE BANS ON",
         "First big heatwave of summer; severe El Niño feared the strongest in 70 years.",
         16.5, 11.5)

    # wire section
    line(d, [(28, 592), (996, 592)], fill=INK, width=X(2.2))
    d.text((X(28), X(600)), "THE WIRE — THE REST OF FRIDAY'S WORLD",
           font=F(SERIF_B, 17), fill=INK)
    line(d, [(28, 628), (996, 628)], fill=INK, width=X(0.8))

    wire_column(d, 28, 640, 314, WIRE[0:8])
    wire_column(d, 355, 640, 314, WIRE[8:16])
    wire_column(d, 682, 640, 314, WIRE[16:24])
    line(d, [(349, 640), (349, 984)], fill=LIGHT, width=X(1))
    line(d, [(676, 640), (676, 984)], fill=LIGHT, width=X(1))

    centered(d, 512, 990,
             "Compiled from Reuters, AP, BBC, Al Jazeera, RNZ, France 24 and ISW reports of 4 Dec 2026 — illustrations drawn in code",
             F(SANS_I, 10), GRAY)

    img = img.resize((1024, 1024), Image.LANCZOS)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
