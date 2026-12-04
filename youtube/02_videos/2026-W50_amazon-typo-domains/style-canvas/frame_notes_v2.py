#!/usr/bin/env python3
"""W50 v2 frame notes (pass 2, Leo's review of 2026-12-04): one entry per board. Feeds the canvas stickies of page
w50v2 and the pass-2 section of keyframes.md, so both say the same. Pass 1 (frame_notes.py, page w50) is untouched.

    python3 frame_notes_v2.py <live canvas.json> <out canvas.json>   # adds page w50v2, its boards and notes
    python3 frame_notes_v2.py --md                                   # the pass-2 frame section of keyframes.md
    python3 frame_notes_v2.py --times

Times: script v2.1 at 140 words a minute (frame_notes.BEATS), with beat 14 at its proposed v2 length (~19 s, the
twist, script-deltas.md D-1) and everything after it shifted. Chapter cards are 1.2 s breaths; the sign-off holds 20 s.
"""
import json, sys
from frame_notes import BEATS as B1, CARD, HOLD, mmss

PAGE = {'id': 'w50v2', 'name': 'W50 v2 · relentless.com'}

# beat lengths from pass 1; beat 14 becomes the two-frame twist (~19 s)
LEN = {b: l for b, (_, l) in B1.items()}
LEN[14] = 19.0
BEATS, t = {}, 0.0
for b in sorted(LEN):
    BEATS[b] = (round(t, 1), LEN[b])
    t += LEN[b]

ROWS = [
    ('w50v2rowW', 'W50 v2 · the series kit: navy, white, one blue thread; the case board replaces the cork; Amazon’s own reversed logo', ['w50v2-World']),
    ('w50v2rowA', 'Cold open (beats 1–4) · type it, land on Amazon, “Not a glitch.”, the record', ['w50v2-Hook', 'w50v2-Glitch', 'w50v2-OnPurpose', 'w50v2-SeriesTitle']),
    ('w50v2rowB', 'Chapter 1 · The name that almost was (beats 5–10) · Alt frames sit beside the frame they would replace', ['w50v2-Ch1', 'w50v2-Garage', 'w50v2-Phone', 'w50v2-Phone-Alt', 'w50v2-Shortlist', 'w50v2-Chosen', 'w50v2-Door', 'w50v2-Door-Alt', 'w50v2-FaceDown']),
    ('w50v2rowC', 'Chapter 2 · The other names (beats 11–16) · the twist: WhoPaid → Twist', ['w50v2-Ch2', 'w50v2-Flip', 'w50v2-TagReveal', 'w50v2-Coin', 'w50v2-WhoPaid', 'w50v2-Twist', 'w50v2-Bookmall', 'w50v2-LetGo']),
    ('w50v2rowD', 'Chapter 3 · What Amazon holds on to (beats 17–22)', ['w50v2-Ch3', 'w50v2-Typos', 'w50v2-MissingO', 'w50v2-Cameroon', 'w50v2-Trap2018', 'w50v2-Trap2018-Alt', 'w50v2-Targeted', 'w50v2-Locks']),
    ('w50v2rowE', 'Your names (beats 23–27; RedirHub’s UI only here)', ['w50v2-YourNames', 'w50v2-WhereTo', 'w50v2-Home301', 'w50v2-Checker', 'w50v2-Dashboard']),
    ('w50v2rowF', 'Epilogue and sign-off (beats 28–32, then the 20 s end-screen hold)', ['w50v2-Epilogue', 'w50v2-ExtraE', 'w50v2-Guards', 'w50v2-StillAddress', 'w50v2-SignOff']),
    ('w50v2rowS', 'The system behind every frame (v2): rooms, colour, type, motion, sound and voice', ['w50v2-System', 'w50v2-Sound']),
]

SPAN = {
    'w50v2-Hook': [(1, 0, 1), (2, 0, 1)], 'w50v2-Glitch': [(3, 0, 0.35)], 'w50v2-OnPurpose': [(3, 0.35, 1)], 'w50v2-SeriesTitle': [(4, 0, 1)],
    'w50v2-Ch1': 'card5', 'w50v2-Garage': [(5, 0, 1)], 'w50v2-Phone': [(6, 0, 1)], 'w50v2-Shortlist': [(7, 0, 1)], 'w50v2-Chosen': [(8, 0, 1)],
    'w50v2-Door': [(9, 0, 1)], 'w50v2-FaceDown': [(10, 0, 1)],
    'w50v2-Ch2': 'card11', 'w50v2-Flip': [(11, 0, 1)], 'w50v2-TagReveal': [(12, 0, 1)], 'w50v2-Coin': [(13, 0, 1)],
    'w50v2-WhoPaid': [(14, 0, 0.3)], 'w50v2-Twist': [(14, 0.3, 1)], 'w50v2-Bookmall': [(15, 0, 1)], 'w50v2-LetGo': [(16, 0, 1)],
    'w50v2-Ch3': 'card17', 'w50v2-Typos': [(17, 0, 1), (18, 0, 1)], 'w50v2-MissingO': [(19, 0, 0.72)], 'w50v2-Cameroon': [(19, 0.72, 1)],
    'w50v2-Trap2018': [(20, 0, 1)], 'w50v2-Targeted': [(21, 0, 1)], 'w50v2-Locks': [(22, 0, 1)],
    'w50v2-YourNames': [(23, 0, 1)], 'w50v2-WhereTo': [(24, 0, 1)], 'w50v2-Home301': [(25, 0, 1)], 'w50v2-Checker': [(26, 0, 1)], 'w50v2-Dashboard': [(27, 0, 1)],
    'w50v2-Epilogue': 'card28', 'w50v2-ExtraE': [(28, 0, 1), (29, 0, 1)], 'w50v2-Guards': [(30, 0, 0.5)], 'w50v2-StillAddress': [(30, 0.5, 1)],
    'w50v2-SignOff': [(31, 0, 1), (32, 0, 1)],
}
SPAN['w50v2-Phone-Alt'] = SPAN['w50v2-Phone']
SPAN['w50v2-Door-Alt'] = SPAN['w50v2-Door']
SPAN['w50v2-Trap2018-Alt'] = SPAN['w50v2-Trap2018']
CARDS_BEFORE = {5: 'Ch1', 11: 'Ch2', 17: 'Ch3', 28: 'Epilogue'}


def times():
    shift = lambda b: CARD * sum(1 for n in CARDS_BEFORE if n <= b)
    out = {}
    for f, sp in SPAN.items():
        if isinstance(sp, str):
            b = int(sp[4:])
            s = BEATS[b][0] + shift(b) - CARD
            out[f] = (s, s + CARD)
            continue
        (b0, f0, _), (b1, _, f1) = sp[0], sp[-1]
        out[f] = (BEATS[b0][0] + shift(b0) + BEATS[b0][1] * f0, BEATS[b1][0] + shift(b1) + BEATS[b1][1] * f1)
    s, e = out['w50v2-SignOff']
    out['w50v2-SignOff'] = (s, e + HOLD)
    return out


# name: (title, beats, the one idea, motion, voice (tag · words), sound, open loop, note)
META = {
    'w50v2-World': ('01 · The series kit, v2', '—', '', '', '', '', '',
                    'What every episode reuses, in Leo’s locked colours (prompt §2): the website’s navy, Amazon’s dark card, medium blue for the thread, light blue for small labels, white to rest the eye, paper for 1994 only, teal only for “kept”, Amazon orange once a frame for the clue, red for dead ends. The case board replaces the cork; Amazon’s card is Amazon’s own reversed logo file with no caption; the record card is new (the series’ proof of who holds a name). Objects: Fluent 3D emoji (MIT) and one Storyset illustration (credit in the description). credits.md lists every file.'),
    'w50v2-Hook': ('02 · Type it. Press Enter.', '1–2', 'Type relentless.com and you land on Amazon.',
                   'The address types itself; the Enter key presses on “Press enter”; the thread draws through one hop; Amazon’s card lands, whole. Slow push-in.',
                   'intrigued, softly → quietly amused · “Type relentless dot com… Press enter. You’re on Amazon.”', 'Keyboard taps; one soft ping on arrival.',
                   'Why would a strange word lead to Amazon?', 'Echoes the thumbnail. Amazon: the reversed logo on its dark card, no “amazon” type next to it.'),
    'w50v2-Glitch': ('03 · Not a glitch.', '3 (first third)', 'A fake-out: it looks broken for a moment, then it isn’t.',
                     'Match cut from the Hook: the bar tears for 3 frames (three slices pushed sideways), Amazon’s card dims; “Not a glitch.” stamps on, still; “Not a hack, either.” fades up.',
                     'matter-of-fact · “Not a glitch. Not a hack.”', '3 frames of static, then dead air under the stamp.', 'Then what is it?',
                     'Casual beat, chapter 0 (Leo’s idea from the review). The tear is a one-frame cut, not a transition: no whoosh.'),
    'w50v2-OnPurpose': ('03b · On purpose.', '3 (rest)', 'Somebody owns this on purpose: here is the record.',
                        'The tear heals into a registry record; the thread draws to Amazon’s card; “STILL POINTING THERE · DEC 2026” ticks on; “On purpose.” lands on the words.',
                        'matter-of-fact · “Somebody set that up on purpose… and kept it running for decades.”', 'A paper slide for the record.',
                        'Why keep a name you never used?', '⚠️ “kept it running for decades”: the registration (1994-09-25) is on record, the redirect’s start isn’t. The frame dates only the registration (script-deltas.md D-7). The record card introduces the device the twist pays off.'),
    'w50v2-SeriesTitle': ('04 · Where Does It Go?', '4', 'This is a series: one case file open, three face down.',
                          'Title rises; the thread ties under it; the case files land on the board strip one by one, relentless.com first.',
                          'warm, curious · “We follow domains for a living…”', 'One pin per card, soft.', 'What are the three face-down cards? (the series’ open loop)', ''),
    'w50v2-Ch1': ('05 · Chapter 1', 'card before 5', 'Chapter 1: the name that almost was.',
                  'The thread ties off at the knot; the title fades up; a faint “1994” sits behind, in medium blue at 10 %.', '— (1.2 s breath on the bed)', 'The bed only.', '', 'Leo: chapter cards carry a faint object tied to the chapter.'),
    'w50v2-Garage': ('06 · 1994: Cadabra', '5', '1994: Amazon started as “Cadabra”.',
                     'Dissolve navy → paper. The 1994 computer (Storyset, recoloured to medium blue) sits on the desk; “Cadabra” types onto its screen; the caption lands.',
                     'storytelling, slow · “In 1994, Amazon wasn’t called Amazon. It was called Cadabra… as in, abracadabra.”', 'A paper turn; a CRT hum under the typing.',
                     'Why change a name like that?', 'No people in the illustration (checked).'),
    'w50v2-Phone': ('07 · “…cadaver?”', '6', 'Over the phone, Cadabra sounds like cadaver.',
                    'The phone (Fluent 3D) sits still; “Cadabra.” pops; a beat; “…cadaver?” answers; on the [pause] the coffin drops in, deadpan, and holds.',
                    'lightly amused · “Over the phone, Cadabra sounds a lot like… cadaver.”', 'A 1990s line hiss; the joke lands on silence.', '',
                    'Casual beat, chapter 1. Alt beside it: the same joke in type only.'),
    'w50v2-Phone-Alt': ('07 · Alt: type only', '6', 'The joke, in type: “Cadabra” bleeds into “Cadaver.”',
                        'The ghost “Cadabra.” slides under “Cada·ver.”: the “ver” lands in blue on the pause.',
                        'lightly amused', 'Line hiss; silence.', '', 'Alt · Why: if the coffin reads as too much, the type does the joke on its own, and keeps the frame calmer.'),
    'w50v2-Shortlist': ('08 · Relentless, registered', '7', 'He crossed out Cadabra and registered relentless.com.',
                        'The list card slides in (Caveat, the only handwriting, 1994 only); “Cadabra” strikes through; “Relentless” highlights; a short thread draws to the registration card.',
                        'storytelling · “One on his list was Relentless. He registered relentless dot com.”', 'A pen scratch on the strike.', '', 'No hand, no pen, no notepad lines (Leo). Date from Verisign RDAP.'),
    'w50v2-Chosen': ('09 · Never let go', '8', 'He chose Amazon, but kept relentless.com.',
                     'Dissolve to the case board: Amazon’s card pins first; the string draws to relentless.com, which pins with its teal edge (kept).',
                     'thoughtful · “He chose Amazon instead. But he never let the other name go.”', 'Two pins.', 'Why keep it?', 'Was cork (Leo: “doesn’t understand the cork”).'),
    'w50v2-Door': ('10 · The shop is over there', '9', 'A redirect is a note on the name: “the shop is over there”.',
                   '“30+ YEARS LATER” ticks on; the note swings down on its string from the address bar; the arrow points along the thread as it draws to Amazon (one hop; codes wait for the Checker).',
                   'warm · “…still points to Amazon, through a redirect… a note on the door that says, the shop is over there.”', 'Paper flutter as the note lands.', '',
                   'No door (Leo). Alt beside it: a forwarding label.'),
    'w50v2-Door-Alt': ('10 · Alt: forwarding order', '9', 'A redirect is a forwarding order: old address, new address.',
                       'The label slides on; OLD fills, then NEW; the thread draws to Amazon.', 'warm', 'Paper slide.', '',
                       'Alt · Why: “a note on the door” without any door; the post office is a picture everyone already has for forwarding.'),
    'w50v2-FaceDown': ('11 · Not the only one', '10', 'There are more names like this, face down.',
                       'Two strings draw from relentless.com to two navy face-down cards; the magnifying glass (Fluent 3D) drifts in over the second.',
                       'intrigued, lowering voice · “And relentless wasn’t the only name he kept.”', 'Two pins.', 'What’s on the face-down cards? (closes at 13)', 'Was too empty (Leo). The lens says “we’re investigating”, once.'),
    'w50v2-Ch2': ('12 · Chapter 2', 'card before 11', 'Chapter 2: the other names.',
                  'As every chapter card; faint outlines of index cards float behind.', '— (1.2 s breath)', 'The bed only.', '', ''),
    'w50v2-Flip': ('13 · They land on Amazon too', '11', 'awake.com and browse.com also land on Amazon.',
                   'Card flip: the two face-down cards turn over (awake.com, browse.com); two threads draw to Amazon’s card; the trace stamp.',
                   'curious · “Awake dot com. Browse dot com. Two more early names… and they land on Amazon too.”', 'One card flip; two pings.', 'Same as relentless?', 'Pays off FaceDown.'),
    'w50v2-TagReveal': ('14 · There’s a tag', '12', 'The landing address ends in a tag.',
                        'Push-in on the long address; the tag underlines itself a beat before the voice says it; the lens drops down and the tag lights up in Amazon orange inside it.',
                        'slow, suspicious · “But look at the address they land on. There’s a tag at the end… awake dot com, dash twenty.”', 'None: the pause is the sound.',
                        'What’s a tag doing there?', 'Orange: once (the tag in the lens).'),
    'w50v2-Coin': ('15 · A tag means a commission', '13', 'A tag is how a website earns a cut of a sale.',
                   'A website card’s link draws to Amazon; the coin (Fluent 3D) rides the light-blue string back to the website.',
                   'matter-of-fact · “That’s an Amazon affiliate tag. It’s the code a website uses to earn a commission on what you buy.”', 'One coin clink.',
                   'So who earns from awake.com?', 'Was empty with a dotted line (Leo). ⚠️ “affiliate tag” is common usage; Amazon calls the value an Associate ID / tracking ID (D-9).'),
    'w50v2-WhoPaid': ('16 · So who gets paid?', '14 (setup)', 'Two tags: so whose names are these now?',
                      'Both landing addresses, tags lit white; two threads run into an empty “THESE NAMES BELONG TO” card; the “?” pulses once.',
                      'dry, knowing · “Amazon doesn’t need to pay itself a commission… So whose names are these now?”', 'None.', 'Who? (closes in the next frame)',
                      'The first glance says: someone else has these names and is cashing in. That is what the twist flips. (Was “So who gets paid?”: Check 2’s viewer felt cheated when it ended in “not public”.)'),
    'w50v2-Twist': ('16b · They never left', '14 (twist)', 'The twist: the names never left Amazon.',
                    'Card flip: the “belong to” card turns over into the registry record for awake.com; a thread draws from HELD BY to Amazon’s card; browse.com’s note slides in (same day, same registrar, owner hidden); “They never left.” lands; “Then why the tag? We don’t know.” last.',
                    'flat, surprised → slow · “We looked up awake dot com. Amazon owns it… These names never left. So why is there a tag on Amazon’s own redirect? We don’t know.”',
                    'The one card-flip sound in the film.', 'Why tag your own door? (left open, honestly)',
                    '⚠️ New beat-14 line for Leo (script-deltas.md D-1). browse.com’s owner is redacted, so the frame never says Amazon owns it.'),
    'w50v2-Bookmall': ('17 · bookmall.com: nowhere', '15', 'A third early name now leads nowhere.',
                       'bookmall.com (“an early name too · 1994”); the thread draws and ends on a red dot; the error card lands; a beat later the cactus (Fluent 3D) pops up beside it and holds.',
                       'softly · “And a third early name, bookmall dot com, now goes nowhere. It ends on an error page.”', 'A dry wind, one second (the tumbleweed moment).', '',
                       'Casual beat, chapter 2. Trace: a privacy (certificate) error before the 404 (F/T-2).'),
    'w50v2-LetGo': ('18 · Let go. Still working.', '16', 'A name you let go keeps working, for someone else.',
                    'Two generic cards: the kept one threads home (teal); the grey one threads, in light blue, to “someone else”; “Let go. Now someone else’s.”',
                    'quiet, reflective · “That’s the part nobody thinks about…”', 'None.', 'What does Amazon keep, then?', 'Generic cards, not Amazon’s names (D-2).'),
    'w50v2-Ch3': ('19 · Chapter 3', 'card before 17', 'Chapter 3: what Amazon holds on to.',
                  'As every chapter card; the three typos float faintly behind.', '— (1.2 s breath)', 'The bed only.', '', ''),
    'w50v2-Typos': ('20 · Every typo lands home', '17–18', 'Amazon owns its own typos; each one lands home.',
                    'The three typos type in one after another (playful); their notes land; three threads braid into Amazon’s card.',
                    'curious → playful · “So what does Amazon keep? Its own mistakes. … Every one of them… lands back home.”', 'Taps; one ping as the threads meet.',
                    'Is there a typo Amazon missed?', 'Casual beat, chapter 3 (the playful typo run).'),
    'w50v2-MissingO': ('21 · The missing o', '19 (first part)', 'amazon.cm is a typo of .com, not of Amazon.',
                       'Push-in on “amazon.c m”; the gap is visible before the voice names it; the “o” floats up out of it in Amazon orange.',
                       'intrigued, slow · “Amazon dot C-M. That’s not a typo of Amazon. It’s a typo of dot com, with the O left out…”', 'None.', 'Where is .cm?', 'Orange: once (the o).'),
    'w50v2-Cameroon': ('22 · .cm is Cameroon', '19 (end)', '.cm is Cameroon’s country ending.',
                       'Map zoom from the “o” into Cameroon: relief, the border draws in white, Douala and Yaoundé (capital) pop on; the Africa locator lands last with its box.',
                       'intrigued · “Dot C-M is the country ending for Cameroon.”', 'None.', 'Who uses that slip?',
                       'Richer, as Leo asked: Natural Earth shaded relief, rivers, borders, the two main cities (positions from Natural Earth populated places), a locator.'),
    'w50v2-Trap2018': ('23 · 2018: the clipping', '20', 'In 2018, more than 1,000 lookalike .cm domains waited for that slip.',
                       'One calm object: the clipping slides up; the small Illustration warning tucks in behind it; nothing flashes.',
                       'serious, low · “In 2018, a security researcher found more than a thousand dot C-M domains… got bombarded with malware alerts instead.” (D-4)',
                       'One low tone.', 'Does it still happen?',
                       'Replaces the 40-cell grid (Leo: spammy). Brands as plain text; no real lookalike shown; source line Krebs. Alt beside it: the warning alone.'),
    'w50v2-Trap2018-Alt': ('23 · Alt: the warning alone', '20', 'The trap, as the victim saw it.',
                           'The warning holds; “Meant for: Walmart, Chase, Costco” lands name by name.', 'serious, low', 'One low tone.', '',
                           'Alt · Why: the clipping is calm but second-hand; this shows what a shopper actually met, still one object.'),
    'w50v2-Targeted': ('24 · 2024: top three targeted', '21', 'Amazon is one of the three most targeted brands.',
                       'Three bars grow in turn; Amazon’s, last, in Amazon orange, with its card as the label.',
                       'matter-of-fact · “And in a 2024 study of lookalike domains, Amazon was one of the three most targeted brands.” (D-8)', 'None.', '',
                       'Zscaler’s exact ranking (28.8 / 23.6 / 22.3 %). Was “3rd most impersonated” (not Zscaler’s word). Google and Microsoft as plain text. Orange once.'),
    'w50v2-Locks': ('25 · Locked before anyone else', '22', 'So Amazon locks those names before anyone else can.',
                    'Four kept cards pin in; strings run into one padlock (Fluent 3D), which threads on to Amazon.',
                    'thoughtful · “So Amazon locks those doors… before someone else can hang a fake sign on them.”', 'One lock click.', '',
                    'amazon.cm says only “lands home” (its registrant isn’t public).'),
    'w50v2-YourNames': ('26 · Your names', '23', 'You have names like these too.',
                        'Back on the case board (your names are evidence too); four demo cards pin in, one per spoken phrase.',
                        'warm, turning to the viewer · “You’re not Amazon. But you probably have names like these…”', 'Four soft pins.', 'Where do yours go?', 'Demo domains re-checked unregistered (Dec 4).'),
    'w50v2-WhereTo': ('27 · Where does it take them?', '24', 'A name someone types can land in three places.',
                      'mybarnd.com types; the thread forks three ways: home (teal), an error page (red), someone else’s (light blue).',
                      'thoughtful · “Each one gets typed, by someone, at some point. The question is where it takes them.”', 'Taps.', 'Which one is yours?', 'Was empty with a dotted line (Leo).'),
    'w50v2-Home301': ('28 · Each one pointing home', '25', 'Point every name home with a 301 and HTTPS.',
                      'Four kept cards thread into your website; the padlock (Fluent 3D) lands on it on “padlock”; the 301 chip last.',
                      'friendly, clear · “Keep each one pointing home, with a permanent redirect, a 301… and the padlock showing.”', 'One ping.', '', 'F-7 still open (301 advice vs Amazon’s 302).'),
    'w50v2-Checker': ('29 · The free Redirect Checker', '26', 'Check any domain yourself, free.',
                      'The Checker card rises; relentless.com types in; the three hops fill row by row; the lens settles beside it.',
                      'reassuring · “…You can check any domain in our free Redirect Checker, the same one we used for this video.”', 'Taps.', '', 'RedirHub UI (allowed here). Capture the live tool at build time (P-2).'),
    'w50v2-Dashboard': ('30 · Which names people type', '27', 'RedirHub shows which old names people still type.',
                        'White room; the analytics card rises; the bars grow; the caption lands.',
                        'warm, confident · “And if you hold dozens of names like Amazon does, RedirHub points them all home…”', 'None.', '', 'Demo rows, labelled EXAMPLE. Still the weakest window (R-1).'),
    'w50v2-Epilogue': ('31 · Epilogue', 'card before 28', 'Epilogue: one extra letter.',
                       'As every chapter card; a huge faint “e” behind.', '— (1.2 s breath)', 'The bed only.', '', ''),
    'w50v2-ExtraE': ('32 · Nothing. (crickets)', '28–29', 'relentless with an extra e doesn’t exist.',
                     'The address types with the extra e (orange); Enter; the thread runs out and fades; the bar shrugs (dips 8 px and settles); the cricket (Fluent 3D) hops in.',
                     'lightly → deadpan · “We typed relentless with an extra E… Nothing. That domain doesn’t exist.”', 'The bed drops out; crickets for about a second.',
                     'Why didn’t Amazon guard this one?', 'Casual beat, epilogue (Leo’s crickets idea). Orange: once (the e).'),
    'w50v2-Guards': ('33 · Guarded. Not guarded.', '30 (first half)', 'Amazon guards typos of the name it chose, not the one it almost had.',
                     'Match cut onto the case board: the three typo cards pin in (teal edges); on the right, under “typos of the name it almost had”, an empty outline: relenteless.com, “nobody holds it”.',
                     'warm, slow · “Amazon guards the typos of the name it chose. Not the name it almost had…”', 'Three pins; none for the empty one.', '', 'Solid outline, not dashed (Leo: no dotted lines).'),
    'w50v2-StillAddress': ('34 · Still the address', '30 (second half)', 'Relentless never became the name, but it’s still the address.',
                           'Pull back across the whole case board: every card from the film dims; relentless.com stays lit and threads to Amazon one last time.',
                           'warm, slow · “Relentless never became the name. But it’s still the address.”', 'One ping.', '', 'The board as the film’s memory: a producer’s payoff.'),
    'w50v2-SignOff': ('35 · Sign-off + end-screen hold', '31–32', 'Where Does It Go? Which domain next?',
                      'The title holds; the ask fades up; RedirHub’s logo (small, its only appearance) and the not-affiliated line; the right half stays clear for end-screen elements for 20 s.',
                      'warm → friendly · “This was Where Does It Go… Which one should we follow next? Tell us in the comments.”', 'The bed resolves.', 'Which domain next?', 'Locked-rule exception X-2: no CTA card.'),
    'w50v2-System': ('System v2', '—', '', '', '', '', '', 'Rooms (navy, case board, paper, white), type, and the motion grammar with the one-frame tear allowed only for the Glitch fake-out.'),
    'w50v2-Sound': ('Sound v2', '—', '', '', '', '', '', 'Cues only on story beats, ≤ 6 per 30 s; the casual beats each get one restrained sound (line hiss, dry wind, crickets). No whooshes.'),
}

ALTS = {'w50v2-Phone-Alt', 'w50v2-Door-Alt', 'w50v2-Trap2018-Alt'}


def sticky(name, T):
    t, beats, idea, motion, voice, sound, loop, note = META[name]
    if beats == '—':
        return note
    a, b = T[name]
    lines = [f'Beat {beats} · {mmss(a)}–{mmss(b)} ({b - a:.1f} s)', f'ONE IDEA: {idea}', f'MOTION: {motion}', f'VOICE: {voice}', f'SOUND: {sound}',
             f'OPEN LOOP: {loop or "—"}']
    if note:
        lines.append(f'NOTE: {note}')
    return '\n'.join(lines)


def build(live_path, out_path):
    T = times()
    c = json.load(open(live_path))
    pid = PAGE['id']
    if not any(p['id'] == pid for p in c['pages']):
        c['pages'].append(dict(PAGE))
    c['launch'] = {'page': pid, 'view': 'canvas'}
    for k in [k for k, v in c['boards'].items() if v.get('page') == pid]:
        del c['boards'][k]
    for k in [k for k, v in c['notes'].items() if v.get('page') == pid]:
        del c['notes'][k]
    c['order'] = [o for o in c['order'] if not o.startswith('w50v2-')]
    y = 0
    for rid, text, files in ROWS:
        if rid == 'w50v2rowW':
            c['notes'][rid] = {'kind': 'title1', 'maxW': 5000, 'page': pid, 'text': text, 'w': 240, 'x': 0, 'y': -260}
            c['boards']['w50v2-World.dc.html'] = {'h': 3050, 'page': pid, 'title': META['w50v2-World'][0], 'w': 3600, 'x': 0, 'y': 0}
            c['notes']['w50v2-World-note'] = {'maxH': 900, 'page': pid, 'size': 24, 'text': META['w50v2-World'][7], 'w': 1180, 'x': 3720, 'y': 1300}
            y = 3430
            continue
        bw, bh = (2400, 1400) if rid == 'w50v2rowS' else (1920, 1080)
        c['notes'][rid] = {'kind': 'title1', 'maxW': min(20000, max(3920, (bw + 80) * len(files) - 80)), 'page': pid, 'text': text, 'w': 240, 'x': 0, 'y': y - 260}
        for k, f in enumerate(files):
            c['boards'][f + '.dc.html'] = {'h': bh, 'page': pid, 'title': META[f][0], 'w': bw, 'x': (bw + 80) * k, 'y': y}
            note = {'maxH': 900, 'page': pid, 'size': 24, 'text': sticky(f, T), 'w': 1180, 'x': (bw + 80) * k, 'y': y + bh + 40}
            if f in ALTS:
                note['fill'] = 'teal'
            c['notes'][f + '-note'] = note
        y += bh + 1320
    for _, _, files in ROWS:
        for f in files:
            c['order'].append(f + '.dc.html')
    c['notes']['w50v2about'] = {'fill': 'teal', 'maxH': 1600, 'page': pid, 'size': 40, 'w': 1000, 'x': 4900, 'y': 0, 'text': (
        'W50 v2 · Where Does It Go? #1 · relentless.com · key-frame pass 2 (Leo’s review, Dec 4). Compare with page “W50 · Where Does It Go? #1 · relentless.com” (pass 1, unchanged). '
        'Frames only: no Remotion build, no voice.\n\n'
        'What changed: the website’s navy (no glow), medium blue for the thread, white and paper for rest; the case board replaces the cork; Amazon’s own reversed logo, no “amazon” type; '
        'no hand-drawn props, no dotted lines, no door; the 2018 grid is one calm clipping; a richer map.\n\n'
        'New: the twist (WhoPaid → Twist: the names never left Amazon), a casual beat in every chapter (Glitch, the coffin, the cactus, the crickets), the record card, the whole case board at the end.\n\n'
        'Alt frames (teal notes) sit beside the frame they would replace: Phone, Door, Trap2018. Leo picks.\n\n'
        'Repo: youtube/02_videos/2026-W50_amazon-typo-domains/ (branch yt/w50-keyframes): script-deltas.md (the beat-14 rewrite ⚠️), open-questions.md, fact-check-claude.md, review.md, credits.md.')}
    json.dump(c, open(out_path, 'w'), indent=2, ensure_ascii=False, sort_keys=True)
    open(out_path, 'a').write('\n')


def md():
    T = times()
    out = []
    for rid, text, files in ROWS:
        out.append(f'\n### {text}\n')
        for f in files:
            t, beats, idea, motion, voice, sound, loop, note = META[f]
            out.append(f'#### `{f}` · {t}\n')
            if beats != '—':
                a, b = T[f]
                out.append(f'- **Beat:** {beats} · **Time:** {mmss(a)}–{mmss(b)} ({b - a:.1f} s)')
                out.append(f'- **The one idea:** {idea}')
                out.append(f'- **Motion:** {motion}')
                out.append(f'- **Voice:** {voice}')
                out.append(f'- **Sound:** {sound}')
                out.append(f'- **Open loop:** {loop or "—"}')
            if note:
                out.append(f'- **Note:** {note}')
            out.append('')
    return '\n'.join(out)


if __name__ == '__main__':
    if sys.argv[1:] == ['--md']:
        print(md())
    elif sys.argv[1:] == ['--times']:
        for f, (a, b) in times().items():
            print(f'{f:22s} {mmss(a):>7s} {mmss(b):>7s} {b - a:5.1f}')
    else:
        build(sys.argv[1], sys.argv[2])
