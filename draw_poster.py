#!/usr/bin/env python3
"""Draw the Dec 4, 2026 world-news digest poster (1024x1024 PNG)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (15, 27, 45)          # deep navy
CARD = (24, 42, 66)        # card navy
WHITE = (245, 247, 250)
MUTED = (176, 190, 208)
RED = (229, 57, 53)
DIV = (52, 76, 110)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
f_title = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 54)
f_sub = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 27)
f_chip = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 20)
f_head = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 27)
f_body = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 19)
f_foot = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 18)

STORIES = [
    ("MIDDLE EAST", (255, 138, 76),
     "Three tankers hit by mines in Strait of Hormuz",
     "Tankers hit mines in Hormuz; Saudi defences intercepted a Houthi missile at Riyadh."),
    ("EUROPE", (100, 181, 246),
     "Kremlin airs 'fake' transcript of UK-France leaders' call",
     "Moscow read out a bogus transcript; London and Paris denounced it as fake."),
    ("TECH", (77, 208, 160),
     "Nvidia chief admits chip smuggling at Senate hearing",
     "Jensen Huang acknowledged Nvidia chips were improperly smuggled into China."),
    ("ECONOMY", (255, 213, 74),
     "OECD lifts 2026 global growth forecast to 3.2%",
     "The Paris-based group raised its outlook from 2.9% and its 2027 forecast to 3.0%."),
    ("ASIA", (206, 147, 216),
     "Papua independence riots kill 64 in Indonesia",
     "Unrest linked to Papua independence left 64 dead and displaced thousands."),
    ("INDIA", (255, 112, 150),
     "RBI hikes repo rate 50 bps to 6.00%",
     "The central bank moved to curb inflation; ex-Punjab CM Amarinder Singh rejoined Congress."),
]


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# top red accent bar
d.rectangle([0, 0, W, 10], fill=RED)

# header
d.text((40, 34), "THE WORLD IN ONE IMAGE", font=f_title, fill=WHITE)
d.text((40, 108), "FRIDAY  ·  DECEMBER 4, 2026", font=f_sub, fill=MUTED)
d.line([40, 158, W - 40, 158], fill=DIV, width=2)

# story cards
x0, x1 = 40, W - 40
y = 172
card_h, gap = 124, 11
text_x = x0 + 26
text_w = x1 - text_x - 20
for tag, color, head, body in STORIES:
    d.rounded_rectangle([x0, y, x1, y + card_h], radius=10, fill=CARD)
    d.rectangle([x0, y + 8, x0 + 6, y + card_h - 8], fill=color)
    d.text((text_x, y + 12), tag, font=f_chip, fill=color)
    hl = wrap(d, head, f_head, text_w)
    by = y + 40
    for ln in hl[:2]:
        d.text((text_x, by), ln, font=f_head, fill=WHITE)
        by += 30
    bl = wrap(d, body, f_body, text_w)
    for ln in bl[:1]:
        d.text((text_x, by + 2), ln, font=f_body, fill=MUTED)
    y += card_h + gap

# footer
foot = "Sources: AP · Reuters · Gulf News · The Hindu · Just Security · OECD"
fw = d.textlength(foot, font=f_foot)
d.text(((W - fw) / 2, H - 38), foot, font=f_foot, fill=MUTED)

img.save("/home/hatch/workspace/makefun-free/news-image-dec4/entry.png", "PNG", optimize=True)
print("saved")
