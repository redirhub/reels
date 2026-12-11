# W50 production notes (voice, pronunciation, build)

## Voice (pass 3)

- **Narrator:** W46's voice, ElevenLabs `GkP5h0UAcZQ2i4aDPipF` (on the paid account she is listed as "Sarah", as in
  W46's notes; the disabled free workspace called the same ID "Karen"), model `eleven_v4`, stability 0.5, similarity 0.75, seed 42, mp3 44.1 kHz. W46 has no
  production-notes.md; these come from W46's `voiceover/assembly.json` `_notes`.
- **Account (Dec 9):** RedirHub's paid account only, through the key Kris put in the environment (`$ELEVENLABS_KEY`,
  never printed, logged or committed; `voiceover/generate.py`). Starter plan. The voice ID was checked on this account
  before anything was generated. The Dec 8 free-workspace takes are not in the repo and not used.
- **By passage:** 11 passages of 2-4 beats (`voiceover/passages.json`, from `make_passages.py`), 3 takes each,
  previous/next text passed where the API allows. Split into beats from word timestamps.
- **Takes picked by** `voiceover/analyze_takes.py`: Whisper word match ≥ 0.95; no clipped or doubled words; F0
  spread (librosa pyin, 5th-95th percentile, semitones) not below W46's (13.6 st on its first 150 s). Hero lines
  (1-2, 6, 14, 29, 30): all three takes kept in `voiceover/takes/`.
- **Joins:** room tone, 30-60 ms crossfades, breaths kept −6 dB; no time-stretch or pitch-shift; high-pass ~70 Hz,
  gentle de-ess, ≤ 3 dB gain reduction, no gate.

## Pronunciation

| Word | Said | How |
|---|---|---|
| relentless | re-LENT-less | as written |
| Cadabra | ka-DAB-ra | as written (check each take by ear; IPA /kəˈdæbɹə/ if a take says "ka-DAH-bra") |
| cadaver | ka-DAV-er | as written |
| Cameroon | kam-uh-ROON | as written |
| .cm | "dot C-M", the letters | "dot C-M" |
| awake.com-20 | "awake dot com, dash twenty" | as written |
| RedirHub | re-DIR-hub | sent as "Redir Hub" (W46 alias); Whisper must hear "RedirHub" or "redirect hub" |
| 301 | three-oh-one | sent as "three-oh-one" |

## Voice (Dec 9, rough cut)

- **Generated:** 11 passages × 3 takes (seeds 42, 1042, 2042), all stitched with the previous/next passage's text.
  Sign-off (p11) taken 3 more times (seeds 3042-5042) with two pause tags added (`make_passages.py` PACE), because
  takes 1-3 ran at ~195 wpm and were flat. Every take is committed in `voiceover/takes/` (mp3 + alignment JSON);
  scores in `takes/report.json`.
- **Picks** (`voiceover/picks.json`): p01 t2 · p02 t3 · p03 t3 · p04 t1 · p05 t3 · p06 t1 · p07 t3 · p08 t2 · p09 t4 ·
  p10 t3 · p11 t4. Rule: pitch spread not flatter than W46 (13.6 st), then the slower and livelier take.
  Exceptions: **p09** (beats 26-27, the CTA): Whisper heard t2's "dozens of names" as "dozens of memes" and t1/t3's
  "Redir Hub" as "reader"; re-taken (seeds 3042-5042), t4 is word-perfect and only slightly flatter (12.4 st).
  **p06** (beats 17-19): all three takes measure flatter (8.8-9.8 st); t1 is the liveliest, to re-take if
  Leo hears it flat. Its first Whisper pass skipped a sentence (match 0.76); a second pass on the tail heard every
  word, so the takes are complete.
- **Pace:** she reads at ~150-170 wpm whatever the tags (adding "[unhurried]" changed nothing: 19.33 s vs 19.12 s);
  W46 ran at her natural pace too. No stretching, so the film is 4:06, not the 4:35-4:45 the brief expected.
- **Assembly** (`voiceover/build_vo.py`, `layout.json`): lead-in 0.6 s, chapter breath 3.0 s (so chapter cards hold
  their titles, mistake #9), 0.6 s between passages, extra air after beats 2, 6, 14, 16, 22, 29, 31; silences over
  1.1 s inside a passage shortened in their middle; 20 s end hold. Longest gap inside a section: 0.9 s.
  Chain: HPF 70 Hz, de-esser, 2:1 compression, −15 LUFS.
- **Whisper on the assembled voice:** `voiceover/vo_check.py` → `voiceover/whisper-report.md`.

## Voice (v3, Dec 10)

- Script v3.1, 7 passages (A, B, C in two, D, E, F), 3 takes each on the paid account, same voice and settings as W46.
  Takes for A (6 in all: the first 3 were flat, re-taken with livelier tags) and for beats 10-11 (re-taken). v2.2's
  files are kept in `voiceover/v2.2/`.
- Picks (`voiceover/picks.json`): p01 t5 · p02 t1 · p03 t4 · p04 t1 · p05 t3 · p06 t1 · p07 t1, all at or near W46's
  pitch spread (13.6 st), Whisper word-complete (differences are spellings: ".cm", "relentless" for "relentles").
- Assembly (`layout.json`): 0.35 s between passages; 2.4 s before part B (the series title holds), 0.7-0.8 s before
  the twist and your names; 1.1 s after "one S short" (the typing and the page load); 12 s end screen. 2:45 in all.
- "relentles" and "relentless" sound the same; the picture spells the difference (the missing s drops away in orange).

## Voice (v3.2, Dec 11): the tone

- Leo: the delivery was too optimistic; the film is about curiosity and mystery. Mysterious, not dramatic. Same
  narrator (Sarah), same model and settings, same words: only the v4 delivery tags changed (script.md v3.2; the
  playful, amused, warm and confident tags became low, curious, measured, dry, intrigued, calm).
- All 7 passages re-taken (3 takes each; 6 for the opening and the .cm section). The bright v3.1 takes are kept in
  `voiceover/v3.1-bright/`.
- Picking rule for this tone: a lower, quieter read measures flatter than W46's brighter one by design, so takes
  were picked word-complete and not monotone (pitch spread about 11 st or more; the 8-9 st takes sound robotic):
  p01 t2 · p02 t2 · p03 t1 · p04 t3 · p05 t3 · p06 t1 · p07 t1.
- 2:49.5 with the same pauses (the slower delivery adds 4.8 s). Whisper on the assembled voice: 0.968
  (`voiceover/whisper-report.md`); beat 22's "points it home" was heard as "points at home".
- Dec 11 (Leo): the opening was performed as a whisper ("[quietly curious]": voiced in 25 % of its first 5.5 s at
  −32 dB, against 41 % at −22 dB for a normal read of the same words). Beat 1 is now "[curious, measured]";
  make_passages.py maps "quietly curious" to "curious" so it can't come back. Opening re-taken: p01 t7 (voiced
  44 %, −24.5 dB, pitch spread 11.1 st). Whisper on the assembled voice: 0.968.
