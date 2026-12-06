# -*- coding: utf-8 -*-
from PIL import Image
import numpy as np
from collections import deque
import os

DIR = r"C:\Users\stern\Doubao\chats\2026-12-06\new-chat\snowking-cursor"
SRC = os.path.join(DIR, "src2")
OUT = os.path.join(DIR, "cut2")
os.makedirs(OUT, exist_ok=True)

# (文件, 段上下界 y0,y1)  按从上到下
JOBS = [
    ("p1", [(23,392),(447,823),(864,1235),(1285,1648)]),
    ("p2", [(50,369),(468,832),(898,1244),(1304,1670)]),
    ("p3", [(0,317),(391,751),(835,1187),(1246,1606)]),
    ("p4", [(32,381),(456,816),(863,1229),(1321,1632)]),
    ("p5", [(0,381)]),
]

def flood_bg(img):
    a = np.array(img.convert("RGBA")).copy()
    h, w = a.shape[:2]
    visited = np.zeros((h, w), dtype=bool)
    q = deque()
    def is_bg(x, y):
        r, g, b = a[y, x, :3]
        return int(r) > 225 and int(g) > 225 and int(b) > 225
    for x in range(w):
        for y in (0, h-1):
            if is_bg(x, y) and not visited[y, x]:
                q.append((x, y)); visited[y, x] = True
    for y in range(h):
        for x in (0, w-1):
            if is_bg(x, y) and not visited[y, x]:
                q.append((x, y)); visited[y, x] = True
    while q:
        x, y = q.popleft(); a[y, x, 3] = 0
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nx, ny = x+dx, y+dy
            if 0 <= nx < w and 0 <= ny < h and not visited[ny, nx] and is_bg(nx, ny):
                visited[ny, nx] = True; q.append((nx, ny))
    return Image.fromarray(a, "RGBA")

n = 0
for p, bands in JOBS:
    im = Image.open(os.path.join(SRC, p+".png")).convert("RGBA")
    for (y0, y1) in bands:
        n += 1
        seg = im.crop((0, y0, im.width, y1+1))
        cut = flood_bg(seg)
        bbox = cut.getbbox()
        if bbox: cut = cut.crop(bbox)
        name = "e%02d.png" % n
        cut.save(os.path.join(OUT, name))
        print(name, cut.size)
print("total", n)
