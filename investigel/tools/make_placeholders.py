"""Zeichnet Platzhalter-Igel-Posen (PNG, transparent) nach investigel/poses/.
Wird ersetzt, sobald das echte Maskottchen da ist – gleiche Dateinamen verwenden."""
import math, os
from PIL import Image, ImageDraw, ImageFont
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"

OUT = os.path.join(os.path.dirname(__file__), "..", "poses")
S = 900
BROWN, DARK, FACE, NOSE = (120, 78, 45), (70, 44, 25), (240, 205, 160), (30, 20, 15)
GREEN, YELLOW = (25, 230, 140), (255, 214, 10)


def body(d):
    cx, cy, r = S // 2, 520, 300
    # Stacheln
    for i in range(34):
        a = math.pi + i / 33 * math.pi * 1.05 - 0.03
        for rr, col in ((r + 95, DARK), (r + 60, BROWN)):
            tip = (cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.95)
            b1 = (cx + (r - 20) * math.cos(a - 0.1), cy + (r - 20) * math.sin(a - 0.1))
            b2 = (cx + (r - 20) * math.cos(a + 0.1), cy + (r - 20) * math.sin(a + 0.1))
            d.polygon([b1, tip, b2], fill=col)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BROWN)
    d.ellipse([cx - 210, cy - 170, cx + 210, cy + 260], fill=FACE)  # Gesicht/Bauch
    d.ellipse([cx - 45, cy + 20, cx + 45, cy + 85], fill=NOSE)  # Nase
    for x in (cx - 150, cx + 150):  # Füße
        d.ellipse([x - 70, 800, x + 70, 870], fill=DARK)
    return cx, cy


def eyes(d, cx, cy, kind):
    for sx in (-1, 1):
        x, y = cx + sx * 90, cy - 50
        if kind == "happy":
            d.arc([x - 40, y - 25, x + 40, y + 35], 200, 340, fill=NOSE, width=14)
        elif kind == "wide":
            d.ellipse([x - 48, y - 48, x + 48, y + 48], fill="white", outline=NOSE, width=6)
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=NOSE)
        else:
            d.ellipse([x - 32, y - 38, x + 32, y + 38], fill="white")
            d.ellipse([x - 18, y - 18, x + 18, y + 22], fill=NOSE)
            d.ellipse([x - 6, y - 12, x + 4, y - 2], fill="white")
        if kind == "angry":
            d.line([x - sx * 55, y - 40, x + sx * 45, y - 75], fill=NOSE, width=18)
        if kind == "think":
            d.line([x - 45, y - 60 - sx * 10, x + 45, y - 60 + sx * 10], fill=NOSE, width=12)


def mouth(d, cx, cy, kind):
    y = cy + 130
    if kind == "smile":
        d.arc([cx - 80, y - 50, cx + 80, y + 30], 20, 160, fill=NOSE, width=12)
    elif kind == "laugh":
        d.chord([cx - 95, y - 40, cx + 95, y + 80], 0, 180, fill=(150, 30, 40), outline=NOSE, width=8)
    elif kind == "grit":
        d.rounded_rectangle([cx - 90, y - 10, cx + 90, y + 50], 15, fill="white", outline=NOSE, width=8)
        for i in range(-2, 3):
            d.line([cx + i * 36, y - 10, cx + i * 36, y + 50], fill=NOSE, width=5)
    elif kind == "o":
        d.ellipse([cx - 45, y - 20, cx + 45, y + 80], fill=(150, 30, 40), outline=NOSE, width=8)
    elif kind == "smirk":
        d.arc([cx - 70, y - 40, cx + 90, y + 20], 10, 120, fill=NOSE, width=12)
    else:
        d.line([cx - 50, y + 10, cx + 50, y + 10], fill=NOSE, width=12)


def arm(d, start, end):
    d.line([start, end], fill=DARK, width=55)
    d.ellipse([end[0] - 40, end[1] - 40, end[0] + 40, end[1] + 40], fill=DARK)


POSES = {
    "neutral": ("normal", "smile", None),
    "lachen": ("happy", "laugh", None),
    "wuetend": ("angry", "grit", "fists"),
    "zeigen": ("normal", "smirk", "point"),
    "schock": ("wide", "o", "hands_up"),
    "cool": ("normal", "smirk", "shades"),
    "denken": ("think", "flat", "chin"),
    "geld": ("happy", "laugh", "money"),
}

os.makedirs(OUT, exist_ok=True)
for name, (e, m, extra) in POSES.items():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy = body(d)
    eyes(d, cx, cy, e)
    mouth(d, cx, cy, m)
    if extra == "point":
        arm(d, (cx + 230, cy + 120), (cx + 400, cy - 160))
    elif extra == "fists":
        arm(d, (cx - 230, cy + 140), (cx - 330, cy + 20)); arm(d, (cx + 230, cy + 140), (cx + 330, cy + 20))
    elif extra == "hands_up":
        arm(d, (cx - 230, cy + 60), (cx - 360, cy - 200)); arm(d, (cx + 230, cy + 60), (cx + 360, cy - 200))
    elif extra == "chin":
        arm(d, (cx + 200, cy + 200), (cx + 60, cy + 210))
    elif extra == "shades":
        for sx in (-1, 1):
            d.rounded_rectangle([cx + sx * 90 - 70, cy - 90, cx + sx * 90 + 70, cy - 10], 20, fill=(15, 15, 20))
        d.line([cx - 25, cy - 60, cx + 25, cy - 60], fill=(15, 15, 20), width=14)
    elif extra == "money":
        for i, (x, y) in enumerate([(cx - 340, cy - 120), (cx + 260, cy - 180), (cx - 280, cy + 120)]):
            d.rounded_rectangle([x, y, x + 140, y + 75], 10, fill=GREEN, outline=(10, 90, 50), width=6)
            d.text((x + 50, y + 8), "€", fill=(10, 90, 50), font=ImageFont.truetype(FONT, 50))
    d.text((S // 2, 880), "PLATZHALTER", fill=(255, 255, 255, 110), font=ImageFont.truetype(FONT, 30), anchor="mm")
    img.save(os.path.join(OUT, f"{name}.png"))
    print("pose", name)
