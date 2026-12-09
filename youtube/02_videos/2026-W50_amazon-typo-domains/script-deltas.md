# W50 script deltas

## Pass 3 · script v2.2 (2026-12-08)

`script.md` is now **v2.2**. v2.1 (Leo, 2026-12-03) is quoted word for word in the table. Every v2.2 line is ✅
in `fact-check-claude.md` (pass 3) before it is recorded.

| Beat | v2.1 | v2.2 | Why / source |
|---|---|---|---|
| 3 | "…and kept it running for decades." | "…and hasn't let this name go since 1994." | Leo's line. relentless.com created 1994-09-25 (Verisign RDAP, re-checked Dec 8); the redirect's start isn't on record |
| 6 | "Then the company's lawyer pointed out a problem…" | unchanged | ✅ Brad Stone, *The Everything Store* (2013), ch. 2: "Todd Tarbert, Bezos's first lawyer… over the phone, people tended to hear the name as Cadaver"; quoted by CNBC (2019-07-05) and CSMonitor (2013-11-04) |
| 9 | "Thirty years later…" | "More than thirty years later…" | 32 years (D-5) |
| C heading | "The names that got away" | "The other names" | Leo: keep pass 2's titles |
| 13 | "That's an Amazon affiliate tag." | unchanged | Amazon's Associates help calls the value an "Associate ID" / "tracking ID", passed as `tag=`. Leo: keep the plain spoken word "tag" |
| 14 | "Amazon doesn't need to pay itself… earn money for someone else…" | "So who's collecting? We looked up who holds awake dot com… Amazon. The tag is on Amazon's own door. Why it's there… we couldn't find out." | Leo's exact wording. RDAP Dec 8: awake.com registrant Amazon Technologies, Inc. Nothing said about browse.com's holder (redacted) |
| 16 | "A domain you let go doesn't stop working… It starts working for someone else." | "A name you let go doesn't just disappear… someone else can pick it up." | Leo's line (the names didn't get away; bookmall.com goes nowhere) |
| 20 | "researchers found… got fake virus warnings" | "a security researcher found… were bombarded with malware alerts" | KrebsOnSecurity 2018-03-29: one researcher (Matthew Chambers); "bombarded with malware alerts" |
| 21 | "the third most impersonated brand" | "among the top three targeted brands" | Zscaler ThreatLabz 2024-09-10: "the top three targeted vendors" |
| 23-27 | 121 words (~52 s) | 75 words (~34 s, estimate) | Leo: 35 s or less. Honest exit (26) and one RedirHub line (27, Leo's suggestion) kept |
| 25 | "…a 301… and the padlock showing." | "Point each one home, with a permanent redirect… a 301." | The padlock moves to 27; Amazon's real chain (301 → 302 → 200) stays on screen in the Checker |

Voice-only spellings (not on screen): "301" → "three-oh-one"; "RedirHub" → "Redir Hub" (W46's alias); delivery tags
"softly"/"quiet" → "gently"/"calm" (W46: "[softly]" was performed as a whisper). `voiceover/make_passages.py`.

---

## Passes 1 and 2 (2026-12-04)

`script.md` is v2.1 (Leo, 2026-12-03), word for word: nothing has been changed in it. These are the changes the
frames propose. Each one is Leo's call. **No voice is recorded until the ⚠️ and ❌ items here are settled.**

## Pass 2 · the twist (beat 14, D-1 updated) ⚠️ for Leo's approval

The old line ("it looks like these two names now earn money for someone else") is ❌: not supported. The registry
says the opposite, and that is the better story: the "other names" never left Amazon, and the tag sits on Amazon's
own redirect.

**v2.1 (14):** [dry, knowing] Amazon doesn't need to pay itself a commission… [pause] So it looks like these two
names now earn money for someone else, every time someone shops through them.

**Proposed (14, two frames: WhoPaid → Twist):**

> [dry, knowing] Amazon doesn't need to pay itself a commission… [pause] So whose names are these now?
> [pause, flat, surprised] We looked up awake dot com. [pause] Amazon owns it. It has since 1994.
> [beat] Browse dot com was registered the same day, with the same registrar.
> [slow] These names never left. [pause] So why is there a tag on Amazon's own redirect? [pause] We don't know.

The first draft asked "So who gets paid?"; the fresh-eyes viewer (review.md, Check 2) felt cheated when the answer was
"not public". The question is now one the twist answers (Amazon), and the tag stays an honest open question.

| Part | Status | Source |
|---|---|---|
| "We looked up awake dot com… Amazon owns it" | ✅ | MarkMonitor RDAP, Dec 4: registrant Amazon Technologies, Inc. (Hostmaster, Amazon Legal Dept.) |
| "It has since 1994" | ✅ registration; ⚠️ ownership history | Verisign RDAP: created 1994-09-20. RDAP shows today's holder, not past ones; "registered in 1994 and held by Amazon today" is the exact version if Leo wants no inference |
| "Browse dot com was registered the same day… same registrar" | ✅ | Verisign RDAP: created 1994-09-20, MarkMonitor, same name servers (ns1/ns3.markmonitor.com), same IP as awake.com, same 2027-04-16 expiry. Its owner is **redacted** (state CA), so the line never says Amazon owns it |
| "These names never left" | ⚠️ | True for awake.com (✅). For browse.com it is the reading of the evidence above, not a record. Safer: "This name never left." The frame shows browse.com as "Owner: hidden" either way |
| "a tag on Amazon's own redirect" | ⚠️ | awake.com (Amazon's) answers 301 → amzn.to/293jMIb → amazon.com/…&tag=awake.com-20 (trace Dec 3, re-run Dec 4). amzn.to is Amazon's short-link domain (Amazon's AWS name servers). So the redirect is on Amazon's own name; who configured it is not public |
| "Why?… We don't know." | ✅ | No public source says why. Who holds the `awake.com-20` tag is not public. The line does not guess |

~45 words, about 19 s with the pauses (v2.1: ~13 s). Runtime ≈ 5:00 (R-1).

**A shorter cut, if Leo wants the old length:** "So whose names are these now? [pause] We looked it up. Awake dot com
still belongs to Amazon. It never left. [pause] Why it carries a tag… we don't know." (~32 words, ✅ throughout.)

## Pass 2 · other changes

| # | Beat | v2.1 | Proposed | Why |
|---|---|---|---|---|
| D-4 | 20 | "In 2018, researchers found more than a thousand dot C-M domains, waiting for exactly that slip. People heading for Walmart, Chase or Costco… got fake virus warnings instead." | "In 2018, **a security researcher** found more than a thousand dot C-M domains, waiting for exactly that slip. People heading for Walmart, Chase or Costco… got **bombarded with malware alerts** instead." | KrebsOnSecurity, 2018-03-29: one researcher (Matthew Chambers) found it; "more than a thousand so-called 'typosquatting' domains"; chase[dot]cm, costco[dot]cm, walmart[dot]cm are named; visitors are "bombarded with malware alerts and other misleading messages". The frame (a clipping) names no one and says "malware alerts" |
| D-8 | 21 | "Amazon was the third most impersonated brand." | "Amazon was **one of the three most targeted brands**." (or "the third most targeted") | Zscaler ThreatLabz, 2024-09-10: "Google, Microsoft, and Amazon emerged as the top three targeted vendors" (28.8 %, 23.6 %, 22.3 % of typosquatting and brand-impersonation instances). "Impersonated" is used there for industries, not for the ranking. The frame shows the three bars and says "most targeted" |
| D-7 | 3 | "…and kept it running for decades." | "…and has held on to it for more than thirty years." | The registration (1994-09-25) is on record; when the redirect started is not (Wayback Machine unreachable from here). OnPurpose shows the registration and "still pointing there · Dec 2026", never a redirect date. ⚠️ until Leo picks |
| D-9 | 13 | "That's an Amazon affiliate tag." | keep, or "That's an Amazon Associates tag." | Amazon's own help calls the value an "Associate ID" / "tracking ID", sent as `tag=`. "Affiliate tag" is common usage, not Amazon's term; it is the plain-English version for viewers. The "-20" suffix wasn't on the help pages read today (pass 1 had it, F-6). ⚠️ wording only |
| D-10 | 15 | "And a third early name, bookmall dot com, now goes nowhere. It ends on an error page." | optional: "…bookmall dot com, still Amazon's, now goes nowhere." | RDAP: bookmall.com is registered to Amazon Technologies, Inc. Optional: it supports the twist ("they never left"). The frame doesn't need it |

## Pass 1 deltas, still open

| # | Beat | Proposed | Status |
|---|---|---|---|
| D-2 | 16 | "Let a domain go, and it doesn't stop working… [pause] It starts working for someone else." | Still proposed. After the twist it reads as the general lesson ("you're not Amazon"), and LetGo uses generic cards |
| D-3 | headings | "The other names" (Ch 2), "What Amazon holds on to" (Ch 3) | Kept, as Leo asked |
| D-5 | 9 | "More than thirty years later…" | Still proposed (32 years). On screen: "30+ YEARS LATER" |
| D-6 | 25 | 301 advice vs the film's 302 (open-questions.md F-7) | Still open |

## What the frames add or reshape (no voice change needed)

- **Beat 3 split:** Glitch (a one-frame tear on "Not a glitch. Not a hack.") → OnPurpose (the registry record, the thread
  to Amazon, "On purpose.").
- **Beat 14 split:** WhoPaid (two tags, an empty "paid to" card) → Twist (the record card flips over: Amazon).
- **Beat 19 split:** MissingO → Cameroon (map zoom).
- **Beat 30 split:** Guards → StillAddress (the whole case board, then relentless.com → Amazon).
- **Chapter cards** are 1.2 s breaths before each chapter's first line (+4.8 s).
- **Beats 31–32** sit on the sign-off card, which holds 20 s as the end screen.

## Words on screen that the voice doesn't say

| Frame | On screen | Why |
|---|---|---|
| OnPurpose, Twist | DOMAIN RECORD · registered · held by | The registry, as a document (RDAP) |
| OnPurpose | STILL POINTING THERE · DEC 2026 | Today's trace, without dating the redirect |
| Door, Flip, TagReveal, Bookmall, Checker, ExtraE | Traced Dec 3, 2026 · Washington, D.C. | The series' trace stamp (re-run before publishing) |
| Door | 30+ YEARS LATER · A NOTE ON THE NAME · The shop is over there → | The voice's own picture of a redirect, without a door |
| Coin | HOW AN AFFILIATE TAG WORKS · a click, a sale · a cut goes back to the tag | First-time viewers |
| WhoPaid | THESE NAMES BELONG TO ? · So whose names are these now? | The setup of the twist |
| Twist | They never left. · Then why the tag? We don't know. · browse.com: registered the same day, same registrar. Owner: hidden | Neutral where the record is |
| Bookmall | an early name too · 1994 | Ties bookmall.com to the early names (registered 1994-10-24, RDAP) |
| LetGo | a name you keep · a name let go · Let go. Now someone else's. | Generic cards (D-2) |
| Trap2018 | SECURITY NEWS · MARCH 2018 · More than 1,000 lookalike .cm domains · Walmart · Chase · Costco · malware alerts · Source | One calm clipping (Krebs) |
| Targeted | The three most targeted brands in lookalike domains · 28.8 / 23.6 / 22.3 % · Source | Zscaler's own ranking |
| Guards | typos of the name it chose · typos of the name it almost had · nobody holds it | relenteless.com: NXDOMAIN, no registry record |
| SignOff | RedirHub isn't affiliated with Amazon. | Required |

## Rough cut (2026-12-09): what changed from v2 to the cut

| Where | Change | Why |
|---|---|---|
| Voice | Generated on the paid account by passage (11 passages, 2-4 beats each, stitched); no line-by-line takes | Leo: per-line takes sounded reset (mistake #1) |
| Words | None changed from v2.2. Sent text only: "301" → "three-oh-one", "RedirHub" → "Redir Hub", two pause tags in the sign-off | Pronunciation (production-notes.md) |
| Beat 19 → 20 | The Cameroon map now plays on beat 20's "a thousand dot C-M domains"; the clipping on "People heading for Walmart…" | Beat 19 ends on "Cameroon" with no room for the map after the stamp |
| Chapter cards | Held 3.0 s (breath between chapters) | Text-hold rule (#9): "Chapter 1 · The name that almost was" needs ≥ 3.3 s |
| Typos frame | Navy instead of warm, nudged down 70 px | Rooms split was 9 % navy; balance (Leo's note 8) |
| Length | 4:06 with the 20 s end screen (Leo expected 4:35-4:45) | Her natural pace, never stretched (open-questions V-3) |
