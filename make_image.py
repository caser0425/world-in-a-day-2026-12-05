# Builds entry.png: one image summing up the world news of Saturday
# 5 December 2026, drawn as a quiet newspaper front page.
#
# Layout, top to bottom: a red rule, the masthead, the date line, one
# dominant lead story (Ukraine: the Abu Dhabi talks), four secondary
# stories in a two-by-two grid (Hormuz, Papua, Sarov, Lagarde), an
# "also today" band, and a sources footer. Every headline below was
# reported on 5 December 2026 by the outlets named in NEWS_SOURCES.md;
# figures are as reported, with no invented detail.
#
# Run: python3 make_image.py   (writes entry.png beside this file)

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 56
CONTENT_W = W - 2 * MARGIN  # 912

PAPER = (247, 244, 238)
INK = (26, 26, 28)
GREY = (110, 106, 98)
FAINT = (201, 194, 178)
ACCENT = (184, 57, 42)
BAND = (26, 26, 28)

SERIF_BOLD = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SANS_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap by measured pixel width; returns a list of lines."""
    lines = []
    line = ""
    for word in text.split(" "):
        trial = word if not line else line + " " + word
        if d.textlength(trial, font=fnt) <= max_w:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def text_block(d, x, y, text, fnt, fill, max_w, leading=1.3):
    """Draw wrapped text starting at (x, y); return the y below the block."""
    for line in wrap(d, text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def spaced_text(d, cx, y, text, fnt, fill, tracking=5):
    """Draw one line centred on cx, with extra tracking between letters."""
    widths = [d.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking
    return total


def kicker(d, x, y, text, size=21):
    """Small red uppercase tag; returns the y below it."""
    f = font(SANS_BOLD, size)
    d.text((x, y), text, font=f, fill=ACCENT)
    return y + size + 10


def globe(d, cx, cy, r, color):
    """A small line-drawn globe: circle, meridian ellipse, equator."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=4)
    d.ellipse([cx - int(r * 0.45), cy - r, cx + int(r * 0.45), cy + r],
              outline=color, width=3)
    d.line([cx - r, cy, cx + r, cy], fill=color, width=3)


def rule(d, x0, x1, y, color=INK, width=2):
    d.line([x0, y, x1, y], fill=color, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead -------------------------------------------------------------
rule(d, MARGIN, W - MARGIN, 42, color=ACCENT, width=6)
d.text((MARGIN, 62), "THE WORLD IN A DAY",
       font=font(SERIF_BOLD, 80), fill=INK)

# ---- Date line ------------------------------------------------------------
date_y = 168
rule(d, MARGIN, 210, date_y + 14, color=FAINT, width=2)
rule(d, W - 210, W - MARGIN, date_y + 14, color=FAINT, width=2)
spaced_text(d, W // 2, date_y, "SATURDAY, 5 DECEMBER 2026",
            font(SANS_BOLD, 25), INK, tracking=6)

# ---- Lead story: Ukraine talks --------------------------------------------
y = 224
y = kicker(d, MARGIN, y, "UKRAINE  ·  DIPLOMACY", size=23)
lead_head = "UKRAINE TALKS END\nWITHOUT A DEAL"
hy = y
for line in lead_head.split("\n"):
    d.text((MARGIN, hy), line, font=font(SERIF_BOLD, 54), fill=INK)
    hy += 68
globe(d, 898, 318, 62, INK)
deck = ("U.S. envoys head to Moscow and Dublin to meet Putin and Zelenskyy "
        "after three-way talks in Abu Dhabi close with no breakthrough.")
y = text_block(d, MARGIN, 396, deck, font(SANS, 25), INK, CONTENT_W, leading=1.35)

rule(d, MARGIN, W - MARGIN, 484, color=INK, width=2)

# ---- Secondary stories, two by two ----------------------------------------
stories = [
    ("MIDDLE EAST",
     "SECOND IRANIAN DRONE\nDESTROYED IN HORMUZ",
     "CENTCOM says the drone was laying mines — the second such "
     "strike in a week."),
    ("INDONESIA",
     "62 KILLED IN\nPAPUA UNREST",
     "Police count the dead after a week of violence in Indonesia's "
     "Papua region."),
    ("RUSSIA",
     "FIVE DIE IN BLAST AT\nNUCLEAR CENTRE",
     "Fire at the Sarov facility; officials say there is no "
     "radiation risk."),
    ("ECONOMY",
     "LAGARDE TO CHAIR\nWORLD ECONOMIC FORUM",
     "The ECB president is offered the chair after a unanimous "
     "board vote."),
]

COL_W = (CONTENT_W - 48) // 2  # 432
ROW_Y = [500, 698]
COL_X = [MARGIN, MARGIN + COL_W + 48]

for i, (tag, head, body) in enumerate(stories):
    x = COL_X[i % 2]
    y = ROW_Y[i // 2]
    y = kicker(d, x, y, tag, size=20)
    for line in head.split("\n"):
        d.text((x, y), line, font=font(SERIF_BOLD, 33), fill=INK)
        y += 42
    text_block(d, x, y + 6, body, font(SANS, 21), GREY, COL_W, leading=1.3)

# dividers inside the grid
d.line([W // 2, 500, W // 2, 872], fill=FAINT, width=2)
rule(d, MARGIN, W - MARGIN, 686, color=FAINT, width=2)

# ---- Also today band -------------------------------------------------------
rule(d, MARGIN, W - MARGIN, 884, color=INK, width=2)
d.rectangle([MARGIN, 892, W - MARGIN, 974], fill=BAND)
d.text((MARGIN + 20, 900), "ALSO TODAY", font=font(SANS_BOLD, 19), fill=ACCENT)
also = ("Bolton jailed for six months over classified notes  ·  "
        "India lifts its key rate to 6%  ·  "
        "OECD sees world growth at 3.2%")
text_block(d, MARGIN + 20, 924, also, font(SANS, 19),
           (247, 244, 238), CONTENT_W - 40, leading=1.25)

# ---- Footer ----------------------------------------------------------------
spaced_text(d, W // 2, 988, "REPORTED ON 5 DECEMBER 2026  ·  SOURCES: XINHUA, AFP, AP, WSJ",
            font(SANS, 15), GREY, tracking=2)

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
