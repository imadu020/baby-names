#!/usr/bin/env python3
"""Generate favicons, PWA icons and the OG image for NameNest (PIL).
Brand colour: hard royal purple #6A1B9A on pure white."""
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


def icon(size):
    img = Image.new("RGB", (size, size), PURPLE)
    d = ImageDraw.Draw(img)
    f = font(int(size * 0.62))
    d.text((size / 2, size / 2), "N", font=f, fill=WHITE, anchor="mm")
    return img


for name, size in [("favicon-16.png", 16), ("favicon-32.png", 32),
                   ("apple-touch-icon.png", 180), ("icon-192.png", 192),
                   ("icon-512.png", 512)]:
    icon(size).save(os.path.join(ROOT, name))

# OG 1200x630
og = Image.new("RGB", (1200, 630), WHITE)
d = ImageDraw.Draw(og)
d.rectangle([0, 0, 1200, 26], fill=PURPLE)
d.rectangle([0, 604, 1200, 630], fill=PURPLE)
d.rounded_rectangle([70, 90, 230, 250], radius=28, fill=PURPLE)
d.text((150, 170), "N", font=font(120), fill=WHITE, anchor="mm")
d.text((270, 130), "NameNest", font=font(74), fill=INK)
d.text((272, 225), "Baby name meanings", font=font(46), fill=PURPLE)
d.text((70, 330), "The meaning, origin and pronunciation of 1,000+ names —", font=font(34), fill=INK)
d.text((70, 380), "real etymology only. No lucky numbers,", font=font(34), fill=INK)
d.text((70, 430), "no numerology, no fortune-telling.", font=font(34), fill=INK)
d.text((70, 520), "baby-names-e4f.pages.dev", font=font(30), fill=PURPLE)
og.save(os.path.join(ROOT, "assets", "og.png"))
print("icons + og.png OK")
