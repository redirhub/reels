# Rough-cut checks (§8)

Render: `w50.mp4`

| Check | Result | |
|---|---|---|
| Stream | h264 1920×1080 yuv420p, 60/1 fps; audio aac 48000 Hz; 1513 kb/s | ✅ |
| Constant 60 fps | r = avg = 60/1; 14760 frames for 246.00 s (expected 14760) | ✅ |
| Motion (10 fps, mean frame difference) | no visible motion ≥ 1 s before the end screen: 67.2–68.2 s, 98.8–100.4 s, 105.9–107.4 s, 115.2–117.4 s, 117.5–119.6 s, 198.0–199.1 s; longest wait between scene-level changes: 11.6 s at 1:54.9, 10.5 s at 2:21.9, 8.5 s at 2:06.7 | see report |
| Duplicate frames (mpdecimate) | 3481 of 14760 frames dropped as near-duplicates | info |
| A/V offset | +0.0 ms (1 frame = 16.7 ms) | ✅ |
| Loudness | -15.5 LUFS integrated, true peak -2.2 dBTP (final target −14 / −1, §7) | ✅ |

Contact sheet: `rough-cut/w50-contact-sheet.png` (a frame every 0.5 s).
