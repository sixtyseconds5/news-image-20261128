"""Draw the front page for Saturday 28 November 2026.

A deterministic newspaper-style poster built entirely from Pillow shapes:
no network, no downloaded images, no randomness. Running main.py writes
entry.png (1024x1024). Two runs produce identical bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (164, 30, 34)
BLUE = (31, 78, 121)
GREY = (96, 90, 80)
RULE = (26, 26, 26)
LIGHT = (233, 226, 212)
ORANGE = (214, 110, 30)
GOLD = (176, 141, 45)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured with the real font."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped paragraph, return y after the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- illustrations
def draw_school_burst(d, x, y, w, h):
    """Schoolhouse with a blast starburst behind it (lead illustration)."""
    d.rectangle([x, y, x + w, y + h], fill=(223, 232, 238), outline=INK, width=2)
    # sky band + sun
    d.rectangle([x, y, x + w, y + 52], fill=(183, 205, 219))
    d.ellipse([x + w - 52, y + 10, x + w - 22, y + 40], fill=(240, 200, 90))
    # hills
    d.polygon([(x, y + h), (x, y + h - 46), (x + 90, y + h - 20), (x + 150, y + h)],
              fill=(150, 178, 140))
    d.polygon([(x + w, y + h), (x + w, y + h - 40), (x + w - 110, y + h - 18), (x + w - 190, y + h)],
              fill=(134, 164, 126))
    # blast starburst above the roof, right side
    cx, cy = x + w - 84, y + 96
    pts = []
    import math
    for i in range(16):
        ang = math.pi * i / 8
        r = 52 if i % 2 == 0 else 24
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=(232, 120, 40), outline=(150, 40, 20), width=2)
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(245, 190, 60))
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(164, 30, 34))
    # smoke puffs
    for sx, sy, sr in [(cx - 58, cy - 34, 14), (cx - 38, cy - 52, 17),
                       (cx + 44, cy - 40, 13), (cx + 62, cy - 18, 11)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 118, 112))
    # schoolhouse
    bx0, by0, bw, bh = x + 34, y + h - 128, 190, 128
    d.rectangle([bx0, by0, bx0 + bw, by0 + bh], fill=(196, 164, 128), outline=INK, width=2)
    d.polygon([(bx0 - 14, by0), (bx0 + bw // 2, by0 - 52), (bx0 + bw + 14, by0)],
              fill=(150, 50, 44), outline=INK, width=2)
    # door + windows
    d.rectangle([bx0 + 82, by0 + 78, bx0 + 108, by0 + bh], fill=(84, 58, 40), outline=INK, width=2)
    for wx in (bx0 + 18, bx0 + 132):
        d.rectangle([wx, by0 + 30, wx + 34, by0 + 62], fill=(220, 232, 238), outline=INK, width=2)
        d.line([(wx + 17, by0 + 30), (wx + 17, by0 + 62)], fill=INK, width=1)
    # flag pole + flag
    d.line([(bx0 + bw // 2, by0 - 52), (bx0 + bw // 2, by0 - 84)], fill=INK, width=3)
    d.polygon([(bx0 + bw // 2, by0 - 84), (bx0 + bw // 2 + 34, by0 - 76),
               (bx0 + bw // 2, by0 - 68)], fill=RED)


def draw_drone(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    cx, cy = x + w // 2, y + h // 2 + 4
    d.ellipse([cx - 20, cy - 11, cx + 20, cy + 11], fill=(70, 90, 110), outline=INK, width=2)
    d.ellipse([cx - 7, cy - 5, cx + 7, cy + 5], fill=(220, 60, 50))
    for ax, ay in [(cx - 32, cy - 24), (cx + 32, cy - 24), (cx - 32, cy + 24), (cx + 32, cy + 24)]:
        d.line([(cx, cy), (ax, ay)], fill=INK, width=3)
        d.ellipse([ax - 7, ay - 7, ax + 7, ay + 7], fill=(90, 90, 90), outline=INK, width=2)
        d.line([(ax - 13, ay), (ax + 13, ay)], fill=INK, width=3)
    d.line([(cx, cy + 11), (cx, cy + 20)], fill=INK, width=3)
    d.ellipse([cx - 6, cy + 18, cx + 6, cy + 28], fill=RED)


def draw_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    cx = x + w // 2
    d.polygon([(cx - 26, y + 28), (cx - 14, y + 12), (cx + 18, y + 12), (cx + 6, y + 28)],
              fill=(250, 250, 250), outline=INK, width=2)
    d.line([(cx - 4, y + 18), (cx + 2, y + 24), (cx + 12, y + 14)], fill=(30, 130, 60), width=3)
    d.rectangle([cx - 34, y + 44, cx + 34, y + h - 14], fill=(70, 90, 130), outline=INK, width=2)
    d.rectangle([cx - 18, y + 44, cx + 18, y + 52], fill=(20, 20, 20))
    d.rectangle([cx - 22, y + 64, cx + 22, y + 70], fill=(255, 255, 255))
    d.rectangle([cx - 22, y + 76, cx + 22, y + 82], fill=(255, 255, 255))


def draw_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    cx = x + w // 2
    d.polygon([(cx - 40, y + 26), (cx, y + 8), (cx + 40, y + 26)], fill=(176, 141, 45),
              outline=INK, width=2)
    d.ellipse([cx - 7, y + 16, cx + 7, y + 28], fill=RED)
    for i, colx in enumerate((cx - 32, cx - 11, cx + 11, cx + 32)):
        d.rectangle([colx - 5, y + 28, colx + 5, y + h - 24], fill=(250, 248, 240),
                    outline=INK, width=2)
    d.rectangle([cx - 44, y + h - 24, cx + 44, y + h - 14], fill=(120, 110, 96), outline=INK, width=2)
    d.line([(cx, y + 8), (cx, y - 2)], fill=INK, width=2)


def draw_shield_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    cx, cy = x + w // 2 - 6, y + h // 2 + 4
    d.polygon([(cx - 26, cy - 26), (cx + 26, cy - 26), (cx + 26, cy + 2),
               (cx, cy + 32), (cx - 26, cy + 2)], fill=(31, 78, 121), outline=INK, width=2)
    d.polygon([(cx - 14, cy - 14), (cx + 14, cy - 14), (cx + 14, cy - 2),
               (cx, cy + 16), (cx - 14, cy - 2)], fill=(220, 225, 232))
    # missile crossing top-right, broken by the shield
    d.line([(x + w - 8, y + 8), (x + w - 34, y + 34)], fill=RED, width=5)
    d.ellipse([x + w - 44, y + 24, x + w - 24, y + 44], fill=(232, 120, 40), outline=RED, width=2)
    d.line([(x + w - 52, y + 52), (x + w - 62, y + 62)], fill=(232, 120, 40), width=3)


def draw_aid_cross(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 32, cy - 32, cx + 32, cy + 32], fill=(255, 255, 255), outline=RED, width=3)
    d.rectangle([cx - 8, cy - 20, cx + 8, cy + 20], fill=RED)
    d.rectangle([cx - 20, cy - 8, cx + 20, cy + 8], fill=RED)


def draw_gavel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    d.line([(x + 18, y + h - 26), (x + w - 18, y + 22)], fill=(120, 84, 50), width=7)
    d.rectangle([x + w - 46, y + 12, x + w - 14, y + 34], fill=(90, 60, 36), outline=INK, width=2)
    d.ellipse([x + 16, y + h - 38, x + 52, y + h - 16], fill=(90, 60, 36), outline=INK, width=2)
    d.line([(x + 16, y + h - 27), (x + 52, y + h - 27)], fill=(220, 220, 220), width=2)


# ---------------------------------------------------------------- front page
STORIES = [
    ("UKRAINE", "Record drone night over Russia as Kyiv offers Black Sea ceasefire",
     "Moscow says it downed 1,246 Ukrainian drones overnight — a record, unverified "
     "claim. Kyiv has proposed a Black Sea ceasefire to let food exports flow.",
     draw_drone),
    ("TAIWAN", "Taiwan votes in local polls as China sends warplanes",
     "Voters chose mayors and councils in 22 cities and counties, and voted on the "
     "nuclear-free energy policy, as China sent 33 warplanes around the island.",
     draw_ballot),
    ("AUSTRALIA", "Labor loses Victoria after 12 years in power",
     "Premier Ben Carroll conceded defeat on Saturday. Liberal leader Jess Wilson will "
     "become the state's first popularly elected female premier.",
     draw_parliament),
    ("RIYADH", "Saudi defences down Houthi missile over the capital",
     "Saudi air defences destroyed a Houthi cruise missile aimed at Riyadh — the "
     "third weapon type fired at the kingdom in 72 hours.",
     draw_shield_missile),
    ("GAZA", "Strike kills two MSF staff outside Gaza City clinic",
     "An Israeli strike killed two guards working for Médecins Sans Frontières late on "
     "Friday, the charity says, bringing its staff killed in Gaza to 17.",
     draw_aid_cross),
    ("KENYA", "Doomsday cult leader guilty over 123 deaths",
     "A court in Mombasa found Paul Mackenzie guilty of the manslaughter of 123 of his "
     "followers, whom he told to fast to death in the Shakahola forest.",
     draw_gavel),
]

ALSO_TODAY = [
    "SPAIN votes Sunday in a snap general election, with final polls putting the "
    "conservative People's Party ahead of the Socialists.",
    "PERU: an air force helicopter crashed in the VRAEM valley during a rescue mission, "
    "killing eight; the pilot was the sole survivor.",
    "UGANDA begins Africa's first trial of an mRNA vaccine against the Bundibugyo "
    "strain of Ebola.",
    "GERMANY's Bundestag passed a record €556bn budget for 2027. MARKETS: S&P 500 "
    "+1.6%, gold $3,668.50, Brent crude $90.84.",
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 32  # margin
    d.rectangle([M - 8, M - 8, W - M + 8, H - M + 8], outline=INK, width=2)
    d.rectangle([M - 3, M - 3, W - M + 3, H - M + 3], outline=INK, width=1)

    # ---- masthead
    f_mast = font(SERIF_B, 58)
    f_date = font(SANS_B, 17)
    f_tag = font(SANS, 15)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 36), title, font=f_mast, fill=INK)
    rule(d, M + 8, 112, W - M - 8, 3)
    dateline = "SATURDAY 28 NOVEMBER 2026  ·  ONE DAY, ONE PAGE"
    d.text(((W - d.textlength(dateline, font=f_date)) / 2, 122), dateline,
           font=f_date, fill=RED)
    tag = "The day's world news, summed up in a single picture"
    d.text(((W - d.textlength(tag, font=f_tag)) / 2, 146), tag, font=f_tag, fill=GREY)
    rule(d, M + 8, 172, W - M - 8, 2)

    # ---- lead story
    f_kick = font(SANS_B, 15)
    f_head = font(SERIF_B, 38)
    f_deck = font(SANS, 17)
    lx, ly = M + 8, 184
    d.text((lx, ly), "LEAD  ·  KUNAR, AFGHANISTAN", font=f_kick, fill=RED)
    head = "Blast beside Afghan school kills seven pupils"
    y = ly + 26
    for line in wrap(d, head, f_head, 560):
        d.text((lx, y), line, font=f_head, fill=INK)
        y += 46
    deck = ("An explosion at a depot storing mining explosives beside a middle school "
            "in Asadabad killed seven students and injured about 97 people. Officials "
            "say the blast appears to have been caused by negligence; the toll may "
            "still rise.")
    y = para(d, lx, y + 8, deck, f_deck, 560, 23)
    d.text((lx, y + 6), "— AP / Reuters, 28 November 2026", font=font(SANS, 13), fill=GREY)

    # lead illustration, right of the text
    ix, iy, iw, ih = 632, 184, 352, 232
    draw_school_burst(d, ix, iy, iw, ih)
    d.text((ix, iy + ih + 8), "A school day shattered in Kunar province.",
           font=font(SANS, 13), fill=GREY)

    rule(d, M + 8, 442, W - M - 8, 2)

    # ---- supporting grid: 2 columns x 3 rows
    f_sec = font(SANS_B, 15)
    d.text((M + 8, 452), "THE DAY IN BRIEF", font=f_sec, fill=INK)
    rule(d, M + 8, 476, W - M - 8, 1)
    f_ck = font(SANS_B, 12)
    f_ch = font(SERIF_B, 19)
    f_cb = font(SANS, 12)
    cell_w, cell_h = 464, 124
    gx0, gy0 = M + 8, 484
    for i, (kicker, headline, body, art) in enumerate(STORIES):
        cx = gx0 + (i % 2) * (cell_w + 16)
        cy = gy0 + (i // 2) * (cell_h + 6)
        art(d, cx, cy + 4, 96, 96)
        tx = cx + 108
        d.text((tx, cy + 2), kicker, font=f_ck, fill=RED)
        hy = cy + 20
        for line in wrap(d, headline, f_ch, cell_w - 108):
            d.text((tx, hy), line, font=f_ch, fill=INK)
            hy += 23
        para(d, tx, hy + 2, body, f_cb, cell_w - 108, 16)
        if i % 2 == 0:
            d.line([(cx + cell_w + 8, cy), (cx + cell_w + 8, cy + cell_h - 8)],
                   fill=(200, 192, 176), width=1)
        if i < 4:
            rule(d, cx, cy + cell_h - 2, cx + cell_w, 1, fill=(200, 192, 176))

    # ---- also today strip
    ay = gy0 + 3 * cell_h + 2 * 6 + 8
    rule(d, M + 8, ay, W - M - 8, 2)
    d.text((M + 8, ay + 10), "ALSO TODAY", font=f_sec, fill=RED)
    f_at = font(SANS, 12)
    y = ay + 34
    for item in ALSO_TODAY:
        y = para(d, M + 8, y, "•  " + item, f_at, W - 2 * M - 16, 16)
        y += 2

    # ---- footer
    fy = H - M - 12
    foot = "Sources: AP, Reuters, AFP and wire reports of 28 November 2026  ·  Drawn entirely with code — no photographs"
    d.text(((W - d.textlength(foot, font=font(SANS, 10))) / 2, fy), foot,
           font=font(SANS, 10), fill=GREY)
    return img
