# -*- coding: utf-8 -*-
from PIL import Image
import numpy as np
from collections import deque
import os

DIR = r"C:\Users\stern\Doubao\chats\2026-12-06\new-chat\snowking-cursor"
SRC = os.path.join(DIR, "src")
OUT = os.path.join(DIR, "cut")
os.makedirs(OUT, exist_ok=True)

def flood_bg(img):
    a = np.array(img.convert("RGBA")).copy()
    h, w = a.shape[:2]
    visited = np.zeros((h, w), dtype=bool)
    q = deque()
    def is_bg(x, y):
        r, g, b = a[y, x, :3]
        return int(r) > 235 and int(g) > 235 and int(b) > 235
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

for name in ["a1","b","c","a2","d"]:
    im = Image.open(os.path.join(SRC, name+".png"))
    cut = flood_bg(im)
    bbox = cut.getbbox()
    if bbox: cut = cut.crop(bbox)
    cut.save(os.path.join(OUT, name+".png"))
    print(name, cut.size)
