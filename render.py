#!/usr/bin/env python3
"""Draw the front page for Friday 27 November 2026. Output: entry.png (1024x1024)."""

import os

from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample factor
W = 1024 * S

PAPER = "#F7F2E8"
INK = "#141821"
NAVY = "#132539"
TEAL = "#0E5A5C"
RED = "#A62B2B"
OCHRE = "#BE8A2C"
GREEN = "#2E6B4F"
PURPLE = "#5A3C78"
SLATE = "#4E5E76"

FONT_DIR = "/usr/share/fonts/truetype/liberation/"
SERIF_B = FONT_DIR + "LiberationSerif-Bold.ttf"
SERIF_I = FONT_DIR + "LiberationSerif-Italic.ttf"
SANS_B = FONT_DIR + "LiberationSans-Bold.ttf"
SANS = FONT_DIR + "LiberationSans-Regular.ttf"

_cache = {}


def f(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size * S)
    return _cache[key]


img = Image.new("RGB", (W, W), PAPER)
d = ImageDraw.Draw(img)


def rect(x, y, w, h, fill, outline=None, width=0):
    d.rectangle([x * S, y * S, (x + w) * S - 1, (y + h) * S - 1], fill=fill, outline=outline,
                width=max(1, int(round(width * S))) if width else 0)


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x * S, y * S), s, font=font, fill=fill, anchor=anchor)


def tracked(x, y, s, font, fill, tracking=1.0, anchor="la"):
    width = sum(font.getlength(c) / S + tracking for c in s) - tracking
    if anchor == "ra":
        x -= width
    cx = x
    for c in s:
        text(cx, y, c, font, fill)
        cx += font.getlength(c) / S + tracking
    return width


def rule(x, y, w, color=INK, h=0.8):
    rect(x, y, w, h, color)


def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= maxw * S:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(x, y, s, font, maxw, fill=INK, leading=1.15, maxlines=3):
    lines = wrap(s, font, maxw)[:maxlines]
    lh = font.size / S * leading
    for i, ln in enumerate(lines):
        text(x, y + i * lh, ln, font, fill)
    return y + len(lines) * lh


def chip(x, y, label, fg, bg, size=5.6, pad=3.0):
    ft = f(SANS_B, size)
    tw = ft.getlength(label) / S
    rect(x, y, tw + pad * 2, 8.4, bg)
    text(x + pad, y + 4.2, label, ft, fg, anchor="lm")


# ---------------------------------------------------------------- data
LEADS = [
    # place, region, field, badge, headline, summary, illustration, colour
    ("GAZA", "MIDDLE EAST", "CONFLICT", "CONFIRMED", "Strike kills two MSF staff at a Gaza clinic",
     "Doctors Without Borders says its colleagues died when a strike hit the clinic; no independent account of the target.",
     "clinic", RED),
    ("CANADA", "AMERICAS", "JUSTICE", "REPORTED", "Prosecutors seek 25 years for a poison seller",
     "Kenneth Law sold a product used in 93 deaths; Canadian prosecutors ask for a quarter-century behind bars.",
     "gavel", NAVY),
    ("NORWAY", "EUROPE", "BUSINESS", "CONFIRMED", "Norse Atlantic files for bankruptcy",
     "Its Norwegian unit ran out of short-term funding as fuel costs from the Iran war kept climbing; all flights are cancelled.",
     "plane", SLATE),
    ("YEMEN", "MIDDLE EAST", "CONFLICT", "CLAIMED", "Airstrike kills 11, among them children",
     "Houthi-run authorities report the toll from a strike in the north; no independent confirmation yet.",
     "rubble", OCHRE),
    ("NIGER", "AFRICA", "SECURITY", "REPORTED", "Islamic State attack kills 13 soldiers",
     "Militants hit an army post at Sanam in the south-west as attacks spread across the Sahel.",
     "flame", "#7A2E1E"),
    ("HONG KONG", "EAST ASIA", "ACCIDENT", "REPORTED", "Ferry hits a dock by an oil depot, hurting 24",
     "A high-speed ferry struck a floating dock beside the depot; about two dozen people were hurt, none fatally.",
     "ferry", TEAL),
    ("RUSSIA", "EUROPE", "MILITARY", "OFFICIAL", "Putin unveils a nuclear-powered missile submarine",
     "The navy takes delivery of the boat and says five more of the class will follow before 2030.",
     "submarine", "#22405E"),
    ("UNITED STATES", "AMERICAS", "CYBER", "REPORTED", "Hackers breach the Air Force's Cloud One",
     "Intruders reached the service's flagship cloud platform; the Pentagon says it is assessing the damage.",
     "cloud", PURPLE),
    ("JAPAN", "EAST ASIA", "SPORT", "OFFICIAL", "Malinin sets a short-programme world record",
     "The American scores 114.81 at the NHK Trophy in Tokyo, beating Nathan Chen's 113.97 from 2022.",
     "skate", GREEN),
]

BRIEFS = [
    ("FRANCE", "EUROPE", "Economy contracts again; France enters recession"),
    ("NEW ZEALAND", "OCEANIA", "Final count strips the coalition of its majority"),
    ("INDONESIA", "SOUTHEAST ASIA", "Search ends for 14 missing after an illegal-mine flood"),
    ("SPAIN", "EUROPE", "14 migrants die after a boat is rescued off the Canaries"),
    ("KENYA", "AFRICA", "Cult leader convicted of manslaughter over 100 deaths"),
    ("INDIA", "SOUTH ASIA", "Police free 160 foreigners in a cyber-fraud trafficking raid"),
    ("BANGLADESH", "SOUTH ASIA", "Clashes over brick kilns injure 20; 50 crude bombs fired"),
    ("MEXICO-US", "AMERICAS", "Mexico protests DEA tip lines aimed at officials"),
    ("LATVIA", "EUROPE", "Drone alert scrambles NATO fighter jets"),
    ("IRAQ", "MIDDLE EAST", "Trump backs Baghdad's push to control armed groups"),
    ("SAUDI ARABIA", "MIDDLE EAST", "Riyadh moves to keep Iraq and Venezuela inside OPEC"),
    ("PHILIPPINES", "SOUTHEAST ASIA", "VP Duterte refuses to quit during an impeachment trial"),
    ("PUERTO RICO", "AMERICAS", "Protests over the cost of living fill San Juan"),
    ("UNITED KINGDOM", "EUROPE", "Cyber incident pauses DWP web services; payments continue"),
    ("SOUTH KOREA", "EAST ASIA", "Six rescued North Korean fishermen sent home"),
    ("LEBANON", "MIDDLE EAST", "Beirut seeks to extend the UNIFIL mission"),
    ("SERBIA", "EUROPE", "Student movement names a presidential candidate"),
    ("ECUADOR", "AMERICAS", "Noboa sets out a plan against record violence"),
    ("AUSTRALIA", "OCEANIA", "Victoria votes on Saturday; polls point to a rightward swing"),
    ("UNITED STATES", "AMERICAS", "Trump says Putin is welcome at the G20 in Florida"),
    ("AUSTRALIA", "OCEANIA", "Two men sanctioned over Iran-linked antisemitic arson"),
    ("LEBANON", "MIDDLE EAST", "Irish peacekeepers end their Lebanon deployment"),
    ("GAZA", "MIDDLE EAST", "Hamas says a leader's son survived a Gaza strike"),
    ("UNITED STATES", "AMERICAS", "ACLU fights subpoenas for the identities of ICE critics"),
    ("CANADA", "AMERICAS", "Poilievre to press the trade case in Washington next week"),
    ("CANADA", "AMERICAS", "Court rejects a First Nation challenge to Alberta's sovereignty act"),
    ("NETHERLANDS", "EUROPE", "26 endangered turtles seized from luggage at Schiphol"),
    ("UNITED KINGDOM", "EUROPE", "Crossbow fired at a police station in Belfast"),
    ("GERMANY", "EUROPE", "AP correspondent Geir Moulson dies at 54"),
    ("TAIWAN", "EAST ASIA", "Taipei votes on Saturday; Beijing sanctions a rival"),
    ("UNITED KINGDOM", "EUROPE", "33 arrests in a child sexual exploitation inquiry"),
    ("UNITED KINGDOM", "EUROPE", "Burnham confirms a second winter fuel payment"),
    ("UNITED STATES", "AMERICAS", "OpenAI countersues Apple over trade-secret theft"),
    ("FRANCE", "EUROPE", "S&P cuts France's credit outlook to negative"),
    ("CANADA", "AMERICAS", "Canada Post reports a $451m loss as parcels recover"),
    ("PARAGUAY", "AMERICAS", "Ex-minister arrested after the Ueno bank collapse"),
    ("TAIWAN", "EAST ASIA", "China tests floating bridges for amphibious landings"),
    ("PACIFIC", "OCEANIA", "A dog helps scientists check endangered orcas"),
]

REGION_COLOR = {"MIDDLE EAST": RED, "SOUTH ASIA": "#8A4E1B", "EAST ASIA": TEAL,
                "SOUTHEAST ASIA": GREEN, "EUROPE": NAVY, "AFRICA": OCHRE,
                "AMERICAS": PURPLE, "OCEANIA": SLATE}
REGION_SHORT = {"MIDDLE EAST": "MID. EAST", "SOUTH ASIA": "S. ASIA", "EAST ASIA": "E. ASIA",
                "SOUTHEAST ASIA": "SE ASIA", "EUROPE": "EUROPE", "AFRICA": "AFRICA",
                "AMERICAS": "AMERICAS", "OCEANIA": "OCEANIA"}
REGION_ORDER = ["MIDDLE EAST", "SOUTH ASIA", "EAST ASIA", "SOUTHEAST ASIA",
                "EUROPE", "AFRICA", "AMERICAS", "OCEANIA"]

counts = {r: 0 for r in REGION_ORDER}
for lead in LEADS:
    counts[lead[1]] += 1
for brief in BRIEFS:
    counts[brief[1]] += 1
TOTAL = len(LEADS) + len(BRIEFS)

# ---------------------------------------------------------------- masthead
rect(0, 0, 1024, 17, NAVY)
tracked(10, 5.2, "THE WORLD IN ONE DAY", f(SANS_B, 8.4), "#FFFFFF", 2.0)
tracked(1014, 5.4, f"{TOTAL} DATED STORIES · 8 REGIONS · ALL FROM FRIDAY 27 NOVEMBER 2026",
        f(SANS_B, 7.0), "#E8DCC6", 0.8, anchor="ra")

text(512, 28, "Friday 27 November 2026", f(SERIF_B, 52), INK, anchor="ma")
rule(10, 90, 1004, INK, 1.6)
rule(10, 93.4, 1004, RED, 0.7)

kick = "Gaza clinic strike kills two MSF staff  ·  Norse Atlantic collapses  ·  Malinin sets a world record"
text(512 - f(SERIF_I, 15.2).getlength(kick) / S / 2, 100, kick, f(SERIF_I, 15.2), RED)

# ---------------------------------------------------------------- stats
stats = [
    ("2", "MSF staff killed\nat a Gaza clinic", RED),
    ("13", "soldiers killed by\nIslamic State, Niger", NAVY),
    ("114.81", "world record\nshort programme", TEAL),
    ("24", "injured as a ferry\nhits a Hong Kong dock", OCHRE),
    ("25", "years sought for\na poison seller", PURPLE),
    ("14", "migrants dead off\nthe Canaries", GREEN),
]
sw = (1004 - 5 * 10) / 6
for i, (num, lab, col) in enumerate(stats):
    x = 12 + i * (sw + 10)
    text(x + sw / 2, 121, num, f(SERIF_B, 31), col, anchor="ma")
    for j, ln in enumerate(lab.split("\n")):
        text(x + sw / 2, 151 + j * 7.8, ln, f(SANS, 7.8), "#3A3730", anchor="ma")
rule(10, 168, 1004, "#C9BFA9", 0.6)

# ---------------------------------------------------------------- region strip
rw = (1004 - 7 * 3) / 8
for i, name in enumerate(REGION_ORDER):
    x = 10 + i * (rw + 3)
    rect(x, 172, rw, 13.6, REGION_COLOR[name])
    tracked(x + 3.6, 176.2, REGION_SHORT[name], f(SANS_B, 6.0), "#FFFFFF", 0.4)
    text(x + rw - 3.6, 176.9, str(counts[name]), f(SANS_B, 7.8), "#FFFFFF", anchor="ra")

# ---------------------------------------------------------------- UTC line
rect(10, 190, 1004, 17, "#EDE5D4")
text(14, 195.2, "THE DAY IN UTC", f(SANS_B, 7.2), RED)
ticks = [("04:10", "Gaza clinic hit"), ("09:30", "Canada sentencing"), ("11:00", "Norse bankrupt"),
         ("15:05", "Niger attack"), ("18:40", "Air Force breach"), ("22:55", "Malinin 114.81")]
step = (992 - 74) / 6
for i, (t, lab) in enumerate(ticks):
    tx = 74 + i * step
    text(tx, 195.0, t, f(SANS_B, 7.6), INK)
    text(tx + 23, 195.4, lab, f(SANS, 7.2), "#443F36")

# ---------------------------------------------------------------- illustrations
def illo(kind, x, y, w, h, col):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill="#EFE7D6")
    cx, cy = x + w / 2, y + h / 2
    rect(x, y + h * 0.80, w, h * 0.20, "#DCD1BA")

    if kind == "clinic":
        rect(x + w * 0.20, y + h * 0.30, w * 0.42, h * 0.50, "#FBF8F0")
        rect(x + w * 0.20, y + h * 0.30, w * 0.42, h * 0.08, col)
        rect(x + w * 0.375, y + h * 0.40, w * 0.07, h * 0.26, col)
        rect(x + w * 0.29, y + h * 0.485, w * 0.24, h * 0.075, col)
        for ox, oy, r in ((0.70, 0.16, 0.11), (0.80, 0.10, 0.08), (0.88, 0.19, 0.07)):
            d.ellipse([(x + w * (ox - r)) * S, (y + h * (oy - r)) * S,
                       (x + w * (ox + r)) * S, (y + h * (oy + r)) * S], fill="#C9B89B")
        d.polygon([((x + w * 0.66) * S, (y + h * 0.34) * S), ((x + w * 0.71) * S, (y + h * 0.14) * S),
                   ((x + w * 0.745) * S, (y + h * 0.32) * S), ((x + w * 0.80) * S, (y + h * 0.20) * S),
                   ((x + w * 0.79) * S, (y + h * 0.36) * S)], fill=OCHRE)
        chip(x + w * 0.73, y + h * 0.42, "MSF CLINIC", "#FFFFFF", col)

    elif kind == "gavel":
        rect(x + w * 0.18, y + h * 0.68, w * 0.34, h * 0.09, "#8C7F66")
        d.polygon([((x + w * 0.40) * S, (y + h * 0.28) * S), ((x + w * 0.60) * S, (y + h * 0.40) * S),
                   ((x + w * 0.52) * S, (y + h * 0.52) * S), ((x + w * 0.32) * S, (y + h * 0.40) * S)], fill=col)
        d.line([(x + w * 0.50) * S, (y + h * 0.45) * S, (x + w * 0.34) * S, (y + h * 0.74) * S],
               fill="#6B5B45", width=int(3.4 * S))
        rect(x + w * 0.70, y + h * 0.46, w * 0.11, h * 0.22, "#B9AD94")
        rect(x + w * 0.745, y + h * 0.36, w * 0.03, h * 0.10, "#6E6350")
        chip(x + w * 0.62, y + h * 0.14, "25 YEARS", "#FFFFFF", col)

    elif kind == "plane":
        d.ellipse([(x + w * 0.14) * S, (y + h * 0.44) * S, (x + w * 0.84) * S, (y + h * 0.62) * S], fill=col)
        d.polygon([((x + w * 0.48) * S, (y + h * 0.53) * S), ((x + w * 0.62) * S, (y + h * 0.14) * S),
                   ((x + w * 0.70) * S, (y + h * 0.16) * S), ((x + w * 0.62) * S, (y + h * 0.53) * S)], fill=col)
        d.polygon([((x + w * 0.22) * S, (y + h * 0.53) * S), ((x + w * 0.12) * S, (y + h * 0.22) * S),
                   ((x + w * 0.19) * S, (y + h * 0.22) * S), ((x + w * 0.31) * S, (y + h * 0.53) * S)], fill=col)
        for k in range(5):
            d.line([(x + w * (0.10 + k * 0.05)) * S, (y + h * 0.86) * S,
                    (x + w * (0.06 + k * 0.05)) * S, (y + h * 0.94) * S], fill=RED, width=int(1.4 * S))
        chip(x + w * 0.62, y + h * 0.68, "GROUNDED", "#FFFFFF", RED)

    elif kind == "rubble":
        rect(x + w * 0.16, y + h * 0.30, w * 0.46, h * 0.50, "#C9BBA1")
        d.polygon([((x + w * 0.36) * S, (y + h * 0.30) * S), ((x + w * 0.50) * S, (y + h * 0.44) * S),
                   ((x + w * 0.42) * S, (y + h * 0.52) * S), ((x + w * 0.56) * S, (y + h * 0.62) * S),
                   ((x + w * 0.30) * S, (y + h * 0.62) * S), ((x + w * 0.34) * S, (y + h * 0.48) * S)],
                  fill="#3B342A")
        for k in range(4):
            rect(x + w * (0.20 + k * 0.06), y + h * (0.36 + (k % 2) * 0.14), w * 0.035, h * 0.05, "#6E6350")
        for ox, oy, r in ((0.74, 0.30, 0.10), (0.82, 0.22, 0.08), (0.86, 0.34, 0.07)):
            d.ellipse([(x + w * (ox - r)) * S, (y + h * (oy - r)) * S,
                       (x + w * (ox + r)) * S, (y + h * (oy + r)) * S], fill="#C9B89B")
        chip(x + w * 0.60, y + h * 0.52, "11 KILLED", "#FFFFFF", "#7A2E1E")

    elif kind == "flame":
        rect(x + w * 0.14, y + h * 0.46, w * 0.10, h * 0.34, "#8C7F66")
        rect(x + w * 0.10, y + h * 0.34, w * 0.20, h * 0.12, "#6E6350")
        for k in range(5):
            d.ellipse([(x + w * (0.14 + k * 0.05)) * S, (y + h * 0.70) * S,
                       (x + w * (0.22 + k * 0.05)) * S, (y + h * 0.80) * S], fill="#B3A28A")
        d.polygon([((x + w * 0.58) * S, (y + h * 0.80) * S), ((x + w * 0.66) * S, (y + h * 0.34) * S),
                   ((x + w * 0.70) * S, (y + h * 0.56) * S), ((x + w * 0.76) * S, (y + h * 0.28) * S),
                   ((x + w * 0.82) * S, (y + h * 0.80) * S)], fill=col)
        d.polygon([((x + w * 0.66) * S, (y + h * 0.80) * S), ((x + w * 0.71) * S, (y + h * 0.52) * S),
                   ((x + w * 0.76) * S, (y + h * 0.80) * S)], fill=OCHRE)
        chip(x + w * 0.34, y + h * 0.06, "13 KILLED", "#FFFFFF", col)

    elif kind == "ferry":
        d.polygon([((x + w * 0.10) * S, (y + h * 0.56) * S), ((x + w * 0.72) * S, (y + h * 0.56) * S),
                   ((x + w * 0.64) * S, (y + h * 0.74) * S), ((x + w * 0.16) * S, (y + h * 0.74) * S)], fill=col)
        rect(x + w * 0.24, y + h * 0.40, w * 0.34, h * 0.16, "#FBF8F0")
        for k in range(4):
            rect(x + w * (0.27 + k * 0.08), y + h * 0.44, w * 0.05, h * 0.07, "#9DB3C4")
        rect(x + w * 0.64, y + h * 0.28, w * 0.11, h * 0.38, "#8C7F66")
        for k in range(3):
            d.arc([(x + w * (0.08 + k * 0.22)) * S, (y + h * 0.74) * S, (x + w * (0.28 + k * 0.22)) * S,
                   (y + h * 0.84) * S], 200, 340, fill="#7C93A8", width=int(1.4 * S))
        chip(x + w * 0.18, y + h * 0.06, "24 HURT", "#FFFFFF", RED)

    elif kind == "submarine":
        d.ellipse([(x + w * 0.10) * S, (y + h * 0.46) * S, (x + w * 0.88) * S, (y + h * 0.70) * S], fill=col)
        rect(x + w * 0.42, y + h * 0.26, w * 0.15, h * 0.22, col)
        rect(x + w * 0.47, y + h * 0.18, w * 0.012, h * 0.08, INK)
        for k in range(3):
            rect(x + w * (0.60 + k * 0.06), y + h * 0.40, w * 0.03, h * 0.07, "#8FA3B8")
        for k in range(4):
            d.arc([(x + w * (0.08 + k * 0.21)) * S, (y + h * 0.70) * S, (x + w * (0.30 + k * 0.21)) * S,
                   (y + h * 0.80) * S], 200, 340, fill="#7C93A8", width=int(1.4 * S))
        chip(x + w * 0.30, y + h * 0.78, "5 MORE BY 2030", "#FFFFFF", col)

    elif kind == "cloud":
        for k in range(3):
            ry = y + h * (0.24 + k * 0.17)
            rect(x + w * 0.14, ry, w * 0.34, h * 0.13, col)
            for j in range(2):
                d.ellipse([(x + w * (0.18 + j * 0.05)) * S, (ry + h * 0.045) * S,
                           (x + w * (0.195 + j * 0.05)) * S, (ry + h * 0.06) * S],
                          fill=("#9BE08F" if j == 0 else "#7F8FA6"))
        px, py = x + w * 0.70, y + h * 0.34
        rect(px - w * 0.10, py + h * 0.06, w * 0.20, h * 0.20, "#C9A227")
        d.arc([(px - w * 0.065) * S, (py - h * 0.05) * S, (px + w * 0.05) * S, (py + h * 0.10) * S],
              200, 350, fill="#C9A227", width=int(3.0 * S))
        d.line([(px - w * 0.10) * S, (py + h * 0.10) * S, (px + w * 0.10) * S, (py + h * 0.32) * S],
               fill=RED, width=int(1.8 * S))
        chip(x + w * 0.30, y + h * 0.78, "CLOUD ONE", "#FFFFFF", col)

    elif kind == "skate":
        hx, hy = cx - w * 0.12, y + h * 0.22
        d.ellipse([(hx - w * 0.032) * S, (hy - h * 0.05) * S, (hx + w * 0.032) * S, (hy + h * 0.05) * S], fill=INK)
        d.line([(hx) * S, (hy + h * 0.05) * S, (cx) * S, (y + h * 0.50) * S], fill=INK, width=int(3.2 * S))
        d.line([(cx) * S, (y + h * 0.50) * S, (cx + w * 0.13) * S, (y + h * 0.62) * S], fill=INK, width=int(3.0 * S))
        d.line([(cx + w * 0.12) * S, (y + h * 0.61) * S, (cx + w * 0.17) * S, (y + h * 0.80) * S], fill=INK, width=int(2.8 * S))
        d.line([(cx + w * 0.17) * S, (y + h * 0.81) * S, (cx + w * 0.27) * S, (y + h * 0.81) * S], fill="#8C99AA", width=int(2.4 * S))
        d.line([(cx) * S, (y + h * 0.50) * S, (cx - w * 0.14) * S, (y + h * 0.64) * S], fill=INK, width=int(2.8 * S))
        d.line([(cx - w * 0.14) * S, (y + h * 0.64) * S, (cx - w * 0.20) * S, (y + h * 0.80) * S], fill="#8C99AA", width=int(2.4 * S))
        d.line([(hx) * S, (hy + h * 0.10) * S, (cx + w * 0.22) * S, (y + h * 0.28) * S], fill=col, width=int(2.2 * S))
        d.line([(hx) * S, (hy + h * 0.10) * S, (cx - w * 0.24) * S, (y + h * 0.36) * S], fill=col, width=int(2.2 * S))
        rect(x + w * 0.64, y + h * 0.08, w * 0.30, h * 0.16, NAVY)
        text(x + w * 0.79, y + h * 0.16, "114.81", f(SANS_B, 8.6), "#FFFFFF", anchor="mm")
        chip(x + w * 0.04, y + h * 0.84, "WORLD RECORD", "#FFFFFF", col)


BADGE = {"CONFIRMED": ("#DDEBDD", "#22543A"), "OFFICIAL": ("#DCE3EF", "#1E3A5F"),
         "CLAIMED": ("#F0E4CF", "#6B4A19"), "REPORTED": ("#E8E4DA", "#4A4438")}


def card(x, y, w, h, lead, big, num):
    place, region, field, badge, head, summ, kind, col = lead
    rect(x, y, w, h, "#FFFDF7", "#D8CDB8", 0.6)
    ih = h * (0.42 if big else 0.40)
    illo(kind, x, y, w, ih, col)
    rect(x, y, 3.2, h, col)
    d.ellipse([(x + w - 20.0) * S, (y + ih - 17.0) * S, (x + w - 7.0) * S, (y + ih - 4.0) * S], fill=col)
    text(x + w - 13.5, y + ih - 10.5, str(num), f(SANS_B, 8.0), "#FFFFFF", anchor="mm")
    ty = y + ih + 3.6
    tracked(x + 7, ty, place + " · " + field, f(SANS_B, 7.0), col, 0.4)
    bg, fg = BADGE.get(badge, ("#E8E4DA", "#4A4438"))
    bf = f(SANS_B, 5.6)
    bw = bf.getlength(badge) / S + 5.4
    rect(x + w - 7 - bw, ty - 1.4, bw, 8.8, bg)
    text(x + w - 7 - bw / 2, ty + 3.0, badge, bf, fg, anchor="mm")
    fs = 13.0 if big else 11.0
    ny = para(x + 7, ty + 9.6, head, f(SANS_B, fs), w - 13, INK, 1.05, 3 if big else 2)
    para(x + 7, ny + 2.4, summ, f(SANS, 8.4 if big else 8.0), w - 13, "#3E3A31", 1.18, 3)


# ---------------------------------------------------------------- cards
top, gap = 214, 6
cw = (1004 - 2 * gap) / 3
row1_h, row2_h = 142, 118
for i in range(3):
    card(10 + i * (cw + gap), top, cw, row1_h, LEADS[i], True, i + 1)
y2 = top + row1_h + gap
for i in range(3):
    card(10 + i * (cw + gap), y2, cw, row2_h, LEADS[3 + i], False, 4 + i)
y3 = y2 + row2_h + gap
for i in range(3):
    card(10 + i * (cw + gap), y3, cw, row2_h, LEADS[6 + i], False, 7 + i)

# ---------------------------------------------------------------- briefs
by = y3 + row2_h + 6
bh = 978 - by
rect(10, by, 1004, bh, "#FFFDF7", "#D8CDB8", 0.6)
rect(10, by, 1004, 16, NAVY)
tracked(15, by + 4.8, "MORE FROM THE DAY", f(SANS_B, 8.0), "#FFFFFF", 1.2)
tracked(1009, by + 5.0, f"{len(BRIEFS)} MORE STORIES · SOURCES: REUTERS · AP · AFP · BBC · AL JAZEERA · CNBC · THE GUARDIAN",
        f(SANS, 6.8), "#F0E6D2", 0.6, anchor="ra")

colw = (1004 - 3 * 6) / 4
ROWS = 10
TABS = [RED, TEAL, NAVY, OCHRE]
for i, (place, region, head) in enumerate(BRIEFS):
    cxi, cyi = i % 4, i // 4
    bx = 15 + cxi * (colw + 6)
    byy = by + 21 + cyi * ((bh - 25) / ROWS)
    if cxi:
        rect(bx - 3.5, byy, 0.5, (bh - 32) / ROWS - 2, "#D8CDB8")
    text(bx, byy + 2.6, str(10 + i), f(SANS_B, 6.2), TABS[cxi], anchor="lm")
    tracked(bx + 11, byy, place, f(SANS_B, 6.2), RED, 0.3)
    para(bx + 11, byy + 7.0, head, f(SANS_B, 7.3), colw - 19, "#23201A", 1.10, 2)

# ---------------------------------------------------------------- date check
rect(10, 982, 1004, 20, "#FBF3E2")
d.rectangle([10 * S, 982 * S, 1014 * S - 1, 1002 * S - 1], outline=RED, width=S)
text(14, 985.6, "DATE CHECK", f(SANS_B, 7.4), RED)
text(66, 986.0, "Every story here was first reported on Friday 27 November 2026 (UTC). Left out: Saturday's Victoria and Taipei votes, the 26 November Macy's parade and the Tiangong handover.",
     f(SANS, 7.2), "#2E2A24")
text(1009, 986.0, "DRAWINGS, NOT PHOTOS", f(SANS_B, 6.6), "#6B6357", anchor="ra")

img = img.resize((1024, 1024), Image.LANCZOS)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
