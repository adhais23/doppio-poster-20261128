#!/usr/bin/env python3
"""Render the Doppio poster (1080x1080 PNG) with PIL.

Creative: square poster, cream background so the official Doppio logo
keeps its original colours (#3B2C56 / #F0664A / #F4A47E). Hook headline
about meetings, classes and calls being noted for you. Only the facts
from the bounty rules are used; nothing invented, no MCP-as-free claim.

Logo geometry is the SVG from the rules, scaled 2x:
  circle (42,46) r26 fill #3B2C56; circle (62,58) r22 fill #F0664A;
  the same second circle in #F4A47E clipped to the first circle;
  text "Dop" + orange "p" + "io" in Outfit 700, size 50 -> 100.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1080
CREAM = (243, 238, 233)
INK = (59, 44, 86)
ORANGE = (240, 102, 74)
PEACH = (244, 164, 126)
WHITE = (255, 255, 255)
GREY = (92, 82, 110)


def font(size):
    return ImageFont.truetype(os.path.join(HERE, "Outfit-Bold.ttf"), size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def draw_logo(draw, ox, oy, s=2):
    """Official Doppio logo, unaltered, at scale s from the SVG."""
    # First circle.
    x0, y0 = ox + (42 - 26) * s, oy + (46 - 26) * s
    x1, y1 = ox + (42 + 26) * s, oy + (46 + 26) * s
    draw.ellipse([x0, y0, x1, y1], fill=INK)
    # Second circle, orange.
    a0, a1 = ox + (62 - 22) * s, oy + (58 - 22) * s
    b0, b1 = ox + (62 + 22) * s, oy + (58 + 22) * s
    draw.ellipse([a0, a1, b0, b1], fill=ORANGE)
    # Peach overlap: second circle clipped to the first circle.
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([x0, y0, x1, y1], fill=255)
    layer = Image.new("RGB", (W, H), (0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([a0, a1, b0, b1], fill=PEACH)
    base = draw._image
    base.paste(layer, (0, 0), mask)
    # Wordmark: Dop (ink) + p (orange) + io (ink), Outfit 700.
    f = font(50 * s)
    tx, ty = ox + 100 * s, oy + 68 * s
    draw.text((tx, ty), "Dop", font=f, fill=INK, anchor="ls")
    w1 = text_w(draw, "Dop", f)
    draw.text((tx + w1, ty), "p", font=f, fill=ORANGE, anchor="ls")
    w2 = text_w(draw, "p", f)
    draw.text((tx + w1 + w2, ty), "io", font=f, fill=INK, anchor="ls")


def centred(draw, y, s, f, fill=INK):
    draw.text((W // 2, y), s, font=f, fill=fill, anchor="ma")


def main():
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)

    # Logo, centred: SVG is 330 wide -> 660 at 2x, so ox = (1080-660)//2.
    draw_logo(draw, 210, 64)

    # Headline.
    centred(draw, 330, "Meetings, classes & calls,", font(64))
    centred(draw, 410, "noted for you.", font(64), fill=ORANGE)

    # Subhead: the core promise, facts only.
    centred(draw, 520, "AI note taker in 60+ languages,", font(38))
    centred(draw, 568, "even mid-sentence. Bangla + English.", font(38))

    # Feature card.
    draw.rounded_rectangle([90, 640, 990, 880], radius=28, fill=WHITE)
    feats = [
        ("No bot joins.", "Nothing to invite to the call."),
        ("Audio never kept.", "Transcribed live, never stored."),
        ("Summary + action items.", "Ready right after the meeting."),
        ("Speaker labels & Ask Doppio.", "Timestamped answers."),
    ]
    y = 668
    for title, desc in feats:
        draw.ellipse([122, y + 8, 142, y + 28], fill=ORANGE)
        draw.text((160, y), title, font=font(32), fill=INK, anchor="la")
        tw = text_w(draw, title, font(32))
        draw.text((160 + tw + 12, y + 4), desc, font=font(26), fill=GREY, anchor="la")
        y += 52

    # Bottom band: free tier + where to try it.
    draw.rounded_rectangle([90, 910, 990, 1010], radius=28, fill=INK)
    centred(draw, 928, "Free: 2 hours a month, no card.", font(34), fill=CREAM)
    centred(draw, 974, "Try free: heydoppio.com  ·  @heydoppio", font(30), fill=PEACH)

    out = os.path.join(HERE, "poster.png")
    img.save(out, "PNG", optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
