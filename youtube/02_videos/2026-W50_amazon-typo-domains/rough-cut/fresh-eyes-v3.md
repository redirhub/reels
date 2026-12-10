# Fresh-eyes review: W50 v3 render (w50.mp4, 2:45)

Method: 1 fps contact sheets of the whole film, 5-60 fps strips around every transition, and full-res stills at each beat, checked against the word times in `voiceover/timings.json`. Frames are in `/tmp/claude-0/s/424195520900/scratchpad/fresh3/`.

## Ranked findings (most important first)

1. **1:30.6–1:32.6 (90.6–92.6 s): the payoff for the .cm detour happens off screen.** VO: "Even amazon dot C-M takes you home." The camera pulls back to the typo fan, but the amazon.cm chip sits outside the frame. All you see is a teal thread coming in from the bottom-right corner. The chip doesn't appear until 1:52.5, 20 s later and unlabelled. On the same pull-back, the map turns out to be a rectangle: its hard top and left edges show at 90.2–90.6, its corner (with "Cameroon" cut off) sits bottom-right at 91.0, and a faint map corner stays there until about 97 s. *Why it matters:* this line is why the 24-s Cameroon/security passage exists, and the viewer never sees it land. *Fix:* frame amazon.cm and its thread arriving at the Amazon card, at 90.6 s when "amazon" is said. Hold it about 1.5 s with the thread turning teal, then pull back. Fade out the map plane or give it soft edges before the camera leaves it.

2. **2:24.9–2:30 (145–150 s): the reward frame cuts off the viewer's own names.** The headline loses "You're not A" and then its "Y". The chips lose their first letters ("yoldbrand.com", "yretiredproduct.com", "ybarnd.com"), and the captions are cut too ("n old brand", "oduct you retired"). Meanwhile "your site" and the RedirHub logo float in the empty right half. Just before that, from 2:19–2:24.9 (139–145 s), the 404 card hangs half-visible at the left edge ("found") for about 6 s while the Redirect Checker holds. *Why it matters:* this is the product moment, and it looks mis-framed. *Fix:* frame the cluster (names + threads + "your site") inside the safe area, either by panning about 250 px left or scaling the cluster to 85%. Move the 404 card fully off screen, or fade it out, before the Checker settles.

3. **1:13.8–1:16.5 (73.8–76.5 s): the card reads "2018 · A security researcher found 0 .cm lookalike domains" for 2.7 s.** The count only starts at 76.6, after she has said "found more than a thousand" (76.34). *Why it matters:* the screen states the opposite of the voice. *Fix:* keep the number hidden (or show "—") until 76.3, then count up quickly, or start at 1,000+ outright.

4. **1:24–1:30 (84–90 s): a global statistic is laid over the Cameroon map.** The Zscaler 2024 "most-copied brands" chart (Google 28.8 / Microsoft 23.6 / Amazon 22.3) sits next to the big "Cameroon .cm" title, so it reads as .cm data, which it isn't. The card subtitle and its footnote also describe the data differently ("lookalike and typo domains" vs "typosquatting and brand-impersonation cases"). The whole map passage, 72–90 s, is also an 18-s locked-off shot with a side card swapping content: the most "slideshow" stretch left in the film. *Fix:* move the camera off the map (or fade the map and title to about 20%) when "And in 2024" starts at 84.1. Make the subtitle match the source wording. Add a slow push-in or drift across the map during 72–84.

5. **0:49–0:58.3 (49–58 s): the Amazon card is cut off at the right edge for about 9 s.** Its logo reads "amaz". This runs through the thesis line, "Whoever holds it decides where they go." The relentless.com → Amazon composition has also been on screen for about 27 s by now (9–19, 41–58), and 53–58.5 changes little (only the pulse dot moves). *Fix:* reframe so the whole card is in view, or pan to it at "end up" (55.5). Cut the hold before "Amazon knows this" (56.4) and start the typo fan there.

6. **0:31.5–0:34 (31.5–34 s): glyph collision in the bubble.** The closing quote mark and the "?" are drawn on top of each other in “Cadaver?” for the whole hold. *Why it matters:* it's a typo in a big hero bubble. *Fix:* use “Cadaver?” with normal spacing, or drop the closing quote.

7. **0:18.0–0:21.3 (18–21.3 s): the opening question and the series title barely hold.**
   - "Why keep a word it never used?" is complete for only about 1.4 s before it fades (the rule wants 3.3 s). It builds word by word from 15 s, so this is borderline.
   - The series card ("A series about famous domains / Where Does It Go? / #1 · relentless.com", about 10 words, so 4.3 s needed) is readable for about 1.2 s. A 0.3-s tilt down the thread then takes it away.
   - It plays in the voice's 2.6-s gap (18.6–21.2), so there is time.

   *Fix:* hold the question to about 19.8 s, then hold the title about 2.5 s. Or keep the title up over "Because in 1994," (21.2–22.5).

8. **0:40.6–0:40.95: two "relentless.com" chips on screen at once.** One is on the thread and one is just below it, overlapping, and they snap into one. A visible glitch right on "He picked Amazon instead." *Fix:* animate the one chip from the registry card onto the thread instead of cross-fading two copies.

9. **1:04.6–1:06.0 (64.6–66 s): "All 11 held by Amazon / registry checked Dec 10, 2026" is unreadable.** Three teal threads run straight through the text, and it is visible for about 1.3 s (the rule wants about 3.7 s). The claim itself is backed by the Dec 10 fact-check table. *Fix:* move the label clear of the threads (for example above the card) and start it at "because" (64.1). Hold it about 3 s, which means delaying the whip to amazon.com by about 1 s.

10. **1:41.6–1:44.7 (101.6–104.7 s): the twist has no visual clue.** She says "relentless one S short", but "relentles.com" is typed in plain black with nothing marking the missing S. In the overview at 112 s the only marker is a faint grey-blue "s", which marks the remaining S, not the missing one. Earlier, at 60–61 s, the dropped and swapped letters in the Amazon typos are highlighted in light blue. Only the .com → .cm "o" (66–68 s) uses orange. *Fix:* use orange for every "the letter that changed" moment: a small orange gap or caret where the S is missing in the address bar and on the for-sale page, and orange for the dropped and swapped letters at 60–61 s.

11. **2:03–2:14 (123–134 s): "Your names" goes back to a static bullet list.** The headline and three chips sit on the left, and the right 65% of the frame is empty for about 11 s. "Someone still types them" (130.9) gets no on-screen action, even though the film already has a typing motif (49–52 s). *Fix:* keep the camera moving along the thread. Have typing bars hit each chip at 130.9, and draw the threads out toward "?" from there instead of all at once at 133.9.

12. **0:00–0:01.9: slow hook.** The first 2 s are an empty white "New Tab" ("Search or type a URL") with a cursor. On YouTube, that is the frame that decides retention. *Fix:* open with the first letters already typed (or start the typing at 0.3 s) so the first frame already hints at the destination.

13. **Stray or half-visible elements during holds:**
    - 66.2–71.8 s: three chip end-caps stick out of the left edge.
    - 71.3–71.9 s: the map slides up as a hard-edged rectangle.
    - 112–116 s: the Amazon cluster is cut off at the top (amazonn.com, amaon.com and amzon.com off frame), "1994" is cut off at the left edge, and the left third is empty.
    - 111.3 s: a grey thread stub at the left edge.

    *Fix:* clear the left edge before the amazon.com hold, soften the map's edges, and frame the overview to include the whole top cluster.

14. **Small and low-contrast text.** Mostly fine as citations, but some carry spoken claims:
    - "0 of 4 lead to Amazon" (about 20 px, 114–122 s) carries "Not one leads to Amazon", so it deserves about 32 px.
    - "On the market." (110.6 s) is light grey on light grey.
    - The 301/302 badges on the thread are dim blue on navy.
    - Footnotes at 13–16 px: "registry and traces checked…", "FAKE ALERTS · ILLUSTRATION", the Zscaler line.

    These will not read on a phone.

15. **Colour roles.** The relentless.com → Amazon thread stays blue all film, even though it is the one that "lands home". Its own label, "KEPT SINCE 1994", is teal, and the typo threads into Amazon are teal. *Fix:* turn that thread teal at 41.98 ("But he never let relentless go"). Red is used consistently for dead ends: the Cadabra strike-through, fake alerts, NOT AMAZON, 0 of 4, 404, and the red "?" at 146.

16. **1:38–1:41 (98–101 s): the question mark sits on the wrong thing.** The "?" hangs over relentless.com, which the viewer has already seen land on Amazon. The question is about its spellings. *Fix:* spawn two or three faint ghost spellings ("relentles?.com") around it and put the "?" on those.

17. **Motion.** The 0.3–0.4 s whip-pans read as one consistent style: 21.3, 65.9→66.2 (fan → giant amazon.com), 101.2→101.6 (fan → browser), 122.2→122.8, 138.6→139.0. The two long-distance ones (65.9, 101.2) feel abrupt, though. *Fix:* stretch those two to about 0.6 s with ease-in-out, or put a brief motion-blurred thread run in between.

18. **Brand (borderline, not a violation).** RedirHub first appears at 138.6 s ("We're RedirHub", 138.68), which is correct. Amazon appears as its real logo everywhere. Two places to watch:
    - 66–71 s: the giant lowercase white "amazon.com" with an orange "o" reads close to the Amazon wordmark minus the smile. Setting it inside an address bar or a domain chip would make it unmistakably a URL.
    - 105–122 s: the red "NOT AMAZON" stamp sets the brand word as a graphic.

    Both are defensible, but worth a second look.

19. **Factual nits:**
    - 134–150 s: myretiredproduct.com shows "404 Page not found", but the fact sheet says the demo names are unregistered. An unregistered domain gives "site can't be reached", not a 404. Fine as illustration, or use "Can't be reached".
    - The padlock means "owned / guarded" at 95 s and "HTTPS" at 149 s.
    - The Redirect Checker mock (139–145 s) should match the real tool's UI (AGENTS.md: product UI mirrors the real product). I couldn't verify that from here.

20. **Minor polish:**
    - 33–40 s: the "NEW NAMES?" card is grey placeholder bars apart from Relentless, so it looks unfinished.
    - 39.2–40.5 s: "REGISTERED · SEP 25, 1994" holds only about 1.3 s.
    - 28.3 s: a sparkle covers the "C" of "abraCadabra".
    - 73–90 s: the "Douala" label collides with the coastline.
    - From 151 s: the end-screen eyebrow repeats the title ("WHERE DOES IT GO? · #1 …" above "Where Does It Go?").

**Overall, for a first-time viewer.** The story reads clearly in the two browser passages (0–9 s and 101–111 s) and the Cadabra gag. There are three places they could get bored or lost:
- 49–58 s: the same composition again, with abstract typing bars.
- 66–90 s: the Cameroon/security detour. It is a static infographic, and its payoff (amazon.cm comes home) is never shown, so it feels like a tangent.
- 123–134 s: the static list.

Fixing #1, #2 and #3 removes the moments that would look like errors to a careful viewer. #4 and #11 are the remaining "slideshow" stretches.

## What works

- The real browser action carries the film. The typed relentless.com lands on Amazon with the actual 301 → 302 chain, and relentles.com lands on a for-sale page that gets a "NOT AMAZON" stamp. Both are synced to her words within about 0.3 s.
- The 1994 passage is witty and well timed. "Cadabra" types in, picks up "abra", travels down a phone squiggle into "Cadaver?", and gets struck through, then Relentless arrives on the list and is registered. It is real animation, not cards.
- The typo fan is the clearest image in the film. Each typo threads into the one Amazon card and gets a padlock, so "Amazon guards every way you could mistype its name" is understood at a glance. The orange "o" dropping out of .com is the single-clue idea at its best.
