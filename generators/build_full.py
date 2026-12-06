# -*- coding: utf-8 -*-
"""全套 17 状态雪王光标：符号缩小；中心类符号与热点居中对齐；A 类主体放大。"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os

DIR = r"C:\Users\stern\Doubao\chats\2026-12-06\new-chat\snowking-cursor"
CUT = os.path.join(DIR, "cut2")
PREV = os.path.join(DIR, "preview")
os.makedirs(PREV, exist_ok=True)
S = 256

A = "a1.png"; B = "b.png"; C = "c.png"; D = "d.png"
INK = (20,20,20,255); RED=(215,35,35,255); BLUE=(55,125,225,255)

def king(name, bw, bh):
    im = Image.open(os.path.join(CUT, name)).convert("RGBA")
    w, h = im.size
    s = min(bw/w, bh/h)
    return im.resize((max(1,round(w*s)), max(1,round(h*s))), Image.LANCZOS)

def canvas():
    return Image.new("RGBA", (S, S), (0,0,0,0))

# ---------- 角落符号（80 框，左上 ox,oy） ----------
def c_arrow(d, ox, oy):
    pts = [(ox+8,oy+6),(ox+8,oy+58),(ox+24,oy+44),(ox+32,oy+54),(ox+40,oy+48),(ox+30,oy+36),(ox+44,oy+36)]
    d.polygon(pts, fill=(255,255,255,255), outline=INK)
def c_ibeam(d, ox, oy):
    d.line((ox+40,oy+14,ox+40,oy+66), fill=INK, width=5)
    d.line((ox+26,oy+14,ox+54,oy+14), fill=INK, width=5)
    d.line((ox+26,oy+66,ox+54,oy+66), fill=INK, width=5)
def c_help(d, ox, oy):
    try: f = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 52)
    except: f = ImageFont.load_default()
    d.text((ox+24, oy+8), "?", font=f, fill=INK)
def c_pen(d, ox, oy):
    d.line((ox+22,oy+58,ox+56,oy+24), fill=INK, width=9)
    d.polygon([(ox+56,oy+24),(ox+64,oy+16),(ox+52,oy+20)], fill=(255,255,255,255), outline=INK)
def c_up(d, ox, oy):
    d.line((ox+40,oy+24,ox+40,oy+64), fill=INK, width=5)
    d.polygon([(ox+40,oy+8),(ox+28,oy+26),(ox+52,oy+26)], fill=(255,255,255,255), outline=INK)
def c_pin(d, ox, oy):
    cx=ox+40
    d.ellipse((cx-16,oy+6,cx+16,oy+38), fill=(255,255,255,255), outline=INK)
    d.polygon([(cx-10,oy+34),(cx+10,oy+34),(cx,oy+58)], fill=(255,255,255,255), outline=INK)
    d.ellipse((cx-5,oy+14,cx+5,oy+24), fill=INK)
def hand_layer(size=72):
    src = Image.open(r"C:\WINDOWS\cursors\aero_link.cur").convert("L")
    mask = src.point(lambda p: 255 if p>128 else 0).resize((size,size), Image.LANCZOS)
    edge = mask.filter(ImageFilter.MaxFilter(5))
    layer = Image.new("RGBA",(size,size),(0,0,0,0))
    layer.paste(Image.new("RGBA",(size,size),(0,0,0,255)),(0,0),edge)
    layer.paste(Image.new("RGBA",(size,size),(255,255,255,255)),(0,0),mask)
    return layer

# ---------- 中心符号（锚点 cx,cy = 热点） ----------
def k_ns(d, cx, cy):
    d.line((cx,cy-28,cx,cy+28), fill=INK, width=6)
    d.polygon([(cx,cy-38),(cx-11,cy-22),(cx+11,cy-22)], fill=(255,255,255,255), outline=INK)
    d.polygon([(cx,cy+38),(cx-11,cy+22),(cx+11,cy+22)], fill=(255,255,255,255), outline=INK)
def k_we(d, cx, cy):
    d.line((cx-28,cy,cx+28,cy), fill=INK, width=6)
    d.polygon([(cx-38,cy),(cx-22,cy-11),(cx-22,cy+11)], fill=(255,255,255,255), outline=INK)
    d.polygon([(cx+38,cy),(cx+22,cy-11),(cx+22,cy+11)], fill=(255,255,255,255), outline=INK)
def k_diag(d, cx, cy, flip=False):
    if not flip:
        d.line((cx-26,cy+26,cx+26,cy-26), fill=INK, width=6)
        d.polygon([(cx-30,cy+30),(cx-26,cy+16),(cx-14,cy+24)], fill=(255,255,255,255), outline=INK)
        d.polygon([(cx+30,cy-30),(cx+16,cy-26),(cx+24,cy-14)], fill=(255,255,255,255), outline=INK)
    else:
        d.line((cx-26,cy-26,cx+26,cy+26), fill=INK, width=6)
        d.polygon([(cx-30,cy-30),(cx-26,cy-16),(cx-14,cy-24)], fill=(255,255,255,255), outline=INK)
        d.polygon([(cx+30,cy+30),(cx+16,cy+26),(cx+24,cy+14)], fill=(255,255,255,255), outline=INK)
def k_move(d, cx, cy):
    d.line((cx,cy-24,cx,cy+24), fill=INK, width=5)
    d.line((cx-24,cy,cx+24,cy), fill=INK, width=5)
    d.polygon([(cx,cy-32),(cx-9,cy-18),(cx+9,cy-18)], fill=(255,255,255,255), outline=INK)
    d.polygon([(cx,cy+32),(cx-9,cy+18),(cx+9,cy+18)], fill=(255,255,255,255), outline=INK)
    d.polygon([(cx-32,cy),(cx-18,cy-9),(cx-18,cy+9)], fill=(255,255,255,255), outline=INK)
    d.polygon([(cx+32,cy),(cx+18,cy-9),(cx+18,cy+9)], fill=(255,255,255,255), outline=INK)
def k_cross(d, cx, cy):
    d.line((cx-26,cy,cx+26,cy), fill=INK, width=5)
    d.line((cx,cy-26,cx,cy+26), fill=INK, width=5)
    d.rectangle((cx-5,cy-5,cx+5,cy+5), outline=INK, width=2)
def k_no(d, cx, cy):
    r=30
    d.ellipse((cx-r,cy-r,cx+r,cy+r), outline=RED, width=9)
    d.line((cx-r+11,cy-r+11,cx+r-11,cy+r-11), fill=RED, width=9)
def k_ring(d, cx, cy, busy=False):
    r=28
    d.arc((cx-r,cy-r,cx+r,cy+r), start=30, end=300, fill=BLUE, width=9)
    if busy: d.line((cx,cy,cx+13,cy-11), fill=BLUE, width=7)
def k_person(d, cx, cy):
    d.ellipse((cx-15,cy-26,cx+15,cy+4), fill=(255,255,255,255), outline=INK)
    d.pieslice((cx-24,cy+2,cx+24,cy+38), 180, 360, fill=(255,255,255,255), outline=INK)

# 状态: 输出, 素材, 模式, 符号, 热点, 适配框(bw,bh), 符号函数
STATES = [
    ("01_normal_select",  "e07.png", "corner", "arrow",  (14,14),  (172,160), c_arrow),
    ("02_help_select",    "e08.png", "corner", "help",   (18,18),  (172,160), c_help),
    ("03_working_bg",     "e16.png", "center", "ring",   (128,108),(172,138), lambda d,x,y: k_ring(d,x,y)),
    ("04_busy",           "e06.png", "center", "ring",   (128,108),(172,138), lambda d,x,y: k_ring(d,x,y,True)),
    ("05_precision",      "e10.png", "center", "cross",  (128,108),(172,138), k_cross),
    ("06_text_select",    "e02.png", "corner", "ibeam",  (54,40),  (196,176), c_ibeam),
    ("07_handwriting",    "e01.png", "corner", "pen",     (22,22),  (172,160), c_pen),
    ("08_unavailable",    "e09.png", "center", "no",      (128,108),(172,138), k_no),
    ("09_vertical",       "e17.png", "center", "ns",      (128,108),(172,138), k_ns),
    ("10_horizontal",      "e14.png", "center", "we",      (128,108),(172,138), k_we),
    ("11_diag_nwse",      "e11.png", "center", "nwse",    (128,108),(172,138), lambda d,x,y: k_diag(d,x,y,False)),
    ("12_diag_nesw",      "e13.png", "center", "nesw",    (128,108),(172,138), lambda d,x,y: k_diag(d,x,y,True)),
    ("13_move",           "e03.png", "center", "move",    (128,108),(172,138), k_move),
    ("14_alternate",      "e12.png", "corner", "up",      (18,18),  (172,160), c_up),
    ("15_link_select",    "e15.png", "corner", "hand",    (18,18),  (172,160), None),
    ("16_location",       "e04.png", "corner", "pin",     (18,18),  (172,160), c_pin),
    ("17_person",         "e05.png", "center", "person",  (128,108),(172,138), k_person),
]

for out, mat, mode, sym, hot, box, fn in STATES:
    c = canvas()
    if mode == "center":
        k = king(mat, *box)
        c.alpha_composite(k, ((S-k.width)//2, 250-k.height))
        d = ImageDraw.Draw(c)
        fn(d, 128, 108)
    else:
        k = king(mat, *box)
        if out == "06_text_select":
            c.alpha_composite(k, (80, 76))
        else:
            c.alpha_composite(k, ((S-k.width)//2, 62))
        d = ImageDraw.Draw(c)
        if sym == "hand":
            c.alpha_composite(hand_layer(72), (12,12))
        else:
            fn(d, 14, 14)
    c.save(os.path.join(PREV, out+".png"))

names = [s[0] for s in STATES]
def checker(size, cell=16):
    bg=Image.new("RGBA",(size,size),(255,255,255,255)); dd=ImageDraw.Draw(bg)
    for y in range(0,size,cell):
        for x in range(0,size,cell):
            if (x//cell+y//cell)%2==0: dd.rectangle((x,y,x+cell,y+cell),fill=(210,210,210,255))
    return bg
cols=6; rows=3
sheet=Image.new("RGBA",(S*cols,S*rows),(240,240,240,255))
for i,n in enumerate(names):
    bg=checker(S); bg.alpha_composite(Image.open(os.path.join(PREV,n+".png")))
    sheet.alpha_composite(bg,((i%cols)*S,(i//cols)*S))
sheet.save(os.path.join(PREV,"_sheet_full.png"))
print("done", len(names))
