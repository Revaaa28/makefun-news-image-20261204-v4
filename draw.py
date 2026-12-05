#!/usr/bin/env python3
"""news-image-20261204 v4 — 'THE WORLD IN ONE DAY', Friday 4 December 2026.

Renders entry.png at 2048x2048 (SCALE = 2) and downscales to 1024x1024
with LANCZOS — the supersampled render recipe. All layout coordinates
below are in 1024-space; every draw call multiplies by SCALE.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

SCALE = 2
W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- palette
NAVY = (15, 41, 66)          # masthead / results bar
NAVY_DARK = (8, 18, 34)      # night scene
NAVY_SCENE = (27, 58, 95)    # jobs scene
CREAM = (243, 235, 216)      # page background
PAPER = (252, 249, 241)      # card body
INK = (26, 30, 36)
RED = (176, 32, 24)
WHYRED = (150, 52, 40)
TEAL = (0, 108, 96)
OLIVE = (122, 94, 18)
PURPLE = (92, 78, 158)
STEEL = (52, 92, 138)
GREEN = (18, 118, 62)
GOLD = (238, 178, 62)
PILL = (13, 33, 55)
CHIP_BLUE = (23, 78, 138)
CHIP_GREEN = (20, 122, 58)
CHIP_GOLD = (163, 106, 8)
STRAP = (203, 214, 228)
SRCGRAY = (104, 102, 96)
BOD = (52, 54, 58)

FD = "/usr/share/fonts/truetype/liberation/"
REG = "LiberationSans-Regular.ttf"
BOLD = "LiberationSans-Bold.ttf"


def F(name, size):
    return ImageFont.truetype(FD + name, int(round(size * SCALE)))


IMG = Image.new("RGB", (W * SCALE, H * SCALE), CREAM)
D = ImageDraw.Draw(IMG)
WARN = []


def X(v):
    return v * SCALE


def rect(x0, y0, x1, y1, fill=None, outline=None, width=1):
    D.rectangle([X(x0), X(y0), X(x1), X(y1)], fill=fill, outline=outline,
                width=max(1, int(round(width * SCALE))))


def rrect(x0, y0, x1, y1, r, fill=None, outline=None, width=1):
    D.rounded_rectangle([X(x0), X(y0), X(x1), X(y1)], radius=X(r), fill=fill,
                        outline=outline, width=max(1, int(round(width * SCALE))))


def ell(x0, y0, x1, y1, fill=None, outline=None, width=1):
    D.ellipse([X(x0), X(y0), X(x1), X(y1)], fill=fill, outline=outline,
              width=max(1, int(round(width * SCALE))))


def poly(pts, fill=None, outline=None):
    D.polygon([(X(a), X(b)) for a, b in pts], fill=fill, outline=outline)


def line(pts, fill, width=1):
    D.line([(X(a), X(b)) for a, b in pts], fill=fill,
           width=max(1, int(round(width * SCALE))))


def text(x, y, s, font, fill, anchor="la"):
    D.text((X(x), X(y)), s, font=font, fill=fill, anchor=anchor)


def tw(s, font):
    return D.textlength(s, font=font) / SCALE


def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(x, y, s, font, fill, maxw, lh, max_lines=None, tag=""):
    lines = wrap(s, font, maxw)
    if max_lines and len(lines) > max_lines:
        WARN.append(f"OVERFLOW {tag}: {len(lines)} lines > {max_lines}")
    for ln in lines:
        if tw(ln, font) > maxw + 0.5:
            WARN.append(f"WIDE {tag}: {ln[:50]}")
        text(x, y, ln, font, fill)
        y += lh
    return y


def badge(cx, cy, n):
    r = 13
    ell(cx - r, cy - r, cx + r, cy + r, fill=PILL, outline=(255, 255, 255), width=2.2)
    text(cx, cy - 7.5, str(n), F(BOLD, 14), (255, 255, 255), anchor="ma")


def pill(x_right, y, s, font_size=10.5):
    f = F(BOLD, font_size)
    w = tw(s, f) + 16
    rrect(x_right - w, y, x_right, y + 19, 9.5, fill=PILL)
    text(x_right - w / 2, y + 3.4, s, f, (255, 255, 255), anchor="ma")
    return w


def chip(x_right, y_bottom, kind):
    col = {"OFFICIAL": CHIP_BLUE, "CONFIRMED": CHIP_GREEN,
           "REPORTED": CHIP_GOLD}[kind]
    f = F(BOLD, 9)
    w = tw(kind, f) + 13
    rrect(x_right - w, y_bottom - 15, x_right, y_bottom, 3, fill=col)
    text(x_right - w / 2, y_bottom - 12.2, kind, f, (255, 255, 255), anchor="ma")
    return w


# ---------------------------------------------------------------- masthead
rect(0, 0, W, 152, fill=NAVY)
text(16, 11, "THE WORLD IN ONE DAY", F(BOLD, 19), (240, 234, 218))
text(W - 16, 14, "33 SOURCED STORIES · 13 DRAWN SCENES · 20 IN BRIEF · ALL TIMES UTC",
     F(BOLD, 12.5), (178, 192, 208), anchor="ra")
text(13, 33, "Friday 4 December 2026", F(BOLD, 76), (255, 255, 255))
text(16, 122, "Payrolls fall 6,000 in a 96,000 miss · Kyiv mourns 13 as drones hit "
              "the grid · Milei takes the Mercosur chair", F(REG, 15.5), STRAP)

# ---------------------------------------------------------------- numbers
rect(0, 152, W, 208, fill=(238, 226, 196))
rect(0, 152, W, 153.2, fill=(198, 182, 148))
rect(0, 206.8, W, 208, fill=(198, 182, 148))
text(16, 160, "FRIDAY", F(BOLD, 16), RED)
text(16, 180, "IN NUMBERS", F(BOLD, 16), INK)

STATS = [
    ("−6,000", "1", "US payrolls vs +90K expected"),
    ("71→44", "2", "drones launched vs downed"),
    ("69TH", "3", "Mercosur summit, Montevideo"),
    ("63", "8", "pardons signed on Friday"),
    ("71.85%", "9", "Ladakh council-poll turnout"),
    ("122", "11", "Steenkamp century, Namibia"),
]
STAT_X = [114, 262, 410, 576, 724, 876]
_big, _sup, _cap = F(BOLD, 30), F(BOLD, 14), F(REG, 10.5)
for (val, sup, cap), sx in zip(STATS, STAT_X):
    text(sx, 156, val, _big, INK)
    text(sx + tw(val, _big) + 3, 158, sup, _sup, RED)
    text(sx, 190, cap, _cap, (110, 96, 74))

# ---------------------------------------------------------------- heroes
HY0, HY1 = 216, 490           # hero card band
HSC = 84                      # scene height
HERO_X = [8, 347, 686]
HERO_W = 330


def scene_jobs(x):
    rect(x, HY0, x + HERO_W, HY0 + HSC, fill=NAVY_SCENE)
    for i in range(14):
        dx = x + 52 + i * 19
        rect(dx, HY0 + 12, dx + 10, HY0 + 14.2, fill=(225, 232, 240))
    bars = [(0.50, (240, 234, 218)), (0.64, (240, 234, 218)), (0.42, (240, 234, 218)),
            (0.70, (240, 234, 218)), (0.28, (196, 44, 38))]
    bw, gap, base = 44, 14, HY0 + HSC
    for j, (h, col) in enumerate(bars):
        bx = x + 18 + j * (bw + gap)
        rect(bx, base - h * HSC, bx + bw, base, fill=col)
    poly([(x + 268, HY0 + 26), (x + 320, HY0 + 46), (x + 292, HY0 + 46),
          (x + 300, HY0 + 64), (x + 264, HY0 + 36)], fill=(216, 48, 40))


def scene_kyiv(x):
    rect(x, HY0, x + HERO_W, HY0 + HSC, fill=NAVY_DARK)
    sil = [(0, 66, 42, 84), (48, 71, 96, 84), (102, 62, 150, 84),
           (156, 69, 210, 84), (216, 65, 262, 84), (268, 71, 330, 84)]
    for a, b, c, dd in sil:
        rect(x + a, HY0 + b, x + c, HY0 + dd, fill=(2, 6, 12))
    for mx, my, s in [(70, 18, 10), (168, 11, 8), (222, 21, 11)]:
        line([(x + mx - s, HY0 + my - s), (x + mx + s, HY0 + my + s)], (224, 60, 48), 3.2)
        line([(x + mx - s, HY0 + my + s), (x + mx + s, HY0 + my - s)], (224, 60, 48), 3.2)
        ell(x + mx - 3.2, HY0 + my - 3.2, x + mx + 3.2, HY0 + my + 3.2, fill=(240, 240, 235))
    line([(x + 26, HY0 + 84), (x + 56, HY0 + 38)], (200, 205, 190), 1.5)
    line([(x + 40, HY0 + 84), (x + 62, HY0 + 44)], (200, 205, 190), 1.5)


def scene_mercosur(x):
    rect(x, HY0, x + HERO_W, HY0 + HSC, fill=NAVY)
    pts = []
    for i in range(25):
        ang = math.pi * i / 24
        pts.append((x + 165 - 150 * math.cos(ang), HY0 + HSC - 34 * math.sin(ang)))
    pts += [(x + HERO_W, HY0 + HSC), (x, HY0 + HSC)]
    poly(pts, fill=(122, 84, 40))
    pins = [(70, (125, 190, 235), (255, 255, 255)), (140, (52, 168, 74), (250, 205, 40)),
            (205, (235, 238, 242), (52, 84, 160)), (272, (206, 44, 44), (44, 74, 160))]
    for px, c_out, c_in in pins:
        py = HY0 + 40
        line([(x + px, py + 10), (x + px, py + 22)], (220, 220, 215), 2.2)
        ell(x + px - 10, py - 10, x + px + 10, py + 10, fill=c_out)
        ell(x + px - 4.6, py - 4.6, x + px + 4.6, py + 4.6, fill=c_in)


HEROES = [
    (scene_jobs, "USA · ECONOMY", RED,
     "US payrolls fall 6,000 in November — a 96,000 miss against forecasts",
     "First negative print of the year. Sep–Oct revised down 78,000; the "
     "three-month average is now +47K. Nasdaq opened -1.3%.",
     "Last big reading before the Fed's 9 Dec call — a hike is still "
     "expected, but the FOMC split deepens.",
     "BLS · REUTERS", "OFFICIAL", "-6,000 JOBS"),
    (scene_kyiv, "UKRAINE · WAR", RED,
     "Kyiv mourns 13 dead as a fresh drone wave knocks out the power grid",
     "A day of mourning for the 13 killed in the capital on 2–3 Dec. "
     "Overnight: 71 drones launched, 44 downed, hits at 12 sites.",
     "The grid is the target as winter bites; Kyiv is putting F-16s onto "
     "the jet-powered Shaheds.",
     "UKRINFORM · AIR FORCE", "OFFICIAL", "71 DRONES"),
    (scene_mercosur, "SOUTH AMERICA · TRADE", TEAL,
     "Milei takes the Mercosur chair as Brazil threatens to go solo",
     "Uruguay's Orsi hands the rotating presidency to Argentina's Milei, "
     "chairing for a second time. No bilateral was scheduled.",
     "The bloc's giants pull apart over outside deals; the two capitals "
     "have no ambassadors exchanged.",
     "REUTERS · CLARÍN / EFE", "REPORTED", "69TH SUMMIT"),
]

_kf, _hf, _bf, _wf, _sf = F(BOLD, 13), F(BOLD, 23), F(REG, 12.5), F(REG, 10.8), F(BOLD, 10.5)
for idx, (scene, kick, kcol, head, body, why, src, chipkind, pilltxt) in enumerate(HEROES):
    x = HERO_X[idx]
    rect(x, HY0, x + HERO_W, HY1, fill=PAPER, outline=(206, 196, 172), width=1)
    scene(x)
    badge(x + 21, HY0 + 19, idx + 1)
    pill(x + HERO_W - 10, HY0 + 9, pilltxt)
    text(x + 13, HY0 + HSC + 8, kick, _kf, kcol)
    para(x + 13, HY0 + HSC + 26, head, _hf, INK, HERO_W - 26, 26, 3, f"hero{idx+1} head")
    para(x + 13, HY0 + HSC + 105, body, _bf, BOD, HERO_W - 26, 13.5, 3, f"hero{idx+1} body")
    para(x + 13, HY0 + HSC + 146, "WHY IT MATTERS — " + why, _wf, WHYRED,
         HERO_W - 26, 12.5, 2, f"hero{idx+1} why")
    text(x + 13, HY1 - 13, src, _sf, SRCGRAY)
    chip(x + HERO_W - 10, HY1 - 3, chipkind)

# ---------------------------------------------------------------- small cards
ROW_Y = [498, 666]
CARD_W, CARD_H, SSCENE = 197, 160, 48


def sc_tents(x, y):
    rect(x, y, x + CARD_W, y + SSCENE, fill=(148, 164, 178))
    for i in range(9):
        rx = x + 8 + i * 22
        line([(rx, y + 10), (rx - 5, y + 26)], (226, 232, 238), 1.2)
    for j, tx_ in enumerate([16, 62, 108, 152]):
        col = (238, 236, 228) if j % 2 == 0 else (206, 204, 196)
        poly([(x + tx_, y + SSCENE), (x + tx_ + 19, y + 23), (x + tx_ + 38, y + SSCENE)], fill=col)


def sc_chess(x, y):
    sq = CARD_W / 8
    for r in range(2):
        for c in range(8):
            col = (240, 234, 218) if (r + c) % 2 == 0 else (146, 106, 66)
            rect(x + c * sq, y + r * (SSCENE / 2), x + (c + 1) * sq, y + (r + 1) * (SSCENE / 2), fill=col)
    ell(x + 58, y + 6, x + 71, y + 19, fill=(20, 20, 20))
    poly([(x + 54, y + 42), (x + 75, y + 42), (x + 69, y + 18), (x + 60, y + 18)], fill=(20, 20, 20))
    rect(x + 52, y + 40, x + 77, y + 44, fill=(20, 20, 20))


def sc_f1(x, y):
    rect(x, y, x + CARD_W, y + SSCENE, fill=(24, 26, 34))
    cols = [(214, 48, 44), (245, 242, 235)]
    for i in range(6):
        fx = x + 12 + i * 30
        poly([(fx, y + 5), (fx + 22, y + 5), (fx + 11, y + 18)], fill=cols[i % 2])
    rect(x, y + 34, x + CARD_W, y + SSCENE, fill=(38, 40, 48))


def sc_rocket(x, y):
    rect(x, y, x + CARD_W, y + 18, fill=(96, 140, 190))
    rect(x, y + 18, x + CARD_W, y + 34, fill=(226, 148, 66))
    rect(x, y + 34, x + CARD_W, y + SSCENE, fill=(240, 226, 192))
    cx = x + CARD_W / 2
    poly([(cx, y + 3), (cx + 7, y + 17), (cx - 7, y + 17)], fill=(245, 245, 242))
    rect(cx - 7, y + 17, cx + 7, y + 33, fill=(245, 245, 242))
    poly([(cx - 7, y + 26), (cx - 14, y + 39), (cx - 7, y + 39)], fill=(206, 44, 38))
    poly([(cx + 7, y + 26), (cx + 14, y + 39), (cx + 7, y + 39)], fill=(206, 44, 38))
    poly([(cx - 3.5, y + 33), (cx + 3.5, y + 33), (cx, y + 44)], fill=(240, 160, 50))


def sc_pardons(x, y):
    rect(x, y, x + CARD_W, y + SSCENE, fill=(250, 250, 247))
    for i, lw in enumerate([150, 128, 150]):
        rect(x + 14, y + 9 + i * 11, x + 14 + lw, y + 12 + i * 11, fill=(38, 58, 110))
    ell(x + 152, y + 30, x + 174, y + 45, fill=(206, 158, 44), outline=(160, 118, 26), width=1.3)


def sc_ladakh(x, y):
    rect(x, y, x + CARD_W, y + SSCENE, fill=(168, 198, 226))
    poly([(x, y + SSCENE), (x + 44, y + 12), (x + 88, y + SSCENE)], fill=(128, 142, 156))
    poly([(x + 56, y + SSCENE), (x + 108, y + 7), (x + 160, y + SSCENE)], fill=(104, 120, 138))
    poly([(x + 118, y + SSCENE), (x + 158, y + 18), (x + CARD_W, y + SSCENE)], fill=(128, 142, 156))
    rect(x + 156, y + 27, x + 186, y + 40, fill=(250, 250, 248), outline=(170, 170, 165), width=0.8)
    rect(x + 156, y + 32.5, x + 186, y + 35.5, fill=(196, 44, 38))


def sc_canada(x, y):
    rect(x, y, x + CARD_W, y + SSCENE, fill=(243, 238, 226))
    cx, cy = x + 52, y + 24
    pts = []
    for i in range(24):
        ang = math.radians(i * 15)
        r = 16 if i % 2 == 0 else 6
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    poly(pts, fill=(206, 36, 30))


def sc_italy(x, y):
    rect(x, y, x + CARD_W, y + SSCENE, fill=(24, 138, 66))
    rect(x + 78, y + 27, x + 120, y + SSCENE, fill=(196, 164, 104))
    rect(x + 88, y + 30, x + 91, y + 41, fill=(240, 236, 220))
    rect(x + 106, y + 30, x + 109, y + 41, fill=(240, 236, 220))


def sc_sa(x, y):
    rect(x, y, x + CARD_W, y + 21, fill=(10, 46, 30))
    rect(x, y + 21, x + CARD_W, y + SSCENE, fill=(24, 138, 66))
    ell(x + 66, y + 27, x + 132, y + 43, outline=(245, 245, 240), width=1.7)


def sc_ai(x, y):
    rect(x, y, x + CARD_W, y + SSCENE, fill=NAVY_DARK)
    pts = [(14, 10), (48, 16), (80, 13), (112, 23), (144, 29), (182, 40)]
    line([(x + a, y + b) for a, b in pts], (232, 84, 76), 2.1)
    for a, b in pts:
        ell(x + a - 2.8, y + b - 2.8, x + a + 2.8, y + b + 2.8, fill=(240, 120, 110))


SCENES = [sc_tents, sc_chess, sc_f1, sc_rocket, sc_pardons,
          sc_ladakh, sc_canada, sc_italy, sc_sa, sc_ai]

CARDS = [
    ("GAZA · HUMANITARIAN", RED, "UN chief: lift Gaza's aid barriers as storms batter tent camps",
     "Storms Tue–Wed flooded 20,000 tents and killed a boy of five.", "AFP · UN", "OFFICIAL", "1.4M IN TENTS"),
    ("SWITZERLAND · CHESS", OLIVE, "Sindarov lets a win slip as Game 9 is drawn in 41 moves",
     "A move-32 blunder in time trouble cost Sindarov the win.", "CHESS.COM · FIDE", "CONFIRMED", "DRAWN · 5.5–3.5"),
    ("ABU DHABI · FORMULA 1", (168, 74, 30), "Norris tops FP2 as McLaren and Red Bull duel for third",
     "Verstappen led FP1; Norris answered 1:25.178. Qualifying Sat.", "REUTERS · THE RACE", "REPORTED", "TIED 456–456"),
    ("USA · SPACE", TEAL, "Falcon 9 puts Canada's CHORUS radar pair in orbit",
     "Liftoff 12:55 UTC; booster B1090 landed on its 15th flight.", "FLORIDA TODAY · SPACEX", "CONFIRMED", "15TH FLIGHT"),
    ("USA · POLITICS", PURPLE, "Trump signs 63 pardons and a permitting law on Friday",
     "Biggest clemency day since the Jan 6 pardons.", "WHITE HOUSE · ABC NEWS", "OFFICIAL", "63 PARDONS"),
    ("INDIA · ELECTIONS", STEEL, "Ladakh votes in first joint polls for all eight councils",
     "182,216 voters, 266 candidates, 100 seats. Counting is on 6 Dec.", "DIPR LADAKH · NATIONPRESS", "OFFICIAL", "71.85% TURNOUT"),
    ("CANADA · ECONOMY", RED, "Canada adds 23,900 jobs as jobless rate falls to 6.4%",
     "First monthly gain since July; full-time work rose 47,000.", "STATCAN · REUTERS", "OFFICIAL", "+23,900 JOBS"),
    ("NEPAL · CRICKET", GREEN, "Italy win their first-ever ODI as Namibia rout Uganda",
     "Italy chased 158/3 in Kirtipur; Steenkamp's 122 powered Namibia.", "ICC · IANS", "REPORTED", "ITALY'S 1ST ODI WIN"),
    ("SOUTH AFRICA · CRICKET", GREEN, "Stubbs and Pretorius hundreds sink Bangladesh",
     "From 57/4, a 237 stand posted 357/8; SA take the series 2–0.", "REUTERS · ESPNCRICINFO", "CONFIRMED", "WON BY 123 RUNS"),
    ("USA · TECH / AI", PURPLE, "OpenAI revenue miss knocks the AI trade on Wall Street",
     "Annualised revenue near $50bn, ~20% under target; Nvidia slid ~4%.", "WSJ · MARKET WIRES", "REPORTED", "-20% VS TARGET"),
]

_ck, _ch, _cb, _cs = F(BOLD, 10.5), F(BOLD, 15), F(REG, 10.5), F(BOLD, 8)
for i, (kick, kcol, head, body, src, chipkind, pilltxt) in enumerate(CARDS):
    row, col = divmod(i, 5)
    x = 8 + col * 202.5
    y = ROW_Y[row]
    rect(x, y, x + CARD_W, y + CARD_H, fill=PAPER, outline=(206, 196, 172), width=1)
    SCENES[i](x, y)
    badge(x + 17, y + 17, i + 4)
    pill(x + CARD_W - 7, y + 7, pilltxt, 10)
    text(x + 8, y + SSCENE + 5, kick, _ck, kcol)
    para(x + 8, y + SSCENE + 19, head, _ch, INK, CARD_W - 16, 17, 3, f"card{i+4} head")
    para(x + 8, y + SSCENE + 72, body, _cb, BOD, CARD_W - 16, 12, 2, f"card{i+4} body")
    text(x + 8, y + CARD_H - 17, src, _cs, SRCGRAY)
    chip(x + CARD_W - 7, y + CARD_H - 4, chipkind)

# ---------------------------------------------------------------- timeline
TY = 832
text(8, TY, "TIMELINE (UTC)", F(BOLD, 13), INK)
para(152, TY - 1,
     "03:30 Qualifier opens · 08:00 Air Force bulletin: 44 of 71 downed · 09:30 FP1: "
     "Verstappen · 12:55 CHORUS liftoff · 13:30 US jobs -6K, Canada +23.9K · 14:00 Game 9 "
     "begins · 15:00 Michigan sentiment 55.7 · Sundown: Hanukkah begins · 20:17 NROL-132 held",
     F(REG, 11), BOD, W - 160, 13.5, 2, "timeline")

# ---------------------------------------------------------------- map + also
MY = 864
text(8, MY, "THE DAY ON THE MAP — PINS 1–13", F(BOLD, 12.5), INK)
MAP_X, MAP_Y, MAP_W, MAP_H = 8, 880, 250, 58
_mask = Image.new("L", (MAP_W * 2, MAP_H * 2), 0)
_md = ImageDraw.Draw(_mask)
LAND = [
    [(6, 6), (58, 2), (80, 12), (72, 26), (54, 30), (44, 40), (28, 34), (14, 22), (4, 16)],
    [(56, 40), (76, 38), (86, 50), (78, 72), (64, 80), (54, 58), (52, 46)],
    [(128, 30), (154, 26), (166, 38), (160, 58), (148, 72), (134, 60), (126, 44)],
    [(116, 4), (152, 0), (208, 2), (242, 10), (248, 26), (230, 34), (206, 30),
     (198, 40), (178, 36), (168, 28), (150, 30), (138, 20), (122, 14)],
    [(196, 40), (204, 40), (202, 54), (194, 48)],
    [(218, 54), (242, 52), (246, 62), (234, 72), (220, 66)],
]
for p in LAND:
    _md.polygon([(a * 2, b * 2) for a, b in p], fill=255)
_mp = _mask.load()
for gy in range(0, MAP_H, 4):
    for gx in range(0, MAP_W, 4):
        if _mp[gx * 2, gy * 2] > 0:
            ell(MAP_X + gx - 1.1, MAP_Y + gy - 1.1, MAP_X + gx + 1.1, MAP_Y + gy + 1.1,
                fill=(96, 110, 128))
PINS = {10: (88, 8), 13: (68, 17), 1: (92, 19), 7: (95, 31), 5: (148, 13),
        2: (172, 8), 9: (197, 16), 4: (170, 28), 6: (187, 30), 11: (207, 31),
        3: (99, 52), 12: (166, 52)}
_pf = F(BOLD, 8)
for n, (px, py) in PINS.items():
    cx, cy = MAP_X + px, MAP_Y + py
    ell(cx - 7.5, cy - 7.5, cx + 7.5, cy + 7.5, fill=NAVY)
    text(cx, cy - 4.6, str(n), _pf, (255, 255, 255), anchor="ma")
text(8, MAP_Y + MAP_H + 4, "Pins match the numbered stories above.", F(REG, 9.5), (120, 116, 106))

# ---------------------------------------------------------------- also briefs
AX = 272
text(AX, MY, "ALSO ON FRIDAY — 20 MORE STORIES, ALL SOURCED", F(BOLD, 14.5), INK)
BRIEFS_L = [
    ("AI ACCORD", "White House sets the clock: auditor hired by 31 Dec", "REUTERS"),
    ("CONSUMERS", "Michigan sentiment jumps to 55.7, a 10-month high", "REUTERS"),
    ("WOODS", "Round 2 done: 75 for +8, still last of 20 in Nassau", "AP"),
    ("ILT20", "Vipers beat Warriorz by 14 runs in Sharjah", "ESPNCRICINFO"),
    ("FIJI", "Constitution vote put off to 14–18 Dec sittings", "LISTINGS"),
    ("HANUKKAH", "First candle lit at sundown, menorahs worldwide", "LISTINGS"),
    ("CINEMA", "“Violent Night 2” opens in US cinemas", "CHRONOPIN"),
    ("RETREAT", "PM Wong in Ipoh for the 13th leaders' retreat", "CNA"),
    ("PHILIPPINES", "Debt hits ₱19.95tn at end-October", "TREASURY"),
    ("VENEZUELA", "December pardons promised, no names given", "FORO PENAL"),
]
BRIEFS_R = [
    ("EU", "Budget deal missed; €45bn Ukraine loan to Dec summit", "EUALIVE"),
    ("INDIA", "Bank staff back to normal after Thursday's strike (3 Dec)", "ECON. TIMES"),
    ("EPSTEIN", "Files bill clears Senate; victims may sue (3 Dec)", "REUTERS"),
    ("KIM JONG UN", "China visit confirmed over (3 Dec)", "AJP"),
    ("PAPUA", "300 more police flown into Jayapura (3 Dec)", "REUTERS"),
    ("MLS", "League switches to five divisions for 2027–28 (3 Dec)", "MLS"),
    ("AUSTRALIA", "October trade surplus A$1.538bn (3 Dec)", "ABS"),
    ("SOUTH AFRICA", "Current account back to 0.0% of GDP (3 Dec)", "SARB"),
    ("BOTSWANA", "Central bank holds rates at 5.50% (3 Dec)", "B. OF BOTSWANA"),
    ("KOREA", "Crypto cross-border reporting rules bite (3 Dec)", "YONHAP"),
]
_bt, _bo, _bx = F(BOLD, 8.8), F(BOLD, 8.8), F(REG, 8.8)
for coldata, cx0, cx1 in [(BRIEFS_L, AX, 640), (BRIEFS_R, 652, 1016)]:
    for j, (tag, txt, outlet) in enumerate(coldata):
        by = 882 + j * 8.6
        text(cx0, by, tag, _bt, INK)
        tx = cx0 + tw(tag, _bt) + 5
        text(tx, by, txt, _bx, BOD)
        if tx + tw(txt, _bx) > cx1 - tw(outlet, _bo) - 8:
            WARN.append(f"BRIEF CROWD {tag}")
        text(cx1, by, outlet, _bo, SRCGRAY, anchor="ra")

# ---------------------------------------------------------------- results
RY = 972
rect(0, RY, W, RY + 24, fill=NAVY)
text(14, RY + 5, "RESULTS IN", F(BOLD, 14), GOLD)
para(118, RY + 1,
     "Game 9 drawn — Sindarov leads 5.5–3.5 · South Africa beat Bangladesh by 123 runs · "
     "Football: Bayern 1–0 Paderborn · Bologna 1–0 Roma · Toulouse 0–2 PSG · Alavés 2–2 "
     "Espanyol · Sporting 3–2 Marítimo · Sheff Utd 1–1 West Ham · ILT20: Vipers by 14 runs · "
     "NROL-132 held — new NET Sat 19:48 UTC",
     F(REG, 11), (238, 240, 244), W - 132, 11.5, 2, "results")

# ---------------------------------------------------------------- excluded + footer
para(8, 998,
     "EXCLUDED — NOT 4 DEC: Fiji vote (14–18 Dec) · Chess Game 10 (6 Dec) · WBBL final "
     "(5 Dec) · Big 12 final (5 Dec) · Gambia election (5 Dec) · F1 qualifying (5 Dec) · "
     "Ladakh count (6 Dec) · Kyiv 8-killed strike (2 Dec) · Gaza tent floods first reported "
     "(2 Dec) · India bank strike (3 Dec) · Claims 181K + Challenger 75,321 (3 Dec) · ADP +76K "
     "(2 Dec) · Brazil GDP (2 Dec) · Japan PMI (3 Dec)",
     F(REG, 8.5), (146, 62, 48), W - 16, 9, 2, "excluded")
text(8, 1016,
     "All 33 stories happened or were first reported on Friday 4 December 2026 (any time "
     "zone); briefs from earlier days carry their date. Scenes are drawn editorial artwork, "
     "not photographs.", F(REG, 7.5), (120, 116, 106))
text(W - 8, 1016, "WIRES: REUTERS · AP · AFP · BLS · STATCAN · UKRINFORM",
     F(BOLD, 8), (70, 72, 76), anchor="ra")

# ---------------------------------------------------------------- save
OUT = IMG.resize((W, H), Image.LANCZOS)
OUT.save(os.path.join(HERE, "entry.png"))
OUT.resize((300, 300), Image.LANCZOS).save(os.path.join(HERE, "proof-300px.png"))
for w_ in WARN:
    print("WARN:", w_)
print("warnings:", len(WARN))
print("saved entry.png")
