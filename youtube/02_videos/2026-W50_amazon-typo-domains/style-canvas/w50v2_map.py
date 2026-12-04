#!/usr/bin/env python3
"""W50 v2 · the Cameroon map (frame 22), from Natural Earth (public domain): 1:50m grey shaded relief, 1:50m
countries, rivers and lakes, 1:10m populated places. Writes project/w50v2-assets/cameroon-relief.png (the full-bleed
relief layer) and style-canvas/cameroon-map.json (projected border path, neighbours' labels, city points), so the frame
keeps its borders and labels as live vectors and text.

    python3 w50v2_map.py <Natural Earth folder>    # holds GRAY_50M_SR/, ne_50m_admin_0_countries/, ...
"""
import json, os, sys
import shapefile
from PIL import Image, ImageDraw, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
NE = sys.argv[1]
W, H = 1920, 1080
LAT = (-0.4, 14.4)                       # the window: Cameroon (1.65°N–13.08°N, 8.5°E–16.2°E) with its neighbours
SPAN = (LAT[1] - LAT[0]) * W / H
LON = (12.35 - 0.40 * SPAN, 12.35 + 0.60 * SPAN)   # Cameroon's centre at x ≈ 770; the locator card takes the right


def P(lon, lat):
    return (lon - LON[0]) / (LON[1] - LON[0]) * W, (LAT[1] - lat) / (LAT[1] - LAT[0]) * H


def rings(shape):
    pts, parts = shape.points, list(shape.parts) + [len(shape.points)]
    return [pts[a:b] for a, b in zip(parts, parts[1:])]


def hexrgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


Image.MAX_IMAGE_PIXELS = None
# relief: crop the window (1/30° a pixel), scale to the frame
sr = Image.open(os.path.join(NE, 'GRAY_50M_SR', 'GRAY_50M_SR.tif'))
x0, x1 = (LON[0] + 180) * 30, (LON[1] + 180) * 30
y0, y1 = (90 - LAT[1]) * 30, (90 - LAT[0]) * 30
rel = sr.crop((int(x0), int(y0), int(x1) + 1, int(y1) + 1)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.8))

cs = shapefile.Reader(os.path.join(NE, 'ne_50m_admin_0_countries', 'ne_50m_admin_0_countries'))
land = Image.new('L', (W, H), 0)
cm = Image.new('L', (W, H), 0)
dl, dc = ImageDraw.Draw(land), ImageDraw.Draw(cm)
out = {'window': {'lon': LON, 'lat': LAT}, 'neighbours': [], 'border': '', 'others': ''}
for sh, rec in zip(cs.shapes(), cs.records()):
    name = rec['NAME']
    bx = sh.bbox
    if bx[2] < LON[0] - 1 or bx[0] > LON[1] + 1 or bx[3] < LAT[0] - 1 or bx[1] > LAT[1] + 1:
        continue
    d = ''
    for r in rings(sh):
        xy = [P(x, y) for x, y in r]
        dl.polygon(xy, fill=255)
        if name == 'Cameroon':
            dc.polygon(xy, fill=255)
        d += 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in xy) + ' Z'
    if name == 'Cameroon':
        out['border'] = d
    else:
        out['others'] += d
        lx, ly = P(rec['LABEL_X'], rec['LABEL_Y'])
        if 60 < lx < W - 60 and 60 < ly < H - 60:
            out['neighbours'].append({'name': name, 'x': round(lx), 'y': round(ly)})

# rivers and lakes
riv = Image.new('L', (W, H), 0)
dr = ImageDraw.Draw(riv)
rs = shapefile.Reader(os.path.join(NE, 'ne_50m_rivers_lake_centerlines', 'ne_50m_rivers_lake_centerlines'))
for sh in rs.shapes():
    for r in rings(sh):
        xy = [P(x, y) for x, y in r]
        if any(0 <= x <= W and 0 <= y <= H for x, y in xy):
            dr.line(xy, fill=255, width=2, joint='curve')
lk = shapefile.Reader(os.path.join(NE, 'ne_50m_lakes', 'ne_50m_lakes'))
lakes = Image.new('L', (W, H), 0)
dk = ImageDraw.Draw(lakes)
for sh in lk.shapes():
    for r in rings(sh):
        dk.polygon([P(x, y) for x, y in r], fill=255)

# colour: sea = the site navy, land = Amazon-dark lit by the relief, Cameroon = medium blue lit by the relief
import numpy as np
R = np.asarray(rel, dtype=np.float32) / 255.0                       # 0 dark slope … 1 lit slope, flat ≈ 0.7
shade = np.clip((R - 0.70) * 3.0 + 1.0, 0.40, 1.8)[..., None]
sea = np.array(hexrgb('#0B1220'), np.float32)
other = np.array(hexrgb('#1A2433'), np.float32)
cam = np.array(hexrgb('#1C6DB6'), np.float32) * 0.62 + np.array(hexrgb('#151C25'), np.float32) * 0.38
L = (np.asarray(land, np.float32) / 255)[..., None]
C = (np.asarray(cm.filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255)[..., None]
img = sea * (1 - L) + L * ((other * (1 - C) + cam * C) * shade)
rv = (np.asarray(riv.filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255)[..., None] * L * 0.32
lw = (np.asarray(lakes, np.float32) / 255)[..., None]
lb = np.array(hexrgb('#7CB7E8'), np.float32)
img = img * (1 - rv) + lb * rv
img = img * (1 - lw * 0.7) + lb * 0.35 * lw * 0.7 + sea * lw * 0.0
Image.fromarray(np.clip(img, 0, 255).astype('uint8')).save(os.path.join(HERE, 'project', 'w50v2-assets', 'cameroon-relief.png'), optimize=True)

pl = shapefile.Reader(os.path.join(NE, 'ne_10m_populated_places_simple', 'ne_10m_populated_places_simple'))
out['cities'] = []
for rec in pl.records():
    d = rec.as_dict()
    if d['adm0name'] == 'Cameroon' and d['name'] in ('Yaoundé', 'Douala'):
        x, y = P(d['longitude'], d['latitude'])
        out['cities'].append({'name': d['name'], 'lat': d['latitude'], 'lon': d['longitude'], 'x': round(x, 1), 'y': round(y, 1), 'capital': d['featurecla'] == 'Admin-0 capital'})
# the zoom window as a box on the Africa locator (lon/lat)
out['box'] = {'lon': LON, 'lat': LAT}
json.dump(out, open(os.path.join(HERE, 'cameroon-map.json'), 'w'))
print('window', [round(v, 2) for v in LON], LAT, 'cities', out['cities'], 'neighbours', [n['name'] for n in out['neighbours']])
