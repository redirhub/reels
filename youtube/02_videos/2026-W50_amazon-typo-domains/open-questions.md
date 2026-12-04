# W50 open questions · Where Does It Go? #1 · relentless.com (key-frame pass, 2026-12-04)

Sources: Leo's Notion pack (rule.md v0.3, the W50 guide, the W50 fact sheet, the Dec 2 audit, "Next-video
direction", the series brief and the script; the pack's **Dec 4 decisions** win over older sub-pages), the brief,
and my own traces and registry lookups (`fact-check-claude.md`). Who answers each item is in brackets.

## A · Amazon's logo (Kris signs off before publishing)

- **A-1 · Source.** Amazon US Press Center, Logos (https://press.aboutamazon.com/logos, the main "Amazon" logo).
  File: https://assets.aboutamazon.com/2e/d7/ac71f1f344c39f8949f48fc89e71/amazon-logo-squid-ink-smile-orange.png,
  PNG 6110 × 2047, 103,221 bytes, last modified 2024-08-22, sha256
  `5d26b516f9cf43e65c114ea65369c6fb209e4528678ad7c1d7d67623cbd3efab`. Saved unaltered as
  `style-canvas/project/w50-assets/amazon-logo.png` and placed as an `<img>` on a white card: never redrawn,
  recoloured or split. The press page has no SVG and no one-colour version; non-press use points to Amazon's
  Trademarks page, which I couldn't read from here. **[Kris]**: is the press-kit file fine for this use, or does
  Amazon's trademark page require something else?
- **A-2 · Frames that use it** (always alone on its own card, identifying Amazon; never on the sign-off card, never
  next to RedirHub's logo): w50-World (board), w50-Hook, w50-OnPurpose, w50-Chosen, w50-Door, w50-Flip,
  w50-Commission (Amazon as the destination of both landing addresses), w50-Typos, w50-Impersonated, w50-StillAddress. Moves: whole-logo fades, rises and push-ins only.
- **A-3 · Disclaimer.** The sign-off card carries "RedirHub isn't affiliated with Amazon." (24 px, under the logo).

## X · The two exceptions to the locked rules **[Leo]**

- **X-1 · The film opens on a mystery, not a promise.** The locked rules ask the first frames to promise the
  viewer's outcome; this series' hook is the mystery itself (relentless.com → Amazon), as the brief asks.
- **X-2 · The film closes on the sign-off card, not a CTA card.** No QR, no "try RedirHub": the sign-off asks
  "Which domain next?" and doubles as the 20 s end-screen hold (right half clear).

## F · Facts: where my traces differ from the Notion fact sheet **[Leo]**

Every claim was rechecked on 2026-12-04 (curl from this session's server, Google DNS, Verisign and MarkMonitor RDAP,
published sources). Details: `fact-check-claude.md`.

- **F-1 · Beat 14 is not supported (❌).** The fact sheet marks "these two names now earn money for someone else" ✅.
  RDAP shows **awake.com is registered to Amazon Technologies, Inc.** (Hostmaster, Amazon Legal Dept.); browse.com is
  redacted but sits on the same MarkMonitor name servers with the same 2027-04-16 expiry as Amazon's own domains.
  Who holds an Associates tag is not public. The frames stay neutral (Commission: "Paid to the tag's owner",
  "whose? not public"; no owner shown or implied), but **the voice line still says it**. Proposed rewrite in
  `script-deltas.md` D-1.
- **F-1b · Beat 16 follows from it.** "A domain you let go… starts working for someone else": true in general, but
  Amazon didn't let awake, browse or bookmall go (all three are still registered to or managed like Amazon). LetGo
  uses generic cards ("a name you keep", "a name let go") so the picture doesn't pin it on them. Proposed bridge
  line in D-2.
- **F-1c · Chapter 2's title.** "The names that got away" implies they got away; on screen it's "The names with a
  tag" (D-3).
- **F-2 · amazon.cm (beat 19, Locks).** It forwards to Amazon (302 → http://www.amazon.com → 301 → https), but its
  registrant isn't public (Netcom.cm registrar; Com Laude name servers, a brand-protection registrar). The film never
  says Amazon owns it; Locks shows it as kept because it lands home. ⚠️
- **F-3 · Beat 20, "researchers found".** KrebsOnSecurity (2018-03-29) credits **one researcher** (Matthew
  Chambers): "more than a thousand" typosquatting .cm domains, visitors "bombarded with malware alerts and other
  misleading messages". "Fake virus warnings" is a fair plain-English reading; "a researcher found" is exact (D-4).
- **F-4 · Beat 21.** Zscaler ThreatLabz (2024-09-10): "Google, Microsoft, and Amazon emerged as the top three
  targeted vendors" (28.8 %, 23.6 %, 22.3 % of typosquatting and brand-impersonation instances). "Third most
  impersonated brand" holds; the frame's source line names Zscaler.
- **F-5 · Beat 9, "Thirty years later".** relentless.com was registered 1994-09-25: 32 years. On screen "30+ YEARS
  LATER"; proposed voice "More than thirty years later" (D-5).
- **F-6 · Beats 12–13.** Amazon Associates help: links carry "&tag=(your store/tracking ID)"; "-20" is added to every
  US Associate ID. The script's wording holds. ⚠️ only because the help page is the source, not a statement about
  these two names.
- **F-7 · 301 advice vs Amazon's 302 (beat 25).** relentless.com goes 301 (http → https) then **302** to Amazon, and
  the Checker frame shows it; three beats later the voice says "a permanent redirect, a 301". Not wrong (a 302 is
  Amazon's choice; a 301 is the advice for names you keep for good), but an IT viewer may call it out. Options:
  (a) leave it; (b) add half a line to beat 26, e.g. "…the same one we used for this video. Amazon's ends in a
  temporary 302; yours should be a 301."; (c) trace a different name in the Checker. I'd pick (b). **[Leo]**
- **T-1 · relentless.com trace.** 301 → https://relentless.com → 302 → https://www.amazon.com/. Matches the sheet.
  The Hook shows the hop as a dot (no codes in the first 3 s); the Checker frame shows the three steps (301, 302, 200).
- **T-2 · bookmall.com trace.** 301 → https://bookmall.com, whose certificate is for an unrelated host: a browser
  stops on a **privacy error** before it ever sees the 404. The sheet says "an error page", which is right; the frame
  says "Error page". If Leo wants the exact one, "Privacy error" is the truthful label.
- **T-3 · amaozn.com.** 301 → https://amaozn.com → 302 → Amazon (the sheet lists it as one hop). Amazon-owned (RDAP).
- **T-4 · amzon.com, amazn.com.** Same pattern as amaozn.com; Amazon-owned since 1997–98.
- **T-5 · relenteless.com.** NXDOMAIN on Google and Cloudflare DNS; Verisign RDAP 404: never registered. Matches.

## D · Demo domains (beats 23–27), DNS-checked 2026-12-04 **[Leo: approved]**

On screen: **myoldbrand.com, myretiredproduct.com, mybrandv1.com, mybarnd.com**, all NXDOMAIN (and mybrnad.com,
spare). Not used because they're registered: mybrand.com, mybrandd.com, mybrandapp.com, mybrandlabs.com,
mybrandlegacy.com, mybrandhq.com. The home card says "your website", never a real site.

## P · Product **[Leo / Kris]**

- **P-1 · Pronunciation.** "RedirHub" is said re-DIR-hub (confirmed on W46); add it to the voice's pronunciation
  dictionary before recording beats 27 and 31.
- **P-2 · Redirect Checker (beat 26).** Drawn from the real tool's layout (input, Check, one row per hop with its
  code). At build time, capture the live page (redirhub.com/redirect-checker) on relentless.com and match it.
- **P-3 · Dashboard (beat 27).** The analytics card shows only what the dashboard has (Domains/Tags tabs, clicks per
  domain); demo rows, labelled EXAMPLE.

## S · Style and system **[Leo]**

- **S-1 · Amber.** rule.md v0.3 says `#e49426`; the brief and `src/remotion/brand/tokens.ts` say `#E59426`. The frames
  use #E59426 (the token). One should change.
- **S-2 · Small text.** rule.md v0.3 asks on-screen text of 48 px or more. Exceptions here (raised at Gate 4): the
  trace stamp (32 px), hop codes (28 px), the notes on cards (28–34 px), the source line (32 px), the disclaimer (30 px). Each is a stamp or a
  footnote, not a line the viewer must read to follow the story.
- **S-3 · Caveat (OFL).** The only handwriting face, only inside the 1994 props (`data-hand`): the whiteboard and the
  notepad. Approved by Leo (Dec 4). File: `style-canvas/caveat.woff2` (Latin subset, Google Fonts).
- **S-4 · Checker additions.** `scripts/yt/keyframes-check.py` gained optional settings (HAND_FONT, HAND_FONT_FILE,
  EXTRA_HEX), finds the preinstalled headless shell by itself, and adds a `<base href>` so frames' images load. No
  shared reel code changed. Approved by Leo (Dec 4).
- **S-5 · Map.** Natural Earth 1:110m countries (public domain), cached as `style-canvas/africa-map.json`.

## M · Music and sound (next step, not done here) **[Leo]**

- **M-1 · Bed.** A low documentary bed: a generated pad (`"kind": "pad"`) or a licensed track recorded in
  `docs/audio-licenses.md`. No whooshes and no "fixed" chime (see w50-Sound).
- **M-2 · Silence after "Nothing."** The bed drops out for ~1 s; check it doesn't read as a dropout.

## R · Runtime **[Leo]**

- **R-1** Estimated at 140 wpm: 4:29.7 of narration + four 1.2 s chapter-card breaths + a 20 s hold = **~4:54.5**
  (the brief says ~4:50). If the
  four breaths are too long, the cards can sit over each chapter's first words instead (−4.8 s).
