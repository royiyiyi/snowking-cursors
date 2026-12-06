# -*- coding: utf-8 -*-
"""把 256 预览位图打包为多分辨率 Windows .cur（PNG 帧，含热点）。"""
from PIL import Image
import os, struct, io

DIR = r"C:\Users\stern\Doubao\chats\2026-12-06\new-chat\snowking-cursor"
PREV = os.path.join(DIR, "preview")
OUT = os.path.join(DIR, "cursors")
os.makedirs(OUT, exist_ok=True)

SIZES = [32, 48, 64, 128, 256]

# 预览图, 输出 .cur, 热点(x,y @256)
CURSORS = [
    ("01_normal_select.png",        "normal_select.cur",            (14, 14)),
    ("02_help_select.png",          "help_select.cur",             (18, 18)),
    ("03_working_bg.png",           "working_in_background.cur",    (128,108)),
    ("04_busy.png",                 "busy.cur",                     (128,108)),
    ("05_precision.png",            "precision_select.cur",         (128,108)),
    ("06_text_select.png",          "text_select.cur",              (54, 40)),
    ("07_handwriting.png",          "handwriting.cur",              (22, 22)),
    ("08_unavailable.png",          "unavailable.cur",              (128,108)),
    ("09_vertical.png",             "vertical_resize.cur",          (128,108)),
    ("10_horizontal.png",           "horizontal_resize.cur",        (128,108)),
    ("11_diag_nwse.png",            "diagonal_resize_nwse.cur",     (128,108)),
    ("12_diag_nesw.png",            "diagonal_resize_nesw.cur",     (128,108)),
    ("13_move.png",                 "move.cur",                     (128,108)),
    ("14_alternate.png",            "alternate_select.cur",         (18, 18)),
    ("15_link_select.png",          "link_select.cur",              (18, 18)),
    ("16_location.png",             "location_select.cur",          (18, 18)),
    ("17_person.png",               "person_select.cur",            (128,108)),
]

def encode_cur(base_img, hot256, sizes):
    frames = []
    for sz in sizes:
        frame = base_img.resize((sz, sz), Image.LANCZOS)
        buf = io.BytesIO()
        frame.save(buf, format="PNG")
        hx = round(hot256[0] * sz / 256)
        hy = round(hot256[1] * sz / 256)
        frames.append((sz, hx, hy, buf.getvalue()))
    n = len(frames)
    header = struct.pack("<HHH", 0, 2, n)
    entries = b""
    images = b""
    offset = 6 + 16 * n
    for sz, hx, hy, png in frames:
        wb = 0 if sz == 256 else sz
        hb = 0 if sz == 256 else sz
        entries += struct.pack("<BBBBHHII", wb, hb, 0, 0, hx, hy, len(png), offset)
        images += png
        offset += len(png)
    return header + entries + images

for src, out, hot in CURSORS:
    base = Image.open(os.path.join(PREV, src)).convert("RGBA")
    data = encode_cur(base, hot, SIZES)
    p = os.path.join(OUT, out)
    with open(p, "wb") as f:
        f.write(data)
    print(f"{out}: {len(data)} bytes, hot={hot}, frames={SIZES}")

print("CUR dir:", OUT)
