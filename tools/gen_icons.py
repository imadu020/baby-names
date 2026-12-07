#!/usr/bin/env python3
"""Generate the OG image for NameNest (PIL), using the nest-and-egg logo mark.

Brand colour: hard royal purple #6A1B9A on pure white.
The favicon/PWA icon set is NOT made here: it is rendered from logo.svg /
favicon.svg with the fleet logo-programme renderer
(~/workspace/product-hunt-launch/logo-programme/render_icons.py).
Mark geometry mirrors logo.svg (viewBox 64): purple rounded tile, white
bowl band (outer r=20, inner r=10.5, centre y=29) cradling a white egg
(cx=32, cy=23.5, rx=5.6, ry=7). Plain geometry only — no numerology."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PURPLE = (106, 27, 154)
WHITE = (255, 255, 255)
INK = (26, 16, 38)


def font(size, bold=True):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
              else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def draw_mark(d, x, y, s):
    """Draw the nest-and-egg mark tile with top-left (x, y) and side s."""
    k = s / 64.0
    d.rounded_rectangle([x, y, x + s, y + s], radius=14 * k, fill=PURPLE)
    cx, cy = x + 32 * k, y + 29 * k
    r_out, r_in = 20 * k, 10.5 * k
    d.pieslice([cx - r_out, cy - r_out, cx + r_out, cy + r_out], 0, 180, fill=WHITE)
    d.pieslice([cx - r_in, cy - r_in, cx + r_in, cy + r_in], 0, 180, fill=PURPLE)
    ex, ey, erx, ery = x + 32 * k, y + 23.5 * k, 5.6 * k, 7 * k
    d.ellipse([ex - erx, ey - ery, ex + erx, ey + ery], fill=WHITE)


# OG 1200x630
og = Image.new("RGB", (1200, 630), WHITE)
d = ImageDraw.Draw(og)
d.rectangle([0, 0, 1200, 26], fill=PURPLE)
d.rectangle([0, 604, 1200, 630], fill=PURPLE)
draw_mark(d, 70, 90, 160)
d.text((270, 130), "NameNest", font=font(74), fill=INK)
d.text((272, 225), "Baby name meanings", font=font(46), fill=PURPLE)
d.text((70, 330), "The meaning, origin and pronunciation of 1,000+ names —", font=font(34), fill=INK)
d.text((70, 380), "real etymology only. No lucky numbers,", font=font(34), fill=INK)
d.text((70, 430), "no numerology, no fortune-telling.", font=font(34), fill=INK)
d.text((70, 520), "baby-names-e4f.pages.dev", font=font(30), fill=PURPLE)
og.save(os.path.join(ROOT, "assets", "og.png"))
print("og.png OK")
