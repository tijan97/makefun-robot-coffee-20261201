#!/usr/bin/env python3
"""Draw the Tiny Robot Coffee Buddy: a cute tiny robot holding a steaming
cup of coffee. Flat vector style, warm cozy palette, 1024x1024 PNG.
Drawn at 2x (2048) and downscaled for smooth anti-aliased edges.
"""
import math
from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor
W = 1024 * S
H = 1024 * S
OUT = "entry.png"

# ---- palette (warm, cozy) ----
BG_TOP = (255, 243, 222)
BG_BOT = (255, 224, 186)
GLOW = (255, 214, 150)
BODY = (255, 250, 240)      # cream robot shell
BODY_SHADE = (238, 214, 185)
BODY_EDGE = (214, 164, 120)
TEAL = (94, 180, 168)
TEAL_DARK = (63, 141, 130)
CORAL = (255, 122, 89)
CORAL_DARK = (224, 86, 58)
COFFEE = (111, 66, 38)
COFFEE_LIGHT = (150, 98, 58)
CUP = (255, 248, 236)
CUP_SHADE = (233, 205, 176)
INK = (74, 52, 40)
EYE = (58, 44, 36)
BLUSH = (255, 150, 130)
GOLD = (255, 196, 66)
STEAM = (255, 255, 255)
FLOOR = (243, 205, 158)

img = Image.new("RGB", (W, H), BG_TOP)
d = ImageDraw.Draw(img, "RGBA")

# ---- background: vertical gradient + soft radial glow ----
for y in range(H):
    t = y / H
    r = int(BG_TOP[0] + (BG_BOT[0] - BG_TOP[0]) * t)
    g = int(BG_TOP[1] + (BG_BOT[1] - BG_TOP[1]) * t)
    b = int(BG_TOP[2] + (BG_BOT[2] - BG_TOP[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([W * 0.12, H * 0.10, W * 0.88, H * 0.86], fill=GLOW + (70,))
glow = glow.filter(ImageFilter.GaussianBlur(120 * S))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# ---- faint decorative dots / sparkles ----
for (fx, fy, fr) in [(0.12, 0.22, 10), (0.86, 0.18, 8), (0.90, 0.62, 10),
                     (0.08, 0.68, 9), (0.80, 0.86, 8), (0.16, 0.88, 7)]:
    d.ellipse([fx * W - fr * S, fy * H - fr * S, fx * W + fr * S, fy * H + fr * S],
              fill=(255, 190, 120, 110))
# tiny plus sparkles
for (fx, fy, fr) in [(0.20, 0.12, 12), (0.76, 0.10, 10), (0.93, 0.42, 11)]:
    cx, cy = fx * W, fy * H
    d.line([(cx - fr * S, cy), (cx + fr * S, cy)], fill=(255, 176, 92, 150), width=4 * S)
    d.line([(cx, cy - fr * S), (cx, cy + fr * S)], fill=(255, 176, 92, 150), width=4 * S)

# ---- floor shadow / rug ----
d.ellipse([W * 0.20, H * 0.815, W * 0.80, H * 0.885], fill=(226, 178, 128, 160))
d.ellipse([W * 0.28, H * 0.825, W * 0.72, H * 0.875], fill=(214, 162, 110, 200))

def rr(box, radius, **kw):
    d.rounded_rectangle(box, radius=radius * S, **kw)

# ================= ROBOT =================
# Robot centered ~ (0.5W, 0.55H). Body is a rounded capsule.
body_x0, body_y0 = 0.30 * W, 0.40 * H
body_x1, body_y1 = 0.70 * W, 0.82 * H
cx = (body_x0 + body_x1) / 2

# ---- legs / feet ----
for fx in (0.385, 0.565):
    d.rounded_rectangle([fx * W, 0.795 * H, (fx + 0.05) * W, 0.845 * H],
                        radius=14 * S, fill=TEAL_DARK)
d.rounded_rectangle([0.365 * W, 0.815 * H, 0.465 * W, 0.855 * H],
                    radius=16 * S, fill=TEAL)
d.rounded_rectangle([0.535 * W, 0.815 * H, 0.635 * W, 0.855 * H],
                    radius=16 * S, fill=TEAL)
# foot shine
d.ellipse([0.375 * W, 0.822 * H, 0.405 * W, 0.835 * H], fill=(255, 255, 255, 120))
d.ellipse([0.545 * W, 0.822 * H, 0.575 * W, 0.835 * H], fill=(255, 255, 255, 120))

# ---- left arm (robot's right side, waving) ----
# upper arm from shoulder down-out, small three-finger hand waving
d.line([(0.315 * W, 0.52 * H), (0.235 * W, 0.44 * H)], fill=TEAL, width=34 * S)
d.line([(0.235 * W, 0.44 * H), (0.215 * W, 0.38 * H)], fill=TEAL, width=30 * S)
# waving hand: rounded mitt
d.ellipse([0.185 * W, 0.315 * H, 0.255 * W, 0.385 * H], fill=BODY)
d.ellipse([0.185 * W, 0.315 * H, 0.255 * W, 0.385 * H], outline=BODY_EDGE, width=5 * S)
# fingers (rounded, slightly wider so they read as a waving hand)
for i, fx in enumerate((0.194, 0.214, 0.234)):
    d.rounded_rectangle([fx * W, (0.283 - i * 0.004) * H, (fx + 0.018) * W, 0.325 * H],
                        radius=9 * S, fill=BODY, outline=BODY_EDGE, width=4 * S)
# thumb on the inner side of the waving hand
d.rounded_rectangle([0.182 * W, 0.330 * H, 0.200 * W, 0.362 * H],
                    radius=8 * S, fill=BODY, outline=BODY_EDGE, width=4 * S)

# ---- body shell ----
rr([body_x0, body_y0, body_x1, body_y1], 90, fill=BODY, outline=BODY_EDGE, width=7 * S)
# belly panel (soft inset)
rr([0.36 * W, 0.55 * H, 0.64 * W, 0.76 * H], 60, fill=(255, 238, 214))
rr([0.36 * W, 0.55 * H, 0.64 * W, 0.76 * H], 60, outline=(240, 205, 165), width=4 * S)
# belly buttons: three little lights
for i, col in enumerate((CORAL, GOLD, TEAL)):
    bx = (0.44 + i * 0.06) * W
    d.ellipse([bx - 11 * S, 0.585 * H - 11 * S, bx + 11 * S, 0.585 * H + 11 * S],
              fill=col, outline=(255, 255, 255), width=3 * S)
# belly smile arc (below the heart)
d.arc([0.43 * W, 0.695 * H, 0.57 * W, 0.755 * H], start=15, end=165,
      fill=(214, 164, 120), width=6 * S)
# chest heart (above the smile)
d.ellipse([0.470 * W, 0.630 * H, 0.488 * W, 0.648 * H], fill=CORAL)
d.ellipse([0.512 * W, 0.630 * H, 0.530 * W, 0.648 * H], fill=CORAL)
d.polygon([(0.468 * W, 0.641 * H), (0.532 * W, 0.641 * H), (0.50 * W, 0.672 * H)],
          fill=CORAL)

# ---- head ----
head_x0, head_y0 = 0.315 * W, 0.155 * H
head_x1, head_y1 = 0.685 * W, 0.445 * H
rr([head_x0, head_y0, head_x1, head_y1], 85, fill=BODY, outline=BODY_EDGE, width=7 * S)
# head top shading band (soft, subtle)
d.rounded_rectangle([head_x0 + 8 * S, head_y0 + 8 * S, head_x1 - 8 * S, head_y0 + 30 * S],
                    radius=26 * S, fill=(255, 244, 224, 120))
# face screen (soft warm screen)
rr([0.35 * W, 0.205 * H, 0.65 * W, 0.415 * H], 55, fill=(58, 74, 84))
rr([0.35 * W, 0.205 * H, 0.65 * W, 0.415 * H], 55, outline=(30, 42, 50), width=4 * S)
# screen inner glow top
d.rounded_rectangle([0.36 * W, 0.215 * H, 0.64 * W, 0.255 * H], radius=28 * S,
                    fill=(90, 112, 124, 160))

# ---- antenna ----
d.line([(cx, head_y0), (cx, 0.085 * H)], fill=TEAL_DARK, width=12 * S)
d.ellipse([cx - 20 * S, 0.055 * H, cx + 20 * S, 0.095 * H], fill=GOLD)
d.ellipse([cx - 20 * S, 0.055 * H, cx + 20 * S, 0.095 * H], outline=(230, 160, 30), width=5 * S)
d.ellipse([cx - 8 * S, 0.062 * H, cx + 2 * S, 0.072 * H], fill=(255, 255, 255, 200))
# antenna glow
glow2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd2 = ImageDraw.Draw(glow2)
gd2.ellipse([cx - 55 * S, 0.02 * H, cx + 55 * S, 0.13 * H], fill=(255, 210, 90, 90))
glow2 = glow2.filter(ImageFilter.GaussianBlur(24 * S))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow2).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# ---- ears / side bolts ----
for ex in (0.30, 0.70):
    d.ellipse([ex * W - 18 * S, 0.28 * H, ex * W + 18 * S, 0.28 * H + 36 * S],
              fill=GOLD, outline=(230, 160, 30), width=5 * S)
    d.ellipse([ex * W - 6 * S, 0.292 * H, ex * W + 6 * S, 0.292 * H + 12 * S],
              fill=(255, 255, 255, 170))

# ---- eyes: big, happy, expressive ----
def eye(ex):
    # white of eye
    d.ellipse([ex - 52 * S, 0.245 * H, ex + 52 * S, 0.345 * H], fill=(255, 255, 255))
    # iris (warm brown)
    d.ellipse([ex - 34 * S, 0.262 * H, ex + 34 * S, 0.330 * H], fill=(110, 72, 44))
    # pupil
    d.ellipse([ex - 20 * S, 0.272 * H, ex + 20 * S, 0.320 * H], fill=EYE)
    # highlights
    d.ellipse([ex - 26 * S, 0.258 * H, ex - 6 * S, 0.278 * H], fill=(255, 255, 255))
    d.ellipse([ex + 10 * S, 0.292 * H, ex + 22 * S, 0.304 * H], fill=(255, 255, 255, 220))
    # happy upper lid arc
    d.arc([ex - 52 * S, 0.245 * H, ex + 52 * S, 0.345 * H], start=200, end=340,
          fill=(40, 30, 24), width=7 * S)

eye(0.425 * W)
eye(0.575 * W)

# ---- blush cheeks ----
for bx in (0.385, 0.615):
    d.ellipse([bx * W - 26 * S, 0.355 * H, bx * W + 26 * S, 0.375 * H], fill=(255, 140, 120, 200))

# ---- smile ----
d.arc([0.455 * W, 0.315 * H, 0.545 * W, 0.375 * H], start=10, end=170,
      fill=(255, 255, 255), width=8 * S)

# ================= COFFEE CUP (held up by right arm) =================
# Right arm reaches up from body right side to the cup at upper right.
d.line([(0.685 * W, 0.50 * H), (0.775 * W, 0.42 * H)], fill=TEAL, width=34 * S)
d.line([(0.775 * W, 0.42 * H), (0.80 * W, 0.345 * H)], fill=TEAL, width=30 * S)
# hand gripping cup
d.ellipse([0.775 * W, 0.315 * H, 0.835 * W, 0.375 * H], fill=BODY)
d.ellipse([0.775 * W, 0.315 * H, 0.835 * W, 0.375 * H], outline=BODY_EDGE, width=5 * S)

cup_x0, cup_y0 = 0.70 * W, 0.185 * H
cup_x1, cup_y1 = 0.88 * W, 0.335 * H
cup_cx = (cup_x0 + cup_x1) / 2

# steam curls
for sx, phase in ((0.745, 0.0), (0.79, 1.1), (0.835, 2.2)):
    pts = []
    for i in range(41):
        t = i / 40
        y = (0.175 - t * 0.105) * H
        x = sx * W + math.sin(t * math.pi * 2.2 + phase) * 10 * S
        pts.append((x, y))
    d.line(pts, fill=(255, 255, 255, 235), width=9 * S, joint="curve")

# cup handle (right side): C-loop whose ends touch the cup edge
d.arc([0.828 * W, 0.222 * H, 0.898 * W, 0.308 * H], start=300, end=60,
      fill=CORAL_DARK, width=15 * S)
# small connector tabs so the handle visibly joins the cup
d.ellipse([0.868 * W, 0.232 * H, 0.884 * W, 0.248 * H], fill=CORAL_DARK)
d.ellipse([0.868 * W, 0.282 * H, 0.884 * W, 0.298 * H], fill=CORAL_DARK)
# cup body
rr([cup_x0, cup_y0, cup_x1, cup_y1], 30, fill=CUP, outline=(224, 178, 138), width=6 * S)
# cup band
d.rounded_rectangle([cup_x0, 0.255 * H, cup_x1, 0.295 * H], radius=14 * S, fill=CORAL)
d.rounded_rectangle([cup_x0, 0.255 * H, cup_x1, 0.295 * H], radius=14 * S,
                    outline=CORAL_DARK, width=3 * S)
# coffee surface
d.ellipse([cup_x0 + 10 * S, cup_y0 - 4 * S, cup_x1 - 10 * S, cup_y0 + 22 * S],
          fill=COFFEE)
d.ellipse([cup_x0 + 22 * S, cup_y0 + 2 * S, cup_x1 - 34 * S, cup_y0 + 16 * S],
          fill=COFFEE_LIGHT)
# heart latte art (a touch bigger so it reads at icon size)
hx, hy = cup_cx, cup_y0 + 9 * S
d.ellipse([hx - 17 * S, hy - 7 * S, hx - 2 * S, hy + 7 * S], fill=(245, 222, 190))
d.ellipse([hx + 2 * S, hy - 7 * S, hx + 17 * S, hy + 7 * S], fill=(245, 222, 190))
d.polygon([(hx - 17 * S, hy + 2 * S), (hx + 17 * S, hy + 2 * S), (hx, hy + 17 * S)],
          fill=(245, 222, 190))
# cup shine
d.rounded_rectangle([cup_x0 + 12 * S, cup_y0 + 30 * S, cup_x0 + 26 * S, cup_y1 - 18 * S],
                    radius=8 * S, fill=(255, 255, 255, 130))
# saucer under cup
d.ellipse([0.685 * W, 0.325 * H, 0.895 * W, 0.355 * H], fill=(255, 244, 224),
          outline=(224, 178, 138), width=4 * S)

# ---- soft vignette ----
vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.rectangle([0, 0, W, H], outline=(200, 140, 80, 60), width=40 * S)
vig = vig.filter(ImageFilter.GaussianBlur(60 * S))
img = Image.alpha_composite(img.convert("RGBA"), vig).convert("RGB")

img = img.resize((1024, 1024), Image.LANCZOS)
img.save(OUT, optimize=True)
print("saved", OUT, img.size)
