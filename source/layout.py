"""Re-typeset the 4 December edition using Pillow, in the v4 framework:
navy masthead, stat strip, 3 illustrated leads, 10 scene plates, a real
world map with numbered pins, and 16 briefs. Artwork is drawn in code.
Output is packed as indexed layers for the stdlib-only main.py."""
import json, math, sys, zlib
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from main import write_entry

stories = json.loads((HERE / 'stories.json').read_text())
countries = json.loads((HERE / 'world.json').read_text())['features']
navy, paper, red, gold = '#101e30', '#fffdf7', '#a32b22', '#ffca45'
muted, rule, green = '#414f5a', '#cac5b6', '#126151'
page = Image.new('RGB', (1024, 1024), paper)
d = ImageDraw.Draw(page)


@lru_cache(maxsize=256)
def face(size, weight=700):
    f = ImageFont.truetype(str(HERE / 'type/archivo/font.ttf'), size)
    f.set_variation_by_axes([weight])
    return f


def txt(x, y, s, size, color=navy, weight=700, w=None):
    while w and d.textlength(s, font=face(size, weight)) > w:
        size -= 1
    d.text((x, y), s, fill=color, font=face(size, weight), anchor='lt')
    return size


def box(x, y, w, h, c):
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=c)


def badge(x, y, status):
    colors = {'CONFIRMED': green, 'OFFICIAL': '#254e78', 'REPORTED': '#825015'}
    w = math.ceil(d.textlength(status, font=face(11))) + 10
    box(x - w, y, w, 16, colors[status])
    txt(x - w + 5, y + 3, status, 11, 'white')


def number(x, y, n, rad=12):
    d.ellipse((x - rad, y - rad, x + rad, y + rad), fill=navy, outline=paper, width=1)
    d.text((x, y), str(n), font=face(rad + 2), fill='white', anchor='mm', stroke_width=0)


def polygons():
    for feat in countries:
        g = feat['geometry']
        for poly in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
            yield poly[0]


def landmap(w, h, west, east, south, north, water, land, center180=False):
    im = Image.new('RGB', (w, h), water)
    pen = ImageDraw.Draw(im)

    def coord(lon, lat):
        return ((lon - west) * w / (east - west), (north - lat) * h / (north - south))
    for ring in polygons():
        for shift in ([0, 360] if center180 else [0]):
            pts = [coord(lon + shift, lat) for lon, lat in ring]
            if max(p[0] for p in pts) >= 0 and min(p[0] for p in pts) < w:
                pen.polygon(pts, fill=land)
    return im, coord


# ---- code-drawn scene plates, in the edition palette ----
def illustration(kind, w, h):
    im = Image.new('RGB', (w, h), '#a9cbd0')
    p = ImageDraw.Draw(im)
    gy = int(h * 0.78)  # ground line
    if kind == 'sarov':
        p.rectangle((0, gy, w, h), fill='#8a9a7b')
        for bx, bw, bh in [(0.08, 0.16, 0.34), (0.30, 0.12, 0.26), (0.62, 0.18, 0.30)]:
            x, y = int(w * bx), gy - int(h * bh)
            p.rectangle((x, y, x + int(w * bw), gy), fill=navy)
        cx, cy = int(w * 0.52), int(h * 0.30)
        for r, c in [(0.16, '#e8e2d2'), (0.11, '#f4ead2'), (0.06, gold)]:
            p.ellipse((cx - int(w * r), cy - int(h * r * 1.6), cx + int(w * r), cy + int(h * r * 1.6)), fill=c)
        p.rectangle((cx - 3, cy, cx + 3, gy), fill='#e8e2d2')
        p.polygon([(int(w * 0.86), gy), (int(w * 0.93), int(h * 0.18)), (int(w * 0.99), gy)], fill=red)
    elif kind == 'fab':
        p.rectangle((0, gy, w, h), fill='#b9beb9')
        p.rectangle((int(w * 0.10), int(h * 0.30), int(w * 0.62), gy), fill=paper, outline=navy, width=2)
        for i in range(5):
            p.rectangle((int(w * (0.14 + i * 0.09)), int(h * 0.42), int(w * (0.20 + i * 0.09)), int(h * 0.52)), fill='#7fb2c9')
        p.line((int(w * 0.78), gy, int(w * 0.78), int(h * 0.10)), fill=navy, width=3)
        p.line((int(w * 0.78), int(h * 0.10), int(w * 0.97), int(h * 0.10)), fill=navy, width=3)
        p.line((int(w * 0.90), int(h * 0.10), int(w * 0.90), int(h * 0.34)), fill=red, width=2)
        p.rectangle((int(w * 0.86), int(h * 0.34), int(w * 0.94), int(h * 0.44)), fill=gold)
        p.rectangle((int(w * 0.68), int(h * 0.52), int(w * 0.80), int(h * 0.70)), fill=navy)
        p.rectangle((int(w * 0.70), int(h * 0.56), int(w * 0.78), int(h * 0.62)), fill=gold)
    elif kind == 'gaza':
        p.rectangle((0, int(h * 0.55), w, h), fill='#3f7d99')
        p.rectangle((0, int(h * 0.55), w, int(h * 0.60)), fill='#dfd8bd')
        for bx, bw, bh in [(0.05, 0.12, 0.30), (0.22, 0.09, 0.22), (0.38, 0.13, 0.36), (0.58, 0.10, 0.26), (0.74, 0.12, 0.32), (0.90, 0.08, 0.22)]:
            x = int(w * bx)
            p.rectangle((x, int(h * 0.55) - int(h * bh), x + int(w * bw), int(h * 0.55)), fill=paper, outline='#9a9583', width=1)
        p.ellipse((int(w * 0.84), int(h * 0.08), int(w * 0.94), int(h * 0.08) + int(w * 0.10)), fill=gold)
        p.polygon([(int(w * 0.30), int(h * 0.86)), (int(w * 0.42), int(h * 0.68)), (int(w * 0.54), int(h * 0.86))], fill=red)
        p.line((int(w * 0.42), int(h * 0.68), int(w * 0.42), int(h * 0.90)), fill=navy, width=2)
    elif kind == 'papua':
        p.polygon([(0, gy), (int(w * 0.25), int(h * 0.30)), (int(w * 0.48), gy)], fill='#4d7a52')
        p.polygon([(int(w * 0.36), gy), (int(w * 0.62), int(h * 0.18)), (int(w * 0.88), gy)], fill='#3c6544')
        p.rectangle((0, gy, w, h), fill='#7d9b6a')
        for hx in (0.16, 0.55, 0.80):
            x, y = int(w * hx), gy - int(h * 0.10)
            p.rectangle((x, y, x + int(w * 0.10), gy), fill='#e8e2d2')
            p.polygon([(x - 2, y), (x + int(w * 0.05), y - int(h * 0.12)), (x + int(w * 0.10) + 2, y)], fill=red)
    elif kind == 'heat':
        im = Image.new('RGB', (w, h), '#f2c14e')
        p = ImageDraw.Draw(im)
        cx, cy, r = int(w * 0.30), int(h * 0.48), int(h * 0.26)
        for a in range(0, 360, 30):
            x2 = cx + int((r + int(h * 0.14)) * math.cos(math.radians(a)))
            y2 = cy + int((r + int(h * 0.14)) * math.sin(math.radians(a)))
            p.line((cx, cy, x2, y2), fill=red, width=3)
        p.ellipse((cx - r, cy - r, cx + r, cy + r), fill='#e4572e')
        tx = int(w * 0.68)
        p.rectangle((tx, int(h * 0.14), tx + int(w * 0.05), int(h * 0.80)), fill=paper, outline=navy, width=1)
        p.rectangle((tx + 1, int(h * 0.40), tx + int(w * 0.05) - 1, int(h * 0.80)), fill=red)
        p.ellipse((tx - int(w * 0.03), int(h * 0.72), tx + int(w * 0.08), int(h * 0.98)), fill=red)
        p.rectangle((0, int(h * 0.92), w, h), fill=navy)
    elif kind == 'court':
        p.rectangle((0, gy, w, h), fill='#9aa3a8')
        p.polygon([(int(w * 0.08), int(h * 0.26)), (int(w * 0.50), int(h * 0.06)), (int(w * 0.92), int(h * 0.26))], fill=navy)
        for i in range(5):
            x = int(w * (0.14 + i * 0.15))
            p.rectangle((x, int(h * 0.30), x + int(w * 0.06), gy - int(h * 0.06)), fill=paper)
        p.rectangle((int(w * 0.08), gy - int(h * 0.06), int(w * 0.92), gy), fill=navy)
    elif kind == 'gate':
        p.rectangle((0, gy, w, h), fill='#b9beb9')
        p.rectangle((int(w * 0.28), int(h * 0.22), int(w * 0.72), gy), fill=red)
        p.rectangle((int(w * 0.24), int(h * 0.12), int(w * 0.76), int(h * 0.24)), fill='#7d1f16')
        p.rectangle((int(w * 0.42), int(h * 0.44), int(w * 0.58), gy), fill='#5d150e')
        for sx in (0.33, 0.63):
            p.ellipse((int(w * sx), int(h * 0.30), int(w * sx) + int(w * 0.05), int(h * 0.30) + int(w * 0.05)), fill=gold)
        p.rectangle((int(w * 0.05), int(h * 0.40), int(w * 0.16), gy), fill=navy)
        p.rectangle((int(w * 0.84), int(h * 0.40), int(w * 0.95), gy), fill=navy)
    elif kind == 'capitol':
        p.rectangle((0, gy, w, h), fill='#8a9a7b')
        p.rectangle((int(w * 0.16), int(h * 0.46), int(w * 0.84), gy), fill=paper, outline='#9a9583', width=1)
        cx = int(w * 0.50)
        p.pieslice((cx - int(w * 0.13), int(h * 0.06), cx + int(w * 0.13), int(h * 0.52)), 180, 360, fill=paper, outline='#9a9583')
        p.rectangle((cx - 2, int(h * 0.02), cx + 2, int(h * 0.10)), fill=navy)
        for i in range(6):
            x = int(w * (0.20 + i * 0.10))
            p.rectangle((x, int(h * 0.54), x + int(w * 0.03), int(h * 0.70)), fill='#c9c2ae')
    elif kind == 'leaflets':
        cx, cy = int(w * 0.42), int(h * 0.38)
        p.polygon([(cx, cy - int(h * 0.20)), (cx + int(w * 0.03), cy - int(h * 0.04)),
                   (cx + int(w * 0.40), cy + int(h * 0.03)), (cx + int(w * 0.40), cy + int(h * 0.06)),
                   (cx + int(w * 0.03), cy + int(h * 0.02)), (cx + int(w * 0.03), cy + int(h * 0.12)),
                   (cx + int(w * 0.12), cy + int(h * 0.16)), (cx + int(w * 0.11), cy + int(h * 0.18)),
                   (cx, cy + int(h * 0.14)), (cx - int(w * 0.11), cy + int(h * 0.18)),
                   (cx - int(w * 0.12), cy + int(h * 0.16)), (cx - int(w * 0.03), cy + int(h * 0.12)),
                   (cx - int(w * 0.03), cy + int(h * 0.02)), (cx - int(w * 0.40), cy + int(h * 0.06)),
                   (cx - int(w * 0.40), cy + int(h * 0.03)), (cx - int(w * 0.03), cy - int(h * 0.04))], fill=navy)
        for lx, ly, ang in [(0.62, 0.55, 20), (0.72, 0.72, -15), (0.55, 0.80, 40), (0.82, 0.45, 10)]:
            x, y = int(w * lx), int(h * ly)
            p.rectangle((x, y, x + int(w * 0.06), y + int(h * 0.14)), fill=paper, outline=navy)
        p.rectangle((0, int(h * 0.94), w, h), fill='#3f7d99')
    elif kind == 'phone':
        im = Image.new('RGB', (w, h), '#244e67')
        p = ImageDraw.Draw(im)
        cx, cy = int(w * 0.34), int(h * 0.52)
        p.arc((cx - int(w * 0.16), cy - int(h * 0.30), cx + int(w * 0.16), cy + int(h * 0.30)), 100, 260, fill=gold, width=5)
        p.ellipse((cx - int(w * 0.20), cy - int(h * 0.36), cx - int(w * 0.10), cy - int(h * 0.16)), fill=red)
        p.ellipse((cx - int(w * 0.20), cy + int(h * 0.16), cx - int(w * 0.10), cy + int(h * 0.36)), fill=red)
        for r in (0.14, 0.22, 0.30):
            p.arc((cx + int(w * 0.02), cy - int(h * r), cx + int(w * (0.02 + r)), cy + int(h * r)), -50, 50, fill=paper, width=3)
    elif kind == 'f1':
        p.rectangle((0, gy, w, h), fill='#5a6068')
        for i in range(6):
            p.rectangle((int(w * (0.04 + i * 0.16)), gy + int(h * 0.08), int(w * (0.11 + i * 0.16)), gy + int(h * 0.15)), fill=paper if i % 2 == 0 else red)
        cy = int(h * 0.52)
        p.polygon([(int(w * 0.10), cy), (int(w * 0.30), cy - int(h * 0.10)), (int(w * 0.55), cy - int(h * 0.10)),
                   (int(w * 0.68), cy - int(h * 0.24)), (int(w * 0.78), cy - int(h * 0.24)), (int(w * 0.84), cy),
                   (int(w * 0.92), cy + int(h * 0.04)), (int(w * 0.88), cy + int(h * 0.10)), (int(w * 0.14), cy + int(h * 0.10))], fill=red)
        p.rectangle((int(w * 0.06), cy - int(h * 0.20), int(w * 0.20), cy - int(h * 0.14)), fill=navy)
        for wx in (0.20, 0.76):
            x = int(w * wx)
            p.ellipse((x, cy + int(h * 0.02), x + int(w * 0.11), cy + int(h * 0.02) + int(w * 0.11)), fill=navy)
    elif kind == 'kyiv':
        p.rectangle((0, gy, w, h), fill='#8a9a7b')
        for bx, bw, bh, c in [(0.06, 0.14, 0.30, navy), (0.26, 0.10, 0.22, '#254e78'), (0.66, 0.12, 0.34, navy), (0.84, 0.10, 0.24, '#254e78')]:
            x = int(w * bx)
            p.rectangle((x, gy - int(h * bh), x + int(w * bw), gy), fill=c)
        cx = int(w * 0.50)
        p.ellipse((cx - int(w * 0.07), int(h * 0.16), cx + int(w * 0.07), int(h * 0.16) + int(w * 0.14)), fill=gold)
        p.rectangle((cx - int(w * 0.09), int(h * 0.34), cx + int(w * 0.09), gy), fill=paper)
        p.rectangle((cx - 1, int(h * 0.06), cx + 1, int(h * 0.16)), fill=navy)
    elif kind == 'jet':
        p.rectangle((0, int(h * 0.62), w, h), fill='#3f7d99')
        p.rectangle((0, int(h * 0.62), w, int(h * 0.66)), fill='#dfd8bd')
        cx, cy = int(w * 0.40), int(h * 0.34)
        p.polygon([(cx - int(w * 0.22), cy + int(h * 0.06)), (cx + int(w * 0.16), cy - int(h * 0.04)),
                   (cx + int(w * 0.24), cy + int(h * 0.02)), (cx - int(w * 0.10), cy + int(h * 0.12))], fill=navy)
        p.polygon([(cx - int(w * 0.22), cy + int(h * 0.06)), (cx - int(w * 0.30), cy - int(h * 0.10)),
                   (cx - int(w * 0.24), cy + int(h * 0.10))], fill=red)
        px, py = int(w * 0.66), int(h * 0.30)
        p.line((px, int(h * 0.06), px, py), fill=paper, width=1)
        p.polygon([(px, py), (px + int(w * 0.05), py + int(h * 0.10)), (px - int(w * 0.05), py + int(h * 0.10))], fill=gold)
        p.ellipse((px - 3, py + int(h * 0.12), px + 3, py + int(h * 0.12) + 6), fill=red)
        p.ellipse((int(w * 0.80), int(h * 0.70), int(w * 0.94), int(h * 0.70) + int(w * 0.07)), outline=paper, width=2)
    return im


box(0, 0, 1024, 82, navy)
txt(15, 10, 'FRIDAY', 21, gold)
txt(14, 34, 'WORLD NEWS', 26, paper)
txt(174, 7, '4 DECEMBER 2026', 77, paper, w=665)
box(859, 17, 2, 49, gold)
txt(877, 18, '13 DRAWN STORIES', 16, gold)
txt(877, 42, '16 NEWS BRIEFS', 16, paper)
for i, (stat, detail) in enumerate([('5', 'killed at Sarov nuclear centre'),
                                    ('62', 'dead in Papua unrest'),
                                    ('$100bn\u00b9', 'TSMC Arizona expansion'),
                                    ('39\u00b0C', 'Sydney heatwave forecast')]):
    x = 13 + i * 251
    if i:
        box(x - 7, 89, 1, 32, rule)
    txt(x, 88, stat, 25, red)
    txt(x, 115, detail, 15, muted)
box(0, 137, 1024, 2, navy)
leads = stories['lead']
for i, (lab, lines, context, impact, source, status, art, _pin, urls) in enumerate(leads):
    x = 12 + i * 336
    w = 328
    page.paste(illustration(art, w, 83), (x, 149))
    number(x + 17, 165, i + 1)
    txt(x, 241, lab, 16, red)
    for j, line in enumerate(lines):
        txt(x, 264 + 32 * j, line, 34, navy, w=w - 1)
    txt(x, 334, context, 17, muted, 500, w=w)
    txt(x, 357, 'WHY IT MATTERS', 13, red)
    for j, line in enumerate(impact):
        txt(x, 374 + 16 * j, line, 17, navy, 550, w=w - 1)
    txt(x, 414, source, 14, muted, w=w - 95)
    badge(x + w, 411, status)
box(12, 435, 1000, 2, navy)

for i, (loc, lines, consequence, source, status, art, _pin, urls) in enumerate(stories['scenes']):
    col, row = i % 5, i // 5
    x = 12 + col * 201
    y = 446 + row * 137
    w = 195
    page.paste(illustration(art, w, 47), (x, y))
    number(x + 13, y + 13, i + 4, 10)
    txt(x, y + 52, loc, 13, red)
    for j, line in enumerate(lines):
        txt(x, y + 69 + 21 * j, line, 23, navy, w=w)
    txt(x, y + 113, consequence, 14, muted, 500, w=w)
    labelw = math.ceil(d.textlength(source, font=face(11))) + 8
    box(x + w - labelw, y + 31, labelw, 16, paper)
    txt(x + w - labelw + 4, y + 34, source, 11, navy)
    badge(x + w, y, status)
    if row == 0:
        box(x, y + 132, w, 1, rule)

bottom = 722
box(12, bottom, 332, 25, navy)
txt(18, bottom + 5, 'THE DAY ON THE MAP', 16, 'white')
box(352, bottom, 660, 25, navy)
txt(359, bottom + 5, '16 MORE DEVELOPMENTS', 16, 'white')
world, proj = landmap(332, 173, -180, 180, -59, 80, '#dfebec', '#babda9')
page.paste(world, (12, 752))
# Mark exact locations with dots; offset circles keep neighbouring stories distinct.
offset = {1: (16, 4), 2: (-8, -8), 3: (0, 0), 4: (0, 0), 5: (6, 6),
          6: (14, 8), 7: (-14, -8), 8: (12, -10), 9: (-10, 12), 10: (-14, -10),
          11: (6, 14), 12: (10, -14), 13: (18, -6)}
pins = []
for i, story in enumerate(leads + stories['scenes'], 1):
    lon, lat = story[-2]
    xx, yy = proj(lon, lat)
    x, y = 12 + xx, 752 + yy
    dx, dy = offset[i]
    mx, my = x + dx, y + dy
    d.line((x, y, mx, my), fill=red, width=1)
    d.ellipse((x - 1, y - 1, x + 1, y + 1), fill=red)
    pins.append((mx, my, i))
for mx, my, i in pins:
    number(mx, my, i, 8)
txt(14, 933, 'Numbers match the illustrated stories above.', 15, muted, 500, w=325)
txt(14, 956, 'Leaders offset where neighbours crowd.', 15, navy, w=325)
for i, (loc, headline, source, *urls) in enumerate(stories['briefs']):
    col, row = i // 8, i % 8
    x = 357 + col * 331
    y = 752 + row * 29
    txt(x, y, loc, 12, red, w=138)
    txt(x + 139, y, source, 11, muted, 500, w=182)
    txt(x, y + 13, headline, 16, navy, 650, w=320)
    box(x, y + 27, 321, 1, rule)
box(12, 989, 1000, 1, navy)
txt(12, 998, 'CONFIRMED  2+ newsrooms', 14, green)
txt(201, 998, 'OFFICIAL  primary source', 14, '#254e78')
txt(385, 998, 'REPORTED  attributed report', 14, '#825015')
txt(604, 998, '\u00b9 Figure announced at the 4 December groundbreaking in Phoenix.', 14, muted, 500, w=407)

# Each horizontal print section is packed separately for the offline contest entry.
indexed = page.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
assets = ROOT / 'assets'
assets.mkdir(exist_ok=True)
(assets / 'palette.rgb').write_bytes(bytes(indexed.getpalette()))
layout = {'size': [1024, 1024], 'paper': 0, 'layers': []}
for name, lo, hi in [('date', 0, 143), ('leads', 143, 441), ('scenes', 441, 722), ('index', 722, 1024)]:
    file = name + '.z'
    (assets / file).write_bytes(zlib.compress(indexed.crop((0, lo, 1024, hi)).tobytes(), 9))
    layout['layers'].append({'file': file, 'box': [0, lo, 1024, hi - lo]})
(assets / 'layout.json').write_text(json.dumps(layout, indent=2) + '\n')
write_entry(ROOT / 'entry.png')
