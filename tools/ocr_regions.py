
from PIL import Image
import subprocess, os
im = Image.open("entry.png")
regions = {
 "title_your_melody": (60, 160, 964, 240),
 "kicker": (60, 90, 964, 135),
 "notes_row": (260, 540, 900, 620),
 "melody_label": (300, 720, 724, 760),
 "melody_number": (300, 760, 724, 850),
 "footer": (60, 865, 964, 950),
}
os.makedirs("/tmp/ocr", exist_ok=True)
for name,(x0,y0,x1,y1) in regions.items():
    c = im.crop((x0,y0,x1,y1))
    c = c.resize((c.width*2, c.height*2), Image.LANCZOS)
    p = f"/tmp/ocr/{name}.png"; c.save(p)
    out = subprocess.run(["tesseract", p, "stdout", "--psm", "7"], capture_output=True, text=True).stdout.strip()
    print(f"{name:20s} -> {out!r}")
