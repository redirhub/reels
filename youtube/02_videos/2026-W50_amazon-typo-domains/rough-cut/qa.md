# Rough-cut checks (§8)

Render: `w50.mp4`

| Check | Result | |
|---|---|---|
| Stream | h264 1920×1080 yuv420p, 60/1 fps; audio aac 48000 Hz; 1699 kb/s | ✅ |
| Constant 60 fps | r = avg = 60/1; 9900 frames for 165.00 s (expected 9900) | ✅ |
| Frozen picture (freezedetect, 0.6 s) | 59 hold(s): 9.9–12.5 s, 12.5–14.6 s, 17.9–18.8 s, 21.9–23.3 s, 23.3–26.7 s, 26.7–27.9 s, 28.1–29.1 s, 29.4–30.6 s, 31.0–31.6 s, 31.6–32.8 s, 32.8–33.4 s, 34.2–36.4 s, 36.4–38.4 s, 38.6–39.2 s, 39.2–40.0 s, 41.4–42.5 s, 42.5–44.4 s, 45.0–46.7 s, 47.0–48.3 s, 54.0–57.5 s, 57.5–58.3 s, 59.2–60.0 s, 60.0–62.2 s, 63.2–64.2 s, 64.2–65.7 s, 66.7–68.0 s, 68.7–70.2 s, 70.2–71.2 s, 72.9–73.7 s, 74.2–76.7 s, 77.5–79.2 s, 79.2–82.5 s, 85.3–87.5 s, 87.5–90.0 s, 91.4–94.2 s, 94.2–97.6 s, 98.6–101.0 s, 101.8–103.6 s, 105.0–107.7 s, 108.0–109.2 s, 109.2–111.1 s, 113.3–115.8 s, 117.3–118.6 s, 118.8–120.0 s, 120.0–120.7 s, 120.7–122.0 s, 123.2–124.2 s, 124.2–126.1 s, 126.1–127.3 s, 127.6–128.3 s, 128.3–128.9 s, 128.9–133.7 s, 134.1–138.2 s, 139.6–141.5 s, 142.1–144.7 s, 145.7–147.3 s, 148.0–149.9 s, 151.2–152.3 s, 152.3–154.2 s | see below |
| Duplicate frames (mpdecimate) | 4813 of 9900 frames dropped as near-duplicates | info |
| A/V offset | +0.0 ms (1 frame = 16.7 ms) | ✅ |
| Loudness | -15.6 LUFS integrated, true peak -2.8 dBTP (final target −14 / −1, §7) | ✅ |

Contact sheet: `rough-cut/w50-contact-sheet.png` (a frame every 0.5 s).
