# W50 key frames · Where Does It Go? #1 · "Type relentless.com and You Land on Amazon. Why?"

**Key-frame pass for review (2026-12-04)**, script v2.1 (Leo, 2026-12-03). Frames only: no Remotion build, voice or
audio. 34 film frames plus three boards (World, System, Sound) on the `w50` page of the style canvas.

- Canvas: https://claude.ai/artifact/VtcXcWtwwRQWjWYbN2TcCx, page **W50 · Where Does It Go? #1 · relentless.com**.
- Sources: `style-canvas/build_frames.py` writes every `project/w50-*.dc.html` from the series system (`w50_base.py`)
  and the drawn props (`w50_props.py`). `frame_notes.py` writes the canvas stickies and the frame section below, so both
  say the same; `python3 style-canvas/frame_notes.py --times` prints each frame's time. Stills and the contact sheet:
  `style-canvas/stills/` (`w50-contact-sheet.png`). Film order: `style-canvas/order.txt`.
- Re-check (from the repo root): `PREFIX=w50- HAND_FONT=Caveat HAND_FONT_FILE=<video>/style-canvas/caveat.woff2
  EXTRA_HEX="18304B C9B79A 9C7651 7A5A3C D9D3C7" NO_TILT=1 python3 scripts/yt/keyframes-check.py
  <video>/style-canvas/project <video>/style-canvas/stills`: 37 boards, all OK.
- Facts: `fact-check-claude.md` (live traces, RDAP) and `open-questions.md` (where they differ from the fact sheet).

## The film in one paragraph

Type relentless.com, press Enter, and you land on Amazon, on purpose, since a name registered in 1994. We follow the
thread back: Amazon was Cadabra until a lawyer heard "cadaver"; Bezos registered relentless.com, chose Amazon, and
never let the other name go. A redirect is a note on the door. Two more early names, awake.com and browse.com, land on
Amazon too, with an affiliate tag in the address; whose tags they are isn't public. A third, bookmall.com, ends on an
error. What Amazon holds on to is its own typos, and one that isn't a typo of Amazon at all: amazon.cm, the o of .com
left out, Cameroon's ending, where in 2018 a thousand lookalikes waited for that slip. Then your own names: where do
they take people? Keep each one pointing home. One last trace: relentless with an extra E doesn't exist. Amazon guards
the typos of the name it chose, not the name it almost had; relentless never became the name, but it's still the
address.

## Series devices (designed once; episode 2 reuses them, only the words change)

| Device | What it is | Where |
|---|---|---|
| Address bar | Unbranded, JetBrains Mono, a blinking cursor; typed, then Enter | Hook, OnPurpose, WhereTo, ExtraE |
| The thread | Blue → teal, 8 px with a glow, drawn hop by hop; arrives (teal), dead end (red dot), fizzle (dots) | every trace |
| Trace stamp | "Traced Dec 3, 2026 · Washington, D.C.", mono 32 px, a teal dot | under every trace |
| Corkboard | Domains as pinned cards: kept (teal glow), let go (grey), dead end (red dot), face down (an open loop) | Chosen, FaceDown, Flip, Bookmall, LetGo, Locks, Guards, StillAddress |
| Case files | relentless.com plus three face-down cards: the series' own open loop | SeriesTitle (episode 2 turns one over) |
| Chapter card | The thread ties off at a teal knot; "CHAPTER 0N" in mono teal; the title, 104 px ExtraBold | Ch1, Ch2, Ch3, Epilogue |
| Sign-off card | "Where Does It Go?", "Which domain next? ↓ Comments", RedirHub's logo (small), the not-affiliated line; doubles as the end-screen hold | SignOff |
| Date stamp | A ringed mono stamp: "1994", "2018", "2024", "30+ YEARS LATER" | Garage, Shortlist, Door, Trap2018, Impersonated |

## Retention map (estimated times; every 30 s)

New visual information means a frame cut or an element arriving on a spoken word. Register = room or scale change.

| Window | Frames (cuts) | Longest stretch without new information | Register changes |
|---|---|---|---|
| 0:00–0:30 | Hook · OnPurpose · SeriesTitle · Ch1 · Garage | ~4 s (Hook's [pause], on purpose) | night → desk → night → paper |
| 0:30–1:00 | Phone · Shortlist · Chosen · Door | ~5 s | paper → cork → night |
| 1:00–1:30 | Door · FaceDown · Ch2 · Flip · TagReveal | ~4 s (Door: door, note, thread, stamp arrive in turn) | night → cork → night → cork → night |
| 1:30–2:00 | Coin · Commission · Bookmall · LetGo | ~5 s | night → cork |
| 2:00–2:30 | LetGo · Ch3 · Typos · MissingO | ~4 s (Typos: one bar per spoken typo) | cork → night |
| 2:30–3:00 | MissingO · Cameroon · Trap2018 · Impersonated | ~5 s | night → paper (map zoom) → night |
| 3:00–3:30 | Locks · YourNames · WhereTo · Home301 | ~4 s (YourNames: a card per phrase) | cork → desk → night |
| 3:30–4:00 | Checker · Dashboard · Epilogue | **~7 s** (Dashboard: docked until the bars grow); the weakest window | desk |
| 4:00–4:30 | ExtraE · Guards · StillAddress · SignOff | ~3 s (plus the planned silence after "Nothing.") | night → cork → night |
| 4:30–4:55 | SignOff (end-screen hold) | 20 s by design (YouTube's end screen) | — |

No stretch over 10 s without new visual information, apart from the end-screen hold. Before Gate 4, StillAddress (12 s)
and Coin (22 s across beats 13–14) were; both were split.

## Open loops (each chapter ends on a visual question)

| Opens | The question | Closes |
|---|---|---|
| Hook (0:00) | Why does relentless.com land on Amazon? | Shortlist / Chosen (0:41–0:56) |
| SeriesTitle (0:16) | Three face-down case files | episode 2 (the series loop) |
| FaceDown (1:07) | Two more cards, face down | Flip (1:12) |
| TagReveal (1:20) | A tag that doesn't belong | Coin / Commission (1:30–1:52) |
| Commission (1:38) | Whose tags? | stays open, honestly (not public) |
| Bookmall → LetGo (1:52–2:09) | So what does Amazon keep? | Typos (2:11) |
| MissingO (2:24) | Where is .cm, and why want it? | Cameroon → Trap2018 (2:35–2:51) |
| WhereTo (3:18) | Where do your names take people? | Home301 (3:27) |
| Dashboard → Epilogue (3:59) | One extra letter? | ExtraE → Guards (4:00–4:16) |
| SignOff (4:23) | Which domain next? | the comments |

## Gates

- **Gate 1** (the World board): the thread was too thin at thumbnail size (now 8 px with a glow); the notepad overlapped
  the garage; the door, date stamp and past → present strip were added.
- **Gate 2** (each frame, scored 0–2 on Idea, Hook, Clarity, Craft, Honesty, Genre; anything under 2 reworked): below,
  per frame.
- **Gate 3** (each chapter against its lines): beat 14 had no picture of its own (Commission added); beat 19 split
  into MissingO and Cameroon; chapter cards became 1.2 s breaths.
- **Gate 4**: contact sheet, keyframes-check (37 OK), the retention map above, and a fresh-eyes reviewer given only the
  contact sheet, the script and §1–§3 of the brief. What it found and what changed: `review.md`.

# The frames

## The series world · the address bar, the thread, the corkboard, the trace stamp, chapter and sign-off cards (every episode reuses them)

### `w50-World` · The series world

- **Note:** The kit every episode reuses: the unbranded address bar and the thread (multi-hop, dead end, fizzle), the trace stamp, the corkboard and its three card states (kept, let go, dead end), the destination card, the chapter and sign-off cards, the 1994 props, and the past→present palette. Episode 2 changes the domain and the words, not the kit.
- **Gate 2:** Board.


## Cold open · type it, press Enter, land on Amazon (beats 1–4)

### 01 · `w50-Hook` · Type it. Press Enter.

- **Beats:** 1–2 · **Time:** 0:00.0–0:07.2 (7.2 s)
- **The one idea:** Type relentless.com and you land on Amazon.
- **Motion:** The address types itself (keyboard taps) and holds on the [pause]; on “Press enter” the thread draws through its hop (a dot; the codes wait for the Checker): this is a trace, not a cut; on “You’re on Amazon” Amazon’s card lands, whole. Slow push-in throughout.
- **Voice:** [intrigued, softly → quietly amused] · **Sound:** Keyboard taps; one thread ping on arrival.
- **Open loop:** Why would a strange word lead to Amazon?
- **Note:** Opens on a mystery, not a promise (a locked-rule exception, open-questions.md X-1). Amazon’s logo: official file (A-1).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity (Gate 4): “301 · 302” was jargon in the first 3 s; the hop is a dot, the codes wait for the Checker.

### 02 · `w50-OnPurpose` · On purpose.

- **Beats:** 3 · **Time:** 0:07.2–0:15.7 (8.5 s)
- **The one idea:** Not a glitch: somebody set it up on purpose, and kept it running for decades.
- **Motion:** Match cut from the Hook: the same bar and thread, settled. “REGISTERED 1994” stamps on the address on “Somebody set that up”; “STILL ON · 2026” on Amazon’s card on “kept it running for decades”; “On purpose.” lands on “on purpose”; the trace stamp: proof, with a date.
- **Voice:** [matter-of-fact] · **Sound:** None.
- **Open loop:** Who set it up, and why keep it?
- **Note:** 1994 is the domain’s registration (RDAP), not the redirect’s start, which is not on record. The trace stamp’s first appearance.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Hook 1 → 2 (Gate 4): repeated the Hook; now 1994 → 2026 pictures “for decades”. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 03 · `w50-SeriesTitle` · Where Does It Go?

- **Beats:** 4 · **Time:** 0:15.7–0:24.6 (8.9 s)
- **The one idea:** We follow domains for a living; this one led somewhere strange.
- **Motion:** The title lands on “We follow domains”; the case files pin in below on “for a living” (relentless.com, then three face-down cards: the episodes to come); the thread draws under the title on “So we followed this one” and ties off; “#1 · relentless.com” on “stranger than we expected”.
- **Voice:** [warm, curious] · **Sound:** None (the bed lifts a little).
- **Open loop:** “Somewhere stranger than we expected.” And what’s on the other cards?
- **Note:** The series name, said once, early. The face-down cards are the series’ open loop (episode 2 turns one over).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Hook 1 → 2 (Gate 4): mostly empty navy; now the case files (the series’ face-down cards).


## Chapter 1 · The name that almost was (beats 5–10)

### 04 · `w50-Ch1` · Chapter 1 · The name that almost was

- **Beats:** card · **Time:** 0:24.6–0:25.8 (1.2 s)
- **The one idea:** A chapter: the name that almost was.
- **Motion:** The thread comes in from the left and ties off at the chapter number (thread draw); the title rises. Held breath on the bed, no voice.
- **Voice:** [—] · **Sound:** None.
- **Open loop:** Which name?
- **Note:** Same card every chapter, every episode.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 05 · `w50-Garage` · 1994: Cadabra

- **Beats:** 5 · **Time:** 0:25.8–0:32.2 (6.4 s)
- **The one idea:** In 1994 Amazon was called Cadabra, as in abracadabra.
- **Motion:** Dissolve from night to paper (the past); “1994” stamps on “In 1994”; “Cadabra” writes on the whiteboard on “Cadabra”; the caption lands on “abracadabra”.
- **Voice:** [storytelling, slow] · **Sound:** A page turns (paper).
- **Open loop:** Why didn’t Cadabra stick?
- **Note:** The garage is drawn, never photographed; no person.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Craft (Gate 4): the monitor read as a flat panel; now a CRT with depth.

### 06 · `w50-Phone` · Over the phone: cadaver

- **Beats:** 6 · **Time:** 0:32.2–0:41.1 (8.9 s)
- **The one idea:** Over the phone, Cadabra sounds like “cadaver”.
- **Motion:** The phone draws on “Over the phone”; the bubble opens with “Cadabra”, holds through the [pause], and “Cadabra” strikes through as “cadaver” lands on the word.
- **Voice:** [lightly amused] · **Sound:** None (the [pause] is the joke’s timing).
- **Open loop:** So what did they pick?
- **Note:** The lawyer is a phone, not a person.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2.

### 07 · `w50-Shortlist` · Relentless, registered

- **Beats:** 7 · **Time:** 0:41.1–0:50.1 (9.0 s)
- **The one idea:** Relentless was on the list; he registered relentless.com.
- **Motion:** The notepad is there from the cut, “Cadabra” struck; on “One on his list was Relentless” the circle draws round “Relentless” (draw: chosen); on “He registered relentless dot com” the stamp lands.
- **Voice:** [storytelling] · **Sound:** None.
- **Open loop:** Did he use it?
- **Note:** No hand drawn (v1 had a crude hand, replaced by the pen at Gate 2). Bezos is never drawn.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Craft 1 → 2: the drawn hand was crude and the stamp touched the notepad; now a pen, the stamp clear.

### 08 · `w50-Chosen` · Amazon chosen, relentless.com kept

- **Beats:** 8 · **Time:** 0:50.1–0:55.7 (5.6 s)
- **The one idea:** He chose Amazon, but never let the other name go.
- **Motion:** Match cut from paper to cork: Amazon’s card pins on “He chose Amazon”; the relentless.com card pins beside it with its teal glow (kept) on “never let the other name go”; “Never let go.” lands.
- **Voice:** [thoughtful] · **Sound:** A pin into cork.
- **Open loop:** What does a kept name do?
- **Note:** Amazon’s logo: identifies Amazon only (A-1).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity 1 → 2: the “kept” note was 20 px; now 34 px.

### 09 · `w50-Door` · A note on the door

- **Beats:** 9 · **Time:** 0:55.7–1:07.2 (11.5 s)
- **The one idea:** Over thirty years later, relentless.com still points to Amazon: a redirect is a note on the door.
- **Motion:** Dissolve back to night; “30+ YEARS LATER” on “Thirty years later”; the door draws, the note tapes on at “a note on the door”, and the thread draws from the door to Amazon on “the shop is over there”; the trace stamp: proof.
- **Voice:** [warm] · **Sound:** One thread ping on arrival.
- **Open loop:** Were there other names?
- **Note:** The redirect explained once, in a picture (the door note), so the film never says “301” before it is needed.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 10 · `w50-FaceDown` · Two more cards, face down

- **Beats:** 10 · **Time:** 1:07.2–1:11.1 (3.9 s)
- **The one idea:** Relentless wasn’t the only name he kept.
- **Motion:** Back on the cork: relentless.com pinned; two cards pin face down on “wasn’t the only name”: an open loop the viewer can see.
- **Voice:** [intrigued, lowering voice] · **Sound:** One pin sound for both cards.
- **Open loop:** What’s on the other two cards?
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity (Gate 4): the “?” on the face-down cards was nearly invisible; brighter.


## Chapter 2 · The other names (beats 11–16)

### 11 · `w50-Ch2` · Chapter 2 · The other names

- **Beats:** card · **Time:** 1:11.1–1:12.3 (1.2 s)
- **The one idea:** A chapter: the other names.
- **Motion:** Chapter card (thread draw, title rises), held breath.
- **Voice:** [—] · **Sound:** None.
- **Open loop:** Which other names?
- **Note:** Was “The names with a tag” (gave the twist away: fresh-eyes review). The script’s “The names that got away” is not used: they didn’t get away (script-deltas.md D-3).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Hook (Gate 4): the title spoiled the tag reveal; now “The other names”. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 12 · `w50-Flip` · awake.com, browse.com → Amazon

- **Beats:** 11 · **Time:** 1:12.3–1:20.0 (7.7 s)
- **The one idea:** Two more early names land on Amazon too.
- **Motion:** Card flip: the two face-down cards turn over on “Awake dot com. Browse dot com.” (the loop paid off); their threads draw to Amazon on “they land on Amazon too”; the trace stamp.
- **Voice:** [curious] · **Sound:** One thread ping.
- **Open loop:** But where exactly do they land?
- **Note:** Plain card state: no kept or let-go judgement on these two (fact-check beat 14).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 13 · `w50-TagReveal` · The tag at the end

- **Beats:** 12 · **Time:** 1:20.0–1:29.7 (9.7 s)
- **The one idea:** The address they land on ends with a tag: awake.com-20.
- **Motion:** Push-in on the long address; it scrolls to its end on “look at the address they land on”; a beat before “There’s a tag at the end” the amber box draws round “tag=awake.com-20” (the viewer spots it first), and holds through the [pause] and the spoken tag.
- **Voice:** [slow, suspicious] · **Sound:** None.
- **Open loop:** What is that tag?
- **Note:** Amber once: the clue. The landing address is the trace’s own; only the tag is shown, never an owner.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 14 · `w50-Coin` · An affiliate tag = a commission

- **Beats:** 13 · **Time:** 1:29.7–1:38.3 (8.6 s)
- **The one idea:** An affiliate tag is the code a website uses to earn a commission.
- **Motion:** A generic link’s tag (“&tag=yourstore-20”, “any website’s link”) comes in on “That’s an Amazon affiliate tag”; “affiliate tag = commission” lands with it; on “earn a commission” the dotted line draws and the coin appears; “on every sale” on “what you buy”.
- **Voice:** [matter-of-fact] · **Sound:** None.
- **Open loop:** So who earns this one?
- **Note:** Generic on purpose: awake.com’s and browse.com’s tags appear only inside their landing addresses (brief §3). Wording checked against Amazon Associates help (F-6).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Idea 1 → 2 (Gate 3): one frame held beats 13–14 for 22 s; split into Coin and Commission. Honesty (Gate 4): the chip showed awake.com’s tag outside its landing address; now a generic tag.

### 15 · `w50-Commission` · Two names, two tags

- **Beats:** 14 · **Time:** 1:38.3–1:51.5 (13.2 s)
- **The one idea:** Both names land on Amazon with a tag; whose tags they are isn’t public.
- **Motion:** New at Gate 3, reworked at Gate 4. Both landing addresses, tails only, tags in white: awake.com’s on “Amazon doesn’t need to pay itself a commission”, browse.com’s on “these two names”; their threads draw to Amazon; “Two tags. Whose? Not public.” lands after the [pause].
- **Voice:** [dry, knowing] · **Sound:** None.
- **Open loop:** And the third name?
- **Note:** ❌ The voice line is not supported: awake.com is registered to Amazon (open-questions.md F-1; rewrite in script-deltas.md D-1). The frame shows the tags in their addresses and nothing else; no owner shown, guessed or implied.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. New at Gate 3. Reworked: Honesty (Gate 4): a wallet and “Paid to the tag’s owner” drew the eye to an owner, and only awake.com’s tag was shown; now both tags, in their landing addresses. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 16 · `w50-Bookmall` · bookmall.com: an error page

- **Beats:** 15 · **Time:** 1:51.5–1:59.2 (7.7 s)
- **The one idea:** A third early name now goes nowhere.
- **Motion:** The card pins on “bookmall dot com”; its thread draws and ends in the red dot (dead end) on “goes nowhere”; “Error page” lands on “error page”.
- **Voice:** [softly] · **Sound:** None (no sound for a dead end: the stop is the sound).
- **Open loop:** Why does that matter?
- **Note:** Red once: the dead end. Trace detail (a privacy error before the 404) in open-questions.md T-2.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Genre 1 → 2: three red dots; now one, the dead end. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 17 · `w50-LetGo` · A name let go keeps working

- **Beats:** 16 · **Time:** 1:59.2–2:09.4 (10.2 s)
- **The one idea:** A domain you let go doesn’t stop working; it starts working for someone else.
- **Motion:** Two generic cards: “a name you keep” threads to your website (teal); on “A domain you let go” the second card greys and its thread bends to a navy “?” on “working for someone else”; “Let go. Still working.” lands after the [pause].
- **Voice:** [quiet, reflective] · **Sound:** None.
- **Open loop:** So what does Amazon keep?
- **Note:** Generic cards, not awake/browse/bookmall: Amazon did not let those go (fact-check beat 16).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2.


## Chapter 3 · What Amazon holds on to (beats 17–22)

### 18 · `w50-Ch3` · Chapter 3 · What Amazon holds on to

- **Beats:** card · **Time:** 2:09.4–2:10.6 (1.2 s)
- **The one idea:** A chapter: what Amazon holds on to.
- **Motion:** Chapter card, held breath; beat 17’s question (“So what does Amazon keep? Its own mistakes.”) runs over the next frame’s first cards.
- **Voice:** [—] · **Sound:** None.
- **Open loop:** What does it hold on to?
- **Note:** The script’s own heading. Was “The missing O”, which named frame 20’s reveal before the viewer could spot it (fresh-eyes review).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Hook (Gate 4): the title spoiled the missing o; now the script’s own heading. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 19 · `w50-Typos` · Every typo lands home

- **Beats:** 17–18 · **Time:** 2:10.6–2:23.8 (13.2 s)
- **The one idea:** Amazon keeps its own typos: every one lands back home.
- **Motion:** On “Its own mistakes” the three bars type in, one per spoken typo (“missing the A. Missing the O. Two letters swapped.”); the threads draw to Amazon together on “lands back home”; “All of them land home.” lands.
- **Voice:** [curious, picking up → playful] · **Sound:** Keyboard taps (once); one thread ping.
- **Open loop:** “And one more.”
- **Note:** Notes under each bar say which letter; the voice never spells a domain.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 20 · `w50-MissingO` · amazon.cm: the o of .com

- **Beats:** 19a · **Time:** 2:23.8–2:34.5 (10.7 s)
- **The one idea:** amazon.cm is a typo of .com, not of Amazon.
- **Motion:** Push-in on “amazon.cm”; the gap opens in “.c m” on “Amazon dot C-M”, before the voice explains it; the amber “o” lifts into it on “It’s a typo of dot com” (the clue); “a typo of .com” lands on “with the O left out”.
- **Voice:** [intrigued, slow] · **Sound:** None.
- **Open loop:** Where is .cm?
- **Note:** Amber once: the missing o.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2.

### 21 · `w50-Cameroon` · .cm is Cameroon

- **Beats:** 19b · **Time:** 2:34.5–2:38.7 (4.2 s)
- **The one idea:** .cm is the country ending for Cameroon.
- **Motion:** Map zoom: out from the letters to the paper map, settling on Cameroon as it fills navy on “Cameroon”; the label lands with it; the Africa locator card pins in the corner.
- **Voice:** [intrigued, slow] · **Sound:** A page turns (paper).
- **Open loop:** Why would anyone want a typo of .com?
- **Note:** Natural Earth (public domain) map; the sea tinted at Gate 2; the locator added at Gate 4.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Craft 1 → 2: the paper’s ruled lines showed through the sea; the sea is tinted. Clarity (Gate 4): an Africa locator.

### 22 · `w50-Trap2018` · 2018: a thousand traps

- **Beats:** 20 · **Time:** 2:38.7–2:51.5 (12.8 s)
- **The one idea:** In 2018 a researcher found 1,000+ lookalike .cm domains; visitors got fake virus warnings.
- **Motion:** “2018” stamps; the grid of “••••.cm” names fills row by row on “more than a thousand dot C-M domains”; a few turn red on “waiting for exactly that slip”; the brand names land as text on “Walmart, Chase or Costco”; the drawn warning pops on “fake virus warnings”.
- **Voice:** [serious, low] · **Sound:** One low tone as the warning appears.
- **Open loop:** How often is Amazon the target?
- **Note:** The names are hidden (••••): no real lookalike is shown. Drawn warning, tagged Illustration; brands as plain text. ⚠️ “researchers” vs one researcher (F-3).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Craft 0 → 2: the Illustration tag covered the warning’s headline. Clarity (Gate 4): the door icons read as tombstones; now “••••.cm” names; the brands and the tag larger.

### 23 · `w50-Impersonated` · 2024: 3rd most impersonated

- **Beats:** 21 · **Time:** 2:51.5–2:58.4 (6.9 s)
- **The one idea:** In a 2024 study, Amazon was the third most impersonated brand.
- **Motion:** “2024” stamps; “3rd” lands on “third”; the line on “most impersonated brand”; Amazon’s card on “Amazon”; the source line is there from the cut.
- **Voice:** [matter-of-fact] · **Sound:** None.
- **Open loop:** So what does Amazon do?
- **Note:** Source: Zscaler ThreatLabz 2024 (“top three targeted”, F-4).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 24 · `w50-Locks` · Locked before anyone else

- **Beats:** 22 · **Time:** 2:58.3–3:05.5 (7.2 s)
- **The one idea:** Amazon locks those doors before someone else can hang a fake sign.
- **Motion:** The four typo cards pin on the cork, each turning kept (teal) with “lands home” on “locks those doors”; “Locked before anyone else.” lands.
- **Voice:** [thoughtful] · **Sound:** A pin into cork (once, for the row).
- **Open loop:** And your names?
- **Note:** No padlocks here: in this film the padlock means HTTPS (Home301). amazon.cm shown as kept because it lands home; its registrant isn’t public (F-2).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity (Gate 4): its padlocks meant “owned”, Home301’s mean HTTPS; padlocks removed here.


## Your names (beats 23–27; RedirHub’s UI only here)

### 25 · `w50-YourNames` · Your names

- **Beats:** 23 · **Time:** 3:05.6–3:18.5 (12.9 s)
- **The one idea:** You have names like these: an old brand, a retired product, the pre-rebrand domain, a typo.
- **Motion:** Register change to the archive desk on “You’re not Amazon”; the four cards land one per phrase (“An old brand name. A product you retired. The domain from before the rebrand. The typos of your name.”).
- **Voice:** [warm, turning to the viewer] · **Sound:** None.
- **Open loop:** Where do they go today?
- **Note:** Demo domains unregistered (DNS-checked); open-questions.md D-1.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity 1 → 2: the card notes were 20 px; now 32 px.

### 26 · `w50-WhereTo` · Where does it take them?

- **Beats:** 24 · **Time:** 3:18.4–3:26.5 (8.1 s)
- **The one idea:** Each name gets typed, by someone; where does it take them?
- **Motion:** mybarnd.com types itself (keyboard taps) on “Each one gets typed”; the dotted thread wanders to a “?” and stops; the question lands on “where it takes them”.
- **Voice:** [thoughtful] · **Sound:** Keyboard taps.
- **Open loop:** Where should it take them?
- **Note:** The series question, turned on the viewer.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2.

### 27 · `w50-Home301` · Every name pointing home

- **Beats:** 25 · **Time:** 3:26.6–3:33.8 (7.2 s)
- **The one idea:** Keep each one pointing home: a 301, with the padlock showing.
- **Motion:** The four cards turn kept (teal) one by one on “Keep each one pointing home”; their threads draw to “your website”; “301 · permanent” on “a 301”; a padlock locks beside each name on “the padlock showing”.
- **Voice:** [friendly, clear] · **Sound:** One thread ping.
- **Open loop:** How do I know mine are right?
- **Note:** “your website”, never a real site. The padlock sits on each source name: HTTPS on the domain people type.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity (Gate 4): one padlock under “your website”; now one on each name.

### 28 · `w50-Checker` · Check any domain

- **Beats:** 26 · **Time:** 3:33.8–3:45.8 (12.0 s)
- **The one idea:** Your registrar may already do it; check any domain in our free Redirect Checker.
- **Motion:** On “you can check any domain” the checker card docks; relentless.com is typed in and the three hops appear one by one (301, 302, 200): the same trace as the Hook; the trace stamp on “the same one we used”.
- **Voice:** [reassuring] · **Sound:** None.
- **Open loop:** And if you have dozens?
- **Note:** RedirHub UI starts here (beats 26–27 only). Drawn from the real tool’s layout; capture the live page at build (open-questions.md P-2).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 29 · `w50-Dashboard` · Which names people actually type

- **Beats:** 27 · **Time:** 3:45.8–3:58.7 (12.9 s)
- **The one idea:** RedirHub points them all home, keeps the padlock on, and shows which ones people type.
- **Motion:** The analytics card docks on “RedirHub points them all home”; the bars grow on “shows you which ones people actually type”: 41, 17, 6, 0. EXAMPLE chip.
- **Voice:** [warm, confident] · **Sound:** None.
- **Open loop:** “One last trace.”
- **Note:** Demo rows (unregistered domains), labelled EXAMPLE. Only real dashboard features.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2.


## Epilogue and sign-off (beats 28–32, then the end-screen hold)

### 30 · `w50-Epilogue` · Epilogue · One extra letter

- **Beats:** card · **Time:** 3:58.7–3:59.9 (1.2 s)
- **The one idea:** One last trace: one extra letter.
- **Motion:** Epilogue card, held breath.
- **Voice:** [—] · **Sound:** None.
- **Open loop:** What happens with an extra E?
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 31 · `w50-ExtraE` · relenteless.com: nothing

- **Beats:** 28–29 · **Time:** 3:59.9–4:10.2 (10.3 s)
- **The one idea:** We typed relentless with an extra E: nothing, the domain doesn’t exist.
- **Motion:** The bar types “relenteless.com” (keyboard taps), the extra “e” lit in amber on “with an extra E”; Enter after the [pause]; the thread draws a few dots and fizzles on “Nothing.”; silence; the line and the trace stamp.
- **Voice:** [lightly → deadpan] · **Sound:** Keyboard taps; then silence (the bed drops out).
- **Open loop:** So what does it mean?
- **Note:** Amber once: the extra e. NXDOMAIN, never registered.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 32 · `w50-Guards` · The name it chose, not the name it almost had

- **Beats:** 30a · **Time:** 4:10.2–4:16.4 (6.2 s)
- **The one idea:** Amazon guards the typos of the name it chose, not of the name it almost had.
- **Motion:** New at Gate 4 (StillAddress held 12 s on one picture). Match cut from ExtraE: the dashed relenteless.com outline is the bar’s fizzle, pinned to the cork. amzon.com (kept, padlock) on “the typos of the name it chose”; the outline and its label on “Not the name it almost had”; the line after the breath.
- **Voice:** [warm, slow] · **Sound:** None.
- **Open loop:** Then what is relentless.com now?
- **Note:** The outline is not a card: nobody holds the name (NXDOMAIN).
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. New at Gate 4. Reworked: Honesty (Gate 4): “the name it chose” sat over amzon.com; now three typos under “typos of the name it chose”.

### 33 · `w50-StillAddress` · Still the address

- **Beats:** 30b · **Time:** 4:16.4–4:22.5 (6.1 s)
- **The one idea:** Relentless never became the name, but it’s still the address.
- **Motion:** Back on the cork: relentless.com (kept) and Amazon’s card; the thread draws between them on “it’s still the address”; the line lands.
- **Voice:** [warm, slow] · **Sound:** One thread ping.
- **Open loop:** Which domain next?
- **Note:** The film ends where it began: relentless.com → Amazon.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Hook 1 → 2 (Gate 4 retention map): 12 s on one picture; split, the first half is Guards.

### 34 · `w50-SignOff` · Sign-off and end-screen hold

- **Beats:** 31–32 + hold · **Time:** 4:22.5–4:54.5 (32.0 s)
- **The one idea:** This was Where Does It Go; which domain should we follow next?
- **Motion:** The title and thread on “This was Where Does It Go”; RedirHub’s logo on “We’re RedirHub”; the ask lands on “Tell us in the comments”; held 20 s with the right half clear for YouTube’s end screen.
- **Voice:** [warm, signing off → friendly, inviting] · **Sound:** The bed resolves.
- **Open loop:** Which domain next? (the comments)
- **Note:** Closes on the sign-off card, not a CTA card (locked-rule exception X-2). “RedirHub isn’t affiliated with Amazon.” RedirHub’s logo here only, small; no Amazon logo on this card.
- **Gate 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Craft 0 → 2: the thread crossed the title; it now runs under the ask. Small type raised at Gate 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).


## The system behind every frame: rooms, colour, type, motion grammar, sound and voice

### `w50-System` · System: rooms, colour, type, motion

- **Note:** Night = present, paper = past, teal = the thread / kept / arrives, Signal Red = dead end or scam only, Blue = RedirHub UI and the thread’s start, amber once a frame. Motion: push-in, dissolve, match cut, thread draw, map zoom, card flip, silence. No whooshes.
- **Gate 2:** Board.

### `w50-Sound` · Sound, voice and timing

- **Note:** A low documentary bed; keyboard taps, a thread ping, paper and pin; one low tone; one silence. No whooshes, no “fixed” chime. Voice tags by chapter. ~4:50 with a 20 s hold.
- **Gate 2:** Board.

