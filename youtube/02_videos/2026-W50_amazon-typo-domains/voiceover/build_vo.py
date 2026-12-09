#!/usr/bin/env python3
"""Assemble the W50 voiceover from the picked passage takes: public/audio/where-does-it-go-1-vo.mp3 and
voiceover/timings.json (beat and word times on the film's clock).

    python3 youtube/02_videos/2026-W50_amazon-typo-domains/voiceover/build_vo.py

- Picks: voiceover/picks.json (passage -> take). Takes are never time-stretched or pitch-shifted.
- Whole passages are laid on the timeline, so her phrasing across sentences stays as recorded. Extra air after a
  beat (layout.json "extraAfter") is cut only inside a silence between two words and filled with room tone; every
  join has a 40 ms crossfade. Chapter cards get their breath before beats 5, 11, 17 and 28; the sign-off holds 20 s.
- Room tone: the takes' own noise floor, sampled from their quietest stretch and looped (never digital silence).
- Gaps: a silence between words longer than layout.json "maxGap" (1.1 s) is shortened in its middle.
- Breaths: any non-speech stretch longer than 0.25 s between words is lowered 6 dB (40 ms ramps), never cut.
- Processing: high-pass 70 Hz, a gentle de-esser, 2:1 compression (gain reduction measured, <= 3 dB), loudness to
  the mix target. No gate.
Word times come from ElevenLabs' character alignment of each take (exact for the text sent).
"""
import json, os, re, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
SR = 44100
sys.path.insert(0, HERE)
from make_passages import beats as SCRIPT, tagfix, SAY, plain  # noqa: E402

PICKS = json.load(open(os.path.join(HERE, 'picks.json')))
# passages with a pick, in order (a partial build, e.g. the opening alone, covers the passages picked so far)
P = [p for p in json.load(open(os.path.join(HERE, 'passages.json'))) if p['id'] in PICKS]
LAYOUT = json.load(open(os.path.join(HERE, 'layout.json')))


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def words_of(al):
    """Spoken words with times from the character alignment; bracketed delivery tags dropped."""
    ch, s, e = al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']
    out, cur, depth = [], None, 0
    for c, a, b in zip(ch, s, e):
        if c == '[':
            depth += 1; continue
        if c == ']':
            depth -= 1; continue
        if depth:
            continue
        if c.isspace():
            if cur: out.append(cur); cur = None
            continue
        if cur is None:
            cur = {'w': c, 's': a, 'e': b}
        else:
            cur['w'] += c; cur['e'] = b
    if cur: out.append(cur)
    return [w for w in out if re.search(r'[A-Za-z0-9]', w['w'])]


def sent_beat(n):
    s = tagfix(SCRIPT[n])
    for x, y in SAY:
        s = s.replace(x, y)
    return [w for w in re.sub(r'\[[^\]]*\]', ' ', s).split() if re.search(r'[A-Za-z0-9]', w)]


def room_tone(clips):
    """The quietest 0.4 s of the takes (their real floor), looped with crossfades."""
    best, seg = 1e9, None
    for y in clips:
        hop = int(0.05 * SR); n = int(0.4 * SR)
        for i in range(0, len(y) - n, hop):
            r = float(np.sqrt(np.mean(y[i:i + n] ** 2)))
            if 0 < r < best:
                best, seg = r, y[i:i + n].copy()
    # digital silence in every take, or no silent stretch at all (the quietest 0.4 s is still speech): a floor at -78 dBFS
    if seg is None or best < 1e-6 or 20 * np.log10(best) > -65:
        rng = np.random.default_rng(50)
        seg = (rng.standard_normal(int(0.4 * SR)) * 10 ** (-78 / 20)).astype(np.float32)
        return seg, -78.0
    return seg, 20 * np.log10(max(best, 1e-9))


def tone(seg, dur):
    n = int(dur * SR); out = np.zeros(n, np.float32); f = int(0.04 * SR); i = 0
    while i < n:
        k = min(len(seg), n - i)
        piece = seg[:k].copy()
        if i > 0 and k > f:
            piece[:f] *= np.linspace(0, 1, f); out[i:i + f] *= np.linspace(1, 0, f)
        out[i:i + k] += piece
        i += k - f if k > f else k
    return out


def xjoin(a, b, f=int(0.04 * SR)):
    if len(a) < f or len(b) < f:
        return np.concatenate([a, b])
    a = a.copy(); b = b.copy()
    a[-f:] *= np.linspace(1, 0, f); b[:f] *= np.linspace(0, 1, f)
    return np.concatenate([a[:-f], a[-f:] + b[:f], b[f:]])


def cap_gaps(y, W, cap):
    """Shorten any silence between two words longer than cap (rule: no gap over 1.2 s inside a section): the middle of
    the silence is cut with a 40 ms crossfade, both edges (her breath in and out) kept. Speech is never touched."""
    f = int(0.04 * SR); W = [dict(w) for w in W]; parts = []; last = 0
    for i in range(len(W) - 1):
        a, b = W[i]['e'], W[i + 1]['s']
        if b - a > cap:
            cut = (b - a) - cap; mid = (a + b) / 2
            c0, c1 = int((mid - cut / 2) * SR), int((mid + cut / 2) * SR)
            parts.append(y[last:c0 + f]); last = c1
            for w in W[i + 1:]:
                w['s'] -= cut; w['e'] -= cut
    parts.append(y[last:])
    out = parts[0]
    for p in parts[1:]:
        out = xjoin(out, p)
    return out, W


def main():
    extra = {int(k): v for k, v in LAYOUT['extraAfter'].items()}
    breath = {int(k): v for k, v in LAYOUT.get('breathBefore', {}).items()}
    lead = LAYOUT['leadIn']
    hold = LAYOUT['endHold']
    clips, aligned = {}, {}
    for p in P:
        t = PICKS[p['id']]
        f = os.path.join(HERE, 'takes', f"{p['id']}-t{t}")
        clips[p['id']] = load(f + '.mp3')
        aligned[p['id']] = words_of(json.load(open(f + '.json'))['alignment'])
        clips[p['id']], aligned[p['id']] = cap_gaps(clips[p['id']], aligned[p['id']], LAYOUT.get('maxGap', 1.1))
    seg, floor = room_tone(list(clips.values()))
    out = tone(seg, lead)
    beats = []
    for i, p in enumerate(P):
        y, W = clips[p['id']], aligned[p['id']]
        # split the passage's words into its beats by the sent word counts
        k = 0; per = []
        for n in p['beats']:
            c = len(sent_beat(n)); per.append((n, W[k:k + c])); k += c
        if k != len(W):
            sys.exit(f"{p['id']}: alignment has {len(W)} words, script {k}")
        # lower breaths (non-speech gaps > 0.25 s) by 6 dB
        g = np.ones(len(y), np.float32); r = int(0.04 * SR)
        for a, b in zip(W, W[1:]):
            if b['s'] - a['e'] > 0.25:
                i0, i1 = int((a['e'] + 0.03) * SR), int((b['s'] - 0.03) * SR)
                if i1 - i0 > 2 * r:
                    g[i0:i1] = 0.5; g[i0:i0 + r] = np.linspace(1, 0.5, r); g[i1 - r:i1] = np.linspace(0.5, 1, r)
        y = y * g
        # chapter-card breath before this passage
        if p['beats'][0] in breath:
            out = xjoin(out, tone(seg, breath[p['beats'][0]]))
        # cut the passage at the beats that get extra air, inside the silence between their words
        cuts = [0.0]
        for (n, ws), (_, nxt) in zip(per, per[1:]):
            if n in extra:
                cuts.append((ws[-1]['e'] + nxt[0]['s']) / 2)
        cuts.append(len(y) / SR)
        pieces_start = []
        for j, (a, b) in enumerate(zip(cuts, cuts[1:])):
            piece = y[int(a * SR):int(b * SR)]
            at0 = (len(out) - (int(0.04 * SR) if len(out) >= int(0.04 * SR) and len(piece) >= int(0.04 * SR) else 0)) / SR
            pieces_start.append((a, at0))   # where this piece of the take lands on the film clock
            out = xjoin(out, piece) if len(out) else piece
            if j < len(cuts) - 2:
                n_after = [n for (n, ws), (_, nxt) in zip(per, per[1:]) if n in extra and abs((ws[-1]['e'] + nxt[0]['s']) / 2 - b) < 1e-6][0]
                out = xjoin(out, tone(seg, extra[n_after]))
        def clock(tt):
            st = [s for s in pieces_start if s[0] <= tt + 1e-9][-1]
            return st[1] + (tt - st[0])
        for n, ws in per:
            beats.append({'n': n, 'words': [{'w': w['w'], 's': round(clock(w['s']), 3), 'e': round(clock(w['e']), 3)} for w in ws]})
        # air between passages (room tone): a sentence's breath
        if i + 1 < len(P):
            out = xjoin(out, tone(seg, extra.get(p['beats'][-1], LAYOUT['betweenPassages'])))
    out = xjoin(out, tone(seg, hold))
    total = len(out) / SR
    # beat windows: a beat starts 0.15 s before its first word (or at the end of the previous beat) and runs to the next
    for k, b in enumerate(beats):
        b['voStart'] = b['words'][0]['s']; b['voEnd'] = b['words'][-1]['e']
    for k, b in enumerate(beats):
        b['at'] = 0.0 if k == 0 else round(max(beats[k - 1]['voEnd'], b['voStart'] - 0.15), 3)
    for k, b in enumerate(beats):
        b['end'] = round(beats[k + 1]['at'], 3) if k + 1 < len(beats) else round(total, 3)
    # gaps inside a section (no chapter card between): the longest silence between words
    gaps = []
    allw = [(b['n'], w) for b in beats for w in b['words']]
    for (n1, a), (n2, b2) in zip(allw, allw[1:]):
        if n2 not in breath or n1 == n2:
            gaps.append((round(b2['s'] - a['e'], 3), n1, n2))
    gaps.sort(reverse=True)
    wav = os.path.join('/tmp', 'w50-vo-raw.wav')
    import soundfile as sf
    sf.write(wav, out, SR, subtype='FLOAT')
    target = LAYOUT['voLufs']
    chain = (f"highpass=f=70,deesser=i=0.35:m=0.5:f=0.5:s=o,acompressor=threshold=-21dB:ratio=2:attack=25:release=250:knee=6:makeup=1,"
             f"loudnorm=I={target}:TP=-2.0:LRA=11:linear=true")
    dst = os.path.join(ROOT, 'public', 'audio', 'where-does-it-go-1-vo.mp3')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-af', chain, '-ar', '48000', '-c:a', 'libmp3lame', '-b:a', '256k', dst], check=True)
    json.dump({'_doc': 'Generated by voiceover/build_vo.py: beats on the film clock (seconds). Scenes read words, never seconds.',
               'total': round(total, 3), 'roomToneDb': round(floor, 1), 'picks': PICKS, 'layout': LAYOUT,
               'longestGaps': gaps[:5], 'beats': beats}, open(os.path.join(HERE, 'timings.json'), 'w'), indent=1)
    print(f'total {total:.2f} s · room tone {floor:.1f} dBFS · longest gaps inside a section: {gaps[:3]}')
    print('wrote', dst)


if __name__ == '__main__':
    main()
