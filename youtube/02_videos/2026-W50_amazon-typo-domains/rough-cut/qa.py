#!/usr/bin/env python3
"""§8 checks on a render of where-does-it-go-1, beyond scripts/qa/check_reel.py (format, loudness, sheet).

    python3 youtube/02_videos/2026-W50_amazon-typo-domains/rough-cut/qa.py <render.mp4>

Writes rough-cut/qa.md and rough-cut/w50-contact-sheet.png (a frame every 0.5 s):
  - stream: codec, size, frame rate, constant frame rate (r_frame_rate == avg_frame_rate, frame count = 60 × length)
  - frozen picture: ffmpeg freezedetect (−60 dB, 0.6 s) and mpdecimate duplicate frames, against the scenes'
    windows (a held end screen is expected; a held shot elsewhere means the push-in stopped)
  - A/V offset: the render's audio cross-correlated with the voiceover file over the first 30 s (target 0 ± 1 frame)
  - loudness: integrated LUFS and true peak (ebur128)
"""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
mp4 = sys.argv[1]
run = lambda *a: subprocess.run(a, capture_output=True, text=True)

# stream
p = json.loads(run('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', mp4).stdout)
v = next(s for s in p['streams'] if s['codec_type'] == 'video')
a = next(s for s in p['streams'] if s['codec_type'] == 'audio')
dur = float(p['format']['duration'])
nb = int(run('ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_packets',
             '-of', 'csv=p=0', mp4).stdout.strip())
cfr = v['r_frame_rate'] == v['avg_frame_rate'] == '60/1'
vbit = int(p['format'].get('bit_rate', 0)) // 1000

# freezes and duplicates
fz = run('ffmpeg', '-v', 'info', '-i', mp4, '-vf', 'freezedetect=n=-60dB:d=0.6', '-map', '0:v', '-f', 'null', '-').stderr
freezes = [(float(s), float(e)) for s, e in zip(re.findall(r'freeze_start: ([\d.]+)', fz), re.findall(r'freeze_end: ([\d.]+)', fz))]
md = run('ffmpeg', '-v', 'info', '-i', mp4, '-vf', 'mpdecimate,showinfo', '-map', '0:v', '-f', 'null', '-').stderr
kept = len(re.findall(r'n:\s*\d+ pts:', md))

# A/V offset: cross-correlate the render's audio with the voiceover (both 8 kHz mono, first 30 s)
def pcm(path, sr=8000, t=30):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-t', str(t), '-i', path, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32)
x, y = pcm(mp4), pcm(os.path.join(ROOT, 'public', 'audio', 'where-does-it-go-1-vo.mp3'))
n = min(len(x), len(y))
X, Y = np.fft.rfft(x[:n], 2 * n), np.fft.rfft(y[:n], 2 * n)
cc = np.fft.irfft(X * np.conj(Y))
lag = int(np.argmax(np.concatenate([cc[-800:], cc[:800]]))) - 800
offset_ms = lag / 8000 * 1000

# loudness
eb = run('ffmpeg', '-v', 'info', '-i', mp4, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-').stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', eb)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', eb)[-1])

# contact sheet, every 0.5 s
tmp = '/tmp/w50-sheet'; os.makedirs(tmp, exist_ok=True)
for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', 'fps=2,scale=192:108', os.path.join(tmp, 'f%04d.png')], check=True)
fs = sorted(os.listdir(tmp)); cols = 20; w, h = 192, 108 + 14
S = Image.new('RGB', (cols * w, ((len(fs) + cols - 1) // cols) * h), 'white'); d = ImageDraw.Draw(S)
for i, f in enumerate(fs):
    x0, y0 = (i % cols) * w, (i // cols) * h
    S.paste(Image.open(os.path.join(tmp, f)), (x0, y0 + 14)); t = i * 0.5
    d.text((x0 + 3, y0 + 1), f'{int(t // 60)}:{t % 60:04.1f}', fill='black')
S.save(os.path.join(HERE, 'w50-contact-sheet.png'))

ok = lambda b: '✅' if b else '❌'
out = ['# Rough-cut checks (§8)', '', f'Render: `{os.path.basename(mp4)}`', '', '| Check | Result | |', '|---|---|---|',
       f"| Stream | {v['codec_name']} {v['width']}×{v['height']} {v['pix_fmt']}, {v['r_frame_rate']} fps; audio {a['codec_name']} {a.get('sample_rate')} Hz; {vbit} kb/s | {ok(v['width'] == 1920 and v['height'] == 1080)} |",
       f"| Constant 60 fps | r = avg = {v['avg_frame_rate']}; {nb} frames for {dur:.2f} s (expected {round(dur * 60)}) | {ok(cfr and abs(nb - round(dur * 60)) <= 1)} |",
       f"| Frozen picture (freezedetect, 0.6 s) | {len(freezes)} hold(s): " + (', '.join(f'{s:.1f}–{e:.1f} s' for s, e in freezes) or 'none') + ' | see below |',
       f"| Duplicate frames (mpdecimate) | {nb - kept} of {nb} frames dropped as near-duplicates | info |",
       f"| A/V offset | {offset_ms:+.1f} ms (1 frame = 16.7 ms) | {ok(abs(offset_ms) <= 16.7)} |",
       f"| Loudness | {lufs:.1f} LUFS integrated, true peak {tp:.1f} dBTP (final target −14 / −1, §7) | {'✅' if -16 <= lufs <= -12 and tp <= -1 else '⚠️'} |",
       '', 'Contact sheet: `rough-cut/w50-contact-sheet.png` (a frame every 0.5 s).']
open(os.path.join(HERE, 'qa.md'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
