#!/usr/bin/env python3
"""W50 v3 · key frames, pass 3 (Leo's picks of 2026-12-08). Pass 1 and pass 2 stay as they are.

    python3 youtube/02_videos/2026-W50_amazon-typo-domains/style-canvas/build_frames_v3.py [names...]

Writes style-canvas/project/w50v3-*.dc.html in script order (v2.2): Inter only, the neutral rooms, one idea and
1-3 words a frame, Leo's picks (D1 name tag, D3 dictionary, F2 then-and-now photos, C1 swing tag, C2 receipt, H1
funnel, A2 stamp, E5 mystery boxes, B3 taxi, E6 red X, A1 paper plane) built from scratch in one soft-3D language.
Motion hooks as before: data-o (fade/rise), data-draw (a line drawing on).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from w50v3_base import *  # noqa: F401,F403

OUT = os.path.join(HERE, 'project')
FRAMES = {}


def Fr(name, title):
    def deco(fn):
        FRAMES[name] = (title, fn)
        return fn
    return deco


def amz(x, y, w=440, h=240, hook='amz'):
    return place(x, y, amazon_card(w, h), extra=f' data-o="{hook}"')


# ================================================================ cold open (beats 1-4)
@Fr('w50v3-Hook', 'Type it. Press Enter. (1-2)')
def _hook():
    # the full bar -> card layout, 1 of 3
    return frame('navy',
                 place(120, 440, address_bar('relentless.com', w=820, size=60, dark=True), extra=' data-o="bar"')
                 + thread([(960, 500), (1150, 480), (1330, 500)], hook='t1', end='arrive')
                 + amz(1320, 370, 480, 260))


@Fr('w50v3-Glitch', 'Not a glitch. (3a)')
def _glitch():
    bar = address_bar('relentless.com', w=820, size=60, dark=True, cursor=False)
    tear = ''.join(f'<div data-bg style="position: absolute; left: {120 + dx}px; top: {300 + dy}px; width: 900px; height: {h}px; overflow: hidden">'
                   f'<div style="position: absolute; left: 0; top: {-dy}px">{bar}</div></div>' for dy, h, dx in ((0, 44, 0), (44, 30, 52), (74, 46, -20)))
    tear += f'<div data-bg style="position: absolute; left: 96px; top: 348px; width: 900px; height: 20px; background: rgba(124,183,232,0.35); mix-blend-mode: screen"></div>'
    return frame('char', tear + word('Not a glitch.', 120, 620, size=140, color=WHITE))


@Fr('w50v3-Since', 'Since 1994. (3b)')
def _since():
    rec = record_card([('DOMAIN', 'relentless.com'), ('REGISTERED', 'Sep 25, 1994'), ('HELD BY', 'Amazon Technologies, Inc.')], w=900)
    return frame('warm', place(120, 170, rec, extra=' data-o="rec"') + word('Since 1994.', 120, 760, size=130, color=CHAR))


@Fr('w50v3-SeriesTitle', 'Where Does It Go? (4)')
def _series():
    cards = ''.join(place(1120 + k * 190, 640 + (k % 2) * 30, slab(170, 230, c, 18, inner=f'<div style="height: 100%; display: flex; align-items: center; justify-content: center; '
                                                                       f'font-size: 90px; font-weight: 800; color: {WHITE}">?</div>'), extra=f' data-o="f{k}"')
                    for k, c in enumerate((GRAPH, GRAPH, GRAPH)))
    first = place(820, 610, slab(260, 230, WHITE, 18, inner=f'<div style="height: 100%; display: flex; align-items: center; justify-content: center; font-size: 34px; font-weight: 600; color: {CHAR}">relentless.com</div>'), extra=' data-o="f9"')
    return frame('char', kicker('A SERIES · #1', color=SKY)
                 + word('Where Does<br>It Go?', 120, 200, size=170, color=WHITE, w=1100, lh=0.95)
                 + contact(800, 860, 1000, 60, 0.4) + first + cards)


# ================================================================ chapter 1 (beats 5-10)
@Fr('w50v3-Ch1', 'Chapter 1 · The name that almost was')
def _ch1():
    ghost = f'<div data-bg style="position: absolute; left: 1150px; top: 620px; opacity: 0.08">{name_tag("Cadabra", w=560)}</div>'
    return chapter_card(1, 'The name that almost was', motif=ghost)


@Fr('w50v3-Cadabra', '1994: Cadabra (5)')
def _cadabra():
    pc = place(160, 160, computer(720))
    tag = place(960, 260, name_tag('Cadabra', w=640), extra=' data-o="tag"')
    return frame('paper', chip('1994', 120, 100, fg=INK, bg='rgba(255,255,255,0.75)') + contact(220, 830, 600, 40, 0.18) + pc + tag)


@Fr('w50v3-Cadaver', '"…cadaver?" (6) · the scribble')
def _cadaver():
    tag = place(560, 240, name_tag('Cadabra', w=760, scribble=True), extra=' data-o="tag"')
    return frame('paper', place(170, 380, emoji('telephone', 260), extra=' data-o="phone"') + tag
                 + word('Cadaver?', 1360, 640, size=96, color=INK, w=440, hook='heard'))


@Fr('w50v3-Dictionary', 'relentless: not stopping (7, insert)')
def _dict():
    return frame('paper', place(370, 210, dictionary(1140), extra=' data-o="book"'))


@Fr('w50v3-Relentless', 'Relentless, registered (7)')
def _relentless():
    tag = place(200, 230, name_tag('<s style="text-decoration-thickness: 5px">Cadabra</s>', w=620, written2='Relentless'), extra=' data-o="tag"')
    reg = place(1020, 340, slab(760, 300, INK, 26, inner=(
        f'<div style="padding: 44px 48px"><div style="font-size: 26px; font-weight: 700; letter-spacing: 0.18em; color: {SAND}">REGISTERED</div>'
        f'<div style="font-size: 66px; font-weight: 600; letter-spacing: -0.02em; color: {WHITE}; margin-top: 14px">relentless.com</div>'
        f'<div style="font-size: 34px; font-weight: 600; color: {SAND}; margin-top: 10px; font-variant-numeric: tabular-nums">Sep 25, 1994</div></div>')), extra=' data-o="reg"')
    return frame('paper', tag + reg)


@Fr('w50v3-Chose', 'He chose Amazon (8)')
def _chose():
    tag = place(640, 170, name_tag('<s style="text-decoration-thickness: 5px">Relentless</s>', w=640, written2='Amazon'), extra=' data-o="tag"')
    return frame('paper', tag)


def _mini_trace(scale=1.0):
    """The photo's picture: the address bar, the thread, Amazon's card (a still of the trace)."""
    return (f'<div style="position: absolute; left: 0; top: 0; width: 1600px; height: 1480px; transform: scale({0.29 * scale}); transform-origin: 0 0; background: {NAVY}">'
            + place(80, 620, address_bar('relentless.com', w=620, size=56, dark=True, cursor=False))
            + thread([(720, 676), (900, 660), (1040, 676)], hook='pt', end='arrive')
            + place(1050, 560, amazon_card(460, 240)) + '</div>')


def _photo_1994():
    return (f'<div style="position: absolute; inset: 0; background: {PAPER}">'
            f'<div style="position: absolute; left: 40px; top: 170px; width: 384px; height: 74px; border-radius: 37px; background: {WHITE}; box-shadow: 0 8px 18px rgba(0,0,0,0.12); '
            f'display: flex; align-items: center; padding-left: 28px; box-sizing: border-box; font-size: 34px; font-weight: 500; color: {CHAR}">relentless.com</div></div>')


@Fr('w50v3-ThenNow', 'Then and now (8-9)')
def _thennow():
    p1 = place(260, 200, instant_photo('1994 · registered', _photo_1994(), w=520), extra=' data-o="p1"')
    p2 = place(1060, 230, instant_photo('2026 · still Amazon', _mini_trace(), w=520, develop=0.85), extra=' data-o="p2"')
    return frame('warm', contact(270, 900, 520, 40, 0.2) + contact(1070, 930, 520, 40, 0.2) + p1 + p2)


@Fr('w50v3-Plane', 'The shop is over there (9)')
def _plane():
    # the paper plane carries the visitor across the redirect: the card alone, no bar (layout variety)
    path = thread([(120, 760), (520, 640), (960, 560), (1260, 520)], hook='flight', width=5, color=SKY)
    return frame('warm', path + place(760, 470, paper_plane(260), extra=' data-o="plane"') + amz(1280, 390, 520, 280)
                 + word('Over there.', 120, 170, size=110, color=CHAR))


@Fr('w50v3-FaceDown', 'Not the only one (10)')
def _facedown():
    rel = place(200, 400, slab(460, 220, WHITE, 18, inner=f'<div style="height: 100%; display: flex; align-items: center; justify-content: center; font-size: 46px; font-weight: 600; color: {CHAR}">relentless.com</div>'))
    fds = ''.join(place(x, y, slab(380, 220, GRAPH, 18, inner=f'<div style="height: 100%; display: flex; align-items: center; justify-content: center; font-size: 110px; font-weight: 800; color: {SKY}">?</div>'), extra=f' data-o="fd{k}"')
                  for k, (x, y) in enumerate(((800, 300), (1300, 470))))
    return frame('char', contact(200, 650, 460, 40, 0.35) + rel + fds + place(1520, 600, emoji('magnifying_glass_tilted_left', 220), extra=' data-o="lens"'))


# ================================================================ chapter 2 (beats 11-16)
@Fr('w50v3-Ch2', 'Chapter 2 · The other names')
def _ch2():
    ghost = f'<div data-bg style="position: absolute; left: 1200px; top: 700px; opacity: 0.08">{swing_tag("awake.com-20", w=520, color=WHITE)}</div>'
    return chapter_card(2, 'The other names', motif=ghost)


@Fr('w50v3-Flip', 'awake.com, browse.com land on Amazon too (11)')
def _flip():
    # the full bar -> card layout, 2 of 3
    return frame('navy',
                 place(120, 250, address_bar('awake.com', w=620, size=52, dark=True, cursor=False), extra=' data-o="a"')
                 + place(120, 560, address_bar('browse.com', w=620, size=52, dark=True, cursor=False), extra=' data-o="b"')
                 + thread([(760, 302), (1000, 302), (1300, 470)], hook='t5', end='arrive')
                 + thread([(760, 612), (1000, 612), (1300, 540)], hook='t6', end='arrive')
                 + amz(1310, 380, 480, 260))


@Fr('w50v3-SwingTag', 'The tag at the end (12)')
def _swing():
    bar = address_bar('…amazon.com/…', w=760, size=56, cursor=False)
    string = (f'<svg style="position: absolute; left: 860px; top: 300px; overflow: visible" width="300" height="260" aria-hidden="true" fill="none">'
              f'<path data-draw="string" d="M0 10 C 60 40, 120 120, 176 214" stroke="{GRAPH}" stroke-width="5" stroke-linecap="round"></path></svg>')
    return frame('warm', place(120, 250, bar) + string + place(1010, 470, swing_tag('awake.com-20', w=560), extra=' data-o="tag"')
                 + contact(1010, 760, 560, 40, 0.16))


@Fr('w50v3-Receipt', 'A tag earns a commission (13)')
def _receipt():
    r = receipt([('Book', '$14.99'), ('Shipping', '$0.00'), ('Tag', 'awake.com-20'), ('Commission', 'paid')], hi=2, w=620, extra_line='Thank you for shopping…')
    return frame('mist', place(150, 120, r, extra=' data-o="receipt"') + word('A cut.', 1060, 440, size=150, color=CHAR, w=700))


@Fr('w50v3-Collecting', 'So who is collecting? (14a)')
def _collect():
    card = slab(720, 300, WHITE, 24, inner=(
        f'<div style="padding: 44px 50px"><div style="font-size: 26px; font-weight: 700; letter-spacing: 0.18em; color: {GRAPH}; opacity: 0.7">PAID TO</div>'
        f'<div style="margin-top: 26px; height: 120px; border-radius: 16px; background: {MIST}; display: flex; align-items: center; justify-content: center; '
        f'font-size: 90px; font-weight: 800; color: {GRAPH}">?</div></div>'))
    return frame('char', place(1080, 300, swing_tag('awake.com-20', w=520), extra=' data-o="tag"') + place(120, 260, card, extra=' data-o="payee"')
                 + word('Who?', 120, 700, size=150, color=WHITE, w=900))


@Fr('w50v3-Holder', 'The holder: Amazon (14b)')
def _holder():
    rec = record_card([('DOMAIN', 'awake.com'), ('REGISTERED', 'Sep 20, 1994'), ('HELD BY', 'Amazon Technologies, Inc.')], w=920)
    return frame('warm', place(120, 200, rec, extra=' data-o="rec"')
                 + thread([(1060, 480), (1160, 470), (1240, 470)], hook='th', end='arrive', width=6)
                 + amz(1250, 360, 480, 260, hook='stamp'))


@Fr('w50v3-OwnDoor', "The tag on Amazon's own door (14c)")
def _owndoor():
    string = (f'<svg style="position: absolute; left: 1030px; top: 560px; overflow: visible" width="200" height="200" aria-hidden="true" fill="none">'
              f'<path d="M0 0 C 30 40, 60 90, 96 150" stroke="{MIST}" stroke-width="5" stroke-linecap="round"></path></svg>')
    return frame('char', amz(560, 330, 520, 280, hook='amz') + string + place(1100, 690, swing_tag('awake.com-20', w=480), extra=' data-o="tag"')
                 + word('Why?', 120, 160, size=140, color=WHITE, w=900))


@Fr('w50v3-Bookmall', 'bookmall.com: nowhere (15)')
def _bookmall():
    err = slab(460, 260, WHITE, 24, inner=(f'<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px">'
                                          f'<span style="font-size: 54px; font-weight: 800; color: {CHAR}">Error</span></div>'))
    return frame('char', place(120, 420, address_bar('bookmall.com', w=640, size=52, dark=True, cursor=False))
                 + thread([(780, 472), (980, 472), (1130, 472)], hook='t9', end='dead')
                 + place(1200, 340, err, extra=' data-o="err"') + place(1560, 520, emoji('cactus', 240), extra=' data-o="cactus"'))


@Fr('w50v3-PickUp', 'A name let go can be picked up (16)')
def _pickup():
    t = place(640, 260, name_tag('your old name', w=640), extra=' data-o="tag"')
    return frame('mist', t + contact(650, 760, 640, 50, 0.2) + word('Up for grabs.', 120, 820, size=110, color=CHAR, w=1680, align='center'))


# ================================================================ chapter 3 (beats 17-22)
@Fr('w50v3-Ch3', 'Chapter 3 · What Amazon holds on to')
def _ch3():
    ghost = f'<div data-bg style="position: absolute; left: 1250px; top: 600px; opacity: 0.08">{funnel(400, WHITE)}</div>'
    return chapter_card(3, 'What Amazon holds on to', motif=ghost)


@Fr('w50v3-Funnel', 'Every typo lands home (17-18)')
def _funnel():
    # the full bar -> card layout, 3 of 3 (the typos in, one address out)
    chips = (place(250, 130, pill('amzon.com', size=40), extra=' data-o="c0"') + place(520, 60, pill('amazn.com', size=40), extra=' data-o="c1"')
             + place(700, 190, pill('amaozn.com', size=40), extra=' data-o="c2"'))
    return frame('warm', chips + place(330, 270, funnel(540)) + place(320, 820, address_bar('amazon.com', w=580, size=44, cursor=False), extra=' data-o="out"')
                 + thread([(930, 864), (1150, 850), (1300, 700)], hook='tf', end='arrive') + amz(1310, 520, 480, 260))


@Fr('w50v3-MissingO', 'amazon.cm: the o left out (19a)')
def _missingo():
    w = (f'<div style="position: absolute; left: 0; top: 400px; width: 1920px; text-align: center; font-size: 200px; font-weight: 600; letter-spacing: -0.03em; color: {WHITE}">'
         f'amazon.c<span style="display: inline-block; width: 0.6em"></span>m</div>'
         f'<div data-o="o" style="position: absolute; left: 1218px; top: 190px; font-size: 200px; font-weight: 600; color: {ORANGE}">o</div>')
    return frame('char', w)


@Fr('w50v3-Stamps', '.cm is Cameroon (19b)')
def _stamps():
    sheet = slab(1260, 560, WHITE, 24, depth=0.6)
    st = ''.join(place(240 + k * 300, 230, stamp(c, l, col, w=240, mark=(c == '.cm')), extra=f' data-o="s{k}"')
                 for k, (c, l, col) in enumerate(((' .uk', 'UNITED KINGDOM', SKY), ('.de', 'GERMANY', SAGE), ('.fr', 'FRANCE', VIOLET), ('.cm', 'CAMEROON', BERRY))))
    return frame('mist', place(180, 180, sheet) + st + word('Cameroon.', 120, 800, size=110, color=CHAR, w=1680))


@Fr('w50v3-Map', 'Cameroon on the map (19c)')
def _map():
    m = json.load(open(os.path.join(HERE, 'cameroon-map.json')))
    relief = f'<img data-bg src="{A}cameroon-relief.png" alt="" style="position: absolute; left: 0; top: 0; width: 1920px; height: 1080px">'
    borders = (f'<svg data-bg style="position: absolute; left: 0; top: 0" width="1920" height="1080" aria-hidden="true" fill="none">'
               f'<path d="{m["others"]}" stroke="rgba(255,255,255,0.16)" stroke-width="1.5"></path>'
               f'<path data-draw="cm" d="{m["border"]}" stroke="{WHITE}" stroke-width="3.5" stroke-linejoin="round"></path></svg>')
    sh = 'text-shadow: 0 2px 10px rgba(11,18,32,0.9)'
    cities = ''
    for c in m['cities']:
        x, y = c['x'], c['y']
        r = 13 if c['capital'] else 10
        cities += (f'<div style="position: absolute; left: {x - r}px; top: {y - r}px; width: {2 * r}px; height: {2 * r}px; border-radius: 50%; background: {WHITE}; '
                   f'box-shadow: 0 0 0 4px {NAVY}"></div>')
        if c['name'] == 'Douala':
            cities += f'<div style="position: absolute; left: {x - 236}px; top: {y - 24}px; width: 200px; text-align: right; font-size: 38px; font-weight: 700; color: {WHITE}; {sh}">Douala</div>'
        else:
            cities += f'<div style="position: absolute; left: {x + 26}px; top: {y - 24}px; font-size: 38px; font-weight: 700; color: {WHITE}; {sh}">Yaoundé</div>'
    title = f'<div style="position: absolute; left: 120px; top: 110px; font-size: 92px; font-weight: 800; letter-spacing: -0.04em; color: {WHITE}; {sh}">Cameroon</div>'
    return frame('navy', title + cities, under=relief + borders)


@Fr('w50v3-Clipping', '2018: the clipping (20)')
def _clipping():
    clip = slab(1080, 0, WHITE, 6, extra_style='height: auto', inner=(
        f'<div style="padding: 46px 56px 40px"><div style="display: flex; justify-content: space-between; padding-bottom: 18px; border-bottom: 3px solid {CHAR}">'
        f'<span style="font-size: 26px; font-weight: 800; letter-spacing: 0.18em; color: {CHAR}">SECURITY NEWS</span>'
        f'<span style="font-size: 26px; font-weight: 700; color: {CHAR}; font-variant-numeric: tabular-nums">MARCH 2018</span></div>'
        f'<div style="font-size: 84px; font-weight: 800; line-height: 1.02; letter-spacing: -0.04em; color: {CHAR}; margin-top: 30px">1,000+ lookalike .cm domains</div>'
        f'<div style="font-size: 36px; font-weight: 600; color: {GRAPH}; margin-top: 22px">Walmart · Chase · Costco</div>'
        f'<div style="font-size: 22px; font-weight: 600; color: {GRAPH}; opacity: 0.6; margin-top: 26px">Source: KrebsOnSecurity, Mar 29, 2018</div></div>'))
    warn = slab(470, 0, WHITE, 16, extra_style='height: auto; overflow: hidden', inner=(
        f'<div style="height: 56px; background: {RED}; display: flex; align-items: center; justify-content: space-between; padding: 0 22px">'
        f'<span style="font-size: 26px; font-weight: 800; color: {WHITE}">WARNING</span>'
        f'<span style="padding: 4px 10px; border-radius: 6px; background: {CHAR}; color: {WHITE}; font-size: 20px; font-weight: 700; letter-spacing: 0.1em">ILLUSTRATION</span></div>'
        f'<div style="padding: 24px 26px; font-size: 34px; font-weight: 800; line-height: 1.1; color: {CHAR}">Malware alert!</div>'))
    return frame('warm', place(1300, 560, warn, extra=' data-o="warn"') + place(120, 190, clip, extra=' data-o="clip"'))


@Fr('w50v3-Targeted', '2024: top three targeted (21)')
def _targeted():
    rows = [('Google', 28.8, False), ('Microsoft', 23.6, False), ('Amazon', 22.3, True)]
    out = ''
    for k, (n, v, a) in enumerate(rows):
        y = 320 + k * 160
        bw = v / 28.8 * 900
        out += (small(n, 120, y + 14, size=50, color=WHITE, w=340, weight=700) if not a else place(120, y - 10, amazon_card(300, 110)))
        out += place(480, y + 18, slab(int(bw), 64, ORANGE if a else SKY, 14, depth=0.6), extra=f' data-o="b{k}"')
        out += small(f'{v}%', 480 + bw + 28, y + 22, size=46, color=WHITE, w=220, weight=800)
    return frame('char', chip('2024', 120, 110, fg=WHITE, bg='rgba(255,255,255,0.10)') + word('Top three.', 120, 190, size=96, color=WHITE) + out
                 + small('Share of lookalike-domain cases · Zscaler ThreatLabz, Sept 2024', 124, 820, size=26, color=MIST, w=1500))


@Fr('w50v3-Locks', 'Locked before anyone else (22)')
def _locks():
    names = ['amzon.com', 'amazn.com', 'amaozn.com', 'amazon.cm']
    cards = ''.join(place(120 + (k % 2) * 520, 220 + (k // 2) * 220, slab(480, 160, WHITE, 18, inner=(
        f'<div style="position: absolute; left: 0; top: 0; bottom: 0; width: 12px; border-radius: 18px 0 0 18px; background: {TEAL}"></div>'
        f'<div style="height: 100%; display: flex; align-items: center; justify-content: center; font-size: 48px; font-weight: 600; color: {CHAR}">{n}</div>')), extra=f' data-o="k{k}"')
        for k, n in enumerate(names))
    return frame('mist', cards + place(1250, 260, emoji('locked', 300), extra=' data-o="lock"') + contact(1250, 570, 300, 40, 0.2)
                 + word('Locked.', 120, 760, size=150, color=CHAR))


# ================================================================ your names (beats 23-27)
@Fr('w50v3-Boxes', 'Your names: mystery boxes (23)')
def _boxes():
    labs = [('old brand', SAND), ('retired', SAGE), ('pre-rebrand', SKY), ('typo', BERRY)]
    out = ''
    for k, (lab, col) in enumerate(labs):
        x = 140 + k * 420
        out += contact(x + 10, 700, 360, 40, 0.2) + place(x, 380, box3d(300, col, '?', cobweb=(k == 1)), extra=f' data-o="b{k}"')
        out += small(lab, x, 760, size=36, color=GRAPH, w=380, weight=700, align='center')
    return frame('warm', word('Your names.', 120, 150, size=110, color=CHAR) + out)


def _street_map():
    roads = ''.join(f'<path d="{d}" stroke="{WHITE}" stroke-width="{sw}" stroke-linecap="round" fill="none"></path>' for d, sw in (
        ('M0 640 L1920 600', 46), ('M520 0 L600 1080', 40), ('M1300 0 L1240 1080', 40), ('M0 300 L1920 340', 30), ('M900 1080 L1700 0', 30)))
    blocks = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{c}" fill-opacity="0.55"></rect>' for x, y, w, h, c in (
        (640, 380, 280, 180, SAGE), (1360, 120, 300, 160, SAND), (120, 700, 360, 240, SKY), (1380, 700, 380, 260, SAGE)))
    return f'<svg data-bg style="position: absolute; left: 0; top: 0" width="1920" height="1080" aria-hidden="true">{blocks}{roads}</svg>'


@Fr('w50v3-Taxi', 'Where does it take them? (24) · the taxi')
def _taxi():
    route = thread([(300, 620), (900, 610), (1240, 600), (1300, 260)], hook='route', width=8, color=BLUE)
    wrong = thread([(1240, 600), (1500, 760), (1760, 820)], hook='wrong', width=8, color=BERRY)
    pin_home = place(1262, 196, slab(80, 80, TEAL, 40), extra=' data-o="home"')
    banner = place(1180, 820, pill('Recalculating…', color=CHAR, fg=WHITE, size=36), extra=' data-o="recalc"')
    return frame('mist', route + wrong + pin_home + place(700, 520, taxi(420), extra=' data-o="cab"') + banner
                 + word('Where to?', 120, 120, size=110, color=CHAR), under=_street_map())


@Fr('w50v3-Home301', 'Point each one home: a 301 (25)')
def _home():
    labs = [('old brand', SAND), ('retired', SAGE), ('pre-rebrand', SKY), ('typo', BERRY)]
    out = ''.join(place(140, 160 + k * 190, box3d(150, col, '', cobweb=False), extra=f' data-o="h{k}"') for k, (lab, col) in enumerate(labs))
    out += ''.join(thread([(370, 250 + k * 190), (800, 250 + k * 190), (1220, 520)], hook=f'th{k}', end=None, width=6) for k in range(4))
    home = slab(480, 240, WHITE, 26, inner=f'<div style="height: 100%; display: flex; align-items: center; justify-content: center; font-size: 46px; font-weight: 800; color: {CHAR}">your site</div>')
    return frame('warm', out + place(1230, 400, home) + place(1300, 680, pill('301', color=TEAL, fg=WHITE, size=56), extra=' data-o="chip"')
                 + place(1590, 300, emoji('locked', 150), extra=' data-o="lock"'))


@Fr('w50v3-Checker', 'Check any domain (26)')
def _checker():
    hops = [('http://relentless.com', '301'), ('https://relentless.com', '302'), ('https://www.amazon.com', '200')]
    rows = ''.join(f'<div style="display: flex; align-items: center; gap: 18px; padding: 18px 26px; border-top: 1px solid #EAECF0">'
                   f'<span style="width: 36px; height: 36px; border-radius: 50%; background: #F2F4F7; color: #344054; font-size: 18px; font-weight: 700; display: flex; align-items: center; justify-content: center">{k + 1}</span>'
                   f'<span style="font-size: 26px; color: #181D27; flex: 1">{u}</span>'
                   f'<span style="font-size: 20px; font-weight: 700; padding: 6px 12px; border-radius: 8px; background: {"#ECFDF3" if c == "200" else "#E8F0F8"}; color: {"#067647" if c == "200" else "#1962A4"}">{c}</span></div>'
                   for k, (u, c) in enumerate(hops))
    ui = (f'<div data-ui="checker" style="width: 1240px; border-radius: 22px; background: #FFFFFF; overflow: hidden; {lift(1.0)}">'
          f'<div style="padding: 28px 30px 22px; display: flex; flex-direction: column; gap: 18px">'
          f'<span style="font-size: 28px; font-weight: 600; color: #181D27">Redirect Checker</span>'
          f'<div style="display: flex; gap: 14px"><div style="flex: 1; height: 64px; border-radius: 12px; box-shadow: inset 0 0 0 1px #D0D5DD; display: flex; align-items: center; padding: 0 20px; font-size: 26px; color: #181D27">relentless.com</div>'
          f'<span style="display: inline-flex; align-items: center; padding: 0 28px; border-radius: 12px; background: {BLUE}; color: #FFFFFF; font-size: 24px; font-weight: 600">Check</span></div></div>{rows}</div>')
    return frame('mist', place(340, 190, ui, extra=' data-o="card"') + place(1480, 560, emoji('magnifying_glass_tilted_left', 200), extra=' data-o="lens"')
                 + word('Check it.', 340, 760, size=96, color=CHAR, w=900))


@Fr('w50v3-Dashboard', 'Which names people still type (27)')
def _dash():
    rows = [('myoldbrand.com', 41), ('mybarnd.com', 17), ('mybrandv1.com', 6), ('myretiredproduct.com', 0)]
    mx = max(r[1] for r in rows)
    body = ''.join(f'<div style="display: flex; align-items: center; gap: 22px; height: 76px; padding: 0 30px; border-top: 1px solid #EAECF0">'
                   f'<span style="font-size: 26px; color: #181D27; width: 400px">{d}</span>'
                   f'<span style="flex: 1; height: 12px; border-radius: 6px; background: #F2F4F7; position: relative"><span style="position: absolute; left: 0; top: 0; bottom: 0; width: {c / mx * 100:.0f}%; border-radius: 6px; background: {BLUE}"></span></span>'
                   f'<span style="width: 70px; text-align: right; font-size: 26px; font-weight: 600; color: #181D27">{c}</span></div>' for d, c in rows)
    ui = (f'<div data-ui="analytics" style="width: 1240px; border-radius: 22px; background: #FFFFFF; overflow: hidden; box-shadow: 0 30px 80px rgba(16,24,40,0.18), inset 0 0 0 1px #EAECF0">'
          f'<div style="display: flex; align-items: center; gap: 26px; padding: 26px 30px 18px"><img data-logo src="w50v3-assets/redirhub-logo-color.svg" alt="RedirHub" style="height: 34px">'
          f'<span style="font-size: 28px; font-weight: 600; color: #181D27">Analytics</span>'
          f'<span style="margin-left: auto; font-size: 22px; font-weight: 600; color: #181D27; padding-bottom: 6px; border-bottom: 3px solid {BLUE}">Domains</span>'
          f'<span style="font-size: 22px; font-weight: 600; color: #717680; padding-bottom: 6px">Tags</span></div>'
          f'<div style="display: flex; padding: 10px 30px; font-size: 18px; font-weight: 600; color: #717680; background: #F9FAFB"><span style="width: 422px">Domain</span><span style="margin-left: auto">Clicks</span></div>'
          f'{body}</div>')
    ex = f'<span style="padding: 6px 12px; border-radius: 6px; background: #F2F4F7; font-size: 20px; font-weight: 700; letter-spacing: 0.1em; color: #717680">EXAMPLE</span>'
    return frame('white', place(340, 170, ui, extra=' data-o="card"') + place(340, 680, ex) + word('Still typed.', 340, 760, size=96, color=CHAR, w=900))


# ================================================================ epilogue (beats 28-30) + sign-off
@Fr('w50v3-Epilogue', 'Epilogue · One extra letter')
def _ep():
    e = f'<div data-bg style="position: absolute; left: 1320px; top: 40px; font-size: 900px; font-weight: 700; line-height: 1; color: rgba(124,183,232,0.08)">e</div>'
    return chapter_card(0, 'One extra letter', motif=e, kicker_text='EPILOGUE')


@Fr('w50v3-ExtraE', 'relenteless.com: nothing (28-29) · the late buzzer')
def _extrae():
    bar = address_bar(f'relent<span style="color: {ORANGE}">e</span>less.com', w=920, size=62, dark=True)
    return frame('char', place(120, 300, bar, extra=' data-o="bar"') + place(1300, 500, x_button(300), extra=' data-o="x"')
                 + word('Nothing.', 120, 640, size=150, color=WHITE, w=1000))


@Fr('w50v3-Callback', 'Still the address (30) · the photos return')
def _callback():
    p1 = place(900, 130, instant_photo('1994 · registered', _photo_1994(), w=420), extra=' data-o="p1"')
    p2 = place(1360, 170, instant_photo('2026 · still Amazon', _mini_trace(0.81), w=420), extra=' data-o="p2"')
    return frame('warm', p1 + p2 + word('Still the<br>address.', 120, 360, size=130, color=CHAR, w=820, lh=0.98))


@Fr('w50v3-SignOff', 'Sign-off + end-screen hold (31-32)')
def _signoff(end=True):
    return frame('char',
                 kicker(f'EPISODE #1 · relentless.com', y=120, color=MIST)
                 + word('Where Does<br>It Go?', 120, 220, size=124, color=WHITE, w=800, lh=0.98, hook='sotitle')
                 + small('Which domain next? ↓ Comments', 120, 520, size=44, color=WHITE, w=820, weight=700)
                 + thread([(-40, 660), (700, 640)], hook='st', width=5, end='arrive')
                 + f'<div style="position: absolute; left: 120px; top: 740px; width: 220px">{rh_logo(220)}</div>'
                 + small('RedirHub isn’t affiliated with Amazon.', 120, 830, size=30, color=MIST, w=800, weight=600),
                 extra=' data-endcard' if end else '')


def main():
    only = sys.argv[1:]
    os.makedirs(OUT, exist_ok=True)
    for name, (title, fn) in FRAMES.items():
        if only and not any(o in name for o in only):
            continue
        body = fn()
        open(os.path.join(OUT, name + '.dc.html'), 'w').write(page(f'W50 v3 · {title}', body))
        print('wrote', name)
    open(os.path.join(HERE, 'order-v3.txt'), 'w').write('\n'.join(FRAMES) + '\n')


if __name__ == '__main__':
    main()
