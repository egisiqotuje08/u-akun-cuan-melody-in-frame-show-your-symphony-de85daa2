#!/usr/bin/env python3
"""Zoom a region of a PNG as ASCII art for visual inspection."""
import sys
from PIL import Image

path = sys.argv[1]
x0, y0, x1, y1 = (int(v) for v in sys.argv[2:6])
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 100
im = Image.open(path).convert("L")
crop = im.crop((x0, y0, x1, y1))
w, h = crop.size
rows = max(1, int(cols * (h / w) * 0.5))
crop = crop.resize((cols, rows), Image.LANCZOS)
p = crop.load()
ramp = " .:-=+*#%@"
for r in range(rows):
    line = ""
    for c in range(cols):
        v = p[c, r]
        line += ramp[min(9, (255 - v) * 10 // 256)]
    print(line)
