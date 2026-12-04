#!/usr/bin/env python3
"""W50 frame notes: one entry per board. Feeds the canvas stickies and keyframes.md, so both say the same.

    python3 frame_notes.py <live canvas.json> <out canvas.json>   # writes the w50 page, boards and notes
    python3 frame_notes.py --md                                   # prints the frame section of keyframes.md
    python3 frame_notes.py --times                                # prints each frame's time (the retention map's input)

Times: script v2.1 at 140 words a minute, [pause] 0.8 s, a breath between beats (scratch estimate, not a
recording). Each chapter card is a 1.2 s held breath on the bed before its chapter's first line.
"""
import json, sys

PAGE = {'id': 'w50', 'name': 'W50 · Where Does It Go? #1 · relentless.com'}

# beat: (start s, length s), estimated
BEATS = {1: (0, 5.5), 2: (5.5, 1.7), 3: (7.2, 8.5), 4: (15.7, 8.9), 5: (24.6, 6.4), 6: (31.0, 8.9), 7: (39.9, 9.0), 8: (48.9, 5.6),
         9: (54.5, 11.5), 10: (66.0, 3.9), 11: (69.9, 7.7), 12: (77.6, 9.7), 13: (87.3, 8.6), 14: (95.9, 13.2), 15: (109.1, 7.7),
         16: (116.8, 10.2), 17: (127.0, 4.7), 18: (131.7, 8.5), 19: (140.2, 14.9), 20: (155.1, 12.8), 21: (167.9, 6.9), 22: (174.7, 7.2),
         23: (182.0, 12.9), 24: (194.8, 8.1), 25: (203.0, 7.2), 26: (210.2, 12.0), 27: (222.2, 12.9), 28: (235.1, 7.7), 29: (242.8, 2.6),
         30: (245.4, 12.3), 31: (257.7, 6.8), 32: (264.5, 5.2)}
CARD = 1.2      # a chapter card's held breath
HOLD = 20.0     # the end-screen hold on the sign-off

ROWS = [
    ('w50rowW', 'The series world · the address bar, the thread, the corkboard, the trace stamp, chapter and sign-off cards (every episode reuses them)', ['w50-World']),
    ('w50rowA', 'Cold open · type it, press Enter, land on Amazon (beats 1–4)', ['w50-Hook', 'w50-OnPurpose', 'w50-SeriesTitle']),
    ('w50rowB', 'Chapter 1 · The name that almost was (beats 5–10)', ['w50-Ch1', 'w50-Garage', 'w50-Phone', 'w50-Shortlist', 'w50-Chosen', 'w50-Door', 'w50-FaceDown']),
    ('w50rowC', 'Chapter 2 · The other names (beats 11–16)', ['w50-Ch2', 'w50-Flip', 'w50-TagReveal', 'w50-Coin', 'w50-Commission', 'w50-Bookmall', 'w50-LetGo']),
    ('w50rowD', 'Chapter 3 · What Amazon holds on to (beats 17–22)', ['w50-Ch3', 'w50-Typos', 'w50-MissingO', 'w50-Cameroon', 'w50-Trap2018', 'w50-Impersonated', 'w50-Locks']),
    ('w50rowE', 'Your names (beats 23–27; RedirHub’s UI only here)', ['w50-YourNames', 'w50-WhereTo', 'w50-Home301', 'w50-Checker', 'w50-Dashboard']),
    ('w50rowF', 'Epilogue and sign-off (beats 28–32, then the end-screen hold)', ['w50-Epilogue', 'w50-ExtraE', 'w50-Guards', 'w50-StillAddress', 'w50-SignOff']),
    ('w50rowS', 'The system behind every frame: rooms, colour, type, motion grammar, sound and voice', ['w50-System', 'w50-Sound']),
]

# Each frame's place in time: beats it covers, as (beat, from fraction, to fraction); 'card' = a chapter card before beat n.
SPAN = {
    'w50-Hook': [(1, 0, 1), (2, 0, 1)], 'w50-OnPurpose': [(3, 0, 1)], 'w50-SeriesTitle': [(4, 0, 1)],
    'w50-Ch1': 'card5', 'w50-Garage': [(5, 0, 1)], 'w50-Phone': [(6, 0, 1)], 'w50-Shortlist': [(7, 0, 1)], 'w50-Chosen': [(8, 0, 1)],
    'w50-Door': [(9, 0, 1)], 'w50-FaceDown': [(10, 0, 1)],
    'w50-Ch2': 'card11', 'w50-Flip': [(11, 0, 1)], 'w50-TagReveal': [(12, 0, 1)], 'w50-Coin': [(13, 0, 1)], 'w50-Commission': [(14, 0, 1)],
    'w50-Bookmall': [(15, 0, 1)], 'w50-LetGo': [(16, 0, 1)],
    'w50-Ch3': 'card17', 'w50-Typos': [(17, 0, 1), (18, 0, 1)], 'w50-MissingO': [(19, 0, 0.72)], 'w50-Cameroon': [(19, 0.72, 1)],
    'w50-Trap2018': [(20, 0, 1)], 'w50-Impersonated': [(21, 0, 1)], 'w50-Locks': [(22, 0, 1)],
    'w50-YourNames': [(23, 0, 1)], 'w50-WhereTo': [(24, 0, 1)], 'w50-Home301': [(25, 0, 1)], 'w50-Checker': [(26, 0, 1)], 'w50-Dashboard': [(27, 0, 1)],
    'w50-Epilogue': 'card28', 'w50-ExtraE': [(28, 0, 1), (29, 0, 1)], 'w50-Guards': [(30, 0, 0.5)], 'w50-StillAddress': [(30, 0.5, 1)], 'w50-SignOff': [(31, 0, 1), (32, 0, 1)],
}
CARDS_BEFORE = {5: 'w50-Ch1', 11: 'w50-Ch2', 17: 'w50-Ch3', 28: 'w50-Epilogue'}


def times():
    """Frame -> (start, end) in seconds on the film's clock, with the chapter cards' breaths added."""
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
    s, e = out['w50-SignOff']
    out['w50-SignOff'] = (s, e + HOLD)
    return out


def mmss(t):
    return f'{int(t // 60)}:{t % 60:04.1f}'


# name: (title, beats, idea, motion: which move, on which word, what it means, voice tag, sound, open loop, note)
META = {
    'w50-World': ('The series world', '—', '', '', '', '', '',
                  'The kit every episode reuses: the unbranded address bar and the thread (multi-hop, dead end, fizzle), the trace stamp, the corkboard and its three card states (kept, let go, dead end), the destination card, the chapter and sign-off cards, the 1994 props, and the past→present palette. Episode 2 changes the domain and the words, not the kit.'),
    'w50-Hook': ('Type it. Press Enter.', '1–2', 'Type relentless.com and you land on Amazon.',
                 'The address types itself (keyboard taps) and holds on the [pause]; on “Press enter” the thread draws through its hop (a dot; the codes wait for the Checker): this is a trace, not a cut; on “You’re on Amazon” Amazon’s card lands, whole. Slow push-in throughout.',
                 'intrigued, softly → quietly amused', 'Keyboard taps; one thread ping on arrival.', 'Why would a strange word lead to Amazon?',
                 'Opens on a mystery, not a promise (a locked-rule exception, open-questions.md X-1). Amazon’s logo: official file (A-1).'),
    'w50-OnPurpose': ('On purpose.', '3', 'Not a glitch: somebody set it up on purpose, and kept it running for decades.',
                      'Match cut from the Hook: the same bar and thread, settled. “REGISTERED 1994” stamps on the address on “Somebody set that up”; “STILL ON · 2026” on Amazon’s card on “kept it running for decades”; “On purpose.” lands on “on purpose”; the trace stamp: proof, with a date.',
                      'matter-of-fact', 'None.', 'Who set it up, and why keep it?', '1994 is the domain’s registration (RDAP), not the redirect’s start, which is not on record. The trace stamp’s first appearance.'),
    'w50-SeriesTitle': ('Where Does It Go?', '4', 'We follow domains for a living; this one led somewhere strange.',
                        'The title lands on “We follow domains”; the case files pin in below on “for a living” (relentless.com, then three face-down cards: the episodes to come); the thread draws under the title on “So we followed this one” and ties off; “#1 · relentless.com” on “stranger than we expected”.',
                        'warm, curious', 'None (the bed lifts a little).', '“Somewhere stranger than we expected.” And what’s on the other cards?', 'The series name, said once, early. The face-down cards are the series’ open loop (episode 2 turns one over).'),
    'w50-Ch1': ('Chapter 1 · The name that almost was', 'card', 'A chapter: the name that almost was.',
                'The thread comes in from the left and ties off at the chapter number (thread draw); the title rises. Held breath on the bed, no voice.',
                '—', 'None.', 'Which name?', 'Same card every chapter, every episode.'),
    'w50-Garage': ('1994: Cadabra', '5', 'In 1994 Amazon was called Cadabra, as in abracadabra.',
                   'Dissolve from night to paper (the past); “1994” stamps on “In 1994”; “Cadabra” writes on the whiteboard on “Cadabra”; the caption lands on “abracadabra”.',
                   'storytelling, slow', 'A page turns (paper).', 'Why didn’t Cadabra stick?', 'The garage is drawn, never photographed; no person.'),
    'w50-Phone': ('Over the phone: cadaver', '6', 'Over the phone, Cadabra sounds like “cadaver”.',
                  'The phone draws on “Over the phone”; the bubble opens with “Cadabra”, holds through the [pause], and “Cadabra” strikes through as “cadaver” lands on the word.',
                  'lightly amused', 'None (the [pause] is the joke’s timing).', 'So what did they pick?', 'The lawyer is a phone, not a person.'),
    'w50-Shortlist': ('Relentless, registered', '7', 'Relentless was on the list; he registered relentless.com.',
                      'The notepad is there from the cut, “Cadabra” struck; on “One on his list was Relentless” the circle draws round “Relentless” (draw: chosen); on “He registered relentless dot com” the stamp lands.',
                      'storytelling', 'None.', 'Did he use it?', 'No hand drawn (v1 had a crude hand, replaced by the pen at Check 2). Bezos is never drawn.'),
    'w50-Chosen': ('Amazon chosen, relentless.com kept', '8', 'He chose Amazon, but never let the other name go.',
                   'Match cut from paper to cork: Amazon’s card pins on “He chose Amazon”; the relentless.com card pins beside it with its teal glow (kept) on “never let the other name go”; “Never let go.” lands.',
                   'thoughtful', 'A pin into cork.', 'What does a kept name do?', 'Amazon’s logo: identifies Amazon only (A-1).'),
    'w50-Door': ('A note on the door', '9', 'Over thirty years later, relentless.com still points to Amazon: a redirect is a note on the door.',
                 'Dissolve back to night; “30+ YEARS LATER” on “Thirty years later”; the door draws, the note tapes on at “a note on the door”, and the thread draws from the door to Amazon on “the shop is over there”; the trace stamp: proof.',
                 'warm', 'One thread ping on arrival.', 'Were there other names?', 'The redirect explained once, in a picture (the door note), so the film never says “301” before it is needed.'),
    'w50-FaceDown': ('Two more cards, face down', '10', 'Relentless wasn’t the only name he kept.',
                     'Back on the cork: relentless.com pinned; two cards pin face down on “wasn’t the only name”: an open loop the viewer can see.',
                     'intrigued, lowering voice', 'One pin sound for both cards.', 'What’s on the other two cards?', ''),
    'w50-Ch2': ('Chapter 2 · The other names', 'card', 'A chapter: the other names.',
                'Chapter card (thread draw, title rises), held breath.', '—', 'None.', 'Which other names?',
                'Was “The names with a tag” (gave the twist away: fresh-eyes review). The script’s “The names that got away” is not used: they didn’t get away (script-deltas.md D-3).'),
    'w50-Flip': ('awake.com, browse.com → Amazon', '11', 'Two more early names land on Amazon too.',
                 'Card flip: the two face-down cards turn over on “Awake dot com. Browse dot com.” (the loop paid off); their threads draw to Amazon on “they land on Amazon too”; the trace stamp.',
                 'curious', 'One thread ping.', 'But where exactly do they land?', 'Plain card state: no kept or let-go judgement on these two (fact-check beat 14).'),
    'w50-TagReveal': ('The tag at the end', '12', 'The address they land on ends with a tag: awake.com-20.',
                      'Push-in on the long address; it scrolls to its end on “look at the address they land on”; a beat before “There’s a tag at the end” the amber box draws round “tag=awake.com-20” (the viewer spots it first), and holds through the [pause] and the spoken tag.',
                      'slow, suspicious', 'None.', 'What is that tag?', 'Amber once: the clue. The landing address is the trace’s own; only the tag is shown, never an owner.'),
    'w50-Coin': ('An affiliate tag = a commission', '13', 'An affiliate tag is the code a website uses to earn a commission.',
                 'A generic link’s tag (“&tag=yourstore-20”, “any website’s link”) comes in on “That’s an Amazon affiliate tag”; “affiliate tag = commission” lands with it; on “earn a commission” the dotted line draws and the coin appears; “on every sale” on “what you buy”.',
                 'matter-of-fact', 'None.', 'So who earns this one?', 'Generic on purpose: awake.com’s and browse.com’s tags appear only inside their landing addresses (brief §3). Wording checked against Amazon Associates help (F-6).'),
    'w50-Commission': ('Two names, two tags', '14', 'Both names land on Amazon with a tag; whose tags they are isn’t public.',
                       'New at Check 3, reworked at Check 4. Both landing addresses, tails only, tags in white: awake.com’s on “Amazon doesn’t need to pay itself a commission”, browse.com’s on “these two names”; their threads draw to Amazon; “Two tags. Whose? Not public.” lands after the [pause].',
                       'dry, knowing', 'None.', 'And the third name?', '❌ The voice line is not supported: awake.com is registered to Amazon (open-questions.md F-1; rewrite in script-deltas.md D-1). The frame shows the tags in their addresses and nothing else; no owner shown, guessed or implied.'),
    'w50-Bookmall': ('bookmall.com: an error page', '15', 'A third early name now goes nowhere.',
                     'The card pins on “bookmall dot com”; its thread draws and ends in the red dot (dead end) on “goes nowhere”; “Error page” lands on “error page”.',
                     'softly', 'None (no sound for a dead end: the stop is the sound).', 'Why does that matter?', 'Red once: the dead end. Trace detail (a privacy error before the 404) in open-questions.md T-2.'),
    'w50-LetGo': ('A name let go keeps working', '16', 'A domain you let go doesn’t stop working; it starts working for someone else.',
                  'Two generic cards: “a name you keep” threads to your website (teal); on “A domain you let go” the second card greys and its thread bends to a navy “?” on “working for someone else”; “Let go. Still working.” lands after the [pause].',
                  'quiet, reflective', 'None.', 'So what does Amazon keep?', 'Generic cards, not awake/browse/bookmall: Amazon did not let those go (fact-check beat 16).'),
    'w50-Ch3': ('Chapter 3 · What Amazon holds on to', 'card', 'A chapter: what Amazon holds on to.',
                'Chapter card, held breath; beat 17’s question (“So what does Amazon keep? Its own mistakes.”) runs over the next frame’s first cards.',
                '—', 'None.', 'What does it hold on to?', 'The script’s own heading. Was “The missing O”, which named frame 20’s reveal before the viewer could spot it (fresh-eyes review).'),
    'w50-Typos': ('Every typo lands home', '17–18', 'Amazon keeps its own typos: every one lands back home.',
                  'On “Its own mistakes” the three bars type in, one per spoken typo (“missing the A. Missing the O. Two letters swapped.”); the threads draw to Amazon together on “lands back home”; “All of them land home.” lands.',
                  'curious, picking up → playful', 'Keyboard taps (once); one thread ping.', '“And one more.”', 'Notes under each bar say which letter; the voice never spells a domain.'),
    'w50-MissingO': ('amazon.cm: the o of .com', '19a', 'amazon.cm is a typo of .com, not of Amazon.',
                     'Push-in on “amazon.cm”; the gap opens in “.c m” on “Amazon dot C-M”, before the voice explains it; the amber “o” lifts into it on “It’s a typo of dot com” (the clue); “a typo of .com” lands on “with the O left out”.',
                     'intrigued, slow', 'None.', 'Where is .cm?', 'Amber once: the missing o.'),
    'w50-Cameroon': ('.cm is Cameroon', '19b', '.cm is the country ending for Cameroon.',
                     'Map zoom: out from the letters to the paper map, settling on Cameroon as it fills navy on “Cameroon”; the label lands with it; the Africa locator card pins in the corner.',
                     'intrigued, slow', 'A page turns (paper).', 'Why would anyone want a typo of .com?', 'Natural Earth (public domain) map; the sea tinted at Check 2; the locator added at Check 4.'),
    'w50-Trap2018': ('2018: a thousand traps', '20', 'In 2018 a researcher found 1,000+ lookalike .cm domains; visitors got fake virus warnings.',
                     '“2018” stamps; the grid of “••••.cm” names fills row by row on “more than a thousand dot C-M domains”; a few turn red on “waiting for exactly that slip”; the brand names land as text on “Walmart, Chase or Costco”; the drawn warning pops on “fake virus warnings”.',
                     'serious, low', 'One low tone as the warning appears.', 'How often is Amazon the target?', 'The names are hidden (••••): no real lookalike is shown. Drawn warning, tagged Illustration; brands as plain text. ⚠️ “researchers” vs one researcher (F-3).'),
    'w50-Impersonated': ('2024: 3rd most impersonated', '21', 'In a 2024 study, Amazon was the third most impersonated brand.',
                         '“2024” stamps; “3rd” lands on “third”; the line on “most impersonated brand”; Amazon’s card on “Amazon”; the source line is there from the cut.',
                         'matter-of-fact', 'None.', 'So what does Amazon do?', 'Source: Zscaler ThreatLabz 2024 (“top three targeted”, F-4).'),
    'w50-Locks': ('Locked before anyone else', '22', 'Amazon locks those doors before someone else can hang a fake sign.',
                  'The four typo cards pin on the cork, each turning kept (teal) with “lands home” on “locks those doors”; “Locked before anyone else.” lands.',
                  'thoughtful', 'A pin into cork (once, for the row).', 'And your names?', 'No padlocks here: in this film the padlock means HTTPS (Home301). amazon.cm shown as kept because it lands home; its registrant isn’t public (F-2).'),
    'w50-YourNames': ('Your names', '23', 'You have names like these: an old brand, a retired product, the pre-rebrand domain, a typo.',
                      'Register change to the archive desk on “You’re not Amazon”; the four cards land one per phrase (“An old brand name. A product you retired. The domain from before the rebrand. The typos of your name.”).',
                      'warm, turning to the viewer', 'None.', 'Where do they go today?', 'Demo domains unregistered (DNS-checked); open-questions.md D-1.'),
    'w50-WhereTo': ('Where does it take them?', '24', 'Each name gets typed, by someone; where does it take them?',
                    'mybarnd.com types itself (keyboard taps) on “Each one gets typed”; the dotted thread wanders to a “?” and stops; the question lands on “where it takes them”.',
                    'thoughtful', 'Keyboard taps.', 'Where should it take them?', 'The series question, turned on the viewer.'),
    'w50-Home301': ('Every name pointing home', '25', 'Keep each one pointing home: a 301, with the padlock showing.',
                    'The four cards turn kept (teal) one by one on “Keep each one pointing home”; their threads draw to “your website”; “301 · permanent” on “a 301”; a padlock locks beside each name on “the padlock showing”.',
                    'friendly, clear', 'One thread ping.', 'How do I know mine are right?', '“your website”, never a real site. The padlock sits on each source name: HTTPS on the domain people type.'),
    'w50-Checker': ('Check any domain', '26', 'Your registrar may already do it; check any domain in our free Redirect Checker.',
                    'On “you can check any domain” the checker card docks; relentless.com is typed in and the three hops appear one by one (301, 302, 200): the same trace as the Hook; the trace stamp on “the same one we used”.',
                    'reassuring', 'None.', 'And if you have dozens?', 'RedirHub UI starts here (beats 26–27 only). Drawn from the real tool’s layout; capture the live page at build (open-questions.md P-2).'),
    'w50-Dashboard': ('Which names people actually type', '27', 'RedirHub points them all home, keeps the padlock on, and shows which ones people type.',
                      'The analytics card docks on “RedirHub points them all home”; the bars grow on “shows you which ones people actually type”: 41, 17, 6, 0. EXAMPLE chip.',
                      'warm, confident', 'None.', '“One last trace.”', 'Demo rows (unregistered domains), labelled EXAMPLE. Only real dashboard features.'),
    'w50-Epilogue': ('Epilogue · One extra letter', 'card', 'One last trace: one extra letter.',
                     'Epilogue card, held breath.', '—', 'None.', 'What happens with an extra E?', ''),
    'w50-ExtraE': ('relenteless.com: nothing', '28–29', 'We typed relentless with an extra E: nothing, the domain doesn’t exist.',
                   'The bar types “relenteless.com” (keyboard taps), the extra “e” lit in amber on “with an extra E”; Enter after the [pause]; the thread draws a few dots and fizzles on “Nothing.”; silence; the line and the trace stamp.',
                   'lightly → deadpan', 'Keyboard taps; then silence (the bed drops out).', 'So what does it mean?', 'Amber once: the extra e. NXDOMAIN, never registered.'),
    'w50-Guards': ('The name it chose, not the name it almost had', '30a', 'Amazon guards the typos of the name it chose, not of the name it almost had.',
                   'New at Check 4 (StillAddress held 12 s on one picture). Match cut from ExtraE: the dashed relenteless.com outline is the bar’s fizzle, pinned to the cork. amzon.com (kept, padlock) on “the typos of the name it chose”; the outline and its label on “Not the name it almost had”; the line after the breath.',
                   'warm, slow', 'None.', 'Then what is relentless.com now?', 'The outline is not a card: nobody holds the name (NXDOMAIN).'),
    'w50-StillAddress': ('Still the address', '30b', 'Relentless never became the name, but it’s still the address.',
                         'Back on the cork: relentless.com (kept) and Amazon’s card; the thread draws between them on “it’s still the address”; the line lands.',
                         'warm, slow', 'One thread ping.', 'Which domain next?', 'The film ends where it began: relentless.com → Amazon.'),
    'w50-SignOff': ('Sign-off and end-screen hold', '31–32 + hold', 'This was Where Does It Go; which domain should we follow next?',
                    'The title and thread on “This was Where Does It Go”; RedirHub’s logo on “We’re RedirHub”; the ask lands on “Tell us in the comments”; held 20 s with the right half clear for YouTube’s end screen.',
                    'warm, signing off → friendly, inviting', 'The bed resolves.', 'Which domain next? (the comments)',
                    'Closes on the sign-off card, not a CTA card (locked-rule exception X-2). “RedirHub isn’t affiliated with Amazon.” RedirHub’s logo here only, small; no Amazon logo on this card.'),
    'w50-System': ('System: rooms, colour, type, motion', '—', '', '', '', '', '',
                   'Night = present, paper = past, teal = the thread / kept / arrives, Signal Red = dead end or scam only, Blue = RedirHub UI and the thread’s start, amber once a frame. Motion: push-in, dissolve, match cut, thread draw, map zoom, card flip, silence. No whooshes.'),
    'w50-Sound': ('Sound, voice and timing', '—', '', '', '', '', '',
                  'A low documentary bed; keyboard taps, a thread ping, paper and pin; one low tone; one silence. No whooshes, no “fixed” chime. Voice tags by chapter. ~4:50 with a 20 s hold.'),
}

REWORKED = {
    'w50-Shortlist': 'Craft 1 → 2: the drawn hand was crude and the stamp touched the notepad; now a pen, the stamp clear.',
    'w50-Chosen': 'Clarity 1 → 2: the “kept” note was 20 px; now 34 px.',
    'w50-Bookmall': 'Genre 1 → 2: three red dots; now one, the dead end.',
    'w50-YourNames': 'Clarity 1 → 2: the card notes were 20 px; now 32 px.',
    'w50-SignOff': 'Craft 0 → 2: the thread crossed the title; it now runs under the ask.',
    'w50-StillAddress': 'Hook 1 → 2 (Check 4 retention map): 12 s on one picture; split, the first half is Guards.',
    'w50-Coin': 'Idea 1 → 2 (Check 3): one frame held beats 13–14 for 22 s; split into Coin and Commission. Honesty (Check 4): the chip showed awake.com’s tag outside its landing address; now a generic tag.',
    'w50-Commission': 'Honesty (Check 4): a wallet and “Paid to the tag’s owner” drew the eye to an owner, and only awake.com’s tag was shown; now both tags, in their landing addresses.',
    'w50-OnPurpose': 'Hook 1 → 2 (Check 4): repeated the Hook; now 1994 → 2026 pictures “for decades”.',
    'w50-SeriesTitle': 'Hook 1 → 2 (Check 4): mostly empty navy; now the case files (the series’ face-down cards).',
    'w50-Ch2': 'Hook (Check 4): the title spoiled the tag reveal; now “The other names”.',
    'w50-Ch3': 'Hook (Check 4): the title spoiled the missing o; now the script’s own heading.',
    'w50-Guards': 'Honesty (Check 4): “the name it chose” sat over amzon.com; now three typos under “typos of the name it chose”.',
    'w50-Trap2018': 'Craft 0 → 2: the Illustration tag covered the warning’s headline. Clarity (Check 4): the door icons read as tombstones; now “••••.cm” names; the brands and the tag larger.',
    'w50-Locks': 'Clarity (Check 4): its padlocks meant “owned”, Home301’s mean HTTPS; padlocks removed here.',
    'w50-Home301': 'Clarity (Check 4): one padlock under “your website”; now one on each name.',
    'w50-FaceDown': 'Clarity (Check 4): the “?” on the face-down cards was nearly invisible; brighter.',
    'w50-Cameroon': 'Craft 1 → 2: the paper’s ruled lines showed through the sea; the sea is tinted. Clarity (Check 4): an Africa locator.',
    'w50-Garage': 'Craft (Check 4): the monitor read as a flat panel; now a CRT with depth.',
    'w50-Hook': 'Clarity (Check 4): “301 · 302” was jargon in the first 3 s; the hop is a dot, the codes wait for the Checker.',
}


SMALL = {'w50-OnPurpose', 'w50-Door', 'w50-Flip', 'w50-TagReveal', 'w50-Commission', 'w50-Bookmall', 'w50-Checker', 'w50-ExtraE', 'w50-Ch1', 'w50-Ch2', 'w50-Ch3', 'w50-Epilogue', 'w50-SignOff', 'w50-Typos', 'w50-Impersonated'}


def gate2(f):
    if f in ('w50-World', 'w50-System', 'w50-Sound'):
        return 'Board.'
    s = 'Idea 2 · Hook 2 · Clarity 2 · Craft 2 · Honesty 2 · Genre 2.'
    if f == 'w50-Commission':
        s += ' New at Check 3.'
    if f == 'w50-Guards':
        s += ' New at Check 4.'
    if f in REWORKED:
        s += ' Reworked: ' + REWORKED[f]
    s += ' Small type raised at Check 4 where it appears (trace stamp 32 px, hop codes 28 px, chapter eyebrow 30 px, disclaimer 30 px).' if f in SMALL else ''
    return s


def sticky(name, T):
    t, beats, idea, motion, voice, sound, loop, note = META[name]
    if beats == '—':
        return note
    a, b = T[name]
    lines = [f'Beats {beats} · {mmss(a)}–{mmss(b)} ({b - a:.1f} s). {idea}', f'MOTION: {motion}', f'VOICE: [{voice}] · SOUND: {sound}', f'OPEN LOOP: {loop}']
    if note:
        lines.append(note)
    return '\n'.join(lines)


def build(live_path, out_path):
    T = times()
    c = json.load(open(live_path))
    if not any(p['id'] == 'w50' for p in c['pages']):
        c['pages'].append(dict(PAGE))
    c['launch'] = {'page': 'w50', 'view': 'canvas'}
    for k in [k for k, v in c['boards'].items() if v.get('page') == 'w50']:
        del c['boards'][k]
    for k in [k for k, v in c['notes'].items() if v.get('page') == 'w50']:
        del c['notes'][k]
    c['order'] = [o for o in c['order'] if not o.startswith('w50-')]
    y = 0
    for rid, text, files in ROWS:
        if rid == 'w50rowW':
            c['notes'][rid] = {'kind': 'title1', 'maxW': 5000, 'page': 'w50', 'text': text, 'w': 240, 'x': 0, 'y': -260}
            c['boards']['w50-World.dc.html'] = {'h': 3000, 'page': 'w50', 'title': META['w50-World'][0], 'w': 3600, 'x': 0, 'y': 0}
            c['notes']['w50-World-note'] = {'maxH': 700, 'page': 'w50', 'size': 24, 'text': META['w50-World'][7], 'w': 1180, 'x': 3720, 'y': 1300}
            y = 3380
            continue
        bw, bh = (2400, 1400) if rid == 'w50rowS' else (1920, 1080)
        c['notes'][rid] = {'kind': 'title1', 'maxW': min(14000, max(3920, (bw + 80) * len(files) - 80)), 'page': 'w50', 'text': text, 'w': 240, 'x': 0, 'y': y - 260}
        for k, f in enumerate(files):
            c['boards'][f + '.dc.html'] = {'h': bh, 'page': 'w50', 'title': META[f][0], 'w': bw, 'x': (bw + 80) * k, 'y': y}
            c['notes'][f + '-note'] = {'maxH': 700, 'page': 'w50', 'size': 24, 'text': sticky(f, T), 'w': 1180, 'x': (bw + 80) * k, 'y': y + bh + 40}
        y += bh + 1220
    for _, _, files in ROWS:
        for f in files:
            c['order'].append(f + '.dc.html')
    c['notes']['w50about'] = {'fill': 'teal', 'maxH': 1400, 'page': 'w50', 'size': 40, 'w': 1000, 'x': 4900, 'y': 0, 'text': (
        'Where Does It Go? #1 · “Type relentless.com and You Land on Amazon. Why?” · W50 · key-frame pass for review (script v2.1, Leo, 2026-12-03). '
        'Frames only: no Remotion build, voice or audio yet.\n\n'
        'Series devices: the unbranded address bar; the thread (blue → teal; a red dot for a dead end, a fizzle for nothing); the trace stamp (“Traced Dec 3, 2026 · Washington, D.C.”); '
        'the corkboard (kept, let go, dead end, face down); chapter cards; the sign-off card.\n\n'
        'Retention plan: a mystery in the first 7 s, paid at 1:10 and reopened (face-down cards → tags → the missing o); a new picture at least every 10 s; each chapter ends on an open loop; '
        'the product only in beats 26–27, after the story has earned it; the epilogue is a joke with a silence, then the same thread as the Hook.\n\n'
        'Repo: youtube/02_videos/2026-W50_amazon-typo-domains/ in redirhub/reels (branch yt/w50-keyframes): script.md, keyframes.md, script-deltas.md, open-questions.md, review.md, fact-check-claude.md.')}
    json.dump(c, open(out_path, 'w'), indent=2, ensure_ascii=False, sort_keys=True)
    open(out_path, 'a').write('\n')


def md():
    T = times()
    out = []
    n = 0
    for rid, text, files in ROWS:
        out.append(f'\n## {text}\n')
        for f in files:
            t, beats, idea, motion, voice, sound, loop, note = META[f]
            if beats != '—':
                n += 1
                a, b = T[f]
                out.append(f'### {n:02d} · `{f}` · {t}\n')
                out.append(f'- **Beats:** {beats} · **Time:** {mmss(a)}–{mmss(b)} ({b - a:.1f} s)')
                out.append(f'- **The one idea:** {idea}')
                out.append(f'- **Motion:** {motion}')
                out.append(f'- **Voice:** [{voice}] · **Sound:** {sound}')
                out.append(f'- **Open loop:** {loop}')
            else:
                out.append(f'### `{f}` · {t}\n')
            if note:
                out.append(f'- **Note:** {note}')
            out.append(f'- **Check 2:** {gate2(f)}')
            out.append('')
    return '\n'.join(out)


if __name__ == '__main__':
    if sys.argv[1:] == ['--md']:
        print(md())
    elif sys.argv[1:] == ['--times']:
        for f, (a, b) in times().items():
            print(f'{f:20s} {mmss(a):>7s} {mmss(b):>7s} {b - a:5.1f}')
    else:
        build(sys.argv[1], sys.argv[2])
