"""Bencepo addon logo family: dark tile, double gold ring (from the avatar),
one clear gold glyph per addon, one accent colour per addon.
Accent colours are taken from WoW itself (coins, item quality, cast bar, XP bar)
and every colour is used only once. Dashed lines mark a threshold."""
import math
from PIL import Image, ImageDraw, ImageFilter

SS = 4
N = 512
W = N * SS
BG0, BG1 = (11, 10, 9), (31, 26, 20)
GOLD, GOLD2, GOLDD = (224, 180, 90), (245, 214, 138), (156, 122, 50)

ACCENT = {
    "vendorfloor": (205, 120, 72),    # copper coin
    "leveltrail": (140, 70, 200),     # XP bar
    "procflare": (240, 200, 40),      # proc glow
    "trinketdock": (40, 130, 235),    # rare
    "swingcast": (240, 170, 30),      # cast bar
    "stattrim": (215, 215, 220),      # common
    "transmogsweep": (163, 53, 238),  # epic
    "spikespotter": (225, 62, 52),    # alert red
    "profcd": (30, 200, 60),          # uncommon
}


def s(v): return v * SS
def P(pts): return [(s(x), s(y)) for x, y in pts]


def base(acc):
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    # tile with radial gradient
    grad = Image.new("RGB", (W, W), BG0)
    gd = ImageDraw.Draw(grad)
    for i in range(60, 0, -1):
        t = i / 60
        c = tuple(int(BG0[k] + (BG1[k] - BG0[k]) * (1 - t)) for k in range(3))
        r = s(330) * t
        gd.ellipse([W / 2 - r, W / 2 - r * 0.95 - s(20), W / 2 + r, W / 2 + r * 0.95 - s(20)], fill=c)
    mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, W - 1], radius=s(96), fill=255)
    im.paste(grad, (0, 0), mask)
    # accent glow behind the glyph
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([s(136), s(136), s(376), s(376)], fill=acc + (70,))
    glow = glow.filter(ImageFilter.GaussianBlur(s(42)))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    # tile edge and the double ring of the avatar
    d.rounded_rectangle([s(3), s(3), W - s(3), W - s(3)], radius=s(94), outline=(60, 48, 30), width=s(4))
    d.ellipse([s(34), s(34), s(478), s(478)], outline=GOLDD, width=s(10))
    d.ellipse([s(52), s(52), s(460), s(460)], outline=GOLD, width=s(4))
    return im, d


def line(d, pts, col, w):
    d.line(P(pts), fill=col, width=s(w), joint="curve")
    for x, y in (pts[0], pts[-1]):
        d.ellipse([s(x - w / 2), s(y - w / 2), s(x + w / 2), s(y + w / 2)], fill=col)


def dot(d, x, y, r, col): d.ellipse([s(x - r), s(y - r), s(x + r), s(y + r)], fill=col)


def arc(d, cx, cy, r, a0, a1, col, w):
    d.arc([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], a0, a1, fill=col, width=s(w))



WHITE = (245, 240, 230)
COINF = (186, 140, 56)
SILVER, SILVERD = (205, 210, 218), (140, 146, 156)
COPPER, COPPERD = (205, 120, 72), (150, 82, 46)
GREEN, BLUE, PURPLE = (30, 200, 60), (40, 130, 235), (163, 53, 238)
XPDARK = (60, 40, 80)


# ---------------------------------------------------------------- helpers
def star(d, cx, cy, r, col, pts=5, inner=0.42):
    p = []
    for i in range(pts * 2):
        rr = r if i % 2 == 0 else r * inner
        ang = -math.pi / 2 + i * math.pi / pts
        p.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(P(p), fill=col)


def dashed(d, x0, x1, y, col, w, dash=26, gap=16):
    x = x0
    while x < x1:
        line(d, [(x, y), (min(x + dash, x1), y)], col, w)
        x += dash + gap


def pt(cx, cy, r, ang):
    return cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang))


def coin(d, x, y, r, c, cd):
    dot(d, x, y, r, c)
    dot(d, x, y, r * 0.72, cd)
    line(d, [(x, y - r * 0.36), (x, y + r * 0.36)], c, int(max(6, r * 0.18)))


# ---------------------------------------------------------------- glyphs
def vendorfloor(d, a):
    # coins fall through the vendor-price floor
    dashed(d, 104, 196, 210, a, 14)
    dashed(d, 316, 408, 210, a, 14)
    line(d, [(256, 96), (256, 172)], GOLD2, 18)
    d.polygon(P([(222, 166), (290, 166), (256, 202)]), fill=GOLD2)
    coin(d, 176, 316, 44, SILVER, SILVERD)
    coin(d, 336, 316, 44, COPPER, COPPERD)
    coin(d, 256, 300, 56, GOLD, COINF)


def leveltrail(d, a):
    # leveling trail breaks through the next level, XP bar below
    dashed(d, 104, 408, 200, a, 12)
    pts = [(126, 300), (180, 284), (226, 256), (272, 236), (318, 192)]
    line(d, pts, GOLD, 14)
    for x, y in pts[:-1]:
        dot(d, x, y, 11, GOLD2)
    ang = math.atan2(192 - 236, 318 - 272)
    tx, ty = 318 + 60 * math.cos(ang), 192 + 60 * math.sin(ang)
    line(d, [(318, 192), (tx - 18 * math.cos(ang), ty - 18 * math.sin(ang))], GOLD2, 16)
    bx, by = tx - 40 * math.cos(ang), ty - 40 * math.sin(ang)
    nx, ny = -math.sin(ang), math.cos(ang)
    d.polygon(P([(tx, ty), (bx + 30 * nx, by + 30 * ny), (bx - 30 * nx, by - 30 * ny)]), fill=GOLD2)
    d.rounded_rectangle([s(116), s(332), s(396), s(372)], radius=s(10), outline=GOLD, width=s(6))
    for i in range(6):
        x = 124 + i * 45
        d.rounded_rectangle([s(x), s(340), s(x + 39), s(364)], radius=s(4), fill=a if i < 4 else XPDARK)


def procflare(d, a):
    # spell icon with the proc glow border
    for r, c in ((118, (255, 230, 120)), (104, a)):
        d.rounded_rectangle([s(256 - r), s(256 - r), s(256 + r), s(256 + r)], radius=s(22), outline=c, width=s(8))
    d.rounded_rectangle([s(168), s(168), s(344), s(344)], radius=s(14), fill=(30, 40, 70), outline=GOLD, width=s(8))
    star(d, 256, 256, 64, (120, 190, 255), pts=4, inner=0.24)
    dot(d, 256, 256, 12, WHITE)


def trinketdock(d, a):
    # two trinket slots in quality colours, swap arrows
    for x, col in ((114, PURPLE), (270, a)):
        d.rounded_rectangle([s(x), s(194), s(x + 128), s(322)], radius=s(16), fill=(28, 24, 22), outline=col, width=s(12))
        gem = [(x + 64, 222), (x + 98, 248), (x + 86, 294), (x + 42, 294), (x + 30, 248)]
        d.polygon(P(gem), fill=GOLD2)
    arc(d, 256, 190, 100, 210, 330, GOLD2, 12)
    d.polygon(P([(354, 156), (352, 196), (318, 176)]), fill=GOLD2)
    arc(d, 256, 330, 100, 30, 150, GOLD2, 12)
    d.polygon(P([(158, 364), (160, 324), (194, 344)]), fill=GOLD2)


def swingcast(d, a):
    # cast bar with spark, swing bar below
    d.rounded_rectangle([s(108), s(200), s(404), s(256)], radius=s(14), fill=(25, 20, 15), outline=GOLD, width=s(8))
    d.rounded_rectangle([s(120), s(212), s(330), s(244)], radius=s(8), fill=a)
    star(d, 330, 228, 34, WHITE, pts=4, inner=0.22)
    d.rounded_rectangle([s(108), s(286), s(404), s(318)], radius=s(10), fill=(25, 20, 15), outline=GOLDD, width=s(6))
    d.rounded_rectangle([s(116), s(294), s(232), s(310)], radius=s(5), fill=GOLD2)


def stattrim(d, a):
    # stat lines in tooltip colours, one line cut out
    red = (225, 62, 52)
    for i, (w, c) in enumerate([(240, a), (200, GREEN), (220, (110, 110, 110)), (170, GREEN)]):
        y = 156 + i * 58
        d.rounded_rectangle([s(126), s(y), s(126 + w), s(y + 26)], radius=s(13), fill=c)
    y = 156 + 2 * 58 + 13
    dashed(d, 110, 380, y, red, 8, 16, 10)
    cx, cy = 372, y
    arc(d, cx + 22, cy - 26, 18, 0, 360, GOLD, 9)
    arc(d, cx + 22, cy + 26, 18, 0, 360, GOLD, 9)
    line(d, [(cx - 40, cy - 10), (cx + 8, cy + 14)], GOLD2, 9)
    line(d, [(cx - 40, cy + 10), (cx + 8, cy - 14)], GOLD2, 9)


def transmogsweep(d, a):
    shirt = [(178, 128), (218, 116), (256, 146), (294, 116), (334, 128), (408, 196), (366, 250),
             (338, 228), (338, 390), (174, 390), (174, 228), (146, 250), (104, 196)]
    d.line(P(shirt + [shirt[0], shirt[1]]), fill=GOLD, width=s(16), joint="curve")
    star(d, 392, 128, 40, a, pts=4, inner=0.26)


def spikespotter(d, a):
    # one addon bar breaks the dashed limit
    dashed(d, 104, 408, 200, a, 8, 16, 12)
    for i, h in enumerate([70, 96, 60, 200, 84, 110]):
        x = 124 + i * 46
        d.rounded_rectangle([s(x), s(360 - h), s(x + 32), s(360)], radius=s(6), fill=a if h > 160 else GOLD)
    line(d, [(110, 372), (402, 372)], GOLDD, 8)


def profcd(d, a):
    # flask inside a segmented cooldown ring
    for i in range(12):
        a0 = -90 + i * 30
        arc(d, 256, 256, 150, a0 + 4, a0 + 26, a if i < 9 else GOLDD, 20)
    fl = [(234, 160), (278, 160), (278, 222), (334, 334), (178, 334), (234, 222)]
    d.line(P(fl + [fl[0], fl[1]]), fill=GOLD, width=s(14), joint="curve")
    line(d, [(218, 160), (294, 160)], GOLD, 16)
    d.polygon(P([(212, 272), (300, 272), (322, 322), (190, 322)]), fill=a)


GLYPH = dict(leveltrail=leveltrail, vendorfloor=vendorfloor, procflare=procflare, swingcast=swingcast,
             stattrim=stattrim, transmogsweep=transmogsweep, trinketdock=trinketdock,
             spikespotter=spikespotter, profcd=profcd)

if __name__ == "__main__":
    import sys, os
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for k, fn in GLYPH.items():
        im, d = base(ACCENT[k])
        fn(d, ACCENT[k])
        im.resize((N, N), Image.LANCZOS).save(f"{out}/{k}.png")
    # overview sheet
    keys = list(GLYPH)
    sheet = Image.new("RGB", (len(keys) * 150 + 10, 160), (24, 22, 20))
    for i, k in enumerate(keys):
        t = Image.open(f"{out}/{k}.png").resize((140, 140), Image.LANCZOS)
        sheet.paste(t, (10 + i * 150, 10), t)
    sheet.save(f"{out}/_sheet.png")
    print("ok")
