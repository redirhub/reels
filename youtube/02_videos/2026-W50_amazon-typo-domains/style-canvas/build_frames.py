#!/usr/bin/env python3
"""W50 · Where Does It Go? #1 · key frames (step 2 of docs/youtube-style-canvas.md).

    python3 youtube/02_videos/2026-W50_amazon-typo-domains/style-canvas/build_frames.py [names...]

Writes style-canvas/project/w50-*.dc.html: the series world (w50-World), the film's frames, and the System and
Sound boards. Every frame is literal HTML (no holes) built from w50_base (the series system) and w50_props (the
drawn props), so the Remotion build can lift each layer as is. Motion hooks follow the house convention:
data-o (fade/rise), data-draw (a thread or a line drawing on), data-clipx (a wipe); unset, a hook shows the
frame as approved.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from w50_props import *  # noqa: F401,F403

OUT = os.path.join(HERE, 'project')
FRAMES = {}


def F(name, title):
    def deco(fn):
        FRAMES[name] = (title, fn)
        return fn
    return deco


TRACE = 'Traced Dec 3, 2026 · Washington, D.C.'
AWAKE_URL = 'amazon.com/ref=as_li_ss_tl?ie=UTF8&amp;linkCode=sl2&amp;'
DEMO = [('myoldbrand.com', 'an old brand'), ('myretiredproduct.com', 'a retired product'),
        ('mybrandv1.com', 'before the rebrand'), ('mybarnd.com', 'a typo')]


def caption(text, x=120, y=830, size=56, color=INK, w=1680, hook='cap', align='left'):
    return label(text, x, y, size=size, color=color, w=w, weight=800, extra=f' data-o="{hook}"', align=align)


def eyebrow(text, x=120, y=110, color=INK_MUTE):
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; font-size: 24px; font-weight: 700; letter-spacing: 0.22em; color: {color}">{text}</div>')


# ================================================================ the series world (a board, not a film frame)
def _sec(x, y, title, sub=''):
    s = f'<div style="font-size: 30px; color: {INK_SOFT}; margin-top: 8px; width: 1300px; line-height: 1.4">{sub}</div>' if sub else ''
    return (f'<div style="position: absolute; left: {x}px; top: {y}px"><div style="{MONO}; font-size: 26px; font-weight: 600; letter-spacing: 0.18em; color: {TEAL}">{title}</div>{s}</div>')


def _swatch(x, y, hexv, name, use, dark=True):
    c = INK if dark else SEPIA
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: 250px">'
            f'<div style="height: 120px; border-radius: 14px; background: {hexv}; box-shadow: inset 0 0 0 2px rgba(255,255,255,0.18)"></div>'
            f'<div style="margin-top: 12px; font-size: 26px; font-weight: 800; color: {INK}">{name}</div>'
            f'<div style="{MONO}; font-size: 20px; color: {INK_MUTE}">{hexv}</div>'
            f'<div style="font-size: 20px; color: {INK_SOFT}; margin-top: 6px; line-height: 1.35">{use}</div></div>')


@F('w50-World', 'The series world')
def _world():
    W, H = 3600, 3000
    p = []
    p.append(f'<div style="position: absolute; left: 120px; top: 110px; font-size: 26px; font-weight: 700; letter-spacing: 0.22em; color: {INK_MUTE}">REDIRHUB · YOUTUBE · A NEW SERIES</div>')
    p.append(f'<div style="position: absolute; left: 120px; top: 160px; font-size: 150px; font-weight: 800; letter-spacing: -0.04em; line-height: 1">Where Does It Go?</div>')
    p.append(f'<div style="position: absolute; left: 124px; top: 340px; width: 2300px; font-size: 36px; line-height: 1.45; color: {INK_SOFT}">'
             'Famous domains, traced live, told as short internet documentaries. The world every episode is built from: '
             'the night archive for the present, warm paper for the past, one thread for “where does it go?”.</div>')
    # 1 · the address bar and the thread
    p.append(_sec(120, 540, '1 · THE ADDRESS BAR + THE THREAD', 'Unbranded: no browser’s icons, tabs or colours. The address in JetBrains Mono with a blinking cursor. On Enter, the thread draws hop by hop in the brand gradient.'))
    p.append(place(120, 700, address_bar('relentless.com', w=760)))
    p.append(thread_path([(880, 744), (1200, 744), (1500, 744)], hook='w1', end='arrive'))
    p.append(hop(1200, 744, '301 · 302'))
    p.append(place(1530, 634, amazon_card(w=400, h=220)))
    p.append(trace_stamp(124, 850, TRACE))
    # multi-hop + dead end + fizzle
    p.append(label('Multi-hop', 2080, 660, size=30, color=INK_SOFT))
    p.append(thread_path([(2080, 760), (2400, 720), (2720, 790), (3040, 744)], hook='w2', end='arrive'))
    p.append(hop(2400, 720, '301'))
    p.append(hop(2720, 790, '301'))
    p.append(label('Dead end', 2080, 880, size=30, color=INK_SOFT))
    p.append(thread_path([(2080, 980), (2560, 980)], hook='w3', end='dead'))
    p.append(label('Doesn’t exist', 2700, 880, size=30, color=INK_SOFT))
    p.append(thread_path([(2700, 980), (3000, 980)], hook='w4', end='fizzle', dashed=True))
    # 2 · the corkboard
    p.append(_sec(120, 1110, '2 · THE CORKBOARD', 'Domains pinned as index cards. Kept: a teal glow (still points home). Let go: grey. Dead end: a Signal Red dot. Face down: an open question.'))
    cork = (f'<div style="position: absolute; left: 120px; top: 1260px; width: 2040px; height: 520px; border-radius: 18px; overflow: hidden; background: {ROOMS["cork"][0]}; '
            f'box-shadow: inset 0 0 0 10px {CORK_DARK}, 0 30px 70px rgba(0,0,0,0.5)"></div>')
    p.append(cork)
    for k, (n, st) in enumerate([('relentless.com', 'kept'), ('mybrandv1.com', 'gone'), ('bookmall.com', 'dead')]):
        p.append(place(200 + k * 470, 1360, domain_card(n, st, w=400, note={'kept': 'kept', 'gone': 'let go', 'dead': 'dead end'}[st])))
    p.append(place(1610, 1360, domain_card('', face_down=True, w=400)))
    p.append(label('kept · let go · dead end · face down', 200, 1600, size=30, color=PAPER_HI, w=1800))
    # 3 · destination card
    # the redirect, as a picture: a note on the door
    p.append(f'<div style="position: absolute; left: 3260px; top: 500px; transform: scale(0.6); transform-origin: 0 0">{door_note("relentless.com")}</div>')
    p.append(label('a redirect: a note on the door', 3150, 950, size=24, color=INK_SOFT, w=440, weight=700, align='center'))
    p.append(_sec(2300, 1110, '3 · THE DESTINATION CARD', 'A real company’s official logo file, unaltered, on a clean white card, only at the end of a thread or on its own cards. Never next to RedirHub’s logo.'))
    p.append(place(2300, 1360, amazon_card(w=520, h=280)))
    p.append(place(2900, 1395, site_card('your website', w=480, h=210)))
    p.append(label('Amazon: official press file (open-questions A-1) · demo: a plain card', 2300, 1680, size=24, color=INK_MUTE, w=1200, weight=600))
    # 4 · chapter card + sign-off, as thumbnails
    p.append(_sec(120, 1880, '4 · CHAPTER CARD + SIGN-OFF', 'The series signature: the thread ties off at the chapter number. The same layout in every episode; only the words change.'))
    p.append(f'<div style="position: absolute; left: 120px; top: 2030px; width: 1920px; height: 1080px; transform: scale(0.45); transform-origin: 0 0; border-radius: 24px; overflow: hidden; box-shadow: 0 0 0 4px rgba(255,255,255,0.14)">{chapter_card(1, "The name that almost was")}</div>')
    p.append(f'<div style="position: absolute; left: 1040px; top: 2030px; width: 1920px; height: 1080px; transform: scale(0.45); transform-origin: 0 0; border-radius: 24px; overflow: hidden; box-shadow: 0 0 0 4px rgba(255,255,255,0.14)">{signoff_inner()}</div>')
    # 5 · illustration style
    p.append(_sec(2000, 1880, '5 · DRAWN PROPS · ONE STYLE', '3 px sepia line, flat paper, hatching for shade. Hands only, never a face. Caveat only on 1994 paper props.'))
    paper = (f'<div style="position: absolute; left: 2000px; top: 2030px; width: 1480px; height: 860px; border-radius: 18px; overflow: hidden; background: {ROOMS["paper"][0]}"></div>')
    p.append(paper)
    p.append(f'<div style="position: absolute; left: 2030px; top: 2070px; transform: scale(0.52); transform-origin: 0 0">{garage(1100, 640)}</div>')
    p.append(f'<div style="position: absolute; left: 2640px; top: 2060px; transform: scale(0.62); transform-origin: 0 0">{desk_phone(520)}</div>')
    p.append(f'<div style="position: absolute; left: 3060px; top: 2390px; transform: scale(0.5); transform-origin: 0 0">{notepad(["Cadabra", "Relentless", "Amazon"], w=620, h=720, circle=1, strike=(0,))}</div>')
    p.append(f'<div style="position: absolute; left: 2040px; top: 2400px">{africa_map(470, 420, lon=(-20, 55), lat=(-36, 40))}</div>')
    p.append(f'<div style="position: absolute; left: 2620px; top: 2480px">{coin(140)}</div>')
    p.append(f'<div style="position: absolute; left: 2560px; top: 2660px">{date_stamp("1994", 0, 0, dark=False)}</div>')
    p.append(label('garage · phone · notepad · map · coin', 2040, 2830, size=26, color=SEPIA, w=1400, weight=700))
    # 6 · palette
    p.append(f'<div style="position: absolute; left: 120px; top: 2560px; {MONO}; font-size: 26px; font-weight: 600; letter-spacing: 0.18em; color: {TEAL}">6 · PAST AND PRESENT</div>')
    # how a scene crosses from the past to the present: the paper dissolves into the night and the thread carries on
    p.append(f'<div style="position: absolute; left: 1960px; top: 2610px; width: 0"></div>')
    sw = [(NIGHT, 'Night', 'the present'), (DEEP, 'Deep Navy', 'surfaces, lamp light'), (PAPER, 'Paper', 'the past'),
          (TEAL, 'Teal', 'the thread, kept'), (RED, 'Signal Red', 'dead end, scam'), (AMBER, 'Amber', 'once a frame: the clue')]
    for k, (hx, n, u) in enumerate(sw):
        p.append(_swatch(120 + k * 300, 2610, hx, n, u))
    p.append(f'<div style="position: absolute; left: 120px; top: 2860px; width: 1760px; height: 70px; border-radius: 14px; '
             f'background: linear-gradient(90deg, {PAPER} 0%, {PAPER} 30%, {DEEP} 62%, {NIGHT} 100%)"></div>')
    p.append(label('past (paper) → dissolve → present (night)', 150, 2878, size=26, color=SEPIA, w=900, weight=700))
    body = ''.join(p)
    return (f'<div data-solid-bg style="width: {W}px; height: {H}px; position: relative; overflow: hidden; background: radial-gradient(70% 60% at 40% 20%, {DEEP} 0%, {NIGHT} 70%); {JAK}; color: {INK}">'
            f'{body}{grain()}</div>', W, H)


def signoff_inner(end=False):
    """The sign-off card: the series name, RedirHub's logo (small), the ask, and the not-affiliated line. The right
    half stays clear (it is also the end-screen hold)."""
    return frame('night',
                 f'<div style="position: absolute; left: 120px; top: 120px; font-size: 30px; font-weight: 700; letter-spacing: 0.2em; color: {INK_SOFT}">EPISODE #1 · <span style="{MONO}; letter-spacing: 0.04em">relentless.com</span></div>'
                 + thread_path([(-40, 660), (700, 640)], hook='st', width=4, end='arrive')
                 + f'<div data-o="sotitle" style="position: absolute; left: 120px; top: 230px; width: 800px; font-size: 120px; font-weight: 800; line-height: 0.98; letter-spacing: -0.04em">Where Does<br />It Go?</div>'
                 + f'<div data-o="soask" style="position: absolute; left: 120px; top: 520px; font-size: 44px; font-weight: 800; color: {INK}">Which domain next? <span style="color: {TEAL}">↓</span> Comments</div>'
                 + f'<div style="position: absolute; left: 120px; top: 740px; width: 220px">{rh_logo(220)}</div>'
                 + f'<div style="position: absolute; left: 120px; top: 830px; font-size: 30px; font-weight: 600; color: {INK_SOFT}">RedirHub isn’t affiliated with Amazon.</div>',
                 extra=' data-endcard' if end else '')



# ================================================================ cold open (beats 1–4)
def _amazon_at(x, y, w=440, h=240, caption='amazon.com', hook='amz'):
    return place(x, y, amazon_card(w, h, caption=caption), extra=f' data-o="{hook}"')


@F('w50-Hook', 'The hook: relentless.com → Amazon')
def _hook():
    return frame('night',
                 place(120, 468, address_bar('relentless.com', w=800, size=56), extra=' data-o="bar"')
                 + thread_path([(920, 524), (1120, 500), (1360, 524)], hook='t1', end=None)
                 + hop(1120, 500, '')
                 + _amazon_at(1360, 404, 440, 240))


@F('w50-OnPurpose', 'On purpose')
def _onpurpose():
    return frame('desk',
                 date_stamp('REGISTERED 1994', 120, 320)
                 + place(120, 400, address_bar('relentless.com', w=620, size=50, cursor=False))
                 + thread_path([(740, 450), (1000, 440), (1220, 450)], hook='t2')
                 + date_stamp('STILL ON · 2026', 1220, 240)
                 + _amazon_at(1220, 320, 560, 300)
                 + caption('On purpose.', y=700, size=88)
                 + trace_stamp(124, 830, TRACE))


@F('w50-SeriesTitle', 'Series title')
def _series():
    files = place(120, 700, domain_card('relentless.com', 'kept', w=420, h=150), extra=' data-o="f0"') + ''.join(
        place(600 + k * 400, 700, domain_card('', face_down=True, w=340, h=150), extra=f' data-o="f{k + 1}"') for k in range(3))
    return frame('night',
                 eyebrow('A SERIES ABOUT FAMOUS DOMAINS', y=150, color=INK_SOFT)
                 + f'<div data-o="title" style="position: absolute; left: 120px; top: 200px; font-size: 176px; font-weight: 800; line-height: 1; letter-spacing: -0.045em">Where Does It Go?</div>'
                 + thread_path([(-40, 440), (1500, 440)], hook='t3', end='arrive')
                 + f'<div data-o="ep" style="position: absolute; left: 120px; top: 500px; font-size: 60px; font-weight: 800; color: {INK_SOFT}">#1 · {mono("relentless.com", INK)}</div>'
                 + files)


# ================================================================ chapter 1 · the name that almost was (beats 5–10)
@F('w50-Ch1', 'Chapter 1 · The name that almost was')
def _ch1():
    return chapter_card(1, 'The name that almost was')


@F('w50-Garage', '1994: the garage, Cadabra')
def _garage():
    return frame('paper',
                 date_stamp('1994', 120, 110, dark=False)
                 + place(410, 150, garage(1100, 640))
                 + label('Cadabra. As in abracadabra.', 120, 836, size=56, color=SEPIA, w=1680, weight=800, extra=' data-o="cap"'), vig=0.35)


@F('w50-Phone', 'Over the phone: cadaver')
def _phone():
    return frame('paper',
                 place(200, 420, desk_phone(600))
                 + place(880, 200, speech_bubble('Cadabra', 'cadaver', w=820), extra=' data-o="bubble"'), vig=0.35)


@F('w50-Shortlist', 'The shortlist: Relentless, registered')
def _shortlist():
    return frame('paper',
                 date_stamp('1994', 120, 110, dark=False)
                 + place(560, 140, notepad(['Cadabra', 'Relentless'], w=620, h=760, circle=1, strike=(0,)))
                 + place(1240, 600, pen(420), extra=' data-o="pen"')
                 + place(1210, 250, stamp_mark('relentless.com · registered', size=30), extra=''), vig=0.35)


@F('w50-Chosen', 'Amazon chosen; relentless.com pinned')
def _chosen():
    return frame('cork',
                 place(230, 250, f'<div style="position: relative">{amazon_card(560, 300, caption=None)}{pin(280, 0)}</div>', extra=' data-o="amz"')
                 + place(1060, 310, domain_card('relentless.com', 'kept', w=560, h=200, note='kept', note_size=34), extra=' data-o="card"')
                 + label('Never let go.', 120, 800, size=72, color=PAPER_HI, w=1680, weight=800, extra=' data-o="cap"'), vig=0.5)


@F('w50-Door', 'A note on the door: 30+ years later')
def _door():
    return frame('night',
                 date_stamp('30+ YEARS LATER', 120, 110)
                 + place(250, 170, door_note('relentless.com', w=420))
                 + thread_path([(700, 560), (1000, 560), (1320, 540)], hook='t4', end=None)
                 + _amazon_at(1320, 420, 460, 250)
                 + trace_stamp(1030, 700, TRACE))


@F('w50-FaceDown', 'Two more cards, face down')
def _facedown():
    return frame('cork',
                 place(160, 410, domain_card('relentless.com', 'kept', w=520, h=180))
                 + place(900, 280, domain_card('', face_down=True, w=420, h=180), extra=' data-o="fd1"')
                 + place(1360, 470, domain_card('', face_down=True, w=420, h=180), extra=' data-o="fd2"'), vig=0.6)


# ================================================================ chapter 2 · the other names (beats 11–16)
@F('w50-Ch2', 'Chapter 2 · The other names')
def _ch2():
    return chapter_card(2, 'The other names')


@F('w50-Flip', 'awake.com, browse.com: they land on Amazon too')
def _flip():
    return frame('cork',
                 place(140, 260, domain_card('awake.com', 'plain', w=440, h=170), extra=' data-o="c1"')
                 + place(140, 600, domain_card('browse.com', 'plain', w=440, h=170), extra=' data-o="c2"')
                 + thread_path([(580, 345), (900, 345), (1300, 500)], hook='t5')
                 + thread_path([(580, 685), (900, 685), (1300, 560)], hook='t6')
                 + _amazon_at(1300, 400, 480, 260)
                 + trace_stamp(1030, 700, TRACE, color=PAPER_HI), vig=0.6)


@F('w50-TagReveal', 'The tag at the end of the address')
def _tag():
    amber = (f'<span data-o="tag" style="padding: 4px 8px; margin: 0 -8px; border-radius: 10px; box-shadow: inset 0 0 0 4px {AMBER}; color: {INK}">tag=awake.com-20</span>')
    bar = (f'<div style="width: 1680px; height: 140px; box-sizing: border-box; padding: 0 44px; border-radius: 70px; background: rgba(255,255,255,0.06); '
           f'box-shadow: inset 0 0 0 2px rgba(255,255,255,0.22); display: flex; align-items: center; overflow: hidden">'
           f'<span style="{MONO}; font-size: 58px; font-weight: 500; color: {INK_SOFT}; white-space: nowrap">…linkCode=sl2&amp;{amber}&amp;linkId=166a…</span></div>')
    return frame('night',
                 label(f'<span style="{MONO}">awake.com</span> lands on', 120, 250, size=48, color=INK_MUTE, w=1680, weight=700)
                 + place(120, 340, f'<div style="{MONO}; font-size: 40px; color: {INK_MUTE}">https://www.{AWAKE_URL}…</div>')
                 + place(120, 430, bar, extra=' data-o="bar"')
                 + trace_stamp(124, 620, TRACE))


@F('w50-Coin', 'An affiliate tag means a commission')
def _coin():
    chip = (f'<div style="padding: 22px 32px; border-radius: 18px; background: rgba(255,255,255,0.06); box-shadow: inset 0 0 0 2px {INK_MUTE}; '
            f'{MONO}; font-size: 48px; color: {INK}">&amp;tag=yourstore-20</div>')
    return frame('night',
                 caption('affiliate tag = commission', y=150, size=72)
                 + label('any website’s link', 160, 380, size=36, color=INK_MUTE, w=600, weight=700)
                 + place(160, 462, chip, extra=' data-o="chip"')
                 + thread_path([(780, 512), (1120, 512)], hook='t7', dashed=True, color=INK_MUTE, width=5)
                 + place(1160, 412, coin(200), extra=' data-o="coin"')
                 + label('on every sale', 1060, 650, size=44, color=INK_SOFT, w=400, weight=700, align='center', extra=' data-o="cap2"'))


def _tail(domain, link):
    return (f'<div style="width: 1080px; height: 110px; box-sizing: border-box; padding: 0 40px; border-radius: 55px; background: rgba(255,255,255,0.06); '
            f'box-shadow: inset 0 0 0 2px rgba(255,255,255,0.22); display: flex; align-items: center; overflow: hidden">'
            f'<span style="{MONO}; font-size: 44px; color: {INK_MUTE}; white-space: nowrap">…&amp;<span style="color: {INK}; font-weight: 600">tag={domain}-20</span>&amp;linkId={link}…</span></div>')


@F('w50-Commission', 'Two names, two tags')
def _commission():
    return frame('night',
                 label(f'<span style="{MONO}">awake.com</span> lands on', 120, 200, size=40, color=INK_MUTE, w=1000, weight=700)
                 + place(120, 260, _tail('awake.com', '166a'), extra=' data-o="a1"')
                 + label(f'<span style="{MONO}">browse.com</span> lands on', 120, 430, size=40, color=INK_MUTE, w=1000, weight=700)
                 + place(120, 490, _tail('browse.com', 'f50d'), extra=' data-o="a2"')
                 + thread_path([(1200, 315), (1300, 315), (1400, 440)], hook='tc1')
                 + thread_path([(1200, 545), (1300, 545), (1400, 440)], hook='tc2')
                 + _amazon_at(1400, 330, 400, 220)
                 + caption('Two tags. Whose? Not public.', y=760, size=64)
                 + trace_stamp(124, 860, TRACE))


@F('w50-Bookmall', 'bookmall.com: an error page')
def _bookmall():
    err = (f'<div style="width: 480px; height: 250px; box-sizing: border-box; border-radius: 22px; background: #FFFFFF; box-shadow: 0 30px 70px rgba(0,0,0,0.45); '
           f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px">'
           f'<span style="font-size: 48px; font-weight: 800; color: #181D27">Error page</span></div>')
    return frame('cork',
                 place(160, 430, domain_card('bookmall.com', 'plain', w=480, h=180))
                 + thread_path([(640, 520), (1000, 520), (1240, 520)], hook='t9', end='dead')
                 + place(1300, 395, err, extra=' data-o="err"')
                 + trace_stamp(1030, 700, TRACE, color=PAPER_HI), vig=0.6)


@F('w50-LetGo', 'A name let go keeps working')
def _letgo():
    other = (f'<div style="width: 380px; height: 200px; box-sizing: border-box; border-radius: 22px; background: {DEEP}; box-shadow: inset 0 0 0 3px {INK_MUTE}, 0 30px 70px rgba(0,0,0,0.45); '
             f'display: flex; align-items: center; justify-content: center; font-size: 120px; font-weight: 800; color: {INK_SOFT}">?</div>')
    return frame('cork',
                 place(160, 210, domain_card('a name you keep', 'kept', w=520, h=170))
                 + thread_path([(680, 295), (1360, 295)], hook='ta', end='arrive')
                 + place(1380, 200, site_card('your website', w=380, h=190))
                 + place(160, 500, domain_card('a name let go', 'gone', w=520, h=170))
                 + thread_path([(680, 585), (1360, 600)], hook='tb', color=INK_MUTE, end=None)
                 + place(1380, 500, other)
                 + label('Let go. Still working.', 120, 820, size=72, color=PAPER_HI, w=1680, weight=800, extra=' data-o="cap"'), vig=0.6)


# ================================================================ chapter 3 · the missing O (beats 17–22)
@F('w50-Ch3', 'Chapter 3 · What Amazon holds on to')
def _ch3():
    return chapter_card(3, 'What Amazon holds on to')


@F('w50-Typos', 'Every typo lands home')
def _typos():
    rows = [('amzon.com', 'missing the a'), ('amazn.com', 'missing the o'), ('amaozn.com', 'two swapped')]
    out = ''
    for k, (d, note) in enumerate(rows):
        y = 200 + k * 190
        out += place(120, y, address_bar(d, w=560, size=46, cursor=False), extra=f' data-o="bar{k}"')
        out += label(note, 150, y + 98, size=32, color=INK_SOFT, w=500, weight=700)
        out += thread_path([(700, y + 46), (1000, y + 46), (1320, 470)], hook=f'ty{k}')
    return frame('night', out + _amazon_at(1320, 350, 460, 250) + caption('All of them land home.', y=820, size=64))


@F('w50-MissingO', 'amazon.cm: the o of .com left out')
def _missingo():
    word = (f'<div style="position: absolute; left: 0; top: 330px; width: 1920px; text-align: center; {MONO}; font-size: 168px; font-weight: 600; letter-spacing: -0.02em; color: {INK}">'
            f'amazon.c<span style="display: inline-block; width: 0.6em"></span>m</div>'
            f'<div data-o="o" style="position: absolute; left: 1206px; top: 190px; {MONO}; font-size: 168px; font-weight: 600; color: {AMBER}">o</div>')
    return frame('night', word + caption(f'a typo of {mono(".com")}', y=640, size=64, align='center', color=INK_SOFT))


@F('w50-Cameroon', '.cm is Cameroon')
def _cameroon():
    lon, lat = (-6, 32), (-8, 20)
    W, H = 1920, 1080
    m = africa_map(W, int(W * (lat[1] - lat[0]) / (lon[1] - lon[0]) * 1.0), lon=lon, lat=lat, fill=PAPER_HI, focus_fill=DEEP)
    return frame('paper',
                 f'<div data-bg style="position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; background: linear-gradient(rgba(201,183,154,0.35), rgba(201,183,154,0.35)), {PAPER}"></div>'
                 + f'<div data-bg style="position: absolute; left: 0; top: -60px">{m}</div>'
                 + f'<div style="position: absolute; left: 120px; top: 110px; padding: 18px 30px; border-radius: 16px; background: {PAPER_HI}; box-shadow: 0 16px 30px rgba(0,0,0,0.25), inset 0 0 0 2px {SEPIA}">'
                 + f'<span style="{MONO}; font-size: 64px; font-weight: 700; color: {SEPIA}">.cm</span><span style="font-size: 56px; font-weight: 800; color: {SEPIA}"> = Cameroon</span></div>'
                 + f'<div data-o="loc" style="position: absolute; left: 1420px; top: 520px; width: 380px; box-sizing: border-box; padding: 24px 30px 18px; border-radius: 16px; background: {PAPER_HI}; '
                 + f'box-shadow: 0 16px 30px rgba(0,0,0,0.25), inset 0 0 0 2px {SEPIA}; display: flex; flex-direction: column; align-items: center; gap: 6px">'
                 + africa_map(300, 296, hook='cm2') + f'<span style="font-size: 32px; font-weight: 800; color: {SEPIA}">Africa</span></div>', vig=0.35)


@F('w50-Trap2018', '2018: a thousand .cm traps')
def _trap():
    doors = ''.join(place(120 + c * 156, 230 + r * 62, cm_pill(lit=(r * 4 + c) % 9 == 0)) for r in range(8) for c in range(6))
    return frame('night',
                 date_stamp('2018', 120, 110)
                 + doors
                 + label(f'1,000+ lookalike {mono(".cm")} domains', 120, 816, size=56, color=INK, w=1000, weight=800)
                 + label('Walmart · Chase · Costco', 120, 896, size=42, color=INK_SOFT, w=1000, weight=700)
                 + place(1150, 240, fake_warning(620), extra=' data-o="warn"'), vig=0.75)


@F('w50-Impersonated', '2024: Amazon, 3rd most impersonated')
def _imp():
    return frame('night',
                 date_stamp('2024', 120, 110)
                 + f'<div data-o="num" style="position: absolute; left: 120px; top: 230px; font-size: 300px; font-weight: 800; line-height: 1; letter-spacing: -0.05em">3rd</div>'
                 + label('most impersonated brand', 128, 560, size=64, color=INK, w=900, weight=800)
                 + label('in lookalike domains', 128, 650, size=40, color=INK_SOFT, w=900, weight=700)
                 + _amazon_at(1200, 300, 560, 300, caption=None)
                 + label('Source: Zscaler ThreatLabz, 2024', 128, 860, size=32, color=INK_SOFT, w=900, weight=600))


@F('w50-Locks', 'Amazon locks its typo doors')
def _locks():
    names = ['amzon.com', 'amazn.com', 'amaozn.com', 'amazon.cm']
    out = ''
    for k, n in enumerate(names):
        x, y = 160 + (k % 2) * 820, 210 + (k // 2) * 270
        out += place(x, y, domain_card(n, 'kept', w=600, h=170, note='lands home', note_size=30), extra=f' data-o="k{k}"')
    return frame('cork', out + label('Locked before anyone else.', 120, 820, size=72, color=PAPER_HI, w=1680, weight=800, extra=' data-o="cap"'), vig=0.6)


# ================================================================ your names (beats 23–27)
@F('w50-YourNames', 'Your names')
def _yournames():
    out = eyebrow('YOUR NAMES', y=110, color=INK_SOFT)
    for k, (d, note) in enumerate(DEMO):
        x, y = 160 + (k % 2) * 820, 220 + (k // 2) * 300
        out += place(x, y, domain_card(d, 'plain', w=760, h=200, note=note, note_size=32), extra=f' data-o="y{k}"')
    return frame('desk', out)


@F('w50-WhereTo', 'Where does it take them?')
def _whereto():
    q = (f'<div data-o="q" style="width: 200px; height: 200px; border-radius: 50%; box-shadow: inset 0 0 0 4px {INK_MUTE}; display: flex; align-items: center; '
         f'justify-content: center; font-size: 140px; font-weight: 800; color: {INK_SOFT}">?</div>')
    return frame('night',
                 place(120, 440, address_bar('mybarnd.com', w=700, size=56), extra=' data-o="bar"')
                 + thread_path([(840, 496), (1150, 560), (1420, 520)], hook='tq', dashed=True, width=8)
                 + place(1450, 420, q)
                 + caption('Where does it take them?', y=780, size=64))


@F('w50-Home301', 'Every name pointing home: 301, padlock')
def _home():
    out = ''
    for k, (d, _) in enumerate(DEMO):
        y = 170 + k * 170
        out += place(120, y, domain_card(d, 'kept', w=560, h=130), extra=f' data-o="h{k}"')
        out += place(700, y + 39, padlock(52), extra=f' data-o="p{k}"')
        out += thread_path([(770, y + 65), (1040, y + 65), (1300, 480)], hook=f'th{k}')
    chip = (f'<div style="padding: 14px 26px; border-radius: 999px; background: {NIGHT}; box-shadow: inset 0 0 0 2px {TEAL}; {MONO}; font-size: 34px; font-weight: 600; color: {INK}">301 · permanent</div>')
    return frame('night',
                 out + place(1300, 380, site_card('your website', w=480, h=200))
                 + label('padlock on each', 1300, 610, size=36, color=INK, w=480, weight=800, align='center')
                 + place(860, 860, chip, extra=' data-o="chip"'))


@F('w50-Checker', 'The free Redirect Checker, tracing relentless.com')
def _checker():
    hops = [('http://relentless.com', '301'), ('https://relentless.com', '302'), ('https://www.amazon.com', '200')]
    rows = ''.join(f'<div style="display: flex; align-items: center; gap: 18px; padding: 18px 26px; border-top: 1px solid #EAECF0">'
                   f'<span style="width: 36px; height: 36px; border-radius: 50%; background: #F2F4F7; color: #344054; font-size: 18px; font-weight: 700; display: flex; align-items: center; justify-content: center">{k + 1}</span>'
                   f'<span style="{MONO}; font-size: 26px; color: #181D27; flex: 1">{u}</span>'
                   f'<span style="font-size: 20px; font-weight: 700; padding: 6px 12px; border-radius: 8px; background: {"#ECFDF3" if c == "200" else "#E8F0F8"}; color: {"#067647" if c == "200" else "#1962A4"}">{c}</span></div>'
                   for k, (u, c) in enumerate(hops))
    card = (f'<div data-ui="checker" style="width: 1240px; border-radius: 22px; background: #FFFFFF; overflow: hidden; box-shadow: 0 40px 100px rgba(0,0,0,0.55); {UI}">'
            f'<div style="padding: 28px 30px 22px; display: flex; flex-direction: column; gap: 18px">'
            f'<span style="font-size: 28px; font-weight: 600; color: #181D27">Redirect Checker</span>'
            f'<div style="display: flex; gap: 14px"><div style="flex: 1; height: 64px; border-radius: 12px; box-shadow: inset 0 0 0 1px #D0D5DD; display: flex; align-items: center; padding: 0 20px; {MONO}; font-size: 26px; color: #181D27">relentless.com</div>'
            f'<span style="display: inline-flex; align-items: center; padding: 0 28px; border-radius: 12px; background: {BLUE}; color: #FFFFFF; font-size: 24px; font-weight: 600">Check</span></div></div>{rows}</div>')
    return frame('desk', eyebrow('OUR FREE REDIRECT CHECKER', y=110, color=INK_SOFT) + place(340, 200, card, extra=' data-o="card"') + trace_stamp(340, 720, TRACE))


@F('w50-Dashboard', 'Which names people actually type')
def _dash():
    rows = [('myoldbrand.com', 41), ('mybarnd.com', 17), ('mybrandv1.com', 6), ('myretiredproduct.com', 0)]
    mx = max(r[1] for r in rows)
    body = ''.join(f'<div style="display: flex; align-items: center; gap: 22px; height: 76px; padding: 0 30px; border-top: 1px solid #EAECF0">'
                   f'<span style="{MONO}; font-size: 26px; color: #181D27; width: 400px">{d}</span>'
                   f'<span style="flex: 1; height: 12px; border-radius: 6px; background: #F2F4F7; position: relative"><span style="position: absolute; left: 0; top: 0; bottom: 0; width: {c / mx * 100:.0f}%; border-radius: 6px; background: {BLUE}"></span></span>'
                   f'<span style="width: 70px; text-align: right; font-size: 26px; font-weight: 600; color: #181D27">{c}</span></div>' for d, c in rows)
    card = (f'<div data-ui="analytics" style="width: 1240px; border-radius: 22px; background: #FFFFFF; overflow: hidden; box-shadow: 0 40px 100px rgba(0,0,0,0.55); {UI}">'
            f'<div style="display: flex; align-items: center; gap: 26px; padding: 26px 30px 18px"><span style="font-size: 28px; font-weight: 600; color: #181D27">Analytics</span>'
            f'<span style="margin-left: auto; font-size: 22px; font-weight: 600; color: #181D27; padding-bottom: 6px; border-bottom: 3px solid {BLUE}">Domains</span>'
            f'<span style="font-size: 22px; font-weight: 600; color: #717680; padding-bottom: 6px">Tags</span></div>'
            f'<div style="display: flex; padding: 10px 30px; font-size: 18px; font-weight: 600; color: #717680; background: #F9FAFB"><span style="width: 422px">Domain</span><span style="margin-left: auto">Clicks</span></div>'
            f'{body}</div>')
    ex = f'<span style="padding: 6px 12px; border-radius: 6px; background: rgba(255,255,255,0.1); font-size: 18px; font-weight: 700; letter-spacing: 0.1em; color: {INK_SOFT}">EXAMPLE</span>'
    return frame('desk', eyebrow('REDIRHUB', y=110, color=INK_SOFT) + place(340, 200, card, extra=' data-o="card"') + place(340, 700, ex))


# ================================================================ epilogue · one extra letter (beats 28–30)
@F('w50-Epilogue', 'Epilogue · One extra letter')
def _ep():
    return chapter_card(0, 'One extra letter', kicker='EPILOGUE')


@F('w50-ExtraE', 'relenteless.com: nothing')
def _extrae():
    word = f'relent<span data-o="e" style="color: {AMBER}">e</span>less.com'
    return frame('night',
                 place(120, 380, address_bar(word, w=900, size=60), extra=' data-o="bar"')
                 + thread_path([(1040, 440), (1400, 440)], hook='tz', end='fizzle', dashed=True, width=8)
                 + caption('This domain doesn’t exist.', y=640, size=72)
                 + trace_stamp(124, 760, TRACE))


@F('w50-Guards', 'The name it chose, not the name it almost had')
def _guards():
    ghost = (f'<div style="width: 600px; height: 200px; box-sizing: border-box; border-radius: 10px; border: 4px dashed rgba(251,247,239,0.75); '
             f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px">'
             f'<span style="{MONO}; font-size: 34px; font-weight: 600; color: {PAPER_HI}">relenteless.com</span>'
             f'<span style="font-size: 30px; font-weight: 700; color: rgba(251,247,239,0.8)">unregistered</span></div>')
    return frame('cork',
                 label('typos of the name it chose', 160, 180, size=48, color=PAPER_HI, w=800, weight=800)
                 + ''.join(place(160, 270 + k * 130, domain_card(d, 'kept', w=600, h=104), extra=f' data-o="g{k}"') for k, d in enumerate(['amzon.com', 'amazn.com', 'amaozn.com']))
                 + label('the name it almost had', 1060, 180, size=48, color=PAPER_HI, w=760, weight=800, extra=' data-o="cap2"')
                 + place(1060, 340, ghost, extra=' data-o="ghost"')
                 + label('Guarded. Not guarded.', 120, 790, size=72, color=PAPER_HI, w=1680, weight=800, extra=' data-o="cap"'), vig=0.6)


@F('w50-StillAddress', 'Still the address')
def _still():
    return frame('cork',
                 place(160, 330, domain_card('relentless.com', 'kept', w=600, h=200))
                 + thread_path([(760, 430), (1060, 430), (1300, 430)], hook='tf', end=None)
                 + place(1300, 300, amazon_card(500, 260))
                 + label('Still the address.', 120, 790, size=80, color=PAPER_HI, w=1680, weight=800, extra=' data-o="cap"'), vig=0.6)


@F('w50-SignOff', 'Sign-off and end-screen hold')
def _signoff():
    return signoff_inner(end=True)


# ================================================================ the system and sound boards (not film frames)
BW, BH = 2400, 1400


def board(inner):
    return (f'<div data-solid-bg style="width: {BW}px; height: {BH}px; box-sizing: border-box; position: relative; overflow: hidden; background: {NIGHT}; {JAK}; color: {INK}">\n{inner}\n</div>', BW, BH)


def _rows(items, a_w=320, a_color=INK, pad=12):
    return ''.join(f'<div style="display: grid; grid-template-columns: {a_w}px minmax(0, 1fr); gap: 22px; padding: {pad}px 0; border-bottom: 1px solid rgba(255,255,255,0.12)">'
                   f'<span style="font-size: 28px; font-weight: 800; color: {a_color}">{a}</span><span style="font-size: 25px; line-height: 1.4; color: {INK_SOFT}">{b}</span></div>' for a, b in items)


def _head(x, y, t):
    return f'<div style="position: absolute; left: {x}px; top: {y}px; {MONO}; font-size: 26px; font-weight: 600; letter-spacing: 0.18em; color: {TEAL}">{t}</div>'


@F('w50-System', 'System: rooms, colour, type, motion')
def _system():
    rooms = ''.join(f'<div style="display: flex; flex-direction: column; gap: 12px"><div style="height: 150px; border-radius: 16px; overflow: hidden; position: relative; background: {ROOMS[k][0]}; box-shadow: inset 0 0 0 2px rgba(255,255,255,0.16)"></div>'
                    f'<span style="font-size: 30px; font-weight: 800">{n}</span><span style="font-size: 23px; line-height: 1.4; color: {INK_SOFT}">{u}</span></div>'
                    for k, n, u in (('night', 'Night archive', 'the present: every trace, every chapter card'),
                                    ('desk', 'Archive desk', 'evidence on the desk: your names, the dashboard'),
                                    ('paper', 'Paper', 'the past: 1994, the map of Cameroon'),
                                    ('cork', 'Corkboard', 'the board of domains: kept, let go, dead end')))
    roles = ''.join(f'<div style="display: flex; align-items: center; gap: 16px"><span style="width: 56px; height: 56px; flex: none; border-radius: 14px; background: {c}; box-shadow: inset 0 0 0 2px rgba(255,255,255,0.18)"></span>'
                    f'<div style="display: flex; flex-direction: column; gap: 2px"><span style="font-size: 26px; font-weight: 800">{n}</span><span style="font-size: 21px; color: {INK_SOFT}">{r}</span></div></div>'
                    for c, n, r in ((NIGHT, 'Night / Deep Navy', 'the present'), (PAPER, 'Paper', 'the past'), (TEAL, 'Teal', 'the thread, kept, arrives'),
                                    (RED, 'Signal Red', 'a dead end or a scam, only'), (BLUE, 'Blue', 'RedirHub UI and the thread’s start'),
                                    (AMBER, 'Amber', 'one object a frame at most: the clue'), (CORK, 'Cork', 'the board of domains'), (GREY_CARD, 'Grey card', 'a name let go')))
    grammar = _rows((('Push-in', 'slow, on the address bar and on evidence (Hook, TagReveal, MissingO)'),
                     ('Thread draw', 'the thread draws hop by hop on Enter; a dead end ends in a red dot, a missing name fizzles'),
                     ('Card flip', 'a face-down card turns over (FaceDown → Flip): the open loop paid off'),
                     ('Match cut', 'the address bar, past to present; paper card to cork card'),
                     ('Map zoom', 'from the letter to the country (MissingO → Cameroon)'),
                     ('Dissolve', 'paper ↔ night: the past and the present'),
                     ('Silence', 'after “Nothing.” (ExtraE); before the sign-off')), a_w=260, pad=8)
    inner = (f'<div style="position: absolute; left: 120px; top: 90px; font-size: 26px; font-weight: 700; letter-spacing: 0.22em; color: {INK_MUTE}">SYSTEM · WHERE DOES IT GO? · W50</div>'
             f'<div style="position: absolute; left: 120px; top: 140px; font-size: 72px; font-weight: 800; letter-spacing: -0.03em">An internet documentary, traced live.</div>'
             + _head(120, 280, 'ROOMS') +
             f'<div style="position: absolute; left: 120px; top: 330px; width: 2160px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 28px">{rooms}</div>'
             + _head(120, 640, 'COLOUR MEANS ONE THING') +
             f'<div style="position: absolute; left: 120px; top: 690px; width: 2160px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 26px 28px">{roles}</div>'
             + _head(120, 880, 'TYPE') +
             f'<div style="position: absolute; left: 120px; top: 930px; width: 900px; display: flex; flex-direction: column; gap: 14px">'
             f'<span style="font-size: 34px; font-weight: 800; letter-spacing: -0.02em">Plus Jakarta Sans: the film’s words</span>'
             f'<span style="{MONO}; font-size: 28px">JetBrains Mono: every domain and address</span>'
             f'<span data-ui="sample" style="{UI}; font-size: 28px; color: {INK_SOFT}">Inter: RedirHub UI only (beats 26–27)</span>'
             f'<span data-hand style="{HAND}; font-size: 40px; color: {INK_SOFT}">Caveat: the 1994 props only</span>'
             f'<span style="font-size: 23px; line-height: 1.45; color: {INK_MUTE}; margin-top: 8px">Amazon’s logo: the official file, whole, on its own card; never beside RedirHub’s.</span></div>'
             + _head(1120, 880, 'MOTION GRAMMAR · NO WHOOSHES, SPINS OR GLITCHES') +
             f'<div style="position: absolute; left: 1120px; top: 920px; width: 1160px">{grammar}</div>')
    return board(inner)


@F('w50-Sound', 'Sound, voice and timing')
def _sound():
    cues = _rows((('Documentary bed', 'low and slow, under every word (≥ 11 LU below the voice); generated pad or a licensed track (open-questions.md)'),
                  ('Keyboard taps', 'the address typed: Hook, WhereTo, ExtraE. A story beat, so it counts as a cue'),
                  ('Thread ping', 'one soft ping when a thread arrives (Hook, Flip, Typos, Home301, StillAddress)'),
                  ('Paper · pin', 'a page turns into 1994; a pin goes into the cork (Chosen, Locks)'),
                  ('Low tone', 'one, as the fake warning appears (Trap2018)'),
                  ('Silence', 'after “Nothing.” in the epilogue; the bed drops out'),
                  ('Never', 'whooshes, a “fixed” chime, clicks or hover sounds')), a_w=300)
    voice = _rows((('Cold open', 'intrigued, softly · quietly amused · matter-of-fact · warm, curious'),
                   ('1 · The name', 'storytelling, slow · lightly amused · thoughtful · warm'),
                   ('2 · The tag', 'curious · slow, suspicious · matter-of-fact · dry · softly · reflective'),
                   ('3 · The missing O', 'curious · playful · intrigued · serious, low · thoughtful'),
                   ('Your names', 'warm · thoughtful · friendly · reassuring · confident'),
                   ('Epilogue', 'lightly · deadpan · warm, slow'),
                   ('Sign-off', 'warm · friendly, inviting')), a_w=300, a_color=INK)
    nums = ''.join(f'<div style="display: flex; flex-direction: column; gap: 6px"><span style="{MONO}; font-size: 40px; color: {TEAL}">{a}</span><span style="font-size: 24px; color: {INK_SOFT}">{b}</span></div>'
                   for a, b in (('~4:50', '4:30 of story + a 20 s end-screen hold'), ('140 wpm', 'narration pace, [pause] ≈ 0.8 s'), ('≤ 6 / 30 s', 'cues, only on story beats'), ('−14 LUFS', 'master, voice on top')))
    inner = (f'<div style="position: absolute; left: 120px; top: 90px; font-size: 26px; font-weight: 700; letter-spacing: 0.22em; color: {INK_MUTE}">SOUND · VOICE · TIMING · W50</div>'
             f'<div style="position: absolute; left: 120px; top: 140px; font-size: 72px; font-weight: 800; letter-spacing: -0.03em">Quiet enough to hear a thread arrive.</div>'
             + _head(120, 290, 'SOUND · ONLY ON STORY BEATS') +
             f'<div style="position: absolute; left: 120px; top: 330px; width: 1100px">{cues}</div>'
             + _head(1300, 290, 'VOICE · ELEVENLABS V3 TAGS, BY CHAPTER') +
             f'<div style="position: absolute; left: 1300px; top: 330px; width: 980px">{voice}</div>'
             f'<div style="position: absolute; left: 120px; top: 1160px; width: 2160px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 28px; padding-top: 26px; border-top: 1px solid rgba(255,255,255,0.12)">{nums}</div>')
    return board(inner)



def main():
    only = sys.argv[1:]
    os.makedirs(OUT, exist_ok=True)
    for name, (title, fn) in FRAMES.items():
        if only and not any(o in name for o in only):
            continue
        res = fn()
        body, w, h = (res if isinstance(res, tuple) else (res, 1920, 1080))
        open(os.path.join(OUT, name + '.dc.html'), 'w').write(page(f'W50 · {title}', body, w, h))
        print('wrote', name)


if __name__ == '__main__':
    main()
