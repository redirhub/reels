# W50 open questions · pass 3 (2026-12-08)

## V · Voice (Dec 9): unblocked on the paid account **[Leo]**

- **V-1 · Done.** Kris's paid-account key; every take regenerated there (production-notes.md, "Voice (Dec 9)").
- **V-2 · Narrator.** On the paid account the ID is listed as "Sarah", matching W46. Same narrator.
- **V-3 · Pace: Leo to decide.** She reads at ~150-170 wpm; tags don't slow her and we never stretch. The rough cut is
  **4:06** (with the 20 s end screen), not 4:35-4:45. Options: accept her pace; add more room between passages
  (each +0.3 s ≈ +3 s total); or write more script.
- **V-4 · Beats 17-19 (p06) measure flat** in all three takes. Listen at 1:53-2:18; I can re-take that passage.
- **V-5 · Hero takes:** all takes are in `voiceover/takes/` (p01 = beats 1-4, p02 = 5-7, p05 = 14-16, p10 = 28-30).

## M · Music: decided Dec 10 **[Leo: picked]**

Leo picked **"Mysterious Electronic Pulse Beat Instrumental" by UniqueCreativeAudio** (Pixabay,
https://pixabay.com/music/upbeat-mysterious-electronic-pulse-beat-instrumental-250411/, 4:07) for the whole film.
The page showed no Content ID label and no credit request on 2026-12-09. Pixabay refuses downloads from this
session, so Leo downloads the MP3 **and its licence certificate** while signed in, and adds both to
`youtube/01_library/audio/music/` (or sends them in the chat). Then: log it in audio-library.md and
docs/audio-licenses.md, fit and duck it under the voice with `scripts/yt/bed-build.py`, and do an unlisted test
upload before publishing to confirm no Content ID claim.
Research behind the pick (what comparable channels use, other candidates): this session's music report, Dec 9.

## M (pass 3, superseded)

Pixabay blocks automated access from this session, so I couldn't download or audition. Three candidates whose pages
showed **no Content ID notice** in search results (confirm on the page before downloading; save the licence
certificate; not "Soft" by prettyjohn1):

1. Universfield, "Documentary Piano Atmosphere" (2:05): https://pixabay.com/music/modern-classical-documentary-piano-atmosphere-283741/ (warm piano + pads; Universfield's one-shots are already in our library)
2. DesiFreeMusic, "Informative Documentary Score with Gentle Piano Ambience" (1:40): https://pixabay.com/music/modern-classical-informative-documentary-score-with-gentle-piano-ambience-390515/
3. AberrantRealities, "Classy & Curious" (2:09): https://pixabay.com/music/happy-childrens-tunes-classy-amp-curious-246078/ (curious pizzicato; lighter, more playful)

Most "documentary" tracks on Pixabay are Content ID registered (penguinmusic, BoDleasons, Ashot_Danielyan, leberch,
STAROSTIN, PaulYudin, Musictown, The_Mountain): avoided. Leo downloads his pick (or drops it in
`youtube/01_library/audio/music/` with its certificate) and I fit it.

## Still open from earlier passes

- **A · Kris:** Amazon's reversed logo file (A-1). Still pending.
- **X-1 / X-2:** opens on a mystery; ends on the "Where Does It Go?" card. Leo approved the structure; listed for the record.
- **Chapter titles** ("The name that almost was", "What Amazon holds on to") run past the 1-3 word rule; Leo said to
  keep them.

---

# Pass 2 (2026-12-04)

Sources: Leo's Notion pack (rule.md v0.3, the W50 guide, the fact sheet, the Dec 2 audit, "Next-video direction",
the series brief, the script and the pass-2 prompt), and my own traces and registry lookups (re-run Dec 4;
`fact-check-claude.md`). Who answers each item is in brackets. Pass 1's answers that still stand are kept.

## A · Amazon's logo (Kris signs off before publishing)

- **A-1 · Source (pass 2: the reversed logo).** Leo asked for Amazon's official reversed (white) logo. Amazon's US
  Press Center (https://press.aboutamazon.com/logos) serves one itself: the page's own reversed logo file,
  https://assets.aboutamazon.com/59/21/d658597b447d97f8bc9aef3362e0/logo-inverse-1.svg (SVG, 9,749 bytes, last modified
  2025-06-24, sha256 `99ea7b03…1475d2`), white wordmark and orange smile (#FF6200). Saved byte for byte as
  `style-canvas/project/w50v2-assets/amazon-logo-reversed.svg`, placed as an `<img>` on Amazon's dark card. Not
  recoloured, redrawn or split. ⚠️ **[Kris]** It is the file Amazon uses on its own press site, but it is not in that
  page's download list (the list's main logo is the squid-ink PNG for light backgrounds, used in pass 1). Is it fine
  to use, or does Kris want a file from Amazon's brand or trademark team?
- **A-2 · Frames that use it** (always alone on its card, identifying Amazon; never on the sign-off card, never next
  to RedirHub's logo): w50v2-World (board), Hook, Glitch (dimmed whole), OnPurpose, Chosen, Door, Door-Alt, Flip,
  Coin, Twist, Typos, Targeted (as Amazon's row label), Locks, StillAddress. Moves: whole-card fades, rises, push-ins.
- **A-3 · Disclaimer.** The sign-off card says "RedirHub isn't affiliated with Amazon." (30 px).
- **A-4 · The word "amazon".** Never typeset as a stand-in for the logo. It appears only inside domains and URLs
  (amazon.com, amazon.cm, amzon.com…), in the registry's company name ("Amazon Technologies, Inc."), and in the
  sentences "You're not Amazon…" and "What Amazon holds on to". **[Kris]** to confirm the last two are fine.
- **A-5 · Amazon orange.** Leo's clue colour is `#EB6C20`; the official logo files use `#FF6200`. The frames use
  `#EB6C20` for the clue (the tag, the o, the extra e, Amazon's bar in Targeted), never on the logo. **[Leo]** keep
  #EB6C20, or match #FF6200?

## X · The two exceptions to the locked rules **[Leo]**

- **X-1 · The film opens on a mystery, not a promise.** The locked rules ask the first frames to promise the viewer's
  outcome; this series' hook is the mystery itself, as the brief asks.
- **X-2 · The film closes on the "Where Does It Go?" card, not a CTA card.** No QR, no "try RedirHub"; the card asks
  "Which domain next?" and doubles as the 20 s end-screen hold (right half clear).

## F · Facts (details and sources in fact-check-claude.md)

- **F-1 · Beat 14 rewritten (⚠️ for Leo).** The twist: awake.com is Amazon's (MarkMonitor RDAP), registered
  1994-09-20; browse.com was registered the same day with the same registrar and servers but its owner is redacted
  (state CA). The new line (script-deltas.md D-1) says "These names never left" ⚠️ (exact for awake.com, a reading for
  browse.com; the safer "This name never left" is offered) and "Why… we don't know" (no public source). No guess why.
- **F-2 · amazon.cm.** Still not public who holds it (registrar Netcom.cm; Com Laude name servers; whois not reachable
  from here). The frames never say Amazon owns it: Locks says "lands home".
- **F-3 · Beat 20 (D-4).** Krebs (2018-03-29) credits one researcher, Matthew Chambers; "more than a thousand"
  typosquatting domains; visitors "bombarded with malware alerts". The frame names no one and says "malware alerts".
- **F-4 · Beat 21 (D-8).** Zscaler's words are "the top three targeted vendors"; Amazon third at 22.3 %. The frame says
  "most targeted". The voice line "third most impersonated" should change.
- **F-5 · "Registered 1994" (beat 3, D-7).** relentless.com was registered 1994-09-25; when the redirect began is not on
  record (the Wayback Machine was unreachable from this session). OnPurpose shows the registration and "still pointing
  there · Dec 2026", never a redirect date. ⚠️ the voice's "kept it running for decades".
- **F-6 · "Affiliate tag" (beat 13, D-9).** Amazon's help pages call the value an "Associate ID" / "tracking ID",
  passed as `tag=`; "affiliate tag" is common usage. The "-20" suffix was not on the pages read today. ⚠️ wording only.
- **F-7 · 301 advice vs Amazon's 302 (beat 25).** Still open: add half a line to beat 26 ("Amazon's ends in a
  temporary 302; yours should be a 301"). Check 2's viewer asked the same.
- **T · Traces (re-run Dec 4).** Every landing address matches Dec 3 (relentless.com, awake.com and browse.com
  through amzn.to with their tags, bookmall.com's certificate error, the three typos, amazon.cm's 302,
  relenteless.com NXDOMAIN). Amazon answered this server with 503 (bot protection), so the final page loads were not
  seen; the redirects were. **Every trace is re-run before publishing**; the stamp stays "Traced Dec 3, 2026 ·
  Washington, D.C." until then.
- **Map.** Yaoundé (3.87°N, 11.51°E, capital) and Douala (4.06°N, 9.71°E) from Natural Earth populated places;
  Cameroon's outline from Natural Earth 1:50m. ✅

## D · Demo domains **[Leo: approved]**

myoldbrand.com, myretiredproduct.com, mybrandv1.com, mybarnd.com (and mybrnad.com, spare): re-checked Dec 4, still
no registry record and NXDOMAIN. Re-check on the day of publishing.

## P · Product **[Leo / Kris]**

- **P-1 · Pronunciation.** "RedirHub" is re-DIR-hub; add it to the voice's pronunciation dictionary.
- **P-2 · Redirect Checker (beat 26).** Capture the live tool on relentless.com at build time and match it.
- **P-3 · Dashboard (beat 27).** Demo rows, labelled EXAMPLE. Still the weakest window (Check 2's viewer: "reads like
  an ad"). Trimming beat 27 is the script's call.

## S · Style and system **[Leo]**

- **S-1 · Amber.** Retired in pass 2 (Amazon orange is the clue colour); A-5 asks which orange.
- **S-2 · Small text.** rule.md asks for 48 px or more. Under it, on purpose: the trace stamp (30 px), source lines
  (24–28 px), card notes (26–32 px), the disclaimer (30 px), the Checker and Dashboard UI. Check 2's viewer couldn't
  read them at 390 px wide. They are evidence and footnotes, not lines to follow the story by. Raise them, or keep?
- **S-3 · Caveat (OFL).** Used only on the 1994 list (Shortlist). Approved Dec 4.
- **S-4 · Checker additions.** `scripts/yt/keyframes-check.py` gained, besides pass 1's optional settings:
  `CLUE_HEX` (the once-a-frame clue colour, default amber), `NO_DOTS=1` (flags dotted or dashed lines), and text inside
  `[data-bg]` layers (ghost lettering on chapter cards) may reach the edge. No shared reel code changed.
- **S-5 · Mixed object styles.** The flat Storyset computer (Garage) and the 3D Fluent emoji (Phone, FaceDown, Coin,
  Bookmall, Locks, Home301, Checker, ExtraE) are both Leo's locked choices; Check 2's viewer noticed the mix. They
  never share a frame.
- **S-6 · Storyset credit.** "Illustrations by Storyset" must go in the video description (credits.md).

## M · Music **[Leo]**

- **M-1 · Bed.** Not in the library yet: a low documentary bed (generated pad or a licensed track recorded in
  `docs/audio-licenses.md`). No whooshes.
- **M-2 · Silences.** Dead air under "Not a glitch." and the crickets after "Nothing.": check neither reads as a dropout.

## R · Runtime **[Leo]**

- **R-1** ~5:00 at 140 wpm: v2.1's narration with beat 14 at ~19 s (the twist), four 1.2 s chapter breaths and the
  20 s hold. The brief says ~4:54. The shorter twist (D-1) gives back ~6 s; the chapter cards over first words give
  back 4.8 s.

## Anything else I wasn't sure about **[Leo]**

- The Glitch fake-out uses a 3-frame tear. The pass-1 motion grammar said "no glitches"; Leo's review suggested this
  one, so it's the only one, and never a transition.
- The coffin (Phone) may be too much for some viewers; Phone-Alt does the joke in type only.
- Locks (beat 22) is the frame I'd trim if the film needs time back: it repeats Typos (Check 2's viewer said the same).
