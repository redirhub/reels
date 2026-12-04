"""Where Does It Go? · the series system (W50, episode 1).

A documentary register, deliberately away from the how-to films (W41-W46): a dark "night archive" for the present,
warm paper for the past, light film grain and a soft vignette, drawn editorial props in one sepia line style. The
series devices live here so every episode reuses them: the address bar, the thread, the trace stamp, the corkboard
and its domain cards, the chapter card, the sign-off card and the destination card (a real brand's official logo
on a clean card).
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- tokens
NIGHT, DEEP = '#0B1426', '#18304B'                  # the present: night archive
TEAL, BLUE, RED, AMBER = '#20A795', '#1C6DB6', '#E5484D', '#E59426'
INK, INK_SOFT, INK_MUTE = '#FFFFFF', '#B9C6D8', '#6B7A90'
PAPER, PAPER_HI = '#F4EFE6', '#FBF7EF'               # the past: warm paper
SEPIA, SEPIA_SOFT, SEPIA_MUTE = '#3B3A36', '#6B675F', '#8A8478'   # ink on paper
SEPIA_LINE = '#C9B79A'                               # ruled lines, hatching
CORK, CORK_DARK = '#9C7651', '#7A5A3C'               # the corkboard
GREY_CARD = '#D9D3C7'                                # a name let go
# Allowed by the checker as the series palette (EXTRA_HEX); everything else is the channel's token list.
SERIES_HEX = '18304B C9B79A 9C7651 7A5A3C D9D3C7'

MONO = "font-family: 'JetBrains Mono', monospace"
UI = "font-family: 'Inter', sans-serif"
JAK = "font-family: 'Plus Jakarta Sans', system-ui, sans-serif"
HAND = "font-family: 'Caveat', cursive"

FONTS = ('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&amp;family=Inter:wght@400;500;600;700'
         '&amp;family=JetBrains+Mono:wght@400;500;600;700&amp;family=Caveat:wght@500;600;700&amp;display=swap')

AMAZON_LOGO = 'w50-assets/amazon-logo.png'          # Amazon's official file, as supplied (open-questions.md A-1)
RH_LOGO = 'w50-assets/redirhub-logo-white.svg'       # RedirHub's own logo (sign-off card only)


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
# Grain: a fixed fractal-noise tile (no colours of its own), 4 % over everything; a soft vignette at the edges.
_NOISE = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'>"
          "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/>"
          "<feColorMatrix values='0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0.9 0'/></filter>"
          "<rect width='100%25' height='100%25' filter='url(%23n)'/></svg>")


def grain(opacity=0.045):
    return (f'<div data-bg style="position: absolute; inset: 0; pointer-events: none; background-image: url(&quot;{_NOISE}&quot;); '
            f'background-size: 240px 240px; opacity: {opacity}; mix-blend-mode: overlay"></div>')


def vignette(strength=0.55):
    return (f'<div data-bg style="position: absolute; inset: 0; pointer-events: none; '
            f'background: radial-gradient(120% 95% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,{strength}) 100%)"></div>')


ROOMS = {
    # The night archive: the present. Deep Navy lifts into Night, a little lamp light at the top.
    'night': (f'radial-gradient(80% 70% at 50% 18%, {DEEP} 0%, {NIGHT} 72%)', INK),
    # The archive desk: the same night with a lower, warmer pool of light (evidence on the desk).
    'desk': (f'radial-gradient(70% 60% at 50% 62%, {DEEP} 0%, {NIGHT} 78%)', INK),
    # Paper: the past. Warm sheet, faint sepia rule lines.
    'paper': (f'repeating-linear-gradient(0deg, rgba(201,183,154,0) 0 47px, rgba(201,183,154,0.35) 47px 48px), '
              f'linear-gradient(170deg, {PAPER_HI} 0%, {PAPER} 100%)', SEPIA),
    # Cork: the board of domains, lit from above.
    'cork': (f'radial-gradient(90% 80% at 50% 30%, rgba(255,255,255,0.10) 0%, rgba(0,0,0,0) 60%), '
             f'radial-gradient(rgba(122,90,60,0.55) 1.2px, rgba(0,0,0,0) 1.6px) 0 0 / 9px 9px, '
             f'radial-gradient(rgba(122,90,60,0.35) 1px, rgba(0,0,0,0) 1.4px) 4px 5px / 13px 13px, {CORK}', INK),
}


def frame(room, inner, extra='', grain_on=True, vig=0.55):
    bg, fg = ROOMS[room]
    deco = (grain() if grain_on else '') + (vignette(vig) if vig else '')
    return (f'<div{extra} style="width: 1920px; height: 1080px; box-sizing: border-box; position: relative; overflow: hidden; background: {bg}; '
            f'{JAK}; color: {fg}">\n{inner}\n{deco}\n</div>')


def place(x, y, html, extra=''):
    return f'<div{extra} style="position: absolute; left: {x}px; top: {y}px">{html}</div>'


# ---------------------------------------------------------------- type helpers
def label(text, x, y, size=34, color=INK, w=None, weight=700, extra='', align='left'):
    ww = f' width: {w}px;' if w else ''
    return (f'<div{extra} style="position: absolute; left: {x}px; top: {y}px;{ww} font-size: {size}px; font-weight: {weight}; '
            f'line-height: 1.2; letter-spacing: -0.01em; color: {color}; text-align: {align}">{text}</div>')


def date_stamp(text, x, y, dark=True):
    """A date stamp ("1994", "2018"): a ringed archive stamp, the film's way of saying "when"."""
    c = INK_SOFT if dark else SEPIA_SOFT
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; display: inline-flex; align-items: center; gap: 14px; padding: 10px 22px; '
            f'border-radius: 999px; box-shadow: inset 0 0 0 2px {c}; {MONO}; font-size: 30px; font-weight: 600; letter-spacing: 0.12em; color: {c}">{text}</div>')


def mono(t, color=None):
    c = f' color: {color};' if color else ''
    return f'<span style="{MONO};{c}">{t}</span>'


# ---------------------------------------------------------------- the address bar (series device)
def address_bar(text, w=980, cursor=True, dark=True, size=44, hook='', note=None):
    """Minimal and unbranded: a rounded field, the address in JetBrains Mono and a blinking cursor. No browser's
    icons, tabs or colours."""
    bg = 'rgba(255,255,255,0.06)' if dark else '#FFFFFF'
    line = 'rgba(255,255,255,0.22)' if dark else SEPIA_LINE
    fg = INK if dark else SEPIA
    cur = (f'<span data-o="caret" style="display: inline-block; width: 3px; height: {size * 1.05:.0f}px; margin-left: 6px; background: {TEAL}; '
           f'vertical-align: -0.18em"></span>') if cursor else ''
    n = f'<span style="{MONO}; font-size: {size * 0.42:.0f}px; color: {INK_MUTE}; margin-left: auto">{note}</span>' if note else ''
    return (f'<div{hook} style="width: {w}px; height: {size * 2:.0f}px; box-sizing: border-box; padding: 0 {size * 0.7:.0f}px; border-radius: {size:.0f}px; '
            f'background: {bg}; box-shadow: inset 0 0 0 2px {line}; display: flex; align-items: center">'
            f'<span style="{MONO}; font-size: {size}px; font-weight: 500; color: {fg}; white-space: nowrap">{text}</span>{cur}{n}</div>')


# ---------------------------------------------------------------- the thread (series device)
def thread_path(pts, hook='t', width=8, dashed=False, color=None, end=None, gid=None, glow=True):
    """A thin line in the brand gradient (#1C6DB6 -> #20A795) that draws hop by hop. pts: [(x, y), ...] in frame
    px; consecutive points are joined by gentle curves. end: 'arrive' (a teal dot), 'dead' (a Signal Red dot),
    'fizzle' (the line breaks up), None."""
    gid = gid or f'g{hook}'
    x0 = min(p[0] for p in pts) - 40
    y0 = min(p[1] for p in pts) - 40
    x1 = max(p[0] for p in pts) + 40
    y1 = max(p[1] for p in pts) + 40
    W, H = x1 - x0, y1 - y0
    d = f'M{pts[0][0] - x0:.1f} {pts[0][1] - y0:.1f}'
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        mx = (ax + bx) / 2
        d += f' C{mx - x0:.1f} {ay - y0:.1f} {mx - x0:.1f} {by - y0:.1f} {bx - x0:.1f} {by - y0:.1f}'
    stroke = color or f'url(#{gid})'
    dash = ' stroke-dasharray="2 16"' if dashed else ''
    grad = (f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{pts[0][0] - x0:.0f}" y1="0" x2="{pts[-1][0] - x0:.0f}" y2="0">'
            f'<stop offset="0" stop-color="{BLUE}"></stop><stop offset="1" stop-color="{TEAL}"></stop></linearGradient></defs>') if not color else ''
    ex, ey = pts[-1][0] - x0, pts[-1][1] - y0
    tip = ''
    if end == 'arrive':
        tip = f'<circle data-o="{hook}end" cx="{ex:.1f}" cy="{ey:.1f}" r="{width * 2.2:.1f}" fill="{TEAL}"></circle>'
    elif end == 'dead':
        tip = (f'<circle data-o="{hook}end" cx="{ex:.1f}" cy="{ey:.1f}" r="{width * 3.2:.1f}" fill="{RED}"></circle>')
    elif end == 'fizzle':
        tip = ''.join(f'<circle data-o="{hook}end" cx="{ex + 22 + k * 22:.1f}" cy="{ey + (k % 2) * 8 - 4:.1f}" r="{max(1.5, width - k):.1f}" fill="{TEAL}" fill-opacity="{0.7 - k * 0.15:.2f}"></circle>' for k in range(4))
    # a soft teal glow keeps the thread legible at thumbnail size (Check 1: 5 px vanished at 168 px wide)
    gl = ' filter: drop-shadow(0 0 10px rgba(32,167,149,0.55));' if glow and not color else ''
    # a thread that enters from off-frame is an edge bleed by design (the checker allows data-bg layers to reach the edge)
    bleed = ' data-bg' if pts[0][0] < 0 else ''
    return (f'<svg{bleed} style="position: absolute; left: {x0:.0f}px; top: {y0:.0f}px; overflow: visible;{gl}" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}" aria-hidden="true" fill="none">'
            f'{grad}<path data-draw="{hook}" d="{d}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round"{dash}></path>{tip}</svg>')


def hop(x, y, code, hook='', dark=True):
    """A hop on the thread: a small node and its status code (301, 302, 200) in mono."""
    c = INK_SOFT if dark else SEPIA_SOFT
    return (f'<div{hook} style="position: absolute; left: {x - 9}px; top: {y - 9}px; width: 18px; height: 18px; border-radius: 50%; background: {NIGHT if dark else PAPER}; '
            f'box-shadow: inset 0 0 0 4px {TEAL}"></div>'
            f'<div style="position: absolute; left: {x - 80}px; top: {y + 18}px; width: 160px; text-align: center; {MONO}; font-size: 28px; font-weight: 600; color: {c}">{code}</div>')


def trace_stamp(x, y, text='Traced Dec 3, 2026 · Washington, D.C.', dark=True, hook='', color=None):
    """The trace stamp: a small evidence label under every trace."""
    c = color or (INK_SOFT if dark else SEPIA_MUTE)
    return (f'<div{hook} style="position: absolute; left: {x}px; top: {y}px; display: inline-flex; align-items: center; gap: 10px; {MONO}; font-size: 32px; '
            f'letter-spacing: 0.03em; color: {c}"><span style="width: 10px; height: 10px; border-radius: 50%; background: {TEAL}"></span>{text}</div>')


# ---------------------------------------------------------------- destination cards
def amazon_card(w=420, h=230, caption='amazon.com', hook=''):
    """Amazon's destination card: Amazon's official logo file, unaltered, on a clean white card. Only ever at the end
    of a thread or on Amazon's own cards; never next to RedirHub's logo. Whole-card moves only."""
    lw = int(w * 0.56)
    return (f'<div{hook} data-brand="amazon" style="width: {w}px; height: {h}px; box-sizing: border-box; border-radius: 22px; background: #FFFFFF; '
            f'box-shadow: 0 30px 70px rgba(0,0,0,0.45); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: {h * 0.09:.0f}px">'
            f'<img src="{AMAZON_LOGO}" alt="Amazon" style="display: block; width: {lw}px; height: auto">'
            + (f'<span style="{MONO}; font-size: {h * 0.095:.0f}px; color: #667085">{caption}</span>' if caption else '') + '</div>')


def site_card(title, w=360, h=200, sub=None, hook=''):
    """A generic destination ("your website"): a plain card, no logo."""
    s = f'<span style="{MONO}; font-size: 20px; color: #667085">{sub}</span>' if sub else ''
    return (f'<div{hook} style="width: {w}px; height: {h}px; box-sizing: border-box; border-radius: 22px; background: #FFFFFF; box-shadow: 0 30px 70px rgba(0,0,0,0.45); '
            f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px">'
            f'<span style="font-size: 34px; font-weight: 800; color: #181D27; letter-spacing: -0.02em">{title}</span>{s}</div>')


# ---------------------------------------------------------------- the corkboard (series device)
def pin(x, y):
    return (f'<div style="position: absolute; left: {x - 11}px; top: {y - 11}px; width: 22px; height: 22px; border-radius: 50%; '
            f'background: radial-gradient(circle at 35% 30%, #FFFFFF 0%, {PAPER} 45%, {SEPIA_LINE} 100%); box-shadow: 0 4px 6px rgba(0,0,0,0.45)"></div>')


def domain_card(name, state='kept', w=380, h=150, note=None, hook='', face_down=False, note_size=28):
    """A domain pinned as an index card. kept: a teal glow (it still points home). gone: greyed out (let go).
    dead: a Signal Red dot (a dead end). plain: no state yet. face_down: the back of the card (an open loop)."""
    if face_down:
        body = (f'<div style="width: {w}px; height: {h}px; box-sizing: border-box; border-radius: 10px; background: {DEEP}; '
                f'box-shadow: 0 18px 34px rgba(0,0,0,0.45), inset 0 0 0 2px rgba(255,255,255,0.10); display: flex; align-items: center; justify-content: center">'
                f'<span style="font-size: 64px; font-weight: 800; color: rgba(255,255,255,0.6)">?</span></div>')
        return f'<div{hook} style="position: relative; width: {w}px; height: {h}px">{body}{pin(w // 2, 0)}</div>'
    bg = GREY_CARD if state == 'gone' else PAPER_HI
    fg = SEPIA_MUTE if state == 'gone' else SEPIA
    glow = f', 0 0 0 4px {TEAL}, 0 0 40px rgba(32,167,149,0.55)' if state == 'kept' else ''
    dot = (f'<span style="position: absolute; right: 18px; top: 18px; width: 26px; height: 26px; border-radius: 50%; background: {RED}"></span>'
           if state == 'dead' else '')
    nt = f'<span style="font-size: {note_size}px; font-weight: 700; color: {SEPIA_SOFT}; letter-spacing: 0.01em">{note}</span>' if note else ''
    size = 34 if len(name) <= 15 else 28
    return (f'<div{hook} style="position: relative; width: {w}px; height: {h}px">'
            f'<div style="position: relative; width: {w}px; height: {h}px; box-sizing: border-box; border-radius: 10px; background: {bg}; '
            f'box-shadow: 0 18px 34px rgba(0,0,0,0.45){glow}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px">'
            f'<span style="{MONO}; font-size: {size}px; font-weight: 600; color: {fg}">{name}</span>{nt}{dot}</div>{pin(w // 2, 0)}</div>')


# ---------------------------------------------------------------- chapter card + sign-off (series devices)
def chapter_card(num, title, sub=None, kicker=None):
    """The series signature: the thread comes in from the left and ties off at the chapter number; the title in
    Plus Jakarta Sans ExtraBold on the night archive. Same layout every episode; only the words change."""
    thread = thread_path([(-40, 560), (520, 540)], hook='ct', width=8)
    knot = (f'<div style="position: absolute; left: 510px; top: 528px; width: 26px; height: 26px; border-radius: 50%; background: {TEAL}; '
            f'box-shadow: 0 0 0 10px rgba(32,167,149,0.18)"></div>')
    s = (f'<div data-o="csub" style="position: absolute; left: 580px; top: 690px; font-size: 32px; font-weight: 600; color: {INK_SOFT}">{sub}</div>' if sub else '')
    return frame('night',
                 f'<div style="position: absolute; left: 120px; top: 120px; font-size: 30px; font-weight: 700; letter-spacing: 0.2em; color: {INK_SOFT}">WHERE DOES IT GO? · #1</div>'
                 + thread + knot
                 + f'<div style="position: absolute; left: 580px; top: 380px; {MONO}; font-size: 40px; font-weight: 600; letter-spacing: 0.2em; color: {TEAL}">{kicker or f"CHAPTER {num:02d}"}</div>'
                 + f'<div data-o="ctitle" style="position: absolute; left: 580px; top: 440px; width: 1220px; font-size: 104px; font-weight: 800; line-height: 1.02; letter-spacing: -0.035em">{title}</div>'
                 + s)


def rh_logo(w=200):
    return f'<img data-logo src="{RH_LOGO}" alt="RedirHub" style="display: block; width: {w}px; height: auto">'


# ---------------------------------------------------------------- drawn editorial props (one style: 3 px sepia line, flat paper)
LINE = f'stroke="{SEPIA}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"'
HATCH = f'stroke="{SEPIA_LINE}" stroke-width="2" stroke-linecap="round"'


def hatch(x, y, w, h, gap=14):
    """Diagonal hatching inside a box: the illustrations' only shading."""
    out = []
    for k in range(-int(h), int(w), gap):
        x1, y1 = x + max(0, k), y + max(0, -k)
        x2, y2 = x + min(w, k + h), y + min(h, h - (k + h - w) if k + h > w else h)
        if k + h > w:
            x2, y2 = x + w, y + h - (k + h - w)
        else:
            x2, y2 = x + k + h, y + h
        if x2 > x1:
            out.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" {HATCH}></line>')
    return ''.join(out)
