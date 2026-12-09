"""Where Does It Go? · the series system, v3 (W50 pass 3, Leo's picks of 2026-12-08).

What changed from v2 (w50v2_base.py, kept for comparison):
- Inter only, domains included (Inter Medium), 1-3 words a frame.
- Neutral rooms: warm white or mist (light) and charcoal lead; navy only for trace moments; paper only for 1994.
- One soft-3D object language, built here from scratch: rounded forms, a matte-gloss finish (a white sheen from the
  top left, a soft shade to the bottom right), one key light from the top left, soft contact shadows. Colours come
  only from Leo's 16 (plus white, and Amazon's own dark card). The Fluent 3D phone, padlock and magnifier and the
  Storyset computer sit in the same light.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- Leo's 16 colours (prompt §4.2)
WARM, MIST, CHAR, GRAPH, PAPER, INK = '#F7F5F0', '#E7E9EE', '#17181C', '#2A2D34', '#F4EFE6', '#5B4636'
BERRY, VIOLET, SAGE, SAND, SKY = '#D6336C', '#6E5BA8', '#8BBF7A', '#E8C27A', '#7CB7E8'
BLUE, NAVY, ORANGE, TEAL, RED = '#1C6DB6', '#0B1220', '#EB6C20', '#20A795', '#E5484D'
WHITE = '#FFFFFF'
AMZ = '#151C25'          # Amazon's own dark card (v2, kept as Leo asked: "as in v2")
SERIES_HEX = 'F7F5F0 E7E9EE 17181C 2A2D34 F4EFE6 5B4636 D6336C 6E5BA8 8BBF7A E8C27A 7CB7E8 1C6DB6 0B1220 EB6C20 20A795 E5484D 151C25'

F = "font-family: 'Inter', system-ui, sans-serif"
FONTS = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&amp;display=swap'

A = 'w50v2-assets/'
AMAZON_LOGO = A + 'amazon-logo-reversed.svg'
RH_LOGO = 'w50-assets/redirhub-logo-white.svg'
COMPUTER = A + 'storyset-retro-computer-pana.svg'


def page(title, body, w=1920, h=1080):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="{FONTS}">
<style>
body{{margin:0}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
"""


# ---------------------------------------------------------------- rooms
_NOISE = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'>"
          "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/>"
          "<feColorMatrix values='0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0.9 0'/></filter>"
          "<rect width='100%25' height='100%25' filter='url(%23n)'/></svg>")


def grain(opacity):
    """Fine grain over every gradient, so YouTube's encoder doesn't band it (Leo's mistake list #5)."""
    return (f'<div data-bg style="position: absolute; inset: 0; pointer-events: none; background-image: url(&quot;{_NOISE}&quot;); '
            f'background-size: 240px 240px; opacity: {opacity}; mix-blend-mode: overlay"></div>')


# room: (background, text colour, secondary text, grain, kind) · kind feeds the rooms split
ROOMS = {
    'warm': (f'radial-gradient(90% 80% at 30% 20%, rgba(255,255,255,0.9) 0%, rgba(255,255,255,0) 70%), {WARM}', CHAR, GRAPH, 0.05, 'light'),
    'mist': (f'radial-gradient(90% 80% at 30% 20%, rgba(255,255,255,0.7) 0%, rgba(255,255,255,0) 70%), {MIST}', CHAR, GRAPH, 0.05, 'light'),
    'white': (WHITE, CHAR, GRAPH, 0.03, 'light'),
    'char': (f'radial-gradient(80% 70% at 30% 15%, rgba(255,255,255,0.06) 0%, rgba(255,255,255,0) 70%), {CHAR}', WHITE, MIST, 0.05, 'charcoal'),
    'graph': (f'radial-gradient(80% 70% at 30% 15%, rgba(255,255,255,0.07) 0%, rgba(255,255,255,0) 70%), {GRAPH}', WHITE, MIST, 0.05, 'charcoal'),
    'paper': (f'radial-gradient(80% 70% at 30% 20%, rgba(255,255,255,0.6) 0%, rgba(255,255,255,0) 70%), {PAPER}', INK, INK, 0.06, 'paper'),
    'navy': (f'radial-gradient(60% 55% at 50% 38%, rgba(28,109,182,0.10) 0%, rgba(28,109,182,0) 100%), {NAVY}', WHITE, SKY, 0.04, 'navy'),
}


def frame(room, inner, extra='', under=''):
    bg, fg, _, g, kind = ROOMS[room]
    return (f'<div{extra} data-room="{kind}" style="width: 1920px; height: 1080px; box-sizing: border-box; position: relative; overflow: hidden; '
            f'background: {bg}; {F}; color: {fg}; font-feature-settings: \'tnum\' 1, \'cv11\' 1">\n{under}{inner}\n{grain(g)}\n</div>')


def fg2(room):
    return ROOMS[room][2]


def place(x, y, html, extra=''):
    return f'<div{extra} style="position: absolute; left: {x}px; top: {y}px">{html}</div>'


def word(text, x, y, size=120, color=None, w=1680, weight=800, extra='', align='left', ls=None, lh=1.0, hook='cap'):
    """Big words: Inter at tight tracking (Inter Display isn't in the repo; Inter ExtraBold, -0.04 em stands in)."""
    c = f' color: {color};' if color else ''
    t = ls if ls is not None else (-0.045 if size >= 90 else -0.03 if size >= 50 else -0.01)
    return (f'<div data-o="{hook}"{extra} style="position: absolute; left: {x}px; top: {y}px; width: {w}px; font-size: {size}px; font-weight: {weight}; '
            f'line-height: {lh}; letter-spacing: {t}em;{c} text-align: {align}">{text}</div>')


def small(text, x, y, size=30, color=None, w=900, weight=600, extra='', align='left', ls=0.0):
    c = f' color: {color};' if color else ''
    return (f'<div{extra} style="position: absolute; left: {x}px; top: {y}px; width: {w}px; font-size: {size}px; font-weight: {weight}; '
            f'line-height: 1.25; letter-spacing: {ls}em;{c} text-align: {align}">{text}</div>')


def kicker(text, x=120, y=110, color=SKY):
    return f'<div style="position: absolute; left: {x}px; top: {y}px; font-size: 28px; font-weight: 700; letter-spacing: 0.18em; color: {color}">{text}</div>'


def chip(text, x, y, fg=GRAPH, bg='rgba(255,255,255,0.7)', size=30, hook=''):
    return (f'<div{hook} style="position: absolute; left: {x}px; top: {y}px; padding: 10px 22px; border-radius: 999px; background: {bg}; '
            f'box-shadow: 0 6px 16px rgba(0,0,0,0.10); font-size: {size}px; font-weight: 700; letter-spacing: 0.02em; color: {fg}; '
            f'font-variant-numeric: tabular-nums; white-space: nowrap">{text}</div>')


# ---------------------------------------------------------------- the soft-3D language
SHEEN = 'linear-gradient(145deg, rgba(255,255,255,0.42) 0%, rgba(255,255,255,0.06) 38%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.16) 100%)'


def lift(depth=1.0):
    """A soft object's own light: a bright top lip, a shaded underside, and a lifted drop shadow."""
    return (f'box-shadow: inset 0 3px 0 rgba(255,255,255,0.55), inset 0 -{8 * depth:.0f}px {16 * depth:.0f}px rgba(0,0,0,0.14), '
            f'0 {26 * depth:.0f}px {44 * depth:.0f}px -{14 * depth:.0f}px rgba(0,0,0,0.32), 0 {6 * depth:.0f}px {10 * depth:.0f}px rgba(0,0,0,0.08)')


def contact(x, y, w, h=40, a=0.28):
    """A soft contact shadow under an object resting on the floor of the frame."""
    return (f'<div data-bg style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; border-radius: 50%; '
            f'background: radial-gradient(closest-side, rgba(0,0,0,{a}) 0%, rgba(0,0,0,0) 100%)"></div>')


def slab(w, h, color, radius=28, inner='', extra_style='', depth=1.0, hook=''):
    """The base soft-3D form: a rounded slab, matte-gloss, lit from the top left."""
    return (f'<div{hook} style="position: relative; width: {w}px; height: {h}px; box-sizing: border-box; border-radius: {radius}px; '
            f'background: {SHEEN}, {color}; {lift(depth)}; {extra_style}">{inner}</div>')


def emoji(name, size=220, hook=''):
    h = f' data-o="{hook}"' if hook else ''
    return (f'<img{h} src="{A}fluent-{name}.png" alt="" style="display: block; width: {size}px; height: {size}px; '
            f'filter: drop-shadow(0 22px 22px rgba(0,0,0,0.28))">')


def computer(w=720):
    return f'<img src="{COMPUTER}" alt="" style="display: block; width: {w}px; height: {w}px">'


# ---------------------------------------------------------------- series devices
def address_bar(text, w=900, size=56, dark=False, cursor=True, hook='', tail='', clip=''):
    """Minimal and unbranded; the domain in Inter Medium; a trace-blue caret. tail: extra text after the domain.
    clip: a write-in hook on the text (data-clipx), so the film can type it."""
    bg = GRAPH if dark else WHITE
    fg = WHITE if dark else CHAR
    cur = (f'<span data-o="caret" style="display: inline-block; width: 4px; height: {size * 1.1:.0f}px; margin-left: 8px; background: {BLUE}; '
           f'vertical-align: -0.2em"></span>') if cursor else ''
    return (f'<div{hook} style="width: {w}px; height: {size * 2:.0f}px; box-sizing: border-box; padding: 0 {size * 0.75:.0f}px; border-radius: {size:.0f}px; '
            f'background: {SHEEN}, {bg}; {lift(0.8)}; display: flex; align-items: center; overflow: hidden">'
            f'<span{f" data-clipx=\"{clip}\"" if clip else ""} style="display: inline-block; font-size: {size}px; font-weight: 500; letter-spacing: -0.01em; color: {fg}; white-space: nowrap">{text}{tail}</span>{cur}</div>')


def thread(pts, hook='t', width=7, end=None, color=BLUE, x_bleed=False):
    """The thread, as in v1-v2: a trace-blue line that draws hop by hop. end: arrive / home (teal) / dead (red)."""
    x0 = min(p[0] for p in pts) - 40
    y0 = min(p[1] for p in pts) - 40
    W = max(p[0] for p in pts) + 40 - x0
    H = max(p[1] for p in pts) + 40 - y0
    d = f'M{pts[0][0] - x0:.1f} {pts[0][1] - y0:.1f}'
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        mx = (ax + bx) / 2
        d += f' C{mx - x0:.1f} {ay - y0:.1f} {mx - x0:.1f} {by - y0:.1f} {bx - x0:.1f} {by - y0:.1f}'
    ex, ey = pts[-1][0] - x0, pts[-1][1] - y0
    tip = {'arrive': f'<circle data-o="{hook}end" cx="{ex:.1f}" cy="{ey:.1f}" r="{width * 1.8:.1f}" fill="{WHITE}" stroke="{color}" stroke-width="{width * 0.9:.1f}"></circle>',
           'home': f'<circle data-o="{hook}end" cx="{ex:.1f}" cy="{ey:.1f}" r="{width * 2:.1f}" fill="{TEAL}"></circle>',
           'dead': f'<circle data-o="{hook}end" cx="{ex:.1f}" cy="{ey:.1f}" r="{width * 2.8:.1f}" fill="{RED}"></circle>'}.get(end, '')
    bleed = ' data-bg' if x_bleed or pts[0][0] < 0 else ''
    return (f'<svg{bleed} style="position: absolute; left: {x0:.0f}px; top: {y0:.0f}px; overflow: visible" width="{W:.0f}" height="{H:.0f}" aria-hidden="true" fill="none">'
            f'<path data-draw="{hook}" d="{d}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"></path>{tip}</svg>')


def amazon_card(w=440, h=240, hook=''):
    """Amazon's official reversed logo file, unaltered, on Amazon's dark card. Whole-card moves only."""
    return (f'<div{hook} data-brand="amazon" style="width: {w}px; height: {h}px; box-sizing: border-box; border-radius: {max(20, h * 0.12):.0f}px; '
            f'background: {SHEEN}, {AMZ}; {lift(1.0)}; display: flex; align-items: center; justify-content: center">'
            f'<img src="{AMAZON_LOGO}" alt="Amazon" style="display: block; width: {int(w * 0.6)}px; height: auto; margin-top: {h * 0.06:.0f}px"></div>')


def record_card(rows, w=820, hook='', source='Registry lookup · Verisign and MarkMonitor RDAP'):
    r = ''.join(f'<div style="display: flex; gap: 26px; padding: 16px 0; border-top: 2px solid {MIST}"><span style="width: 220px; flex: none; font-size: 24px; '
                f'font-weight: 700; letter-spacing: 0.1em; color: {GRAPH}; opacity: 0.7">{a}</span><span style="font-size: 36px; font-weight: 600; '
                f'color: {CHAR}; font-variant-numeric: tabular-nums">{b}</span></div>' for a, b in rows)
    return slab(w, None or 0, WHITE, 22, inner=(
        f'<div style="padding: 30px 40px 26px"><div style="font-size: 24px; font-weight: 800; letter-spacing: 0.18em; color: {BLUE}; margin-bottom: 14px">DOMAIN RECORD</div>'
        f'{r}<div style="margin-top: 14px; font-size: 22px; font-weight: 600; color: {GRAPH}; opacity: 0.6">{source}</div></div>'),
        extra_style='height: auto', hook=hook)


def trace_stamp(x, y, text='Traced Dec 3, 2026 · Washington, D.C.', color=GRAPH):
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; display: inline-flex; align-items: center; gap: 12px; font-size: 26px; font-weight: 600; '
            f'color: {color}; opacity: 0.8; white-space: nowrap; font-variant-numeric: tabular-nums"><span style="width: 12px; height: 12px; border-radius: 50%; '
            f'background: {BLUE}"></span>{text}</div>')


def chapter_card(num, title, motif='', kicker_text=None):
    """The series signature (v1-v2 layout kept): the thread ties off at the chapter number; Inter now."""
    knot = (f'<div style="position: absolute; left: 508px; top: 528px; width: 28px; height: 28px; border-radius: 50%; background: {WHITE}; '
            f'box-shadow: 0 0 0 7px {BLUE}"></div>')
    return frame('char', motif + kicker('WHERE DOES IT GO? · #1', y=120, color=MIST)
                 + thread([(-40, 560), (520, 542)], hook='ct', width=7) + knot
                 + f'<div style="position: absolute; left: 580px; top: 384px; font-size: 34px; font-weight: 700; letter-spacing: 0.2em; color: {SKY}">{kicker_text or f"CHAPTER {num}"}</div>'
                 + word(title, 580, 440, size=100, color=WHITE, w=1220, hook='ctitle'))


def rh_logo(w=220):
    return f'<img data-logo src="{RH_LOGO}" alt="RedirHub" style="display: block; width: {w}px; height: auto">'


# ---------------------------------------------------------------- Leo's picks, built from scratch
def name_tag(lines, w=680, hook=''):
    """D1 · the HELLO sticker: a Berry band, a white write-in field holding up to three names, one under the other.
    lines: [(name, state)] with state '' (written), 'x' (crossed out: one clean red pen line through the word) or
    'off' (not written yet: kept in the layout, hidden, so every frame of the tag has the same size). Hooks for the
    film: each name writes in left to right (data-clipx="n<i>"), each cross-out draws (data-draw="x<i>")."""
    band_h = int(w * 0.26)
    row = int(w * 0.17)
    body_h = row * len(lines) + int(w * 0.08)
    band = (f'<div style="height: {band_h}px; border-radius: {w * 0.05:.0f}px {w * 0.05:.0f}px 0 0; background: {SHEEN}, {BERRY}; display: flex; flex-direction: column; '
            f'align-items: center; justify-content: center"><span style="font-size: {w * 0.11:.0f}px; font-weight: 900; letter-spacing: 0.06em; color: {WHITE}; line-height: 1">HELLO</span>'
            f'<span style="font-size: {w * 0.042:.0f}px; font-weight: 600; letter-spacing: 0.04em; color: {WHITE}; margin-top: {w * 0.012:.0f}px">my name is</span></div>')
    rows = ''
    for i, (name, state) in enumerate(lines):
        vis = 'visibility: hidden; ' if state == 'off' else ''
        fs = w * 0.105
        tw = len(name) * fs * 0.56
        x0, x1 = (w - tw) / 2 - 14, (w + tw) / 2 + 14
        cross = (f'<svg style="position: absolute; left: 0; top: 0; overflow: visible" width="{w}" height="{row}" aria-hidden="true" fill="none">'
                 f'<path data-draw="x{i}" d="M{x0:.0f} {row * 0.54:.0f} L{x1:.0f} {row * 0.5:.0f}" stroke="{RED}" stroke-width="{w * 0.012:.1f}" stroke-linecap="round"></path></svg>') if state == 'x' else ''
        rows += (f'<div style="{vis}position: relative; height: {row}px; display: flex; align-items: center; justify-content: center">'
                 f'<span data-clipx="n{i}" style="display: inline-block; font-size: {fs:.0f}px; font-weight: 600; letter-spacing: -0.02em; color: {CHAR}">{name}</span>{cross}</div>')
    body = f'<div style="padding: {w * 0.04:.0f}px 0">{rows}</div>'
    return slab(w, band_h + body_h, WHITE, w * 0.05, inner=band + body, hook=hook)


def dictionary(w=1100):
    """D3 · the open book: two soft pages over a Sage cover, the entry highlighted in Sand."""
    h = int(w * 0.5)
    page_l = slab(w // 2 - 6, h, WHITE, 18, depth=0.6, extra_style=f'border-radius: 22px 6px 6px 22px; background: linear-gradient(90deg, {WHITE} 80%, {MIST} 100%)',
                  inner=''.join(f'<div style="position: absolute; left: 60px; top: {70 + k * 46}px; width: {w * 0.36 - k * 20:.0f}px; height: 12px; border-radius: 6px; background: {MIST}"></div>' for k in range(8)))
    entry = (f'<div style="position: absolute; left: 56px; top: 90px; width: {w * 0.4:.0f}px">'
             f'<div style="font-size: {w * 0.06:.0f}px; font-weight: 800; letter-spacing: -0.02em; color: {CHAR}">relentless</div>'
             f'<div style="font-size: {w * 0.026:.0f}px; font-weight: 600; color: {GRAPH}; margin-top: 6px"><i>adj.</i></div>'
             f'<div data-o="hl" style="display: inline-block; margin-top: 18px; padding: 4px 14px; margin-left: -14px; border-radius: 8px; background: {SAND}; '
             f'font-size: {w * 0.042:.0f}px; font-weight: 700; color: {CHAR}">not stopping</div>'
             + ''.join(f'<div style="margin-top: {22 if k == 0 else 14}px; width: {w * 0.34 - k * 30:.0f}px; height: 12px; border-radius: 6px; background: {MIST}"></div>' for k in range(4)) + '</div>')
    page_r = slab(w // 2 - 6, h, WHITE, 18, depth=0.6, extra_style=f'border-radius: 6px 22px 22px 6px; background: linear-gradient(270deg, {WHITE} 80%, {MIST} 100%)', inner=entry)
    cover = slab(w + 40, h + 40, SAGE, 30, depth=1.2)
    return (f'<div style="position: relative; width: {w + 40}px; height: {h + 40}px">{cover}'
            f'<div style="position: absolute; left: 20px; top: 14px; display: flex; gap: 12px">{page_l}{page_r}</div></div>')


def instant_photo(caption, inner, w=520, develop=1.0, hook=''):
    """F2 · an instant photo: a soft white frame, the picture, the caption in the wide strip below.
    develop < 1 fades the picture toward the undeveloped grey (the slow 2026 photo)."""
    pw = w - 56
    ph = int(pw * 0.92)
    pic = (f'<div style="position: relative; width: {pw}px; height: {ph}px; border-radius: 6px; overflow: hidden; background: {GRAPH}">{inner}'
           f'<div style="position: absolute; inset: 0; background: {MIST}; opacity: {1 - develop:.2f}"></div></div>')
    cap = (f'<div style="height: {int(w * 0.24)}px; display: flex; align-items: center; justify-content: center; font-size: {w * 0.06:.0f}px; font-weight: 700; '
           f'letter-spacing: -0.01em; color: {CHAR}; font-variant-numeric: tabular-nums">{caption}</div>')
    return slab(w, ph + 28 + int(w * 0.24), WHITE, 10, inner=f'<div style="padding: 28px 28px 0">{pic}</div>{cap}', hook=hook)


def swing_tag(text, w=430, color=ORANGE):
    """C1 · a price-tag shape on a string, the tag text in white. The string is drawn by the caller."""
    h = int(w * 0.42)
    shape = (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="position: absolute; left: 0; top: 0; overflow: visible; '
             f'filter: drop-shadow(0 20px 18px rgba(0,0,0,0.25))">'
             f'<defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.35"></stop>'
             f'<stop offset="0.45" stop-color="#FFFFFF" stop-opacity="0.04"></stop><stop offset="1" stop-color="#000000" stop-opacity="0.16"></stop></linearGradient></defs>'
             f'<path d="M{h * 0.5:.0f} 6 L{w - 18} 6 Q{w - 4} 6 {w - 4} 20 L{w - 4} {h - 20} Q{w - 4} {h - 6} {w - 18} {h - 6} L{h * 0.5:.0f} {h - 6} L6 {h / 2:.0f} Z" '
             f'fill="{color}" stroke-linejoin="round"></path>'
             f'<path d="M{h * 0.5:.0f} 6 L{w - 18} 6 Q{w - 4} 6 {w - 4} 20 L{w - 4} {h - 20} Q{w - 4} {h - 6} {w - 18} {h - 6} L{h * 0.5:.0f} {h - 6} L6 {h / 2:.0f} Z" fill="url(#tg)"></path>'
             f'<circle cx="{h * 0.42:.0f}" cy="{h / 2:.0f}" r="{h * 0.1:.0f}" fill="{WHITE}"></circle></svg>')
    txt = (f'<div style="position: absolute; left: {h * 0.66:.0f}px; top: 0; height: {h}px; display: flex; align-items: center; font-size: {w * 0.095:.0f}px; '
           f'font-weight: 700; letter-spacing: -0.01em; color: {WHITE}; white-space: nowrap">{text}</div>')
    return f'<div style="position: relative; width: {w}px; height: {h}px">{shape}{txt}</div>'


def receipt(lines, hi=None, w=520, extra_line=0, hook=''):
    """C2 · a receipt with a torn (zigzag) foot. lines: (label, value) rows or None for a printed grey bar (no invented
    items or prices); hi: the highlighted row (Sand). extra_line: n more grey bars, printed "a little too long"."""
    def bar(k, wide):
        return (f'<div data-o="r{k}" style="padding: 16px 0"><div style="height: {w * 0.03:.0f}px; width: {wide:.0f}%; border-radius: 8px; background: {MIST}"></div></div>')
    rows = ''
    for k, ln in enumerate(lines):
        if ln is None:
            rows += bar(k, 92 - (k * 17) % 40)
            continue
        a, b = ln
        bg = f' background: {SAND}; border-radius: 8px; padding: 10px 16px; margin: 0 -16px;' if hi == k else ''
        rows += (f'<div data-o="r{k}" style="display: flex; justify-content: space-between; gap: 20px; padding: 12px 0;{bg} font-size: {w * 0.06:.0f}px; '
                 f'font-weight: {700 if hi == k else 500}; color: {CHAR}"><span>{a}</span><span>{b}</span></div>')
    if extra_line:
        rows += '<div data-o="extra">' + ''.join(bar(90 + k, 80 - k * 15) for k in range(extra_line)) + '</div>'
    head = (f'<div style="text-align: center; font-size: {w * 0.06:.0f}px; font-weight: 800; letter-spacing: 0.18em; color: {CHAR}; padding-bottom: 18px; '
            f'border-bottom: 3px solid {MIST}; margin-bottom: 10px">RECEIPT</div>')
    teeth = ' '.join(f'L{w * (k + 0.5) / 16:.0f} 22 L{w * (k + 1) / 16:.0f} 0' for k in range(16))
    foot = (f'<svg width="{w}" height="22" viewBox="0 0 {w} 22" aria-hidden="true" style="display: block"><path d="M0 0 {teeth} Z" fill="{WHITE}"></path></svg>')
    return (f'<div{hook} style="width: {w}px; filter: drop-shadow(0 26px 26px rgba(0,0,0,0.22))"><div style="background: {WHITE}; '
            f'border-radius: 16px 16px 0 0; padding: 40px 48px 26px">{head}{rows}</div>{foot}</div>')


def funnel(w=520, color=SKY):
    """H1 · a soft funnel: a rounded cone, lit from the top left, its rim a darker ellipse."""
    h = int(w * 0.95)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="display: block; overflow: visible; filter: drop-shadow(0 26px 24px rgba(0,0,0,0.25))">'
            f'<defs><linearGradient id="fn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.45"></stop>'
            f'<stop offset="0.4" stop-color="#FFFFFF" stop-opacity="0.05"></stop><stop offset="1" stop-color="#000000" stop-opacity="0.22"></stop></linearGradient></defs>'
            f'<path d="M10 {h * 0.12:.0f} L{w - 10} {h * 0.12:.0f} L{w * 0.6:.0f} {h * 0.66:.0f} L{w * 0.6:.0f} {h - 10} Q{w / 2:.0f} {h + 6} {w * 0.4:.0f} {h - 10} L{w * 0.4:.0f} {h * 0.66:.0f} Z" fill="{color}"></path>'
            f'<path d="M10 {h * 0.12:.0f} L{w - 10} {h * 0.12:.0f} L{w * 0.6:.0f} {h * 0.66:.0f} L{w * 0.6:.0f} {h - 10} Q{w / 2:.0f} {h + 6} {w * 0.4:.0f} {h - 10} L{w * 0.4:.0f} {h * 0.66:.0f} Z" fill="url(#fn)"></path>'
            f'<ellipse cx="{w / 2:.0f}" cy="{h * 0.12:.0f}" rx="{w / 2 - 10:.0f}" ry="{h * 0.08:.0f}" fill="{BLUE}"></ellipse>'
            f'<ellipse cx="{w / 2:.0f}" cy="{h * 0.125:.0f}" rx="{w / 2 - 34:.0f}" ry="{h * 0.055:.0f}" fill="{NAVY}" fill-opacity="0.55"></ellipse></svg>')


def pill(text, w=None, color=WHITE, fg=CHAR, size=40, hook=''):
    ww = f'width: {w}px; ' if w else ''
    return (f'<div{hook} style="{ww}display: inline-flex; align-items: center; justify-content: center; padding: 18px 32px; border-radius: 999px; '
            f'background: {SHEEN}, {color}; {lift(0.7)}; font-size: {size}px; font-weight: 600; letter-spacing: -0.01em; color: {fg}; white-space: nowrap">{text}</div>')


def stamp(code, label, color, w=250, mark=False, hook=''):
    """A2 · a postage stamp, our own design (no real postal marks or emblems): a scalloped edge, the country ending
    big, the country small. mark: our own round cancel, ringed, with the country's name."""
    h = int(w * 1.2)
    n = 9
    r = w / n / 2
    # scalloped outline (solid shape, no dotted line): bumps along each edge
    top = ' '.join(f'A{r:.1f} {r:.1f} 0 0 1 {(k + 1) * w / n:.1f} 0' for k in range(n))
    m = int(h / (2 * r))
    rv = h / m / 2
    right = ' '.join(f'A{rv:.1f} {rv:.1f} 0 0 1 {w} {(k + 1) * h / m:.1f}' for k in range(m))
    bot = ' '.join(f'A{r:.1f} {r:.1f} 0 0 1 {w - (k + 1) * w / n:.1f} {h}' for k in range(n))
    left = ' '.join(f'A{rv:.1f} {rv:.1f} 0 0 1 0 {h - (k + 1) * h / m:.1f}' for k in range(m))
    d = f'M0 0 {top} {right} {bot} {left} Z'
    shape = (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="position: absolute; left: 0; top: 0; overflow: visible; '
             f'filter: drop-shadow(0 18px 16px rgba(0,0,0,0.22))"><path d="{d}" fill="{WHITE}"></path></svg>')
    face = (f'<div style="position: absolute; left: {w * 0.1:.0f}px; top: {w * 0.1:.0f}px; width: {w * 0.8:.0f}px; height: {h - w * 0.2:.0f}px; border-radius: 10px; '
            f'background: {SHEEN}, {color}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px">'
            f'<span style="font-size: {w * 0.28:.0f}px; font-weight: 800; letter-spacing: -0.03em; color: {WHITE}">{code}</span>'
            f'<span style="font-size: {w * 0.085:.0f}px; font-weight: 700; letter-spacing: 0.08em; color: {WHITE}">{label}</span></div>')
    pm = ''
    if mark:
        pm = (f'<div data-o="postmark" style="position: absolute; left: {w * 0.52:.0f}px; top: {-w * 0.34:.0f}px; width: {w * 0.8:.0f}px; height: {w * 0.8:.0f}px; '
              f'border-radius: 50%; box-shadow: inset 0 0 0 6px {CHAR}; display: flex; align-items: center; justify-content: center; opacity: 0.85">'
              f'<span style="font-size: {w * 0.09:.0f}px; font-weight: 800; letter-spacing: 0.1em; color: {CHAR}">CAMEROON</span></div>')
    return f'<div{hook} style="position: relative; width: {w}px; height: {h}px">{shape}{face}{pm}</div>'


def box3d(w=300, color=SAND, label='?', cobweb=False, open_=False, hook=''):
    """E5 · a closed carton in three-quarter view (drawn, not tilted): top, front, side, a label with a question."""
    h = int(w * 0.8)
    d = int(w * 0.28)
    svg = (f'<svg width="{w + d}" height="{h + d}" viewBox="0 0 {w + d} {h + d}" aria-hidden="true" style="position: absolute; left: 0; top: 0; overflow: visible; '
           f'filter: drop-shadow(0 26px 22px rgba(0,0,0,0.25))">'
           f'<path d="M0 {d} L{d} 0 L{w + d} 0 L{w} {d} Z" fill="{color}"></path>'
           f'<path d="M0 {d} L{d} 0 L{w + d} 0 L{w} {d} Z" fill="#FFFFFF" fill-opacity="0.38"></path>'
           f'<path d="M{w} {d} L{w + d} 0 L{w + d} {h} L{w} {h + d} Z" fill="{color}"></path>'
           f'<path d="M{w} {d} L{w + d} 0 L{w + d} {h} L{w} {h + d} Z" fill="#000000" fill-opacity="0.16"></path>'
           f'<rect x="0" y="{d}" width="{w}" height="{h}" rx="6" fill="{color}"></rect>'
           f'<path d="M{w * 0.42:.0f} {d} L{w * 0.42 + d:.0f} 0 L{w * 0.58 + d:.0f} 0 L{w * 0.58:.0f} {d} Z" fill="{INK}" fill-opacity="0.18"></path>'
           f'<rect x="{w * 0.42:.0f}" y="{d}" width="{w * 0.16:.0f}" height="{h * 0.34:.0f}" fill="{INK}" fill-opacity="0.14"></rect>')
    if cobweb:
        cx, cy = w - 4, d + 4
        rays = ''.join(f'<path d="M{cx} {cy} L{cx - 120 * __import__("math").cos(a):.0f} {cy + 120 * __import__("math").sin(a):.0f}" stroke="{WHITE}" stroke-opacity="0.9" stroke-width="2.5"></path>'
                       for a in [0.1, 0.5, 0.9, 1.3])
        arcs = ''.join(f'<path d="M{cx - rr * 0.99:.0f} {cy + rr * 0.1:.0f} Q{cx - rr * 0.7:.0f} {cy + rr * 0.5:.0f} {cx - rr * 0.27:.0f} {cy + rr * 0.96:.0f}" '
                       f'stroke="{WHITE}" stroke-opacity="0.85" stroke-width="2" fill="none"></path>' for rr in (40, 75, 110))
        svg += f'<g data-o="web">{rays}{arcs}</g>'
    svg += '</svg>'
    lab = (f'<div style="position: absolute; left: {w * 0.2:.0f}px; top: {d + h * 0.45:.0f}px; width: {w * 0.6:.0f}px; height: {h * 0.36:.0f}px; border-radius: 10px; '
           f'background: {WHITE}; display: flex; align-items: center; justify-content: center; font-size: {h * 0.22:.0f}px; font-weight: 800; color: {CHAR}">{label}</div>')
    return f'<div{hook} style="position: relative; width: {w + d}px; height: {h + d}px">{svg}{lab}</div>'


def taxi(w=520, color=SAND):
    """B3 · a soft yellow cab, side view, built from rounded forms."""
    h = int(w * 0.5)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="display: block; overflow: visible; filter: drop-shadow(0 22px 18px rgba(0,0,0,0.25))">'
            f'<defs><linearGradient id="cab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.42"></stop>'
            f'<stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0"></stop><stop offset="1" stop-color="#000000" stop-opacity="0.18"></stop></linearGradient></defs>'
            f'<rect x="{w * 0.42:.0f}" y="{h * 0.02:.0f}" width="{w * 0.16:.0f}" height="{h * 0.12:.0f}" rx="8" fill="{CHAR}"></rect>'
            f'<text x="{w * 0.5:.0f}" y="{h * 0.11:.0f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="{h * 0.08:.0f}" fill="{SAND}">TAXI</text>'
            f'<path d="M{w * 0.2:.0f} {h * 0.42:.0f} Q{w * 0.28:.0f} {h * 0.14:.0f} {w * 0.42:.0f} {h * 0.14:.0f} L{w * 0.62:.0f} {h * 0.14:.0f} Q{w * 0.74:.0f} {h * 0.14:.0f} {w * 0.82:.0f} {h * 0.42:.0f} Z" fill="{color}"></path>'
            f'<rect x="{w * 0.04:.0f}" y="{h * 0.4:.0f}" width="{w * 0.92:.0f}" height="{h * 0.36:.0f}" rx="{h * 0.14:.0f}" fill="{color}"></rect>'
            f'<rect x="{w * 0.04:.0f}" y="{h * 0.14:.0f}" width="{w * 0.92:.0f}" height="{h * 0.62:.0f}" rx="{h * 0.14:.0f}" fill="url(#cab)"></rect>'
            f'<path d="M{w * 0.27:.0f} {h * 0.4:.0f} Q{w * 0.32:.0f} {h * 0.22:.0f} {w * 0.42:.0f} {h * 0.22:.0f} L{w * 0.49:.0f} {h * 0.22:.0f} L{w * 0.49:.0f} {h * 0.4:.0f} Z" fill="{GRAPH}"></path>'
            f'<path d="M{w * 0.53:.0f} {h * 0.4:.0f} L{w * 0.53:.0f} {h * 0.22:.0f} L{w * 0.61:.0f} {h * 0.22:.0f} Q{w * 0.7:.0f} {h * 0.22:.0f} {w * 0.75:.0f} {h * 0.4:.0f} Z" fill="{GRAPH}"></path>'
            f'<rect x="{w * 0.04:.0f}" y="{h * 0.56:.0f}" width="{w * 0.92:.0f}" height="{h * 0.06:.0f}" fill="{CHAR}" fill-opacity="0.85"></rect>'
            + ''.join(f'<circle cx="{cx:.0f}" cy="{h * 0.78:.0f}" r="{h * 0.17:.0f}" fill="{CHAR}"></circle><circle cx="{cx:.0f}" cy="{h * 0.78:.0f}" r="{h * 0.07:.0f}" fill="{MIST}"></circle>'
                      for cx in (w * 0.24, w * 0.76)) + '</svg>')


def x_button(d=300, hook='', pressed=False):
    """E6 · a round red button with a white X: a soft dome, lit from the top left."""
    dy = 10 if pressed else 0
    return (f'<div{hook} style="position: relative; width: {d}px; height: {d + 24}px">'
            f'<div style="position: absolute; left: 0; top: 24px; width: {d}px; height: {d}px; border-radius: 50%; background: {RED}; filter: brightness(0.75)"></div>'
            f'<div style="position: absolute; left: 0; top: {dy}px; width: {d}px; height: {d}px; border-radius: 50%; background: radial-gradient(circle at 32% 28%, rgba(255,255,255,0.55) 0%, rgba(255,255,255,0) 42%), {RED}; '
            f'{lift(1.1)}; display: flex; align-items: center; justify-content: center">'
            f'<svg width="{d * 0.42:.0f}" height="{d * 0.42:.0f}" viewBox="0 0 100 100" aria-hidden="true"><path d="M18 18 L82 82 M82 18 L18 82" stroke="{WHITE}" stroke-width="16" stroke-linecap="round"></path></svg></div></div>')


def paper_plane(w=260, color=WHITE):
    """A1 · a folded paper plane, soft shaded, nose to the right."""
    h = int(w * 0.62)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="display: block; overflow: visible; filter: drop-shadow(0 18px 14px rgba(0,0,0,0.25))">'
            f'<path d="M0 {h * 0.42:.0f} L{w} 0 L{w * 0.38:.0f} {h * 0.62:.0f} Z" fill="{color}"></path>'
            f'<path d="M{w * 0.38:.0f} {h * 0.62:.0f} L{w} 0 L{w * 0.5:.0f} {h} Z" fill="{MIST}"></path>'
            f'<path d="M{w * 0.38:.0f} {h * 0.62:.0f} L{w} 0 L{w * 0.44:.0f} {h * 0.74:.0f} Z" fill="{SKY}" fill-opacity="0.5"></path></svg>')
