# Audio library (channel)

Log every sound here: file, source, license (with the certificate file), where it's used.

**Leo's RedirHub sounds:** Leo sent four Pixabay effects on 2026-10-08 (originals in `sfx/`, licences in
`docs/audio-licenses.md`); W41 uses them for the click, pop, transition and rewind. His music
backgrounds are still on his machine (see `music/README.md`); until they land, the bed is the generated pad.
The "typing on a laptop" file that came with them is the ElevenLabs free-plan generation (not cleared
for commercial use), so typing stays generated.

Status 2026-10-08 (revision 3): four Pixabay one-shots (Pixabay Content License; the page URL is the
record, licence certificates not on file: Leo can download them from each page while signed in), everything else generated in-repo
(`scripts/audio/generate.py`: numpy/scipy, deterministic, original, royalty-free).

| Role | File | Source | License / certificate | Content ID | Used in (W41) |
|---|---|---|---|---|---|
| **click** | `public/audio/redirect-domain/click.wav` (0.18 s) | Pixabay: Universfield, "Computer Mouse Click" | Pixabay Content License | none known | every button press on screen: Buy, forwarding, Create, Domain Redirect, 301, keep path, Save, Hostnames, Connect DNS |
| **typing** | `public/audio/sfx/typing.wav` (1.65 s) | generated (`sfx.py: typing`) | original | n/a | each field that fills: the search, the old address, redirect from/to, the test, the private window |
| **pop** | `public/audio/redirect-domain/pop.wav` (0.25 s) | Pixabay: joe_bou_khalil, "Micro Transient Balloon Burst" | Pixabay Content License | none known | cards and chips arriving, tips, the three checks |
| **transition** | `public/audio/redirect-domain/transition.wav` (1.0 s) | Pixabay: trading_nation, "Transition Coat" | Pixabay Content License | none known | twice only: the title card (10) and into the dashboard (25). Leo: "the whoosh sound is everywhere" |
| **rewind** | `public/audio/redirect-domain/rewind.wav` (1.0 s) | Pixabay: Universfield, "Swoosh Back Motion" | Pixabay Content License | none known | the time-reverse (39), once |
| **denied** (problem) | `public/audio/sfx/denied.wav` (0.75 s) | generated (`sfx.py: denied`) | original | n/a | "Dead." (9), no certificate (20) |
| **fixed chime** (signature) | `public/audio/sfx/fixed.wav` (1.1 s) | generated (`sfx.py: fixed`) | original | n/a | only when something broken is now right: HTTPS issued (35), padlock in the private window (41), all three green (47), "Now it is." (52) |
| snap | `public/audio/sfx/snap.wav` | generated | original | n/a | the records change (17), DNS check green (35) |
| alert | `public/audio/sfx/alert.wav` | generated | original | n/a | "Not secure" (5), Chrome's warning (22) |
| success | `public/audio/sfx/success.wav` | generated | original | n/a | lands on the new site (2), three concepts ticked (24), redirect saved (30) |
| stinger | `public/audio/sfx/stinger.wav` | generated | original | n/a | end card (53), low |
| **bed** | `public/audio/redirect-domain-bed.mp3`, built from `redirect-domain-beat.mp3` | generated pad (`scripts/audio/pad.py`) fitted and ducked by `scripts/yt/bed-build.py` | original | n/a | whole film at a steady ≈ −31 LUFS (16 LU under the voice), dipping under quiet words; never within 11 LU of her while she speaks, 8 LU of her level anywhere (checked on every build) |
| voiceover | `public/audio/redirect-domain-vo.mp3` | ElevenLabs, Emily `zHGX9VSXpW8cGSDRCqy0`, `eleven_multilingual_v2` | **open**: regenerate on a paid plan before publishing (production-notes §3) | n/a | whole film |

47 cues in 5:09: one per story beat plus a click or typing sound per on-screen UI action, which Leo asked for
(`<Sfx budget>` with that reason). Two transitions in the whole film; no hover sounds.

Mix target: -14 LUFS integrated, -1 dBTP, voiceover on top. Measured on each render in
`02_videos/<video>/renders/render-log.md`.

Before a Pixabay sound goes into a cue: keep the original in `sfx/` or `music/` under its Pixabay file
name, add its page URL to `docs/audio-licenses.md`, note any Content ID claim, and list it here.

## Music beds

| File | Source | License | Used in |
|---|---|---|---|
| `music/mixkit-1167-close-up.mp3` | Mixkit #1167 "Close Up" | Mixkit Stock Music Free License | `ezmarketing-story` |
| `music/mixkit-744-house-02.mp3` | Mixkit #744 "House 02" (123 BPM tech-house, instrumental) | Mixkit Stock Music Free License (YouTube and social allowed; not CDs/DVDs/games/broadcast) | W44 `change-domain` bed (loops 46.86-93.69 s on its downbeat) |

## W50 · Where Does It Go? #1 · music (v3, 2026-12-10)

| File | Source | License / certificate | Content ID | Used in |
|---|---|---|---|---|
| `music/pixabay-250411_uniquecreativeaudio_mysterious-electronic-pulse-beat.mp3` (4:07, 103 BPM, 256 kbps, −13.6 LUFS) | Pixabay: UniqueCreativeAudio, ["Mysterious Electronic Pulse Beat Instrumental"](https://pixabay.com/music/upbeat-mysterious-electronic-pulse-beat-instrumental-250411/), downloaded by Leo 2026-12-10 | Pixabay Content License; **certificate not yet on file** (Leo to download it from the page while signed in) | none shown on the page (checked 2026-12-09); confirm with an unlisted test upload before publishing | W50 v3, whole film (Leo's pick): fitted and ducked by `scripts/yt/bed-build.py` → `public/audio/where-does-it-go-1-bed.mp3` |

## W50 · Where Does It Go? #1 (rough cut, 2026-12-09)

Six effects on story beats (`src/remotion/reels/where-does-it-go-1/WhereDoesItGo1.tsx`, `CUES`), copied into the reel's
own folder `public/audio/where-does-it-go-1/`. No whooshes, clicks or typing.

| Role | File | Source | License | Content ID | Used at |
|---|---|---|---|---|---|
| arrive | `pop.wav` (0.25 s) | Pixabay: joe_bou_khalil, "Micro Transient Balloon Burst" (`sfx/joe_bou_khalil-micro-transient-balloon-burst-562337.mp3`) | Pixabay Content License | none known | relentless.com lands on Amazon (beat 2) |
| stamp | `stamp.wav` (0.5 s) | generated (`sfx.py: snap`) | original | n/a | the holder's stamp on "Amazon" (14); the .cm postmark on "Cameroon" (19) |
| dead | `denied.wav` (0.48 s) | Pixabay: vadim_makes_sound, "UI Error Denied 4" (`sfx/vadim_makes_sound-ui-error-denied-sound-4-547863.mp3`) | Pixabay Content License | none known | bookmall.com's error page (15); the red X presses itself (29) |
| home | `fixed.wav` (0.98 s) | Mixkit #766 "Alert Quick Chime" (`sfx/mixkit-766-alert-quick-chime.wav`) | Mixkit Free License | none known | "a three-oh-one": every name points home (25), once |
| bed (placeholder, rough cut only) | — | generated pad | original | n/a | the Dec 9 rough cut; replaced |
