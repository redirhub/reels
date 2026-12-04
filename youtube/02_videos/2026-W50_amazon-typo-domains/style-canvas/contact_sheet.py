#!/usr/bin/env python3
"""Contact sheet: every film frame in order (run the builder and keyframes-check.py first).

    python3 contact_sheet.py                      # pass 1: order.txt, stills/ -> stills/w50-contact-sheet.png
    python3 contact_sheet.py order-v2.txt stills-v2 w50v2-contact-sheet.png
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER, STILLS, OUTN = (sys.argv[1:4] + ['order.txt', 'stills', 'w50-contact-sheet.png'][len(sys.argv[1:4]):])
names = open(os.path.join(HERE, ORDER)).read().split()
cols, W, H, pad, lab = 5, 576, 324, 16, 34
rows = (len(names) + cols - 1) // cols
im = Image.new('RGB', (cols * (W + pad) + pad, rows * (H + lab + pad) + pad), '#0B1426')
d = ImageDraw.Draw(im)
fp = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f = ImageFont.truetype(fp, 20) if os.path.exists(fp) else ImageFont.load_default()
for i, n in enumerate(names):
    x, y = pad + (i % cols) * (W + pad), pad + (i // cols) * (H + lab + pad)
    im.paste(Image.open(os.path.join(HERE, STILLS, n + '.png')).convert('RGB').resize((W, H), Image.LANCZOS), (x, y + lab))
    d.text((x, y + 6), f'{i + 1:02d}  {n.split("-", 1)[1]}', fill='#B9C6D8', font=f)
im.save(os.path.join(HERE, STILLS, OUTN))
print(len(names), 'frames', im.size)
