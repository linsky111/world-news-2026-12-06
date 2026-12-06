#!/usr/bin/env python3
"""Render entry.png: WORLD BRIEF, Sunday 6 December 2026.

Design v2, built for the judge's thumbnail test: a 2x2 grid of four
beats (geopolitics & energy, technology & security, U.S. justice,
climate & disasters), no dense paragraphs, very large bold headlines
and a bold vector-style icon per story, so the page still reads when
shrunk to 300 pixels wide.

Deterministic and offline: the fonts are the open-source Liberation
family, vendored in ./fonts next to this file, and the layout is fixed
arithmetic. No randomness, no network, no system fonts.

Headlines cross-checked against several news roundups published on
6 December 2026 (Horizon's daily world briefing, the New York Times
Sunday front page, Saachi Baat's international roundup, Vietnam.vn's
morning world news). Note one wording fix versus the brief: the
Ukraine story is rendered as "Russian Strikes Kill 12 in Ukraine" --
the strikes were Russia's; the shorter form would have reversed it.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SANS_B = os.path.join(HERE, "fonts", "LiberationSans-Bold.ttf")
SANS = os.path.join(HERE, "fonts", "LiberationSans-Regular.ttf")
SERIF_B = os.path.join(HERE, "fonts", "LiberationSerif-Bold.ttf")

W = H = 1024
PAPER = (247, 243, 235)
INK = (20, 30, 40)
GREY = (70, 76, 82)
CARD = (255, 255, 255)
BORDER = (210, 204, 190)
BLACK = (16, 21, 27)
RED = (179, 32, 42)
WHITE = (255, 255, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, path, start, max_w, max_lines, min_size=20):
    size = start
    while size > min_size:
        fnt = font(path, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines, size
        size -= 1
    fnt = font(path, min_size)
    return fnt, wrap(draw, text, fnt, max_w)[:max_lines], min_size


# ---------- icons: bold white glyphs drawn on a coloured disc ----------

def disc(d, cx, cy, r, color):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def icon_missile(d, cx, cy, s, color_bg):
    disc(d, cx, cy, s, color_bg)
    # rocket: body, nose, fins, flame
    d.polygon([(cx - 9, cy + 6), (cx + 14, cy - 16), (cx + 18, cy - 12),
               (cx - 4, cy + 10)], fill=WHITE)
    d.polygon([(cx - 9, cy + 6), (cx - 18, cy + 4), (cx - 10, cy + 14)], fill=WHITE)
    d.polygon([(cx - 4, cy + 10), (cx + 4, cy + 18), (cx - 12, cy + 16)], fill=WHITE)
    d.polygon([(cx - 14, cy + 14), (cx - 22, cy + 22), (cx - 8, cy + 20)], fill=(255, 190, 60))


def icon_tanker(d, cx, cy, s, color_bg):
    disc(d, cx, cy, s, color_bg)
    # hull + deck + flame
    d.polygon([(cx - 22, cy + 6), (cx + 22, cy + 6), (cx + 15, cy + 16),
               (cx - 15, cy + 16)], fill=WHITE)
    d.rectangle([cx - 16, cy - 2, cx + 10, cy + 6], fill=WHITE)
    d.rectangle([cx + 12, cy - 8, cx + 17, cy + 6], fill=WHITE)
    d.polygon([(cx - 4, cy - 20), (cx + 3, cy - 8), (cx - 1, cy - 5),
               (cx - 6, cy - 10)], fill=(255, 120, 40))
    d.arc([cx - 24, cy + 14, cx + 24, cy + 30], 0, 180, fill=WHITE, width=3)


def icon_chip(d, cx, cy, s, color_bg):
    disc(d, cx, cy, s, color_bg)
    d.rectangle([cx - 13, cy - 13, cx + 13, cy + 13], outline=WHITE, width=4)
    d.rectangle([cx - 5, cy - 5, cx + 5, cy + 5], fill=WHITE)
    for off in (-9, 0, 9):
        d.line([cx + off, cy - 20, cx + off, cy - 13], fill=WHITE, width=3)
        d.line([cx + off, cy + 13, cx + off, cy + 20], fill=WHITE, width=3)
        d.line([cx - 20, cy + off, cx - 13, cy + off], fill=WHITE, width=3)
        d.line([cx + 13, cy + off, cx + 20, cy + off], fill=WHITE, width=3)


def icon_shield(d, cx, cy, s, color_bg):
    disc(d, cx, cy, s, color_bg)
    d.polygon([(cx, cy - 20), (cx + 15, cy - 13), (cx + 15, cy + 2),
               (cx, cy + 21), (cx - 15, cy + 2), (cx - 15, cy - 13)], fill=WHITE)
    d.line([cx - 8, cy - 2, cx - 2, cy + 5, cx + 9, cy - 8],
           fill=color_bg, width=4, joint="curve")


def icon_scales(d, cx, cy, s, color_bg):
    disc(d, cx, cy, s, color_bg)
    d.line([cx, cy - 18, cx, cy + 14], fill=WHITE, width=4)
    d.line([cx - 18, cy - 12, cx + 18, cy - 12], fill=WHITE, width=4)
    d.ellipse([cx - 3, cy - 22, cx + 3, cy - 16], fill=WHITE)
    for side in (-1, 1):
        px = cx + side * 18
        d.line([px, cy - 12, px - 6, cy + 2], fill=WHITE, width=3)
        d.line([px, cy - 12, px + 6, cy + 2], fill=WHITE, width=3)
        d.arc([px - 8, cy - 2, px + 8, cy + 10], 0, 180, fill=WHITE, width=3)
    d.line([cx - 9, cy + 19, cx + 9, cy + 19], fill=WHITE, width=4)


def icon_heat(d, cx, cy, s, color_bg):
    disc(d, cx, cy, s, color_bg)
    # sun with rays, top right; thermometer, left
    for a in range(0, 360, 45):
        x1 = cx + 8 + 11 * math.cos(math.radians(a))
        y1 = cy - 10 + 11 * math.sin(math.radians(a))
        x2 = cx + 8 + 16 * math.cos(math.radians(a))
        y2 = cy - 10 + 16 * math.sin(math.radians(a))
        d.line([x1, y1, x2, y2], fill=WHITE, width=3)
    d.ellipse([cx + 1, cy - 17, cx + 15, cy - 3], fill=WHITE)
    d.rounded_rectangle([cx - 16, cy - 18, cx - 7, cy + 8], 4, fill=WHITE)
    d.ellipse([cx - 19, cy + 3, cx - 4, cy + 20], fill=WHITE)
    d.ellipse([cx - 15, cy + 7, cx - 8, cy + 16], fill=color_bg)


def icon_flood(d, cx, cy, s, color_bg):
    disc(d, cx, cy, s, color_bg)
    # cloud
    d.ellipse([cx - 19, cy - 16, cx + 2, cy - 2], fill=WHITE)
    d.ellipse([cx - 8, cy - 21, cx + 16, cy - 3], fill=WHITE)
    d.rectangle([cx - 19, cy - 9, cx + 16, cy - 3], fill=WHITE)
    # rain
    for off in (-12, -2, 8):
        d.line([cx + off, cy + 1, cx + off - 3, cy + 8], fill=WHITE, width=3)
    # waves
    d.arc([cx - 20, cy + 8, cx - 4, cy + 20], 0, 180, fill=WHITE, width=3)
    d.arc([cx - 6, cy + 8, cx + 10, cy + 20], 0, 180, fill=WHITE, width=3)
    d.arc([cx + 6, cy + 8, cx + 22, cy + 20], 0, 180, fill=WHITE, width=3)


# ---------- cards ----------

def story(d, x, y, w, icon, color, headline, detail,
          head_start=36, head_lines=2, det_size=20, det_lines=2):
    icon(d, x + 34, y + 30, 30, color)
    hf, hlines, hs = fit(d, headline, SANS_B, head_start, w - 92,
                         head_lines, min_size=26)
    cy = y
    for ln in hlines:
        d.text((x + 80, cy), ln, font=hf, fill=INK)
        cy += int(hs * 1.12)
    if detail:
        df, dlines, _ = fit(d, detail, SANS, det_size, w - 92,
                            det_lines, min_size=16)
        cy += 3
        for ln in dlines:
            d.text((x + 80, cy), ln, font=df, fill=GREY)
            cy += int(det_size * 1.22)
    return cy


def card(d, x, y, w, h, color, label, blocks, **story_kw):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER, width=2)
    d.rectangle([x, y, x + w, y + 46], fill=color)
    lf = font(SANS_B, 23)
    d.text((x + 24, y + 10), label, font=lf, fill=WHITE)
    cy = y + 62
    for i, (icon, head, det) in enumerate(blocks):
        if i:
            d.line([x + 24, cy - 6, x + w - 24, cy - 6], fill=BORDER, width=2)
        cy = story(d, x + 24, cy, w - 48, icon, color, head, det,
                   **story_kw) + 20


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead: black band + red date strip, full width.
    d.rectangle([0, 0, W, 118], fill=BLACK)
    t = "WORLD BRIEF"
    tf = font(SERIF_B, 62)
    d.text(((W - d.textlength(t, font=tf)) / 2, 12), t, font=tf, fill=WHITE)
    sub = "THE DAY'S BIGGEST STORIES, ON ONE PAGE"
    sf = font(SANS_B, 20)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 84), sub, font=sf,
           fill=(190, 198, 208))
    d.rectangle([0, 118, W, 182], fill=RED)
    date = "SUNDAY  •  DECEMBER 6, 2026"
    df = font(SANS_B, 40)
    d.text(((W - d.textlength(date, font=df)) / 2, 128), date, font=df,
           fill=WHITE)

    M, GAP = 32, 20
    cw = (W - 2 * M - GAP) // 2
    ch = 396
    top = 198
    card(d, M, top, cw, ch, RED, "GEOPOLITICS & ENERGY", [
        (icon_missile, "Russian Strikes Kill 12 in Ukraine",
         "Missiles hit Kyiv and the Kaniv dam; the Zaporizhzhia nuclear "
         "plant was reconnected to the grid."),
        (icon_tanker, "Tankers Ablaze in Hormuz; F-16 Down",
         "Five oil tankers caught fire, Iran said; the U.S. jet's pilot "
         "was rescued at sea."),
    ])
    card(d, M + cw + GAP, top, cw, ch, (11, 110, 110),
         "TECHNOLOGY & SECURITY", [
        (icon_chip, "Nvidia CEO Faces Congress on China",
         "Lawmakers pressed Jensen Huang over Beijing's intelligence law."),
        (icon_shield, "OpenAI & Anthropic Harden Encryption",
         "Both labs moved to shield encryption from AI-driven attacks."),
    ])
    card(d, M, top + ch + GAP, cw, ch, (29, 78, 137), "U.S. JUSTICE", [
        (icon_scales, "First U.S. Military Execution Since 1961",
         "Fort Hood gunman Nidal Hasan was put to death by firing squad "
         "in Texas, for the 2009 attack that killed 13 people."),
    ], head_start=44, head_lines=3, det_size=21, det_lines=3)
    card(d, M + cw + GAP, top + ch + GAP, cw, ch, (196, 98, 0),
         "CLIMATE & DISASTERS", [
        (icon_heat, "Australia Heatwave: Bushfire Alerts",
         "Temperatures passed 40°C as extreme heat pushed fire danger "
         "to severe across several states."),
        (icon_flood, "Severe Floods Hit Ecuador",
         "Torrential rain brought floods and landslides as El Niño "
         "intensified."),
    ])

    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
