#!/usr/bin/env python3
"""Render the Saturday World front page for 5 December 2026.

Dev-only renderer (needs Pillow). Draws one 1024x1024 newspaper page:
masthead, stat strip, Gambia lead with a marble-drum drawing, today's
diary rail, a schematic world map with numbered pins, a Friday grid of
stories reported this morning, a ticker and a DATE CHECK box.
Everything is drawn from the STORIES data below; nothing is read from
the network and nothing depends on the wall clock.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "entry.png")

W, H = 1024, 1024
PAPER = (246, 241, 227)
INK = (22, 35, 58)
INK_SOFT = (58, 74, 100)
RED = (180, 35, 24)
TEAL = (14, 107, 107)
GOLD = (192, 138, 30)
PALE = (233, 238, 243)
LAND = (203, 212, 222)
LINE = (180, 172, 150)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns a list of lines fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, xy, text, f, color, max_w, leading):
    """Draw a wrapped paragraph; returns the y after the last line."""
    x, y = xy
    for line in wrap(d, text, f, max_w):
        d.text((x, y), line, font=f, fill=color)
        y += leading
    return y


def tag(d, xy, label, fg, bg):
    """Small caps label chip; returns its width."""
    f = font(SANS_B, 13)
    w = int(d.textlength(label, font=f)) + 14
    x, y = xy
    d.rounded_rectangle([x, y, x + w, y + 20], radius=3, fill=bg)
    d.text((x + 7, y + 3), label, font=f, fill=fg)
    return w


# --- the day's verified stories -------------------------------------------
# (date, place) are the story's own date/place, never the contest date
# unless the story really happened on 5 December 2026.

LEAD = {
    "kicker": "LEAD  •  BANJUL, THE GAMBIA  •  OFFICIAL — IEC",
    "head": "GAMBIA VOTES TODAY",
    "sub": "Marbles, not ballots: 1.1 million voters choose a president",
    "body": ("Polls open 08:00–17:00 GMT at 1,773 stations. President "
             "Adama Barrow seeks a third term against six rivals, led by "
             "veteran Ousainou Darboe, 78, and Talib Bensouda. Each voter "
             "drops a marble in a candidate's drum. It rings a bell. "
             "Counting starts tonight; result expected tomorrow."),
    "why": ("WHY IT MATTERS: 10 years after Jammeh, Gambians judge "
            "Barrow's third-term bid."),
    "foot": "POLLS 08:00–17:00 GMT  •  1,146,474 VOTERS  •  RESULTS ≈ 6 DEC",
}

DIARY = [
    ("UAE × GREECE", "President Mohamed bin Zayed hosts PM Kyriakos "
     "Mitsotakis in Abu Dhabi today.", "OFFICIAL"),
    ("WORLD SOIL DAY", "The UN marks healthy soil and food security, "
     "observed every 5 December.", "OFFICIAL"),
    ("KING PHILIPPE", "Belgium's king ends a two-day visit to Lebanon; "
     "met Aoun, Salam and Berri.", "OFFICIAL"),
    ("EU WATCHES", "EU observers in Banjul, led by MEP Lopatka.", "REPORT"),
]

FRIDAY = [
    ("MARKETS", "Bitcoin under $50,000",
     "Low $48,490 Friday; worst week since Nov 2022; Fear & Greed 4/100, record low.",
     "OFFICIAL"),
    ("LEBANON", "Grenade wounds 3 soldiers",
     "Blast and gunfire hit an army patrol at Beirut airport amid Hezbollah protests.",
     "REPORT"),
    ("CHESS", "Chess: Sindarov leads 5–3",
     "41 moves in Geneva; Gukesh still winless in nine games, five to play.",
     "OFFICIAL"),
    ("CRICKET", "Andhra & Baroda reach final",
     "Semi-final wins on Friday set up India's domestic T20 decider.",
     "OFFICIAL"),
    ("INDIA", "RBI lifts repo rate to 6%",
     "+50bp from 5.50%; October CPI 6.09% tops tolerance; vote 5–1.",
     "OFFICIAL"),
    ("GAZA", "Rain floods refugee tents",
     "Downpours swamp shelters and damage buildings across the Strip.",
     "REPORT"),
    ("AFRICA", "Hakimi & Chawinga honoured",
     "Named African footballers of the year for 2026.",
     "REPORT"),
    ("UKRAINE", "Moscow: 900+ drones downed",
     "Russian claim, unverified; no independent count published.",
     "CLAIM"),
]

TICKER = ("ALSO REPORTED FRIDAY:  Newcastle 2–1 Man Utd  •  Barcelona 2–1 Atlético  •  "
          "Ressa testifies at Duterte trial, day 4")

DATECHECK = ("DATE CHECK — NOT 5 DEC:  Sarov blast, 3 Dec  •  Cheetah cubs, 4 Dec  •  "
             "RBI: Friday  •  Buffett died 1 Dec  •  Caine died 1 Dec  •  "
             "Rajya Sabha vote 3 Dec")

STATS = [
    ("1,146,474", "VOTERS IN GAMBIA TODAY"),
    ("7", "CANDIDATES ON THE BALLOT"),
    ("1,773", "POLLING STATIONS"),
    ("$48,490", "BITCOIN LOW, FRIDAY"),
]

# --- schematic world map ---------------------------------------------------
# Coarse lon/lat outlines, equirectangular projection into the map box.

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-75, 73), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 32), (-85, 30), (-90, 29), (-97, 26), (-105, 22), (-110, 24),
     (-115, 30), (-125, 40), (-125, 49), (-135, 58), (-150, 60), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-22, 70), (-30, 76),
     (-45, 76), (-58, 70), (-58, 64)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, 0), (-40, -5), (-35, -10),
     (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -50),
     (-73, -53), (-70, -45), (-72, -35), (-75, -20), (-80, -10),
     (-82, 0), (-80, 8)],
    [(-17, 15), (-10, 5), (-5, 5), (5, 5), (10, 4), (15, 0), (12, -5),
     (13, -12), (18, -20), (20, -30), (28, -33), (35, -25), (40, -15),
     (42, -5), (45, 0), (50, 10), (45, 12), (40, 15), (35, 20), (32, 30),
     (20, 32), (10, 35), (0, 35), (-6, 33), (-10, 30), (-15, 25),
     (-17, 20)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 60), (20, 65), (25, 70), (30, 70), (40, 68), (45, 65),
     (40, 60), (35, 55), (30, 50), (28, 45), (23, 40), (20, 38),
     (15, 38), (10, 37), (5, 38), (0, 36), (-5, 36)],
    [(40, 68), (55, 70), (70, 72), (90, 75), (110, 76), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (160, 58), (150, 50),
     (140, 45), (130, 40), (127, 38), (122, 32), (120, 25), (110, 20),
     (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 15),
     (75, 10), (72, 20), (65, 25), (60, 25), (55, 26), (50, 28),
     (48, 30), (45, 32), (42, 35), (40, 40), (38, 45), (35, 48),
     (32, 55), (35, 60), (40, 65)],
    [(113, -22), (114, -30), (118, -35), (125, -33), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -30),
     (150, -22), (146, -19), (142, -15), (140, -12), (135, -12),
     (130, -13), (125, -15), (120, -20), (115, -21)],
]

# (number, lon, lat, legend label); DISPLAY nudges pins that would
# overlap a neighbour on this schematic, with a leader line to the true spot.
PINS = [
    (1, -16.6, 13.5, "Banjul — Gambia votes"),
    (2, 54.4, 24.5, "Abu Dhabi — UAE×Greece"),
    (3, 35.5, 33.9, "Beirut — grenade"),
    (4, 6.1, 46.2, "Geneva — chess 5–3"),
    (5, 77.2, 28.6, "New Delhi — RBI 6%"),
    (6, -74.0, 40.7, "New York — Bitcoin <$50k"),
    (7, 34.5, 31.5, "Gaza — tents flooded"),
    (8, 69.2, 34.5, "Kabul — Taliban deny"),
    (9, 4.3, 52.1, "The Hague — Duterte trial"),
    (10, 37.6, 55.8, "Moscow — drones claim"),
    (11, -2.2, 53.5, "Manchester — Newcastle"),
    (12, 77.6, 25.7, "Kuno — cheetah cubs"),
]
DISPLAY = {3: (39.5, 37.5), 7: (29.5, 27.5), 11: (-6.0, 57.0)}


def project(lon, lat, box):
    x0, y0, x1, y1 = box
    x = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    y = y0 + (85.0 - lat) / 145.0 * (y1 - y0)
    return (x, y)


def draw_masthead(d):
    d.rectangle([0, 0, W, 108], fill=INK)
    d.text((24, 24), "THE SATURDAY WORLD", font=font(SERIF_B, 44), fill=WHITE)
    d.text((24, 82), "ONE DAY  •  ONE PAGE  •  THE WORLD'S NEWS",
           font=font(SANS_B, 14), fill=(212, 178, 90))
    d.text((W - 24, 26), "5 DECEMBER 2026", font=font(SERIF_B, 28),
           fill=WHITE, anchor="ra")
    d.text((W - 24, 66), "SATURDAY  •  MORNING EDITION",
           font=font(SANS_B, 14), fill=(212, 178, 90), anchor="ra")
    d.rectangle([0, 108, W, 112], fill=GOLD)


def draw_stats(d):
    y0, y1 = 112, 182
    d.rectangle([0, y0, W, y1], fill=WHITE)
    cw = W / 4
    for i, (num, label) in enumerate(STATS):
        x = i * cw
        if i:
            d.line([x, y0 + 10, x, y1 - 10], fill=LINE, width=1)
        d.text((x + cw / 2, y0 + 6), num, font=font(SERIF_B, 28),
               fill=RED if i == 3 else INK, anchor="ma")
        d.text((x + cw / 2, y0 + 42), label, font=font(SANS_B, 12),
               fill=INK_SOFT, anchor="ma")
    d.line([0, y1, W, y1], fill=INK, width=2)


def draw_marble_drum(d, cx, cy):
    """A ballot drum with marbles and a bell, drawn from shapes."""
    # drum body
    d.rounded_rectangle([cx - 62, cy - 58, cx + 62, cy + 62], radius=10,
                        fill=TEAL, outline=INK, width=2)
    d.ellipse([cx - 62, cy - 78, cx + 62, cy - 38], fill=(19, 140, 140),
              outline=INK, width=2)
    d.ellipse([cx - 34, cy - 72, cx + 34, cy - 48], fill=(8, 70, 70))
    # candidate picture squares on the drum
    for i, col in enumerate([(212, 178, 90), (180, 35, 24), (246, 241, 227)]):
        x = cx - 48 + i * 34
        d.rectangle([x, cy - 18, x + 26, cy + 8], fill=col, outline=INK)
        d.text((x + 13, cy - 15), str(i + 1), font=font(SANS_B, 13),
               fill=INK, anchor="ma")
    # bell on top
    d.polygon([(cx - 16, cy - 78), (cx + 16, cy - 78), (cx + 10, cy - 98),
               (cx - 10, cy - 98)], fill=GOLD, outline=INK)
    d.ellipse([cx - 4, cy - 100, cx + 4, cy - 92], fill=GOLD, outline=INK)
    # falling marbles
    for mx, my, col in [(cx - 78, cy - 30, RED), (cx + 80, cy + 6, GOLD),
                        (cx - 84, cy + 34, (40, 90, 160))]:
        d.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=col,
                  outline=INK, width=2)
        d.ellipse([mx - 6, my - 7, mx, my - 1], fill=WHITE)
    d.text((cx, cy + 64), "ONE MARBLE, ONE VOTE", font=font(SANS_B, 11),
           fill=INK_SOFT, anchor="ma")


def draw_lead(d):
    x0, y0, x1, y1 = 0, 182, 648, 478
    d.rectangle([x0, y0, x1, y1], fill=PAPER)
    d.text((24, y0 + 10), LEAD["kicker"], font=font(SANS_B, 13), fill=RED)
    d.text((24, y0 + 30), LEAD["head"], font=font(SERIF_B, 44), fill=INK)
    d.text((24, y0 + 84), LEAD["sub"], font=font(SERIF, 16), fill=INK_SOFT)
    d.line([24, y0 + 112, x1 - 24, y0 + 112], fill=LINE, width=1)
    # body text on the left, drum drawing on the right
    para(d, (24, y0 + 124), LEAD["body"], font(SERIF, 15), INK, 420, 18)
    draw_marble_drum(d, x1 - 105, y0 + 166)
    d.rounded_rectangle([24, y1 - 52, x1 - 24, y1 - 24], radius=4, fill=INK)
    d.text((36, y1 - 45), LEAD["why"], font=font(SANS_B, 12), fill=WHITE)
    d.text((24, y1 - 16), LEAD["foot"], font=font(SANS_B, 13), fill=RED)
    d.line([x1, y0, x1, y1], fill=INK, width=2)


def draw_diary(d):
    x0, y0, x1, y1 = 648, 182, W, 478
    d.rectangle([x0, y0, x1, y1], fill=(238, 232, 214))
    d.text((x0 + 20, y0 + 12), "TODAY'S DIARY — SAT 5 DEC",
           font=font(SANS_B, 14), fill=INK)
    d.line([x0 + 20, y0 + 34, x1 - 20, y0 + 34], fill=INK, width=2)
    y = y0 + 46
    for head, body, src in DIARY:
        d.text((x0 + 20, y), head, font=font(SANS_B, 15), fill=RED)
        tag(d, (x1 - 92, y), src, WHITE, TEAL if src == "OFFICIAL" else GOLD)
        y += 22
        y = para(d, (x0 + 20, y), body, font(SANS, 13), INK, x1 - x0 - 40, 17)
        y += 8
    d.line([0, y1, W, y1], fill=INK, width=2)

def draw_map(d):
    x0, y0, x1, y1 = 0, 478, W, 700
    d.rectangle([x0, y0, x1, y1], fill=PALE)
    d.text((24, y0 + 8), "WHERE IT HAPPENED", font=font(SANS_B, 15), fill=INK)
    d.text((W - 24, y0 + 8), "12 PLACES  •  5 DECEMBER + FRIDAY REPORTS",
           font=font(SANS_B, 12), fill=INK_SOFT, anchor="ra")
    box = (24, y0 + 34, W - 24, y1 - 52)
    d.rectangle(box, fill=(226, 233, 240), outline=LINE)
    for poly in CONTINENTS:
        pts = [project(lon, lat, box) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=INK_SOFT)
    for num, lon, lat, _label in PINS:
        tx, ty = project(lon, lat, box)
        px, py = project(*DISPLAY.get(num, (lon, lat)), box) \
            if num in DISPLAY else (tx, ty)
        if num in DISPLAY:
            d.line([tx, ty, px, py], fill=INK_SOFT, width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=INK)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED,
                  outline=WHITE, width=2)
        d.text((px, py - 7), str(num), font=font(SANS_B, 11), fill=WHITE,
               anchor="ma")
    # legend: two rows of six
    f = font(SANS, 11)
    colw = (W - 48) / 6
    for i, (_n, _lo, _la, label) in enumerate(PINS):
        cx = 24 + (i % 6) * colw
        cy = y1 - 46 + (i // 6) * 20
        d.text((cx, cy), "%d  %s" % (i + 1, label), font=f, fill=INK)
    d.line([0, y1, W, y1], fill=INK, width=2)


def draw_grid(d):
    x0, y0, x1, y1 = 0, 700, W, 934
    d.rectangle([x0, y0, x1, y1], fill=PAPER)
    d.text((24, y0 + 8), "REPORTED THIS MORNING — HAPPENED FRIDAY 4 DEC",
           font=font(SANS_B, 15), fill=INK)
    d.text((W - 24, y0 + 8), "EACH STORY LABELLED WITH ITS OWN DATE",
           font=font(SANS_B, 12), fill=INK_SOFT, anchor="ra")
    cw = (W - 48 - 3 * 12) / 4
    ch = 95
    for i, (kick, head, body, src) in enumerate(FRIDAY):
        cx = 24 + (i % 4) * (cw + 12)
        cy = y0 + 34 + (i // 4) * (ch + 10)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=WHITE, outline=LINE)
        d.text((cx + 10, cy + 7), "FRI 4 DEC  •  " + kick,
               font=font(SANS_B, 11), fill=RED)
        tag(d, (cx + cw - 78, cy + 5), src, WHITE,
            TEAL if src == "OFFICIAL" else (RED if src == "CLAIM" else GOLD))
        d.text((cx + 10, cy + 26), head, font=font(SANS_B, 14), fill=INK)
        para(d, (cx + 10, cy + 48), body, font(SANS, 11), INK_SOFT,
             cw - 20, 14)
    d.line([0, y1, W, y1], fill=INK, width=2)


def draw_footer(d):
    d.rectangle([0, 934, W, H], fill=INK)
    d.text((24, 942), TICKER, font=font(SANS_B, 12), fill=(212, 178, 90))
    d.text((24, 964), DATECHECK, font=font(SANS, 11), fill=WHITE)
    d.text((24, 986),
           "Sources: IEC Gambia  •  The Point  •  Reuters  •  Al Jazeera  •  WSJ  •  "
           "Cricbuzz  •  India Today  •  PIB  —  Morning edition, verified 07:30 WIB.",
           font=font(SANS, 12), fill=(180, 190, 205))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_stats(d)
    draw_lead(d)
    draw_diary(d)
    draw_map(d)
    draw_grid(d)
    draw_footer(d)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    print("wrote %s (%dx%d, %d bytes)" % (OUT, W, H, size))
    assert size <= 1048576, "entry.png over the 1 MiB limit"


if __name__ == "__main__":
    main()
