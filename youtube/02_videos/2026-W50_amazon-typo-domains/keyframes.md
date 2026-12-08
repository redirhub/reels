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

No stretch over 10 s without new visual information, apart from the end-screen hold. Before Check 4, StillAddress (12 s)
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

## Checks

- **Check 1** (the World board): the thread was too thin at thumbnail size (now 8 px with a glow); the notepad overlapped
  the garage; the door, date stamp and past → present strip were added.
- **Check 2** (each frame, scored 0–2 on Idea, Hook, Clarity, Craft, Honesty, Genre; anything under 2 reworked): below,
  per frame.
- **Check 3** (each chapter against its lines): beat 14 had no picture of its own (Commission added); beat 19 split
  into MissingO and Cameroon; chapter cards became 1.2 s breaths.
- **Check 4**: contact sheet, keyframes-check (37 OK), the retention map above, and a fresh-eyes reviewer given only the
  contact sheet, the script and §1–§3 of the brief. What it found and what changed: `review.md`.

# The frames

## The series world · the address bar, the thread, the corkboard, the trace stamp, chapter and sign-off cards (every episode reuses them)

### `w50-World` · The series world

- **Note:** The kit every episode reuses: the unbranded address bar and the thread (multi-hop, dead end, fizzle), the trace stamp, the corkboard and its three card states (kept, let go, dead end), the destination card, the chapter and sign-off cards, the 1994 props, and the past→present palette. Episode 2 changes the domain and the words, not the kit.
- **Check 2:** Board.


## Cold open · type it, press Enter, land on Amazon (beats 1–4)

### 01 · `w50-Hook` · Type it. Press Enter.

- **Beats:** 1–2 · **Time:** 0:00.0–0:07.2 (7.2 s)
- **The one idea:** Type relentless.com and you land on Amazon.
- **Motion:** The address types itself (keyboard taps) and holds on the [pause]; on “Press enter” the thread draws through its hop (a dot; the codes wait for the Checker): this is a trace, not a cut; on “You’re on Amazon” Amazon’s card lands, whole. Slow push-in throughout.
- **Voice:** [intrigued, softly → quietly amused] · **Sound:** Keyboard taps; one thread ping on arrival.
- **Open loop:** Why would a strange word lead to Amazon?
- **Note:** Opens on a mystery, not a promise (a locked-rule exception, open-questions.md X-1). Amazon’s logo: official file (A-1).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity (Check 4): “301 · 302” was jargon in the first 3 s; the hop is a dot, the codes wait for the Checker.

### 02 · `w50-OnPurpose` · On purpose.

- **Beats:** 3 · **Time:** 0:07.2–0:15.7 (8.5 s)
- **The one idea:** Not a glitch: somebody set it up on purpose, and kept it running for decades.
- **Motion:** Match cut from the Hook: the same bar and thread, settled. “REGISTERED 1994” stamps on the address on “Somebody set that up”; “STILL ON · 2026” on Amazon’s card on “kept it running for decades”; “On purpose.” lands on “on purpose”; the trace stamp: proof, with a date.
- **Voice:** [matter-of-fact] · **Sound:** None.
- **Open loop:** Who set it up, and why keep it?
- **Note:** 1994 is the domain’s registration (RDAP), not the redirect’s start, which is not on record. The trace stamp’s first appearance.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Hook 1 → 2 (Check 4): repeated the Hook; now 1994 → 2026 pictures “for decades”. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 03 · `w50-SeriesTitle` · Where Does It Go?

- **Beats:** 4 · **Time:** 0:15.7–0:24.6 (8.9 s)
- **The one idea:** We follow domains for a living; this one led somewhere strange.
- **Motion:** The title lands on “We follow domains”; the case files pin in below on “for a living” (relentless.com, then three face-down cards: the episodes to come); the thread draws under the title on “So we followed this one” and ties off; “#1 · relentless.com” on “stranger than we expected”.
- **Voice:** [warm, curious] · **Sound:** None (the bed lifts a little).
- **Open loop:** “Somewhere stranger than we expected.” And what’s on the other cards?
- **Note:** The series name, said once, early. The face-down cards are the series’ open loop (episode 2 turns one over).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Hook 1 → 2 (Check 4): mostly empty navy; now the case files (the series’ face-down cards).


## Chapter 1 · The name that almost was (beats 5–10)

### 04 · `w50-Ch1` · Chapter 1 · The name that almost was

- **Beats:** card · **Time:** 0:24.6–0:25.8 (1.2 s)
- **The one idea:** A chapter: the name that almost was.
- **Motion:** The thread comes in from the left and ties off at the chapter number (thread draw); the title rises. Held breath on the bed, no voice.
- **Voice:** [—] · **Sound:** None.
- **Open loop:** Which name?
- **Note:** Same card every chapter, every episode.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 05 · `w50-Garage` · 1994: Cadabra

- **Beats:** 5 · **Time:** 0:25.8–0:32.2 (6.4 s)
- **The one idea:** In 1994 Amazon was called Cadabra, as in abracadabra.
- **Motion:** Dissolve from night to paper (the past); “1994” stamps on “In 1994”; “Cadabra” writes on the whiteboard on “Cadabra”; the caption lands on “abracadabra”.
- **Voice:** [storytelling, slow] · **Sound:** A page turns (paper).
- **Open loop:** Why didn’t Cadabra stick?
- **Note:** The garage is drawn, never photographed; no person.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Craft (Check 4): the monitor read as a flat panel; now a CRT with depth.

### 06 · `w50-Phone` · Over the phone: cadaver

- **Beats:** 6 · **Time:** 0:32.2–0:41.1 (8.9 s)
- **The one idea:** Over the phone, Cadabra sounds like “cadaver”.
- **Motion:** The phone draws on “Over the phone”; the bubble opens with “Cadabra”, holds through the [pause], and “Cadabra” strikes through as “cadaver” lands on the word.
- **Voice:** [lightly amused] · **Sound:** None (the [pause] is the joke’s timing).
- **Open loop:** So what did they pick?
- **Note:** The lawyer is a phone, not a person.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2.

### 07 · `w50-Shortlist` · Relentless, registered

- **Beats:** 7 · **Time:** 0:41.1–0:50.1 (9.0 s)
- **The one idea:** Relentless was on the list; he registered relentless.com.
- **Motion:** The notepad is there from the cut, “Cadabra” struck; on “One on his list was Relentless” the circle draws round “Relentless” (draw: chosen); on “He registered relentless dot com” the stamp lands.
- **Voice:** [storytelling] · **Sound:** None.
- **Open loop:** Did he use it?
- **Note:** No hand drawn (v1 had a crude hand, replaced by the pen at Check 2). Bezos is never drawn.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Craft 1 → 2: the drawn hand was crude and the stamp touched the notepad; now a pen, the stamp clear.

### 08 · `w50-Chosen` · Amazon chosen, relentless.com kept

- **Beats:** 8 · **Time:** 0:50.1–0:55.7 (5.6 s)
- **The one idea:** He chose Amazon, but never let the other name go.
- **Motion:** Match cut from paper to cork: Amazon’s card pins on “He chose Amazon”; the relentless.com card pins beside it with its teal glow (kept) on “never let the other name go”; “Never let go.” lands.
- **Voice:** [thoughtful] · **Sound:** A pin into cork.
- **Open loop:** What does a kept name do?
- **Note:** Amazon’s logo: identifies Amazon only (A-1).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity 1 → 2: the “kept” note was 20 px; now 34 px.

### 09 · `w50-Door` · A note on the door

- **Beats:** 9 · **Time:** 0:55.7–1:07.2 (11.5 s)
- **The one idea:** Over thirty years later, relentless.com still points to Amazon: a redirect is a note on the door.
- **Motion:** Dissolve back to night; “30+ YEARS LATER” on “Thirty years later”; the door draws, the note tapes on at “a note on the door”, and the thread draws from the door to Amazon on “the shop is over there”; the trace stamp: proof.
- **Voice:** [warm] · **Sound:** One thread ping on arrival.
- **Open loop:** Were there other names?
- **Note:** The redirect explained once, in a picture (the door note), so the film never says “301” before it is needed.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 10 · `w50-FaceDown` · Two more cards, face down

- **Beats:** 10 · **Time:** 1:07.2–1:11.1 (3.9 s)
- **The one idea:** Relentless wasn’t the only name he kept.
- **Motion:** Back on the cork: relentless.com pinned; two cards pin face down on “wasn’t the only name”: an open loop the viewer can see.
- **Voice:** [intrigued, lowering voice] · **Sound:** One pin sound for both cards.
- **Open loop:** What’s on the other two cards?
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity (Check 4): the “?” on the face-down cards was nearly invisible; brighter.


## Chapter 2 · The other names (beats 11–16)

### 11 · `w50-Ch2` · Chapter 2 · The other names

- **Beats:** card · **Time:** 1:11.1–1:12.3 (1.2 s)
- **The one idea:** A chapter: the other names.
- **Motion:** Chapter card (thread draw, title rises), held breath.
- **Voice:** [—] · **Sound:** None.
- **Open loop:** Which other names?
- **Note:** Was “The names with a tag” (gave the twist away: fresh-eyes review). The script’s “The names that got away” is not used: they didn’t get away (script-deltas.md D-3).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Hook (Check 4): the title spoiled the tag reveal; now “The other names”. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 12 · `w50-Flip` · awake.com, browse.com → Amazon

- **Beats:** 11 · **Time:** 1:12.3–1:20.0 (7.7 s)
- **The one idea:** Two more early names land on Amazon too.
- **Motion:** Card flip: the two face-down cards turn over on “Awake dot com. Browse dot com.” (the loop paid off); their threads draw to Amazon on “they land on Amazon too”; the trace stamp.
- **Voice:** [curious] · **Sound:** One thread ping.
- **Open loop:** But where exactly do they land?
- **Note:** Plain card state: no kept or let-go judgement on these two (fact-check beat 14).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 13 · `w50-TagReveal` · The tag at the end

- **Beats:** 12 · **Time:** 1:20.0–1:29.7 (9.7 s)
- **The one idea:** The address they land on ends with a tag: awake.com-20.
- **Motion:** Push-in on the long address; it scrolls to its end on “look at the address they land on”; a beat before “There’s a tag at the end” the amber box draws round “tag=awake.com-20” (the viewer spots it first), and holds through the [pause] and the spoken tag.
- **Voice:** [slow, suspicious] · **Sound:** None.
- **Open loop:** What is that tag?
- **Note:** Amber once: the clue. The landing address is the trace’s own; only the tag is shown, never an owner.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 14 · `w50-Coin` · An affiliate tag = a commission

- **Beats:** 13 · **Time:** 1:29.7–1:38.3 (8.6 s)
- **The one idea:** An affiliate tag is the code a website uses to earn a commission.
- **Motion:** A generic link’s tag (“&tag=yourstore-20”, “any website’s link”) comes in on “That’s an Amazon affiliate tag”; “affiliate tag = commission” lands with it; on “earn a commission” the dotted line draws and the coin appears; “on every sale” on “what you buy”.
- **Voice:** [matter-of-fact] · **Sound:** None.
- **Open loop:** So who earns this one?
- **Note:** Generic on purpose: awake.com’s and browse.com’s tags appear only inside their landing addresses (brief §3). Wording checked against Amazon Associates help (F-6).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Idea 1 → 2 (Check 3): one frame held beats 13–14 for 22 s; split into Coin and Commission. Honesty (Check 4): the chip showed awake.com’s tag outside its landing address; now a generic tag.

### 15 · `w50-Commission` · Two names, two tags

- **Beats:** 14 · **Time:** 1:38.3–1:51.5 (13.2 s)
- **The one idea:** Both names land on Amazon with a tag; whose tags they are isn’t public.
- **Motion:** New at Check 3, reworked at Check 4. Both landing addresses, tails only, tags in white: awake.com’s on “Amazon doesn’t need to pay itself a commission”, browse.com’s on “these two names”; their threads draw to Amazon; “Two tags. Whose? Not public.” lands after the [pause].
- **Voice:** [dry, knowing] · **Sound:** None.
- **Open loop:** And the third name?
- **Note:** ❌ The voice line is not supported: awake.com is registered to Amazon (open-questions.md F-1; rewrite in script-deltas.md D-1). The frame shows the tags in their addresses and nothing else; no owner shown, guessed or implied.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. New at Check 3. Reworked: Honesty (Check 4): a wallet and “Paid to the tag’s owner” drew the eye to an owner, and only awake.com’s tag was shown; now both tags, in their landing addresses. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 16 · `w50-Bookmall` · bookmall.com: an error page

- **Beats:** 15 · **Time:** 1:51.5–1:59.2 (7.7 s)
- **The one idea:** A third early name now goes nowhere.
- **Motion:** The card pins on “bookmall dot com”; its thread draws and ends in the red dot (dead end) on “goes nowhere”; “Error page” lands on “error page”.
- **Voice:** [softly] · **Sound:** None (no sound for a dead end: the stop is the sound).
- **Open loop:** Why does that matter?
- **Note:** Red once: the dead end. Trace detail (a privacy error before the 404) in open-questions.md T-2.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Genre 1 → 2: three red dots; now one, the dead end. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 17 · `w50-LetGo` · A name let go keeps working

- **Beats:** 16 · **Time:** 1:59.2–2:09.4 (10.2 s)
- **The one idea:** A domain you let go doesn’t stop working; it starts working for someone else.
- **Motion:** Two generic cards: “a name you keep” threads to your website (teal); on “A domain you let go” the second card greys and its thread bends to a navy “?” on “working for someone else”; “Let go. Still working.” lands after the [pause].
- **Voice:** [quiet, reflective] · **Sound:** None.
- **Open loop:** So what does Amazon keep?
- **Note:** Generic cards, not awake/browse/bookmall: Amazon did not let those go (fact-check beat 16).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2.


## Chapter 3 · What Amazon holds on to (beats 17–22)

### 18 · `w50-Ch3` · Chapter 3 · What Amazon holds on to

- **Beats:** card · **Time:** 2:09.4–2:10.6 (1.2 s)
- **The one idea:** A chapter: what Amazon holds on to.
- **Motion:** Chapter card, held breath; beat 17’s question (“So what does Amazon keep? Its own mistakes.”) runs over the next frame’s first cards.
- **Voice:** [—] · **Sound:** None.
- **Open loop:** What does it hold on to?
- **Note:** The script’s own heading. Was “The missing O”, which named frame 20’s reveal before the viewer could spot it (fresh-eyes review).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Hook (Check 4): the title spoiled the missing o; now the script’s own heading. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 19 · `w50-Typos` · Every typo lands home

- **Beats:** 17–18 · **Time:** 2:10.6–2:23.8 (13.2 s)
- **The one idea:** Amazon keeps its own typos: every one lands back home.
- **Motion:** On “Its own mistakes” the three bars type in, one per spoken typo (“missing the A. Missing the O. Two letters swapped.”); the threads draw to Amazon together on “lands back home”; “All of them land home.” lands.
- **Voice:** [curious, picking up → playful] · **Sound:** Keyboard taps (once); one thread ping.
- **Open loop:** “And one more.”
- **Note:** Notes under each bar say which letter; the voice never spells a domain.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 20 · `w50-MissingO` · amazon.cm: the o of .com

- **Beats:** 19a · **Time:** 2:23.8–2:34.5 (10.7 s)
- **The one idea:** amazon.cm is a typo of .com, not of Amazon.
- **Motion:** Push-in on “amazon.cm”; the gap opens in “.c m” on “Amazon dot C-M”, before the voice explains it; the amber “o” lifts into it on “It’s a typo of dot com” (the clue); “a typo of .com” lands on “with the O left out”.
- **Voice:** [intrigued, slow] · **Sound:** None.
- **Open loop:** Where is .cm?
- **Note:** Amber once: the missing o.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2.

### 21 · `w50-Cameroon` · .cm is Cameroon

- **Beats:** 19b · **Time:** 2:34.5–2:38.7 (4.2 s)
- **The one idea:** .cm is the country ending for Cameroon.
- **Motion:** Map zoom: out from the letters to the paper map, settling on Cameroon as it fills navy on “Cameroon”; the label lands with it; the Africa locator card pins in the corner.
- **Voice:** [intrigued, slow] · **Sound:** A page turns (paper).
- **Open loop:** Why would anyone want a typo of .com?
- **Note:** Natural Earth (public domain) map; the sea tinted at Check 2; the locator added at Check 4.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Craft 1 → 2: the paper’s ruled lines showed through the sea; the sea is tinted. Clarity (Check 4): an Africa locator.

### 22 · `w50-Trap2018` · 2018: a thousand traps

- **Beats:** 20 · **Time:** 2:38.7–2:51.5 (12.8 s)
- **The one idea:** In 2018 a researcher found 1,000+ lookalike .cm domains; visitors got fake virus warnings.
- **Motion:** “2018” stamps; the grid of “••••.cm” names fills row by row on “more than a thousand dot C-M domains”; a few turn red on “waiting for exactly that slip”; the brand names land as text on “Walmart, Chase or Costco”; the drawn warning pops on “fake virus warnings”.
- **Voice:** [serious, low] · **Sound:** One low tone as the warning appears.
- **Open loop:** How often is Amazon the target?
- **Note:** The names are hidden (••••): no real lookalike is shown. Drawn warning, tagged Illustration; brands as plain text. ⚠️ “researchers” vs one researcher (F-3).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Craft 0 → 2: the Illustration tag covered the warning’s headline. Clarity (Check 4): the door icons read as tombstones; now “••••.cm” names; the brands and the tag larger.

### 23 · `w50-Impersonated` · 2024: 3rd most impersonated

- **Beats:** 21 · **Time:** 2:51.5–2:58.4 (6.9 s)
- **The one idea:** In a 2024 study, Amazon was the third most impersonated brand.
- **Motion:** “2024” stamps; “3rd” lands on “third”; the line on “most impersonated brand”; Amazon’s card on “Amazon”; the source line is there from the cut.
- **Voice:** [matter-of-fact] · **Sound:** None.
- **Open loop:** So what does Amazon do?
- **Note:** Source: Zscaler ThreatLabz 2024 (“top three targeted”, F-4).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 24 · `w50-Locks` · Locked before anyone else

- **Beats:** 22 · **Time:** 2:58.3–3:05.5 (7.2 s)
- **The one idea:** Amazon locks those doors before someone else can hang a fake sign.
- **Motion:** The four typo cards pin on the cork, each turning kept (teal) with “lands home” on “locks those doors”; “Locked before anyone else.” lands.
- **Voice:** [thoughtful] · **Sound:** A pin into cork (once, for the row).
- **Open loop:** And your names?
- **Note:** No padlocks here: in this film the padlock means HTTPS (Home301). amazon.cm shown as kept because it lands home; its registrant isn’t public (F-2).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity (Check 4): its padlocks meant “owned”, Home301’s mean HTTPS; padlocks removed here.


## Your names (beats 23–27; RedirHub’s UI only here)

### 25 · `w50-YourNames` · Your names

- **Beats:** 23 · **Time:** 3:05.6–3:18.5 (12.9 s)
- **The one idea:** You have names like these: an old brand, a retired product, the pre-rebrand domain, a typo.
- **Motion:** Register change to the archive desk on “You’re not Amazon”; the four cards land one per phrase (“An old brand name. A product you retired. The domain from before the rebrand. The typos of your name.”).
- **Voice:** [warm, turning to the viewer] · **Sound:** None.
- **Open loop:** Where do they go today?
- **Note:** Demo domains unregistered (DNS-checked); open-questions.md D-1.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity 1 → 2: the card notes were 20 px; now 32 px.

### 26 · `w50-WhereTo` · Where does it take them?

- **Beats:** 24 · **Time:** 3:18.4–3:26.5 (8.1 s)
- **The one idea:** Each name gets typed, by someone; where does it take them?
- **Motion:** mybarnd.com types itself (keyboard taps) on “Each one gets typed”; the dotted thread wanders to a “?” and stops; the question lands on “where it takes them”.
- **Voice:** [thoughtful] · **Sound:** Keyboard taps.
- **Open loop:** Where should it take them?
- **Note:** The series question, turned on the viewer.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2.

### 27 · `w50-Home301` · Every name pointing home

- **Beats:** 25 · **Time:** 3:26.6–3:33.8 (7.2 s)
- **The one idea:** Keep each one pointing home: a 301, with the padlock showing.
- **Motion:** The four cards turn kept (teal) one by one on “Keep each one pointing home”; their threads draw to “your website”; “301 · permanent” on “a 301”; a padlock locks beside each name on “the padlock showing”.
- **Voice:** [friendly, clear] · **Sound:** One thread ping.
- **Open loop:** How do I know mine are right?
- **Note:** “your website”, never a real site. The padlock sits on each source name: HTTPS on the domain people type.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Clarity (Check 4): one padlock under “your website”; now one on each name.

### 28 · `w50-Checker` · Check any domain

- **Beats:** 26 · **Time:** 3:33.8–3:45.8 (12.0 s)
- **The one idea:** Your registrar may already do it; check any domain in our free Redirect Checker.
- **Motion:** On “you can check any domain” the checker card docks; relentless.com is typed in and the three hops appear one by one (301, 302, 200): the same trace as the Hook; the trace stamp on “the same one we used”.
- **Voice:** [reassuring] · **Sound:** None.
- **Open loop:** And if you have dozens?
- **Note:** RedirHub UI starts here (beats 26–27 only). Drawn from the real tool’s layout; capture the live page at build (open-questions.md P-2).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 29 · `w50-Dashboard` · Which names people actually type

- **Beats:** 27 · **Time:** 3:45.8–3:58.7 (12.9 s)
- **The one idea:** RedirHub points them all home, keeps the padlock on, and shows which ones people type.
- **Motion:** The analytics card docks on “RedirHub points them all home”; the bars grow on “shows you which ones people actually type”: 41, 17, 6, 0. EXAMPLE chip.
- **Voice:** [warm, confident] · **Sound:** None.
- **Open loop:** “One last trace.”
- **Note:** Demo rows (unregistered domains), labelled EXAMPLE. Only real dashboard features.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2.


## Epilogue and sign-off (beats 28–32, then the end-screen hold)

### 30 · `w50-Epilogue` · Epilogue · One extra letter

- **Beats:** card · **Time:** 3:58.7–3:59.9 (1.2 s)
- **The one idea:** One last trace: one extra letter.
- **Motion:** Epilogue card, held breath.
- **Voice:** [—] · **Sound:** None.
- **Open loop:** What happens with an extra E?
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 31 · `w50-ExtraE` · relenteless.com: nothing

- **Beats:** 28–29 · **Time:** 3:59.9–4:10.2 (10.3 s)
- **The one idea:** We typed relentless with an extra E: nothing, the domain doesn’t exist.
- **Motion:** The bar types “relenteless.com” (keyboard taps), the extra “e” lit in amber on “with an extra E”; Enter after the [pause]; the thread draws a few dots and fizzles on “Nothing.”; silence; the line and the trace stamp.
- **Voice:** [lightly → deadpan] · **Sound:** Keyboard taps; then silence (the bed drops out).
- **Open loop:** So what does it mean?
- **Note:** Amber once: the extra e. NXDOMAIN, never registered.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).

### 32 · `w50-Guards` · The name it chose, not the name it almost had

- **Beats:** 30a · **Time:** 4:10.2–4:16.4 (6.2 s)
- **The one idea:** Amazon guards the typos of the name it chose, not of the name it almost had.
- **Motion:** New at Check 4 (StillAddress held 12 s on one picture). Match cut from ExtraE: the dashed relenteless.com outline is the bar’s fizzle, pinned to the cork. amzon.com (kept, padlock) on “the typos of the name it chose”; the outline and its label on “Not the name it almost had”; the line after the breath.
- **Voice:** [warm, slow] · **Sound:** None.
- **Open loop:** Then what is relentless.com now?
- **Note:** The outline is not a card: nobody holds the name (NXDOMAIN).
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. New at Check 4. Reworked: Honesty (Check 4): “the name it chose” sat over amzon.com; now three typos under “typos of the name it chose”.

### 33 · `w50-StillAddress` · Still the address

- **Beats:** 30b · **Time:** 4:16.4–4:22.5 (6.1 s)
- **The one idea:** Relentless never became the name, but it’s still the address.
- **Motion:** Back on the cork: relentless.com (kept) and Amazon’s card; the thread draws between them on “it’s still the address”; the line lands.
- **Voice:** [warm, slow] · **Sound:** One thread ping.
- **Open loop:** Which domain next?
- **Note:** The film ends where it began: relentless.com → Amazon.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Hook 1 → 2 (Check 4 retention map): 12 s on one picture; split, the first half is Guards.

### 34 · `w50-SignOff` · Sign-off and end-screen hold

- **Beats:** 31–32 + hold · **Time:** 4:22.5–4:54.5 (32.0 s)
- **The one idea:** This was Where Does It Go; which domain should we follow next?
- **Motion:** The title and thread on “This was Where Does It Go”; RedirHub’s logo on “We’re RedirHub”; the ask lands on “Tell us in the comments”; held 20 s with the right half clear for YouTube’s end screen.
- **Voice:** [warm, signing off → friendly, inviting] · **Sound:** The bed resolves.
- **Open loop:** Which domain next? (the comments)
- **Note:** Closes on the sign-off card, not a CTA card (locked-rule exception X-2). “RedirHub isn’t affiliated with Amazon.” RedirHub’s logo here only, small; no Amazon logo on this card.
- **Check 2:** Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2. Reworked: Craft 0 → 2: the thread crossed the title; it now runs under the ask. Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).


## The system behind every frame: rooms, colour, type, motion grammar, sound and voice

### `w50-System` · System: rooms, colour, type, motion

- **Note:** Night = present, paper = past, teal = the thread / kept / arrives, Signal Red = dead end or scam only, Blue = RedirHub UI and the thread’s start, amber once a frame. Motion: push-in, dissolve, match cut, thread draw, map zoom, card flip, silence. No whooshes.
- **Check 2:** Board.

### `w50-Sound` · Sound, voice and timing

- **Note:** A low documentary bed; keyboard taps, a thread ping, paper and pin; one low tone; one silence. No whooshes, no “fixed” chime. Voice tags by chapter. ~4:50 with a 20 s hold.
- **Check 2:** Board.


---

# Pass 2 · W50 v2 (Leo's review, 2026-12-04) · canvas page "W50 v2 · relentless.com"

Pass 1 above stays as it was, for comparison. Pass 2 keeps the story, structure and timing and changes the look (Leo's
locked colour, elements and assets), adds the twist (WhoPaid → Twist), a casual beat per chapter, and three Alt frames.
Times: beat 14 at its proposed ~19 s; total ≈ 5:00 (open-questions.md R-1). Built by `style-canvas/build_frames_v2.py`
from `w50v2_base.py`; notes from `style-canvas/frame_notes_v2.py`; the map from `style-canvas/w50v2_map.py`.

## Open loops (pass 2)

| Opens | Loop | Closes |
|---|---|---|
| Hook (0:00) | Why does a strange word lead to Amazon? | OnPurpose → Chosen (the record, the name kept) |
| Glitch (0:07) | Then what is it? | OnPurpose (on purpose) |
| SeriesTitle (0:16) | Three face-down case files | FaceDown → Flip (two of them); the third stays for episode 2 |
| FaceDown (1:07) | What's on the face-down cards? | Flip (1:12) |
| TagReveal (1:20) | What's a tag doing there? | Coin (1:30) |
| WhoPaid (1:38) | Whose names are these now? | Twist (1:44): Amazon's. They never left |
| Twist (1:57) | Why tag your own redirect? | Left open, honestly ("we don't know") |
| LetGo (2:05) | What does Amazon keep, then? | Typos (2:16) |
| MissingO (2:30) | Where is .cm? | Cameroon (2:40) |
| YourNames (3:11) | Where do yours go? | WhereTo → Home301 |
| ExtraE (4:06) | Why didn't Amazon guard this one? | Guards → StillAddress |

## Frames

### W50 v2 · the series kit: navy, white, one blue thread; the case board replaces the cork; Amazon’s own reversed logo

#### `w50v2-World` · 01 · The series kit, v2

- **Note:** What every episode reuses, in Leo’s locked colours (prompt §2): the website’s navy, Amazon’s dark card, medium blue for the thread, light blue for small labels, white to rest the eye, paper for 1994 only, teal only for “kept”, Amazon orange once a frame for the clue, red for dead ends. The case board replaces the cork; Amazon’s card is Amazon’s own reversed logo file with no caption; the record card is new (the series’ proof of who holds a name). Objects: Fluent 3D emoji (MIT) and one Storyset illustration (credit in the description). credits.md lists every file.


### Cold open (beats 1–4) · type it, land on Amazon, “Not a glitch.”, the record

#### `w50v2-Hook` · 02 · Type it. Press Enter.

- **Beat:** 1–2 · **Time:** 0:00.0–0:07.2 (7.2 s)
- **The one idea:** Type relentless.com and you land on Amazon.
- **Motion:** The address types itself; the Enter key presses on “Press enter”; the thread draws through one hop; Amazon’s card lands, whole. Slow push-in.
- **Voice:** intrigued, softly → quietly amused · “Type relentless dot com… Press enter. You’re on Amazon.”
- **Sound:** Keyboard taps; one soft ping on arrival.
- **Open loop:** Why would a strange word lead to Amazon?
- **Note:** Echoes the thumbnail. Amazon: the reversed logo on its dark card, no “amazon” type next to it.

#### `w50v2-Glitch` · 03 · Not a glitch.

- **Beat:** 3 (first third) · **Time:** 0:07.2–0:10.2 (3.0 s)
- **The one idea:** A fake-out: it looks broken for a moment, then it isn’t.
- **Motion:** Match cut from the Hook: the bar tears for 3 frames (three slices pushed sideways), Amazon’s card dims; “Not a glitch.” stamps on, still; “Not a hack, either.” fades up.
- **Voice:** matter-of-fact · “Not a glitch. Not a hack.”
- **Sound:** 3 frames of static, then dead air under the stamp.
- **Open loop:** Then what is it?
- **Note:** Casual beat, chapter 0 (Leo’s idea from the review). The tear is a one-frame cut, not a transition: no whoosh.

#### `w50v2-OnPurpose` · 03b · On purpose.

- **Beat:** 3 (rest) · **Time:** 0:10.2–0:15.7 (5.5 s)
- **The one idea:** Somebody owns this on purpose: here is the record.
- **Motion:** The tear heals into a registry record; the thread draws to Amazon’s card; “STILL POINTING THERE · DEC 2026” ticks on; “On purpose.” lands on the words.
- **Voice:** matter-of-fact · “Somebody set that up on purpose… and kept it running for decades.”
- **Sound:** A paper slide for the record.
- **Open loop:** Why keep a name you never used?
- **Note:** ⚠️ “kept it running for decades”: the registration (1994-09-25) is on record, the redirect’s start isn’t. The frame dates only the registration (script-deltas.md D-7). The record card introduces the device the twist pays off.

#### `w50v2-SeriesTitle` · 04 · Where Does It Go?

- **Beat:** 4 · **Time:** 0:15.7–0:24.6 (8.9 s)
- **The one idea:** This is a series: one case file open, three face down.
- **Motion:** Title rises; the thread ties under it; the case files land on the board strip one by one, relentless.com first.
- **Voice:** warm, curious · “We follow domains for a living…”
- **Sound:** One pin per card, soft.
- **Open loop:** What are the three face-down cards? (the series’ open loop)


### Chapter 1 · The name that almost was (beats 5–10) · Alt frames sit beside the frame they would replace

#### `w50v2-Ch1` · 05 · Chapter 1

- **Beat:** card before 5 · **Time:** 0:24.6–0:25.8 (1.2 s)
- **The one idea:** Chapter 1: the name that almost was.
- **Motion:** The thread ties off at the knot; the title fades up; a faint “1994” sits behind, in medium blue at 10 %.
- **Voice:** — (1.2 s breath on the bed)
- **Sound:** The bed only.
- **Open loop:** —
- **Note:** Leo: chapter cards carry a faint object tied to the chapter.

#### `w50v2-Garage` · 06 · 1994: Cadabra

- **Beat:** 5 · **Time:** 0:25.8–0:32.2 (6.4 s)
- **The one idea:** 1994: Amazon started as “Cadabra”.
- **Motion:** Dissolve navy → paper. The 1994 computer (Storyset, recoloured to medium blue) sits on the desk; “Cadabra” types onto its screen; the caption lands.
- **Voice:** storytelling, slow · “In 1994, Amazon wasn’t called Amazon. It was called Cadabra… as in, abracadabra.”
- **Sound:** A paper turn; a CRT hum under the typing.
- **Open loop:** Why change a name like that?
- **Note:** No people in the illustration (checked).

#### `w50v2-Phone` · 07 · “…cadaver?”

- **Beat:** 6 · **Time:** 0:32.2–0:41.1 (8.9 s)
- **The one idea:** Over the phone, Cadabra sounds like cadaver.
- **Motion:** The phone (Fluent 3D) sits still; “Cadabra.” pops; a beat; “…cadaver?” answers; on the [pause] the coffin drops in, deadpan, and holds.
- **Voice:** lightly amused · “Over the phone, Cadabra sounds a lot like… cadaver.”
- **Sound:** A 1990s line hiss; the joke lands on silence.
- **Open loop:** —
- **Note:** Casual beat, chapter 1. Alt beside it: the same joke in type only.

#### `w50v2-Phone-Alt` · 07 · Alt: type only

- **Beat:** 6 · **Time:** 0:32.2–0:41.1 (8.9 s)
- **The one idea:** The joke, in type: “Cadabra” bleeds into “Cadaver.”
- **Motion:** The ghost “Cadabra.” slides under “Cada·ver.”: the “ver” lands in blue on the pause.
- **Voice:** lightly amused
- **Sound:** Line hiss; silence.
- **Open loop:** —
- **Note:** Alt · Why: if the coffin reads as too much, the type does the joke on its own, and keeps the frame calmer.

#### `w50v2-Shortlist` · 08 · Relentless, registered

- **Beat:** 7 · **Time:** 0:41.1–0:50.1 (9.0 s)
- **The one idea:** He crossed out Cadabra and registered relentless.com.
- **Motion:** The list card slides in (Caveat, the only handwriting, 1994 only); “Cadabra” strikes through; “Relentless” highlights; a short thread draws to the registration card.
- **Voice:** storytelling · “One on his list was Relentless. He registered relentless dot com.”
- **Sound:** A pen scratch on the strike.
- **Open loop:** —
- **Note:** No hand, no pen, no notepad lines (Leo). Date from Verisign RDAP.

#### `w50v2-Chosen` · 09 · Never let go

- **Beat:** 8 · **Time:** 0:50.1–0:55.7 (5.6 s)
- **The one idea:** He chose Amazon, but kept relentless.com.
- **Motion:** Dissolve to the case board: Amazon’s card pins first; the string draws to relentless.com, which pins with its teal edge (kept).
- **Voice:** thoughtful · “He chose Amazon instead. But he never let the other name go.”
- **Sound:** Two pins.
- **Open loop:** Why keep it?
- **Note:** Was cork (Leo: “doesn’t understand the cork”).

#### `w50v2-Door` · 10 · The shop is over there

- **Beat:** 9 · **Time:** 0:55.7–1:07.2 (11.5 s)
- **The one idea:** A redirect is a note on the name: “the shop is over there”.
- **Motion:** “30+ YEARS LATER” ticks on; the note swings down on its string from the address bar; the arrow points along the thread as it draws to Amazon (one hop; codes wait for the Checker).
- **Voice:** warm · “…still points to Amazon, through a redirect… a note on the door that says, the shop is over there.”
- **Sound:** Paper flutter as the note lands.
- **Open loop:** —
- **Note:** No door (Leo). Alt beside it: a forwarding label.

#### `w50v2-Door-Alt` · 10 · Alt: forwarding order

- **Beat:** 9 · **Time:** 0:55.7–1:07.2 (11.5 s)
- **The one idea:** A redirect is a forwarding order: old address, new address.
- **Motion:** The label slides on; OLD fills, then NEW; the thread draws to Amazon.
- **Voice:** warm
- **Sound:** Paper slide.
- **Open loop:** —
- **Note:** Alt · Why: “a note on the door” without any door; the post office is a picture everyone already has for forwarding.

#### `w50v2-FaceDown` · 11 · Not the only one

- **Beat:** 10 · **Time:** 1:07.2–1:11.1 (3.9 s)
- **The one idea:** There are more names like this, face down.
- **Motion:** Two strings draw from relentless.com to two navy face-down cards; the magnifying glass (Fluent 3D) drifts in over the second.
- **Voice:** intrigued, lowering voice · “And relentless wasn’t the only name he kept.”
- **Sound:** Two pins.
- **Open loop:** What’s on the face-down cards? (closes at 13)
- **Note:** Was too empty (Leo). The lens says “we’re investigating”, once.


### Chapter 2 · The other names (beats 11–16) · the twist: WhoPaid → Twist

#### `w50v2-Ch2` · 12 · Chapter 2

- **Beat:** card before 11 · **Time:** 1:11.1–1:12.3 (1.2 s)
- **The one idea:** Chapter 2: the other names.
- **Motion:** As every chapter card; faint outlines of index cards float behind.
- **Voice:** — (1.2 s breath)
- **Sound:** The bed only.
- **Open loop:** —

#### `w50v2-Flip` · 13 · They land on Amazon too

- **Beat:** 11 · **Time:** 1:12.3–1:20.0 (7.7 s)
- **The one idea:** awake.com and browse.com also land on Amazon.
- **Motion:** Card flip: the two face-down cards turn over (awake.com, browse.com); two threads draw to Amazon’s card; the trace stamp.
- **Voice:** curious · “Awake dot com. Browse dot com. Two more early names… and they land on Amazon too.”
- **Sound:** One card flip; two pings.
- **Open loop:** Same as relentless?
- **Note:** Pays off FaceDown.

#### `w50v2-TagReveal` · 14 · There’s a tag

- **Beat:** 12 · **Time:** 1:20.0–1:29.7 (9.7 s)
- **The one idea:** The landing address ends in a tag.
- **Motion:** Push-in on the long address; the tag underlines itself a beat before the voice says it; the lens drops down and the tag lights up in Amazon orange inside it.
- **Voice:** slow, suspicious · “But look at the address they land on. There’s a tag at the end… awake dot com, dash twenty.”
- **Sound:** None: the pause is the sound.
- **Open loop:** What’s a tag doing there?
- **Note:** Orange: once (the tag in the lens).

#### `w50v2-Coin` · 15 · A tag means a commission

- **Beat:** 13 · **Time:** 1:29.7–1:38.3 (8.6 s)
- **The one idea:** A tag is how a website earns a cut of a sale.
- **Motion:** A website card’s link draws to Amazon; the coin (Fluent 3D) rides the light-blue string back to the website.
- **Voice:** matter-of-fact · “That’s an Amazon affiliate tag. It’s the code a website uses to earn a commission on what you buy.”
- **Sound:** One coin clink.
- **Open loop:** So who earns from awake.com?
- **Note:** Was empty with a dotted line (Leo). ⚠️ “affiliate tag” is common usage; Amazon calls the value an Associate ID / tracking ID (D-9).

#### `w50v2-WhoPaid` · 16 · So who gets paid?

- **Beat:** 14 (setup) · **Time:** 1:38.3–1:44.0 (5.7 s)
- **The one idea:** Two tags: so whose names are these now?
- **Motion:** Both landing addresses, tags lit white; two threads run into an empty “THESE NAMES BELONG TO” card; the “?” pulses once.
- **Voice:** dry, knowing · “Amazon doesn’t need to pay itself a commission… So whose names are these now?”
- **Sound:** None.
- **Open loop:** Who? (closes in the next frame)
- **Note:** The first glance says: someone else has these names and is cashing in. That is what the twist flips. (Was “So who gets paid?”: Check 2’s viewer felt cheated when it ended in “not public”.)

#### `w50v2-Twist` · 16b · They never left

- **Beat:** 14 (twist) · **Time:** 1:44.0–1:57.3 (13.3 s)
- **The one idea:** The twist: the names never left Amazon.
- **Motion:** Card flip: the “belong to” card turns over into the registry record for awake.com; a thread draws from HELD BY to Amazon’s card; browse.com’s note slides in (same day, same registrar, owner hidden); “They never left.” lands; “Then why the tag? We don’t know.” last.
- **Voice:** flat, surprised → slow · “We looked up awake dot com. Amazon owns it… These names never left. So why is there a tag on Amazon’s own redirect? We don’t know.”
- **Sound:** The one card-flip sound in the film.
- **Open loop:** Why tag your own door? (left open, honestly)
- **Note:** ⚠️ New beat-14 line for Leo (script-deltas.md D-1). browse.com’s owner is redacted, so the frame never says Amazon owns it.

#### `w50v2-Bookmall` · 17 · bookmall.com: nowhere

- **Beat:** 15 · **Time:** 1:57.3–2:05.0 (7.7 s)
- **The one idea:** A third early name now leads nowhere.
- **Motion:** bookmall.com (“an early name too · 1994”); the thread draws and ends on a red dot; the error card lands; a beat later the cactus (Fluent 3D) pops up beside it and holds.
- **Voice:** softly · “And a third early name, bookmall dot com, now goes nowhere. It ends on an error page.”
- **Sound:** A dry wind, one second (the tumbleweed moment).
- **Open loop:** —
- **Note:** Casual beat, chapter 2. Trace: a privacy (certificate) error before the 404 (F/T-2).

#### `w50v2-LetGo` · 18 · Let go. Still working.

- **Beat:** 16 · **Time:** 2:05.0–2:15.2 (10.2 s)
- **The one idea:** A name you let go keeps working, for someone else.
- **Motion:** Two generic cards: the kept one threads home (teal); the grey one threads, in light blue, to “someone else”; “Let go. Now someone else’s.”
- **Voice:** quiet, reflective · “That’s the part nobody thinks about…”
- **Sound:** None.
- **Open loop:** What does Amazon keep, then?
- **Note:** Generic cards, not Amazon’s names (D-2).


### Chapter 3 · What Amazon holds on to (beats 17–22)

#### `w50v2-Ch3` · 19 · Chapter 3

- **Beat:** card before 17 · **Time:** 2:15.2–2:16.4 (1.2 s)
- **The one idea:** Chapter 3: what Amazon holds on to.
- **Motion:** As every chapter card; the three typos float faintly behind.
- **Voice:** — (1.2 s breath)
- **Sound:** The bed only.
- **Open loop:** —

#### `w50v2-Typos` · 20 · Every typo lands home

- **Beat:** 17–18 · **Time:** 2:16.4–2:29.6 (13.2 s)
- **The one idea:** Amazon owns its own typos; each one lands home.
- **Motion:** The three typos type in one after another (playful); their notes land; three threads braid into Amazon’s card.
- **Voice:** curious → playful · “So what does Amazon keep? Its own mistakes. … Every one of them… lands back home.”
- **Sound:** Taps; one ping as the threads meet.
- **Open loop:** Is there a typo Amazon missed?
- **Note:** Casual beat, chapter 3 (the playful typo run).

#### `w50v2-MissingO` · 21 · The missing o

- **Beat:** 19 (first part) · **Time:** 2:29.6–2:40.3 (10.7 s)
- **The one idea:** amazon.cm is a typo of .com, not of Amazon.
- **Motion:** Push-in on “amazon.c m”; the gap is visible before the voice names it; the “o” floats up out of it in Amazon orange.
- **Voice:** intrigued, slow · “Amazon dot C-M. That’s not a typo of Amazon. It’s a typo of dot com, with the O left out…”
- **Sound:** None.
- **Open loop:** Where is .cm?
- **Note:** Orange: once (the o).

#### `w50v2-Cameroon` · 22 · .cm is Cameroon

- **Beat:** 19 (end) · **Time:** 2:40.3–2:44.5 (4.2 s)
- **The one idea:** .cm is Cameroon’s country ending.
- **Motion:** Map zoom from the “o” into Cameroon: relief, the border draws in white, Douala and Yaoundé (capital) pop on; the Africa locator lands last with its box.
- **Voice:** intrigued · “Dot C-M is the country ending for Cameroon.”
- **Sound:** None.
- **Open loop:** Who uses that slip?
- **Note:** Richer, as Leo asked: Natural Earth shaded relief, rivers, borders, the two main cities (positions from Natural Earth populated places), a locator.

#### `w50v2-Trap2018` · 23 · 2018: the clipping

- **Beat:** 20 · **Time:** 2:44.5–2:57.3 (12.8 s)
- **The one idea:** In 2018, more than 1,000 lookalike .cm domains waited for that slip.
- **Motion:** One calm object: the clipping slides up; the small Illustration warning tucks in behind it; nothing flashes.
- **Voice:** serious, low · “In 2018, a security researcher found more than a thousand dot C-M domains… got bombarded with malware alerts instead.” (D-4)
- **Sound:** One low tone.
- **Open loop:** Does it still happen?
- **Note:** Replaces the 40-cell grid (Leo: spammy). Brands as plain text; no real lookalike shown; source line Krebs. Alt beside it: the warning alone.

#### `w50v2-Trap2018-Alt` · 23 · Alt: the warning alone

- **Beat:** 20 · **Time:** 2:44.5–2:57.3 (12.8 s)
- **The one idea:** The trap, as the victim saw it.
- **Motion:** The warning holds; “Meant for: Walmart, Chase, Costco” lands name by name.
- **Voice:** serious, low
- **Sound:** One low tone.
- **Open loop:** —
- **Note:** Alt · Why: the clipping is calm but second-hand; this shows what a shopper actually met, still one object.

#### `w50v2-Targeted` · 24 · 2024: top three targeted

- **Beat:** 21 · **Time:** 2:57.3–3:04.2 (6.9 s)
- **The one idea:** Amazon is one of the three most targeted brands.
- **Motion:** Three bars grow in turn; Amazon’s, last, in Amazon orange, with its card as the label.
- **Voice:** matter-of-fact · “And in a 2024 study of lookalike domains, Amazon was one of the three most targeted brands.” (D-8)
- **Sound:** None.
- **Open loop:** —
- **Note:** Zscaler’s exact ranking (28.8 / 23.6 / 22.3 %). Was “3rd most impersonated” (not Zscaler’s word). Google and Microsoft as plain text. Orange once.

#### `w50v2-Locks` · 25 · Locked before anyone else

- **Beat:** 22 · **Time:** 3:04.2–3:11.4 (7.2 s)
- **The one idea:** So Amazon locks those names before anyone else can.
- **Motion:** Four kept cards pin in; strings run into one padlock (Fluent 3D), which threads on to Amazon.
- **Voice:** thoughtful · “So Amazon locks those doors… before someone else can hang a fake sign on them.”
- **Sound:** One lock click.
- **Open loop:** —
- **Note:** amazon.cm says only “lands home” (its registrant isn’t public).


### Your names (beats 23–27; RedirHub’s UI only here)

#### `w50v2-YourNames` · 26 · Your names

- **Beat:** 23 · **Time:** 3:11.4–3:24.3 (12.9 s)
- **The one idea:** You have names like these too.
- **Motion:** Back on the case board (your names are evidence too); four demo cards pin in, one per spoken phrase.
- **Voice:** warm, turning to the viewer · “You’re not Amazon. But you probably have names like these…”
- **Sound:** Four soft pins.
- **Open loop:** Where do yours go?
- **Note:** Demo domains re-checked unregistered (Dec 4).

#### `w50v2-WhereTo` · 27 · Where does it take them?

- **Beat:** 24 · **Time:** 3:24.3–3:32.4 (8.1 s)
- **The one idea:** A name someone types can land in three places.
- **Motion:** mybarnd.com types; the thread forks three ways: home (teal), an error page (red), someone else’s (light blue).
- **Voice:** thoughtful · “Each one gets typed, by someone, at some point. The question is where it takes them.”
- **Sound:** Taps.
- **Open loop:** Which one is yours?
- **Note:** Was empty with a dotted line (Leo).

#### `w50v2-Home301` · 28 · Each one pointing home

- **Beat:** 25 · **Time:** 3:32.4–3:39.6 (7.2 s)
- **The one idea:** Point every name home with a 301 and HTTPS.
- **Motion:** Four kept cards thread into your website; the padlock (Fluent 3D) lands on it on “padlock”; the 301 chip last.
- **Voice:** friendly, clear · “Keep each one pointing home, with a permanent redirect, a 301… and the padlock showing.”
- **Sound:** One ping.
- **Open loop:** —
- **Note:** F-7 still open (301 advice vs Amazon’s 302).

#### `w50v2-Checker` · 29 · The free Redirect Checker

- **Beat:** 26 · **Time:** 3:39.6–3:51.6 (12.0 s)
- **The one idea:** Check any domain yourself, free.
- **Motion:** The Checker card rises; relentless.com types in; the three hops fill row by row; the lens settles beside it.
- **Voice:** reassuring · “…You can check any domain in our free Redirect Checker, the same one we used for this video.”
- **Sound:** Taps.
- **Open loop:** —
- **Note:** RedirHub UI (allowed here). Capture the live tool at build time (P-2).

#### `w50v2-Dashboard` · 30 · Which names people type

- **Beat:** 27 · **Time:** 3:51.6–4:04.5 (12.9 s)
- **The one idea:** RedirHub shows which old names people still type.
- **Motion:** White room; the analytics card rises; the bars grow; the caption lands.
- **Voice:** warm, confident · “And if you hold dozens of names like Amazon does, RedirHub points them all home…”
- **Sound:** None.
- **Open loop:** —
- **Note:** Demo rows, labelled EXAMPLE. Still the weakest window (R-1).


### Epilogue and sign-off (beats 28–32, then the 20 s end-screen hold)

#### `w50v2-Epilogue` · 31 · Epilogue

- **Beat:** card before 28 · **Time:** 4:04.5–4:05.7 (1.2 s)
- **The one idea:** Epilogue: one extra letter.
- **Motion:** As every chapter card; a huge faint “e” behind.
- **Voice:** — (1.2 s breath)
- **Sound:** The bed only.
- **Open loop:** —

#### `w50v2-ExtraE` · 32 · Nothing. (crickets)

- **Beat:** 28–29 · **Time:** 4:05.7–4:16.0 (10.3 s)
- **The one idea:** relentless with an extra e doesn’t exist.
- **Motion:** The address types with the extra e (orange); Enter; the thread runs out and fades; the bar shrugs (dips 8 px and settles); the cricket (Fluent 3D) hops in.
- **Voice:** lightly → deadpan · “We typed relentless with an extra E… Nothing. That domain doesn’t exist.”
- **Sound:** The bed drops out; crickets for about a second.
- **Open loop:** Why didn’t Amazon guard this one?
- **Note:** Casual beat, epilogue (Leo’s crickets idea). Orange: once (the e).

#### `w50v2-Guards` · 33 · Guarded. Not guarded.

- **Beat:** 30 (first half) · **Time:** 4:16.0–4:22.1 (6.1 s)
- **The one idea:** Amazon guards typos of the name it chose, not the one it almost had.
- **Motion:** Match cut onto the case board: the three typo cards pin in (teal edges); on the right, under “typos of the name it almost had”, an empty outline: relenteless.com, “nobody holds it”.
- **Voice:** warm, slow · “Amazon guards the typos of the name it chose. Not the name it almost had…”
- **Sound:** Three pins; none for the empty one.
- **Open loop:** —
- **Note:** Solid outline, not dashed (Leo: no dotted lines).

#### `w50v2-StillAddress` · 34 · Still the address

- **Beat:** 30 (second half) · **Time:** 4:22.1–4:28.3 (6.2 s)
- **The one idea:** Relentless never became the name, but it’s still the address.
- **Motion:** Pull back across the whole case board: every card from the film dims; relentless.com stays lit and threads to Amazon one last time.
- **Voice:** warm, slow · “Relentless never became the name. But it’s still the address.”
- **Sound:** One ping.
- **Open loop:** —
- **Note:** The board as the film’s memory: a producer’s payoff.

#### `w50v2-SignOff` · 35 · Sign-off + end-screen hold

- **Beat:** 31–32 · **Time:** 4:28.3–5:00.3 (32.0 s)
- **The one idea:** Where Does It Go? Which domain next?
- **Motion:** The title holds; the ask fades up; RedirHub’s logo (small, its only appearance) and the not-affiliated line; the right half stays clear for end-screen elements for 20 s.
- **Voice:** warm → friendly · “This was Where Does It Go… Which one should we follow next? Tell us in the comments.”
- **Sound:** The bed resolves.
- **Open loop:** Which domain next?
- **Note:** Locked-rule exception X-2: no CTA card.


### The system behind every frame (v2): rooms, colour, type, motion, sound and voice

#### `w50v2-System` · System v2

- **Note:** Rooms (navy, case board, paper, white), type, and the motion grammar with the one-frame tear allowed only for the Glitch fake-out.

#### `w50v2-Sound` · Sound v2

- **Note:** Cues only on story beats, ≤ 6 per 30 s; the casual beats each get one restrained sound (line hiss, dry wind, crickets). No whooshes.


---

# Pass 3 · W50 v3 (Leo's picks, 2026-12-08) · canvas page "W50 v3"

Inter only; light and charcoal rooms lead; navy only for traces; paper only for 1994; 1-3 words a frame; one soft-3D
object language built from scratch. Times come from the recorded voice (blocked: open-questions.md V-1).

### Cold open (beats 1-4) · the bar→card layout 1 of 3

- **`w50v3-Hook`** · beat 1-2 · navy · Type relentless.com and you land on Amazon. · *Motion:* The domain types itself; on "Press enter" the thread draws (ease-out, 500 ms); Amazon's card rises 12 px and settles; 3 % push-in throughout. · *Sound/wink:* Key taps; one soft ping on arrival. · *Note:* Echoes the thumbnail.
- **`w50v3-Glitch`** · beat 3 (first) · charcoal · It looks broken for a moment. It isn't. · *Motion:* Three frames of tear (60 fps), then the words land, still. · *Sound/wink:* 3 frames of static, then dead air. · *Note:* The only tear in the film.
- **`w50v3-Since`** · beat 3 (rest) · warm · Someone has held this name since 1994. · *Motion:* The record card rises; rows fill top to bottom (250 ms each); "Since 1994." lands on "since". · *Sound/wink:* A paper slide. · *Note:* Never says the redirect is from 1994 (registration only, RDAP).
- **`w50v3-SeriesTitle`** · beat 4 · charcoal · A series: one case open, three face down. · *Motion:* Title in; the cards slide onto the shelf one by one; slow push. · *Sound/wink:* Three soft taps. · *Note:* Open loop for the series.

### Chapter 1 · The name that almost was (beats 5-10) · D1 name tag, D3 dictionary, F2 then and now, A1 paper plane

- **`w50v3-Ch1`** · beat card · charcoal · Chapter 1. · *Motion:* Thread ties at the knot; title fades up 12 px. · *Sound/wink:* Bed only, 1.2 s. · *Note:* Faint name tag behind.
- **`w50v3-Cadabra`** · beat 5 · paper · 1994: the company was "Cadabra". · *Motion:* The name tag is pressed onto the 1994 computer (scale 0.98→1, 300 ms); the name writes in. · *Sound/wink:* A sticker press. · *Note:* Storyset computer, no people.
- **`w50v3-Cadaver`** · beat 6 · paper · Over the phone, it sounds like "cadaver". · *Motion:* On "cadaver" the scribble draws over the name, fast and messy (the wink). · *Sound/wink:* WINK: the scribble gets aggressive; a pen scratch timed to it. · *Note:* Coffin dropped (Leo): the tag carries the joke.
- **`w50v3-Dictionary`** · beat 7 (2-3 s insert) · paper · Relentless: "not stopping". · *Motion:* Push in on the entry; the Sand highlight wipes left to right. · *Sound/wink:* WINK (sound only): the highlighter squeaks. · *Note:* Book recoloured: Sage cover, no purple.
- **`w50v3-Relentless`** · beat 7 · paper · He registered relentless.com. · *Motion:* Cadabra strikes through; "Relentless" writes in; the registration card slides in from the right. · *Sound/wink:* A pen stroke. · *Note:* Sep 25, 1994 (RDAP).
- **`w50v3-Chose`** · beat 8 · paper · He chose Amazon instead. · *Motion:* Relentless strikes through; "Amazon" writes in. · *Sound/wink:* A pen stroke.
- **`w50v3-ThenNow`** · beat 8-9 · warm · Same address, 1994 and 2026. · *Motion:* The 1994 photo drops in; the 2026 photo follows and develops slowly from grey (the wink). · *Sound/wink:* WINK: the 2026 photo takes its time developing. · *Note:* "registered", never "redirecting since".
- **`w50v3-Plane`** · beat 9 · warm · A redirect: "the shop is over there". · *Motion:* The paper plane flies the path to Amazon's card (ease-out, no spin); the card alone, no bar. · *Sound/wink:* A paper flutter. · *Note:* A1, kept: it reads more simply than the thread here, and varies the layout.
- **`w50v3-FaceDown`** · beat 10 · charcoal · He kept more names. · *Motion:* Two face-down cards slide in; the magnifier drifts over the second. · *Sound/wink:* None. · *Note:* Open loop; closes at Flip.

### Chapter 2 · The other names (beats 11-16) · C1 swing tag, C2 receipt · the twist · layout 2 of 3

- **`w50v3-Ch2`** · beat card · charcoal · Chapter 2. · *Motion:* As every chapter card. · *Sound/wink:* Bed only. · *Note:* Faint swing tag behind.
- **`w50v3-Flip`** · beat 11 · navy · awake.com and browse.com land on Amazon too. · *Motion:* The two bars type in; two threads draw to the card. · *Sound/wink:* Two pings. · *Note:* Layout 2 of 3.
- **`w50v3-SwingTag`** · beat 12 · warm · There's a tag at the end of the address. · *Motion:* The string drops from the address; the tag swings in, spins once, settles (the wink). · *Sound/wink:* WINK: one spin, then still. · *Note:* Tag exactly as in the landing address: awake.com-20. Orange once.
- **`w50v3-Receipt`** · beat 13 · mist · A tag earns a website a cut. · *Motion:* The receipt prints line by line; the tag line highlights; it keeps printing a little too long (the wink). · *Sound/wink:* WINK: the printer runs on, then stops. · *Note:* Shared-element morph from the swing tag into the receipt's tag line.
- **`w50v3-Collecting`** · beat 14 "So who's collecting?" · charcoal · So who is collecting? · *Motion:* The tag swings beside an empty "PAID TO" card; "Who?" lands. · *Sound/wink:* None. · *Note:* Set-up of the twist.
- **`w50v3-Holder`** · beat 14 "We looked up… Amazon." · warm · The holder is Amazon. · *Motion:* The record card fills; on "Amazon" the thread draws from HELD BY to Amazon's card. · *Sound/wink:* One card flip. · *Note:* RDAP Dec 8: awake.com held by Amazon Technologies, Inc.
- **`w50v3-OwnDoor`** · beat 14 "…on Amazon's own door" · charcoal · The tag hangs on Amazon's own door. · *Motion:* The tag swings from Amazon's card; "Why?" fades up on "we couldn't find out". · *Sound/wink:* A soft tick of the tag. · *Note:* No guess why.
- **`w50v3-Bookmall`** · beat 15 · charcoal · bookmall.com goes nowhere. · *Motion:* The thread draws, stops on a red dot; the error card; the cactus pops up a beat later. · *Sound/wink:* A dry breeze, 1 s.
- **`w50v3-PickUp`** · beat 16 · mist · A name let go can be picked up. · *Motion:* The tag lifts off the floor (rise 12 px), its shadow stays. · *Sound/wink:* None. · *Note:* Generic, not Amazon's names.

### Chapter 3 · What Amazon holds on to (beats 17-22) · H1 funnel (layout 3 of 3), A2 stamp

- **`w50v3-Ch3`** · beat card · charcoal · Chapter 3. · *Motion:* As every chapter card. · *Sound/wink:* Bed only. · *Note:* Faint funnel behind.
- **`w50v3-Funnel`** · beat 17-18 · warm · Every typo of Amazon lands home. · *Motion:* The typos drop into the funnel one by one; one bounces off the rim and tries again (the wink); one clean address comes out and threads to Amazon. · *Sound/wink:* WINK: the bounce. · *Note:* Layout 3 of 3.
- **`w50v3-MissingO`** · beat 19 (first) · charcoal · amazon.cm is .com with the o left out. · *Motion:* The gap is visible before it's spoken; the o floats out, orange. · *Sound/wink:* None. · *Note:* Orange once.
- **`w50v3-Stamps`** · beat 19 "…country ending" · mist · .cm is Cameroon's country ending. · *Motion:* The stamp sheet slides in; the .cm stamp is postmarked exactly on "Cameroon" (the wink). · *Sound/wink:* WINK: the postmark thunk on the word. · *Note:* Our own stamp designs; no real postal marks or emblems.
- **`w50v3-Map`** · beat 19 (end) · navy · Cameroon, on the map. · *Motion:* Match cut from the stamp into the map; the border draws; Douala and Yaoundé pop on. · *Sound/wink:* None. · *Note:* Natural Earth (public domain).
- **`w50v3-Clipping`** · beat 20 · warm · 2018: 1,000+ lookalike .cm domains. · *Motion:* The clipping slides up; the Illustration warning tucks in behind. · *Sound/wink:* One low tone. · *Note:* Krebs 2018: one researcher; "malware alerts".
- **`w50v3-Targeted`** · beat 21 · charcoal · Amazon is among the top three targeted. · *Motion:* Three bars grow in turn (400 ms each); Amazon's last, orange. · *Sound/wink:* None. · *Note:* Zscaler 2024: "top three targeted".
- **`w50v3-Locks`** · beat 22 · mist · So Amazon locks those names. · *Motion:* Four kept cards pin in; the padlock drops and clicks. · *Sound/wink:* One lock click. · *Note:* amazon.cm only "lands home" (holder not public).

### Your names (beats 23-27, 35 s or less) · E5 mystery boxes, B3 taxi · RedirHub only in beat 27

- **`w50v3-Boxes`** · beat 23 · warm · You have names like these. · *Motion:* Four boxes slide in, one per phrase; one opens a crack: only a cobweb (the wink). · *Sound/wink:* WINK: the cobweb box. · *Note:* Beats 23-27: 35 s or less.
- **`w50v3-Taxi`** · beat 24 · mist · Where does a typed name take people? · *Motion:* The cab drives the route; at the junction the route bends the wrong way; "Recalculating…" pops (the wink). · *Sound/wink:* WINK: "Recalculating…". · *Note:* A box opens into the trip (morph).
- **`w50v3-Home301`** · beat 25 · warm · Point each one home with a 301. · *Motion:* Four threads draw into "your site"; the 301 chip lands; the padlock settles. · *Sound/wink:* One ping. · *Note:* Amazon's own chain shows its real 302 (Checker).
- **`w50v3-Checker`** · beat 26 · mist · Check any domain yourself. · *Motion:* The checker card rises; relentless.com types; the three hops fill. · *Sound/wink:* Taps. · *Note:* The real tool, unbranded on screen.
- **`w50v3-Dashboard`** · beat 27 · white · RedirHub shows which names people still type. · *Motion:* The analytics card rises; bars grow. · *Sound/wink:* None. · *Note:* RedirHub's only appearance before the sign-off; colour logo file in the header.

### Epilogue and sign-off (beats 28-32, then the 20 s hold) · E6 late buzzer, F2 callback

- **`w50v3-Epilogue`** · beat card · charcoal · Epilogue. · *Motion:* As every chapter card. · *Sound/wink:* Bed only.
- **`w50v3-ExtraE`** · beat 28-29 · charcoal · relenteless.com doesn't exist. · *Motion:* The extra e types (orange); Enter; nothing; one beat of silence; then the red X presses itself, late (the wink). · *Sound/wink:* WINK: the buzzer, one beat late. · *Note:* Orange once.
- **`w50v3-Callback`** · beat 30 · warm · Never the name. Still the address. · *Motion:* The two photos from beat 8 return and settle side by side. · *Sound/wink:* None. · *Note:* F2 callback.
- **`w50v3-SignOff`** · beat 31-32 + 20 s hold · charcoal · Where Does It Go? Which domain next? · *Motion:* Title holds; ask fades up; right half clear for end-screen elements. · *Sound/wink:* The bed resolves. · *Note:* RedirHub logo file (white on charcoal) checked in the render; disclaimer.
