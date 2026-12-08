# W50 production notes (voice, pronunciation, build)

## Voice (pass 3)

- **Narrator:** W46's voice, ElevenLabs `GkP5h0UAcZQ2i4aDPipF` (listed as "Karen – Dynamic, Smooth and Clear"; W46's
  notes call her Sarah), model `eleven_v4`, stability 0.5, similarity 0.75, seed 42, mp3 44.1 kHz. W46 has no
  production-notes.md; these come from W46's `voiceover/assembly.json` `_notes`.
- **Account:** the paid account only. The connector in the Dec 8 session was a free workspace (disabled by
  ElevenLabs): nothing it made is used (open-questions.md V-1).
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
