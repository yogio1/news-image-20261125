#!/usr/bin/env python3
"""Draw the 25 November 2026 news collage deterministically to entry.png (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (13, 16, 26)
PANEL = (24, 30, 46)
PANEL2 = (30, 38, 58)
IVORY = (243, 238, 224)   # warm ivory headline text
GREY = (178, 176, 164)    # warm grey body text
DIM = (130, 128, 118)
RED = (232, 84, 74)       # the single red accent (markets only)
AMBER = (245, 179, 66)
BLUE = (96, 160, 245)
CYAN = (90, 200, 230)
GREEN = (80, 220, 150)

FD = "/usr/share/fonts/truetype/dejavu/"
FE = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def font(sz, bold=True):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def text_w(t, f):
    return d.textlength(t, font=f)

def wrap(t, f, maxw):
    words, lines, cur = t.split(), [], ""
    for w_ in words:
        cand = (cur + " " + w_).strip()
        if text_w(cand, f) <= maxw:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def draw_lines(x, y, lines, f, color, lh=None):
    lh = lh or int(f.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=color)
        y += lh
    return y

def fit_head(t, maxw, maxh, start=38, floor=20, bold=True, lh_r=1.16):
    sz = start
    while sz >= floor:
        f = font(sz, bold)
        lines = wrap(t, f, maxw)
        lh = int(sz * lh_r)
        if len(lines) * lh <= maxh:
            return f, lines, lh
        sz -= 2
    f = font(floor, bold)
    return f, wrap(t, f, maxw), int(floor * lh_r)

def fit_body(t, maxw, maxh, start=22, floor=16, lh_r=1.30):
    sz = start
    while sz >= floor:
        f = font(sz, False)
        lines = wrap(t, f, maxw)
        lh = int(sz * lh_r)
        if len(lines) * lh <= maxh:
            return f, lines, lh
        sz -= 1
    f = font(floor, False)
    return f, wrap(t, f, maxw), int(floor * lh_r)

def emoji_at(x, y, ch, size):
    f = ImageFont.truetype(FE, 109)  # bitmap strike: fixed size only
    tmp = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    td.text((0, 0), ch, font=f, embedded_color=True)
    bb = tmp.getbbox()
    if bb:
        tmp = tmp.crop(bb)
    s = size / 109.0
    tmp = tmp.resize((max(1, int(tmp.width * s)), max(1, int(tmp.height * s))), Image.LANCZOS)
    img.paste(tmp, (int(x), int(y)), tmp)

def panel(x0, y0, x1, y1, fill=PANEL, r=18):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill)

def kicker(x, y, t, color, bg):
    f = font(22)
    w_ = text_w(t, f) + 26
    d.rounded_rectangle([x, y, x + w_, y + 32], radius=9, fill=bg)
    d.text((x + 13, y + 2), t, font=f, fill=color)
    return w_

# background grid
for gx in range(0, W, 64):
    d.line([(gx, 0), (gx, H)], fill=(19, 24, 38))
for gy in range(0, H, 64):
    d.line([(0, gy), (W, gy)], fill=(19, 24, 38))

# ============ masthead ============
d.rectangle([0, 0, W, 118], fill=(10, 12, 22))
d.line([(0, 118), (W, 118)], fill=AMBER, width=4)
f_k = font(22)
kt = "THE WORLD IN ONE PAGE  ·  ALL OF WEDNESDAY'S NEWS"
d.text(((W - text_w(kt, f_k)) / 2, 12), kt, font=f_k, fill=GREY)
f_m = font(48)
mt = "WEDNESDAY 25 NOVEMBER 2026"
d.text(((W - text_w(mt, f_m)) / 2, 44), mt, font=f_m, fill=IVORY)

# ============ HERO: markets crash (134-382) ============
hx0, hy0, hx1, hy1 = 24, 134, W - 24, 382
panel(hx0, hy0, hx1, hy1, PANEL2, 22)
d.rounded_rectangle([hx0, hy0, hx1, hy1], radius=22, outline=RED, width=3)
kicker(hx0 + 26, hy0 + 16, "TOP STORY · MARKETS", RED, (48, 20, 20))
f_h1 = font(48)
d.text((hx0 + 26, hy0 + 58), "WORLD STOCKS TUMBLE", font=f_h1, fill=RED)
f_h2 = font(26)
d.text((hx0 + 26, hy0 + 116), "MSCI -2.35%  ·  NASDAQ -3%  ·  NVIDIA -8%", font=f_h2, fill=IVORY)
f_h3, h3l, h3lh = fit_body("Nvidia gives back half its CEO-return rally as the AI rally fades; stocks claw back some losses late in the day.", 640, 64)
yy = hy0 + 152
for ln in h3l:
    d.text((hx0 + 26, yy), ln, font=f_h3, fill=GREY)
    yy += h3lh
# mini chart (right): slide with late bounce
cx0, cy1 = 782, hy0 + 156
pts = [(0, 112), (20, 96), (40, 104), (60, 78), (80, 56), (100, 66), (120, 42), (140, 30), (160, 46), (178, 38)]
poly = [(cx0 + px, cy1 - py) for px, py in pts]
d.line(poly, fill=RED, width=5, joint="curve")
d.ellipse([poly[-1][0] - 7, poly[-1][1] - 7, poly[-1][0] + 7, poly[-1][1] + 7], fill=RED)
d.text((cx0 - 20, cy1 + 10), "MSCI ALL-COUNTRY", font=font(18, False), fill=DIM)
d.text((cx0 - 20, cy1 + 34), "-2.35%", font=font(22), fill=RED)

# ============ mid row: TARIFFS + GAZA (398-618) ============
mw0, mw1 = 24, 556
mc0, mc1 = 568, W - 24
my0, my1 = 398, 618
panel(mw0, my0, mw1, my1, PANEL)
d.rounded_rectangle([mw0, my0, mw1, my1], radius=18, outline=AMBER, width=2)
kicker(mw0 + 22, my0 + 14, "TARIFFS", AMBER, (52, 38, 14))
emoji_at(mw1 - 96, my0 + 12, "🧾", 56)
f_w, wl, wlh = fit_head("SECTION 301 HITS 14 PARTNERS", 400, 40, start=32, floor=22)
draw_lines(mw0 + 22, my0 + 56, wl, f_w, IVORY, wlh)
f_wc, wcl, wclh = fit_body("China total climbs to ~40%, EU included, over excess manufacturing capacity — rattling markets.", 478, 66)
draw_lines(mw0 + 22, my0 + 108, wcl, f_wc, GREY, wclh)
d.text((mw0 + 22, my0 + 186), "Bangladesh, Cambodia among those named", font=font(20, False), fill=DIM)

panel(mc0, my0, mc1, my1, PANEL)
d.rounded_rectangle([mc0, my0, mc1, my1], radius=18, outline=CYAN, width=2)
kicker(mc0 + 22, my0 + 14, "GAZA", CYAN, (16, 42, 46))
emoji_at(mc1 - 84, my0 + 12, "🏥", 50)
f_c, cl, clh = fit_head("MENINGITIS SURGE, INFANTS HIT", 370, 40, start=30, floor=22)
draw_lines(mc0 + 22, my0 + 56, cl, f_c, CYAN, clh)
f_cc, ccl, cclh = fit_body("WHO warns of a surge as the ceasefire strains; Israeli strikes kill 7.", 380, 62)
draw_lines(mc0 + 22, my0 + 108, ccl, f_cc, GREY, cclh)
d.text((mc0 + 22, my0 + 186), "OHCHR fears new attacks in Gaza, West Bank", font=font(18, False), fill=DIM)

# ============ three lower tiles (634-830) ============
ly0, ly1 = 634, 830
tw = (W - 48 - 2 * 16) // 3
tiles = [
    ("POLAND", "🛡️", "NO-FLY ZONE PLANNED", "Border with Ukraine by early 2027; NATO asked to intercept missiles.", BLUE),
    ("COLOMBIA", "🕵️", "ALL 20 HOSTAGES FREED", "Forces storm Cartagena siege; gunman killed.", GREEN),
    ("IOWA", "💥", "ARMY BLOWS 5 TON AZIDE", "68 barrels detonated: 'HUGE success', risk eliminated.", AMBER),
]
for i, (tag, ic, head, sub, col) in enumerate(tiles):
    x0 = 24 + i * (tw + 16)
    x1 = x0 + tw
    panel(x0, ly0, x1, ly1, PANEL)
    d.rounded_rectangle([x0, ly0, x1, ly1], radius=18, outline=(52, 60, 84), width=2)
    kicker(x0 + 18, ly0 + 14, tag, col, (30, 34, 50))
    emoji_at(x1 - 78, ly0 + 12, ic, 50)
    f_t, tl, tlh = fit_head(head, tw - 104, 62, start=26, floor=20)
    yy = draw_lines(x0 + 18, ly0 + 56, tl, f_t, IVORY, tlh)
    f_s, sl, slh = fit_body(sub, tw - 98, 50, start=20, floor=15)
    draw_lines(x0 + 18, yy + 8, sl, f_s, GREY, slh)

# ============ small row: CONGO + KARACHI (846-926) ============
sy0, sy1 = 846, 926
sw = (W - 48 - 16) // 2
small = [
    ("CONGO", "CRP REBELS PULL BACK", "Lubanga's rebels withdraw seized ground near Bunia; Ebola workers evacuated.", GREEN),
    ("KARACHI", "COLLAPSE KILLS 3", "Illegal extra floors blamed in Baloch Colony; 14 hurt, 3 arrested.", AMBER),
]
for i, (tag, head, sub, col) in enumerate(small):
    x0 = 24 + i * (sw + 16)
    x1 = x0 + sw
    panel(x0, sy0, x1, sy1, PANEL)
    d.rounded_rectangle([x0, sy0, x1, sy1], radius=18, outline=(52, 60, 84), width=2)
    kicker(x0 + 18, sy0 + 6, tag, col, (30, 34, 50))
    f_t, tl, tlh = fit_head(head, sw - 130, 30, start=26, floor=20)
    yy = draw_lines(x0 + 18, sy0 + 40, tl, f_t, IVORY, tlh)
    f_s, sl, slh = fit_body(sub, sw - 40, 30, start=17, floor=14)
    draw_lines(x0 + 18, yy - 2, sl[:1], f_s, GREY, slh)

# ============ footer ============
d.rectangle([0, 942, W, H], fill=(10, 12, 22))
d.line([(0, 942), (W, 942)], fill=(60, 70, 96), width=2)
f_ft = font(20, False)
xx = 20
for seg, colr in [
    ("ALSO TODAY:", AMBER),
    (" PCE 3.8%, nearly 2x Fed target  ·", GREY),
    (" Yields slide  ·", GREY),
    (" Kyiv hits three refineries", GREY),
]:
    if xx + text_w(seg, f_ft) > W - 20:
        break
    d.text((xx, 950), seg, font=f_ft, fill=colr)
    xx += text_w(seg, f_ft)
d.text((20, 976), "UNSC adds vessel to Libya sanctions  ·  Tai Po fire: one year, 168 dead, no justice", font=font(20, False), fill=GREY)
foot_l = "SEVEN STORIES THAT MOVED THE WORLD — 25.11.2026"
foot_r = "MAKE.FUN · DAILY FRONT PAGE"
d.text((20, 998), foot_l, font=font(17), fill=DIM)
d.text((W - text_w(foot_r, font(17)) - 24, 998), foot_r, font=font(17), fill=DIM)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print(out, os.path.getsize(out), img.size)
