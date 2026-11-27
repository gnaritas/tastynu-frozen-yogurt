#!/usr/bin/env python3
"""Share-card art for Tasty Nu Frozen Yogurt — 1200x630 PNG, painted with stdlib-adjacent PIL.
Retro creamery: cream paper, candy stripe top, swirl-cone art on the right.
Hard text-fit + no-overlap asserts (art >= x 838, text right edge <= 782): exits 1 on fail."""
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
CREAM=(251,243,226); INK=(43,29,26); BERRY=(190,58,99); BERRYD=(142,36,71)
MINT=(39,136,106); MINTD=(27,106,79); CARAMEL=(206,129,52); CARAD=(142,90,31)
VANILLA=(246,231,200); PINK=(229,138,168); MINTMID=(147,203,176); CHOCO=(36,22,19)
TEXT_LEFT, TEXT_RIGHT, ART_LEFT = 72, 782, 838
fails = []

def F(size, bold=False):
    cands = (["/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
              "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf"] if bold else
             ["/System/Library/Fonts/Supplemental/Iowan Old Style Roman.ttf",
              "/System/Library/Fonts/Supplemental/Times New Roman.ttf"])
    for c in cands:
        if os.path.exists(c):
            try: return ImageFont.truetype(c, size)
            except OSError: pass
    return ImageFont.load_default()

def SANS(size, bold=False):
    cands = (["/System/Library/Fonts/Supplemental/Futura Bold.ttc", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
              "/System/Library/Fonts/Arial Bold.ttf"] if bold else
             ["/System/Library/Fonts/Supplemental/Futura.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf",
              "/System/Library/Fonts/Arial.ttf"])
    for c in cands:
        if os.path.exists(c):
            try: return ImageFont.truetype(c, size)
            except OSError: pass
    return ImageFont.load_default()

def MONO(size):
    for c in ["/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/Monaco.ttf"]:
        if os.path.exists(c):
            try: return ImageFont.truetype(c, size)
            except OSError: pass
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), CREAM)
d0 = ImageDraw.Draw(img)
ov = Image.new("RGB", (W, H), CREAM)
od = ImageDraw.Draw(ov)
od.rounded_rectangle([856, -120, W, 400], radius=200, fill=(247, 220, 227))
od.rectangle([0, 496, W, H], fill=(244, 232, 209))
img = Image.blend(img, ov, 0.55)
d = ImageDraw.Draw(img)

# candy stripe top bar: alternating berry / mint / caramel blocks with cream gaps
x = 0; cyc = [BERRY, MINT, CARAMEL]
i = 0
while x < W:
    seg = 74
    d.rectangle([x, 0, x + 46, 13], fill=cyc[i % 3])
    x += seg; i += 1
d.rectangle([0, H - 9, W, H], fill=CARAMEL)

LX = TEXT_LEFT

def put_tracked(text, f, x0, y, fill, tracking, label):
    widths = [d.textlength(ch, font=f) for ch in text]
    tw = sum(widths) + tracking * (len(text) - 1)
    if x0 + tw > TEXT_RIGHT: fails.append(f"{label}: right {x0 + tw:.0f} > {TEXT_RIGHT}")
    cx = x0
    for ch, cw in zip(text, widths):
        d.text((cx, y), ch, font=f, fill=fill, anchor="lm")
        cx += cw + tracking

def put(text, f, x0, y, fill, label):
    w = d.textlength(text, font=f)
    if x0 + w > TEXT_RIGHT: fails.append(f"{label}: right {x0 + w:.0f} > {TEXT_RIGHT}")
    d.text((x0, y), text, font=f, fill=fill)
    return w

put_tracked("151 W MAIN ST · WILMINGTON, OHIO", MONO(20), LX, 96, CARAD, 3.5, "kick")

h1 = F(84, True)
t1 = "Tasty Nu"
w1 = d.textlength(t1, font=h1)
if LX + w1 > TEXT_RIGHT: fails.append(f"h1a: right {LX + w1:.0f} > {TEXT_RIGHT}")
d.text((LX, 128), t1, font=h1, fill=INK)

h2f = F(72, True)
t2 = "Frozen Yogurt"
w2 = d.textlength(t2, font=h2f)
if LX + w2 > TEXT_RIGHT: fails.append(f"h1b: right {LX + w2:.0f} > {TEXT_RIGHT}")
d.text((LX, 226), t2, font=h2f, fill=BERRY)

tagf = SANS(25, True)
t3 = "ice cream · waffle cones · shakes"
w3 = d.textlength(t3, font=tagf)
if LX + w3 > TEXT_RIGHT: fails.append(f"tag: right {LX + w3:.0f} > {TEXT_RIGHT}")
d.text((LX, 322), t3, font=tagf, fill=MINTD)

sub = SANS(21, True)
s1 = "10 house-made frozen yogurts  ·  6 homemade ice creams"
s2 = "waffle cones baked in-house  ·  real fruit, no artificial dyes"
w1s, w2s = d.textlength(s1, font=sub), d.textlength(s2, font=sub)
if max(w1s, w2s) > TEXT_RIGHT - LX: fails.append(f"sub: width {max(w1s, w2s):.0f} > {TEXT_RIGHT - LX}")
d.text((LX, 372), s1, font=sub, fill=(INK[0] + 20, INK[1] + 18, INK[2] + 16))
d.text((LX, 408), s2, font=sub, fill=(INK[0] + 30, INK[1] + 26, INK[2] + 24))

# pill: the year-round line
stubf = SANS(19, True)
stxt = "FAMILY-OWNED SINCE 2024  ·  OPEN YEAR-ROUND"
def put_stub(text, f, x0, y, fillbg, fillfg, pad, label):
    tw = d.textlength(text, font=f)
    bb = d.textbbox((x0 + pad, y), text, font=f, anchor="lm")
    box = [x0, bb[1] - 11, x0 + tw + 2 * pad, bb[3] + 11]
    if box[2] > TEXT_RIGHT: fails.append(f"{label}: right {box[2]} > {TEXT_RIGHT}")
    d.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=fillbg)
    d.text((x0 + pad, y), text, font=f, fill=fillfg, anchor="lm")
put_stub(stxt, stubf, LX, 466, MINT, (255, 252, 246), 16, "stub")

foot = SANS(21)
ft = "151 W Main St, Wilmington, OH 45177   ·   "
phone = SANS(21, True)
pt = "(937) 728-7614"
wf = put(ft, foot, LX, 548, (CARAD[0] + 20, CARAD[1] + 12, CARAD[2] + 8), "foot-a")
put(pt, phone, LX + wf, 548, BERRYD, "foot-b")

# ---- right art: swirl cone + berries; all geometry >= ART_LEFT ----
cx, cy = 1012, 316
def rrect(x0, y0, x1, y1, r, fill, tag):
    if x0 < ART_LEFT: fails.append(f"art {tag}: left {x0} < {ART_LEFT}")
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill)

def ell(box, fill, tag):
    if box[0] < ART_LEFT: fails.append(f"art {tag}: left {box[0]} < {ART_LEFT}")
    d.ellipse(box, fill=fill)

# cone: triangle + hatch
cone = [(cx, cy + 158), (cx - 86, cy - 26), (cx + 86, cy - 26)]
if min(p[0] for p in cone) < ART_LEFT: fails.append(f"art cone: left {min(p[0] for p in cone)} < {ART_LEFT}")
d.polygon(cone, fill=CARAMEL)
for dx0, dx1 in ((-64, 20), (-30, 52), (8, 74)):
    d.line([(cx + dx0, cy - 16), (cx + (dx0 + dx1) // 2, cy + 120)], fill=CARAD, width=3)
for yy in (-6, 34, 74):
    half = 84 * (1 - (yy + 26) / 184)
    d.line([(cx - half, cy + yy), (cx + half, cy + yy)], fill=CARAD, width=3)
d.line([(cx - 86, cy - 26), (cx + 86, cy - 26)], fill=(176, 111, 37), width=5)

# scoops: berry / mint / vanilla stack + swirl line + cherry
ell([cx - 116, cy - 122, cx + 4, cy - 2], PINK, "scoop-berry")
ell([cx - 4, cy - 118, cx + 116, cy + 2], MINTMID, "scoop-mint")
ell([cx - 72, cy - 178, cx + 72, cy - 34], VANILLA, "scoop-vanilla")
d.arc([cx - 52, cy - 158, cx + 52, cy - 78], start=200, end=340, fill=(255, 255, 255), width=6)
ell([cx - 15, cy - 218, cx + 15, cy - 188], BERRY, "cherry")
d.line([(cx, cy - 212), (cx + 20, cy - 234)], fill=MINT, width=5)

# scattered dots + leaves, all right of ART_LEFT
for x0, y0, c in [(866, 92, CARAMEL), (1148, 78, BERRY), (872, 452, MINTMID), (1152, 428, CARAMEL),
                  (852, 262, BERRY), (1160, 232, MINTMID), (1006, 44, CARAD), (1092, 118, CARAMEL)]:
    if x0 - 6 < ART_LEFT: fails.append(f"dot@{x0}")
    d.ellipse([x0 - 6, y0 - 6, x0 + 6, y0 + 6], fill=c)
d.ellipse([cx - 122, cy + 168, cx + 122, cy + 184], fill=(INK[0] + 120, INK[1] + 112, INK[2] + 108))

if fails:
    print("OG GUARD FAILS:\n  " + "\n  ".join(fails), file=sys.stderr)
    sys.exit(1)
img.save(OUT, "PNG")
print("wrote", OUT, img.size, "| text right max", TEXT_RIGHT, "| art left min", ART_LEFT)
