#!/usr/bin/env python3
"""Write voiceover/passages.json from script.md (v2.2): one ElevenLabs generation per passage of 2-4 beats, so the
intonation carries across sentences (Leo, pass 3: per-line takes sounded reset and robotic).

    python3 youtube/02_videos/2026-W50_amazon-typo-domains/voiceover/make_passages.py

Sent text = the script's words with its delivery tags, three changes only, all from earlier videos' lessons:
- "softly" and "quiet" become "gently" and "calm": on W46 "[softly]" was performed as a whisper.
- "[beat]" becomes "[short pause]" (v4's own tag).
- Sign-off pace: two pause tags in beats 31-32 (PACE), words unchanged.
- Said the way a person says them: "301" -> "three-oh-one", "RedirHub" -> "Redir Hub" (W46's alias, P-1).
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(HERE, '..', 'script.md'), encoding='utf8').read()
beats = {int(m.group(1)): m.group(2).strip() for m in re.finditer(r'^\*\*(\d+)\.\*\*\s+(.*)$', md, re.M)}
assert sorted(beats) == list(range(1, 33)), sorted(beats)
PASSAGES = [(1, 4), (5, 7), (8, 10), (11, 13), (14, 16), (17, 19), (20, 22), (23, 25), (26, 27), (28, 30), (31, 32)]
SAY = [('a 301.', 'a three-oh-one.'), ('RedirHub', 'Redir Hub')]
# Sign-off (p11, Dec 9): takes 1-3 ran at ~195 wpm with no room around the show name; two v4 pause tags, words unchanged.
PACE = [('This was Where Does It Go.', 'This was… Where Does It Go. [short pause]'), ('for a living.', 'for a living. [pause]')]
TAG = [('softly', 'gently'), ('quiet,', 'calm,'), ('quietly amused', 'gently amused'), ('[beat]', '[short pause]')]


def tagfix(s):
    def one(m):
        t = m.group(0)
        for a, b in TAG:
            t = t.replace(a, b)
        return t
    return re.sub(r'\[[^\]]*\]', one, s)


def plain(s):
    return re.sub(r'\s+', ' ', re.sub(r'\[[^\]]*\]\s*', '', s)).strip()


out = []
for k, (a, b) in enumerate(PASSAGES, 1):
    sent, words = [], []
    for n in range(a, b + 1):
        s = tagfix(beats[n])
        for x, y in SAY + (PACE if n in (31, 32) else []):
            s = s.replace(x, y)
        sent.append(s)
        words.append({'beat': n, 'text': plain(beats[n])})
    text = ' '.join(sent)
    out.append({'id': f'p{k:02d}', 'beats': list(range(a, b + 1)), 'text': text, 'script': words,
                'words': sum(len(w['text'].split()) for w in words)})
json.dump(out, open(os.path.join(HERE, 'passages.json'), 'w'), indent=1, ensure_ascii=False)
for p in out:
    print(p['id'], p['beats'], p['words'], '|', p['text'][:160])
