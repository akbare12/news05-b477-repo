#!/usr/bin/env python3
"""Render the 5 Dec 2026 world-news sheet (1024x1024) with Pillow."""
from PIL import Image, ImageDraw, ImageFont
import math, os, textwrap

W = H = 1024
INK = (18, 24, 38); PAPER = (246, 238, 218); CARD = (252, 248, 235)
RED = (178, 34, 44); TEAL = (13, 74, 78); GOLD = (201, 138, 32)
GREEN = (28, 122, 66); AMBER = (176, 106, 12); PURPLE = (104, 62, 140)
MUT = (92, 96, 104); SKY = (174, 205, 224); SAND = (232, 205, 150)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def F(path, size): return ImageFont.truetype(path, size)
img = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la", leading=None):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)
    return y + (leading or font.size + 3)

def para(x, y, s, font, width, fill=INK, leading=None, max_lines=4):
    for line in wrap(s, font, width)[:max_lines]:
        y = text(x, y, line, font, fill, leading=leading)
    return y

def pill(x, y, status):
    col = {"CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIM": PURPLE}[status]
    w = d.textlength(status, font=F(BOLD, 10)) + 14
    d.rounded_rectangle([x, y, x + w, y + 16], 8, fill=col)
    d.text((x + w / 2, y + 8), status, font=F(BOLD, 10), fill=(255, 255, 255), anchor="mm")
    return x + w

def badge(x, y, n, col=RED):
    d.ellipse([x, y, x + 30, y + 30], fill=col, outline=(255, 255, 255), width=2)
    d.text((x + 15, y + 15), str(n), font=F(BOLD, 15), fill=(255, 255, 255), anchor="mm")

# ---- masthead: date left, DATE CHECK box right (b477 geometry) ----
d.rectangle([0, 0, W, 104], fill=(10, 18, 34))
d.rectangle([0, 100, W, 104], fill=GOLD)
text(18, 8, "WORLD IN ONE DAY  ·  36 STORIES  ·  13 PICTURED", F(BOLD, 13), GOLD)
text(16, 28, "Saturday 5 December 2026", F(SERIF, 42), PAPER)
d.rounded_rectangle([716, 10, 1008, 94], 8, fill=RED)
text(728, 15, "DATE CHECK", F(BOLD, 15), (255, 255, 255))
para(728, 36, "Bolton · US jobs · Tunisia = 4 Dec finals, not 5 Dec leads.", F(SANS, 12), 268, (255, 255, 255), 15, 2)
para(728, 66, "Hormuz cause + Kaniv dam = CLAIM.", F(BOLD, 12), 268, (255, 230, 180), 15, 1)
# ticker
d.rectangle([0, 104, W, 130], fill=RED)
text(512, 117, "123 DRONES OVER KYIV/KANIV  ·  GAMBIA VOTES WITH MARBLES  ·  FUJIAN TUNNEL FIRE KILLS 26  ·  BITCOIN BELOW $50K",
     F(BOLD, 13), (255, 255, 255), anchor="mm")
# ---- KPI strip (7) ----
kpis = [("3rd", "night: Riyadh"), ("1.15M", "Gambia voters"), ("1961", "last US mil. exec."),
        ("123", "drones Kyiv/Kaniv"), ("26", "dead Fujian fire"), ("4", "killed Kyiv/Kaniv"),
        ("5 + ~30", "Reko dead/hostages")]
for i, (big, small) in enumerate(kpis):
    x = 12 + i * 144
    d.rounded_rectangle([x, 138, x + 136, 192], 8, fill=PAPER)
    d.rectangle([x, 138, x + 136, 144], fill=[TEAL, GOLD, RED][i % 3])
    text(x + 68, 160, big, F(BOLD, 24), INK, anchor="mm")
    text(x + 68, 182, small, F(SANS, 11), MUT, anchor="mm")

# ---- little scene painters (simple, labelled shapes) ----
def scene(kind, x, y, w, h):
    global d
    _layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    _base = d; d = ImageDraw.Draw(_layer)
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=SKY)
    cx, cy = x + w // 2, y + h // 2
    if kind == "ballot":  # marble jar + queue
        d.rectangle([x, y + h - 18, x + w, y + h], fill=SAND)
        d.rounded_rectangle([cx - 34, cy - 30, cx + 34, cy + 34], 8, fill=(240, 248, 250), outline=INK, width=3)
        for i, c in enumerate([RED, TEAL, GOLD, GREEN, PURPLE, RED, TEAL]):
            d.ellipse([cx - 26 + (i % 4) * 15, cy + 8 + (i // 4) * 15, cx - 13 + (i % 4) * 15, cy + 21 + (i // 4) * 15], fill=c)
        for i in range(4):
            px = x + 22 + i * 20
            d.ellipse([px, cy + 2, px + 12, cy + 14], fill=(90, 58, 40))
            d.rectangle([px + 2, cy + 14, px + 10, cy + 34], fill=[RED, TEAL, GOLD, GREEN][i])
        text(x + w - 8, y + 8, "MARBLES", F(BOLD, 11), INK, anchor="ra")
    elif kind == "barrage":  # skyline, drones, missiles, shield
        d.rectangle([x, y, x + w, y + h], fill=(38, 48, 78))
        for i, bh in enumerate([46, 66, 38, 58, 44, 62, 40]):
            bx = x + 12 + i * (w - 24) // 7
            d.rectangle([bx, y + h - bh, bx + 26, y + h], fill=(16, 22, 40))
            for wy in range(y + h - bh + 8, y + h - 8, 13):
                d.rectangle([bx + 5, wy, bx + 10, wy + 6], fill=(255, 214, 110))
                d.rectangle([bx + 15, wy, bx + 20, wy + 6], fill=(255, 214, 110))
        for i in range(9):
            px, py = x + 24 + i * (w - 48) // 8, y + 16 + (i % 3) * 13
            d.line([px - 8, py, px + 8, py], fill=(255, 120, 90), width=3)
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 200, 120))
        d.arc([cx - 52, cy - 42, cx + 52, cy + 62], 180, 360, fill=(120, 220, 255), width=4)
        text(x + 52, y + 8, "123 DRONES", F(BOLD, 12), (255, 220, 150))
    elif kind == "fort":  # fort wall, clock, flag
        d.rectangle([x, y + h - 52, x + w, y + h], fill=(150, 128, 96))
        for i in range(8): d.rectangle([x + 8 + i * (w - 16) // 8, y + h - 66, x + 26 + i * (w - 16) // 8, y + h - 52], fill=(150, 128, 96))
        d.ellipse([cx - 30, cy - 44, cx + 30, cy + 16], fill=PAPER, outline=INK, width=3)
        d.line([cx, cy - 14, cx, cy - 36], fill=INK, width=4); d.line([cx, cy - 14, cx + 17, cy - 14], fill=RED, width=4)
        d.line([x + 26, y + h - 52, x + 26, y + 14], fill=INK, width=3)
        d.rectangle([x + 26, y + 14, x + 66, y + 32], fill=RED)
        for i in range(3): d.rectangle([x + 26, y + 20 + i * 6, x + 66, y + 23 + i * 6], fill=(255, 255, 255))
        text(x + w - 8, y + 8, "1 PM CST", F(BOLD, 12), RED, anchor="ra")
    elif kind == "tunnel":
        d.rectangle([x, y, x + w, y + h], fill=(70, 74, 82))
        d.pieslice([cx - 62, cy - 34, cx + 62, cy + 58], 180, 360, fill=(24, 24, 28))
        d.rectangle([cx - 62, cy + 12, cx + 62, y + h], fill=(24, 24, 28))
        for i, c in enumerate([(255, 120, 30), (255, 180, 40), (230, 60, 30)]):
            d.polygon([(cx - 26 + i * 24, cy + 34), (cx - 12 + i * 24, cy - 12 - i * 5), (cx + 2 + i * 24, cy + 34)], fill=c)
        d.rectangle([cx - 40, cy + 30, cx + 40, cy + 44], fill=(120, 40, 36))
    elif kind == "missile":
        d.rectangle([x, y, x + w, y + h], fill=(30, 40, 70))
        for i, bh in enumerate([30, 44, 26, 38]):
            bx = x + 14 + i * 42; d.rectangle([bx, y + h - bh, bx + 24, y + h], fill=(14, 20, 38))
        d.line([x + 18, y + 16, cx + 18, cy], fill=(255, 170, 90), width=3)
        d.polygon([(cx + 18, cy), (cx + 2, cy - 2), (cx + 12, cy + 12)], fill=(255, 210, 120))
        for a in range(0, 360, 45):
            d.line([cx + 30, cy + 4, cx + 30 + 20 * math.cos(math.radians(a)), cy + 4 + 20 * math.sin(math.radians(a))], fill=(255, 220, 130), width=3)
    elif kind == "jet":
        d.rectangle([x, cy + 14, x + w, y + h], fill=(46, 110, 150))
        d.polygon([(cx - 52, cy - 6), (cx + 44, cy - 20), (cx + 58, cy - 8), (cx - 20, cy + 6)], fill=(210, 218, 226), outline=INK)
        d.polygon([(cx - 6, cy - 2), (cx + 16, cy + 20), (cx + 30, cy + 20), (cx + 18, cy - 6)], fill=(160, 172, 186))
        d.ellipse([cx - 66, cy - 34, cx - 52, cy - 20], fill=(255, 205, 150), outline=INK)
        d.polygon([(cx - 66, cy - 20), (cx - 44, cy - 20), (cx - 55, cy - 2)], fill=RED)
        d.rounded_rectangle([x + w - 52, cy + 12, x + w - 10, cy + 27], 6, fill=GOLD, outline=INK)
        text(x + w - 31, cy + 19, "BOAT", F(BOLD, 9), INK, anchor="mm")
    elif kind == "mine":
        d.polygon([(x + 6, y + h), (cx - 20, y + 16), (cx + 34, y + h)], fill=(146, 104, 70))
        d.polygon([(cx - 6, y + h), (cx + 46, y + 30), (x + w - 6, y + h)], fill=(116, 82, 56))
        d.pieslice([cx - 24, cy + 2, cx + 24, cy + 50], 180, 360, fill=(30, 24, 20))
        d.rectangle([cx - 24, cy + 26, cx + 24, y + h], fill=(30, 24, 20))
        text(x + w - 5, y + 6, "MINE", F(BOLD, 10), INK, anchor="ra")
    elif kind == "btc":
        d.rectangle([x, y, x + w, y + h], fill=(24, 28, 44))
        pts = [(x + 8, y + 14), (x + w // 4, y + 20), (x + w // 2, y + 15), (x + 3 * w // 4, y + 34), (x + w - 10, y + h - 24)]
        d.line(pts, fill=RED, width=4)
        for px, py in pts: d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 200, 90))
        text(x + 12, y + h - 26, "$41–45K", F(BOLD, 15), (255, 200, 90))
    elif kind == "power":
        d.rectangle([x, y, x + w, y + h], fill=(52, 58, 84))
        for px in (x + 34, cx, x + w - 34):
            d.line([px, y + h, px, y + 18], fill=(200, 205, 215), width=4)
            d.line([px - 20, y + 26, px + 20, y + 26], fill=(200, 205, 215), width=3)
        d.line([x + 14, y + 26, x + w - 14, y + 26], fill=(255, 214, 110), width=2)
        text(cx, y + h - 22, "CUTS", F(BOLD, 11), (255, 214, 110), anchor="ma")
    elif kind == "forum":
        d.rectangle([x, y + h - 16, x + w, y + h], fill=SAND)
        d.polygon([(x + 18, y + 30), (cx, y + 10), (x + w - 18, y + 30)], fill=TEAL)
        for i in range(5):
            px = x + 28 + i * (w - 56) // 4
            d.rectangle([px - 6, y + 34, px + 6, y + h - 16], fill=PAPER, outline=MUT)
        text(cx, y + 13, "FORUM", F(BOLD, 10), (255, 255, 255), anchor="ma")
    elif kind == "tanker":
        d.rectangle([x, cy + 16, x + w, y + h], fill=(40, 100, 140))
        d.polygon([(x + 16, cy + 16), (x + w - 20, cy + 16), (x + w - 38, cy + 34), (x + 34, cy + 34)], fill=(52, 58, 66))
        d.rectangle([x + 18, cy - 2, x + w - 24, cy + 16], fill=(150, 60, 44))
        d.polygon([(cx, cy - 2), (cx + 12, cy - 34), (cx + 24, cy - 2)], fill=(255, 140, 40))
        d.polygon([(cx + 8, cy - 2), (cx + 16, cy - 22), (cx + 24, cy - 2)], fill=(255, 200, 70))
    elif kind == "plant":
        d.rectangle([x, y + h - 20, x + w, y + h], fill=(120, 128, 120))
        d.rectangle([x + 24, cy, cx + 10, y + h - 20], fill=(170, 176, 182), outline=INK)
        d.rectangle([cx + 18, cy - 26, cx + 40, y + h - 20], fill=(150, 156, 164), outline=INK)
        for i in range(5):
            a = math.radians(-70 + i * 32)
            d.line([cx + 4, cy - 6, cx + 4 + 44 * math.cos(a), cy - 6 + 44 * math.sin(a)], fill=(255, 170, 70), width=4)
        text(x + w - 5, y + 6, "BLAST", F(BOLD, 10), INK, anchor="ra")
    elif kind == "podium":
        d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
        d.polygon([(cx - 34, y + h), (cx - 22, cy + 6), (cx + 22, cy + 6), (cx + 34, y + h)], fill=(96, 62, 38))
        d.ellipse([cx - 15, cy - 38, cx + 15, cy - 8], fill=(255, 205, 150), outline=INK)
        d.line([cx + 20, cy + 8, cx + 8, cy - 16], fill=INK, width=3)
        d.ellipse([cx + 2, cy - 24, cx + 14, cy - 12], fill=INK)
        text(x + w - 5, y + 6, "MIC", F(BOLD, 10), RED, anchor="ra")
    _mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(_mask).rounded_rectangle([0, 0, w - 1, h - 1], 6, fill=255)
    img.paste(_layer.crop((x, y, x + w, y + h)), (x, y), _mask)
    d = _base

# ---- heroes: Kyiv / Gambia / Fort Hood (order shuffled for b477) ----
heroes = [
    (13, "barrage", "EUROPE · WAR", "Kyiv/Kaniv barrage: 123 drones, 25 cruise missiles, 4 killed", "CONFIRMED",
     "WHY: overnight strike scale; dam = CLAIM (#16)."),
    (1, "ballot", "AFRICA · ELECTION", "Gambia votes: Barrow seeks a 3rd term from 1.15M voters", "CONFIRMED",
     "WHY: marble voting, 7 candidates."),
    (7, "fort", "AMERICAS · MILITARY", "Fort Hood: Hasan firing squad set 1pm CST — scheduled", "CONFIRMED",
     "WHY: first since 1961; 2009 killed 13."),
]
for i, (n, kind, kick, head, status, why) in enumerate(heroes):
    x = 12 + i * 340; y = 200
    d.rounded_rectangle([x, y, x + 328, y + 228], 10, fill=CARD)
    scene(kind, x + 10, y + 10, 308, 104)
    badge(x + 16, y + 16, n)
    text(x + 12, y + 120, kick, F(BOLD, 11), RED)
    yy = para(x + 12, y + 136, head, F(BOLD, 17), 304, INK, 20, 3)
    para(x + 12, max(yy + 2, y + 196), why, F(SANS, 12), 202, MUT, 15, 2)
    pill(x + 328 - 104, y + 202, status)

# ---- 10 pictured cards (13 pictured with heroes) ----
cards = [
    (17, "tunnel", "ASIA", "Fujian tunnel fire kills 26", "CONFIRMED"),
    (4, "missile", "MIDDLE EAST", "Missile downed over Riyadh", "REPORTED"),
    (10, "jet", "HORMUZ", "F-16 down off Oman; pilot rescued", "CLAIM"),
    (18, "mine", "ASIA", "Reko Diq attack: 5 killed", "REPORTED"),
    (21, "btc", "MARKETS", "Bitcoin below $50k intraday", "REPORTED"),
    (23, "power", "EUROPE", "Ukraine all-day power cuts", "CONFIRMED"),
    (25, "forum", "MIDDLE EAST", "Doha Forum opens", "REPORTED"),
    (27, "tanker", "HORMUZ", "Tankers hit off Fujairah", "REPORTED"),
    (28, "plant", "EUROPE", "Sarov blast: 5 dead", "REPORTED"),
    (30, "podium", "AMERICAS", "Waltz named press secretary", "REPORTED"),
]
for i, (n, kind, kick, head, status) in enumerate(cards):
    x = 12 + (i % 5) * 202; y = 438 + (i // 5) * 116
    d.rounded_rectangle([x, y, x + 194, y + 108], 8, fill=CARD)
    scene(kind, x + 7, y + 7, 82, 62)
    badge(x + 10, y + 10, n, TEAL)
    text(x + 96, y + 9, kick, F(BOLD, 9), RED)
    para(x + 96, y + 23, head, F(BOLD, 12), 92, INK, 14, 4)
    pill(x + 8, y + 84, status)
    text(x + 188, y + 86, "2-src pool", F(SANS, 9), MUT, anchor="ra")

# ---- ALSO panel (remaining numbered stories) + map ----
also = [
    (2, "1.15M Gambians registered to vote", "CONFIRMED"), (3, "Marbles + 7 candidates in Gambia", "CONFIRMED"),
    (5, "Riyadh: 3rd straight night of threat", "REPORTED"), (6, "Farasan pier hit, limited damage", "REPORTED"),
    (8, "First US mil. execution since 1961", "CONFIRMED"), (9, "2009 Fort Hood attack killed 13", "CONFIRMED"),
    (11, "Pilot rescued by drone boat", "CLAIM"), (12, "F-16 cause disputed: Iran vs US", "CLAIM"),
    (14, "25 cruise missiles in Kyiv barrage", "CONFIRMED"), (15, "4 killed in Kyiv/Kaniv strikes", "CONFIRMED"),
    (16, "Kaniv dam hit; traffic closed", "CLAIM"), (19, "Reko: ~24–30 hostages, incl. foreigners", "REPORTED"),
    (20, "Reko Diq: 950+ people secured", "REPORTED"), (22, "BTC fears: quantum/AI encryption", "REPORTED"),
    (24, "Grid strikes drive Ukraine cuts", "CONFIRMED"), (26, "Araghchi at Doha amid stalemate", "REPORTED"),
    (29, "Sarov radiation reported normal", "REPORTED"), (31, "Hezbollah Qassem protest campaign", "REPORTED"),
    (32, "China-linked hackers: Artex claim", "CLAIM"), (33, "China denies the Artex claim", "CLAIM"),
    (34, "Bolton 6 months prison — 4 Dec", "CONFIRMED"), (35, "US jobs −6,000 in Nov — 4 Dec", "CONFIRMED"),
    (36, "Tunisia migrants 23 dead — 4 Dec", "CONFIRMED"),
]
d.rounded_rectangle([12, 678, 618, 984], 10, fill=TEAL)
text(26, 688, "ALSO TODAY — NUMBERED, WITH STATUS", F(BOLD, 15), (255, 230, 180))
text(604, 690, "34–36 = DATE CHECK", F(BOLD, 11), (255, 255, 255), anchor="ra")
for i, (n, s, status) in enumerate(also):
    col, row = i // 12, i % 12
    x = 26 + col * 300; y = 716 + row * 22
    d.ellipse([x, y, x + 20, y + 20], fill=GOLD)
    d.text((x + 10, y + 10), str(n), font=F(BOLD, 10), fill=INK, anchor="mm")
    text(x + 26, y + 3, s, F(SANS, 11.5), (255, 255, 255))
    dot = {"CONFIRMED": (90, 220, 140), "REPORTED": (255, 200, 90), "CLAIM": (205, 170, 255)}[status]
    d.ellipse([x + 282, y + 6, x + 292, y + 16], fill=dot)

# map panel right (b477 geometry)
mx, my, mw, mh = 630, 678, 382, 306
d.rounded_rectangle([mx, my, mx + mw, my + mh], 10, fill=(214, 232, 238))
text(mx + 14, my + 10, "WHERE IT HAPPENED — PINS = STORY №", F(BOLD, 13), INK)
# rough continents
land = (168, 196, 150)
d.polygon([(mx+30,my+70),(mx+110,my+52),(mx+128,my+96),(mx+92,my+128),(mx+70,my+176),(mx+48,my+128),(mx+26,my+104)], fill=land)  # Americas N
d.polygon([(mx+78,my+182),(mx+112,my+178),(mx+104,my+238),(mx+84,my+262),(mx+70,my+214)], fill=land)  # S America
d.polygon([(mx+164,my+78),(mx+196,my+54),(mx+286,my+44),(mx+352,my+66),(mx+356,my+104),(mx+322,my+128),(mx+300,my+116),(mx+286,my+162),(mx+268,my+128),(mx+240,my+150),(mx+222,my+118),(mx+188,my+112),(mx+166,my+98)], fill=land)  # Eurasia
d.polygon([(mx+168,my+132),(mx+196,my+122),(mx+232,my+128),(mx+246,my+160),(mx+228,my+214),(mx+208,my+248),(mx+192,my+206),(mx+172,my+168)], fill=(196, 178, 128))  # Africa
d.polygon([(mx+300,my+196),(mx+348,my+192),(mx+340,my+232),(mx+306,my+228)], fill=land)  # Australia
pins = [(1, mx+176, my+150), (4, mx+230, my+136), (7, mx+66, my+104), (10, mx+256, my+164),
        (13, mx+198, my+76), (17, mx+322, my+128), (18, mx+282, my+126), (23, mx+218, my+94),
        (25, mx+238, my+158), (27, mx+264, my+144), (28, mx+238, my+70), (30, mx+96, my+92),
        (31, mx+220, my+116)]
for n, px, py in pins:
    d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED, outline=(255, 255, 255), width=2)
    d.text((px, py), str(n), font=F(BOLD, 10), fill=(255, 255, 255), anchor="mm")
text(mx + 14, my + mh - 26, "Pins match hero/card numbers. Map is schematic.", F(SANS, 11), MUT)

# footer legend
d.rectangle([0, 990, W, H], fill=(10, 18, 34))
x = 16
for status in ("CONFIRMED", "REPORTED", "CLAIM"):
    x = pill(x, 999, status) + 10
text(x + 4, 1001, "= status as reported in the two-source pool", F(SANS, 12), PAPER)
text(1008, 1001, "Sources: wire/aggregator consensus · 5 Dec 2026", F(SANS, 12), PAPER, anchor="ra")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("wrote", out, img.size)
