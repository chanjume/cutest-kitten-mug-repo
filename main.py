#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — one 1024x1024 image, drawn with PIL.

Scene: a tiny orange tabby kitten fast asleep, curled up inside a giant
warm mug on a wooden table in the evening light. The kitten is small,
the mug is huge — size contrast tells the story in one frame.
No text: the picture speaks for itself.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
OUT = os.environ.get("OUTPUT_PATH") or ("/output/entry.png" if os.path.isdir("/output") else "output/entry.png")

random.seed(7)

# ---------- palette ----------
CREAM = (255, 236, 205)
WARM_TOP = (96, 52, 32)
WARM_MID = (176, 106, 58)
WARM_LOW = (232, 178, 118)
TABLE_DARK = (122, 74, 40)
TABLE_LIGHT = (168, 112, 64)
MUG = (46, 110, 112)
MUG_DARK = (30, 76, 80)
MUG_LIGHT = (86, 158, 152)
MUG_BAND = (250, 222, 168)
FUR = (232, 146, 74)
FUR_DARK = (196, 108, 44)
FUR_LIGHT = (248, 186, 112)
PINK = (240, 148, 150)
PINK_DARK = (214, 110, 112)
CREAM_FUR = (255, 226, 190)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(size, top, mid, low):
    img = Image.new("RGB", size)
    px = img.load()
    for y in range(size[1]):
        t = y / (size[1] - 1)
        c = lerp(top, mid, t * 1.6) if t < 0.625 else lerp(mid, low, (t - 0.625) / 0.375)
        for x in range(size[0]):
            px[x, y] = c
    return img


def soft_circle(draw, cx, cy, r, fill):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)


def main():
    img = vgrad((W, H), WARM_TOP, WARM_MID, WARM_LOW)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- warm glow upper right (evening lamp light) ----
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    soft_circle(gd, 820, 180, 260, (255, 205, 130, 90))
    soft_circle(gd, 820, 180, 150, (255, 222, 160, 90))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(60))), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- bokeh dots, soft and out of focus ----
    bokeh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bokeh)
    for (bx, by, br, a) in [(140, 150, 26, 70), (230, 90, 16, 60), (60, 300, 20, 55),
                            (940, 320, 22, 60), (880, 90, 14, 55), (330, 60, 12, 50),
                            (700, 60, 18, 45), (980, 180, 16, 50)]:
        soft_circle(bd, bx, by, br, (255, 214, 150, a))
    img.paste(Image.alpha_composite(img.convert("RGBA"), bokeh.filter(ImageFilter.GaussianBlur(8))), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- wooden table ----
    d.rectangle([0, 690, W, H], fill=TABLE_DARK)
    d.rectangle([0, 690, W, 706], fill=TABLE_LIGHT)
    for y in (790, 890, 985):
        d.line([0, y, W, y], fill=(96, 56, 30), width=5)
    # wood grain strokes
    for i in range(26):
        x0 = random.randint(0, W)
        y0 = random.randint(700, 1000)
        ln = random.randint(60, 260)
        d.line([x0, y0, x0 + ln, y0 + random.randint(-4, 4)], fill=(140, 88, 48, 110), width=3)

    # ---- table shadow under mug ----
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.ellipse([270, 880, 790, 960], fill=(60, 28, 14, 110))
    img.paste(Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(18))), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- giant mug ----
    # body
    d.rounded_rectangle([300, 470, 724, 905], radius=42, fill=MUG)
    # left highlight
    d.rounded_rectangle([318, 490, 348, 885], radius=15, fill=MUG_LIGHT)
    # right shade
    d.rounded_rectangle([672, 490, 706, 885], radius=15, fill=MUG_DARK)
    # cream band with tiny hearts
    d.rectangle([300, 640, 724, 720], fill=MUG_BAND)
    d.rectangle([300, 640, 724, 652], fill=(232, 196, 138))
    for hx in (380, 470, 560, 650):
        heart(d, hx, 682, 13, (214, 96, 88))
    # handle (right side)
    d.ellipse([700, 560, 830, 800], outline=MUG_DARK, width=34)
    d.ellipse([700, 560, 830, 800], outline=MUG_LIGHT, width=20)
    # foot
    d.rounded_rectangle([360, 890, 664, 918], radius=12, fill=MUG_DARK)

    # ---- mug rim (opening) ----
    d.ellipse([292, 428, 732, 516], fill=MUG_DARK)          # inner dark
    d.ellipse([308, 440, 716, 504], fill=(58, 44, 30))      # coffee shadow
    d.ellipse([292, 428, 732, 516], outline=MUG_LIGHT, width=10)

    # ================= KITTEN =================
    # Curled body: a round orange ball nestled in the mug, head resting on rim.
    # Body ball
    d.ellipse([372, 400, 640, 560], fill=FUR)
    # back stripes
    for sx, sy, sw in [(400, 415, 30), (470, 400, 34), (545, 408, 30)]:
        d.arc([sx, sy, sx + sw, sy + 90], start=200, end=340, fill=FUR_DARK, width=9)
    # belly highlight
    d.ellipse([420, 470, 590, 545], fill=FUR_LIGHT)

    # Head: big round, tilted, resting on the mug rim, slightly left of centre
    hx, hy, hr = 500, 430, 92
    # ears (triangles with pink inner)
    d.polygon([(hx - 78, hy - 52), (hx - 96, hy - 132), (hx - 18, hy - 82)], fill=FUR)
    d.polygon([(hx - 72, hy - 62), (hx - 84, hy - 112), (hx - 34, hy - 76)], fill=PINK)
    d.polygon([(hx + 78, hy - 52), (hx + 96, hy - 132), (hx + 18, hy - 82)], fill=FUR)
    d.polygon([(hx + 72, hy - 62), (hx + 84, hy - 112), (hx + 34, hy - 76)], fill=PINK)
    # head
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=FUR)
    # forehead stripes
    for i, off in enumerate((-42, -14, 14, 42)):
        d.line([hx + off, hy - hr + 26, hx + off - 6, hy - hr + 62], fill=FUR_DARK, width=7)
    # cheek fluff (soft, small)
    d.ellipse([hx - hr - 2, hy + 30, hx - hr + 34, hy + 62], fill=(250, 208, 158))
    d.ellipse([hx + hr - 34, hy + 30, hx + hr + 2, hy + 62], fill=(250, 208, 158))
    # closed happy eyes (curved arcs, sleeping)
    d.arc([hx - 62, hy - 18, hx - 14, hy + 22], start=20, end=160, fill=(74, 40, 20), width=7)
    d.arc([hx + 14, hy - 18, hx + 62, hy + 22], start=20, end=160, fill=(74, 40, 20), width=7)
    # tiny pink nose + mouth
    d.polygon([(hx - 13, hy + 34), (hx + 13, hy + 34), (hx, hy + 50)], fill=PINK_DARK)
    d.arc([hx - 16, hy + 48, hx, hy + 66], start=0, end=180, fill=(120, 70, 40), width=4)
    d.arc([hx, hy + 48, hx + 16, hy + 66], start=0, end=180, fill=(120, 70, 40), width=4)
    # whiskers
    for (x0, y0, x1, y1) in [(hx - 84, hy + 26, hx - 150, hy + 8), (hx - 84, hy + 40, hx - 152, hy + 40),
                             (hx - 82, hy + 54, hx - 146, hy + 74), (hx + 84, hy + 26, hx + 150, hy + 8),
                             (hx + 84, hy + 40, hx + 152, hy + 40), (hx + 82, hy + 54, hx + 146, hy + 74)]:
        d.line([x0, y0, x1, y1], fill=(255, 244, 224, 220), width=3)

    # ---- front paw draped over the rim, tiny and relaxed ----
    d.ellipse([560, 492, 640, 556], fill=FUR)
    d.ellipse([600, 536, 636, 562], fill=PINK)  # toe beans peeking
    for tx in (606, 618, 630):
        d.ellipse([tx, 540, tx + 8, 550], fill=PINK_DARK)

    # ---- striped tail draped over the mug's front, in a lazy S-curve ----
    # short tail: drapes over the rim, bends, ends in a soft curl mid-mug
    tail_pts = []
    for i in range(101):
        t = i / 100
        x = 700 + 48 * math.sin(t * 2.6) + 12 * t
        y = 462 + t * 330
        tail_pts.append((x, y))
    for i, (x, y) in enumerate(tail_pts):
        r = 19 - 4 * (i / 100)  # slight taper toward the tip
        d.ellipse([x - r, y - r, x + r, y + r], fill=FUR)
    # soft tail stripes, short dashes following the curve
    for frac in (0.30, 0.52, 0.74):
        idx = int(frac * 100)
        x, y = tail_pts[idx]
        d.line([x - 10, y - 4, x + 10, y + 5], fill=FUR_DARK, width=6)
    # pale curled tip, flicked sideways
    tx, ty = tail_pts[-1]
    d.ellipse([tx - 22, ty - 10, tx + 12, ty + 14], fill=CREAM_FUR)

    # ---- steam: warm breath curls rising from the mug ----
    steam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    std = ImageDraw.Draw(steam)
    for (sx, amp, ph) in [(430, 26, 0.0), (520, 32, 1.4), (610, 24, 2.6)]:
        pts = []
        for t in range(0, 101):
            yy = 420 - t * 2.6
            xx = sx + amp * math.sin(t / 100 * math.pi * 2.2 + ph)
            pts.append((xx, yy))
        std.line(pts, fill=(255, 240, 214, 150), width=12)
    img.paste(Image.alpha_composite(img.convert("RGBA"), steam.filter(ImageFilter.GaussianBlur(6))), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- storytelling details ----
    # small ball of yarn with a loose thread leading to the mug
    yarn(d, 852, 872, 46)
    d.line([820, 850, 730, 800], fill=(214, 96, 88, 200), width=4)

    # ---- vignette ----
    vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.ellipse([-220, -220, W + 220, H + 220], outline=(40, 16, 8, 90), width=240)
    img.paste(Image.alpha_composite(img.convert("RGBA"), vig.filter(ImageFilter.GaussianBlur(40))), (0, 0))

    out = img.convert("RGB")
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    out.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, out.size, os.path.getsize(OUT), "bytes")


def heart(d, cx, cy, s, color):
    d.polygon([(cx, cy + s), (cx - s, cy - s // 3), (cx - s // 2, cy - s), (cx, cy - s // 2),
               (cx + s // 2, cy - s), (cx + s, cy - s // 3)], fill=color)
    d.ellipse([cx - s, cy - s, cx - s // 4, cy + s // 4], fill=color)
    d.ellipse([cx + s // 4, cy - s, cx + s, cy + s // 4], fill=color)


def yarn(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(214, 96, 88))
    for k in range(-2, 3):
        d.arc([cx - r + 4, cy - r + 4 + k * 14, cx + r - 4, cy + r - 4 + k * 14],
              start=200, end=340, fill=(178, 62, 58), width=4)
    d.arc([cx - r, cy - r, cx + r, cy + r], start=40, end=140, fill=(240, 150, 140), width=5)


if __name__ == "__main__":
    main()
