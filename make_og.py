#!/usr/bin/env python3
"""og.png 1200x630 — Lumpia RVA (2x supersample, measured clearances).
Parol-lit night: deep ube purple, glowing faceted lantern star right, cream/mango wordmark left.
Shop identity only — zero builder tokens."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1200, 630
S = 2
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public", "og.png")

GRAPE = (30, 13, 43); GRAPE2 = (49, 22, 66); CREAM = (248, 239, 225)
LANTERN = (243, 195, 88); MANGO = (223, 123, 30); PLUM2 = (124, 82, 163)
CREAM2 = (225, 210, 190)

def font(paths, size):
    bases = ["/System/Library/Fonts/Supplemental/", "/System/Library/Fonts/"]
    for b in bases:
        for n in paths:
            p = b + n
            if os.path.exists(p):
                try: return ImageFont.truetype(p, size)
                except Exception: pass
    return ImageFont.load_default()

geo   = lambda s: font(["Futura.ttc", "Avenir Next Bold.ttf", "AvenirNext-Bold.ttf", "HelveticaNeue-Bold.ttf", "Arial Bold.ttf"], s*S)
serif = lambda s: font(["Georgia Bold Italic.ttf", "Georgia-Bold-Italic.ttf", "Georgia.ttf", "Times New Roman Bold Italic.ttf"], s*S)
sans  = lambda s: font(["Avenir Next Medium.ttf", "AvenirNext-Medium.ttf", "HelveticaNeue.ttc", "Arial.ttf"], s*S)

L = 80                       # left text margin
cx0 = 800                    # parol art box left edge — all text must end left of this
img = Image.new("RGB", (W*S, H*S), GRAPE)
d = ImageDraw.Draw(img, "RGBA")

# night gradient grape -> grape2
for y in range(H*S):
    t = y / (H*S)
    d.line([(0, y), (W*S, y)], fill=(int(GRAPE[0]+(GRAPE2[0]-GRAPE[0])*t),
                                      int(GRAPE[1]+(GRAPE2[1]-GRAPE[1])*t),
                                      int(GRAPE[2]+(GRAPE2[2]-GRAPE[2])*t)))
# lantern glow behind the star
glow = Image.new("RGBA", (W*S, H*S), (0,0,0,0))
gd = ImageDraw.Draw(glow)
gd.ellipse([(975-320)*S, (290-250)*S, (975+320)*S, (290+250)*S], fill=(243,195,88,55))
glow = glow.filter(__import__("PIL.ImageFilter", fromlist=["GaussianBlur"]).GaussianBlur(120*S//2))
img.paste(glow, (0,0), glow)

def P(x, y): return (x*S, y*S)

# ---- parol star (right): faceted 8-point = diamond + square, lit center ----
cx, cy = 975, 290; R = 205; half = 145
# hanging string
d.line([P(cx, 0), P(cx, cy-R)], fill=LANTERN, width=4*S)
d.polygon([P(cx, cy-R), P(cx+R, cy), P(cx, cy+R), P(cx-R, cy)], outline=LANTERN, width=7*S)
d.rectangle([P(cx-half, cy-half), P(cx+half, cy+half)], outline=LANTERN, width=7*S)
d.ellipse([P(cx-42, cy-42), P(cx+42, cy+42)], outline=MANGO, width=6*S)
d.ellipse([P(cx-15, cy-15), P(cx+15, cy+15)], fill=LANTERN)
# small sparkles scattered
def sparkle(x, y, r, col):
    d.polygon([P(x, y-r), P(x+r*0.32, y-r*0.32), P(x+r, y), P(x+r*0.32, y+r*0.32),
               P(x, y+r), P(x-r*0.32, y+r*0.32), P(x-r, y), P(x-r*0.32, y-r*0.32)], fill=col)
sparkle(795, 130, 16, LANTERN); sparkle(1140, 460, 20, MANGO); sparkle(860, 505, 12, PLUM2)

# ---- left text block ----
y = 112
d.text((L*S, y*S), "LUMPIA RVA", font=geo(64), fill=CREAM)
y += 92
d.text((L*S, y*S), "A taste of home in the heart of Richmond.", font=serif(27), fill=LANTERN)
y += 52
d.text((L*S, y*S), "Authentic Filipino dishes, made fresh daily", font=sans(20), fill=CREAM2)
y += 32
d.text((L*S, y*S), "from family recipes.", font=sans(20), fill=CREAM2)
y += 50
d.text((L*S, y*S), "700 E Main St, Richmond, VA 23219  ·  (804) 830-9222", font=sans(17), fill=(198, 180, 160))
y += 30
d.text((L*S, y*S), "Rated 4.8 on Google  ·  Tue–Sat, closed Mon & Sun", font=sans(17), fill=(198, 180, 160))

# width check: all text must end before cx0
for probe, f in [("LUMPIA RVA", geo(64)), ("A taste of home in the heart of Richmond.", serif(27)),
                 ("Authentic Filipino dishes, made fresh daily", sans(20)),
                 ("700 E Main St, Richmond, VA 23219  ·  (804) 830-9222", sans(17))]:
    wpx = d.textlength(probe, font=f) / S
    assert L + wpx < cx0 - 12, f"og text overrun: {probe[:28]} ends at {L+wpx:.0f} >= {cx0}"

# ---- hanging-star band bottom ----
by = 596
d.line([P(0, by-9), P(W, by-9)], fill=PLUM2, width=2*S)
for i, (col, r, x) in enumerate([(LANTERN, 11, 110), (MANGO, 14, 310), (LANTERN, 9, 520), (MANGO, 11, 710), (LANTERN, 13, 910), (MANGO, 9, 1090)]):
    d.line([P(x, by-9), P(x, by-9+r*0.55)], fill=PLUM2, width=2*S)
    sparkle(x, by + r*0.15, r, col)

img = img.resize((W, H), Image.LANCZOS)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT))
