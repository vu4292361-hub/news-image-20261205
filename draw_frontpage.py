"""Draw the front page of THE WORLD HERALD for Saturday 5 December 2026.

Pure code drawing with Pillow: no network, no image assets, no randomness,
so running the program twice produces byte-identical output.

Layout (1024 x 1024, warm paper background):
  masthead + dateline, double rule, red kicker, two-line headline,
  two-line deck, a code-drawn scene of the jet going down over the sea,
  caption, then six stories in a 2 x 3 grid, footer.
"""

import os

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
MARGIN = 40
CONTENT_WIDTH = WIDTH - 2 * MARGIN  # 944

PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (163, 22, 33)
GREY = (96, 96, 96)
LIGHT_RULE = (180, 172, 156)
SKY = (205, 226, 238)
SEA = (47, 111, 158)
WAVE = (120, 170, 205)
SUN = (242, 193, 78)
JET = (30, 30, 34)
SMOKE = (228, 228, 226)
CLOUD = (250, 250, 248)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")

DATE_LINE = "Saturday, 5 December 2026"
MASTHEAD = "THE WORLD HERALD"

HEADLINE_LINES = ["F-16 DOWN NEAR", "STRAIT OF HORMUZ"]
HEADLINE_KICKER = "MIDDLE EAST"
DECK = (
    "Pilot rescued by drone boat after the fighter goes down off Iran; "
    "cause undetermined, with early signs pointing to hostile fire."
)
CAPTION = (
    "A U.S. fighter went down near the Strait of Hormuz on Friday. "
    "The pilot was picked up by an uncrewed boat."
)

# Six supporting stories: (kicker, headline, body). Copy is kept short on
# purpose so every headline fits one line and every body two lines: the
# grid below gives each cell 26px for the headline and 42px for the body,
# so a headline that wraps to two lines would collide with its body.
STORIES = [
    (
        "UNITED STATES",
        "Bolton Gets 6 Months in Prison",
        "Former national security adviser sentenced for mishandling "
        "classified material; fined $2.25 million.",
    ),
    (
        "MARKETS",
        "Bitcoin Slips Below $50,000",
        "First time since August 2024, as a crypto sell-off deepens "
        "on security worries.",
    ),
    (
        "TECHNOLOGY",
        "Nvidia Misses Filing Deadline",
        "Chipmaker flags a material weakness in internal controls; "
        "shares fall more than 7%.",
    ),
    (
        "ASIA",
        "62 Dead in Papua Unrest",
        "Death toll rises in Indonesia's Papua region after an "
        "independence anniversary; 69 injured.",
    ),
    (
        "MIDDLE EAST",
        "Grenade Wounds 3 in Lebanon",
        "Soldiers hurt as Hezbollah supporters hold an 'Angry Friday' "
        "of protests.",
    ),
    (
        "DIPLOMACY",
        "Iran Open to Talks With U.S.",
        "President says Tehran is ready for dialogue to end the "
        "conflict; Pakistan offers to host.",
    ),
]

FOOTER = (
    "THE WORLD HERALD  •  SATURDAY, 5 DECEMBER 2026  •  "
    "Stories as reported on 4–5 December 2026"
)


def _font(path, size):
    """Load a TTF font, falling back to Pillow's built-in bitmap font."""
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


def wrap_text(draw, text, font, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered(draw, y, text, font, fill):
    """Draw one line centred on the page; returns its pixel height."""
    width = draw.textlength(text, font=font)
    x = (WIDTH - width) / 2
    draw.text((x, y), text, font=font, fill=fill)
    bbox = draw.textbbox((x, y), text, font=font)
    return bbox[3] - bbox[1]


def draw_hero(draw, x0, y0, x1, y1):
    """Code-drawn scene: a jet trailing smoke over the sea, boats below."""
    horizon = y0 + int((y1 - y0) * 0.58)
    draw.rectangle([x0, y0, x1, horizon], fill=SKY)
    draw.rectangle([x0, horizon, x1, y1], fill=SEA)
    draw.line([x0, horizon, x1, horizon], fill=INK, width=1)

    # Sun, top right.
    draw.ellipse([x1 - 78, y0 + 14, x1 - 46, y0 + 46], fill=SUN)

    # Two soft clouds.
    draw.ellipse([x0 + 60, y0 + 16, x0 + 150, y0 + 40], fill=CLOUD)
    draw.ellipse([x0 + 330, y0 + 8, x0 + 400, y0 + 28], fill=CLOUD)
    draw.ellipse([x0 + 640, y0 + 6, x0 + 700, y0 + 24], fill=CLOUD)

    # Wave strokes so the sea reads as water, not a flat blue block.
    # Kept clear of the two boats (near x0+170 and x0+800).
    for wx0, wy, wlen in [
        (x0 + 40, y0 + 92, 80), (x0 + 250, y0 + 104, 80),
        (x0 + 430, y0 + 90, 90), (x0 + 600, y0 + 114, 90),
        (x0 + 860, y0 + 98, 70), (x0 + 300, y0 + 122, 80),
        (x0 + 700, y0 + 126, 60),
    ]:
        draw.line([wx0, wy, wx0 + wlen, wy], fill=WAVE, width=2)

    # Smoke trail behind the jet: shrinking pale circles, up and left.
    for cx, cy, r in [
        (548, y0 + 34, 8), (522, y0 + 28, 7), (496, y0 + 24, 6),
        (470, y0 + 21, 5), (446, y0 + 19, 4),
    ]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SMOKE)

    # Jet silhouette, nose to the right, slightly nose-down.
    nose = (668, y0 + 52)
    tail_top = (566, y0 + 38)
    tail_bottom = (566, y0 + 58)
    draw.polygon([nose, tail_top, tail_bottom], fill=JET)
    # Swept main wing, down and back from the fuselage.
    draw.polygon(
        [(618, y0 + 48), (578, y0 + 84), (632, y0 + 52)], fill=JET
    )
    # Tail fin, up and back.
    draw.polygon(
        [(572, y0 + 42), (556, y0 + 16), (584, y0 + 44)], fill=JET
    )

    # Rescue boat on the water, right side; small boat far left.
    for bx, scale in [(800, 1.0), (170, 0.55)]:
        hull_top = horizon + int(14 * scale)
        hull_bottom = horizon + int(28 * scale)
        half = int(26 * scale)
        draw.polygon(
            [
                (bx - half, hull_top),
                (bx + half, hull_top),
                (bx + int(18 * scale), hull_bottom),
                (bx - int(18 * scale), hull_bottom),
            ],
            fill=(245, 245, 240),
            outline=INK,
        )
        mast_top = horizon - int(22 * scale)
        draw.line([(bx, hull_top), (bx, mast_top)], fill=INK, width=2)
        draw.polygon(
            [(bx, mast_top), (bx + int(14 * scale), mast_top + 6), (bx, mast_top + 12)],
            fill=RED,
        )

    draw.rectangle([x0, y0, x1, y1], outline=INK, width=1)


def render():
    """Build the front page and return it as a PIL Image."""
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)

    masthead_font = _font(SERIF_BOLD, 64)
    dateline_font = _font(SANS_BOLD, 17)
    kicker_font = _font(SANS_BOLD, 18)
    headline_font = _font(SERIF_BOLD, 54)
    deck_font = _font(SERIF, 23)
    caption_font = _font(SANS, 14)
    story_kicker_font = _font(SANS_BOLD, 15)
    story_head_font = _font(SANS_BOLD, 22)
    story_body_font = _font(SANS, 16)
    footer_font = _font(SANS, 14)

    # Top rule and masthead.
    draw.line([MARGIN, 24, WIDTH - MARGIN, 24], fill=INK, width=1)
    draw_centered(draw, 34, MASTHEAD, masthead_font, INK)

    # Dateline row: date left, tagline right.
    draw.text((MARGIN, 116), DATE_LINE.upper(), font=dateline_font, fill=INK)
    tagline = "WORLD NEWS  •  ONE PAGE"
    tag_width = draw.textlength(tagline, font=dateline_font)
    draw.text(
        (WIDTH - MARGIN - tag_width, 116), tagline, font=dateline_font, fill=INK
    )

    # Double rule under the dateline.
    draw.line([MARGIN, 148, WIDTH - MARGIN, 148], fill=INK, width=3)
    draw.line([MARGIN, 153, WIDTH - MARGIN, 153], fill=INK, width=1)

    # Kicker and two-line centred headline.
    draw.text((MARGIN, 168), HEADLINE_KICKER, font=kicker_font, fill=RED)
    y = 196
    for line in HEADLINE_LINES:
        y += draw_centered(draw, y, line, headline_font, INK) + 4

    # Deck, wrapped to the content width.
    y = 330
    for line in wrap_text(draw, DECK, deck_font, CONTENT_WIDTH):
        draw.text((MARGIN, y), line, font=deck_font, fill=INK)
        y += 30

    # Hero scene and caption.
    hero_top = 400
    hero_bottom = 530
    draw_hero(draw, MARGIN, hero_top, WIDTH - MARGIN, hero_bottom)
    caption_lines = wrap_text(draw, CAPTION, caption_font, CONTENT_WIDTH)
    cy = hero_bottom + 8
    for line in caption_lines:
        draw_centered(draw, cy, line, caption_font, GREY)
        cy += 19

    # Rule above the story grid.
    draw.line([MARGIN, 572, WIDTH - MARGIN, 572], fill=INK, width=1)

    # Six stories, 2 columns x 3 rows.
    col_width = (CONTENT_WIDTH - 24) // 2  # 460
    col_x = [MARGIN, MARGIN + col_width + 24]
    row_tops = [588, 716, 844]
    row_height = 116
    for index, (kicker, headline, body) in enumerate(STORIES):
        row = index // 2
        col = index % 2
        x = col_x[col]
        top = row_tops[row]

        draw.text((x, top), kicker, font=story_kicker_font, fill=RED)
        head_lines = wrap_text(draw, headline, story_head_font, col_width)
        hy = top + 26
        for line in head_lines:
            draw.text((x, hy), line, font=story_head_font, fill=INK)
            hy += 27
        body_lines = wrap_text(draw, body, story_body_font, col_width)
        by = top + 58
        for line in body_lines:
            draw.text((x, by), line, font=story_body_font, fill=INK)
            by += 21

    # Column divider and row dividers.
    mid_x = MARGIN + col_width + 12
    draw.line(
        [mid_x, row_tops[0], mid_x, row_tops[2] + row_height],
        fill=LIGHT_RULE,
        width=1,
    )
    for divider_y in (710, 838):
        draw.line(
            [MARGIN, divider_y, WIDTH - MARGIN, divider_y],
            fill=LIGHT_RULE,
            width=1,
        )

    # Footer rule and footer line.
    draw.line([MARGIN, 976, WIDTH - MARGIN, 976], fill=INK, width=1)
    draw_centered(draw, 984, FOOTER, footer_font, GREY)

    return img


if __name__ == "__main__":
    page = render()
    here = os.path.dirname(os.path.abspath(__file__))
    page.save(os.path.join(here, "entry.png"))
    print("wrote entry.png", page.size)
