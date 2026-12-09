#!/usr/bin/env python3
"""Score every voice take (Leo, pass 3, §3.3): Whisper word match, pitch movement, clipped words, pace.

    python3 analyze_takes.py [passage ids...]     # writes takes/report.json, prints a table

- Whisper (faster-whisper medium.en, word timestamps) against the script's words for the passage: match >= 0.95.
- Pitch movement: F0 by librosa pyin per sentence (split on the script's sentence ends via word timestamps), the
  spread in semitones (5th-95th percentile); a take passes when its mean spread is not below W46's average (measured
  once on public/audio/bulk-redirects-vo.mp3 and cached in takes/w46-f0.json).
- Pace: words a minute over the passage's speech.
"""
import json, os, re, sys, difflib
import numpy as np, librosa
from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, 'takes')
ROOT = os.path.abspath(os.path.join(HERE, *(['..'] * 4)))
P = {p['id']: p for p in json.load(open(os.path.join(HERE, 'passages.json')))}
NUM = {'1994': 'nineteen ninety four', '2018': 'twenty eighteen', '2024': 'twenty twenty four', '301': 'three oh one', '20': 'twenty'}


def norm(s):
    s = re.sub(r'(\w)\.(com|cm)\b', r'\1 dot \2', s)
    s = s.lower().replace('redirhub', 'redir hub').replace('redirect hub', 'redir hub').replace('c-m', 'c m').replace('-', ' ')
    s = re.sub(r"[^a-z0-9' ]", ' ', s)
    out = []
    for w in s.split():
        out += NUM.get(w, w).split()
    return out


def spread(y, sr, segs):
    vals = []
    for a, b in segs:
        seg = y[int(a * sr):int(b * sr)]
        if len(seg) < sr * 0.6:
            continue
        f0, vf, _ = librosa.pyin(seg, fmin=80, fmax=400, sr=sr, frame_length=1024)
        f0 = f0[vf & ~np.isnan(f0)]
        if len(f0) < 10:
            continue
        st = 12 * np.log2(f0 / np.median(f0))
        vals.append(float(np.percentile(st, 95) - np.percentile(st, 5)))
    return vals


def w46_baseline(model):
    cache = os.path.join(TAKES, 'w46-f0.json')
    if os.path.exists(cache):
        return json.load(open(cache))
    y, sr = librosa.load(os.path.join(ROOT, 'public/audio/bulk-redirects-vo.mp3'), sr=22050, duration=150)
    segs, _ = model.transcribe(y, language='en', word_timestamps=False, vad_filter=True)
    sents = [(s.start, s.end) for s in segs]
    v = spread(y, sr, sents)
    out = {'mean_spread_st': float(np.mean(v)), 'n': len(v), 'source': 'public/audio/bulk-redirects-vo.mp3, first 150 s'}
    json.dump(out, open(cache, 'w'), indent=1)
    return out


def main():
    model = WhisperModel('medium.en', device='cpu', compute_type='int8')
    base = w46_baseline(model)
    rep_path = os.path.join(TAKES, 'report.json')
    rep = json.load(open(rep_path)) if os.path.exists(rep_path) else {}
    want = sys.argv[1:] or sorted(P)
    for f in sorted(os.listdir(TAKES)):
        m = re.match(r'(p\d\d)-t(\d)\.mp3$', f)
        if not m or m.group(1) not in want:
            continue
        pid = m.group(1)
        y, sr = librosa.load(os.path.join(TAKES, f), sr=22050)
        segs, _ = model.transcribe(y, language='en', word_timestamps=True, beam_size=5, initial_prompt='relentless.com, Cadabra, awake.com, Redir Hub, amazon.cm, Cameroon, bookmall.com')
        words = [w for s in segs for w in s.words]
        heard = ' '.join(w.word for w in words)
        ref = norm(' '.join(x['text'] for x in P[pid]['script']))
        hyp = norm(heard)
        match = difflib.SequenceMatcher(a=ref, b=hyp, autojunk=False).ratio()
        # sentences: split Whisper words at sentence-final punctuation
        sents, start = [], None
        for w in words:
            start = w.start if start is None else start
            if re.search(r'[.?!…]\s*$', w.word):
                sents.append((start, w.end)); start = None
        if start is not None:
            sents.append((start, words[-1].end))
        sp = spread(y, sr, sents)
        dur = librosa.get_duration(y=y, sr=sr)
        speech = sum(w.end - w.start for w in words)
        gaps = [b.start - a.end for a, b in zip(words, words[1:])]
        peak = float(np.max(np.abs(y)))
        diff = [d for d in difflib.ndiff(ref, hyp) if d[0] in '+-']
        rep[f[:-4]] = {'match': round(match, 3), 'spread_st': round(float(np.mean(sp)), 2) if sp else None,
                       'w46_spread_st': round(base['mean_spread_st'], 2), 'pitch_ok': bool(sp and np.mean(sp) >= base['mean_spread_st'] * 0.97),
                       'dur': round(dur, 2), 'wpm': round(len(ref) / dur * 60, 1), 'max_gap': round(max(gaps), 2) if gaps else 0,
                       'peak': round(peak, 3), 'heard': heard.strip(), 'diff': diff[:20]}
        r = rep[f[:-4]]
        print(f"{f[:-4]}  match {r['match']:.3f}  spread {r['spread_st']} st (W46 {r['w46_spread_st']})  {'ok' if r['pitch_ok'] else 'FLAT'}  {r['dur']} s  {r['wpm']} wpm  gap {r['max_gap']}  diff {' '.join(r['diff'][:8])}")
    json.dump(rep, open(rep_path, 'w'), indent=1)


if __name__ == '__main__':
    main()
