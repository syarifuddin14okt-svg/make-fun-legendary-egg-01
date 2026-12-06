#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast — original PIL illustration.

A single egg poached shakshuka-style in a spiced tomato & pepper sauce,
served in a cast-iron skillet with crusty toast, herbs and coffee.
One humble egg stretched generously by plain kitchen ingredients.
Drawn at 2x and downscaled to 1024x1024 for smooth edges.
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

random.seed(7)
S = 2
W = 1024 * S
def p(x, y): return (x * S, y * S)
def box(x0, y0, x1, y1): return [x0 * S, y0 * S, x1 * S, y1 * S]

img = Image.new("RGB", (W, W), (70, 44, 28))

# ---------- wooden table ----------
d = ImageDraw.Draw(img, "RGBA")
planks = [(96,62,38),(104,68,40),(90,56,34),(110,72,43),(98,64,39),(88,54,33)]
ph = 1024 / 6
for i, c in enumerate(planks):
    d.rectangle(box(0, i*ph, 1024, (i+1)*ph), fill=c + (255,))
    d.line([p(0, (i+1)*ph), p(1024, (i+1)*ph)], fill=(52,32,18,255), width=3*S)
    for _ in range(46):  # grain
        y = i*ph + random.uniform(4, ph-4); x = random.uniform(-80, 900)
        ln = random.uniform(90, 320); amp = random.uniform(1, 4)
        pts = [p(x + t, y + math.sin(t/38.0 + i)*amp) for t in range(0, int(ln), 14)]
        tone = random.choice([(70,42,24,70),(128,86,50,60),(60,36,20,55)])
        d.line(pts, fill=tone, width=max(1, S))
    for _ in range(2):  # knots
        kx, ky = random.uniform(60, 960), i*ph + random.uniform(24, ph-24)
        for r in range(11, 2, -3):
            d.ellipse(box(kx-r, ky-r*0.62, kx+r, ky+r*0.62), outline=(58,36,20,90), width=S)

# warm morning light, top-left
light = Image.new("L", (W, W), 0); ld = ImageDraw.Draw(light)
for r in range(900, 0, -12):
    v = int(120 * (1 - r/900) ** 1.6)
    ld.ellipse(box(150-r, 60-r*0.8, 150+r, 60+r*0.8), fill=v)
light = light.filter(ImageFilter.GaussianBlur(60*S))
warm = Image.new("RGB", (W, W), (255, 196, 120))
img = Image.composite(warm, img, light.point(lambda v: int(v*0.55))).convert("RGBA")
d = ImageDraw.Draw(img, "RGBA")

def shadow(cx, cy, rx, ry, alpha=120, blur=22):
    sh = Image.new("RGBA", (W, W), (0,0,0,0)); sd = ImageDraw.Draw(sh)
    sd.ellipse(box(cx-rx, cy-ry, cx+rx, cy+ry), fill=(18,10,5,alpha))
    return sh.filter(ImageFilter.GaussianBlur(blur*S))

# ---------- linen napkin ----------
nap = Image.new("RGBA", (W, W), (0,0,0,0)); nd = ImageDraw.Draw(nap)
nd.rounded_rectangle(box(120, 150, 900, 910), radius=26*S, fill=(238,228,205,255))
for x in range(120, 900, 14):
    nd.line([p(x,150), p(x,910)], fill=(222,208,178,42), width=S)
for y in range(150, 910, 14):
    nd.line([p(120,y), p(900,y)], fill=(228,216,188,34), width=S)
for off in (26, 40):  # woven stripe border
    nd.rounded_rectangle(box(120+off,150+off,900-off,910-off), radius=18*S,
                         outline=(176,74,52,200), width=4*S)
nap = nap.rotate(4, resample=Image.BICUBIC, center=p(510,530))
img.alpha_composite(shadow(530, 560, 420, 400, 110, 30))
img = Image.alpha_composite(img.convert("RGBA"), nap)
d = ImageDraw.Draw(img, "RGBA")

# ---------- coffee cup, top-right ----------
img.alpha_composite(shadow(868, 178, 108, 96, 100, 16)); d = ImageDraw.Draw(img, "RGBA")
d.ellipse(box(756,58,972,274), fill=(250,246,238,255))                 # saucer
d.ellipse(box(772,74,956,258), outline=(206,192,168,255), width=3*S)
d.ellipse(box(788,86,940,238), fill=(255,252,246,255))                 # cup
d.ellipse(box(802,100,926,224), fill=(74,42,24,255))                   # coffee
d.ellipse(box(822,116,906,190), fill=(96,58,32,255))
d.arc(box(828,122,900,196), 200, 330, fill=(214,164,110,220), width=6*S)  # crema swirl
d.arc(box(846,140,884,178), 20, 190, fill=(226,182,128,200), width=4*S)
d.arc(box(918,118,992,206), 270, 90, fill=(250,246,238,255), width=15*S)  # handle

# ---------- fork, left ----------
d.rounded_rectangle(box(96,430,118,760), radius=10*S, fill=(196,198,202,255))
for i in range(4):
    x = 82 + i*15
    d.rounded_rectangle(box(x,338,x+8,448), radius=4*S, fill=(205,207,211,255))
d.rounded_rectangle(box(80,420,140,470), radius=8*S, fill=(200,202,206,255))
d.line([p(107,470), p(107,745)], fill=(160,162,168,160), width=3*S)

# ---------- skillet ----------
CX, CY, R = 505, 520, 330
# handle
img.alpha_composite(shadow(872, 716, 120, 46, 110, 14)); d = ImageDraw.Draw(img, "RGBA")
d.polygon([p(742,640), p(958,752), p(922,812), p(700,706)], fill=(38,36,38,255))
d.ellipse(box(884,742,936,792), fill=(238,228,205,255))                # hanging hole
d.ellipse(box(884,742,936,792), outline=(24,22,24,255), width=5*S)
img.alpha_composite(shadow(CX+16, CY+30, R+8, R-6, 150, 26)); d = ImageDraw.Draw(img, "RGBA")
d.ellipse(box(CX-R,CY-R,CX+R,CY+R), fill=(34,32,34,255))               # iron rim
d.ellipse(box(CX-R+14,CY-R+14,CX+R-14,CY+R-14), fill=(52,48,50,255))
for _ in range(900):  # cast-iron speckle
    a, rr = random.uniform(0,6.283), random.uniform(R-30, R-4)
    x, y = CX+rr*math.cos(a), CY+rr*math.sin(a)
    d.ellipse(box(x-1.6,y-1.6,x+1.6,y+1.6), fill=(random.choice([70,84,60]),)*3+(120,))
d.arc(box(CX-R+8,CY-R+8,CX+R-8,CY+R-8), 140, 300, fill=(150,140,128,170), width=5*S)  # rim light

# ---------- shakshuka sauce ----------
SR = R - 34
# radial sauce base
sauce = Image.new("RGBA", (W, W), (0,0,0,0)); sd = ImageDraw.Draw(sauce)
for r in range(SR, 0, -4):
    t = r / SR
    col = (int(196-52*t), int(74-30*t), int(34-14*t), 255)
    sd.ellipse(box(CX-r,CY-r,CX+r,CY+r), fill=col)
img.alpha_composite(sauce); d = ImageDraw.Draw(img, "RGBA")

def in_sauce(margin=26):
    while True:
        a, rr = random.uniform(0,6.283), SR*math.sqrt(random.random())
        x, y = CX+rr*math.cos(a), CY+rr*math.sin(a)
        if rr < SR-margin: return x, y

# tomato chunks
for _ in range(85):
    x, y = in_sauce(34); r = random.uniform(11, 27)
    col = random.choice([(206,72,36),(216,88,42),(192,58,30),(224,104,50),(180,48,28)])
    pts = []
    for k in range(9):
        a = k/9*6.283; rad = r*random.uniform(0.72,1.12)
        pts.append(p(x+rad*math.cos(a), y+rad*math.sin(a)*0.82))
    d.polygon(pts, fill=col+(255,))
    d.arc(box(x-r*0.6,y-r*0.5,x+r*0.6,y+r*0.5), 190, 320,
          fill=(255,190,140,110), width=3*S)
# pepper strips
for _ in range(30):
    x, y = in_sauce(40); a = random.uniform(0,6.283); ln = random.uniform(38,78)
    col = random.choice([(64,132,58),(84,156,66),(52,116,50),(228,160,44),(206,66,40)])
    dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx
    pts = [p(x+dx*t+nx*math.sin(t/16)*6, y+dy*t+ny*math.sin(t/16)*6)
           for t in range(int(-ln/2), int(ln/2), 6)]
    d.line(pts, fill=col+(255,), width=11*S, joint="curve")
    d.line(pts, fill=tuple(min(255,c+46) for c in col)+(150,), width=3*S, joint="curve")
# onion arcs
for _ in range(36):
    x, y = in_sauce(36); r = random.uniform(12,30); a0 = random.uniform(0,360)
    d.arc(box(x-r,y-r*0.7,x+r,y+r*0.7), a0, a0+random.uniform(90,210),
          fill=(248,226,196,190), width=4*S)
# chickpeas / beans — kitchen stretch
for _ in range(26):
    x, y = in_sauce(34); r = random.uniform(9,14)
    d.ellipse(box(x-r,y-r*0.85,x+r,y+r*0.85), fill=(232,196,140,255))
    d.ellipse(box(x-r*0.45,y-r*0.55,x+r*0.1,y-r*0.05), fill=(250,226,178,220))
# simmer bubbles + oil gloss
for _ in range(70):
    x, y = in_sauce(22); r = random.uniform(2.5,7)
    d.ellipse(box(x-r,y-r,x+r,y+r), fill=(255,176,104,120))
for _ in range(16):
    x, y = in_sauce(48); r = random.uniform(16,44)
    d.ellipse(box(x-r,y-r*0.4,x+r,y+r*0.4), fill=(255,150,70,52))

for _ in range(120):  # sauce mottling for depth
    x, y = in_sauce(30); r = random.uniform(10,42)
    d.ellipse(box(x-r,y-r*0.62,x+r,y+r*0.62),
              fill=random.choice([(168,52,26,70),(222,96,44,60),(150,44,24,60),(240,128,62,50)]))
for _ in range(34):  # crumbled feta
    x, y = in_sauce(36); r = random.uniform(5,11); a = random.uniform(0,6.283)
    pts=[p(x+r*math.cos(a+k*1.26)*random.uniform(.7,1.1), y+r*math.sin(a+k*1.26)*random.uniform(.7,1.1)) for k in range(5)]
    d.polygon(pts, fill=(252,246,230,255))

# ---------- the one egg ----------
EX, EY = 478, 492
def blob(cx, cy, r, wobble, seed, squash=0.88):
    rnd = random.Random(seed); pts = []
    harm = [(rnd.uniform(0.5,1), rnd.uniform(0,6.28)) for _ in range(4)]
    for k in range(72):
        a = k/72*6.283
        rad = r*(1 + wobble*sum(h[0]*math.sin((i+2)*a+h[1]) for i,h in enumerate(harm))/2.6)
        pts.append(p(cx+rad*math.cos(a), cy+rad*math.sin(a)*squash))
    return pts
# crisp golden lacy edge, then white
d.polygon(blob(EX,EY,166,0.09,11), fill=(226,168,92,255))
d.polygon(blob(EX,EY,157,0.085,11), fill=(250,244,228,255))
d.polygon(blob(EX-8,EY-8,130,0.08,23), fill=(255,251,240,255))
for _ in range(26):  # white texture / set bubbles
    a, rr = random.uniform(0,6.283), random.uniform(78,142)
    x, y = EX+rr*math.cos(a), EY+rr*math.sin(a)*0.88
    r = random.uniform(4,11)
    d.ellipse(box(x-r,y-r*0.7,x+r,y+r*0.7), fill=(242,232,208,170))
d.arc(box(EX-150,EY-128,EX+150,EY+128), 150, 285, fill=(255,255,250,200), width=5*S)

# yolk dome with radial gradient + gloss
YR = 86
yolk = Image.new("RGBA", (W, W), (0,0,0,0)); yd = ImageDraw.Draw(yolk)
for r in range(YR, 0, -2):
    t = r/YR
    col = (int(252-34*t), int(176-58*t), int(38-16*t), 255)
    yd.ellipse(box(EX-r,EY-r*0.94,EX+r,EY+r*0.94), fill=col)
img.alpha_composite(yolk); d = ImageDraw.Draw(img, "RGBA")
d.ellipse(box(EX-50,EY-56,EX+2,EY-18), fill=(255,226,150,120))          # gloss
d.ellipse(box(EX-42,EY-50,EX-12,EY-28), fill=(255,244,200,170))
d.arc(box(EX-YR,EY-YR*0.94,EX+YR,EY+YR*0.94), 25, 150, fill=(196,104,20,160), width=5*S)

# ---------- herbs, chilli, pepper, salt ----------
def leaf(x, y, a, ln, col):
    dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx; wdt = ln*0.34
    pts = [p(x,y), p(x+dx*ln*0.5+nx*wdt, y+dy*ln*0.5+ny*wdt),
           p(x+dx*ln, y+dy*ln), p(x+dx*ln*0.5-nx*wdt, y+dy*ln*0.5-ny*wdt)]
    d.polygon(pts, fill=col+(255,))
    d.line([p(x,y), p(x+dx*ln, y+dy*ln)], fill=(30,84,34,200), width=max(1,S))
for _ in range(44):
    x, y = in_sauce(30)
    leaf(x, y, random.uniform(0,6.283), random.uniform(13,26),
         random.choice([(52,140,62),(70,164,74),(40,120,54),(96,182,84)]))
for _ in range(8):  # herbs on the egg too
    a, rr = random.uniform(0,6.283), random.uniform(96,146)
    leaf(EX+rr*math.cos(a), EY+rr*math.sin(a)*0.88, random.uniform(0,6.283),
         random.uniform(13,24), random.choice([(52,140,62),(70,164,74)]))
for _ in range(90):  # chilli flakes
    x, y = in_sauce(26); a = random.uniform(0,6.283)
    d.line([p(x,y), p(x+7*math.cos(a), y+7*math.sin(a))],
           fill=random.choice([(178,36,24,255),(214,64,30,255)]), width=3*S)
for _ in range(44):  # cracked pepper on egg
    a, rr = random.uniform(0,6.283), random.uniform(20,150)
    x, y = EX+rr*math.cos(a), EY+rr*math.sin(a)*0.88
    d.ellipse(box(x-2.2,y-2.2,x+2.2,y+2.2), fill=(40,30,24,230))
for _ in range(40):  # flaky salt sparkle
    a, rr = random.uniform(0,6.283), random.uniform(30,145)
    x, y = EX+rr*math.cos(a), EY+rr*math.sin(a)*0.88
    d.rectangle(box(x-3,y-1.4,x+3,y+1.4), fill=(255,255,252,235))

# ---------- crusty toast, bottom-left ----------
def toast(cx, cy, ang, scale=1.0):
    t = Image.new("RGBA", (W, W), (0,0,0,0)); td = ImageDraw.Draw(t)
    w2, h2 = 128*scale, 118*scale
    td.rounded_rectangle(box(cx-w2,cy-h2+34,cx+w2,cy+h2), radius=34*S, fill=(176,104,44,255))
    td.ellipse(box(cx-w2,cy-h2-6,cx+w2,cy+40), fill=(186,114,50,255))   # domed top
    td.rounded_rectangle(box(cx-w2+22,cy-h2+52,cx+w2-22,cy+h2-20), radius=26*S,
                         fill=(246,214,158,255))
    td.ellipse(box(cx-w2+22,cy-h2+14,cx+w2-22,cy+36), fill=(248,220,166,255))
    rnd = random.Random(int(cx))
    for _ in range(150):  # crumb + toast spots
        x = cx+rnd.uniform(-w2+30,w2-30); y = cy+rnd.uniform(-h2+34,h2-28)
        r = rnd.uniform(2,5.5)
        td.ellipse(box(x-r,y-r,x+r,y+r),
                   fill=rnd.choice([(236,198,134,255),(224,172,104,255),(250,228,178,255),(206,146,78,255)]))
    for _ in range(26):  # butter sheen
        x = cx+rnd.uniform(-w2+44,w2-44); y = cy+rnd.uniform(-h2+50,h2-44)
        td.ellipse(box(x-15,y-4,x+15,y+4), fill=(255,240,178,255))
    return t.rotate(ang, resample=Image.BICUBIC, center=p(cx,cy))

img.alpha_composite(shadow(238, 856, 190, 128, 120, 18))
img.alpha_composite(toast(252, 822, -14, 0.94))
img.alpha_composite(toast(150, 884, 10, 0.86))
d = ImageDraw.Draw(img, "RGBA")
# scattered crumbs + a lemon wedge for brightness
for _ in range(30):
    x, y = random.uniform(330,560), random.uniform(862,952); r = random.uniform(2,5)
    d.ellipse(box(x-r,y-r,x+r,y+r), fill=(216,168,102,255))
d.pieslice(box(700,792,820,912), 200, 335, fill=(250,214,64,255))
d.pieslice(box(714,804,806,898), 200, 335, fill=(254,232,120,255))
for a in range(212, 330, 24):
    d.line([p(760,852), p(760+44*math.cos(math.radians(a)), 852+44*math.sin(math.radians(a)))],
           fill=(250,244,200,255), width=3*S)

# ---------- steam ----------
steam = Image.new("RGBA", (W, W), (255,252,246,0)); std = ImageDraw.Draw(steam)
for sx, ph2, amp in [(400,0,26),(505,2.1,34),(612,4.0,24)]:
    pts = [(sx + math.sin(t/46+ph2)*amp, 300 - t) for t in range(0, 190, 6)]
    std.line([p(x,y) for x,y in pts], fill=(255,252,246,165), width=15*S, joint="curve")
steam = steam.filter(ImageFilter.GaussianBlur(9*S))
img.alpha_composite(steam)

# ---------- caption tag ----------
d = ImageDraw.Draw(img, "RGBA")
d.rounded_rectangle(box(560,928,982,986), radius=10*S, fill=(252,248,238,235))
d.rounded_rectangle(box(560,928,982,986), radius=10*S, outline=(176,120,72,255), width=2*S)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 27*S)
except Exception:
    font = ImageFont.load_default()
d.text(p(771,957), "ONE EGG · LEGENDARY", font=font, fill=(96,54,28,255), anchor="mm")

# ---------- finish ----------
out = img.convert("RGB").resize((1024,1024), Image.LANCZOS)
out = ImageEnhance.Color(out).enhance(1.07)
out = ImageEnhance.Contrast(out).enhance(1.04)
out = ImageEnhance.Sharpness(out).enhance(1.12)
# gentle vignette
vig = Image.new("L", (1024,1024), 0); vd = ImageDraw.Draw(vig)
vd.ellipse([-260,-260,1284,1284], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(150))
dark = ImageEnhance.Brightness(out).enhance(0.72)
out = Image.composite(out, dark, vig)
out = out.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG)
out.save("entry.png", optimize=True)
print("entry.png", out.size)
