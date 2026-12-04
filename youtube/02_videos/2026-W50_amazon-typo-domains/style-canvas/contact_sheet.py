#!/usr/bin/env python3
"""Gate 4: stills/w50-contact-sheet.png, every film frame in order (run build_frames.py and keyframes-check.py first)."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
names = open(os.path.join(HERE, 'order.txt')).read().split()
cols, W, H, pad, lab = 5, 576, 324, 16, 34
rows = (len(names) + cols - 1) // cols
im = Image.new('RGB', (cols * (W + pad) + pad, rows * (H + lab + pad) + pad), '#0B1426')
d = ImageDraw.Draw(im)
fp = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f = ImageFont.truetype(fp, 20) if os.path.exists(fp) else ImageFont.load_default()
for i, n in enumerate(names):
    x, y = pad + (i % cols) * (W + pad), pad + (i // cols) * (H + lab + pad)
    im.paste(Image.open(os.path.join(HERE, 'stills', n + '.png')).convert('RGB').resize((W, H), Image.LANCZOS), (x, y + lab))
    d.text((x, y + 6), f'{i + 1:02d}  {n[4:]}', fill='#B9C6D8', font=f)
im.save(os.path.join(HERE, 'stills', 'w50-contact-sheet.png'))
print(len(names), 'frames', im.size)
