#!/usr/bin/env python3
"""W50 v3 frame notes (pass 3): the canvas stickies of page "W50 v3" and the pass-3 section of keyframes.md.

    python3 frame_notes_v3.py <live canvas.json> <out canvas.json>
    python3 frame_notes_v3.py --md

Times come from the recorded voice (voiceover/timings.json) once it exists; until then each note gives its beat.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = {'id': 'w50v3', 'name': 'W50 v3'}

ROWS = [
    ('w50v3rowA', 'Cold open (beats 1-4) · the bar→card layout 1 of 3', ['w50v3-Hook', 'w50v3-Glitch', 'w50v3-Since', 'w50v3-SeriesTitle']),
    ('w50v3rowB', 'Chapter 1 · The name that almost was (beats 5-10) · D1 name tag, D3 dictionary, F2 then and now, A1 paper plane',
     ['w50v3-Ch1', 'w50v3-Cadabra', 'w50v3-Cadaver', 'w50v3-Dictionary', 'w50v3-Relentless', 'w50v3-Chose', 'w50v3-ThenNow', 'w50v3-Plane', 'w50v3-FaceDown']),
    ('w50v3rowC', 'Chapter 2 · The other names (beats 11-16) · C1 swing tag, C2 receipt · the twist · layout 2 of 3',
     ['w50v3-Ch2', 'w50v3-Flip', 'w50v3-SwingTag', 'w50v3-Receipt', 'w50v3-Collecting', 'w50v3-Holder', 'w50v3-OwnDoor', 'w50v3-Bookmall', 'w50v3-PickUp']),
    ('w50v3rowD', 'Chapter 3 · What Amazon holds on to (beats 17-22) · H1 funnel (layout 3 of 3), A2 stamp',
     ['w50v3-Ch3', 'w50v3-Funnel', 'w50v3-MissingO', 'w50v3-Stamps', 'w50v3-Map', 'w50v3-Clipping', 'w50v3-Targeted', 'w50v3-Locks']),
    ('w50v3rowE', 'Your names (beats 23-27, 35 s or less) · E5 mystery boxes, B3 taxi · RedirHub only in beat 27',
     ['w50v3-Boxes', 'w50v3-Taxi', 'w50v3-Home301', 'w50v3-Checker', 'w50v3-Dashboard']),
    ('w50v3rowF', 'Epilogue and sign-off (beats 28-32, then the 20 s hold) · E6 late buzzer, F2 callback',
     ['w50v3-Epilogue', 'w50v3-ExtraE', 'w50v3-Callback', 'w50v3-SignOff']),
]

# name: (beat, room, the one idea, motion, wink / sound, note)
META = {
    'w50v3-Hook': ('1-2', 'navy', 'Type relentless.com and you land on Amazon.', 'The domain types itself; on "Press enter" the thread draws (ease-out, 500 ms); Amazon\'s card rises 12 px and settles; 3 % push-in throughout.', 'Key taps; one soft ping on arrival.', 'Echoes the thumbnail.'),
    'w50v3-Glitch': ('3 (first)', 'charcoal', 'It looks broken for a moment. It isn\'t.', 'Three frames of tear (60 fps), then the words land, still.', '3 frames of static, then dead air.', 'The only tear in the film.'),
    'w50v3-Since': ('3 (rest)', 'warm', 'Someone has held this name since 1994.', 'The record card rises; rows fill top to bottom (250 ms each); "Since 1994." lands on "since".', 'A paper slide.', 'Never says the redirect is from 1994 (registration only, RDAP).'),
    'w50v3-SeriesTitle': ('4', 'charcoal', 'A series: one case open, three face down.', 'Title in; the cards slide onto the shelf one by one; slow push.', 'Three soft taps.', 'Open loop for the series.'),
    'w50v3-Ch1': ('card', 'charcoal', 'Chapter 1.', 'Thread ties at the knot; title fades up 12 px.', 'Bed only, 1.2 s.', 'Faint name tag behind.'),
    'w50v3-Cadabra': ('5', 'paper', '1994: the company was "Cadabra".', 'The name tag is pressed onto the 1994 computer (scale 0.98→1, 300 ms); the name writes in.', 'A sticker press.', 'Storyset computer, no people.'),
    'w50v3-Cadaver': ('6', 'paper', 'Over the phone, it sounds like "cadaver".', 'On "cadaver" the scribble draws over the name, fast and messy (the wink).', 'WINK: the scribble gets aggressive; a pen scratch timed to it.', 'Coffin dropped (Leo): the tag carries the joke.'),
    'w50v3-Dictionary': ('7 (2-3 s insert)', 'paper', 'Relentless: "not stopping".', 'Push in on the entry; the Sand highlight wipes left to right.', 'WINK (sound only): the highlighter squeaks.', 'Book recoloured: Sage cover, no purple.'),
    'w50v3-Relentless': ('7', 'paper', 'He registered relentless.com.', 'Cadabra strikes through; "Relentless" writes in; the registration card slides in from the right.', 'A pen stroke.', 'Sep 25, 1994 (RDAP).'),
    'w50v3-Chose': ('8', 'paper', 'He chose Amazon instead.', 'Relentless strikes through; "Amazon" writes in.', 'A pen stroke.', ''),
    'w50v3-ThenNow': ('8-9', 'warm', 'Same address, 1994 and 2026.', 'The 1994 photo drops in; the 2026 photo follows and develops slowly from grey (the wink).', 'WINK: the 2026 photo takes its time developing.', '"registered", never "redirecting since".'),
    'w50v3-Plane': ('9', 'warm', 'A redirect: "the shop is over there".', 'The paper plane flies the path to Amazon\'s card (ease-out, no spin); the card alone, no bar.', 'A paper flutter.', 'A1, kept: it reads more simply than the thread here, and varies the layout.'),
    'w50v3-FaceDown': ('10', 'charcoal', 'He kept more names.', 'Two face-down cards slide in; the magnifier drifts over the second.', 'None.', 'Open loop; closes at Flip.'),
    'w50v3-Ch2': ('card', 'charcoal', 'Chapter 2.', 'As every chapter card.', 'Bed only.', 'Faint swing tag behind.'),
    'w50v3-Flip': ('11', 'navy', 'awake.com and browse.com land on Amazon too.', 'The two bars type in; two threads draw to the card.', 'Two pings.', 'Layout 2 of 3.'),
    'w50v3-SwingTag': ('12', 'warm', 'There\'s a tag at the end of the address.', 'The string drops from the address; the tag swings in, spins once, settles (the wink).', 'WINK: one spin, then still.', 'Tag exactly as in the landing address: awake.com-20. Orange once.'),
    'w50v3-Receipt': ('13', 'mist', 'A tag earns a website a cut.', 'The receipt prints line by line; the tag line highlights; it keeps printing a little too long (the wink).', 'WINK: the printer runs on, then stops.', 'Shared-element morph from the swing tag into the receipt\'s tag line.'),
    'w50v3-Collecting': ('14 "So who\'s collecting?"', 'charcoal', 'So who is collecting?', 'The tag swings beside an empty "PAID TO" card; "Who?" lands.', 'None.', 'Set-up of the twist.'),
    'w50v3-Holder': ('14 "We looked up… Amazon."', 'warm', 'The holder is Amazon.', 'The record card fills; on "Amazon" the thread draws from HELD BY to Amazon\'s card.', 'One card flip.', 'RDAP Dec 8: awake.com held by Amazon Technologies, Inc.'),
    'w50v3-OwnDoor': ('14 "…on Amazon\'s own door"', 'charcoal', 'The tag hangs on Amazon\'s own door.', 'The tag swings from Amazon\'s card; "Why?" fades up on "we couldn\'t find out".', 'A soft tick of the tag.', 'No guess why.'),
    'w50v3-Bookmall': ('15', 'charcoal', 'bookmall.com goes nowhere.', 'The thread draws, stops on a red dot; the error card; the cactus pops up a beat later.', 'A dry breeze, 1 s.', ''),
    'w50v3-PickUp': ('16', 'mist', 'A name let go can be picked up.', 'The tag lifts off the floor (rise 12 px), its shadow stays.', 'None.', 'Generic, not Amazon\'s names.'),
    'w50v3-Ch3': ('card', 'charcoal', 'Chapter 3.', 'As every chapter card.', 'Bed only.', 'Faint funnel behind.'),
    'w50v3-Funnel': ('17-18', 'warm', 'Every typo of Amazon lands home.', 'The typos drop into the funnel one by one; one bounces off the rim and tries again (the wink); one clean address comes out and threads to Amazon.', 'WINK: the bounce.', 'Layout 3 of 3.'),
    'w50v3-MissingO': ('19 (first)', 'charcoal', 'amazon.cm is .com with the o left out.', 'The gap is visible before it\'s spoken; the o floats out, orange.', 'None.', 'Orange once.'),
    'w50v3-Stamps': ('19 "…country ending"', 'mist', '.cm is Cameroon\'s country ending.', 'The stamp sheet slides in; the .cm stamp is postmarked exactly on "Cameroon" (the wink).', 'WINK: the postmark thunk on the word.', 'Our own stamp designs; no real postal marks or emblems.'),
    'w50v3-Map': ('19 (end)', 'navy', 'Cameroon, on the map.', 'Match cut from the stamp into the map; the border draws; Douala and Yaoundé pop on.', 'None.', 'Natural Earth (public domain).'),
    'w50v3-Clipping': ('20', 'warm', '2018: 1,000+ lookalike .cm domains.', 'The clipping slides up; the Illustration warning tucks in behind.', 'One low tone.', 'Krebs 2018: one researcher; "malware alerts".'),
    'w50v3-Targeted': ('21', 'charcoal', 'Amazon is among the top three targeted.', 'Three bars grow in turn (400 ms each); Amazon\'s last, orange.', 'None.', 'Zscaler 2024: "top three targeted".'),
    'w50v3-Locks': ('22', 'mist', 'So Amazon locks those names.', 'Four kept cards pin in; the padlock drops and clicks.', 'One lock click.', 'amazon.cm only "lands home" (holder not public).'),
    'w50v3-Boxes': ('23', 'warm', 'You have names like these.', 'Four boxes slide in, one per phrase; one opens a crack: only a cobweb (the wink).', 'WINK: the cobweb box.', 'Beats 23-27: 35 s or less.'),
    'w50v3-Taxi': ('24', 'mist', 'Where does a typed name take people?', 'The cab drives the route; at the junction the route bends the wrong way; "Recalculating…" pops (the wink).', 'WINK: "Recalculating…".', 'A box opens into the trip (morph).'),
    'w50v3-Home301': ('25', 'warm', 'Point each one home with a 301.', 'Four threads draw into "your site"; the 301 chip lands; the padlock settles.', 'One ping.', 'Amazon\'s own chain shows its real 302 (Checker).'),
    'w50v3-Checker': ('26', 'mist', 'Check any domain yourself.', 'The checker card rises; relentless.com types; the three hops fill.', 'Taps.', 'The real tool, unbranded on screen.'),
    'w50v3-Dashboard': ('27', 'white', 'RedirHub shows which names people still type.', 'The analytics card rises; bars grow.', 'None.', 'RedirHub\'s only appearance before the sign-off; colour logo file in the header.'),
    'w50v3-Epilogue': ('card', 'charcoal', 'Epilogue.', 'As every chapter card.', 'Bed only.', ''),
    'w50v3-ExtraE': ('28-29', 'charcoal', 'relenteless.com doesn\'t exist.', 'The extra e types (orange); Enter; nothing; one beat of silence; then the red X presses itself, late (the wink).', 'WINK: the buzzer, one beat late.', 'Orange once.'),
    'w50v3-Callback': ('30', 'warm', 'Never the name. Still the address.', 'The two photos from beat 8 return and settle side by side.', 'None.', 'F2 callback.'),
    'w50v3-SignOff': ('31-32 + 20 s hold', 'charcoal', 'Where Does It Go? Which domain next?', 'Title holds; ask fades up; right half clear for end-screen elements.', 'The bed resolves.', 'RedirHub logo file (white on charcoal) checked in the render; disclaimer.'),
}


def sticky(f):
    b, room, idea, motion, wink, note = META[f]
    s = f'Beat {b} · {room}\nONE IDEA: {idea}\nMOTION: {motion}\nSOUND / WINK: {wink}'
    return s + (f'\nNOTE: {note}' if note else '')


def build(live, out):
    c = json.load(open(live))
    pid = PAGE['id']
    if not any(p['id'] == pid for p in c['pages']):
        c['pages'].append(dict(PAGE))
    c['launch'] = {'page': pid, 'view': 'canvas'}
    for k in [k for k, v in c['boards'].items() if v.get('page') == pid]:
        del c['boards'][k]
    for k in [k for k, v in c['notes'].items() if v.get('page') == pid]:
        del c['notes'][k]
    c['order'] = [o for o in c['order'] if not o.startswith('w50v3-')]
    y = 0
    for rid, text, files in ROWS:
        c['notes'][rid] = {'kind': 'title1', 'maxW': max(3920, 2000 * len(files) - 80), 'page': pid, 'text': text, 'w': 240, 'x': 0, 'y': y - 260}
        for k, f in enumerate(files):
            c['boards'][f + '.dc.html'] = {'h': 1080, 'page': pid, 'title': f.split('-', 1)[1], 'w': 1920, 'x': 2000 * k, 'y': y}
            c['notes'][f + '-note'] = {'maxH': 700, 'page': pid, 'size': 24, 'text': sticky(f), 'w': 1180, 'x': 2000 * k, 'y': y + 1120}
            c['order'].append(f + '.dc.html')
        y += 1080 + 1100
    c['notes']['w50v3about'] = {'fill': 'teal', 'maxH': 1600, 'page': pid, 'size': 40, 'w': 1000, 'x': 18200, 'y': 0, 'text': (
        'W50 v3 · pass 3 (Leo\'s picks, Dec 8). Inter only; light and charcoal rooms lead, navy only for traces, paper only for 1994; 1-3 words a frame; '
        'one soft-3D object language built from scratch (no Magnific files).\n\nLeo\'s picks: D1 name tag, D3 dictionary, F2 then and now (and the callback), '
        'C1 swing tag, C2 receipt, H1 funnel, A2 stamp, E5 mystery boxes, B3 taxi; E6 the late red X; A1 the paper plane at beat 9.\n\n'
        'The bar→Amazon-card layout appears 3 times: Hook, Flip, Funnel.\n\nVoice and rough cut: blocked on the paid ElevenLabs account (see the report).')}
    json.dump(c, open(out, 'w'), indent=2, ensure_ascii=False, sort_keys=True)
    open(out, 'a').write('\n')


def md():
    out = []
    for rid, text, files in ROWS:
        out.append(f'\n### {text}\n')
        for f in files:
            b, room, idea, motion, wink, note = META[f]
            out.append(f'- **`{f}`** · beat {b} · {room} · {idea} · *Motion:* {motion} · *Sound/wink:* {wink}' + (f' · *Note:* {note}' if note else ''))
    return '\n'.join(out)


if __name__ == '__main__':
    if sys.argv[1:] == ['--md']:
        print(md())
    else:
        build(sys.argv[1], sys.argv[2])
