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
