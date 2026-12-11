#!/usr/bin/env python3
"""Generate the W50 voice takes on RedirHub's paid ElevenLabs account (key in $ELEVENLABS_KEY; never printed).

    python3 generate.py [passage ids...] [--takes 3] [--force]

Same narrator and settings as W46: voice GkP5h0UAcZQ2i4aDPipF ("Sarah"), eleven_v4, stability 0.5, similarity 0.75,
style 0.19, speaker boost, speed 1.0, mp3 44.1 kHz 128 kbps. One generation per passage (2-4 beats); takes differ only
by seed (42, 1042, 2042). previous_text / next_text carry the neighbouring passages when the model accepts them.
Writes takes/pNN-tK.mp3 and takes/pNN-tK.json (ElevenLabs' character timestamps).
"""
import base64, json, os, sys, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, 'takes')
VOICE, MODEL = 'GkP5h0UAcZQ2i4aDPipF', 'eleven_v4'
SETTINGS = {'stability': 0.5, 'similarity_boost': 0.75, 'style': 0.19, 'use_speaker_boost': True, 'speed': 1.0}
SEEDS = [42, 1042, 2042, 3042, 4042, 5042, 6042, 7042, 8042]


def call(body):
    req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128',
                                 data=json.dumps(body).encode(), method='POST',
                                 headers={'xi-api-key': os.environ['ELEVENLABS_KEY'], 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)


def main():
    args = sys.argv[1:]
    n = int(args[args.index('--takes') + 1]) if '--takes' in args else 3
    force = '--force' in args
    start = int(args[args.index('--start') + 1]) if '--start' in args else 0  # e.g. --start 3 --takes 6: takes 4-6 only
    want = [a for a in args if a.startswith('p')]
    P = json.load(open(os.path.join(HERE, 'passages.json')))
    os.makedirs(TAKES, exist_ok=True)
    stitch = True
    for i, p in enumerate(P):
        if want and p['id'] not in want:
            continue
        for k in range(start, n):
            out = os.path.join(TAKES, f"{p['id']}-t{k + 1}.mp3")
            if os.path.exists(out) and not force:
                continue
            body = {'text': p['text'], 'model_id': MODEL, 'voice_settings': SETTINGS, 'seed': SEEDS[k]}
            if stitch:
                if i > 0:
                    body['previous_text'] = P[i - 1]['text']
                if i + 1 < len(P):
                    body['next_text'] = P[i + 1]['text']
            try:
                j = call(body)
            except urllib.error.HTTPError as e:
                msg = e.read().decode()[:300]
                if stitch and ('previous_text' in msg or 'next_text' in msg or 'stitch' in msg.lower()):
                    print('stitching not accepted by', MODEL, '- generating without it:', msg)
                    stitch = False
                    body.pop('previous_text', None); body.pop('next_text', None)
                    j = call(body)
                else:
                    print('FAILED', p['id'], k + 1, e.code, msg); sys.exit(1)
            open(out, 'wb').write(base64.b64decode(j['audio_base64']))
            json.dump({'alignment': j.get('alignment'), 'normalized_alignment': j.get('normalized_alignment'), 'seed': SEEDS[k],
                       'stitched': stitch, 'settings': SETTINGS, 'model': MODEL, 'voice': VOICE}, open(out[:-4] + '.json', 'w'))
            print('wrote', os.path.basename(out), 'stitched' if stitch else 'plain')


if __name__ == '__main__':
    main()
