"""Where Does It Go? · the series system, v2 (W50 key-frame revision, Leo's review of 2026-12-04).

What changed from v1 (w50_base.py, kept as is for comparison): the website's navy replaces the glowing night blue,
medium blue replaces teal as the accent (the thread), the corkboard becomes a dark case board with white index cards
and blue string, Amazon's card is the official reversed (white) logo on Amazon's dark card with no caption, Amazon
orange replaces amber as the once-a-frame clue colour, and the hand-drawn props, dotted lines and the door are gone.
Objects come from Microsoft's Fluent Emoji (3D, MIT) and one Storyset illustration (credits.md); everything else is
layout, type and light.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- colour (locked by Leo, prompt §2)
NAVY = '#0B1220'        # background: the website's navy, almost flat
SURF = '#151C25'        # deep surface: Amazon's dark card, the case board
BLUE = '#1C6DB6'        # medium blue: the thread, active states, key labels
LBLUE = '#7CB7E8'       # light blue: small labels, the trace stamp, secondary text
WHITE = '#FFFFFF'
PAPER = '#F4EFE6'       # 1994 only
TEAL = '#20A795'        # only "kept" / "lands home"
ORANGE = '#EB6C20'      # Amazon orange: the clue, at most once a frame
RED = '#E5484D'         # dead ends only
INK = '#181D27'         # text on white and paper
INK2 = '#535862'        # secondary text on white and paper
GREY = '#D5D7DA'        # a card let go
GREY_INK = '#717680'
SOFT = '#B9C6D8'        # secondary text on navy (channel token)
# The checker's EXTRA_HEX for v2 (the rest are channel tokens).
SERIES_HEX = '0B1220 151C25 7CB7E8 EB6C20'

MONO = "font-family: 'JetBrains Mono', monospace"
UI = "font-family: 'Inter', sans-serif"
JAK = "font-family: 'Plus Jakarta Sans', system-ui, sans-serif"
HAND = "font-family: 'Caveat', cursive"

FONTS = ('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&amp;family=Inter:wght@400;500;600;700'
         '&amp;family=JetBrains+Mono:wght@400;500;600;700&amp;family=Caveat:wght@500;600;700&amp;display=swap')

A = 'w50v2-assets/'
AMAZON_LOGO = A + 'amazon-logo-reversed.svg'     # Amazon's own reversed logo file (open-questions.md A-1)
RH_LOGO = 'w50-assets/redirhub-logo-white.svg'   # RedirHub's logo: the sign-off card only
COMPUTER = A + 'storyset-retro-computer-pana.svg'  # Storyset "Retro computer", Pana, accent recoloured to #1C6DB6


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
[style*="JetBrains"]{{font-variant-ligatures:none}}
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


def grain(opacity=0.04):
    return (f'<div data-bg style="position: absolute; inset: 0; pointer-events: none; background-image: url(&quot;{_NOISE}&quot;); '
            f'background-size: 240px 240px; opacity: {opacity}; mix-blend-mode: overlay"></div>')


def vignette(strength=0.45):
    return (f'<div data-bg style="position: absolute; inset: 0; pointer-events: none; '
            f'background: radial-gradient(125% 100% at 50% 45%, rgba(0,0,0,0) 58%, rgba(0,0,0,{strength}) 100%)"></div>')


ROOMS = {
    # Navy: the present. Almost flat; a faint medium-blue glow at a third of v1's strength.
    'navy': (f'radial-gradient(60% 55% at 50% 38%, rgba(28,109,182,0.10) 0%, rgba(28,109,182,0) 100%), {NAVY}', WHITE, 0.45),
    # The case board: Amazon-dark felt, lit softly from above. White index cards, blue string.
    'board': (f'radial-gradient(70% 60% at 50% 20%, rgba(255,255,255,0.05) 0%, rgba(255,255,255,0) 100%), {SURF}', WHITE, 0.5),
    # Paper: 1994 only. A plain warm sheet (no ruled lines).
    'paper': (f'radial-gradient(80% 70% at 50% 40%, rgba(255,255,255,0.55) 0%, rgba(255,255,255,0) 100%), {PAPER}', INK, 0.16),
    # White: a rest for the eye (your names, the dashboard).
    'white': (WHITE, INK, 0.08),
}


def frame(room, inner, extra='', grain_on=True, vig=None, under=''):
    """under: full-bleed background layers (data-bg) drawn before the frame's content."""
    bg, fg, v = ROOMS[room]
    v = v if vig is None else vig
    deco = (grain(0.05 if room in ('paper', 'white') else 0.04) if grain_on else '') + (vignette(v) if v else '')
    return (f'<div{extra} style="width: 1920px; height: 1080px; box-sizing: border-box; position: relative; overflow: hidden; background: {bg}; '
            f'{JAK}; color: {fg}">\n{under}{inner}\n{deco}\n</div>')


def place(x, y, html, extra=''):
    return f'<div{extra} style="position: absolute; left: {x}px; top: {y}px">{html}</div>'


def label(text, x, y, size=34, color=WHITE, w=None, weight=700, extra='', align='left', ls='-0.01em', lh=1.2):
    ww = f' width: {w}px;' if w else ''
    sh = ' text-shadow: 0 2px 10px rgba(11,18,32,0.9), 0 0 2px rgba(11,18,32,0.9);' if 'data-shadow' in extra else ''
    return (f'<div{extra} style="position: absolute; left: {x}px; top: {y}px;{ww} font-size: {size}px; font-weight: {weight}; '
            f'line-height: {lh}; letter-spacing: {ls}; color: {color}; text-align: {align};{sh}">{text}</div>')


def caption(text, x=120, y=820, size=64, color=WHITE, w=1680, hook='cap', align='left'):
    return label(text, x, y, size=size, color=color, w=w, weight=800, extra=f' data-o="{hook}"', align=align, ls='-0.025em', lh=1.08)


def eyebrow(text, x=120, y=110, color=LBLUE, size=28):
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; font-size: {size}px; font-weight: 700; letter-spacing: 0.2em; color: {color}">{text}</div>')


def mono(t, color=None, weight=None):
    c = f' color: {color};' if color else ''
    w = f' font-weight: {weight};' if weight else ''
    return f'<span style="{MONO};{c}{w}">{t}</span>'


def chip(text, x, y, color=LBLUE, size=30, hook='', filled=False, mono_=True):
    f = f'background: {color}; color: {NAVY};' if filled else f'box-shadow: inset 0 0 0 2px {color}; color: {color};'
    font = f'{MONO}; letter-spacing: 0.06em' if mono_ else 'letter-spacing: 0.02em'
    return (f'<div{hook} style="position: absolute; left: {x}px; top: {y}px; padding: 10px 22px; border-radius: 999px; {f} '
            f'{font}; font-size: {size}px; font-weight: 600; white-space: nowrap">{text}</div>')


# ---------------------------------------------------------------- objects (credits.md)
def emoji(name, size=200, hook='', extra_style=''):
    """A Microsoft Fluent Emoji (3D, MIT). Files are 256 px: keep them at most ~320 px tall on a 1080p frame."""
    h = f' data-o="{hook}"' if hook else ''
    return (f'<img{h} src="{A}fluent-{name}.png" alt="" style="display: block; width: {size}px; height: {size}px; '
            f'filter: drop-shadow(0 18px 24px rgba(0,0,0,0.35)){extra_style}">')


def computer(w=760):
    return f'<img src="{COMPUTER}" alt="" style="display: block; width: {w}px; height: {w}px">'


# ---------------------------------------------------------------- the address bar (series device)
def address_bar(text, w=980, cursor=True, size=44, hook='', room='navy', note=None):
    """Minimal and unbranded: a rounded field, the address in JetBrains Mono, a blinking medium-blue caret."""
    if room in ('white', 'paper'):
        bg, line, fg = WHITE, GREY, INK
    else:
        bg, line, fg = 'rgba(255,255,255,0.05)', 'rgba(255,255,255,0.18)', WHITE
    cur = (f'<span data-o="caret" style="display: inline-block; width: 4px; height: {size * 1.05:.0f}px; margin-left: 6px; background: {BLUE}; '
           f'vertical-align: -0.18em"></span>') if cursor else ''
    n = f'<span style="{MONO}; font-size: {size * 0.5:.0f}px; color: {LBLUE}; margin-left: auto">{note}</span>' if note else ''
    return (f'<div{hook} style="width: {w}px; height: {size * 2:.0f}px; box-sizing: border-box; padding: 0 {size * 0.7:.0f}px; border-radius: {size:.0f}px; '
            f'background: {bg}; box-shadow: inset 0 0 0 2px {line}, 0 20px 50px rgba(0,0,0,0.25); display: flex; align-items: center">'
            f'<span style="{MONO}; font-size: {size}px; font-weight: 500; color: {fg}; white-space: nowrap">{text}</span>{cur}{n}</div>')


def keycap(text='enter ⏎', size=30):
    """A keyboard key, as an object: the moment you press Enter."""
    return (f'<div style="display: inline-flex; align-items: center; justify-content: center; padding: 18px 30px 24px; border-radius: 16px; '
            f'background: linear-gradient(180deg, #FFFFFF 0%, {GREY} 100%); box-shadow: 0 6px 0 {GREY_INK}, 0 20px 34px rgba(0,0,0,0.45); '
            f'{MONO}; font-size: {size}px; font-weight: 600; color: {INK}">{text}</div>')


# ---------------------------------------------------------------- the thread (series device)
def _curve(pts, x0, y0):
    d = f'M{pts[0][0] - x0:.1f} {pts[0][1] - y0:.1f}'
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        mx = (ax + bx) / 2
        d += f' C{mx - x0:.1f} {ay - y0:.1f} {mx - x0:.1f} {by - y0:.1f} {bx - x0:.1f} {by - y0:.1f}'
    return d


def thread(pts, hook='t', width=6, end=None, color=BLUE, glow=True, fade=False):
    """The thread: one solid medium-blue line that draws hop by hop. end: 'arrive' (a white node ringed in blue),
    'home' (a teal node: it lands home), 'dead' (a Signal Red dot), None. fade: the line runs out (no destination)."""
    x0 = min(p[0] for p in pts) - 40
    y0 = min(p[1] for p in pts) - 40
    x1 = max(p[0] for p in pts) + 40
    y1 = max(p[1] for p in pts) + 40
    W, H = x1 - x0, y1 - y0
    d = _curve(pts, x0, y0)
    gid = f'f{hook}'
    stroke = color
    defs = ''
    if fade:
        defs = (f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{pts[0][0] - x0:.0f}" y1="0" x2="{pts[-1][0] - x0:.0f}" y2="0">'
                f'<stop offset="0" stop-color="{color}"></stop><stop offset="0.55" stop-color="{color}"></stop>'
                f'<stop offset="1" stop-color="{color}" stop-opacity="0"></stop></linearGradient></defs>')
        stroke = f'url(#{gid})'
    ex, ey = pts[-1][0] - x0, pts[-1][1] - y0
    tip = ''
    if end == 'arrive':
        tip = f'<circle data-o="{hook}end" cx="{ex:.1f}" cy="{ey:.1f}" r="{width * 1.9:.1f}" fill="{WHITE}" stroke="{color}" stroke-width="{width * 0.9:.1f}"></circle>'
    elif end == 'home':
        tip = f'<circle data-o="{hook}end" cx="{ex:.1f}" cy="{ey:.1f}" r="{width * 2.1:.1f}" fill="{TEAL}"></circle>'
    elif end == 'dead':
        tip = f'<circle data-o="{hook}end" cx="{ex:.1f}" cy="{ey:.1f}" r="{width * 3:.1f}" fill="{RED}"></circle>'
    gl = ' filter: drop-shadow(0 0 8px rgba(28,109,182,0.55));' if glow else ''
    bleed = ' data-bg' if pts[0][0] < 0 else ''
    return (f'<svg{bleed} style="position: absolute; left: {x0:.0f}px; top: {y0:.0f}px; overflow: visible;{gl}" width="{W:.0f}" height="{H:.0f}" '
            f'viewBox="0 0 {W:.0f} {H:.0f}" aria-hidden="true" fill="none">{defs}'
            f'<path data-draw="{hook}" d="{d}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round"></path>{tip}</svg>')


def hop(x, y, code='', hook='', color=LBLUE):
    """A hop on the thread: a white node, and its status code in mono when the frame needs it."""
    c = (f'<div style="position: absolute; left: {x - 90}px; top: {y + 22}px; width: 180px; text-align: center; {MONO}; font-size: 30px; '
         f'font-weight: 600; color: {color}">{code}</div>') if code else ''
    return (f'<div{hook} style="position: absolute; left: {x - 11}px; top: {y - 11}px; width: 22px; height: 22px; border-radius: 50%; background: {WHITE}; '
            f'box-shadow: 0 0 0 5px {BLUE}"></div>{c}')


def trace_stamp(x, y, text='Traced Dec 3, 2026 · Washington, D.C.', color=LBLUE, hook=''):
    """The trace stamp: a small evidence label under every trace."""
    return (f'<div{hook} style="position: absolute; left: {x}px; top: {y}px; display: inline-flex; align-items: center; gap: 12px; {MONO}; font-size: 30px; '
            f'letter-spacing: 0.02em; color: {color}; white-space: nowrap"><span style="width: 12px; height: 12px; border-radius: 50%; background: {BLUE}; '
            f'box-shadow: 0 0 0 4px rgba(28,109,182,0.25)"></span>{text}</div>')


# ---------------------------------------------------------------- destination cards
def amazon_card(w=440, h=240, hook=''):
    """Amazon's card: Amazon's own reversed (white) logo file, unaltered, on Amazon's dark card. No caption: the logo
    is the name. Only at the end of a thread or on Amazon's own cards; never next to RedirHub's logo."""
    lw = int(w * 0.6)
    return (f'<div{hook} data-brand="amazon" style="width: {w}px; height: {h}px; box-sizing: border-box; border-radius: {max(18, h * 0.1):.0f}px; background: {SURF}; '
            f'box-shadow: inset 0 0 0 2px rgba(255,255,255,0.10), 0 30px 70px rgba(0,0,0,0.5); display: flex; align-items: center; justify-content: center">'
            f'<img src="{AMAZON_LOGO}" alt="Amazon" style="display: block; width: {lw}px; height: auto; margin-top: {h * 0.06:.0f}px"></div>')


def site_card(title, w=380, h=200, sub=None, hook='', dark=False):
    """A generic destination ("your website"): a plain card, no logo."""
    bg, fg = (SURF, WHITE) if dark else (WHITE, INK)
    s = f'<span style="font-size: 24px; font-weight: 600; color: {GREY_INK}">{sub}</span>' if sub else ''
    return (f'<div{hook} style="width: {w}px; height: {h}px; box-sizing: border-box; border-radius: 22px; background: {bg}; box-shadow: 0 30px 70px rgba(0,0,0,0.4); '
            f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px">'
            f'<span style="font-size: 36px; font-weight: 800; color: {fg}; letter-spacing: -0.02em">{title}</span>{s}</div>')


# ---------------------------------------------------------------- the case board (series device)
def pin(x, y, color=BLUE):
    return (f'<div style="position: absolute; left: {x - 12}px; top: {y - 12}px; width: 24px; height: 24px; border-radius: 50%; '
            f'background: radial-gradient(circle at 35% 30%, #8EB6DB 0%, {color} 55%, #1962A4 100%); box-shadow: 0 5px 8px rgba(0,0,0,0.5)"></div>')


def card(name, state='plain', w=420, h=150, note=None, hook='', note_size=28, size=None):
    """A domain pinned to the case board as a white index card. kept: a teal edge (it still lands home).
    gone: grey (let go). dead: a Signal Red dot. face_down: navy, a question (an open loop). plain: no state yet."""
    if state == 'face_down':
        body = (f'<div style="width: {w}px; height: {h}px; box-sizing: border-box; border-radius: 10px; background: {NAVY}; '
                f'box-shadow: inset 0 0 0 2px rgba(124,183,232,0.28), 0 20px 36px rgba(0,0,0,0.5); display: flex; align-items: center; justify-content: center">'
                f'<span style="font-size: {min(72, h * 0.5):.0f}px; font-weight: 800; color: {LBLUE}">?</span></div>')
        return f'<div{hook} style="position: relative; width: {w}px; height: {h}px">{body}{pin(w // 2, 2)}</div>'
    bg = GREY if state == 'gone' else WHITE
    fg = GREY_INK if state == 'gone' else INK
    edge = (f'<span style="position: absolute; left: 0; top: 0; bottom: 0; width: 12px; border-radius: 10px 0 0 10px; background: {TEAL}"></span>'
            if state == 'kept' else '')
    dot = (f'<span style="position: absolute; right: 18px; top: 18px; width: 28px; height: 28px; border-radius: 50%; background: {RED}"></span>'
           if state == 'dead' else '')
    nt = f'<span style="font-size: {note_size}px; font-weight: 700; color: {GREY_INK if state != "kept" else "#079455"}">{note}</span>' if note else ''
    sz = size or int(min(50, (w - 70) / (max(len(name), 1) * 0.6), h * 0.36))  # as large as the card allows (phone size)
    return (f'<div{hook} style="position: relative; width: {w}px; height: {h}px">'
            f'<div style="position: relative; width: {w}px; height: {h}px; box-sizing: border-box; border-radius: 10px; background: {bg}; overflow: hidden; '
            f'box-shadow: 0 20px 36px rgba(0,0,0,0.45); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px">'
            f'{edge}<span style="{MONO}; font-size: {sz}px; font-weight: 600; color: {fg}">{name}</span>{nt}{dot}</div>{pin(w // 2, 2)}</div>')


def string(pts, hook='s', width=4, color=BLUE):
    """Blue string between pins on the case board: a slight sag, solid, no glow."""
    x0 = min(p[0] for p in pts) - 30
    y0 = min(p[1] for p in pts) - 30
    x1 = max(p[0] for p in pts) + 30
    y1 = max(p[1] for p in pts) + 60
    d = f'M{pts[0][0] - x0:.1f} {pts[0][1] - y0:.1f}'
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        mx, my = (ax + bx) / 2, max(ay, by) + min(40, abs(bx - ax) * 0.06 + 10)
        d += f' Q{mx - x0:.1f} {my - y0:.1f} {bx - x0:.1f} {by - y0:.1f}'
    return (f'<svg style="position: absolute; left: {x0:.0f}px; top: {y0:.0f}px; overflow: visible; filter: drop-shadow(0 4px 3px rgba(0,0,0,0.45))" '
            f'width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" aria-hidden="true" fill="none"><path data-draw="{hook}" d="{d}" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="round"></path></svg>')


def record_card(rows, w=760, title='DOMAIN RECORD', hook='', stamp=None, source='Verisign and MarkMonitor RDAP · Dec 4, 2026'):
    """The registry record, as a document on the desk: the series' proof of who holds a name. rows: [(label, value)]."""
    r = ''.join(f'<div style="display: flex; gap: 22px; padding: 16px 0; border-top: 1px solid {GREY}"><span style="width: 210px; flex: none; font-size: 24px; '
                f'font-weight: 700; letter-spacing: 0.08em; color: {GREY_INK}">{a}</span><span style="{MONO}; font-size: 34px; font-weight: 600; color: {INK}">{b}</span></div>'
                for a, b in rows)
    # stamp: the answer pinned to the record's corner (an element, e.g. Amazon's card)
    st = f'<div data-o="stamp" style="position: absolute; right: -40px; top: -50px">{stamp}</div>' if stamp else ''
    return (f'<div{hook} style="position: relative; width: {w}px; box-sizing: border-box; padding: 30px 38px 26px; border-radius: 14px; background: {WHITE}; '
            f'box-shadow: 0 34px 80px rgba(0,0,0,0.5)"><div style="{MONO}; font-size: 24px; font-weight: 600; letter-spacing: 0.16em; color: {BLUE}; margin-bottom: 14px">{title}</div>'
            f'{r}<div style="margin-top: 14px; font-size: 22px; font-weight: 600; color: {GREY_INK}">{source}</div>{st}</div>')


# ---------------------------------------------------------------- chapter card + sign-off (series devices)
def chapter_card(num, title, motif='', kicker=None):
    """The series signature: the thread comes in from the left and ties off at the chapter number; the title in Plus
    Jakarta Sans ExtraBold. A faint object or texture tied to the chapter sits behind (motif, data-bg)."""
    knot = (f'<div style="position: absolute; left: 508px; top: 528px; width: 28px; height: 28px; border-radius: 50%; background: {WHITE}; '
            f'box-shadow: 0 0 0 7px {BLUE}, 0 0 30px rgba(28,109,182,0.6)"></div>')
    return frame('navy',
                 motif
                 + eyebrow('WHERE DOES IT GO? · #1', y=120)
                 + thread([(-40, 560), (520, 542)], hook='ct', width=6)
                 + knot
                 + f'<div style="position: absolute; left: 580px; top: 380px; {MONO}; font-size: 40px; font-weight: 600; letter-spacing: 0.2em; color: {LBLUE}">{kicker or f"CHAPTER {num:02d}"}</div>'
                 + f'<div data-o="ctitle" style="position: absolute; left: 580px; top: 440px; width: 1240px; font-size: 96px; font-weight: 800; line-height: 1.02; letter-spacing: -0.035em">{title}</div>')


def rh_logo(w=200):
    return f'<img data-logo src="{RH_LOGO}" alt="RedirHub" style="display: block; width: {w}px; height: auto">'
