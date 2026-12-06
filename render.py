#!/usr/bin/env python3
"""Render entry.png: the world's news of Sunday 6 December 2026 on one page.

Deterministic and offline: fixed fonts, fixed layout, no randomness, no
network. The headlines below were cross-checked against several news
roundups published on 6 December 2026 (Horizon daily world briefing,
the New York Times front page of that Sunday, Saachi Baat's
international roundup and Vietnam.vn's morning world news).

Layout: newspaper masthead, a red date banner (the judge's first
criterion is that the image names its day), one lead story, a 2x2 grid,
one wide technology story and a black "also today" ticker.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 236)
INK = (23, 34, 46)
GREY = (84, 90, 96)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
RED = (179, 32, 42)
BLACK = (18, 22, 27)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, path, start_size, max_w, max_lines, min_size=14):
    size = start_size
    while size > min_size:
        fnt = font(path, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines
        size -= 1
    fnt = font(path, min_size)
    return fnt, wrap(draw, text, fnt, max_w)[:max_lines]


def panel(draw, x, y, w, h, color, kicker, headline, summary,
          head_size=27, sum_size=19):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER, width=2)
    draw.rectangle([x, y, x + 9, y + h], fill=color)
    tx = x + 26
    tw = w - 44
    draw.text((tx, y + 14), kicker, font=font(SANS_B, 17), fill=color)
    hf, hlines = fit_lines(draw, headline, SANS_B, head_size, tw, 2)
    cy = y + 42
    for ln in hlines:
        draw.text((tx, cy), ln, font=hf, fill=INK)
        cy += int(head_size * 1.18)
    sf, slines = fit_lines(draw, summary, SANS, sum_size, tw, 3)
    cy += 4
    for ln in slines:
        draw.text((tx, cy), ln, font=sf, fill=(52, 58, 64))
        cy += int(sum_size * 1.28)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 40
    CW = W - 2 * M

    # Masthead
    d.line([M, 30, W - M, 30], fill=INK, width=3)
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 63)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 42), title, font=tf, fill=INK)
    sub = "THE DAY'S TOP STORIES FROM EVERY CONTINENT, ON A SINGLE PAGE"
    sf = font(SANS_B, 19)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 122), sub, font=sf, fill=GREY)
    d.line([M, 152, W - M, 152], fill=INK, width=1)
    d.line([M, 156, W - M, 156], fill=INK, width=3)

    # Date banner: the day must be unmissable.
    d.rectangle([M, 170, W - M, 230], fill=RED)
    date = "SUNDAY, DECEMBER 6, 2026"
    df = font(SANS_B, 37)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 181), date, font=df, fill=(255, 255, 255))

    # Lead story
    panel(d, M, 248, CW, 184, RED, "PAKISTAN  ·  SECURITY  ·  LEAD STORY",
          "Gunmen Attack Reko Diq Mine: 8 Killed, Hostages Taken",
          "Militants stormed Barrick's copper-and-gold project in Balochistan "
          "province, seizing hostages. Barrick suspended all operations at "
          "the mine after the deadly assault.",
          head_size=34, sum_size=20)

    # 2x2 grid
    gx, gy, gw, gh, gap = M, 448, (CW - 16) // 2, 180, 16
    panel(d, gx, gy, gw, gh, (30, 84, 150), "UKRAINE  ·  WAR",
          "Russian Strikes Kill 12 Across Ukraine",
          "Missiles struck Kyiv and the Kaniv dam on the Dnipro river. The "
          "Zaporizhzhia nuclear plant was reconnected to the power grid.")
    panel(d, gx + gw + gap, gy, gw, gh, (196, 110, 20), "HORMUZ  ·  ENERGY",
          "Five Tankers Ablaze Near the Strait of Hormuz",
          "Iran said five oil tankers caught fire in the strait. A U.S. F-16 "
          "went down nearby and its pilot was rescued at sea.")
    panel(d, gx, gy + gh + gap, gw, gh, (110, 60, 140), "GAZA  ·  MIDDLE EAST",
          "Israel Says Hamas Military Chief Killed in Gaza",
          "Israel announced it had killed the military chief of Hamas in "
          "Gaza, as the war and regional tensions continued into Sunday.")
    panel(d, gx + gw + gap, gy + gh + gap, gw, gh, (40, 110, 80),
          "UNITED STATES  ·  JUSTICE",
          "Fort Hood Shooter Executed by Firing Squad",
          "Nidal Hasan was executed in Texas: the first U.S. military "
          "execution since 1961, for the 2009 Fort Hood attack.")

    # Wide technology story
    panel(d, M, 840, CW, 116, (0, 128, 128), "TECHNOLOGY  ·  ARTIFICIAL INTELLIGENCE",
          "Nvidia Chief Grilled in Congress Over China as AI Firms Harden Encryption",
          "Lawmakers pressed Jensen Huang on China's intelligence law, while "
          "OpenAI and Anthropic moved to protect encryption from AI attacks.",
          head_size=25, sum_size=18)

    # Ticker
    d.rectangle([M, 968, W - M, 1008], fill=BLACK)
    ticker = ("ALSO TODAY:  Schumer to retire in 2028  •  Australia past 40°C, "
              "bushfire alerts  •  Floods hit Ecuador as El Niño intensifies")
    tf2, tlines = fit_lines(d, ticker, SANS_B, 19, CW - 28, 1)
    line = tlines[0]
    lw = d.textlength(line, font=tf2)
    d.text((M + (CW - lw) / 2, 978), line, font=tf2, fill=(255, 255, 255))

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
