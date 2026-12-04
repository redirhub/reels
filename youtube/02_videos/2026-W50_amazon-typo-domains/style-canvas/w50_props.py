"""Where Does It Go? · drawn editorial props, all in one style: a 3 px sepia line (on paper) or a 3 px pale line
(on night), flat fills, diagonal hatching for shade, nothing glossy. Each returns an inline SVG (or HTML) sized
in px, so frames place it with place(x, y, ...)."""
import json
import os

from w50_base import *  # noqa: F401,F403

GEO = '/tmp/claude-0/-home-user/4747f7cb-7200-5feb-9e5b-cb0b50477810/scratchpad/w50/geo/countries.geojson'
MAP_CACHE = os.path.join(HERE, 'africa-map.json')


def _ln(c=SEPIA, w=3):
    return f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"'


# ---------------------------------------------------------------- 1994: the garage
def garage(w=1100, h=640, word='Cadabra'):
    """A garage turned office: the up-and-over door behind, a desk made of a door on two trestles, an old CRT
    monitor, and a whiteboard with the company's first name on it (hand-lettered, the 1994 font)."""
    L = _ln()
    s = (f'<svg width="{w}" height="{h}" viewBox="0 0 1100 640" aria-hidden="true">'
         # garage door: ribbed panels
         f'<rect x="40" y="40" width="560" height="420" {L}></rect>'
         + ''.join(f'<line x1="40" y1="{40 + k * 70}" x2="600" y2="{40 + k * 70}" {_ln(SEPIA_LINE, 3)}></line>' for k in range(1, 6))
         + f'<line x1="300" y1="430" x2="340" y2="430" {L}></line>'
         # whiteboard
         f'<rect x="640" y="70" width="420" height="250" rx="6" fill="{PAPER_HI}" {L}></rect>'
         f'<line x1="660" y1="340" x2="1040" y2="340" {L}></line>'
         # desk: a door on trestles
         f'<rect x="120" y="470" width="760" height="26" fill="{PAPER_HI}" {L}></rect>'
         f'<path d="M180 496 L150 620 M180 496 L210 620 M820 496 L790 620 M820 496 L850 620" {L}></path>'
         # CRT monitor + keyboard
         f'<path d="M440 340 L500 362 L500 452 L440 474 Z" fill="{PAPER_HI}" {L}></path>'
         f'<rect x="250" y="330" width="210" height="150" rx="14" fill="{PAPER_HI}" {L}></rect>'
         f'<rect x="272" y="350" width="166" height="104" rx="8" {L}></rect>'
         f'<path d="M300 480 L290 470 M410 480 L420 470" {L}></path>'
         f'<rect x="520" y="440" width="220" height="30" rx="5" {L}></rect>'
         + ''.join(f'<line x1="{540 + k * 24}" y1="455" x2="{550 + k * 24}" y2="455" {_ln(SEPIA_LINE, 3)}></line>' for k in range(8))
         # a mug and a lamp
         + f'<path d="M640 470 L640 430 L680 430 L680 470 Z M680 440 Q700 440 700 452 Q700 464 680 462" {L}></path>'
         f'<path d="M930 470 L960 470 M945 470 L945 330 L1010 300 M995 290 L1040 320 L1010 340 Z" {L}></path>'
         f'<line x1="0" y1="620" x2="1100" y2="620" {L}></line>'
         + hatch(40, 460, 560, 0) + '</svg>')
    wb = (f'<div data-hand data-o="wbword" style="position: absolute; left: {640 * w / 1100:.0f}px; top: {120 * h / 640:.0f}px; width: {420 * w / 1100:.0f}px; text-align: center; '
          f'{HAND}; font-size: {96 * w / 1100:.0f}px; font-weight: 700; color: {SEPIA}">{word}</div>')
    return f'<div style="position: relative; width: {w}px; height: {h}px">{s}{wb}</div>'


# ---------------------------------------------------------------- the phone
def desk_phone(w=520):
    """A 1990s desk phone, handset lifted (the call where the name went wrong)."""
    L = _ln()
    return (f'<svg width="{w}" height="{w * 0.78:.0f}" viewBox="0 0 520 405" aria-hidden="true">'
            f'<path d="M70 250 Q80 190 150 185 L370 185 Q440 190 450 250 L470 360 Q472 385 445 385 L75 385 Q48 385 50 360 Z" fill="{PAPER_HI}" {L}></path>'
            + ''.join(f'<rect x="{180 + c * 58}" y="{232 + r * 40}" width="40" height="26" rx="6" {L}></rect>' for r in range(3) for c in range(3))
            + f'<path d="M95 120 Q100 60 160 52 L360 52 Q420 60 425 120 L425 140 Q425 160 400 160 L360 160 Q340 160 338 140 L336 118 L184 118 L182 140 Q180 160 160 160 L120 160 Q95 160 95 140 Z" fill="{PAPER_HI}" {L}></path>'
            f'<path d="M95 140 Q30 180 60 260" {_ln(SEPIA, 3)} stroke-dasharray="1 9"></path>'
            '</svg>')


def speech_bubble(old, new, w=640):
    """The bubble from the phone: the name as said, and what it sounds like."""
    return (f'<div style="position: relative; width: {w}px; box-sizing: border-box; padding: 34px 44px 40px; border-radius: 40px; background: {PAPER_HI}; '
            f'box-shadow: inset 0 0 0 3px {SEPIA}">'
            f'<div data-o="said" style="font-size: 44px; font-weight: 700; color: {SEPIA_MUTE}; text-decoration: line-through; text-decoration-thickness: 3px">“{old}”</div>'
            f'<div data-o="heard" style="font-size: 104px; font-weight: 800; letter-spacing: -0.03em; line-height: 1.05; color: {SEPIA}">“{new}”</div>'
            f'<div style="position: absolute; left: 70px; bottom: -34px; width: 0; height: 0; border-left: 26px solid rgba(0,0,0,0); border-right: 26px solid rgba(0,0,0,0); '
            f'border-top: 36px solid {SEPIA}"></div>'
            f'<div style="position: absolute; left: 74px; bottom: -28px; width: 0; height: 0; border-left: 22px solid rgba(0,0,0,0); border-right: 22px solid rgba(0,0,0,0); '
            f'border-top: 31px solid {PAPER_HI}"></div></div>')


# ---------------------------------------------------------------- the notepad and the hand
def notepad(lines, w=620, h=720, circle=None, strike=(), underline=None):
    """A yellow-free legal pad (paper, sepia rules), the shortlist hand-lettered in Caveat. circle / strike /
    underline mark lines by index; each mark is its own hook (circle, strike<k>, under)."""
    rows = []
    for k, t in enumerate(lines):
        deco = ''
        if k in strike:
            deco += f'<span data-o="strike{k}" style="position: absolute; left: -8px; right: -8px; top: 54%; height: 4px; border-radius: 2px; background: {SEPIA}"></span>'
        if underline == k:
            deco += f'<span data-o="under" style="position: absolute; left: -6px; right: -6px; bottom: 2px; height: 5px; border-radius: 3px; background: {SEPIA}"></span>'
        if circle == k:
            deco += (f'<svg data-o="circle" style="position: absolute; left: -34px; top: -16px; overflow: visible" width="{len(t) * 34 + 70}" height="104" viewBox="0 0 {len(t) * 34 + 70} 104" aria-hidden="true">'
                     f'<ellipse cx="{(len(t) * 34 + 70) / 2:.0f}" cy="52" rx="{(len(t) * 34 + 60) / 2:.0f}" ry="44" {_ln(SEPIA, 4)}></ellipse></svg>')
        rows.append(f'<div data-hand data-o="line{k}" style="position: relative; display: inline-block; align-self: flex-start; {HAND}; font-size: 66px; font-weight: 600; line-height: 1; color: {SEPIA}">{t}{deco}</div>')
    return (f'<div style="position: relative; width: {w}px; height: {h}px; box-sizing: border-box; padding: 120px 70px 0 110px; border-radius: 8px; '
            f'background: repeating-linear-gradient(0deg, rgba(201,183,154,0) 0 75px, rgba(201,183,154,0.55) 75px 77px) 0 40px, {PAPER_HI}; '
            f'box-shadow: 0 30px 60px rgba(0,0,0,0.35), inset 0 0 0 2px {SEPIA_LINE}">'
            f'<div style="position: absolute; left: 80px; top: 0; bottom: 0; width: 3px; background: {SEPIA_LINE}"></div>'
            f'<div style="position: absolute; left: 0; right: 0; top: 0; height: 52px; border-radius: 8px 8px 0 0; background: {SEPIA_SOFT}"></div>'
            f'<div style="display: flex; flex-direction: column; gap: 36px">{"".join(rows)}</div></div>')


def hand_pen(w=360):
    """A hand holding a pen, from the right: a hand only, never a face."""
    L = _ln()
    return (f'<svg width="{w}" height="{w * 0.72:.0f}" viewBox="0 0 360 260" aria-hidden="true">'
            f'<path d="M20 228 L150 98" stroke="{SEPIA}" stroke-width="12" stroke-linecap="round"></path>'
            f'<path d="M14 236 L28 220" stroke="{SEPIA}" stroke-width="5" stroke-linecap="round"></path>'
            f'<path d="M130 120 Q160 80 210 86 Q250 90 300 120 L360 140 L360 250 L250 250 Q200 245 170 210 Q150 190 128 170 Q115 158 122 140 Z" fill="{PAPER_HI}" {L}></path>'
            f'<path d="M160 150 Q190 150 205 170 M175 120 Q205 118 225 138 M150 182 Q170 185 182 200" {L}></path>'
            '</svg>')


def pen(w=360):
    """A fountain pen lying at an angle, nib down-left: the 1994 pen, with no hand drawn."""
    L = _ln()
    return (f'<svg width="{w}" height="{w * 0.5:.0f}" viewBox="0 0 360 180" aria-hidden="true">'
            f'<g>'
            f'<path d="M70 78 L290 78 Q306 78 306 90 Q306 102 290 102 L70 102 Z" fill="{PAPER_HI}" {L}></path>'
            f'<path d="M230 78 L230 102 M240 78 L240 102" {L}></path>'
            f'<path d="M70 78 L30 90 L70 102" fill="{SEPIA}" stroke="{SEPIA}" stroke-width="3" stroke-linejoin="round"></path>'
            f'<path d="M14 90 L30 90" stroke="{SEPIA}" stroke-width="4" stroke-linecap="round"></path>'
            f'<path d="M150 78 L150 64 L250 64" {L}></path></g></svg>')


def stamp_mark(text, color=SEPIA_SOFT, size=40, hook='stamp'):
    """An ink stamp (registered, kept): a ringed rectangle, slightly worn."""
    return (f'<div data-o="{hook}" style="display: inline-flex; align-items: center; gap: 14px; padding: 12px 26px; border-radius: 10px; '
            f'box-shadow: inset 0 0 0 4px {color}; {MONO}; font-size: {size}px; font-weight: 700; letter-spacing: 0.06em; color: {color}">{text}</div>')


# ---------------------------------------------------------------- the door (a redirect, explained)
def door_note(domain, w=420, note='The shop is over there →'):
    """A plain door with a name plate (the domain) and a paper note taped on it: the film's picture of a redirect."""
    L = _ln(INK_SOFT, 3)
    return (f'<div style="position: relative; width: {w}px; height: {w * 1.7:.0f}px">'
            f'<svg width="{w}" height="{w * 1.7:.0f}" viewBox="0 0 420 714" aria-hidden="true">'
            f'<rect x="20" y="20" width="380" height="680" rx="6" fill="{DEEP}" {L}></rect>'
            f'<rect x="60" y="70" width="300" height="250" rx="4" {L}></rect><rect x="60" y="370" width="300" height="290" rx="4" {L}></rect>'
            f'<circle cx="350" cy="380" r="12" {L}></circle></svg>'
            f'<div style="position: absolute; left: 50%; top: 30px; transform: translateX(-50%); padding: 10px 18px; border-radius: 6px; background: {NIGHT}; '
            f'box-shadow: inset 0 0 0 2px {INK_MUTE}; {MONO}; font-size: 26px; color: {INK}; white-space: nowrap">{domain}</div>'
            f'<div data-o="note" style="position: absolute; left: 56px; top: 210px; width: 308px; box-sizing: border-box; padding: 26px 24px 30px; background: {PAPER_HI}; '
            f'box-shadow: 0 16px 30px rgba(0,0,0,0.45); font-size: 40px; font-weight: 800; line-height: 1.12; letter-spacing: -0.01em; color: {SEPIA}">'
            f'<span style="position: absolute; left: 110px; top: -14px; width: 90px; height: 28px; background: rgba(244,239,230,0.75); box-shadow: inset 0 0 0 1px {SEPIA_LINE}"></span>{note}</div></div>')


# ---------------------------------------------------------------- the coin and the wallet
def coin(d=150, label=None):
    return (f'<div style="width: {d}px; height: {d}px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, {PAPER_HI} 0%, {SEPIA_LINE} 70%, {SEPIA_MUTE} 100%); '
            f'box-shadow: inset 0 0 0 6px {SEPIA_MUTE}, 0 16px 30px rgba(0,0,0,0.45); display: flex; align-items: center; justify-content: center; '
            f'font-size: {d * 0.46:.0f}px; font-weight: 800; color: {SEPIA}">{label or "¢"}</div>')


def wallet(w=320, mark='?'):
    """A plain wallet, nobody's: a question mark where a name would be."""
    L = _ln(INK_SOFT, 3)
    return (f'<div style="position: relative; width: {w}px; height: {w * 0.72:.0f}px">'
            f'<svg width="{w}" height="{w * 0.72:.0f}" viewBox="0 0 320 230" aria-hidden="true">'
            f'<path d="M20 50 Q20 30 40 30 L270 30 Q290 30 290 50 L290 200 Q290 220 270 220 L40 220 Q20 220 20 200 Z" fill="{DEEP}" {L}></path>'
            f'<path d="M210 95 L300 95 L300 155 L210 155 Q195 155 195 140 L195 110 Q195 95 210 95 Z" fill="{NIGHT}" {L}></path>'
            f'<circle cx="225" cy="125" r="9" {L}></circle><path d="M40 30 Q60 8 90 14 L250 14" {L}></path></svg>'
            f'<div style="position: absolute; left: 40px; top: 62px; width: 150px; text-align: center; font-size: 110px; font-weight: 800; color: {INK_SOFT}">{mark}</div></div>')


# ---------------------------------------------------------------- padlock
def padlock(size=64, color=TEAL, locked=True):
    shackle = f'M{size * 0.28:.0f} {size * 0.46:.0f} V{size * 0.3:.0f} a{size * 0.22:.0f} {size * 0.22:.0f} 0 0 1 {size * 0.44:.0f} 0 V{size * 0.46:.0f}' if locked else \
              f'M{size * 0.28:.0f} {size * 0.46:.0f} V{size * 0.3:.0f} a{size * 0.22:.0f} {size * 0.22:.0f} 0 0 1 {size * 0.44:.0f} 0 V{size * 0.2:.0f}'
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-hidden="true">'
            f'<path d="{shackle}" fill="none" stroke="{color}" stroke-width="{size * 0.09:.1f}" stroke-linecap="round"></path>'
            f'<rect x="{size * 0.16:.0f}" y="{size * 0.44:.0f}" width="{size * 0.68:.0f}" height="{size * 0.48:.0f}" rx="{size * 0.1:.0f}" fill="{color}"></rect></svg>')


# ---------------------------------------------------------------- the map (Natural Earth, public domain)
def _africa_paths():
    if os.path.exists(MAP_CACHE):
        return json.load(open(MAP_CACHE))
    d = json.load(open(GEO))
    feats = [f for f in d['features'] if f['properties']['CONTINENT'] == 'Africa' or f['properties']['NAME'] in ('Spain', 'Portugal', 'Italy', 'Greece', 'Saudi Arabia', 'Yemen', 'Oman', 'Israel', 'Jordan', 'Turkey')]
    out = []
    for f in feats:
        g = f['geometry']
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        rings = [p[0] for p in polys]
        out.append({'name': f['properties']['NAME'], 'rings': [[(round(x, 2), round(y, 2)) for x, y in r] for r in rings]})
    json.dump(out, open(MAP_CACHE, 'w'))
    return out


def africa_map(w=1000, h=900, focus='Cameroon', lon=(-20, 55), lat=(-36, 40), ink=SEPIA, fill=PAPER_HI, focus_fill=DEEP, hook='cm'):
    """Africa from Natural Earth (1:110m, public domain), equirectangular, drawn in the props' line style; the focus
    country filled. lon/lat set the window (zoomed in for the Cameroon frame)."""
    def P(x, y):
        return (x - lon[0]) / (lon[1] - lon[0]) * w, (lat[1] - y) / (lat[1] - lat[0]) * h
    paths = []
    for c in _africa_paths():
        d = ''.join('M' + ' L'.join(f'{P(x, y)[0]:.1f} {P(x, y)[1]:.1f}' for x, y in r) + ' Z' for r in c['rings'])
        if c['name'] == focus:
            paths.append(f'<path data-o="{hook}" d="{d}" fill="{focus_fill}" stroke="{ink}" stroke-width="3" stroke-linejoin="round"></path>')
        else:
            paths.append(f'<path d="{d}" fill="{fill}" stroke="{ink}" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.75"></path>')
    focus_paths = [p for p in paths if f'data-o="{hook}"' in p]
    rest = [p for p in paths if p not in focus_paths]
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="display: block">{"".join(rest)}{"".join(focus_paths)}</svg>'


def project(lonlat, w, h, lon, lat):
    x, y = lonlat
    return (x - lon[0]) / (lon[1] - lon[0]) * w, (lat[1] - y) / (lat[1] - lat[0]) * h


# ---------------------------------------------------------------- the 2018 trap: tiny doors and a drawn fake warning
def tiny_door(w=34, lit=False):
    c = RED if lit else INK_MUTE
    return (f'<svg width="{w}" height="{w * 1.4:.0f}" viewBox="0 0 34 48" aria-hidden="true">'
            f'<path d="M4 46 V14 a13 13 0 0 1 26 0 V46 Z" fill="{NIGHT}" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"></path>'
            f'<circle cx="24" cy="30" r="2" fill="{c}"></circle></svg>')


def fake_warning(w=620):
    """A generic fake 'virus' warning, drawn: no real page, no real brand; tagged Illustration."""
    return (f'<div style="position: relative; width: {w}px; box-sizing: border-box; border-radius: 16px; background: #FFFFFF; overflow: hidden; '
            f'box-shadow: 0 40px 90px rgba(0,0,0,0.6), 0 0 0 4px {RED}">'
            f'<div style="height: 64px; background: {RED}; display: flex; align-items: center; padding: 0 26px; gap: 14px">'
            f'<span style="width: 34px; height: 34px; border-radius: 50%; background: #FFFFFF; color: {RED}; font-size: 26px; font-weight: 800; display: flex; align-items: center; justify-content: center">!</span>'
            f'<span style="font-size: 30px; font-weight: 800; color: #FFFFFF; letter-spacing: 0.02em">WARNING</span></div>'
            f'<div style="padding: 30px 32px 34px; display: flex; flex-direction: column; gap: 18px">'
            f'<span style="font-size: 44px; font-weight: 800; line-height: 1.1; color: #181D27">Your computer may be infected</span>'
            f'<span style="font-size: 26px; line-height: 1.35; color: #475467">Call support now. Do not close this window.</span>'
            f'<div style="display: flex; gap: 14px"><span style="padding: 12px 22px; border-radius: 10px; background: {RED}; color: #FFFFFF; font-size: 24px; font-weight: 700">Scan now</span>'
            f'<span style="padding: 12px 22px; border-radius: 10px; box-shadow: inset 0 0 0 2px #D0D5DD; color: #344054; font-size: 24px; font-weight: 700">Call</span></div></div>'
            f'<div style="position: absolute; right: 18px; top: 11px; padding: 6px 12px; border-radius: 6px; background: #181D27; color: #FFFFFF; font-size: 24px; font-weight: 700; letter-spacing: 0.1em">ILLUSTRATION</div></div>')


def cm_pill(lit=False):
    """One lookalike .cm domain in the 2018 trap grid: a pill with the name hidden, only the ending shown."""
    c = RED if lit else INK_MUTE
    return (f'<div style="width: 140px; height: 42px; box-sizing: border-box; border-radius: 999px; box-shadow: inset 0 0 0 2px {c}; '
            f'display: flex; align-items: center; justify-content: center; {MONO}; font-size: 24px; font-weight: 600; color: {c}">••••.cm</div>')
