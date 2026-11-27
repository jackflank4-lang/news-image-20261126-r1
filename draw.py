#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (build-time only; PIL)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (20, 33, 61)
RED = (185, 28, 28)
BLUE = (30, 64, 175)
GREY = (90, 90, 90)
RULE = (180, 175, 160)
PANEL = (255, 255, 255)


def font(name, size):
    for p in ("/usr/share/fonts/truetype/dejavu/%s.ttf" % name,
              "/usr/share/fonts/%s.ttf" % name):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def serif_b(s):
    return font("DejaVuSerif-Bold", s)


def sans_b(s):
    return font("DejaVuSans-Bold", s)


def sans(s):
    return font("DejaVuSans", s)


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, color, max_w, leading=None):
    lh = leading or int(fnt.size * 1.28)
    for ln in wrap(d, text, fnt, max_w):
        d.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y


def star(d, cx, cy, r, color):
    pts = []
    for i in range(8):
        ang = i * 3.14159 / 4 - 3.14159 / 2
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * __import__("math").cos(ang),
                    cy + rr * __import__("math").sin(ang)))
    d.polygon(pts, fill=color)


def flame(d, x, y, s, color):
    d.polygon([(x, y - s), (x + s * 0.7, y - s * 0.1), (x + s * 0.4, y + s * 0.5),
               (x - s * 0.4, y + s * 0.5), (x - s * 0.7, y - s * 0.1)], fill=color)


def icon_derrick(d, x, y):
    d.line([(x + 10, y + 90), (x + 45, y + 10)], fill=INK, width=5)
    d.line([(x + 80, y + 90), (x + 45, y + 10)], fill=INK, width=5)
    d.line([(x + 22, y + 62), (x + 68, y + 62)], fill=INK, width=4)
    d.line([(x + 32, y + 38), (x + 58, y + 38)], fill=INK, width=4)
    d.line([(x + 10, y + 90), (x + 80, y + 90)], fill=INK, width=5)
    flame(d, x + 45, y + 8, 16, (234, 88, 12))


def icon_skyline(d, x, y):
    for bx, bw, bh in ((8, 22, 55), (36, 26, 80), (68, 20, 45)):
        d.rectangle([x + bx, y + 90 - bh, x + bx + bw, y + 90], fill=(120, 125, 140))
    star(d, x + 48, y + 14, 16, (234, 179, 8))


def icon_truck(d, x, y):
    d.rectangle([x + 8, y + 45, x + 58, y + 80], fill=(120, 125, 140))
    d.rectangle([x + 58, y + 55, x + 82, y + 80], fill=BLUE)
    d.ellipse([x + 18, y + 78, x + 34, y + 94], fill=INK)
    d.ellipse([x + 62, y + 78, x + 78, y + 94], fill=INK)
    flame(d, x + 32, y + 38, 15, (234, 88, 12))


def icon_virus(d, x, y):
    cx, cy = x + 45, y + 50
    for i in range(8):
        ang = i * 3.14159 / 4
        dx, dy = 26 * __import__("math").cos(ang), 26 * __import__("math").sin(ang)
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=RED, width=4)
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=RED)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 255, 255))


def icon_satellite(d, x, y):
    d.ellipse([x + 5, y + 5, x + 85, y + 95], outline=(150, 150, 160), width=3)
    d.rectangle([x + 30, y + 38, x + 60, y + 58], fill=BLUE)
    d.rectangle([x + 8, y + 42, x + 28, y + 54], fill=(120, 125, 140))
    d.rectangle([x + 62, y + 42, x + 82, y + 54], fill=(120, 125, 140))
    star(d, x + 72, y + 20, 9, (234, 179, 8))


def icon_eu(d, x, y):
    cx, cy = x + 45, y + 50
    d.ellipse([cx - 38, cy - 38, cx + 38, cy + 38], fill=BLUE)
    for i in range(12):
        ang = i * 3.14159 / 6 - 3.14159 / 2
        sx, sy = cx + 27 * __import__("math").cos(ang), cy + 27 * __import__("math").sin(ang)
        star(d, sx, sy, 4, (234, 179, 8))
    d.text((cx - 11, cy - 14), "€", font=sans_b(26), fill=(255, 255, 255))


def panel(d, x, y, w, h, kicker, headline, deck, icon):
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=RULE, width=2)
    d.text((x + 128, y + 12), kicker, font=sans_b(15), fill=RED)
    icon(d, x + 14, y + 26)
    para(d, x + 128, y + 34, headline, sans_b(21), INK, w - 144, 26)
    para(d, x + 128, y + 92, deck, sans(16), GREY, w - 144, 21)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 118], fill=INK)
    d.rectangle([0, 118, W, 124], fill=RED)
    title = "THE WORLD"
    tw = d.textlength(title, font=serif_b(62))
    d.text(((W - tw) / 2, 10), title, font=serif_b(62), fill=(255, 255, 255))
    date = "THURSDAY  ·  26 NOVEMBER 2026"
    dw = d.textlength(date, font=sans_b(20))
    d.text(((W - dw) / 2, 82), date, font=sans_b(20), fill=(255, 255, 255))

    # Lead story
    d.text((28, 140), "TRADE WAR", font=sans_b(18), fill=RED)
    y = para(d, 28, 166, "TRUMP'S NEW TARIFFS HIT 14 NATIONS",
             serif_b(42), INK, 600, 50)
    y = para(d, 28, y + 12,
             "Washington proposes 15–35% duties on the EU, China, India and "
             "more — partners vow retaliation as markets wobble.",
             sans(20), (40, 40, 40), 600, 27)
    para(d, 28, y + 14,
         "The USTR plan targets excess factory output; the levies are "
         "proposed, not yet in force.",
         sans(16), GREY, 600, 22)

    # Tariff chart panel
    cx0, cy0, cw, ch = 660, 140, 336, 330
    d.rectangle([cx0, cy0, cx0 + cw, cy0 + ch], fill=PANEL, outline=RULE, width=2)
    d.text((cx0 + 16, cy0 + 12), "TARIFFS PROPOSED", font=sans_b(16), fill=INK)
    rows = [("Vietnam", 35), ("India", 25), ("China", 20), ("EU", 15)]
    yy = cy0 + 52
    for name, val in rows:
        d.text((cx0 + 16, yy), name, font=sans_b(17), fill=INK)
        d.text((cx0 + cw - 62, yy), "%d%%" % val, font=sans_b(17), fill=RED)
        d.rectangle([cx0 + 16, yy + 28, cx0 + 16 + val * 6.4, yy + 48],
                    fill=RED if val == 35 else BLUE)
        yy += 66
    d.text((cx0 + 16, cy0 + ch - 26), "Proposed rates; not yet in force.",
           font=sans(13), fill=GREY)

    # Divider
    d.line([(24, 486), (1000, 486)], fill=RULE, width=2)

    # Grid of six stories
    pw, ph, gap = 480, 148, 16
    stories = [
        ("GULF", "HOUTHIS STRIKE SAUDI REFINERY",
         "Ras Tanura hit; missiles aimed at Riyadh intercepted.", icon_derrick),
        ("UKRAINE", "KYIV HIT; UKRAINE STRIKES BACK",
         "Ballistic missiles wound 7 in Kyiv; Ukraine hits Russian refineries.", icon_skyline),
        ("CAIRO", "TANKER FIRE KILLS 31",
         "Fuel truck overturns on Cairo's Ring Road; 21 hurt.", icon_truck),
        ("HEALTH", "EBOLA PASSES 12,000 IN CONGO",
         "Worst outbreak on record; 5,904 dead.", icon_virus),
        ("SPACE", "FCC CLEARS 1M SPACEX SATELLITES",
         "Orbital data-centre constellation approved.", icon_satellite),
        ("EUROPE", "EU LEADERS HAGGLE OVER €2TN BUDGET",
         "Brussels debates long-term budget and Ukraine aid.", icon_eu),
    ]
    for i, (kick, head, deck, ic) in enumerate(stories):
        x = 24 + (i % 2) * (pw + gap)
        y = 500 + (i // 2) * (ph + 12)
        panel(d, x, y, pw, ph, kick, head, deck, ic)

    # Footer
    para(d, 24, 982,
         "ALSO TODAY: 100th Macy's Thanksgiving parade marches · RAM prices "
         "triple on chip shortage · N. Korea signals nuclear expansion · "
         "Gold at 15-month low",
         sans(15), GREY, 976, 20)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
