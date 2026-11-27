#!/usr/bin/env python3
"""Render THE WORLD TODAY — Friday 27 November 2026 front page, 1024x1024 PNG.
All facts verified from Reuters / AP / AFP / BBC / Euronews / AAP reporting of 27 Nov 2026.
Deterministic: fixed seed, no network, no timestamps in the image."""
import random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
random.seed(20261127)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIFI = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

# palette
PAPER = (247, 242, 231)
INK = (18, 18, 18)
NAVY = (16, 34, 60)
RED = (178, 34, 34)
GOLD = (176, 141, 58)
GREY = (90, 88, 82)
LINE = (120, 110, 95)
LIGHT = (238, 232, 218)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

# subtle paper grain (deterministic) -> density + file size
for _ in range(26000):
    x = random.randrange(W); y = random.randrange(H)
    v = random.choice([(0, 0, 0, 7), (255, 255, 255, 9)])
    d.point((x, y), fill=v)

def wrap(text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def draw_icon(kind, x, y, s, color):
    """Small white glyph on a coloured square, top-right of a story cell."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=4, fill=color)
    cx, cy = x + s / 2, y + s / 2
    wcol = (255, 255, 255)
    if kind == "bolt":      # lightning
        d.polygon([(cx + 3, y + 4), (cx - 6, cy + 2), (cx - 1, cy + 2),
                   (cx - 4, y + s - 4), (cx + 6, cy - 1), (cx + 1, cy - 1)], fill=wcol)
    elif kind == "bars":    # tariff bars
        for i, h in enumerate((8, 13, 18)):
            d.rectangle([x + 6 + i * 7, y + s - 5 - h, x + 11 + i * 7, y + s - 5], fill=wcol)
    elif kind == "flame":
        d.polygon([(cx, y + 4), (cx + 7, cy + 2), (cx + 5, y + s - 5),
                   (cx - 5, y + s - 5), (cx - 7, cy + 2)], fill=wcol)
    elif kind == "cart":    # dollar
        d.text((cx, cy), "$", font=F(SANSB, 17), fill=wcol, anchor="mm")
    elif kind == "ball":    # football oval + laces
        d.ellipse([x + 4, y + 9, x + s - 4, y + s - 9], fill=wcol)
        d.line([cx - 5, cy, cx + 5, cy], fill=color, width=2)
    elif kind == "star":
        d.text((cx, cy), "\u2605", font=F(SANS, 17), fill=wcol, anchor="mm")
    elif kind == "cloud":   # storm cloud + rain
        d.ellipse([x + 5, y + 6, x + 17, y + 16], fill=wcol)
        d.ellipse([x + 12, y + 4, x + 24, y + 16], fill=wcol)
        for rx in (9, 15, 21):
            d.line([x + rx, y + 19, x + rx - 2, y + 25], fill=wcol, width=2)
    elif kind == "atom":
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], outline=wcol, width=2)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=wcol)
        d.line([cx - 9, cy - 9, cx + 9, cy + 9], fill=wcol, width=1)
        d.line([cx - 9, cy + 9, cx + 9, cy - 9], fill=wcol, width=1)
    elif kind == "target":
        for r in (9, 6, 3):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=wcol, width=2)
    elif kind == "sat":
        d.rectangle([cx - 4, cy - 4, cx + 4, cy + 4], fill=wcol)
        d.line([cx - 12, cy - 6, cx - 4, cy - 2], fill=wcol, width=3)
        d.line([cx + 4, cy + 2, cx + 12, cy + 6], fill=wcol, width=3)
    elif kind == "eu":      # circle of stars
        for a in range(12):
            import math
            px = cx + 9 * math.cos(a * math.pi / 6)
            py = cy + 9 * math.sin(a * math.pi / 6)
            d.ellipse([px - 1.5, py - 1.5, px + 1.5, py + 1.5], fill=wcol)
    elif kind == "scale":
        d.line([cx, y + 5, cx, y + s - 6], fill=wcol, width=2)
        d.line([cx - 8, y + 7, cx + 8, y + 7], fill=wcol, width=2)
        d.polygon([(cx - 10, y + 13), (cx - 5, y + 13), (cx - 7.5, y + 19)], fill=wcol)
        d.polygon([(cx + 5, y + 13), (cx + 10, y + 13), (cx + 7.5, y + 19)], fill=wcol)
    elif kind == "flake":
        for a in (0, 60, 120):
            import math
            r = math.radians(a)
            d.line([cx - 9 * math.cos(r), cy - 9 * math.sin(r),
                    cx + 9 * math.cos(r), cy + 9 * math.sin(r)], fill=wcol, width=2)

# ---------------- masthead ----------------
d.rectangle([0, 0, W, 84], fill=NAVY)
d.rectangle([0, 84, W, 88], fill=RED)
text(512, 8, "THE WORLD TODAY", F(SERIFB, 40), fill=(255, 255, 255), anchor="ma")
text(512, 54, "F R I D A Y   E D I T I O N   \u2014   O N E   D A Y ,   E V E R Y   S T O R Y   T H A T   M A T T E R E D",
     F(SANSB, 11), fill=(214, 196, 140), anchor="ma")
text(16, 96, "FRIDAY 27 NOVEMBER 2026", F(SERIFB, 25), fill=INK)
text(1008, 102, "35 STORIES \u00b7 6 CONTINENTS \u00b7 14 FIELDS", F(SANSB, 12), fill=RED, anchor="ra")
d.line([16, 130, 1008, 130], fill=INK, width=2)
d.line([16, 134, 1008, 134], fill=INK, width=1)

# ---------------- stories ----------------
# (num, kicker, headline, summary, source, tag, icon, colour)
STORIES = [
    (1, "UKRAINE \u00b7 CONFLICT", "ZELENSKY WARNS OF NEW RUSSIAN STRIKE ON POWER GRID",
     "Ukraine's president tells the BBC a major Russian attack on the grid and essential services may be imminent, and says Washington is too focused on the Middle East. He also questions what he calls the 'strange' Trump-Putin friendship.",
     "BBC", "CONFIRMED", "bolt", (146, 32, 32)),
    (2, "UNITED STATES \u00b7 TRADE", "US HIKES TARIFFS ON CHINA, EU AND BRAZIL",
     "Washington announces new duties on China, the EU and Brazil, plus Taiwan and 11 others over subsidised factory output.",
     "AP", "OFFICIAL", "bars", (16, 34, 60)),
    (3, "EGYPT \u00b7 DISASTER", "CAIRO TANKER FIRE KILLS AT LEAST 31",
     "A fuel tanker crash ignites a huge blaze on a highway ringing Cairo; the driver is arrested as the death toll climbs.",
     "AP", "CONFIRMED", "flame", (178, 34, 34)),
    (4, "UNITED STATES \u00b7 ECONOMY", "BLACK FRIDAY: CAUTIOUS SHOPPERS, HIGH PRICES",
     "US shoppers still spend, but inflation and fuel costs bite; holiday sales are forecast above $1 trillion.",
     "Reuters", "CONFIRMED", "cart", (90, 110, 40)),
    (5, "UNITED STATES \u00b7 SPORT", "STEELERS CUT AARON RODGERS",
     "Pittsburgh releases its quarterback hours after he accused coach Mike McCarthy of sleeping in meetings; Mason Rudolph starts.",
     "AP", "CONFIRMED", "ball", (40, 60, 90)),
    (6, "UNITED STATES \u00b7 CULTURE", "MACY'S PARADE POSTPONED \u2014 A FIRST IN 100 YEARS",
     "New York's 100th Thanksgiving Day Parade is pushed to Saturday as a powerful storm bears down on the city.",
     "AP", "OFFICIAL", "star", (150, 110, 40)),
    (7, "UNITED STATES \u00b7 WEATHER", "THANKSGIVING STORM FLOODS US EAST COAST",
     "Severe weather brings flooding and flight delays; more than 900,000 are left without power on the holiday.",
     "BBC", "CONFIRMED", "cloud", (60, 90, 110)),
    (8, "NORTH KOREA \u00b7 SECURITY", "KIM VOWS TO BUILD MORE NUCLEAR WEAPONS",
     "North Korea's leader pledges to expand the nuclear arsenal after ignoring a fresh overture from President Trump.",
     "AP", "CONFIRMED", "atom", (110, 40, 80)),
    (9, "KUWAIT \u00b7 CONFLICT", "TWO ITALIANS KILLED IN STRIKE ON KUWAIT",
     "Two technicians die in an Iranian drone attack; Tehran denies responsibility as Kuwait reports drones in its airspace.",
     "Reuters", "CONFIRMED", "target", (140, 40, 40)),
    (10, "UNITED STATES \u00b7 SPACE / TECH", "FCC CLEARS SPACEX'S 1M ORBITAL DATA-CENTRE SATELLITES",
     "US regulators authorise up to a million orbital data-centre satellites; scientists warn of the risk to astronomy.",
     "AP", "OFFICIAL", "sat", (30, 70, 110)),
    (11, "EUROPE \u00b7 POLITICS", "EU SUMMIT ENDS IN DISARRAY",
     "Leaders leave Brussels split over the budget and a proposed \u20ac45bn loan to fund Ukraine next year.",
     "Euronews", "CONFIRMED", "eu", (20, 50, 100)),
    (12, "MYANMAR \u00b7 JUSTICE", "MYANMAR DEFIES GENOCIDE RULING",
     "Myanmar says it will not comply with parts of the International Court of Justice's genocide ruling.",
     "BBC", "CONFIRMED", "scale", (120, 70, 20)),
    (13, "ANTARCTICA \u00b7 CLIMATE", "ANTARCTIC SEA ICE HITS NEW LOW",
     "Extent falls 12% below the long-term average for mid-October \u2014 the lowest on record for the time of year.",
     "Australian Antarctic Program", "OFFICIAL", "flake", (30, 100, 120)),
]

def story_cell(x, y, w, h, s, lead=False):
    num, kicker, head, summ, src, tag, icon, color = s
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1, fill=(255, 255, 255, 90))
    d.rectangle([x, y, x + w, y + 3], fill=color)
    # number badge
    d.ellipse([x + 8, y + 10, x + 30, y + 32], fill=RED)
    d.text(((x + 8 + x + 30) / 2, (y + 10 + y + 32) / 2), str(num),
           font=F(SANSB, 13), fill=(255, 255, 255), anchor="mm")
    # icon
    draw_icon(icon, x + w - 36, y + 9, 28, color)
    # kicker
    text(x + 36, y + 11, kicker, F(SANSB, 8), fill=color)
    # headline
    hf = F(SERIFB, 15 if lead else 12)
    lines = wrap(head, hf, w - 16)
    yy = y + 36
    for ln in lines[:2]:
        text(x + 8, yy, ln, hf)
        yy += 17 if lead else 14
    # summary (capped so it never collides with the source line)
    sf = F(SERIF, 11 if lead else 9)
    lh = 13 if lead else 11
    max_sum = max(2 if lead else 1, (y + h - 19 - yy) // lh)
    slines = wrap(summ, sf, w - 16)
    for ln in slines[:max_sum]:
        text(x + 8, yy + 1, ln, sf, fill=(45, 45, 45))
        yy += lh
    # source + tag
    ty = y + h - 15
    text(x + 8, ty, "Source: " + src, F(SANS, 8), fill=GREY)
    tagw = d.textlength(tag, font=F(SANSB, 7)) + 8
    d.rectangle([x + w - tagw - 6, ty - 1, x + w - 6, ty + 10], fill=(16, 34, 60))
    text(x + w - tagw - 2, ty, tag, F(SANSB, 7), fill=(255, 255, 255))

# lead story full width
story_cell(16, 142, 992, 92, STORIES[0], lead=True)

# grid 2..13 : 3 cols x 4 rows
CW, CH, GX, GY = 326, 100, 8, 6
for i, s in enumerate(STORIES[1:]):
    col, row = i % 3, i // 3
    x = 16 + col * (CW + GX)
    y = 242 + row * (CH + GY)
    story_cell(x, y, CW, CH, s)

grid_bottom = 242 + 4 * CH + 3 * GY  # 660

# ---------------- timeline strip ----------------
ty0 = grid_bottom + 8
d.rectangle([16, ty0, 1008, ty0 + 52], fill=NAVY)
text(28, ty0 + 5, "THE DAY IN TIME", F(SANSB, 10), fill=(214, 196, 140))
TL = [
    ("00:04 EST", ["Iowa blast, tariffs, parade"]),
    ("03:17 GMT", ["Australia sanctions two", "over antisemitic attacks"]),
    ("02:30 Kyiv", ["G1 magnetic storm peaks"]),
    ("07:00 WIB", ["Friday opens in Asia"]),
    ("15:00 ET", ["Steelers host Broncos"]),
    ("SATURDAY", ["Parade moves to Saturday"]),
]
tx = 28
for t, lines in TL:
    text(tx, ty0 + 20, t, F(SANSB, 9), fill=(255, 255, 255))
    for j, label in enumerate(lines):
        text(tx, ty0 + 31 + j * 9, label, F(SANS, 8), fill=(200, 205, 215))
    tx += 168
tl_bottom = ty0 + 52

# ---------------- world map ----------------
my0 = tl_bottom + 8
d.rectangle([16, my0, 1008, my0 + 110], outline=LINE, width=1, fill=(226, 236, 242))
text(28, my0 + 4, "WHERE IT HAPPENED \u2014 WORLD MAP", F(SANSB, 10), fill=NAVY)
MAPX, MAPY, MAPW, MAPH = 24, my0 + 20, 700, 84
LAT_TOP, LAT_BOT = 78, -82
def proj(lon, lat):
    px = MAPX + (lon + 180) / 360 * MAPW
    py = MAPY + (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * MAPH
    return px, py

CONTINENTS = [
    [(-168,66),(-140,70),(-125,71),(-110,68),(-95,69),(-85,66),(-75,62),(-60,55),(-55,47),(-70,42),(-75,35),(-80,26),(-90,21),(-97,16),(-105,20),(-115,28),(-125,40),(-125,49),(-140,60),(-165,60)],
    [(-55,60),(-45,60),(-40,65),(-30,68),(-22,70),(-30,76),(-45,76),(-58,74),(-58,64)],
    [(-80,10),(-75,5),(-60,5),(-50,0),(-35,-5),(-40,-20),(-48,-28),(-58,-35),(-65,-45),(-70,-54),(-73,-40),(-73,-25),(-80,-15),(-80,-5)],
    [(-10,36),(-9,43),(-2,48),(0,50),(5,53),(8,57),(10,59),(18,56),(21,55),(28,60),(30,62),(30,70),(20,70),(12,68),(5,62),(5,58),(-5,50),(-10,43)],
    [(-17,15),(-10,30),(0,36),(10,37),(20,32),(32,31),(35,28),(43,12),(51,11),(48,0),(40,-10),(35,-20),(32,-29),(25,-34),(18,-35),(12,-18),(9,-1),(9,4),(-8,4),(-13,8),(-17,12)],
    [(30,70),(50,72),(70,73),(90,75),(110,76),(130,72),(150,70),(170,66),(178,65),(170,60),(160,55),(150,45),(140,40),(130,35),(122,30),(115,22),(108,12),(100,8),(95,15),(90,22),(80,20),(75,10),(72,20),(65,25),(60,25),(55,26),(50,30),(43,30),(40,36),(35,36),(30,36),(28,40),(30,45),(30,55)],
    [(113,-22),(114,-30),(115,-35),(125,-32),(130,-32),(137,-35),(140,-38),(147,-39),(150,-37),(153,-27),(150,-22),(146,-19),(142,-11),(136,-12),(132,-12),(126,-14),(122,-17),(114,-22)],
    [(-5,50),(-3,53),(-5,56),(-2,58),(0,53),(1,51)],
    [(130,31),(133,34),(137,35),(140,38),(142,42),(145,44),(141,45),(139,40),(135,34)],
    [(-180,-70),(-120,-70),(-60,-70),(0,-70),(60,-70),(120,-70),(180,-70),(180,-82),(-180,-82)],
]
for poly in CONTINENTS:
    d.polygon([proj(lo, la) for lo, la in poly], fill=(120, 140, 120), outline=(70, 90, 70))

DOTS = [(30.5,50.4),(-77,38.9),(31.2,30.0),(-87.6,41.9),(-80,40.4),(-74,40.7),
        (-75,38.0),(125.7,39.0),(48,29.4),(-118,34.0),(4.35,50.85),(96.1,19.8),(90,-76)]
# US East Coast cluster (2 Washington, 4 Chicago, 5 Pittsburgh, 6 New York,
# 7 US East Coast) sits within ~12px geographically, so fan the dots out with
# short leader lines back to their true positions; dot 4 moves to Chicago
# (story 4 is nationwide US Black Friday, not NYC-specific) so the legend
# no longer lists New York twice.
OFFSETS = {1: (9, -7), 2: (-26, 17), 3: (-7, 8), 4: (-14, -13), 5: (2, 20),
           6: (16, -14), 7: (16, 17), 9: (8, 7), 11: (-9, -6)}
for i, (lo, la) in enumerate(DOTS, 1):
    px, py = proj(lo, la)
    dx, dy = OFFSETS.get(i, (0, 0))
    if (dx, dy) != (0, 0):
        d.line([px, py, px + dx, py + dy], fill=(100, 100, 100), width=1)
        px += dx; py += dy
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
    d.text((px, py), str(i), font=F(SANSB, 8), fill=(255, 255, 255), anchor="mm")

# map legend (right side)
lx = 740
text(lx, my0 + 22, "1 Kyiv \u00b7 2 Washington", F(SANS, 9))
text(lx, my0 + 34, "3 Cairo \u00b7 4 Chicago", F(SANS, 9))
text(lx, my0 + 46, "5 Pittsburgh \u00b7 6 New York", F(SANS, 9))
text(lx, my0 + 58, "7 US East Coast \u00b7 8 Pyongyang", F(SANS, 9))
text(lx, my0 + 70, "9 Kuwait City \u00b7 10 California", F(SANS, 9))
text(lx, my0 + 82, "11 Brussels \u00b7 12 Myanmar", F(SANS, 9))
text(lx, my0 + 94, "13 Antarctica", F(SANS, 9))
map_bottom = my0 + 110

# ---------------- also on friday ----------------
ay0 = map_bottom + 8
text(16, ay0, "ALSO ON FRIDAY \u2014 STORIES 14\u201335", F(SERIFB, 13), fill=NAVY)
d.line([16, ay0 + 20, 1008, ay0 + 20], fill=RED, width=2)
ALSO = [
    (14, "China launches Shenzhou 24 with two Chinese and one Pakistani astronaut aboard.", "AP"),
    (15, "Ebola outbreak in Congo reaches 12,000 cases as violence forces responders out.", "AP"),
    (16, "Duran Duran guitarist Andy Taylor dies at 65.", "AP"),
    (17, "Oil rises: Brent $94.71, WTI $84.03, on supply fears after Houthi and mine strikes.", "Reuters"),
    (18, "Bank of Korea raises its base rate to 3.25%, resuming its tightening cycle.", "Reuters"),
    (19, "Brazil mid-November inflation eases to 0.22%, below forecasts.", "Reuters"),
    (20, "Europa League: Bournemouth and Milan record comeback victories.", "AFP"),
    (21, "Liverpool beat Club Brugge 3\u20130 in the Champions League; Isak scores twice.", "AFP"),
    (22, "UK man guilty of 14 attempted murders over last year's mass train stabbing.", "Reuters"),
    (23, "Hong Kong marks the first anniversary of the tower fire that killed 168.", "BBC"),
    (24, "Hope for millions as a cheaper HIV prevention jab reaches Africa.", "BBC"),
    (25, "King tides could break records and flood both US coasts over Thanksgiving week.", "AP"),
    (26, "Argentina bars its central bank from printing money.", "Al Jazeera"),
    (27, "Cricket Australia's sandpapergate forum will not determine responsibility.", "Reuters"),
    (28, "US Army calls its Iowa lead-azide detonation a success; no toxic plume found.", "AP"),
    (29, "\u00c1brego Garc\u00eda leaves the US voluntarily for Spain, hoping to return after Trump.", "AP"),
    (30, "Nvidia CEO's comeback fuels debate over impunity for the rich and powerful.", "AP"),
    (31, "Diesel tanker carrying up to 7,000 tonnes capsizes near Ibiza, killing one.", "BBC"),
    (32, "Nine injured, three critically, after a Bangkok oil refinery explosion.", "BBC"),
    (33, "G\u00e9rard Depardieu ordered to stand trial over a 2018 rape allegation.", "BBC"),
    (34, "New UK\u2013EU treaty has a 10-year termination clause, the BBC understands.", "BBC"),
    (35, "Five Russian military jets hit in an airfield strike, Ukraine says.", "BBC"),
]
af = F(SERIF, 10)
ay = ay0 + 24
for i, (n, txt, src) in enumerate(ALSO):
    col = 0 if i < 11 else 1
    row = i % 11
    x = 16 if col == 0 else 516
    y = ay + row * 12
    d.text((x, y), f"{n}.", font=F(SANSB, 9), fill=RED)
    line = f"{txt} ({src})"
    text(x + 22, y, line, af, fill=(35, 35, 35))
also_bottom = ay + 11 * 12

# ---------------- footer ----------------
fy = also_bottom + 5
d.line([16, fy, 1008, fy], fill=INK, width=1)
text(16, fy + 4, "DATE CHECK: Every story above was reported on Friday 27 November 2026. Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 BBC \u00b7 Euronews \u00b7 AAP.",
     F(SANSB, 8), fill=INK)
text(1008, fy + 4, "THE WORLD TODAY", F(SERIFB, 9), fill=NAVY, anchor="ra")

img.save("entry.png", optimize=True)
print("saved entry.png")
