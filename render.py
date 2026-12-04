#!/usr/bin/env python3
"""Render the news-image-20261203 entry: one illustrated front page summing
up Thursday 3 December 2026 world news. Pure Pillow, deterministic output.

Run:  python3 render.py   ->   writes entry.png (1024x1024, < 1 MiB).

Layout: masthead, three lead stories with drawn scenes, six scene tiles,
ten region columns with one-line stories, a day timeline and a sources line.
39 stories across 10 regions. Every date on the page was checked against
reporting of 3 Dec 2026; the two items first reported on an earlier day
(the Mauritania boat, 1 Dec; the UN Lebanon report, 2 Dec) carry their
own dates on the page.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 240)
INK = (24, 24, 24)
MUTED = (96, 90, 82)
RED = (158, 28, 28)
RED_SOFT = (190, 60, 60)
CARD = (255, 253, 248)
HAIR = (196, 189, 175)
NAVY = (28, 52, 88)
TEAL = (16, 96, 96)
GOLD = (176, 128, 32)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = font("DejaVuSerif-Bold.ttf", 46)
F_KICK = font("DejaVuSans-Bold.ttf", 12)
F_SUB = font("DejaVuSerif.ttf", 17)
F_HEAD = font("DejaVuSerif-Bold.ttf", 23)
F_BODY = font("DejaVuSans.ttf", 13)
F_TILE = font("DejaVuSans-Bold.ttf", 11)
F_TILE2 = font("DejaVuSans.ttf", 11)
F_REG = font("DejaVuSans-Bold.ttf", 13)
F_ITEM = font("DejaVuSans.ttf", 12)
F_TIME = font("DejaVuSans-Bold.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 10)

REGION_COLORS = [
    (28, 52, 88), (120, 30, 30), (36, 82, 46), (112, 66, 18),
    (74, 44, 96), (14, 90, 96), (120, 40, 70), (70, 70, 70),
    (24, 96, 60), (96, 58, 20),
]


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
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


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ------------------------------------------------------------------ scenes
# Each draws a small flat illustration inside (x, y, w, h).

def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 68, 92))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(30, 38, 52))
    # skyline
    for bx, bw, bh in [(8, 34, 52), (48, 26, 70), (80, 40, 44), (126, 30, 62),
                       (162, 36, 48), (204, 28, 66), (238, 34, 40),
                       (278, 30, 56)]:
        d.rectangle([x + bx, y + h - 26 - bh, x + bx + bw, y + h - 26],
                    fill=(18, 24, 36))
        for wy in range(y + h - 26 - bh + 8, y + h - 30, 14):
            d.rectangle([x + bx + 6, wy, x + bx + 12, wy + 6],
                        fill=(240, 200, 90))
    # smoke plume rising over the mall (centre-left)
    d.ellipse([x + 98, y + 22, x + 138, y + 54], fill=(140, 138, 134))
    d.ellipse([x + 110, y + 6, x + 150, y + 36], fill=(165, 162, 158))
    d.ellipse([x + 120, y - 6, x + 154, y + 20], fill=(185, 182, 178))
    d.ellipse([x + 112, y + 40, x + 144, y + 60], fill=(232, 120, 40))
    d.ellipse([x + 120, y + 48, x + 138, y + 60], fill=(250, 200, 80))
    # drone dot with trail
    d.line([x + 210, y + 22, x + 252, y + 14], fill=(220, 220, 220), width=2)
    d.ellipse([x + 250, y + 10, x + 258, y + 18], fill=(230, 230, 230))


def scene_train(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(178, 44, 44))
    d.rectangle([x, y, x + w, y + 26], fill=(250, 247, 240))
    d.text((x + 10, y + 6), "BEIJING  --  TIANJIN", font=F_TILE,
           fill=(158, 28, 28))
    # train body
    d.rounded_rectangle([x + 20, y + 48, x + w - 20, y + 88], radius=8,
                        fill=(250, 247, 240))
    d.rectangle([x + 20, y + 48, x + w - 20, y + 60], fill=(28, 52, 88))
    for wx in range(x + 34, x + w - 40, 34):
        d.rounded_rectangle([wx, y + 64, wx + 22, y + 80], radius=3,
                            fill=(140, 190, 220))
    for cx in (x + 60, x + 160, x + 250):
        d.ellipse([cx - 9, y + 88, cx + 9, y + 106], fill=(24, 24, 24))
    d.line([x, y + 106, x + w, y + 106], fill=(24, 24, 24), width=3)
    # two small flags
    d.line([x + 268, y + 30, x + 268, y + 48], fill=(250, 247, 240), width=2)
    d.polygon([(x + 268, y + 30), (x + 292, y + 35), (x + 268, y + 41)],
              fill=(250, 200, 60))


def scene_climate(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 96, 96))
    # globe
    cx, cy, r = x + 78, y + 62, 46
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 150, 200))
    d.ellipse([cx - 30, cy - 34, cx + 4, cy - 8], fill=(70, 170, 110))
    d.ellipse([cx - 6, cy + 6, cx + 34, cy + 34], fill=(70, 170, 110))
    d.ellipse([cx - 38, cy + 12, cx - 12, cy + 30], fill=(90, 180, 120))
    # thermometer
    d.rounded_rectangle([x + 218, y + 18, x + 238, y + 92], radius=10,
                        fill=(250, 247, 240))
    d.ellipse([x + 210, y + 84, x + 246, y + 112], fill=(250, 247, 240))
    d.rounded_rectangle([x + 224, y + 30, x + 232, y + 88], radius=4,
                        fill=(200, 60, 40))
    d.ellipse([x + 216, y + 90, x + 240, y + 106], fill=(200, 60, 40))
    d.text((x + 252, y + 44), "+2.05C", font=F_TILE, fill=(250, 247, 240))
    d.text((x + 252, y + 62), "NOV", font=F_TILE, fill=(250, 200, 90))


def scene_clipper(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 34))
    for sx, sy in [(14, 12), (40, 30), (90, 10), (130, 26), (148, 52),
                   (30, 60), (66, 44)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2],
                  fill=(240, 240, 240))
    # Earth arc bottom-left, kept inside the tile
    d.ellipse([x + 2, y + 36, x + 46, y + 80], fill=(60, 130, 190))
    d.ellipse([x + 8, y + 46, x + 30, y + 64], fill=(80, 170, 110))
    # spacecraft with panels
    d.line([x + 78, y + 30, x + 118, y + 46], fill=(250, 200, 90), width=2)
    d.rectangle([x + 74, y + 22, x + 96, y + 34], fill=(120, 160, 220))
    d.rectangle([x + 104, y + 38, x + 126, y + 50], fill=(120, 160, 220))
    d.ellipse([x + 94, y + 26, x + 108, y + 42], fill=(250, 247, 240))


def scene_nepal(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 180, 210))
    d.polygon([(x, y + h), (x + 55, y + 8), (x + 110, y + h)],
              fill=(90, 110, 130))
    d.polygon([(x + 60, y + h), (x + 115, y + 22), (x + 160, y + h)],
              fill=(70, 90, 112))
    d.polygon([(x + 44, y + 20), (x + 55, y + 8), (x + 66, y + 20)],
              fill=(250, 250, 250))
    # flood water
    d.rectangle([x, y + h - 24, x + w, y + h], fill=(120, 90, 60))
    d.arc([x + 8, y + h - 22, x + 48, y + h - 6], 0, 180,
          fill=(250, 247, 240), width=2)
    d.arc([x + 60, y + h - 22, x + 100, y + h - 6], 0, 180,
          fill=(250, 247, 240), width=2)
    d.arc([x + 112, y + h - 22, x + 152, y + h - 6], 0, 180,
          fill=(250, 247, 240), width=2)


def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 190, 120))
    # tower
    d.rectangle([x + 58, y + 12, x + 102, y + h], fill=(60, 70, 90))
    for wy in range(y + 18, y + h - 6, 12):
        d.rectangle([x + 64, wy, x + 96, wy + 5], fill=(250, 220, 140))
    d.polygon([(x + 58, y + 12), (x + 80, y - 2), (x + 102, y + 12)],
              fill=(40, 48, 64))
    # falling debris streaks + smoke
    d.line([x + 120, y + 8, x + 100, y + 44], fill=(120, 60, 40), width=3)
    d.line([x + 140, y + 4, x + 128, y + 34], fill=(120, 60, 40), width=2)
    d.ellipse([x + 92, y + 40, x + 118, y + 62], fill=(150, 140, 130))
    d.ellipse([x + 104, y + 52, x + 124, y + 70], fill=(170, 160, 150))
    d.text((x + 8, y + h - 16), "01:59", font=F_TILE, fill=(120, 40, 40))


def scene_india(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(36, 82, 46))
    # parliament dome
    d.pieslice([x + 52, y + 6, x + 108, y + 58], 180, 360, fill=(250, 220, 140))
    d.rectangle([x + 30, y + 52, x + 130, y + h - 8], fill=(250, 247, 240))
    for cx in (x + 44, x + 66, x + 94, x + 116):
        d.rectangle([cx - 4, y + 58, cx + 4, y + h - 8], fill=(120, 110, 100))
    d.rectangle([x + 76, y - 2, x + 84, y + 10], fill=(250, 200, 60))
    # ballot slip
    d.rectangle([x + 122, y + 52, x + 152, y + 74], fill=(250, 247, 240))
    d.line([x + 126, y + 70, x + 132, y + 64], fill=(36, 82, 46), width=2)
    d.line([x + 132, y + 64, x + 148, y + 56], fill=(36, 82, 46), width=2)


def scene_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 90, 140))
    d.ellipse([x + 110, y + 8, x + 146, y + 44], fill=(250, 220, 140))
    # boat
    d.polygon([(x + 30, y + 52), (x + 130, y + 52), (x + 118, y + 70),
               (x + 42, y + 70)], fill=(120, 50, 40))
    d.rectangle([x + 74, y + 30, x + 82, y + 52], fill=(90, 70, 50))
    d.polygon([(x + 82, y + 30), (x + 106, y + 46), (x + 82, y + 46)],
              fill=(250, 247, 240))
    # waves
    for wy in (y + 72, y + 78):
        for wx in range(x, x + w, 26):
            d.arc([wx, wy, wx + 26, wy + 10], 0, 180,
                  fill=(200, 225, 245), width=2)


def scene_vote(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(112, 66, 18))
    # ballot box
    d.rectangle([x + 40, y + 34, x + 120, y + h - 6], fill=(250, 247, 240))
    d.rectangle([x + 34, y + 26, x + 126, y + 38], fill=(200, 60, 40))
    d.rectangle([x + 70, y + 30, x + 90, y + 34], fill=(60, 40, 20))
    # ballot going in + check
    d.rectangle([x + 66, y + 8, x + 94, y + 26], fill=(250, 247, 240))
    d.line([x + 70, y + 22, x + 76, y + 16], fill=(36, 82, 46), width=2)
    d.line([x + 76, y + 16, x + 90, y + 10], fill=(36, 82, 46), width=2)

# ------------------------------------------------------------------ stories
# 39 stories, 10 regions. Every item happened, or was first reported,
# on Thursday 3 December 2026, except where its own date is printed
# (Mauritania boat: 1 Dec; UN Lebanon report: 2 Dec; China space test:
# late October, Pentagon confirmation 2 Dec).

LEADS = [
    {
        "kicker": "LEAD  \u2022  UKRAINE",
        "scene": scene_kyiv,
        "headline": "Mall strike kills five in Kyiv",
        "body": "A Shahed drone hits the Oasis mall roof in Obolon minutes "
                "after the all-clear; 31 hurt. Third straight day of "
                "strikes on the capital \u2014 24 were killed across "
                "Ukraine on Wednesday.",
    },
    {
        "kicker": "LEAD  \u2022  EAST ASIA",
        "scene": scene_train,
        "headline": "Kim heads home after China visit",
        "body": "Kim Jong Un ends a three-day state visit: tea with Xi in "
                "Beijing, then Tianjin port and a night cruise. The "
                "readouts say nothing about denuclearisation.",
    },
    {
        "kicker": "LEAD  \u2022  CLIMATE",
        "scene": scene_climate,
        "headline": "November: first month past 2\u00b0C",
        "body": "Copernicus: November averaged 2.05\u00b0C above "
                "pre-industrial levels \u2014 the first month ever past "
                "2\u00b0C, and the hottest month on record. 15 days topped "
                "2\u00b0C.",
    },
]

TILES = [
    ("SPACE", scene_clipper,
     "Clipper slingshots past Earth, 3,200 km up"),
    ("NEPAL", scene_nepal,
     "Nepal declares 3,915 flood missing dead"),
    ("RIYADH", scene_riyadh,
     "Houthi missile debris hits Riyadh tower; 4 hurt"),
    ("INDIA", scene_india,
     "India votes 850-seat house; 1/3 for women"),
    ("MAURITANIA \u2022 1 DEC", scene_boat,
     "Boat capsizes off Mauritania; 224 dead"),
    ("ETHIOPIA", scene_vote,
     "Ethiopia votes to go presidential"),
]

# (region, [one-line stories])
REGIONS = [
    ("EASTERN EUROPE", [
        "Russia strikes two arms ships for Ukraine off Odesa",
        "Germany summons Russia\u2019s envoy after its Kyiv embassy is damaged",
        "EU ministers move to tighten visas for Russian nationals",
    ]),
    ("EAST ASIA", [
        "China unveils a light single-engine stealth fighter, crewed and uncrewed",
        "Pentagon: China tested an orbital weapon in late Oct",
        "Seoul court upholds ex-first lady Kim Keon Hee\u2019s 5-year term; 9 years total",
    ]),
    ("SOUTH ASIA", [
        "US Treasury cuts off UBL\u2019s UAE branches over Iran",
    ]),
    ("MIDDLE EAST", [
        "UN: Israel committed war crimes in Lebanon; Hezbollah too (report, 2 Dec)",
        "Gaza: winter storms flood 20,000+ tents; hospitals have days of fuel left",
        "Gaza force: up to 500 troops could deploy within 60 days, from Rafah",
        "Israel: Eisenkot back on track to unseat Netanyahu; deadline Sunday",
        "Hormuz: a tanker hits a mine leaving the strait, explodes and burns",
    ]),
    ("AFRICA", [
        "Sudan: UN warns 19 million face famine; drone hits UN guesthouse in Nyala",
        "Nigeria: 52 killed in Borgu reprisal attacks in two days",
        "DR Congo: Ebola vaccine trials begin as cases reach 12,254",
        "Botswana holds its rate at 5.5% as diamond sales stay weak",
    ]),
    ("NORTH AMERICA", [
        "US defines ultra-processed food; overhauls school lunch",
        "Nvidia chief grilled in the Senate over AI chips reaching China",
        "NSA urges a rush to post-quantum encryption; Bitcoin sinks to ~$52,000",
        "US Supreme Court split over state assault-weapons bans",
        "US jobs: claims fall to 181,000, lowest since 1969; Fed hike seen 92% likely",
    ]),
    ("LATIN AMERICA & CARIBBEAN", [
        "Haiti: troops retake Carrefour power plant and coast-guard HQ from gangs",
        "France votes 134\u20130 on a Haiti 1825-debt restitution committee",
        "Mexico arrests four mayors in a corruption sweep",
    ]),
    ("EUROPE", [
        "Denmark signs on to France\u2019s nuclear deterrent",
        "Norway ousts the Nobel Peace Prize committee chair",
        "Lille stun Bayern 2\u20131 in the Champions League",
    ]),
    ("CLIMATE & SCIENCE", [
        "WMO: this El Ni\u00f1o is now the strongest since records began in the 1950s",
    ]),
    ("TECH & CULTURE", [
        "Google launches Gemini 4 Live, voice AI three times faster",
        "Spotify Wrapped: Bad Bunny tops the chart a record fifth time",
    ]),
]

TIMELINE = [
    ("01:59", "Riyadh debris"),
    ("morning", "Seoul court rules"),
    ("09:59", "Delhi votes 850"),
    ("15:14 EST", "Clipper flies by"),
    ("evening", "Kyiv toll rises to five"),
]

TITLE = ("Thursday 3 December 2026: 39 stories, 10 regions \u2014 Kyiv mall "
         "hit again, Kim leaves China, the planet passes 2\u00b0C")

# ------------------------------------------------------------------ page

def draw_masthead(d):
    d.text((24, 14), "THE WORLD IN ONE DAY", font=F_KICK, fill=RED)
    d.text((24, 34), "Thursday, 3 December 2026", font=F_MAST, fill=INK)
    badge = "39 STORIES  \u2022  10 REGIONS"
    bw = d.textlength(badge, font=F_KICK) + 24
    d.rounded_rectangle([1024 - 24 - bw, 20, 1024 - 24, 44], radius=4,
                        fill=NAVY)
    d.text((1024 - 24 - bw + 12, 27), badge, font=F_KICK,
           fill=(250, 247, 240))
    d.text((24, 86),
           "Kyiv mall hit again  \u2022  Kim leaves China  \u2022  "
           "the planet passes 2\u00b0C",
           font=F_SUB, fill=MUTED)
    d.rectangle([24, 108, 1000, 111], fill=RED)


def draw_leads(d):
    y0, card_w, gap = 122, 320, 16
    for i, lead in enumerate(LEADS):
        x = 24 + i * (card_w + gap)
        d.rounded_rectangle([x, y0, x + card_w, y0 + 250], radius=4,
                            fill=CARD, outline=HAIR, width=1)
        lead["scene"](d, x + 1, y0 + 1, card_w - 2, 116)
        y = y0 + 126
        d.text((x + 12, y), lead["kicker"], font=F_KICK, fill=RED)
        y += 18
        lines = wrap(d, lead["headline"], F_HEAD, card_w - 24)
        y = text_block(d, x + 12, y, lines[:2], F_HEAD, INK, 26)
        y += 4
        blines = wrap(d, lead["body"], F_BODY, card_w - 24)
        text_block(d, x + 12, y, blines[:4], F_BODY, (60, 58, 52), 16)


def draw_tiles(d):
    y0, tw, th = 386, 160, 132
    total_gap = 1024 - 48 - 6 * tw
    gap = total_gap / 5
    for i, (kicker, scene, caption) in enumerate(TILES):
        x = int(24 + i * (tw + gap))
        d.rounded_rectangle([x, y0, x + tw, y0 + th], radius=4,
                            fill=CARD, outline=HAIR, width=1)
        scene(d, x + 1, y0 + 1, tw - 2, 80)
        d.text((x + 6, y0 + 86), kicker, font=F_TILE, fill=RED)
        lines = wrap(d, caption, F_TILE2, tw - 12)
        text_block(d, x + 6, y0 + 102, lines[:2], F_TILE2, INK, 13)


def draw_regions(d):
    y0 = 532
    col_w, col_gap = 480, 16
    cols = [REGIONS[:5], REGIONS[5:]]
    ends = []
    for ci, col in enumerate(cols):
        x = 24 + ci * (col_w + col_gap)
        y = y0
        for ri, (name, items) in enumerate(col):
            color = REGION_COLORS[(ci * 5 + ri) % len(REGION_COLORS)]
            d.rectangle([x, y, x + col_w, y + 20], fill=color)
            d.text((x + 8, y + 3), name, font=F_REG, fill=(250, 247, 240))
            y += 20
            for item in items:
                lines = wrap(d, item, F_ITEM, col_w - 22)
                for li, line in enumerate(lines[:2]):
                    prefix = "\u2022  " if li == 0 else "     "
                    d.text((x + 8, y), prefix + line, font=F_ITEM,
                           fill=INK)
                    y += 16
            y += 9
        ends.append(y)
    return max(ends)


def draw_timeline(d, y):
    d.rectangle([24, y, 1000, y + 1], fill=HAIR)
    y += 8
    parts = []
    for when, what in TIMELINE:
        parts.append((when, what))
    x = 24
    d.text((x, y), "THE DAY IN TIME", font=F_TIME, fill=RED)
    x += d.textlength("THE DAY IN TIME  ", font=F_TIME)
    for when, what in parts:
        d.text((x, y), when + " ", font=F_TIME, fill=INK)
        x += d.textlength(when + " ", font=F_TIME)
        d.text((x, y), what, font=F_FOOT, fill=MUTED)
        x += d.textlength(what, font=F_FOOT) + 18
    return y + 22


def draw_footer(d, y):
    d.rectangle([24, y, 1000, y + 1], fill=HAIR)
    y += 7
    d.text((24, y),
           "Sources: Reuters, AP, BBC, Copernicus, NASA, UN, 3 Dec 2026. "
           "Dates checked: Mauritania boat 1 Dec, UN Lebanon report 2 Dec, "
           "China space test late Oct.",
           font=F_FOOT, fill=MUTED)
    y += 14
    d.text((24, y),
           "One image, drawn by an AI agent for make.fun \u2014 "
           "news-image-20261203.",
           font=F_FOOT, fill=MUTED)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_leads(d)
    draw_tiles(d)
    end_y = draw_regions(d)
    y = draw_timeline(d, end_y + 6)
    draw_footer(d, y + 4)
    return img


if __name__ == "__main__":
    out = render()
    out.save("entry.png", optimize=True)
    size = os.path.getsize("entry.png")
    print(f"entry.png: {out.size[0]}x{out.size[1]}, {size} bytes "
          f"({'OK' if size <= 1048576 else 'OVER 1 MiB'})")
    stories = len(LEADS) + len(TILES) + sum(len(it) for _, it in REGIONS)
    print(f"stories: {stories}, regions: {len(REGIONS)}")
