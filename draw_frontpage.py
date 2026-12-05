#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Pure code drawing with Pillow + DejaVu fonts. No network, no randomness,
no clock: two runs produce byte-identical output.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 44
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

serif_b = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSerif-Bold.ttf", s)
serif = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSerif.ttf", s)
sans_b = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", s)
sans = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", s)

INK = (18, 18, 18)
PAPER = (250, 247, 238)
RULE = (120, 110, 95)
ACCENT = (158, 27, 24)
MUTED = (90, 84, 72)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(draw, text, font, width):
    """Greedy word wrap measured in pixels (no mid-word cuts)."""
    out = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            out.append("")
            continue
        line = words[0]
        for w in words[1:]:
            trial = line + " " + w
            if draw.textlength(trial, font=font) <= width:
                line = trial
            else:
                out.append(line)
                line = w
        out.append(line)
    return out


def para(draw, x, y, text, font, fill, width, leading):
    for ln in wrap(draw, text, font, width):
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def rule(y, weight=2):
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=weight)
    return y + weight + 8


# ---- masthead ----
y = 34
d.text((W // 2, y), "THE WORLD IN ONE PAGE", font=serif_b(58),
       fill=INK, anchor="ma")
y += 62
y = rule(y, 3)
d.text((MARGIN, y), "SATURDAY, 5 DECEMBER 2026", font=sans_b(21), fill=INK)
d.text((W - MARGIN, y), "WORLD NEWS  •  ONE PAGE  •  SEVEN STORIES",
       font=sans_b(21), fill=MUTED, anchor="ra")
y += 30
y = rule(y, 2)

# ---- lead story ----
y = para(d, MARGIN, y + 4,
         "F-16 DOWN NEAR",
         serif_b(64), INK, W - 2 * MARGIN, 70)
y = para(d, MARGIN, y - 6,
         "STRAIT OF HORMUZ",
         serif_b(64), INK, W - 2 * MARGIN, 70)
y = para(d, MARGIN, y + 2,
         "A US F-16 fighter jet goes down near the Strait of Hormuz on Friday "
         "and the pilot is rescued by an American drone boat. Trump says the "
         "pilot is in \u201cgreat shape\u201d; the cause is still unclear, with "
         "early signs pointing to hostile fire.",
         serif(25), INK, W - 2 * MARGIN, 33)
y += 8
y = rule(y, 2)

# ---- secondary stories: two columns ----
stories = [
    ("BOLTON JAILED FOR 6 MONTHS",
     "Former Trump national security adviser John Bolton is sentenced to six "
     "months in prison for mishandling classified material, plus a $2.25m fine."),
    ("BITCOIN BELOW $50,000",
     "Bitcoin falls below $50,000 for the first time since August 2024 as fears "
     "grow that AI could one day crack the encryption behind crypto."),
    ("NVIDIA MISSES FILING DEADLINE",
     "Nvidia misses its deadline to file its quarterly report, citing "
     "\u201cmaterial weaknesses\u201d in its financial controls; shares fall over 7%."),
    ("PAPUA UNREST TOLL HITS 62",
     "At least 62 people are dead in riots across Indonesia\u2019s Papua region "
     "after independence-anniversary protests, police say; 69 are injured."),
    ("LEBANON GRENADE ATTACK",
     "A grenade and gun attack wounds three Lebanese soldiers on Beirut\u2019s "
     "airport road as Hezbollah supporters hold a \u201cFriday of Rage\u201d."),
    ("IRAN OPEN TO US TALKS",
     "Iran\u2019s president says Tehran is ready for dialogue with the US and a "
     "peaceful resolution, as Pakistan offers to host talks in Islamabad."),
]

col_w = (W - 2 * MARGIN - 28) // 2
x0 = MARGIN
x1 = MARGIN + col_w + 28
top = y
for i, (kick, body) in enumerate(stories):
    x = x0 if i % 2 == 0 else x1
    yy = top + (i // 2) * 150
    d.text((x, yy), kick, font=sans_b(22), fill=ACCENT)
    yy = para(d, x, yy + 30, body, serif(21), INK, col_w, 27)
    if i % 2 == 0:
        d.line([(x1 - 14, top), (x1 - 14, top + 3 * 150 - 14)],
               fill=RULE, width=1)

y = top + 3 * 150 - 4
y = rule(y, 2)
d.text((MARGIN, y + 2),
       "Sources checked 5 Dec 2026: CNN, WSJ, Reuters, AP, Al Jazeera, "
       "Investopedia. All facts from same-day reporting.",
       font=sans(16), fill=MUTED)
d.text((MARGIN, y + 26),
       "Drawn entirely in code \u2014 no AI image generation, so no garbled text.",
       font=sans(16), fill=MUTED)

img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", img.size)
