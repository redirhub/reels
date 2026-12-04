#!/usr/bin/env python3
"""W50 v2 · key frames, pass 2 (Leo's review of 2026-12-04). Pass 1 (build_frames.py, w50-*) stays as it is.

    python3 youtube/02_videos/2026-W50_amazon-typo-domains/style-canvas/build_frames_v2.py [names...]

Writes style-canvas/project/w50v2-*.dc.html: the series kit board (w50v2-World), the film's frames in script order,
the Alt frames beside the frames they would replace, and the System and Sound boards. Literal HTML built from
w50v2_base; motion hooks as before: data-o (fade/rise), data-draw (a thread or string drawing on).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from w50v2_base import *  # noqa: F401,F403

OUT = os.path.join(HERE, 'project')
FRAMES = {}


def F(name, title):
    def deco(fn):
        FRAMES[name] = (title, fn)
        return fn
    return deco


TRACE = 'Traced Dec 3, 2026 · Washington, D.C.'
DEMO = [('myoldbrand.com', 'an old brand'), ('myretiredproduct.com', 'a retired product'),
        ('mybrandv1.com', 'before the rebrand'), ('mybarnd.com', 'a typo of your name')]


def _amz(x, y, w=440, h=240, hook='amz'):
    return place(x, y, amazon_card(w, h), extra=f' data-o="{hook}"')


def glow(x, y, r=520, a=0.10):
    """A soft pool of medium-blue light behind a subject (never brighter than 0.10)."""
    return (f'<div data-bg style="position: absolute; left: {x - r}px; top: {y - r}px; width: {2 * r}px; height: {2 * r}px; border-radius: 50%; '
            f'background: radial-gradient(closest-side, rgba(28,109,182,{a}) 0%, rgba(28,109,182,0) 100%)"></div>')


# ================================================================ cold open (beats 1–4)
@F('w50v2-Hook', '02 · Hook: relentless.com → Amazon')
def _hook():
    return frame('navy',
                 glow(1580, 520, 560)
                 + place(120, 430, address_bar('relentless.com', w=820, size=60), extra=' data-o="bar"')
                 + place(120, 620, keycap('enter ⏎', 32), extra=' data-o="key"')
                 + thread([(960, 490), (1150, 470), (1330, 490)], hook='t1', end=None)
                 + hop(1150, 470)
                 + _amz(1340, 360, 480, 260))


def _torn_bar():
    """The Hook's bar, torn for one frame: three horizontal slices pushed sideways, light-blue and white ghosts."""
    bar = address_bar('relentless.com', w=820, size=60, cursor=False)
    out = ''
    for k, (dy, h, dx) in enumerate(((0, 44, 0), (44, 30, 46), (74, 46, -18))):
        out += (f'<div data-bg style="position: absolute; left: {120 + dx}px; top: {430 + dy}px; width: 900px; height: {h}px; overflow: hidden">'
                f'<div style="position: absolute; left: 0; top: {-dy}px">{bar}</div></div>')
    out += (f'<div data-bg style="position: absolute; left: 96px; top: 478px; width: 900px; height: 22px; background: rgba(124,183,232,0.35); mix-blend-mode: screen"></div>'
            f'<div data-bg style="position: absolute; left: 150px; top: 530px; width: 640px; height: 8px; background: rgba(255,255,255,0.55)"></div>')
    return out


@F('w50v2-Glitch', '03 · Not a glitch (fake-out)')
def _glitch():
    stamp = (f'<div style="padding: 26px 46px; border-radius: 18px; background: {WHITE}; box-shadow: 0 30px 80px rgba(0,0,0,0.55); '
             f'font-size: 112px; font-weight: 800; letter-spacing: -0.035em; color: {NAVY}; line-height: 1">Not a glitch.</div>')
    return frame('navy',
                 _torn_bar()
                 + f'<div data-bg style="position: absolute; left: 1340px; top: 360px; opacity: 0.35">{amazon_card(480, 260)}</div>'
                 + place(470, 640, stamp, extra=' data-o="stamp"')
                 + label('Not a hack, either.', 480, 860, size=44, color=LBLUE, w=900, weight=700, extra=' data-o="sub"'))


@F('w50v2-OnPurpose', '03b · On purpose: the record')
def _onpurpose():
    rec = record_card([('DOMAIN', 'relentless.com'), ('REGISTERED', 'Sep 25, 1994'), ('HELD BY', 'Amazon Technologies, Inc.')], w=820)
    return frame('navy',
                 glow(1500, 460, 520)
                 + place(120, 190, rec, extra=' data-o="rec"')
                 + thread([(960, 420), (1150, 400), (1330, 420)], hook='t2')
                 + _amz(1340, 290, 460, 250)
                 + chip('STILL POINTING THERE · DEC 2026', 1180, 580, size=26, hook=' data-o="still"')
                 + caption('On purpose.', y=740, size=96))


@F('w50v2-SeriesTitle', '04 · Series title + the case files')
def _series():
    strip = (f'<div data-bg style="position: absolute; left: 0; top: 640px; width: 1920px; height: 330px; background: {SURF}; '
             f'box-shadow: inset 0 2px 0 rgba(255,255,255,0.06), inset 0 -2px 0 rgba(0,0,0,0.4)"></div>')
    files = place(160, 720, card('relentless.com', 'kept', w=460, h=170), extra=' data-o="f0"') + ''.join(
        place(700 + k * 380, 720, card('', 'face_down', w=330, h=170), extra=f' data-o="f{k + 1}"') for k in range(3))
    return frame('navy',
                 strip
                 + eyebrow('A SERIES ABOUT FAMOUS DOMAINS', y=150)
                 + f'<div data-o="title" style="position: absolute; left: 120px; top: 200px; font-size: 180px; font-weight: 800; line-height: 1; letter-spacing: -0.045em">Where Does It Go?</div>'
                 + f'<div data-o="ep" style="position: absolute; left: 124px; top: 420px; font-size: 60px; font-weight: 800; color: {LBLUE}">#1 · {mono("relentless.com", WHITE)}</div>'
                 + files)


# ================================================================ chapter 1 · the name that almost was (beats 5–10)
def _ghost_year(text, x=980, y=120, size=520):
    return (f'<div data-bg style="position: absolute; left: {x}px; top: {y}px; font-size: {size}px; font-weight: 800; letter-spacing: -0.06em; line-height: 1; '
            f'color: rgba(28,109,182,0.10)">{text}</div>')


@F('w50v2-Ch1', '05 · Chapter 1 · The name that almost was')
def _ch1():
    return chapter_card(1, 'The name that almost was', motif=_ghost_year('1994', 1000, 560, 460))


def _screen(text, size=58, color='#8EB6DB'):
    """Text on the 1994 CRT (the Storyset computer, 760 px): the screen sits at x 241–550, y 131–360 of the art."""
    return (f'<div style="position: absolute; left: 250px; top: 150px; width: 290px; height: 190px; display: flex; flex-direction: column; justify-content: center; '
            f'padding-left: 18px; box-sizing: border-box; {MONO}; font-size: {size}px; font-weight: 600; color: {color}">{text}</div>')


@F('w50v2-Garage', '06 · 1994: Cadabra')
def _garage():
    pc = f'<div style="position: relative; width: 760px; height: 760px">{computer(760)}{_screen("Cadabra<span style=&quot;display: inline-block; width: 4px; height: 52px; background: #8EB6DB; margin-left: 6px; vertical-align: -6px&quot;></span>", 50)}</div>'
    return frame('paper',
                 chip('1994', 120, 110, color=BLUE, size=34)
                 + place(580, 60, pc)
                 + caption('Cadabra. As in <i>abracadabra.</i>', y=830, size=64, color=INK))


@F('w50v2-Phone', '07 · Over the phone: cadaver')
def _phone():
    said = (f'<div style="padding: 26px 40px; border-radius: 26px 26px 26px 6px; background: {WHITE}; box-shadow: 0 24px 50px rgba(59,58,54,0.18); '
            f'font-size: 72px; font-weight: 800; letter-spacing: -0.03em; color: {INK}">“Cadabra.”</div>')
    heard = (f'<div style="padding: 26px 40px; border-radius: 26px 26px 6px 26px; background: {NAVY}; box-shadow: 0 24px 50px rgba(59,58,54,0.25); '
             f'font-size: 72px; font-weight: 800; letter-spacing: -0.03em; color: {WHITE}">“…cadaver?”</div>')
    return frame('paper',
                 place(170, 300, emoji('telephone', 300), extra=' data-o="phone"')
                 + place(560, 250, said, extra=' data-o="said"')
                 + place(900, 470, heard, extra=' data-o="heard"')
                 + place(1500, 430, emoji('coffin', 230), extra=' data-o="coffin"')
                 + label('what the lawyer heard', 900, 640, size=30, color=INK2, w=600, weight=700))


@F('w50v2-Phone-Alt', '07 · Alt: the record scratch (no coffin)')
def _phone_alt():
    word = (f'<div style="position: absolute; left: 120px; top: 300px; width: 1680px; text-align: center; font-size: 220px; font-weight: 800; letter-spacing: -0.05em; '
            f'line-height: 1; color: {INK}">Cada<span style="color: {BLUE}">ver</span>.</div>')
    ghost = (f'<div data-bg style="position: absolute; left: 120px; top: 300px; width: 1680px; text-align: center; font-size: 220px; font-weight: 800; letter-spacing: -0.05em; '
             f'line-height: 1; color: rgba(28,109,182,0.16); transform: translateX(-26px)">Cadabra.</div>')
    return frame('paper',
                 ghost + word
                 + place(160, 140, emoji('telephone', 150))
                 + label('Over the phone. A long pause.', 120, 640, size=44, color=INK2, w=1680, weight=700, align='center')
                 + chip('ALT · type does the joke; no emoji', 120, 860, color=BLUE, size=26))


@F('w50v2-Shortlist', '08 · The shortlist: Relentless, registered')
def _shortlist():
    rows = (f'<div data-hand style="{HAND}; font-size: 92px; font-weight: 700; color: {INK2}; line-height: 1.25"><s style="text-decoration-thickness: 5px">Cadabra</s></div>'
            f'<div data-hand style="{HAND}; font-size: 92px; font-weight: 700; color: {INK}; line-height: 1.25; display: inline-block; padding: 0 18px; margin-left: -18px; '
            f'border-radius: 10px; background: rgba(28,109,182,0.16)">Relentless</div>')
    pad = (f'<div style="width: 620px; height: 560px; box-sizing: border-box; padding: 40px 54px; border-radius: 12px; background: {WHITE}; '
           f'box-shadow: 0 30px 60px rgba(59,58,54,0.2), inset 0 10px 0 {BLUE}"><div style="font-size: 26px; font-weight: 700; letter-spacing: 0.18em; color: {GREY_INK}; margin: 6px 0 30px">NEW NAME?</div>{rows}</div>')
    reg = (f'<div style="width: 760px; box-sizing: border-box; padding: 30px 36px; border-radius: 14px; background: {NAVY}; box-shadow: 0 30px 60px rgba(59,58,54,0.3)">'
           f'<div style="{MONO}; font-size: 24px; letter-spacing: 0.16em; color: {LBLUE}">REGISTERED</div>'
           f'<div style="{MONO}; font-size: 60px; font-weight: 600; color: {WHITE}; margin-top: 12px">relentless.com</div>'
           f'<div style="{MONO}; font-size: 30px; color: {LBLUE}; margin-top: 10px">Sep 25, 1994</div></div>')
    return frame('paper',
                 chip('1994', 120, 110, color=BLUE, size=34)
                 + place(200, 230, pad, extra=' data-o="pad"')
                 + thread([(840, 520), (950, 500), (1030, 520)], hook='t3', width=6)
                 + place(1040, 400, reg, extra=' data-o="reg"'))


@F('w50v2-Chosen', '09 · Amazon chosen; relentless.com kept')
def _chosen():
    return frame('board',
                 place(220, 250, f'<div style="position: relative">{amazon_card(600, 320)}{pin(300, 2)}</div>', extra=' data-o="amz"')
                 + string([(520, 252), (1000, 300), (1390, 312)], hook='s1')
                 + place(1100, 310, card('relentless.com', 'kept', w=580, h=200, note='kept', note_size=32), extra=' data-o="card"')
                 + caption('Never let go.', y=780, size=88))


@F('w50v2-Door', '10 · A redirect: the shop is over there')
def _door():
    sign = (f'<div style="position: relative; width: 470px">'
            f'<svg style="position: absolute; left: 0; top: -70px" width="470" height="80" aria-hidden="true" fill="none">'
            f'<path d="M120 78 L235 8 L350 78" stroke="{LBLUE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
            f'<div style="position: absolute; left: 223px; top: -74px; width: 24px; height: 24px; border-radius: 50%; background: {WHITE}; box-shadow: 0 0 0 5px {BLUE}"></div>'
            f'<div style="padding: 34px 38px; border-radius: 16px; background: {WHITE}; box-shadow: 0 30px 60px rgba(0,0,0,0.5)">'
            f'<div style="font-size: 26px; font-weight: 700; letter-spacing: 0.16em; color: {GREY_INK}">A NOTE ON THE NAME</div>'
            f'<div style="font-size: 58px; font-weight: 800; letter-spacing: -0.03em; line-height: 1.05; color: {INK}; margin-top: 12px">The shop is over there →</div></div></div>')
    return frame('navy',
                 chip('30+ YEARS LATER', 120, 110, size=30)
                 + place(120, 250, address_bar('relentless.com', w=700, size=52, cursor=False))
                 + place(240, 490, sign, extra=' data-o="sign"')
                 + thread([(840, 302), (1080, 300), (1320, 330)], hook='t4', end='arrive')
                 + hop(1080, 300)
                 + _amz(1340, 220, 460, 250)
                 + trace_stamp(1060, 860, TRACE))


@F('w50v2-Door-Alt', '10 · Alt: the forwarding label')
def _door_alt():
    lab = (f'<div style="width: 980px; box-sizing: border-box; border-radius: 14px; background: {WHITE}; box-shadow: 0 30px 70px rgba(0,0,0,0.55); overflow: hidden">'
           f'<div style="padding: 18px 34px; background: {BLUE}; font-size: 28px; font-weight: 800; letter-spacing: 0.16em; color: {WHITE}">FORWARDING ORDER</div>'
           f'<div style="padding: 30px 34px; display: grid; grid-template-columns: 150px 1fr; row-gap: 18px; align-items: baseline">'
           f'<span style="font-size: 26px; font-weight: 700; letter-spacing: 0.1em; color: {GREY_INK}">OLD</span><span style="{MONO}; font-size: 54px; font-weight: 600; color: {INK}">relentless.com</span>'
           f'<span style="font-size: 26px; font-weight: 700; letter-spacing: 0.1em; color: {GREY_INK}">NEW</span><span style="font-size: 46px; font-weight: 800; color: {INK}">The shop is over there →</span></div></div>')
    return frame('navy',
                 chip('30+ YEARS LATER', 120, 110, size=30)
                 + place(120, 250, lab, extra=' data-o="label"')
                 + thread([(1110, 430), (1240, 420), (1350, 440)], hook='t4a', end='arrive')
                 + _amz(1360, 320, 440, 240)
                 + chip('ALT · the post office, not a door', 120, 860, color=BLUE, size=26))


@F('w50v2-FaceDown', '11 · Two more names, face down')
def _facedown():
    return frame('board',
                 place(160, 400, card('relentless.com', 'kept', w=520, h=190), extra=' data-o="c0"')
                 + string([(420, 402), (900, 262)], hook='s2')
                 + string([(420, 402), (1460, 452)], hook='s3')
                 + place(700, 260, card('', 'face_down', w=400, h=190), extra=' data-o="fd1"')
                 + place(1260, 450, card('', 'face_down', w=400, h=190), extra=' data-o="fd2"')
                 + place(1470, 560, emoji('magnifying_glass_tilted_left', 200), extra=' data-o="lens"')
                 + caption('Not the only one.', y=790, size=80))


# ================================================================ chapter 2 · the other names (beats 11–16)
@F('w50v2-Ch2', '12 · Chapter 2 · The other names')
def _ch2():
    backs = ''.join(f'<div data-bg style="position: absolute; left: {x}px; top: {y}px; width: 300px; height: 150px; border-radius: 10px; '
                    f'box-shadow: inset 0 0 0 2px rgba(124,183,232,0.14)"></div>' for x, y in ((1180, 150), (1530, 250), (1380, 760), (1700, 840)))
    return chapter_card(2, 'The other names', motif=backs)


@F('w50v2-Flip', '13 · awake.com, browse.com: they land on Amazon too')
def _flip():
    return frame('board',
                 place(140, 250, card('awake.com', 'plain', w=460, h=180), extra=' data-o="c1"')
                 + place(140, 590, card('browse.com', 'plain', w=460, h=180), extra=' data-o="c2"')
                 + thread([(600, 340), (900, 340), (1300, 460)], hook='t5', end='arrive')
                 + thread([(600, 680), (900, 680), (1300, 540)], hook='t6', end='arrive')
                 + _amz(1310, 370, 480, 260)
                 + trace_stamp(1010, 860, TRACE))


AWAKE_LAND = 'amazon.com/ref=as_li_ss_tl?ie=UTF8&amp;linkCode=sl2&amp;'


@F('w50v2-TagReveal', '14 · The tag at the end of the address')
def _tag():
    bar = (f'<div style="width: 1680px; height: 130px; box-sizing: border-box; padding: 0 44px; border-radius: 65px; background: rgba(255,255,255,0.05); '
           f'box-shadow: inset 0 0 0 2px rgba(255,255,255,0.18); display: flex; align-items: center; overflow: hidden">'
           f'<span style="{MONO}; font-size: 42px; font-weight: 500; color: {SOFT}; white-space: nowrap">www.amazon.com/…&amp;linkCode=sl2&amp;<span style="color: {WHITE}; font-weight: 600; '
           f'box-shadow: inset 0 -5px 0 {WHITE}">tag=awake.com-20</span>&amp;linkId=166a…</span></div>')
    lens = (f'<div style="width: 960px; height: 300px; box-sizing: border-box; border-radius: 150px; background: {NAVY}; box-shadow: inset 0 0 0 8px {WHITE}, 0 40px 90px rgba(0,0,0,0.6); '
            f'display: flex; align-items: center; justify-content: center">'
            f'<span data-o="tag" style="{MONO}; font-size: 76px; font-weight: 700; color: {ORANGE}">tag=awake.com-20</span></div>')
    return frame('navy',
                 label(f'{mono("awake.com")} lands on', 120, 170, size=44, color=LBLUE, w=1680, weight=700)
                 + place(120, 250, bar, extra=' data-o="bar"')
                 + f'<svg style="position: absolute; left: 1090px; top: 380px" width="200" height="150" aria-hidden="true" fill="none"><path d="M100 0 V150" stroke="{WHITE}" stroke-width="6"></path></svg>'
                 + place(710, 520, lens, extra=' data-o="lens"')
                 + trace_stamp(124, 860, TRACE))


@F('w50v2-Coin', '15 · A tag means a commission')
def _coin():
    site = site_card('a website', w=360, h=180, sub='with a tagged link', dark=False)
    return frame('navy',
                 eyebrow('HOW AN AFFILIATE TAG WORKS')
                 + place(120, 300, site, extra=' data-o="site"')
                 + thread([(500, 390), (820, 360), (1150, 390)], hook='t7', end='arrive')
                 + label('a click, a sale', 600, 290, size=34, color=LBLUE, w=360, weight=700, align='center')
                 + _amz(1160, 270, 420, 230)
                 + string([(1370, 520), (900, 650), (320, 500)], hook='back', width=5, color=LBLUE)
                 + place(790, 560, emoji('coin', 200), extra=' data-o="coin"')
                 + label('a cut goes back to the tag', 590, 790, size=40, color=WHITE, w=740, weight=800, align='center'))


@F('w50v2-WhoPaid', '16 · The setup: two tags, so who gets paid?')
def _whopaid():
    def tail(dom):
        return (f'<div style="width: 980px; height: 104px; box-sizing: border-box; padding: 0 38px; border-radius: 52px; background: rgba(255,255,255,0.05); '
                f'box-shadow: inset 0 0 0 2px rgba(255,255,255,0.18); display: flex; align-items: center; overflow: hidden">'
                f'<span style="{MONO}; font-size: 42px; color: {SOFT}; white-space: nowrap">…&amp;<span style="color: {WHITE}; font-weight: 600">tag={dom}-20</span>&amp;linkId=…</span></div>')
    payee = (f'<div style="width: 560px; box-sizing: border-box; padding: 34px 40px; border-radius: 16px; background: {WHITE}; box-shadow: 0 30px 70px rgba(0,0,0,0.55)">'
             f'<div style="font-size: 26px; font-weight: 700; letter-spacing: 0.16em; color: {GREY_INK}">THESE NAMES BELONG TO</div>'
             f'<div style="margin-top: 26px; height: 92px; border-radius: 12px; background: {NAVY}; display: flex; align-items: center; justify-content: center; '
             f'font-size: 72px; font-weight: 800; color: {LBLUE}">?</div></div>')
    return frame('navy',
                 label(f'{mono("awake.com")} lands on', 120, 200, size=38, color=LBLUE, w=900, weight=700)
                 + place(120, 254, tail('awake.com'), extra=' data-o="a1"')
                 + label(f'{mono("browse.com")} lands on', 120, 420, size=38, color=LBLUE, w=900, weight=700)
                 + place(120, 474, tail('browse.com'), extra=' data-o="a2"')
                 + thread([(1110, 306), (1180, 306), (1240, 420)], hook='w1', width=5)
                 + thread([(1110, 526), (1180, 526), (1240, 440)], hook='w2', width=5)
                 + place(1240, 300, payee, extra=' data-o="payee"')
                 + caption('So whose names are these now?', y=760, size=84))


@F('w50v2-Twist', '16b · The twist: the names never left')
def _twist():
    rec = record_card([('DOMAIN', 'awake.com'), ('REGISTERED', 'Sep 20, 1994'), ('HELD BY', 'Amazon Technologies, Inc.')], w=860)
    side = (f'<div style="width: 640px; box-sizing: border-box; padding: 26px 32px; border-radius: 14px; background: {SURF}; box-shadow: inset 0 0 0 2px rgba(255,255,255,0.10), 0 30px 70px rgba(0,0,0,0.5)">'
            f'<div style="{MONO}; font-size: 40px; font-weight: 600; color: {WHITE}">browse.com</div>'
            f'<div style="font-size: 30px; font-weight: 700; line-height: 1.35; color: {SOFT}; margin-top: 10px">Registered the same day, same registrar. Owner: hidden.</div></div>')
    return frame('navy',
                 eyebrow('WE LOOKED UP THE OWNER')
                 + place(120, 190, rec, extra=' data-o="rec"')
                 + thread([(990, 486), (1080, 470), (1150, 470)], hook='tw', end='arrive', width=5)
                 + _amz(1160, 360, 400, 220, hook='stamp')
                 + place(1160, 640, side, extra=' data-o="side"')
                 + caption('They never left.', y=740, size=100)
                 + label('Then why the tag? We don’t know.', 124, 870, size=40, color=LBLUE, w=1200, weight=700, extra=' data-o="why"'))


@F('w50v2-Bookmall', '17 · bookmall.com: nowhere')
def _bookmall():
    err = (f'<div style="width: 520px; height: 270px; box-sizing: border-box; border-radius: 22px; background: {WHITE}; box-shadow: 0 30px 70px rgba(0,0,0,0.5); '
           f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px">'
           f'<span style="width: 64px; height: 64px; border-radius: 50%; box-shadow: inset 0 0 0 6px {GREY_INK}; display: flex; align-items: center; justify-content: center; '
           f'font-size: 40px; font-weight: 800; color: {GREY_INK}">!</span>'
           f'<span style="font-size: 50px; font-weight: 800; color: {INK}">Error page</span></div>')
    return frame('board',
                 place(140, 420, card('bookmall.com', 'plain', w=500, h=190, note='an early name too · 1994', note_size=28), extra=' data-o="c"')
                 + thread([(640, 515), (900, 515), (1120, 515)], hook='t9', end='dead')
                 + place(1180, 380, err, extra=' data-o="err"')
                 + place(1560, 560, emoji('cactus', 220), extra=' data-o="cactus"')
                 + trace_stamp(124, 860, TRACE))


@F('w50v2-LetGo', '18 · A name let go keeps working')
def _letgo():
    other = (f'<div style="width: 400px; height: 200px; box-sizing: border-box; border-radius: 22px; background: {NAVY}; box-shadow: inset 0 0 0 2px rgba(124,183,232,0.3), 0 30px 70px rgba(0,0,0,0.45); '
             f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px"><span style="font-size: 90px; font-weight: 800; color: {LBLUE}; line-height: 1">?</span>'
             f'<span style="font-size: 26px; font-weight: 700; color: {LBLUE}">someone else</span></div>')
    return frame('board',
                 place(140, 200, card('a name you keep', 'kept', w=540, h=180), extra=' data-o="k"')
                 + thread([(680, 290), (1000, 290), (1340, 290)], hook='ta', end='home')
                 + place(1360, 190, site_card('your website', w=400, h=200))
                 + place(140, 500, card('a name let go', 'gone', w=540, h=180), extra=' data-o="g"')
                 + thread([(680, 590), (1000, 590), (1340, 600)], hook='tb', color=LBLUE, glow=False)
                 + place(1360, 500, other)
                 + caption('Let go. Now someone else’s.', y=800, size=80))


# ================================================================ chapter 3 · what Amazon holds on to (beats 17–22)
@F('w50v2-Ch3', '19 · Chapter 3 · What Amazon holds on to')
def _ch3():
    ghosts = ''.join(f'<div data-bg style="position: absolute; left: {x}px; top: {y}px; {MONO}; font-size: 120px; font-weight: 600; color: rgba(28,109,182,0.11); white-space: nowrap">{t}</div>'
                     for x, y, t in ((1040, 110, 'amzon'), (1240, 760, 'amazn'), (120, 790, 'amaozn')))
    return chapter_card(3, 'What Amazon holds on to', motif=ghosts)


@F('w50v2-Typos', '20 · Every typo lands home')
def _typos():
    rows = [('amzon.com', 'missing the a'), ('amazn.com', 'missing the o'), ('amaozn.com', 'two swapped')]
    out = ''
    for k, (d, note) in enumerate(rows):
        y = 140 + k * 205
        out += place(120, y, address_bar(d, w=600, size=48, cursor=False), extra=f' data-o="bar{k}"')
        out += label(note, 150, y + 104, size=32, color=LBLUE, w=500, weight=700)
        out += thread([(740, y + 48), (1000, y + 48), (1320, 470)], hook=f'ty{k}', width=5)
    return frame('navy', glow(1560, 470, 460) + out + _amz(1330, 340, 480, 260) + caption('Every one lands back home.', y=800, size=72))


@F('w50v2-MissingO', '21 · amazon.cm: the o of .com left out')
def _missingo():
    word = (f'<div style="position: absolute; left: 0; top: 380px; width: 1920px; text-align: center; {MONO}; font-size: 180px; font-weight: 600; letter-spacing: -0.02em; color: {WHITE}">'
            f'amazon.c<span style="display: inline-block; width: 0.62em; box-shadow: inset 0 -8px 0 rgba(124,183,232,0.6)"></span>m</div>'
            f'<div data-o="o" style="position: absolute; left: 1212px; top: 196px; {MONO}; font-size: 180px; font-weight: 600; color: {ORANGE}">o</div>')
    ghost = (f'<div data-bg style="position: absolute; left: 0; top: 780px; width: 1920px; text-align: center; {MONO}; font-size: 120px; font-weight: 600; '
             f'color: rgba(28,109,182,0.12)">amazon.com</div>')
    return frame('navy', ghost + word + label(f'not a typo of Amazon · a typo of {mono(".com")}', 120, 650, size=46, color=LBLUE, w=1680, weight=700, align='center'))


def _locator(w=340, h=360):
    """Africa (Natural Earth 1:110m), Cameroon in medium blue, the map's window as a white box."""
    data = json.load(open(os.path.join(HERE, 'africa-map.json')))
    win = json.load(open(os.path.join(HERE, 'cameroon-map.json')))['box']
    lon, lat = (-19, 53), (-36, 42)
    P = lambda x, y: ((x - lon[0]) / (lon[1] - lon[0]) * w, (lat[1] - y) / (lat[1] - lat[0]) * h)
    paths = ''
    for c in data:
        d = ''.join('M' + ' L'.join(f'{P(x, y)[0]:.1f} {P(x, y)[1]:.1f}' for x, y in r) + ' Z' for r in c['rings'])
        f = BLUE if c['name'] == 'Cameroon' else 'rgba(124,183,232,0.28)'
        paths += f'<path d="{d}" fill="{f}" stroke="{NAVY}" stroke-width="0.8"></path>'
    (bx0, by0), (bx1, by1) = P(win['lon'][0], win['lat'][1]), P(win['lon'][1], win['lat'][0])
    box = f'<rect x="{bx0:.1f}" y="{by0:.1f}" width="{bx1 - bx0:.1f}" height="{by1 - by0:.1f}" fill="none" stroke="{WHITE}" stroke-width="3" rx="3"></rect>'
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="display: block">{paths}{box}</svg>'


@F('w50v2-Cameroon', '22 · .cm is Cameroon')
def _cameroon():
    m = json.load(open(os.path.join(HERE, 'cameroon-map.json')))
    relief = f'<img data-bg src="{A}cameroon-relief.png" alt="" style="position: absolute; left: 0; top: 0; width: 1920px; height: 1080px">'
    borders = (f'<svg data-bg style="position: absolute; left: 0; top: 0" width="1920" height="1080" aria-hidden="true" fill="none">'
               f'<path d="{m["others"]}" stroke="rgba(255,255,255,0.16)" stroke-width="1.5"></path>'
               f'<path data-draw="cm" d="{m["border"]}" stroke="{WHITE}" stroke-width="3.5" stroke-linejoin="round"></path></svg>')
    cities = ''
    for c in m['cities']:
        x, y = c['x'], c['y']
        r = 13 if c['capital'] else 10
        dot = (f'<div style="position: absolute; left: {x - r}px; top: {y - r}px; width: {2 * r}px; height: {2 * r}px; border-radius: 50%; '
               f'background: {WHITE if c["capital"] else NAVY}; box-shadow: 0 0 0 4px {WHITE if not c["capital"] else NAVY}, 0 0 0 {"8px " + WHITE if c["capital"] else "4px " + WHITE}"></div>')
        if c['name'] == 'Douala':
            lab = label('Douala', x - 230, y - 24, size=36, color=WHITE, w=196, weight=800, align='right', extra=' data-shadow')
        else:
            lab = label('Yaoundé', x + 26, y - 24, size=36, color=WHITE, w=240, weight=800, extra=' data-shadow') + label('capital', x + 26, y + 18, size=26, color=WHITE, w=200, weight=700, extra=' data-shadow')
        cities += dot + lab
    nb = ''.join(label(n['name'], n['x'] - 160, n['y'] - 16, size=26, color='rgba(185,198,216,0.75)', w=320, weight=700, align='center')
                 for n in m['neighbours'] if n['name'] in ('Nigeria', 'Central African Rep.') and n['x'] < 1300)
    title = (f'<div style="position: absolute; left: 120px; top: 110px; padding: 20px 32px; border-radius: 16px; background: rgba(11,18,32,0.82); box-shadow: inset 0 0 0 2px rgba(255,255,255,0.12)">'
             f'<span style="{MONO}; font-size: 66px; font-weight: 700; color: {WHITE}">.cm</span><span style="font-size: 58px; font-weight: 800; color: {WHITE}"> = Cameroon</span></div>')
    loc = (f'<div data-o="loc" style="position: absolute; left: 1420px; top: 300px; width: 380px; box-sizing: border-box; padding: 22px 20px 16px; border-radius: 18px; '
           f'background: rgba(11,18,32,0.9); box-shadow: inset 0 0 0 2px rgba(255,255,255,0.14), 0 30px 60px rgba(0,0,0,0.5); display: flex; flex-direction: column; align-items: center; gap: 8px">'
           f'{_locator()}<span style="font-size: 30px; font-weight: 800; color: {WHITE}">Africa</span></div>')
    return frame('navy', title + nb + cities + loc, under=relief + borders, vig=0.35)


@F('w50v2-Trap2018', '23 · 2018: the clipping')
def _trap():
    clip = (f'<div style="position: relative; width: 1060px; box-sizing: border-box; padding: 46px 56px 40px; background: {WHITE}; border-radius: 6px; '
            f'box-shadow: 0 40px 90px rgba(0,0,0,0.6)">'
            f'<div style="display: flex; justify-content: space-between; align-items: center; padding-bottom: 18px; border-bottom: 3px solid {INK}">'
            f'<span style="font-size: 26px; font-weight: 800; letter-spacing: 0.18em; color: {INK}">SECURITY NEWS</span>'
            f'<span style="{MONO}; font-size: 26px; font-weight: 600; color: {INK}">MARCH 2018</span></div>'
            f'<div style="font-size: 74px; font-weight: 800; line-height: 1.02; letter-spacing: -0.035em; color: {INK}; margin-top: 30px">More than 1,000 lookalike <span style="{MONO}; letter-spacing: -0.02em">.cm</span> domains</div>'
            f'<div style="font-size: 36px; font-weight: 600; line-height: 1.35; color: {INK2}; margin-top: 22px">People heading for <b style="color: {INK}">Walmart · Chase · Costco</b> got malware alerts instead.</div>'
            f'<div style="font-size: 24px; font-weight: 600; color: {GREY_INK}; margin-top: 26px">Source: KrebsOnSecurity, Mar 29, 2018</div></div>')
    warn = (f'<div style="width: 470px; box-sizing: border-box; border-radius: 14px; background: {WHITE}; overflow: hidden; box-shadow: 0 30px 70px rgba(0,0,0,0.6)">'
            f'<div style="height: 56px; background: {RED}; display: flex; align-items: center; justify-content: space-between; padding: 0 22px">'
            f'<span style="font-size: 26px; font-weight: 800; color: {WHITE}; letter-spacing: 0.04em">WARNING</span>'
            f'<span style="padding: 4px 10px; border-radius: 6px; background: {INK}; color: {WHITE}; font-size: 22px; font-weight: 700; letter-spacing: 0.1em">ILLUSTRATION</span></div>'
            f'<div style="padding: 24px 26px; font-size: 34px; font-weight: 800; line-height: 1.12; color: {INK}">Your computer may be infected</div></div>')
    return frame('navy',
                 chip('2018', 120, 110, size=34)
                 + place(1290, 560, warn, extra=' data-o="warn"')
                 + place(120, 210, clip, extra=' data-o="clip"'))


@F('w50v2-Trap2018-Alt', '23 · Alt: one warning, three names')
def _trap_alt():
    warn = (f'<div style="width: 900px; box-sizing: border-box; border-radius: 18px; background: {WHITE}; overflow: hidden; box-shadow: 0 40px 90px rgba(0,0,0,0.6)">'
            f'<div style="height: 76px; background: {RED}; display: flex; align-items: center; justify-content: space-between; padding: 0 30px">'
            f'<span style="font-size: 34px; font-weight: 800; color: {WHITE}; letter-spacing: 0.04em">WARNING</span>'
            f'<span style="padding: 6px 12px; border-radius: 6px; background: {INK}; color: {WHITE}; font-size: 24px; font-weight: 700; letter-spacing: 0.1em">ILLUSTRATION</span></div>'
            f'<div style="padding: 34px 40px; font-size: 60px; font-weight: 800; line-height: 1.08; color: {INK}">Your computer may be infected</div></div>')
    return frame('navy',
                 chip('2018', 120, 110, size=34)
                 + place(120, 220, warn)
                 + label('Meant for:', 1110, 240, size=34, color=LBLUE, w=600, weight=700)
                 + ''.join(label(n, 1110, 300 + k * 90, size=64, color=WHITE, w=600, weight=800) for k, n in enumerate(('Walmart', 'Chase', 'Costco')))
                 + label(f'More than 1,000 lookalike {mono(".cm")} domains', 120, 690, size=52, color=WHITE, w=1600, weight=800)
                 + label('Source: KrebsOnSecurity, Mar 29, 2018', 124, 770, size=28, color=LBLUE, w=900, weight=600)
                 + chip('ALT · the warning itself, larger', 120, 860, color=BLUE, size=26))


@F('w50v2-Targeted', '24 · 2024: Amazon in the top three targeted')
def _targeted():
    rows = [('Google', 28.8, None), ('Microsoft', 23.6, None), ('Amazon', 22.3, 'amz')]
    out = ''
    for k, (n, v, a) in enumerate(rows):
        y = 300 + k * 150
        bw = v / 28.8 * 900
        out += (label(n, 120, y + 18, size=48, color=WHITE, w=330, weight=800) if not a else
                place(120, y - 8, amazon_card(300, 110)))
        out += f'<div data-o="b{k}" style="position: absolute; left: 470px; top: {y + 22}px; width: {bw:.0f}px; height: 56px; border-radius: 10px; background: {ORANGE if a else BLUE}"></div>'
        out += label(f'{v}%', 470 + bw + 26, y + 24, size=44, color=WHITE, w=200, weight=800)
    return frame('navy',
                 chip('2024', 120, 110, size=34)
                 + label('The three most targeted brands in lookalike domains', 120, 200, size=44, color=WHITE, w=1680, weight=800)
                 + out
                 + label('Share of typosquatting and impersonation cases · Source: Zscaler ThreatLabz, Sept 2024', 124, 790, size=28, color=LBLUE, w=1600, weight=600))


@F('w50v2-Locks', '25 · Amazon locks those doors')
def _locks():
    names = ['amzon.com', 'amazn.com', 'amaozn.com', 'amazon.cm']
    out = ''
    for k, n in enumerate(names):
        x, y = 140, 150 + k * 165
        out += place(x, y, card(n, 'kept', w=540, h=130, note='lands home', note_size=28), extra=f' data-o="k{k}"')
        out += string([(x + 540, y + 65), (1000, 420)], hook=f'ls{k}')
    return frame('board',
                 out
                 + place(900, 300, emoji('locked', 220), extra=' data-o="lock"')
                 + thread([(1140, 420), (1260, 420), (1340, 420)], hook='tl', end='arrive')
                 + _amz(1350, 300, 440, 240)
                 + caption('Locked before anyone else.', y=830, size=76))


# ================================================================ your names (beats 23–27)
@F('w50v2-YourNames', '26 · Your names')
def _yournames():
    out = eyebrow('YOUR NAMES', y=110)
    for k, (d, note) in enumerate(DEMO):
        x, y = 140 + (k % 2) * 840, 220 + (k // 2) * 290
        out += place(x, y, card(d, 'plain', w=780, h=210, note=note, note_size=32), extra=f' data-o="y{k}"')
    return frame('board', out + caption('You’re not Amazon. But you have these.', y=820, size=64))


@F('w50v2-WhereTo', '27 · Where does it take them?')
def _whereto():
    err = (f'<div style="width: 360px; height: 150px; box-sizing: border-box; border-radius: 18px; background: {WHITE}; box-shadow: 0 24px 50px rgba(0,0,0,0.45); '
           f'display: flex; align-items: center; justify-content: center; font-size: 40px; font-weight: 800; color: {INK}">Error page</div>')
    other = (f'<div style="width: 360px; height: 150px; box-sizing: border-box; border-radius: 18px; background: {NAVY}; box-shadow: inset 0 0 0 2px rgba(124,183,232,0.35), 0 24px 50px rgba(0,0,0,0.45); '
             f'display: flex; align-items: center; justify-content: center; font-size: 40px; font-weight: 800; color: {LBLUE}">someone else’s</div>')
    return frame('navy',
                 place(120, 400, address_bar('mybarnd.com', w=640, size=56), extra=' data-o="bar"')
                 + thread([(780, 456), (1000, 456), (1380, 205)], hook='q1', end='home')
                 + thread([(780, 456), (1000, 456), (1380, 456)], hook='q2', end='dead')
                 + thread([(780, 456), (1000, 456), (1380, 707)], hook='q3', color=LBLUE, glow=False)
                 + place(1400, 130, site_card('your website', w=360, h=150))
                 + place(1400, 381, err)
                 + place(1400, 632, other)
                 + caption('Where does it take them?', y=840, size=64))


@F('w50v2-Home301', '28 · Every name pointing home: 301, padlock')
def _home():
    out = ''
    for k, (d, _) in enumerate(DEMO):
        y = 150 + k * 165
        out += place(120, y, card(d, 'kept', w=600, h=120), extra=f' data-o="h{k}"')
        out += thread([(720, y + 60), (1000, y + 60), (1290, 470)], hook=f'th{k}', width=5)
    return frame('navy',
                 glow(1520, 470, 420)
                 + out + place(1300, 370, site_card('your website', w=480, h=200, sub='https'))
                 + place(1620, 250, emoji('locked', 150), extra=' data-o="lock"')
                 + chip('301 · PERMANENT', 1330, 620, size=32, hook=' data-o="chip"')
                 + caption('Each one pointing home.', y=840, size=64))


@F('w50v2-Checker', '29 · The free Redirect Checker, tracing relentless.com')
def _checker():
    hops = [('http://relentless.com', '301'), ('https://relentless.com', '302'), ('https://www.amazon.com', '200')]
    rows = ''.join(f'<div style="display: flex; align-items: center; gap: 18px; padding: 18px 26px; border-top: 1px solid #EAECF0">'
                   f'<span style="width: 36px; height: 36px; border-radius: 50%; background: #F2F4F7; color: #344054; font-size: 18px; font-weight: 700; display: flex; align-items: center; justify-content: center">{k + 1}</span>'
                   f'<span style="{MONO}; font-size: 26px; color: #181D27; flex: 1">{u}</span>'
                   f'<span style="font-size: 20px; font-weight: 700; padding: 6px 12px; border-radius: 8px; background: {"#ECFDF3" if c == "200" else "#E8F0F8"}; color: {"#067647" if c == "200" else "#1962A4"}">{c}</span></div>'
                   for k, (u, c) in enumerate(hops))
    ui = (f'<div data-ui="checker" style="width: 1240px; border-radius: 22px; background: #FFFFFF; overflow: hidden; box-shadow: 0 40px 100px rgba(0,0,0,0.55); {UI}">'
          f'<div style="padding: 28px 30px 22px; display: flex; flex-direction: column; gap: 18px">'
          f'<span style="font-size: 28px; font-weight: 600; color: #181D27">Redirect Checker</span>'
          f'<div style="display: flex; gap: 14px"><div style="flex: 1; height: 64px; border-radius: 12px; box-shadow: inset 0 0 0 1px #D0D5DD; display: flex; align-items: center; padding: 0 20px; {MONO}; font-size: 26px; color: #181D27">relentless.com</div>'
          f'<span style="display: inline-flex; align-items: center; padding: 0 28px; border-radius: 12px; background: {BLUE}; color: #FFFFFF; font-size: 24px; font-weight: 600">Check</span></div></div>{rows}</div>')
    return frame('navy', glow(960, 420, 700, 0.08) + eyebrow('OUR FREE REDIRECT CHECKER', y=110) + place(340, 200, ui, extra=' data-o="card"')
                 + place(1500, 560, emoji('magnifying_glass_tilted_left', 180), extra=' data-o="lens"') + trace_stamp(340, 720, TRACE))


@F('w50v2-Dashboard', '30 · Which names people actually type')
def _dash():
    rows = [('myoldbrand.com', 41), ('mybarnd.com', 17), ('mybrandv1.com', 6), ('myretiredproduct.com', 0)]
    mx = max(r[1] for r in rows)
    body = ''.join(f'<div style="display: flex; align-items: center; gap: 22px; height: 76px; padding: 0 30px; border-top: 1px solid #EAECF0">'
                   f'<span style="{MONO}; font-size: 26px; color: #181D27; width: 400px">{d}</span>'
                   f'<span style="flex: 1; height: 12px; border-radius: 6px; background: #F2F4F7; position: relative"><span style="position: absolute; left: 0; top: 0; bottom: 0; width: {c / mx * 100:.0f}%; border-radius: 6px; background: {BLUE}"></span></span>'
                   f'<span style="width: 70px; text-align: right; font-size: 26px; font-weight: 600; color: #181D27">{c}</span></div>' for d, c in rows)
    ui = (f'<div data-ui="analytics" style="width: 1240px; border-radius: 22px; background: #FFFFFF; overflow: hidden; box-shadow: 0 30px 80px rgba(16,24,40,0.18), inset 0 0 0 1px #EAECF0; {UI}">'
          f'<div style="display: flex; align-items: center; gap: 26px; padding: 26px 30px 18px"><span style="font-size: 28px; font-weight: 600; color: #181D27">Analytics</span>'
          f'<span style="margin-left: auto; font-size: 22px; font-weight: 600; color: #181D27; padding-bottom: 6px; border-bottom: 3px solid {BLUE}">Domains</span>'
          f'<span style="font-size: 22px; font-weight: 600; color: #717680; padding-bottom: 6px">Tags</span></div>'
          f'<div style="display: flex; padding: 10px 30px; font-size: 18px; font-weight: 600; color: #717680; background: #F9FAFB"><span style="width: 422px">Domain</span><span style="margin-left: auto">Clicks</span></div>'
          f'{body}</div>')
    ex = f'<span style="padding: 6px 12px; border-radius: 6px; background: #F2F4F7; font-size: 20px; font-weight: 700; letter-spacing: 0.1em; color: {GREY_INK}">EXAMPLE</span>'
    return frame('white', eyebrow('REDIRHUB', y=110, color=BLUE) + place(340, 200, ui, extra=' data-o="card"') + place(340, 700, ex)
                 + label('The names people actually type.', 340, 790, size=52, color=INK, w=1300, weight=800, extra=' data-o="cap"'))


# ================================================================ epilogue · one extra letter (beats 28–30)
@F('w50v2-Epilogue', '31 · Epilogue · One extra letter')
def _ep():
    e = (f'<div data-bg style="position: absolute; left: 1320px; top: 40px; {MONO}; font-size: 900px; font-weight: 700; line-height: 1; color: rgba(28,109,182,0.10)">e</div>')
    return chapter_card(0, 'One extra letter', motif=e, kicker='EPILOGUE')


@F('w50v2-ExtraE', '32 · relenteless.com: nothing (crickets)')
def _extrae():
    word = f'relent<span data-o="e" style="color: {ORANGE}">e</span>less.com'
    return frame('navy',
                 place(120, 330, address_bar(word, w=920, size=62), extra=' data-o="bar"')
                 + thread([(1060, 392), (1260, 392), (1420, 400)], hook='tz', fade=True, glow=False)
                 + place(1440, 470, emoji('cricket', 210), extra=' data-o="cricket"')
                 + caption('This domain doesn’t exist.', y=700, size=80)
                 + trace_stamp(124, 860, TRACE))


@F('w50v2-Guards', '33 · Guarded. Not guarded.')
def _guards():
    empty = (f'<div style="width: 640px; height: 220px; box-sizing: border-box; border-radius: 10px; box-shadow: inset 0 0 0 3px rgba(124,183,232,0.45); '
             f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px">'
             f'<span style="{MONO}; font-size: 40px; font-weight: 600; color: {WHITE}">relenteless.com</span>'
             f'<span style="font-size: 30px; font-weight: 700; color: {LBLUE}">nobody holds it</span></div>')
    return frame('board',
                 label('typos of the name it chose', 140, 160, size=44, color=WHITE, w=800, weight=800)
                 + ''.join(place(140, 250 + k * 135, card(d, 'kept', w=600, h=110), extra=f' data-o="g{k}"') for k, d in enumerate(['amzon.com', 'amazn.com', 'amaozn.com']))
                 + label('typos of the name it almost had', 1080, 160, size=44, color=WHITE, w=720, weight=800, extra=' data-o="cap2"')
                 + place(1080, 330, empty, extra=' data-o="empty"')
                 + caption('Guarded. Not guarded.', y=800, size=84))


@F('w50v2-StillAddress', '34 · Still the address (the whole board)')
def _still():
    small = [('awake.com', 'plain', 150, 140), ('browse.com', 'plain', 150, 300), ('bookmall.com', 'dead', 150, 640),
             ('amzon.com', 'kept', 1500, 130), ('amazon.cm', 'kept', 1500, 290)]
    dim = ''.join(f'<div data-bg style="position: absolute; left: {x}px; top: {y}px; opacity: 0.4">{card(n, s, w=300, h=100, size=26)}</div>' for n, s, x, y in small)
    return frame('board',
                 place(480, 430, card('relentless.com', 'kept', w=520, h=190, note='since 1994', note_size=30), extra=' data-o="c"')
                 + thread([(1000, 520), (1100, 510), (1170, 520)], hook='tf', end='arrive')
                 + _amz(1180, 400, 520, 270)
                 + caption('Still the address.', y=800, size=96),
                 under=dim)


@F('w50v2-SignOff', '35 · Sign-off and end-screen hold')
def _signoff(end=True):
    return frame('navy',
                 f'<div style="position: absolute; left: 120px; top: 120px; font-size: 30px; font-weight: 700; letter-spacing: 0.2em; color: {LBLUE}">EPISODE #1 · <span style="{MONO}; letter-spacing: 0.04em">relentless.com</span></div>'
                 + thread([(-40, 660), (700, 640)], hook='st', width=5, end='arrive')
                 + f'<div data-o="sotitle" style="position: absolute; left: 120px; top: 230px; width: 800px; font-size: 124px; font-weight: 800; line-height: 0.98; letter-spacing: -0.04em">Where Does<br />It Go?</div>'
                 + f'<div data-o="soask" style="position: absolute; left: 120px; top: 520px; font-size: 46px; font-weight: 800; color: {WHITE}">Which domain next? <span style="color: {LBLUE}">↓</span> Comments</div>'
                 + f'<div style="position: absolute; left: 120px; top: 740px; width: 220px">{rh_logo(220)}</div>'
                 + f'<div style="position: absolute; left: 120px; top: 830px; font-size: 30px; font-weight: 600; color: {SOFT}">RedirHub isn’t affiliated with Amazon.</div>',
                 extra=' data-endcard' if end else '')


# ================================================================ boards (not film frames)
BW, BH = 2400, 1400


def board(inner, w=BW, h=BH):
    return (f'<div data-solid-bg style="width: {w}px; height: {h}px; box-sizing: border-box; position: relative; overflow: hidden; background: {NAVY}; {JAK}; color: {WHITE}">\n{inner}\n</div>', w, h)


def _head(x, y, t):
    return f'<div style="position: absolute; left: {x}px; top: {y}px; {MONO}; font-size: 26px; font-weight: 600; letter-spacing: 0.18em; color: {LBLUE}">{t}</div>'


def _rows(items, a_w=320, pad=12):
    return ''.join(f'<div style="display: grid; grid-template-columns: {a_w}px minmax(0, 1fr); gap: 22px; padding: {pad}px 0; border-bottom: 1px solid rgba(255,255,255,0.12)">'
                   f'<span style="font-size: 28px; font-weight: 800">{a}</span><span style="font-size: 25px; line-height: 1.4; color: {SOFT}">{b}</span></div>' for a, b in items)


def _thumb(html, x, y, s=0.42):
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: 1920px; height: 1080px; transform: scale({s}); transform-origin: 0 0; '
            f'border-radius: 24px; overflow: hidden; box-shadow: 0 0 0 4px rgba(255,255,255,0.14)">{html}</div>')


@F('w50v2-World', '01 · The series kit, v2')
def _world():
    sw = [(NAVY, 'Navy', '#0B1220', 'background, almost flat'), (SURF, 'Amazon dark', '#151C25', 'Amazon’s card, the case board'),
          (BLUE, 'Medium blue', '#1C6DB6', 'the thread, key labels'), (LBLUE, 'Light blue', '#7CB7E8', 'small labels, the trace stamp'),
          (WHITE, 'White', '#FFFFFF', 'cards, big words, rests'), (PAPER, 'Paper', '#F4EFE6', '1994 only'),
          (TEAL, 'Teal', '#20A795', 'kept · lands home, only'), (ORANGE, 'Amazon orange', '#EB6C20', 'the clue, once a frame'), (RED, 'Signal red', '#E5484D', 'dead ends only')]
    swatches = ''.join(f'<div style="display: flex; flex-direction: column; gap: 8px"><div style="height: 120px; border-radius: 14px; background: {c}; box-shadow: inset 0 0 0 2px rgba(255,255,255,0.18)"></div>'
                       f'<span style="font-size: 26px; font-weight: 800">{n}</span><span style="{MONO}; font-size: 20px; color: {LBLUE}">{h}</span>'
                       f'<span style="font-size: 21px; line-height: 1.35; color: {SOFT}">{u}</span></div>' for c, n, h, u in sw)
    p = [f'<div style="position: absolute; left: 120px; top: 100px; font-size: 26px; font-weight: 700; letter-spacing: 0.22em; color: {LBLUE}">WHERE DOES IT GO? · THE SERIES KIT · V2</div>',
         f'<div style="position: absolute; left: 120px; top: 150px; font-size: 120px; font-weight: 800; letter-spacing: -0.04em; line-height: 1">Navy, white, one blue thread.</div>',
         f'<div style="position: absolute; left: 124px; top: 300px; width: 2600px; font-size: 34px; line-height: 1.45; color: {SOFT}">The website’s navy for the present, paper for 1994, a dark case board for the evidence. Amazon’s colours only on Amazon’s own moments: its card and the clue.</div>',
         _head(120, 420, '1 · COLOUR · LOCKED'),
         f'<div style="position: absolute; left: 120px; top: 470px; width: 3360px; display: grid; grid-template-columns: repeat(9, minmax(0, 1fr)); gap: 26px">{swatches}</div>',
         _head(120, 820, '2 · THE ADDRESS BAR + THE THREAD'),
         place(120, 880, address_bar('relentless.com', w=700, size=50)),
         thread([(840, 930), (1100, 910), (1360, 930)], hook='w1', end='arrive'), hop(1100, 910, '302'),
         place(1370, 810, amazon_card(420, 230)),
         trace_stamp(124, 1050, TRACE),
         label('arrives · lands home · dead end · runs out', 1900, 830, size=28, color=SOFT, w=1200, weight=700),
         thread([(1900, 930), (2200, 930)], hook='w2', end='arrive'), thread([(2280, 930), (2580, 930)], hook='w3', end='home'),
         thread([(2660, 930), (2960, 930)], hook='w4', end='dead'), thread([(3040, 930), (3400, 930)], hook='w5', fade=True, glow=False),
         _head(120, 1180, '3 · THE CASE BOARD (REPLACES THE CORK)'),
         f'<div style="position: absolute; left: 120px; top: 1230px; width: 2100px; height: 470px; border-radius: 22px; background: {ROOMS["board"][0]}; box-shadow: 0 30px 70px rgba(0,0,0,0.5)"></div>',
         place(200, 1330, card('relentless.com', 'kept', w=420, h=150, note='kept')), place(690, 1330, card('mybrandv1.com', 'gone', w=420, h=150, note='let go')),
         place(1180, 1330, card('bookmall.com', 'dead', w=420, h=150, note='dead end')), place(1670, 1330, card('', 'face_down', w=420, h=150)),
         string([(410, 1332), (900, 1332)], hook='ws1'), string([(900, 1332), (1390, 1332)], hook='ws2'),
         label('kept · let go · dead end · face down', 200, 1560, size=30, color=WHITE, w=1800),
         _head(2320, 1180, '4 · AMAZON’S CARD · THE RECORD'),
         place(2320, 1240, amazon_card(520, 280)),
         label('Amazon’s own reversed logo file, whole, on Amazon’s dark card. No caption.', 2320, 1550, size=26, color=SOFT, w=1100, weight=700),
         place(2900, 1240, record_card([('DOMAIN', 'awake.com'), ('HELD BY', 'Amazon Tech…')], w=560, title='THE RECORD', source='registry lookup')),
         _head(120, 1800, '5 · OBJECTS · FLUENT 3D (MIT) + ONE STORYSET ILLUSTRATION'),
         ''.join(place(120 + k * 270, 1860, emoji(n, 220)) for k, n in enumerate(['telephone', 'coffin', 'coin', 'magnifying_glass_tilted_left', 'cactus', 'locked', 'cricket'])),
         f'<div style="position: absolute; left: 2100px; top: 1820px; width: 520px; height: 520px; border-radius: 22px; background: {PAPER}; overflow: hidden">'
         f'<div style="position: absolute; left: 10px; top: 0">{computer(500)}</div></div>',
         label('Only where they earn the moment. ≤ 320 px tall. No people.', 124, 2120, size=28, color=SOFT, w=1900, weight=700),
         _head(120, 2400, '6 · CHAPTER CARD + SIGN-OFF'),
         _thumb(chapter_card(1, 'The name that almost was', motif=_ghost_year('1994', 1000, 560, 460)), 120, 2460),
         _thumb(_signoff(False), 1000, 2460),
         _head(1880, 2400, '7 · THE MAP'),
         _thumb(_cameroon(), 1880, 2460)]
    W, H = 3600, 3050
    return (f'<div data-solid-bg style="width: {W}px; height: {H}px; position: relative; overflow: hidden; background: {NAVY}; {JAK}; color: {WHITE}">{"".join(p)}{grain()}</div>', W, H)


@F('w50v2-System', 'System v2: rooms, colour, type, motion')
def _system():
    rooms = ''.join(f'<div style="display: flex; flex-direction: column; gap: 12px"><div style="height: 150px; border-radius: 16px; background: {ROOMS[k][0]}; box-shadow: inset 0 0 0 2px rgba(255,255,255,0.16)"></div>'
                    f'<span style="font-size: 30px; font-weight: 800">{n}</span><span style="font-size: 23px; line-height: 1.4; color: {SOFT}">{u}</span></div>'
                    for k, n, u in (('navy', 'Navy', 'the present: traces, chapter cards, the clue'),
                                    ('board', 'Case board', 'the evidence: kept, let go, dead end, face down'),
                                    ('paper', 'Paper', '1994 only: Cadabra, the call, the list'),
                                    ('white', 'White', 'a rest: your names, the dashboard')))
    grammar = _rows((('Push-in', 'slow, on the address bar and the evidence (Hook, TagReveal, MissingO)'),
                     ('Thread draw', 'hop by hop on Enter; arrives (white node), lands home (teal), dead end (red), runs out (fades)'),
                     ('String draw', 'on the case board, pin to pin'),
                     ('Card flip', 'face down → face up (FaceDown → Flip); the payee card → the record (WhoPaid → Twist)'),
                     ('Match cut', 'Hook → Glitch → OnPurpose; ExtraE → Guards'),
                     ('Map zoom', 'MissingO → Cameroon; the locator box lands last'),
                     ('One-frame tear', 'the Glitch fake-out only: 3 frames, then the stamp; never a transition'),
                     ('Silence', 'after “Nothing.” (ExtraE); the cricket is the only sound')), a_w=260, pad=8)
    inner = (f'<div style="position: absolute; left: 120px; top: 90px; font-size: 26px; font-weight: 700; letter-spacing: 0.22em; color: {LBLUE}">SYSTEM · WHERE DOES IT GO? · W50 V2</div>'
             f'<div style="position: absolute; left: 120px; top: 140px; font-size: 72px; font-weight: 800; letter-spacing: -0.03em">A documentary in the website’s navy.</div>'
             + _head(120, 280, 'ROOMS') +
             f'<div style="position: absolute; left: 120px; top: 330px; width: 2160px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 28px">{rooms}</div>'
             + _head(120, 650, 'TYPE') +
             f'<div style="position: absolute; left: 120px; top: 700px; width: 900px; display: flex; flex-direction: column; gap: 14px">'
             f'<span style="font-size: 34px; font-weight: 800; letter-spacing: -0.02em">Plus Jakarta Sans: the film’s words</span>'
             f'<span style="{MONO}; font-size: 28px">JetBrains Mono: every domain and address</span>'
             f'<span data-ui="sample" style="{UI}; font-size: 28px; color: {SOFT}">Inter: RedirHub UI only (beats 26–27)</span>'
             f'<span data-hand style="{HAND}; font-size: 40px; color: {SOFT}">Caveat: the 1994 list only</span>'
             f'<span style="font-size: 23px; line-height: 1.45; color: {SOFT}; margin-top: 8px">“amazon” is never typeset as a stand-in for the logo.</span></div>'
             + _head(1120, 650, 'MOTION GRAMMAR · NO WHOOSHES') +
             f'<div style="position: absolute; left: 1120px; top: 690px; width: 1160px">{grammar}</div>')
    return board(inner)


@F('w50v2-Sound', 'Sound v2: cues, voice, timing')
def _sound():
    cues = _rows((('Documentary bed', 'low and slow, ≥ 11 LU under the voice; not in the library yet (open-questions.md M-1)'),
                  ('Keyboard taps', 'the address typed: Hook, WhereTo, ExtraE'),
                  ('Thread ping', 'one soft ping when a thread arrives'),
                  ('Static tick', 'the Glitch fake-out: 3 frames of static, then dead air for the stamp'),
                  ('Phone line', 'a 1990s line hiss under “cadaver” (Phone); the joke lands on the pause'),
                  ('Paper · pin', '1994 pages; a pin into the case board'),
                  ('Card flip', 'WhoPaid → Twist: the one flip sound in the film'),
                  ('Crickets', 'ExtraE: the bed drops out; crickets for ~1 s'),
                  ('Never', 'whooshes, a “fixed” chime, clicks or hover sounds')), a_w=300, pad=10)
    voice = _rows((('Cold open', 'intrigued, softly · quietly amused · matter-of-fact · warm, curious'),
                   ('1 · The name', 'storytelling, slow · lightly amused · thoughtful · warm'),
                   ('2 · The names', 'curious · slow, suspicious · dry · then flat, surprised for the twist'),
                   ('3 · What Amazon holds', 'curious · playful · serious, low · thoughtful'),
                   ('Your names', 'warm · friendly · reassuring · confident'),
                   ('Epilogue', 'lightly · deadpan · warm, slow')), a_w=330, pad=10)
    nums = ''.join(f'<div style="display: flex; flex-direction: column; gap: 6px"><span style="{MONO}; font-size: 40px; color: {LBLUE}">{a}</span><span style="font-size: 24px; color: {SOFT}">{b}</span></div>'
                   for a, b in (('~5:00', 'story + 4 chapter breaths + the 20 s hold'), ('140 wpm', 'narration pace, [pause] ≈ 0.8 s'), ('≤ 6 / 30 s', 'cues, only on story beats'), ('−14 LUFS', 'master, voice on top')))
    inner = (f'<div style="position: absolute; left: 120px; top: 90px; font-size: 26px; font-weight: 700; letter-spacing: 0.22em; color: {LBLUE}">SOUND · VOICE · TIMING · W50 V2</div>'
             f'<div style="position: absolute; left: 120px; top: 140px; font-size: 72px; font-weight: 800; letter-spacing: -0.03em">Quiet enough to hear a cricket.</div>'
             + _head(120, 290, 'SOUND · ONLY ON STORY BEATS') +
             f'<div style="position: absolute; left: 120px; top: 330px; width: 1100px">{cues}</div>'
             + _head(1300, 290, 'VOICE · ELEVENLABS V3 TAGS, BY CHAPTER') +
             f'<div style="position: absolute; left: 1300px; top: 330px; width: 980px">{voice}</div>'
             f'<div style="position: absolute; left: 120px; top: 1190px; width: 2160px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 28px; padding-top: 26px; border-top: 1px solid rgba(255,255,255,0.12)">{nums}</div>')
    return board(inner)


def main():
    only = sys.argv[1:]
    os.makedirs(OUT, exist_ok=True)
    for name, (title, fn) in FRAMES.items():
        if only and not any(o in name for o in only):
            continue
        res = fn()
        body, w, h = (res if isinstance(res, tuple) else (res, 1920, 1080))
        open(os.path.join(OUT, name + '.dc.html'), 'w').write(page(f'W50 v2 · {title}', body, w, h))
        print('wrote', name)


if __name__ == '__main__':
    main()
