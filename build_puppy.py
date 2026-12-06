#!/usr/bin/env python3
"""Draw the cutest puppy, procedurally, with PIL.

Build-time only: the grader sandbox has no Pillow, so this script runs
here, writes puppy.png, and main.py (stdlib only) ships that PNG.
Draw at 2x and downscale for smooth edges.
"""
import math
import os
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2                      # supersample factor
W = H = 1024 * S
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "puppy.png")

# --- palette ---------------------------------------------------------------
BG_TOP = (255, 227, 194)
BG_BOT = (255, 199, 163)
FUR = (244, 196, 140)      # warm apricot
FUR_DARK = (214, 158, 96)  # ear / patch
FUR_LIGHT = (255, 236, 205)
CREAM = (255, 244, 222)
NOSE = (74, 52, 44)
EYE = (58, 38, 30)
TONGUE = (244, 150, 168)
BLUSH = (255, 170, 165)

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img, "RGBA")

# --- background: vertical gradient + soft bokeh ---------------------------
for y in range(H):
    t = y / (H - 1)
    c = tuple(int(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

rng = random.Random(7)
bokeh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(bokeh)
for _ in range(26):
    r = rng.randint(40, 170) * S // 2
    x = rng.randint(-100, W + 100)
    y = rng.randint(-100, H + 100)
    a = rng.randint(18, 55)
    col = rng.choice([(255, 255, 255), (255, 214, 170), (255, 240, 210)])
    bd.ellipse([x - r, y - r, x + r, y + r], fill=col + (a,))
bokeh = bokeh.filter(ImageFilter.GaussianBlur(18 * S))
img.paste(Image.alpha_composite(img.convert("RGBA"), bokeh).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

CX = W // 2


def ell(cx, cy, rx, ry, fill, outline=None, width=1):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill, outline=outline, width=width)


def rpoly(points, fill):
    d.polygon(points, fill=fill)


# --- floppy ears (behind head): soft rounded drooping shapes --------------
# Draw each ear as a rounded ellipse on its own layer, rotate, paste.
def floppy_ear(mirror):
    # Big padded canvas so the rotation never clips the ear shape.
    layer = Image.new("RGBA", (500 * S, 700 * S), (0, 0, 0, 0))
    el = ImageDraw.Draw(layer)
    el.ellipse([180 * S, 60 * S, 320 * S, 560 * S], fill=FUR_DARK)
    el.ellipse([205 * S, 180 * S, 295 * S, 500 * S], fill=(190, 132, 76))
    layer = layer.rotate(22 if mirror else -22, resample=Image.BICUBIC,
                         expand=False, center=(250 * S, 100 * S))
    return layer

ear_l = floppy_ear(False)
ear_r = floppy_ear(True)
# paste ears via alpha composite at their anchor spots
base = img.convert("RGBA")
base.alpha_composite(ear_l, (CX - 500 * S, 240 * S))
base.alpha_composite(ear_r, (CX, 240 * S))
img = base.convert("RGB")
d = ImageDraw.Draw(img, "RGBA")

# --- head ------------------------------------------------------------------
ell(CX, 540 * S, 330 * S, 300 * S, FUR)                       # skull
ell(CX - 210 * S, 640 * S, 130 * S, 110 * S, FUR)             # left cheek
ell(CX + 210 * S, 640 * S, 130 * S, 110 * S, FUR)             # right cheek
# forehead patch: one soft rounded blob, plus a curved tuft above it
ell(CX, 330 * S, 95 * S, 58 * S, FUR_DARK)
# little curved tuft hairs on top
for dx, bend in [(-38, -1), (0, -1), (38, 1)]:
    x0 = CX + dx * S
    d.arc([x0 - 26 * S, 218 * S, x0 + 26 * S, 300 * S], 200, 340,
          fill=FUR_DARK, width=9 * S)

# --- muzzle ----------------------------------------------------------------
ell(CX, 660 * S, 165 * S, 110 * S, CREAM)                     # muzzle
# nose: soft rounded triangle
d.polygon(
    [(CX - 62 * S, 600 * S), (CX + 62 * S, 600 * S), (CX, 668 * S)],
    fill=NOSE,
)
ell(CX, 606 * S, 62 * S, 26 * S, NOSE)
ell(CX - 22 * S, 596 * S, 14 * S, 8 * S, (120, 95, 85))       # nose shine
# mouth: two curves from nose down, then a smile
d.arc([CX - 90 * S, 640 * S, CX, 760 * S], 20, 160, fill=NOSE, width=8 * S)
d.arc([CX, 640 * S, CX + 90 * S, 760 * S], 20, 160, fill=NOSE, width=8 * S)
# tongue peeking out, slightly to the side
d.rounded_rectangle(
    [CX - 8 * S, 700 * S, CX + 62 * S, 800 * S], radius=30 * S, fill=TONGUE
)
d.line([(CX + 27 * S, 730 * S), (CX + 27 * S, 790 * S)], fill=(214, 110, 130), width=5 * S)

# --- eyes: huge, glossy -----------------------------------------------------
EYE_Y = 470 * S
for ex in (CX - 150 * S, CX + 150 * S):
    ell(ex, EYE_Y, 82 * S, 92 * S, (255, 255, 255))           # white of eye
    ell(ex, EYE_Y + 6 * S, 68 * S, 78 * S, EYE)               # iris/pupil
    ell(ex - 22 * S, EYE_Y - 26 * S, 26 * S, 30 * S, (255, 255, 255))  # big catchlight
    ell(ex + 30 * S, EYE_Y + 30 * S, 11 * S, 13 * S, (255, 255, 255))  # small catchlight
    # upper lash line
    d.arc([ex - 82 * S, EYE_Y - 92 * S, ex + 82 * S, EYE_Y + 92 * S],
          200, 340, fill=(120, 80, 50), width=9 * S)
    # two lashes
    d.line([(ex - 60 * S, EYE_Y - 78 * S), (ex - 84 * S, EYE_Y - 108 * S)],
           fill=(120, 80, 50), width=7 * S)
    d.line([(ex + 60 * S, EYE_Y - 78 * S), (ex + 84 * S, EYE_Y - 108 * S)],
           fill=(120, 80, 50), width=7 * S)

# --- blush ------------------------------------------------------------------
blush = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd2 = ImageDraw.Draw(blush)
for bx in (CX - 250 * S, CX + 250 * S):
    bd2.ellipse([bx - 55 * S, 600 * S, bx + 55 * S, 650 * S], fill=BLUSH + (110,))
blush = blush.filter(ImageFilter.GaussianBlur(12 * S))
img.paste(Image.alpha_composite(img.convert("RGBA"), blush).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# --- tiny paws at the bottom corners ---------------------------------------
for px in (CX - 235 * S, CX + 235 * S):
    ell(px, 1005 * S, 100 * S, 58 * S, FUR_LIGHT)
    ell(px, 1005 * S, 100 * S, 58 * S, None, outline=FUR_DARK, width=6 * S)
    for toe in (-48, 0, 48):
        d.line([(px + toe * S, 975 * S), (px + toe * S, 1005 * S)],
               fill=FUR_DARK, width=5 * S)

# --- collar hugging the chin + name tag --------------------------------------
d.arc([CX - 240 * S, 690 * S, CX + 240 * S, 920 * S], 30, 150,
      fill=(196, 84, 84), width=24 * S)
# round tag hanging from the collar, centred between the paws
tag_cx, tag_cy = CX, 972 * S
d.line([(CX, 912 * S), (tag_cx, tag_cy - 40 * S)], fill=(150, 110, 60), width=6 * S)
ell(tag_cx, tag_cy, 42 * S, 42 * S, (255, 214, 130))
ell(tag_cx, tag_cy, 42 * S, 42 * S, None, outline=(190, 140, 60), width=5 * S)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30 * S)
except OSError:
    font = ImageFont.load_default()
d.text((tag_cx, tag_cy), "Milo", font=font, fill=(120, 70, 20), anchor="mm")

# --- downscale, save ---------------------------------------------------------
img = img.resize((1024, 1024), Image.LANCZOS)
img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
