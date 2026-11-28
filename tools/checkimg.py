#!/usr/bin/env python3
"""Inspection helper for entry.png: ASCII preview, ink stats, region OCR."""
import sys
from PIL import Image
import numpy as np

path = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
im = Image.open(path).convert("RGB")
print("size", im.size, "mode", im.mode)
a = np.asarray(im).astype(np.int16)
lum = a.mean(axis=2)
dark = (lum < 140)

# ASCII preview, 96 cols
cols, rows = 96, 48
h, w = lum.shape
out = []
for r in range(rows):
    line = ""
    for c in range(cols):
        block = dark[r*h//rows:(r+1)*h//rows, c*w//cols:(c+1)*w//cols]
        d = block.mean()
        line += " " if d < 0.02 else ("." if d < 0.15 else ("+" if d < 0.45 else "#"))
    out.append(line)
print("\n".join(out))

print("\nink coverage %.3f" % dark.mean())
# edge safety: any dark pixel within 24px of border?
print("dark within 24px border:", bool(dark[:24, :].any() or dark[-24:, :].any() or dark[:, :24].any() or dark[:, -24:].any()))

# row profile of dark counts (find bands)
rowsum = dark.sum(axis=1)
bands = []
inb = False
for y, v in enumerate(rowsum):
    if v > 0 and not inb:
        start = y; inb = True
    elif v == 0 and inb:
        bands.append((start, y-1)); inb = False
if inb: bands.append((start, len(rowsum)-1))
print("horizontal ink bands (y0,y1,height):")
for b in bands:
    print("  ", b, b[1]-b[0]+1)
