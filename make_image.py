#!/usr/bin/env python3
"""Draw entry.png: 'Thursday 3 December 2026 - the world in one day'.

Flat vector-style newspaper front page, 1024x1024 PNG, drawn with Pillow
(stdlib + Pillow, local run only). Deterministic: no time, no randomness,
no network. Six verified stories reported on 3 December 2026.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
NAVY = (20, 33, 61)
GOLD = (233, 196, 106)
INK = (30, 30, 30)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit pixel width, using PIL text measurement."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def panel(draw, x, y, w, h, kicker, accent, title, caption, scene):
    # card
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=WHITE, outline=NAVY, width=2)
    # kicker strip
    draw.rectangle([x + 2, y + 2, x + w - 3, y + 31], fill=accent)
    draw.text((x + 14, y + 7), kicker, font=font(BOLD, 17), fill=WHITE)
    # illustration
    ix, iy, iw, ih = x + 2, y + 32, w - 4, 108
    scene(draw, ix, iy, iw, ih)
    # title
    draw.text((x + 14, y + 148), title, font=font(BOLD, 25), fill=NAVY)
    # caption, up to 2 lines
    lines = wrap(draw, caption, font(REG, 19), w - 28)[:2]
    cy = y + 182
    for ln in lines:
        draw.text((x + 14, cy), ln, font=font(REG, 19), fill=INK)
        cy += 24


# ---- flat illustration scenes (each draws inside ix,iy,iw,ih) ----

def scene_train(d, ix, iy, iw, ih):
    sky = (178, 216, 222)
    d.rectangle([ix, iy, ix + iw - 1, iy + ih - 1], fill=sky)
    # sun
    d.ellipse([ix + iw - 70, iy + 8, ix + iw - 30, iy + 48], fill=(240, 200, 90))
    # skyline
    d.rectangle([ix + 10, iy + 30, ix + 60, iy + 78], fill=(120, 130, 145))
    d.rectangle([ix + 70, iy + 45, ix + 110, iy + 78], fill=(100, 112, 128))
    d.rectangle([ix + 120, iy + 20, ix + 150, iy + 78], fill=(120, 130, 145))
    # ground + track
    d.rectangle([ix, iy + 78, ix + iw - 1, iy + ih - 1], fill=(90, 110, 80))
    d.rectangle([ix, iy + 88, ix + iw - 1, iy + 94], fill=(70, 70, 70))
    # green armoured train
    d.rectangle([ix + 130, iy + 52, ix + iw - 30, iy + 88], fill=(34, 120, 60))
    d.rectangle([ix + 130, iy + 52, ix + iw - 30, iy + 60], fill=(46, 140, 74))
    for wx in range(ix + 145, ix + iw - 45, 34):
        d.rectangle([wx, iy + 63, wx + 22, iy + 80], fill=(210, 235, 245))
    d.rectangle([ix + iw - 30, iy + 58, ix + iw - 14, iy + 88], fill=(24, 90, 46))
    # wheels
    for wx in (ix + 160, ix + 230, ix + 300, ix + iw - 60):
        d.ellipse([wx, iy + 86, wx + 12, iy + 98], fill=(40, 40, 40))
    # red flag on top
    d.rectangle([ix + 200, iy + 30, ix + 203, iy + 52], fill=(90, 30, 30))
    d.polygon([(ix + 203, iy + 30), (ix + 235, iy + 36), (ix + 203, iy + 42)], fill=(200, 40, 40))


def scene_talks(d, ix, iy, iw, ih):
    d.rectangle([ix, iy, ix + iw - 1, iy + ih - 1], fill=(222, 235, 228))
    # table
    d.rectangle([ix + 90, iy + 66, ix + iw - 90, iy + 76], fill=(140, 100, 60))
    d.rectangle([ix + 100, iy + 76, ix + 110, iy + ih - 6], fill=(120, 84, 48))
    d.rectangle([ix + iw - 110, iy + 76, ix + iw - 100, iy + ih - 6], fill=(120, 84, 48))
    # Lebanon flag (left): red-white-red with cedar dot
    d.rectangle([ix + 30, iy + 14, ix + 150, iy + 26], fill=(200, 40, 40))
    d.rectangle([ix + 30, iy + 26, ix + 150, iy + 50], fill=WHITE)
    d.rectangle([ix + 30, iy + 50, ix + 150, iy + 62], fill=(200, 40, 40))
    d.polygon([(ix + 90, iy + 28), (ix + 82, iy + 48), (ix + 98, iy + 48)], fill=(34, 120, 60))
    # Israel flag (right): white with blue stripes + star
    d.rectangle([ix + iw - 150, iy + 14, ix + iw - 30, iy + 26], fill=(40, 90, 180))
    d.rectangle([ix + iw - 150, iy + 26, ix + iw - 30, iy + 50], fill=WHITE)
    d.rectangle([ix + iw - 150, iy + 50, ix + iw - 30, iy + 62], fill=(40, 90, 180))
    cx, cy = ix + iw - 90, iy + 38
    d.polygon([(cx, cy - 9), (cx + 8, cy + 5), (cx - 8, cy + 5)], outline=(40, 90, 180), width=2)
    d.polygon([(cx, cy + 9), (cx + 8, cy - 5), (cx - 8, cy - 5)], outline=(40, 90, 180), width=2)
    # handshake: two sleeves meeting over the table
    d.polygon([(ix + 170, iy + 66), (ix + 215, iy + 44), (ix + 235, iy + 52), (ix + 205, iy + 66)], fill=(200, 40, 40))
    d.polygon([(ix + iw - 170, iy + 66), (ix + iw - 215, iy + 44), (ix + iw - 235, iy + 52), (ix + iw - 205, iy + 66)], fill=(40, 90, 180))
    d.ellipse([ix + iw // 2 - 14, iy + 36, ix + iw // 2 + 14, iy + 60], fill=(240, 205, 170))
    # olive branch
    d.line([ix + iw // 2 - 40, iy + 88, ix + iw // 2 + 40, iy + 88], fill=(34, 120, 60), width=3)
    for ox in range(-36, 40, 18):
        d.ellipse([ix + iw // 2 + ox - 5, iy + 80, ix + iw // 2 + ox + 5, iy + 90], fill=(60, 150, 80))


def scene_capitol(d, ix, iy, iw, ih):
    d.rectangle([ix, iy, ix + iw - 1, iy + ih - 1], fill=(214, 226, 240))
    # capitol dome
    cx = ix + iw // 2 - 130
    d.rectangle([cx, iy + 76, cx + 260, iy + 86], fill=(235, 235, 235))
    d.rectangle([cx + 20, iy + 54, cx + 240, iy + 76], fill=(235, 235, 235))
    d.pieslice([cx + 70, iy + 8, cx + 190, iy + 76], 180, 360, fill=(250, 250, 250))
    d.rectangle([cx + 128, iy + 2, cx + 132, iy + 12], fill=(200, 200, 200))
    for px in range(cx + 30, cx + 235, 26):
        d.rectangle([px, iy + 60, px + 12, iy + 76], fill=(180, 190, 205))
    # columns
    for px in range(cx + 8, cx + 252, 34):
        d.rectangle([px, iy + 86, px + 10, iy + 100], fill=(225, 225, 225))
    d.rectangle([ix, iy + 100, ix + iw - 1, iy + ih - 1], fill=(120, 140, 120))
    # document with FILES stamp
    d.rectangle([ix + iw - 120, iy + 12, ix + iw - 24, iy + 52], fill=WHITE, outline=NAVY, width=2)
    for ly in (20, 28, 36):
        d.line([ix + iw - 110, iy + ly, ix + iw - 34, iy + ly], fill=(120, 120, 120), width=2)
    d.rectangle([ix + iw - 118, iy + 40, ix + iw - 26, iy + 62], outline=(200, 40, 40), width=3)
    d.text((ix + iw - 110, iy + 44), "FILES", font=font(BOLD, 13), fill=(200, 40, 40))


def scene_kyiv(d, ix, iy, iw, ih):
    d.rectangle([ix, iy, ix + iw - 1, iy + ih - 1], fill=(232, 200, 170))
    # smoke columns
    for sx, sh in ((ix + 60, 46), (ix + 300, 58), (ix + 400, 40)):
        d.ellipse([sx, iy + 8, sx + 44, iy + 8 + sh], fill=(120, 120, 120))
        d.ellipse([sx + 8, iy + 2, sx + 36, iy + 20], fill=(140, 140, 140))
    # skyline, one building cracked/damaged
    d.rectangle([ix + 20, iy + 50, ix + 90, iy + ih - 1], fill=(90, 90, 110))
    d.rectangle([ix + 110, iy + 30, ix + 190, iy + ih - 1], fill=(70, 70, 90))
    d.polygon([(ix + 110, iy + 30), (ix + 150, iy + 30), (ix + 130, iy + 52), (ix + 170, iy + 44), (ix + 190, iy + 30)], fill=(60, 60, 78))
    d.rectangle([ix + 210, iy + 58, ix + 290, iy + ih - 1], fill=(100, 100, 120))
    d.rectangle([ix + 310, iy + 40, ix + 390, iy + ih - 1], fill=(80, 80, 100))
    d.rectangle([ix + 410, iy + 62, ix + iw - 20, iy + ih - 1], fill=(95, 95, 115))
    # windows
    for bx in (30, 120, 220, 320, 420):
        for wy in range(iy + 56, iy + ih - 12, 16):
            d.rectangle([ix + bx, wy, ix + bx + 8, wy + 8], fill=(240, 210, 120))
    # warning triangle
    d.polygon([(ix + iw // 2 - 16, iy + 78), (ix + iw // 2 + 16, iy + 78), (ix + iw // 2, iy + 50)], fill=(240, 200, 40), outline=(30, 30, 30))
    d.text((ix + iw // 2 - 3, iy + 60), "!", font=font(BOLD, 14), fill=(30, 30, 30))


def scene_passport(d, ix, iy, iw, ih):
    d.rectangle([ix, iy, ix + iw - 1, iy + ih - 1], fill=(226, 232, 240))
    # passport book
    d.rectangle([ix + 60, iy + 12, ix + 200, iy + 96], fill=(30, 60, 110))
    d.rectangle([ix + 60, iy + 12, ix + 200, iy + 96], outline=GOLD, width=2)
    d.ellipse([ix + 118, iy + 28, ix + 142, iy + 52], fill=GOLD)
    d.text((ix + 96, iy + 60), "PASSPORT", font=font(BOLD, 14), fill=WHITE)
    # second passport behind
    d.rectangle([ix + 210, iy + 22, ix + 330, iy + 96], fill=(90, 30, 60))
    d.text((ix + 232, iy + 52), "VISA", font=font(BOLD, 16), fill=WHITE)
    # big PAUSED stamp, tilted
    stamp = Image.new("RGBA", (200, 64), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rectangle([2, 2, 197, 61], outline=(200, 40, 40, 255), width=4)
    sd.text((14, 14), "PAUSED", font=font(BOLD, 36), fill=(200, 40, 40, 255))
    stamp = stamp.rotate(-12, expand=True, resample=Image.BICUBIC)
    d._image.paste(stamp, (ix + iw - 210, iy + 14), stamp)


def scene_plane(d, ix, iy, iw, ih):
    d.rectangle([ix, iy, ix + iw - 1, iy + ih - 1], fill=(190, 220, 235))
    # sun + clouds
    d.ellipse([ix + 20, iy + 8, ix + 52, iy + 40], fill=(240, 200, 90))
    d.ellipse([ix + 300, iy + 12, ix + 360, iy + 34], fill=WHITE)
    d.ellipse([ix + 330, iy + 6, ix + 390, iy + 28], fill=WHITE)
    # plane (side view)
    px, py = ix + 150, iy + 34
    d.polygon([(px, py), (px + 150, py + 6), (px + 180, py + 12), (px + 150, py + 18), (px, py + 14)], fill=(250, 250, 250))
    d.polygon([(px + 60, py), (px + 80, py - 16), (px + 96, py - 16), (px + 90, py + 2)], fill=(200, 40, 40))
    d.polygon([(px + 140, py + 8), (px + 168, py - 4), (px + 172, py + 2), (px + 150, py + 14)], fill=(200, 40, 40))
    for wx in range(px + 30, px + 130, 22):
        d.ellipse([wx, py + 5, wx + 8, py + 11], fill=(40, 90, 140))
    # ocean + search grid
    d.rectangle([ix, iy + 62, ix + iw - 1, iy + ih - 1], fill=(30, 90, 140))
    for wy in range(iy + 66, iy + ih - 4, 12):
        d.arc([ix + 20, wy, ix + iw - 20, wy + 16], 0, 180, fill=(120, 180, 220), width=2)
    # search grid
    for gx in range(ix + 60, ix + iw - 40, 40):
        d.line([gx, iy + 66, gx, iy + ih - 6], fill=(240, 200, 90), width=1)
    for gy in range(iy + 70, iy + ih - 4, 16):
        d.line([ix + 40, gy, ix + iw - 40, gy], fill=(240, 200, 90), width=1)
    # sonar ping
    cx, cy = ix + iw - 90, iy + 88
    for r in (8, 16, 24):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(240, 200, 90), width=2)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(240, 200, 90))


PANELS = [
    ("ASIA · DIPLOMACY", (192, 57, 43), "KIM HEADS HOME",
     "Kim ends first state visit to China in 44 years; Xi pledges support.", scene_train),
    ("MIDDLE EAST · PEACE TALKS", (14, 124, 123), "LEBANON AND ISRAEL TALK",
     "First direct civilian talks in decades, at the UN base in Naqoura.", scene_talks),
    ("UNITED STATES · POLITICS", (31, 78, 121), "EPSTEIN FILES BILL PASSES",
     "Senate votes unanimously; bill to force release of more files goes to Trump.", scene_capitol),
    ("EUROPE · WAR IN UKRAINE", (139, 30, 30), "RUSSIA POUNDS UKRAINE",
     "Strikes kill 19; German embassy and Kyiv opera house damaged.", scene_kyiv),
    ("UNITED STATES · IMMIGRATION", (91, 44, 111), "US HALTS IMMIGRATION CASES",
     "Green-card and citizenship applications paused for 19 countries.", scene_passport),
    ("ASIA · AVIATION", (36, 113, 163), "MH370 SEARCH TO RESUME",
     "Malaysia says seabed hunt restarts on 30 December with Ocean Infinity.", scene_plane),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # header band
    d.rectangle([0, 0, W - 1, 149], fill=NAVY)
    d.rectangle([0, 146, W - 1, 149], fill=GOLD)
    title = "THURSDAY 3 DECEMBER 2026"
    tf = font(BOLD, 56)
    d.text(((W - d.textlength(title, font=tf)) / 2, 26), title, font=tf, fill=WHITE)
    sub = "T H E   W O R L D   I N   O N E   D A Y"
    sf = font(BOLD, 26)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 100), sub, font=sf, fill=GOLD)
    # grid: 2 cols x 3 rows
    margin, gap = 24, 16
    pw, ph = 480, 246
    for i, (kicker, accent, title, caption, scene) in enumerate(PANELS):
        x = margin + (i % 2) * (pw + gap)
        y = 166 + (i // 2) * (ph + gap)
        panel(d, x, y, pw, ph, kicker, accent, title, caption, scene)
    # footer
    foot = "3 DECEMBER 2026  ·  WORLD NEWS IN ONE IMAGE"
    ff = font(BOLD, 18)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 956), foot, font=ff, fill=GREY)
    # Palette PNG: flat artwork quantizes to 256 colours with no visible change
    # and stays far under the 1 MiB gate (and under the upload arg limit).
    img.quantize(colors=256, method=Image.Quantize.MEDIANCUT,
                 dither=Image.Dither.NONE).save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
