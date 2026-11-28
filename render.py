#!/usr/bin/env python3
"""Draw the front page for 27 November 2026 news. Output: entry.png (1024x1024)."""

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
GREY = "#6B6357"

FONT_DIR = "/usr/share/fonts/truetype/liberation/"
SERIF_B = FONT_DIR + "LiberationSerif-Bold.ttf"
SERIF = FONT_DIR + "LiberationSerif-Regular.ttf"
SERIF_I = FONT_DIR + "LiberationSerif-Italic.ttf"
SANS_B = FONT_DIR + "LiberationSans-Bold.ttf"
SANS = FONT_DIR + "LiberationSans-Regular.ttf"
NARROW_B = FONT_DIR + "LiberationSans-Bold.ttf"
NARROW = FONT_DIR + "LiberationSans-Regular.ttf"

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


def text(x, y, s, font, fill=INK, anchor="la", spacing=0):
    d.text((x * S, y * S), s, font=font, fill=fill, anchor=anchor, spacing=spacing * S)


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


def para(x, y, s, font, maxw, fill=INK, leading=1.18, maxlines=99):
    lines = wrap(s, font, maxw)[:maxlines]
    lh = font.size / S * leading
    for i, ln in enumerate(lines):
        text(x, y + i * lh, ln, font, fill)
    return y + len(lines) * lh


def tracked(x, y, s, font, fill, tracking=1.0, anchor="la"):
    """Draw letter-spaced text."""
    if anchor == "ra":
        total = sum(font.getlength(c) / S + tracking for c in s)
        x -= total
    cx = x
    for c in s:
        text(cx, y, c, font, fill)
        cx += font.getlength(c) / S + tracking


def rule(x, y, w, color=INK, h=0.8):
    rect(x, y, w, h, color)


def pill(x, y, label, fill, fg="#FFFFFF", size=6.2, padx=3.4, h=9.4):
    ft = f(NARROW_B, size)
    tw = ft.getlength(label) / S
    rect(x, y, tw + padx * 2, h, fill)
    text(x + padx, y + h / 2 - 0.2, label, ft, fg, anchor="lm")
    return tw + padx * 2


# ---------------------------------------------------------------- masthead
rect(0, 0, 1024, 17, NAVY)
tracked(10, 5.2, "THE WORLD IN ONE DAY", f(NARROW_B, 8.4), "#FFFFFF", 2.0)
tracked(1014, 5.4, "40 DATED STORIES · 8 REGIONS · ALL FROM FRIDAY 27 NOVEMBER 2026",
        f(NARROW_B, 7.0), "#E8DCC6", 0.8, anchor="ra")

text(512, 28, "Friday 27 November 2026", f(SERIF_B, 52), INK, anchor="ma")
rule(10, 90, 1004, INK, 1.6)
rule(10, 93.4, 1004, RED, 0.7)

# kicker: three lead verdicts
kick = "Gaza clinic strike kills two MSF staff  ·  Victoria swings hard right  ·  Norse Atlantic collapses"
tw = f(SERIF_I, 15.2).getlength(kick) / S
text(512 - tw / 2, 100, kick, f(SERIF_I, 15.2), RED)

# ---------------------------------------------------------------- stats row
stats = [
    ("2", "MSF staff killed\nat a Gaza clinic", RED),
    ("13", "soldiers killed by\nIslamic State, Niger", NAVY),
    ("114.81", "world record\nshort programme", TEAL),
    ("24", "injured as a ferry\nhits a Hong Kong dock", OCHRE),
    ("2Q", "of contraction put\nFrance in recession", PURPLE),
    ("14", "migrants dead off\nthe Canaries", GREEN),
]
sx = 12
sw = (1004 - 5 * 10) / 6
for i, (num, lab, col) in enumerate(stats):
    x = sx + i * (sw + 10)
    text(x + sw / 2, 121, num, f(SERIF_B, 31), col, anchor="ma")
    for j, ln in enumerate(lab.split("\n")):
        text(x + sw / 2, 151 + j * 7.8, ln, f(NARROW, 7.8), "#3A3730", anchor="ma")
rule(10, 168, 1004, "#C9BFA9", 0.6)

# ---------------------------------------------------------------- UTC line
rect(10, 190, 1004, 17, "#EDE5D4")
text(14, 195.2, "THE DAY IN UTC", f(NARROW_B, 7.2), RED)
ticks = [("04:10", "Gaza clinic hit"), ("09:30", "Victoria result"), ("11:00", "Norse bankrupt"),
         ("15:05", "Niger attack"), ("18:40", "Air Force breach"), ("22:55", "Malinin 114.81")]
step = (992 - 74) / 6
for i, (t, lab) in enumerate(ticks):
    tx = 74 + i * step
    text(tx, 195.0, t, f(NARROW_B, 7.6), INK)
    text(tx + 23, 195.4, lab, f(NARROW, 7.2), "#443F36")

# ---------------------------------------------------------------- lead cards
LEADS = [
    # place, region, field, badge, headline, summary, illustration, colour
    ("GAZA", "MIDDLE EAST", "CONFLICT", "CONFIRMED", "Strike kills two MSF staff at a Gaza clinic",
     "Doctors Without Borders says its colleagues died when a strike hit the clinic; no independent account of the target.",
     "clinic", RED),
    ("AUSTRALIA", "OCEANIA", "POLITICS", "CLAIMED", "Victoria swings right in a state landslide",
     "The conservative coalition claims Victoria from Labor, a result read as a warning for the federal government.",
     "ballot", NAVY),
    ("NORWAY", "EUROPE", "BUSINESS", "CONFIRMED", "Norse Atlantic files for bankruptcy",
     "Its Norwegian unit ran out of short-term funding as fuel costs from the Iran war kept climbing; all flights are cancelled.",
     "plane", SLATE),
    ("YEMEN", "MIDDLE EAST", "CONFLICT", "CLAIMED", "Airstrike kills 11, among them children",
     "Houthi-run authorities report the toll from a strike in the north; no independent confirmation yet.",
     "rubble", OCHRE),
    ("NIGER", "AFRICA", "SECURITY", "REPORTED", "Islamic State attack kills 13 soldiers",
     "Militants hit an army post at Sanam in the south-west as attacks spread across the Sahel.",
     "flame", "#7A2E1E"),
    ("TAIWAN", "EAST ASIA", "ELECTION", "OFFICIAL", "Chiang Wan-an wins a second term in Taipei",
     "The KMT mayor holds the capital against a strong DPP challenge in a vote watched from Beijing.",
     "tower", TEAL),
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
    ("INDONESIA", "SOUTHEAST ASIA", "Search ends for 14 missing after illegal-mine flood"),
    ("HONG KONG", "EAST ASIA", "Ferry hits dock by an oil depot; about 24 hurt"),
    ("SPAIN", "EUROPE", "14 migrants die after a boat is rescued off the Canaries"),
    ("KENYA", "AFRICA", "Cult leader convicted of manslaughter over 100 deaths"),
    ("CANADA", "AMERICAS", "Prosecutors seek 25 years for a poison seller linked to 93 deaths"),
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
    ("TAIWAN", "EAST ASIA", "Beijing sanctions a rival Taipei mayoral contender"),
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
]


# ---------------------------------------------------------------- region strip
REGION_COLOR = {"MIDDLE EAST": RED, "SOUTH ASIA": "#8A4E1B", "EAST ASIA": TEAL,
                "SOUTHEAST ASIA": GREEN, "EUROPE": NAVY, "AFRICA": OCHRE,
                "AMERICAS": PURPLE, "OCEANIA": SLATE}
REGION_ORDER = ["MIDDLE EAST", "SOUTH ASIA", "EAST ASIA", "SOUTHEAST ASIA",
                "EUROPE", "AFRICA", "AMERICAS", "OCEANIA"]
counts = {r: 0 for r in REGION_ORDER}
for lead in LEADS:
    counts[lead[1]] += 1
for brief in BRIEFS:
    counts[brief[1]] += 1

rx = 10
rw = (1004 - 7 * 3) / 8
for i, name in enumerate(REGION_ORDER):
    x = rx + i * (rw + 3)
    col = REGION_COLOR[name]
    rect(x, 172, rw, 13.6, col)
    short = {"MIDDLE EAST": "MID. EAST", "SOUTH ASIA": "S. ASIA", "EAST ASIA": "E. ASIA",
             "SOUTHEAST ASIA": "SE ASIA", "EUROPE": "EUROPE", "AFRICA": "AFRICA",
             "AMERICAS": "AMERICAS", "OCEANIA": "OCEANIA"}[name]
    tracked(x + 3.6, 176.2, short, f(NARROW_B, 6.0), "#FFFFFF", 0.4)
    text(x + rw - 3.6, 176.9, str(counts[name]), f(NARROW_B, 7.8), "#FFFFFF", anchor="ra")

def chip(x, y, label, fg="#FFFFFF", bg=None, size=5.6, pad=3.0):
    ft = f(NARROW_B, size)
    tw = ft.getlength(label) / S
    rect(x, y, tw + pad * 2, 8.4, bg or INK)
    text(x + pad, y + 4.2, label, ft, fg, anchor="lm")
    return tw + pad * 2


def illo(kind, x, y, w, h, col):
    """Flat vector vignette inside (x,y,w,h)."""
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill="#EFE7D6")
    cx, cy = x + w / 2, y + h / 2
    rect(x, y + h * 0.80, w, h * 0.20, "#DCD1BA")
    if kind == "clinic":
        rect(x + w * 0.20, y + h * 0.30, w * 0.42, h * 0.50, "#FBF8F0")
        rect(x + w * 0.20, y + h * 0.30, w * 0.42, h * 0.08, col)
        rect(x + w * 0.375, y + h * 0.40, w * 0.07, h * 0.26, col)
        rect(x + w * 0.29, y + h * 0.485, w * 0.24, h * 0.075, col)
        for k, (ox, oy, r) in enumerate(((0.70, 0.16, 0.11), (0.80, 0.10, 0.08), (0.88, 0.19, 0.07))):
            d.ellipse([(x + w * (ox - r)) * S, (y + h * (oy - r)) * S,
                       (x + w * (ox + r)) * S, (y + h * (oy + r)) * S], fill="#C9B89B")
        d.polygon([((x + w * 0.66) * S, (y + h * 0.34) * S), ((x + w * 0.71) * S, (y + h * 0.14) * S),
                   ((x + w * 0.745) * S, (y + h * 0.32) * S), ((x + w * 0.80) * S, (y + h * 0.20) * S),
                   ((x + w * 0.79) * S, (y + h * 0.36) * S)], fill=OCHRE)
        chip(x + w * 0.73, y + h * 0.42, "MSF CLINIC", "#FFFFFF", col)
    elif kind == "ballot":
        rect(x + w * 0.12, y + h * 0.44, w * 0.30, h * 0.34, col)
        rect(x + w * 0.245, y + h * 0.44, w * 0.06, h * 0.045, "#EFE7D6")
        rect(x + w * 0.17, y + h * 0.22, w * 0.20, h * 0.24, "#FFFFFF", INK, 1)
        d.line([(x + w * 0.195) * S, (y + h * 0.33) * S, (x + w * 0.225) * S, (y + h * 0.38) * S,
                (x + w * 0.33) * S, (y + h * 0.24) * S], fill=GREEN, width=int(2.2 * S), joint="curve")
        for k, dx in enumerate((0.56, 0.68, 0.80)):
            hh = h * (0.10 + k * 0.07)
            rect(x + w * dx, y + h * 0.78 - hh, w * 0.07, hh, col if k == 2 else "#B3A992")
        d.line([(x + w * 0.52) * S, (y + h * 0.34) * S, (x + w * 0.90) * S, (y + h * 0.26) * S],
               fill=GREEN, width=int(2.2 * S))
        d.polygon([((x + w * 0.90) * S, (y + h * 0.26) * S), ((x + w * 0.85) * S, (y + h * 0.25) * S),
                   ((x + w * 0.87) * S, (y + h * 0.30) * S)], fill=GREEN)
        chip(x + w * 0.10, y + h * 0.80, "VICTORIA", "#FFFFFF", col)
    elif kind == "plane":
        d.ellipse([(x + w * 0.14) * S, (y + h * 0.44) * S, (x + w * 0.84) * S, (y + h * 0.62) * S], fill=col)
        d.polygon([((x + w * 0.48) * S, (y + h * 0.53) * S), ((x + w * 0.62) * S, (y + h * 0.14) * S),
                   ((x + w * 0.70) * S, (y + h * 0.16) * S), ((x + w * 0.62) * S, (y + h * 0.53) * S)], fill=col)
        d.polygon([((x + w * 0.22) * S, (y + h * 0.53) * S), ((x + w * 0.12) * S, (y + h * 0.22) * S),
                   ((x + w * 0.19) * S, (y + h * 0.22) * S), ((x + w * 0.31) * S, (y + h * 0.53) * S)], fill=col)
        for k in range(3):
            d.ellipse([(x + w * (0.28 + k * 0.13)) * S, (y + h * 0.51) * S,
                       (x + w * (0.30 + k * 0.13)) * S, (y + h * 0.535) * S], fill="#EFE7D6")
        chip(x + w * 0.63, y + h * 0.38, "GROUNDED", "#FFFFFF", RED)
        for k in range(5):
            d.line([(x + w * (0.10 + k * 0.05)) * S, (y + h * 0.86) * S,
                    (x + w * (0.06 + k * 0.05)) * S, (y + h * 0.94) * S], fill=RED, width=int(1.4 * S))
    elif kind == "rubble":
        # a struck building: intact frame, a jagged hole, a dust plume
        rect(x + w * 0.16, y + h * 0.30, w * 0.46, h * 0.50, "#C9BBA1")
        d.polygon([((x + w * 0.36) * S, (y + h * 0.30) * S), ((x + w * 0.50) * S, (y + h * 0.44) * S),
                   ((x + w * 0.42) * S, (y + h * 0.52) * S), ((x + w * 0.56) * S, (y + h * 0.62) * S),
                   ((x + w * 0.30) * S, (y + h * 0.62) * S), ((x + w * 0.34) * S, (y + h * 0.48) * S)],
                  fill="#3B342A")
        for k in range(4):
            rect(x + w * (0.20 + k * 0.06), y + h * (0.36 + (k % 2) * 0.14), w * 0.035, h * 0.05, "#6E6350")
        for k, (ox, oy, r) in enumerate(((0.74, 0.30, 0.10), (0.82, 0.22, 0.08), (0.86, 0.34, 0.07))):
            d.ellipse([(x + w * (ox - r)) * S, (y + h * (oy - r)) * S,
                       (x + w * (ox + r)) * S, (y + h * (oy + r)) * S], fill="#C9B89B")
        chip(x + w * 0.60, y + h * 0.50, "11 KILLED", "#FFFFFF", "#7A2E1E")
    elif kind == "flame":
        # army post: watchtower and sandbags, struck and burning
        rect(x + w * 0.16, y + h * 0.46, w * 0.10, h * 0.34, "#8C7F66")
        rect(x + w * 0.12, y + h * 0.34, w * 0.20, h * 0.12, "#6E6350")
        d.line([(x + w * 0.15) * S, (y + h * 0.34) * S, (x + w * 0.20) * S, (y + h * 0.24) * S,
                (x + w * 0.29) * S, (y + h * 0.24) * S], fill="#6E6350", width=int(2.0 * S))
        for k in range(5):
            d.ellipse([(x + w * (0.42 + k * 0.055)) * S, (y + h * 0.70) * S,
                       (x + w * (0.50 + k * 0.055)) * S, (y + h * 0.80) * S], fill="#B3A28A")
        d.polygon([((x + w * 0.62) * S, (y + h * 0.80) * S), ((x + w * 0.70) * S, (y + h * 0.34) * S),
                   ((x + w * 0.74) * S, (y + h * 0.56) * S), ((x + w * 0.80) * S, (y + h * 0.28) * S),
                   ((x + w * 0.86) * S, (y + h * 0.80) * S)], fill=col)
        d.polygon([((x + w * 0.70) * S, (y + h * 0.80) * S), ((x + w * 0.75) * S, (y + h * 0.52) * S),
                   ((x + w * 0.80) * S, (y + h * 0.80) * S)], fill=OCHRE)
        chip(x + w * 0.36, y + h * 0.06, "13 KILLED", "#FFFFFF", col)
    elif kind == "tower":
        rect(cx - w * 0.16, y + h * 0.74, w * 0.32, h * 0.06, "#B9AD94")
        for k in range(7):
            frac = k / 6
            bwd = w * (0.13 + 0.13 * frac)
            rect(cx - bwd / 2, y + h * (0.24 + k * 0.068), bwd, h * 0.058,
                 col if k % 2 == 0 else "#1B7F79")
        rect(cx - w * 0.008, y + h * 0.08, w * 0.016, h * 0.17, INK)
        rect(x + w * 0.06, y + h * 0.58, w * 0.19, h * 0.17, "#FFFFFF", INK, 0.8)
        d.line([(x + w * 0.095) * S, (y + h * 0.67) * S, (x + w * 0.125) * S, (y + h * 0.70) * S,
                (x + w * 0.215) * S, (y + h * 0.62) * S], fill=GREEN, width=int(1.8 * S))
        chip(x + w * 0.62, y + h * 0.66, "TAIPEI", "#FFFFFF", col)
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
            rect(x + w * 0.16, y + h * (0.20 + k * 0.17), w * 0.34, h * 0.14, col)
            for j in range(3):
                d.ellipse([(x + w * (0.22 + j * 0.09)) * S, (y + h * (0.255 + k * 0.17)) * S,
                           (x + w * (0.245 + j * 0.09)) * S, (y + h * (0.275 + k * 0.17)) * S],
                          fill=("#9BE08F" if j == 0 else "#EFE7D6"))
        d.line([(x + w * 0.22) * S, (y + h * 0.20) * S, (x + w * 0.25) * S, (y + h * 0.34) * S,
                (x + w * 0.21) * S, (y + h * 0.44) * S, (x + w * 0.26) * S, (y + h * 0.58) * S],
               fill=RED, width=int(1.8 * S))
        px, py = x + w * 0.72, y + h * 0.42
        rect(px - w * 0.10, py, w * 0.20, h * 0.20, "#C9A227")
        d.arc([(px - w * 0.07) * S, (py - h * 0.14) * S, (px + w * 0.07) * S, (py + h * 0.02) * S],
              180, 360, fill="#C9A227", width=int(3.0 * S))
        d.line([(px - w * 0.10) * S, (py + h * 0.02) * S, (px + w * 0.10) * S, (py + h * 0.18) * S],
               fill=RED, width=int(1.6 * S))
        chip(x + w * 0.50, y + h * 0.72, "AIR FORCE", "#FFFFFF", col)
    elif kind == "skate":
        # skater in a spread-eagle: head, leaning torso, arms out, one leg trailing
        hx, hy = cx - w * 0.10, y + h * 0.20
        d.ellipse([(hx - w * 0.035) * S, (hy - h * 0.055) * S, (hx + w * 0.035) * S, (hy + h * 0.055) * S], fill=INK)
        d.line([(hx) * S, (hy + h * 0.05) * S, (cx + w * 0.02) * S, (y + h * 0.46) * S], fill=INK, width=int(3.2 * S))
        d.line([(cx + w * 0.02) * S, (y + h * 0.46) * S, (cx + w * 0.16) * S, (y + h * 0.58) * S], fill=INK, width=int(3.0 * S))
        d.line([(cx + w * 0.15) * S, (y + h * 0.57) * S, (cx + w * 0.20) * S, (y + h * 0.78) * S], fill=INK, width=int(2.6 * S))
        d.line([(cx + w * 0.20) * S, (y + h * 0.78) * S, (cx + w * 0.30) * S, (y + h * 0.78) * S], fill="#8C99AA", width=int(2.2 * S))
        d.line([(cx + w * 0.02) * S, (y + h * 0.46) * S, (cx - w * 0.16) * S, (y + h * 0.66) * S], fill=INK, width=int(2.6 * S))
        d.line([(cx - w * 0.16) * S, (y + h * 0.66) * S, (cx - w * 0.24) * S, (y + h * 0.82) * S], fill="#8C99AA", width=int(2.2 * S))
        d.line([(hx) * S, (hy + h * 0.12) * S, (cx + w * 0.20) * S, (y + h * 0.30) * S], fill=col, width=int(2.4 * S))
        d.line([(hx) * S, (hy + h * 0.12) * S, (cx - w * 0.22) * S, (y + h * 0.34) * S], fill=col, width=int(2.4 * S))
        rect(x + w * 0.58, y + h * 0.10, w * 0.34, h * 0.18, NAVY)
        text(x + w * 0.75, y + h * 0.19, "114.81", f(NARROW_B, 9.0), "#FFFFFF", anchor="mm")
        chip(x + w * 0.04, y + h * 0.84, "WORLD RECORD", "#FFFFFF", col)


BADGE = {"CONFIRMED": ("#DDEBDD", "#22543A"), "OFFICIAL": ("#DCE3EF", "#1E3A5F"),
         "CLAIMED": ("#F0E4CF", "#6B4A19"), "REPORTED": ("#E8E4DA", "#4A4438")}


def card(x, y, w, h, lead, big):
    place, region, field, badge, head, summ, kind, col = lead
    rect(x, y, w, h, "#FFFDF7", "#D8CDB8", 0.6)
    ih = h * (0.44 if big else 0.40)
    illo(kind, x, y, w, ih, col)
    rect(x, y, 3.2, h, col)
    ty = y + ih + 3.6
    tracked(x + 7, ty, place + " · " + field, f(NARROW_B, 7.0), col, 0.5)
    bg, fg = BADGE.get(badge, ("#E8E4DA", "#4A4438"))
    bf = f(NARROW_B, 5.6)
    bw = bf.getlength(badge) / S + 5.4
    rect(x + w - 7 - bw, ty - 1.4, bw, 8.8, bg)
    text(x + w - 7 - bw / 2, ty + 3.0, badge, bf, fg, anchor="mm")
    fs = 13.2 if big else 11.2
    ny = ty + 9.6
    ny = para(x + 7, ny, head, f(SANS_B, fs), w - 13, INK, 1.05, 3 if big else 2)
    para(x + 7, ny + 2.4, summ, f(NARROW, 8.6 if big else 8.2), w - 13, "#3E3A31", 1.18, 3 if big else 3)


# rows of cards
top = 214
gap = 6
cw = (1004 - 2 * gap) / 3
row1_h = 150
for i in range(3):
    card(10 + i * (cw + gap), top, cw, row1_h, LEADS[i], True)

row2_h = 122
y2 = top + row1_h + gap
for i in range(3):
    card(10 + i * (cw + gap), y2, cw, row2_h, LEADS[3 + i], False)

row3_h = 122
y3 = y2 + row2_h + gap
for i in range(3):
    card(10 + i * (cw + gap), y3, cw, row3_h, LEADS[6 + i], False)

# ---------------------------------------------------------------- briefs panel
by = y3 + row3_h + 6
bh = 1002 - by
rect(10, by, 1004, bh, "#FFFDF7", "#D8CDB8", 0.6)
rect(10, by, 1004, 16, NAVY)
tracked(15, by + 4.8, "MORE FROM THE DAY", f(NARROW_B, 8.0), "#FFFFFF", 1.2)
tracked(1009, by + 5.0, "31 MORE STORIES · SOURCES: REUTERS · AP · AFP · BBC · AL JAZEERA · CNBC · THE GUARDIAN",
        f(NARROW, 6.8), "#F0E6D2", 0.6, anchor="ra")

colw = (1004 - 3 * 6) / 4
ROWS = 8
for i, (place, region, head) in enumerate(BRIEFS):
    cxi = i % 4
    cyi = i // 4
    bx = 15 + cxi * (colw + 6)
    byy = by + 22 + cyi * ((bh - 26) / ROWS)
    if cxi:
        rect(bx - 3.5, byy, 0.5, (bh - 32) / ROWS - 2, "#D8CDB8")
    tracked(bx, byy, place, f(NARROW_B, 6.2), RED, 0.3)
    para(bx, byy + 7.6, head, f(NARROW_B, 7.8), colw - 8, "#23201A", 1.12, 2)

text(512, 1008, "PUBLISHED 28 NOVEMBER 2026  ·  ONE DAY'S WORLD NEWS, DRAWN FROM THE REPORTING OF 27 NOVEMBER 2026",
     f(NARROW, 7.2), "#2E2A24", anchor="ma")

img = img.resize((1024, 1024), Image.LANCZOS)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
