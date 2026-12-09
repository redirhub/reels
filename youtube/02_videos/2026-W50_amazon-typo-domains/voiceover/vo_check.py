#!/usr/bin/env python3
"""Whisper the assembled voiceover (public/audio/where-does-it-go-1-vo.mp3) against script v2.2, beat by beat:
match ratio, the words heard, and how "RedirHub" was heard. Writes voiceover/whisper-report.md.

    python3 youtube/02_videos/2026-W50_amazon-typo-domains/voiceover/vo_check.py
"""
import difflib, json, os, re, sys
import librosa
from faster_whisper import WhisperModel
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
sys.path.insert(0, HERE)
from analyze_takes import norm  # noqa: E402
from make_passages import beats as SCRIPT, plain  # noqa: E402

T = json.load(open(os.path.join(HERE, 'timings.json')))
y, sr = librosa.load(os.path.join(ROOT, 'public', 'audio', 'where-does-it-go-1-vo.mp3'), sr=16000)
m = WhisperModel('medium.en', device='cpu', compute_type='int8')
rows, refs, hyps = [], [], []
for b in T['beats']:
    a, e = max(0, b['voStart'] - 0.25), b['voEnd'] + 0.25
    seg = y[int(a * sr):int(e * sr)]
    segs, _ = m.transcribe(seg, language='en', beam_size=5, initial_prompt='relentless.com, Cadabra, awake.com, RedirHub, amazon.cm, Cameroon, bookmall.com')
    heard = ' '.join(s.text.strip() for s in segs)
    ref, hyp = norm(plain(SCRIPT[b['n']])), norm(heard)
    r = difflib.SequenceMatcher(a=ref, b=hyp, autojunk=False).ratio()
    refs += ref; hyps += hyp
    rows.append((b['n'], round(r, 3), heard))
total = difflib.SequenceMatcher(a=refs, b=hyps, autojunk=False).ratio()
out = ['# Whisper report, assembled voiceover (rough cut)', '',
       f'faster-whisper medium.en on `public/audio/where-does-it-go-1-vo.mp3`, each beat cut at its word times ± 0.25 s, '
       f'compared with script v2.2 (normalised: numbers, "dot com", RedirHub = "Redir Hub").', '',
       f'**Overall match: {total:.3f}** (target ≥ 0.95)', '', '| Beat | Match | Heard |', '|---|---|---|']
out += [f'| {n} | {r:.3f}{" ⚠️" if r < 0.95 else ""} | {h} |' for n, r, h in rows]
open(os.path.join(HERE, 'whisper-report.md'), 'w').write('\n'.join(out) + '\n')
print(f'overall {total:.3f}'); [print(n, r, h[:100]) for n, r, h in rows if r < 0.97]
print('27:', [h for n, r, h in rows if n in (27, 31)])
