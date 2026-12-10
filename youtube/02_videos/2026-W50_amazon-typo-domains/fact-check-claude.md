# W50 · fact check by Claude (2026-12-04)

Leo's `fact-sheet.md` was not reachable from this session (his machine was not attached), so every claim in script
v2.1 was checked again here: live traces with curl from the session's server, Google DNS, registry and registrar RDAP,
and the published sources below. When Leo's fact sheet is available, this file is reconciled with it.

## Live traces (2026-12-04, curl from the session's server; Leo's stamp says "Traced Dec 3, 2026 · Washington, D.C.")

| Typed | Hops | Lands on |
|---|---|---|
| relentless.com | 301 → https://relentless.com → | https://www.amazon.com/ |
| awake.com | 301 → http://amzn.to/293jMIb → | https://www.amazon.com/ref=as_li_ss_tl?ie=UTF8&linkCode=sl2&**tag=awake.com-20**&linkId=166abfe4c018bd3a99f08185e3610908 |
| browse.com | 301 → http://amzn.to/29pUhO8 → | https://www.amazon.com/ref=as_li_ss_tl?ie=UTF8&linkCode=sl2&**tag=browse.com-20**&linkId=f50d807e97780a1e53f558efff96f4e7 |
| bookmall.com | 301 → https://bookmall.com | a certificate for an unrelated hostname: the browser stops on a privacy error (404 behind it) |
| amzon.com · amazn.com · amaozn.com | 301 → https:// itself → | https://www.amazon.com/ |
| amazon.cm | 302 → | http://www.amazon.com → https://www.amazon.com/ |
| relenteless.com | none | NXDOMAIN (Google and Cloudflare DNS; Verisign RDAP 404): never registered |

## Registry records (Verisign RDAP; registrant from MarkMonitor RDAP)

| Domain | Created | Registrar | Registrant |
|---|---|---|---|
| relentless.com | 1994-09-25 | MarkMonitor | Amazon Technologies, Inc. |
| awake.com | 1994-09-20 | MarkMonitor | **Amazon Technologies, Inc.** (Hostmaster, Amazon Legal Dept.) |
| browse.com | 1994-09-20 | MarkMonitor | redacted (CA); same name servers and same 2027-04-16 expiry as Amazon's own domains |
| bookmall.com | 1994-10-24 | MarkMonitor | Amazon Technologies, Inc. |
| amzon.com / amazn.com / amaozn.com | 1998 / 1997 / 1998 | MarkMonitor | Amazon Technologies, Inc. |
| amazon.cm | since 2009 (.cm registry) | Netcom.cm Sarl | not public (name servers: Com Laude, a brand-protection registrar) |

## Claims

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| 5 | 1994, Cadabra, as in abracadabra | ✅ | CNBC 2019-07-05 (citing the Seattle Times); incorporated July 1994 |
| 6 | The lawyer: "sounds like cadaver" over the phone | ✅ | Brad Stone, *The Everything Store* (Todd Tarbert); Mental Floss |
| 7 | Relentless on his list; he registered relentless.com | ✅ | Stone: "He registered the URL in September 1994"; RDAP 1994-09-25 |
| 9 | "Thirty years later" | ⚠️ 32 years | "More than thirty years later" is exact |
| 9 | still points to Amazon, through a redirect | ✅ | trace above |
| 11 | awake.com, browse.com: early names that land on Amazon | ✅ | RDAP 1994-09-20; trace |
| 12 | the landing address ends in tag=awake.com-20 | ✅ | trace |
| 13 | an Amazon affiliate tag; the code a website uses to earn a commission | ✅ wording | Amazon Associates help: "&tag=(store/tracking ID)", "-20" added to every Associate ID |
| 14 | "it looks like these two names now earn money for someone else" | ❌ **not supported** | awake.com is registered to Amazon Technologies, Inc.; browse.com is managed like Amazon's other domains; who holds an Associates tag is not public |
| 15 | bookmall.com now goes nowhere; an error page | ✅ (and still Amazon's) | trace; RDAP |
| 16 | "A domain you let go … starts working for someone else" | ❌ for these names: Amazon didn't let them go | RDAP |
| 18 | amzon / amazn / amaozn land back home | ✅ (Amazon-owned) | trace; RDAP |
| 19 | amazon.cm; .cm is Cameroon's country ending | ✅ (it forwards to Amazon; who registered it is not public) | trace; IANA |
| 20 | 2018: researchers found 1,000+ .cm domains; Walmart, Chase, Costco shoppers got fake virus warnings | ⚠️ | KrebsOnSecurity 2018-03-29 (researcher Matthew Chambers): "more than a thousand" typosquatting .cm domains on one IP, lookalikes of chase, citicards, costco, walmart, espn, aetna, geico, hulu, itunes, turbotax; visitors "bombarded with malware alerts and other misleading messages" |
| 21 | 2024 study: Amazon third most impersonated brand | ✅ wording | Zscaler ThreatLabz 2024-09-10: "Google, Microsoft, and Amazon emerged as the top three targeted vendors" (28.8 %, 23.6 %, 22.3 % of typosquatting and brand-impersonation instances) |
| 29 | relenteless.com doesn't exist | ✅ | NXDOMAIN, never registered |
| 30 | Amazon guards the typos of the name it chose, not the name it almost had | ✅ | amazon typos Amazon-owned; relenteless.com unregistered |

## Amazon's logo

Amazon US Press Center, Logos: https://press.aboutamazon.com/logos (main "Amazon" logo, page 4). Direct file:
https://assets.aboutamazon.com/2e/d7/ac71f1f344c39f8949f48fc89e71/amazon-logo-squid-ink-smile-orange.png (PNG 6110 × 2047,
squid-ink wordmark, orange smile). No SVG, black-only or white version of the main logo on that page. Non-press use is
pointed to Amazon's Trademarks page (not readable from here). For Kris's sign-off.

---

# Pass 2 · Check 3: every on-screen claim (page W50 v2, 2026-12-04)

Re-run today from this session's server: live traces with curl, Verisign and MarkMonitor RDAP, Google DNS; the
published sources re-read (KrebsOnSecurity, Zscaler ThreatLabz, Amazon Associates help).

## What changed since pass 1

- **Traces:** every landing address is the same as on Dec 3. Amazon now answers this server's requests with 503
  (bot protection), so the final page loads were not seen; every redirect hop was. Re-run before publishing.
- **awake.com and browse.com** both resolve to the same IP (3.33.139.32) on MarkMonitor's name servers, and both 301
  to Amazon's own short-link domain (amzn.to, on Amazon's AWS name servers), which 301s to the tagged Amazon URL.
- **browse.com's registrant is redacted** (state: CA); awake.com, relentless.com and bookmall.com are registered to
  Amazon Technologies, Inc. (Reno, NV). So "Amazon owns it" is exact for awake.com only.
- **Krebs:** one researcher, Matthew Chambers; "more than a thousand so-called 'typosquatting' domains hosted on the
  same Internet address"; chase[dot]cm, costco[dot]cm, walmart[dot]cm named; visitors "bombarded with malware alerts
  and other misleading messages". Amazon is not mentioned.
- **Zscaler (2024-09-10):** "Google, Microsoft, and Amazon emerged as the top three targeted vendors by far. Google
  accounted for the highest percentage of typosquatting and brand impersonation instances at 28.8%, followed by
  Microsoft at 23.6%, and Amazon at 22.3%."
- **Amazon Associates help:** the `tag=` value is the "Associate ID" (also "tracking ID"); "affiliate tag" is common
  usage, not Amazon's term; the "-20" suffix was not on the pages read today.
- **Wayback Machine:** unreachable from this session, so when relentless.com's redirect began is still not on record.

## On screen, frame by frame

| Frame | Claim on screen | Verdict | Source |
|---|---|---|---|
| Hook | relentless.com → (one hop) → Amazon | ✅ | trace: 301 → https://relentless.com → 302 → https://www.amazon.com/ |
| OnPurpose | relentless.com · registered Sep 25, 1994 · held by Amazon Technologies, Inc. | ✅ | Verisign RDAP (created 1994-09-25); MarkMonitor RDAP (registrant) |
| OnPurpose | "Still pointing there · Dec 2026" | ✅ | trace, Dec 3 and Dec 4 |
| Garage | 1994 · Cadabra, as in abracadabra | ✅ | CNBC 2019-07-05; Stone, *The Everything Store* |
| Phone | "Cadabra" heard as "cadaver" (by the lawyer) | ✅ | Stone (Todd Tarbert) |
| Shortlist | Relentless on the list; relentless.com registered Sep 25, 1994 | ✅ | Stone; Verisign RDAP |
| Chosen | Amazon chosen; relentless.com kept | ✅ | RDAP: still Amazon's |
| Door | 30+ years later · still → Amazon through a redirect | ✅ | 32 years since registration; trace |
| Flip | awake.com, browse.com land on Amazon | ✅ | trace |
| TagReveal | awake.com lands on www.amazon.com/…&linkCode=sl2&tag=awake.com-20&linkId=166a… | ✅ | trace (shortened with "…" only) |
| Coin | an affiliate tag earns a website a cut of a sale | ✅ wording ⚠️ | Amazon Associates help (Associate ID in `tag=`); "affiliate tag" is common usage (D-9) |
| WhoPaid | browse.com lands on …&tag=browse.com-20&linkId=… | ✅ | trace |
| Twist | awake.com · registered Sep 20, 1994 · held by Amazon Technologies, Inc. | ✅ | Verisign + MarkMonitor RDAP |
| Twist | browse.com: registered the same day, same registrar; owner hidden | ✅ | Verisign RDAP (1994-09-20, MarkMonitor); MarkMonitor RDAP (redacted) |
| Twist | "They never left." | ✅ awake.com · ⚠️ browse.com | as above; the frame shows browse.com's owner as hidden |
| Twist | "Then why the tag? We don't know." | ✅ | no public source on why; the tag's holder isn't public |
| Bookmall | bookmall.com · an early name too · 1994 · ends on an error page | ✅ | Verisign RDAP (1994-10-24, Amazon); trace: a certificate error before a 404 |
| LetGo | a name let go keeps working, now someone else's | ✅ (general) | how expired domains are re-registered; generic cards, no real names |
| Typos | amzon.com, amazn.com, amaozn.com all land on Amazon | ✅ | trace; RDAP (Amazon, 1997–98) |
| MissingO | amazon.cm: a typo of .com, not of Amazon | ✅ | the spelling |
| Cameroon | .cm = Cameroon; Yaoundé (capital), Douala | ✅ | IANA root zone (.cm, Cameroon); Natural Earth populated places |
| Trap2018 | March 2018 · more than 1,000 lookalike .cm domains · Walmart · Chase · Costco · malware alerts | ✅ | KrebsOnSecurity, 2018-03-29 (quotes above) |
| Trap2018 | the warning ("Your computer may be infected") | ✅ labelled | drawn, tagged ILLUSTRATION; no real page or real lookalike shown |
| Targeted | 2024 · top three targeted: Google 28.8 %, Microsoft 23.6 %, Amazon 22.3 % | ✅ | Zscaler ThreatLabz, 2024-09-10 |
| Locks | amzon, amazn, amaozn, amazon.cm: each "lands home" | ✅ | trace. amazon.cm's holder is not public, so no card says "owned" |
| YourNames, WhereTo, Home301, Dashboard | myoldbrand.com, myretiredproduct.com, mybrandv1.com, mybarnd.com | ✅ | unregistered on Dec 4 (no RDAP record, NXDOMAIN); labelled demo / EXAMPLE |
| Home301 | a 301 is permanent; HTTPS padlock | ✅ | HTTP semantics (RFC 9110) |
| Checker | relentless.com: 301 → 302 → 200 | ✅ | trace (Amazon's final 200 seen on Dec 3; 503 to bots on Dec 4) |
| ExtraE | relenteless.com doesn't exist | ✅ | NXDOMAIN; Verisign RDAP 404 |
| Guards | typos of the name it chose: held; typos of the name it almost had: nobody holds it | ✅ | RDAP |
| StillAddress | relentless.com, since 1994, still → Amazon | ✅ | RDAP; trace. "since 1994" is the registration |
| SignOff | RedirHub isn't affiliated with Amazon. | ✅ | required |

No ❌ on screen. The ❌ and ⚠️ items in the voice are in script-deltas.md (D-1, D-4, D-7, D-8, D-9).

---

# Pass 3 · script v2.2 (2026-12-08)

Re-run Dec 8 from this session's server (curl, Verisign and MarkMonitor RDAP):

| Claim | Verdict | Source |
|---|---|---|
| relentless.com registered 1994-09-25, held by Amazon Technologies, Inc. ("hasn't let this name go since 1994") | ✅ | RDAP Dec 8 (created 1994-09-25, expires 2027-04-16; registrant Amazon Technologies, Inc.) |
| awake.com: held by Amazon (beat 14) | ✅ | MarkMonitor RDAP Dec 8: registrant Amazon Technologies, Inc. (Hostmaster, Amazon Legal Dept.) |
| browse.com's holder | not claimed | RDAP Dec 8: redacted |
| the tag in the landing address: awake.com-20 | ✅ | trace Dec 8: awake.com 301 → amzn.to/293jMIb → amazon.com/…&tag=awake.com-20&… |
| bookmall.com goes nowhere | ✅ | trace Dec 8: 301 → https://bookmall.com (certificate for another host) |
| the company's lawyer; over the phone, Cadabra sounded like "cadaver" (beat 6) | ✅ | Brad Stone, *The Everything Store* (2013), ch. 2 "The Book of Bezos" (Todd Tarbert, Bezos's first lawyer); CNBC 2019-07-05; CSMonitor 2013-11-04; Wikipedia "History of Amazon" (citing a 2015 Telegraph interview with Bezos) |
| Bezos registered relentless.com; awake.com, browse.com, bookmall.com were early names | ✅ | Stone, ch. 2: "they registered the Web domains Awake.com, Browse.com, and Bookmall.com… he registered the URL [Relentless.com] in September 1994, and he kept it" |
| "tag" (beat 13) | ✅ wording | Amazon Associates help: the Associate ID / tracking ID goes in `tag=` |
| one security researcher; "bombarded with malware alerts" (beat 20) | ✅ | KrebsOnSecurity 2018-03-29 |
| "among the top three targeted brands" (beat 21) | ✅ | Zscaler ThreatLabz 2024-09-10 |
| amzon/amazn/amaozn land home; amazon.cm lands home; relenteless.com doesn't exist | ✅ | traces Dec 8 (relenteless.com: no DNS answer) |

All traces are re-run within 48 h of the final render, and the on-screen stamp takes that date.

# Dec 9 · checks for the rough cut (Leo's Dec 9 brief)

Live from this session's server, 2026-12-09 (curl; Verisign RDAP for .com).

| Beat | Check | Result | Verdict |
|---|---|---|---|
| 29 | relenteless.com in WHOIS/RDAP | Verisign RDAP **404** (no record); no DNS answer, curl can't connect | ✅ "That domain doesn't exist" |
| 30 | 3-4 typos of *relentless*: where do they go? | relentles.com: registered 2025-11-07 (DropCatch), for sale at HugeDomains · relentlss.com: 2018-02-01 (GoDaddy), parked page · relentlesss.com: 2013-07-27 (GoDaddy), parked page · relentess.com: 2018-08-09 (Media Elite Holdings), ad-parking redirect | ✅ none lands on Amazon: "Not the name it almost had" holds |
| Locks | amazom.com (replaces amazon.cm on the lock card, Leo's note 3) | RDAP: registered 1997-09-22, MarkMonitor; lands on https://www.amazon.com/ (503 to curl: Amazon's bot wall, the redirect itself is Amazon's) | ✅ |
| Targeted | the chart: Google, Microsoft, Amazon as plain words | Zscaler ThreatLabz 2024-09-10: 28.8 %, 23.6 %, 22.3 % | ✅ matches the frame |

## Fact sheet rows superseded by v2.2

The Dec 4 rows for beats 14 and 16 (❌ "earn money for someone else", ❌ "starts working for someone else") were
about script v2.1. v2.2 says instead: beat 14 "We looked up who holds awake dot com… Amazon. The tag is on Amazon's
own door. Why it's there… we couldn't find out." (✅ RDAP: Amazon Technologies, Inc.; why the tag is there is not
public, which the line says), and beat 16 "A name you let go doesn't just disappear… someone else can pick it up."
(✅ as a general statement, shown with relentless's typos: relentles.com was re-registered by a drop-catcher in 2025).
Beat 9 now says "More than thirty years later" (✅ 32 years). Beat 20 names one researcher (✅ Krebs: Matthew
Chambers). Beat 21 says "among the top three targeted brands" (✅ Zscaler wording).

# Dec 10 · the typos in the opening's background (Leo: real Amazon typos a viewer can try)

Live from this session's server, 2026-12-10: Verisign RDAP (registrar, created), MarkMonitor RDAP (registrant),
and `curl -L` from `http://<domain>` to where it lands.

| Domain | Created | Registrant | Lands on | Used |
|---|---|---|---|---|
| amzon.com | 1998-04-22 | Amazon Technologies, Inc. | https://www.amazon.com/ | ✅ |
| amazn.com | 1997-07-19 | Amazon Technologies, Inc. | https://www.amazon.com/ | ✅ |
| amaozn.com | 1998-07-20 | Amazon Technologies, Inc. | https://www.amazon.com/ | ✅ |
| amazom.com | 1997-09-22 | Amazon Technologies, Inc. | https://www.amazon.com/ | ✅ |
| amazoon.com | 2001-01-24 | Amazon Technologies, Inc. | https://www.amazon.com/ | ✅ |
| amzaon.com | 2002-04-19 | Amazon Technologies, Inc. | https://www.amazon.com/ | ✅ |
| amazonn.com | 1998-11-16 | Amazon Technologies, Inc. | https://www.amazon.com/ | ✅ |
| amaon.com | 2000-11-13 | Amazon Technologies, Inc. | https://www.amazon.com/ | ✅ |
| anazon.com | 1997-07-19 | Amazon Technologies, Inc. | https://www.amazon.com/ | ✅ |
| amazno.com | 1998-10-31 | Amazon Technologies, Inc. | https://www.amazon.com/ | ✅ |
| amozon.com | 1997-08-01 | Amazon Technologies, Inc. | https://www.amazon.com/ | ✅ |
| amazin.com | 2000-03-06 | not Amazon (Network Solutions; stays on amazin.com) | http://amazin.com/ | ❌ left out |
| amazone.com | 1996-08-09 | Amazon Technologies, Inc. | https://www.amazon.fr/ | ❌ left out (not amazon.com) |
| amzn.com | 1997-06-17 | Amazon Technologies, Inc. | https://www.amazon.com/ | ❌ left out (Amazon's short name, not a typo) |

## Dec 10 · relentless.com, for the on-screen side note

Verisign RDAP: created 1994-09-25, expires 2027-04-16; MarkMonitor RDAP: registrant Amazon Technologies, Inc.
(Hostmaster, Amazon Legal Dept.); `curl -L http://relentless.com` → https://www.amazon.com/ in 2 redirects.
On screen (Leo, Dec 10): the record card carries the side note "Still held today · registry checked Dec 10, 2026",
so "owned it for more than thirty years, and still does" is dated. The date is one constant (`CHECKED` in
`src/remotion/reels/where-does-it-go-1/world.tsx`): re-run these checks within 48 h of the final render and move it.

## Dec 10 · the twist and the demo names (script v3.1, beats 16-20)

| Domain | RDAP (Verisign) | Lands on | Used for |
|---|---|---|---|
| relentles.com | registered 2025-11-07, DropCatch.com 1494 LLC | https://www.hugedomains.com/domain_profile.cfm?d=relentles.com (a for-sale listing) | beat 17: "registered last year, on the market" ✅ |
| relentlss.com | 2018-02-01, GoDaddy | stays on relentlss.com (parked) | beat 17: "parked pages" ✅ |
| relentlesss.com | 2013-07-27, GoDaddy | stays on relentlesss.com (parked) | ✅ |
| relentess.com | 2018-08-09, Media Elite Holdings | ad-parking redirect (ww547.relentess.com) | ✅ |
| myoldbrand.com, myretiredproduct.com, mybarnd.com, mybrandv1.com | 404: not registered | — | part E demo names (Leo: demo domains unregistered) ✅ |
