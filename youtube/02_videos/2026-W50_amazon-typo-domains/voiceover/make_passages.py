#!/usr/bin/env python3
"""Write voiceover/passages.json from script.md (v3; v2.2's files are in voiceover/v2.2/): one ElevenLabs generation per passage of 2-4 beats, so the
intonation carries across sentences (Leo, pass 3: per-line takes sounded reset and robotic).

    python3 youtube/02_videos/2026-W50_amazon-typo-domains/voiceover/make_passages.py

Sent text = the script's words with its delivery tags, three changes only, all from earlier videos' lessons:
- "softly", "quiet" and "quietly" become "gently", "calm" or nothing: on W46 "[softly]", and on W50 (Dec 11)
  "[quietly curious]", were performed as a whisper.
- "[beat]" becomes "[short pause]" (v4's own tag).
- Said the way a person says them: "301" -> "three-oh-one", "RedirHub" -> "Redir Hub" (W46's alias, P-1).
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(HERE, '..', 'script.md'), encoding='utf8').read()
beats = {int(m.group(1)): m.group(2).strip() for m in re.finditer(r'^\*\*(\d+)\.\*\*\s+(.*)$', md, re.M)}
assert sorted(beats) == list(range(1, 24)), sorted(beats)
PASSAGES = [(1, 4), (5, 9), (10, 11), (12, 14), (15, 18), (19, 20), (21, 23)]  # script v3: parts A-F, C in two (2-5 beats each)
SAY = [('a 301.', 'a three-oh-one.'), ('RedirHub', 'Redir Hub')]
TAG = [('quietly curious', 'curious'), ('softly', 'gently'), ('quiet,', 'calm,'), ('quietly amused', 'gently amused'), ('[beat]', '[short pause]')]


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
        for x, y in SAY:
            s = s.replace(x, y)
        sent.append(s)
        words.append({'beat': n, 'text': plain(beats[n])})
    text = ' '.join(sent)
    out.append({'id': f'p{k:02d}', 'beats': list(range(a, b + 1)), 'text': text, 'script': words,
                'words': sum(len(w['text'].split()) for w in words)})
json.dump(out, open(os.path.join(HERE, 'passages.json'), 'w'), indent=1, ensure_ascii=False)
for p in out:
    print(p['id'], p['beats'], p['words'], '|', p['text'][:160])
