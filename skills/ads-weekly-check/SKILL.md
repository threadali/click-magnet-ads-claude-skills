---
name: ads-weekly-check
description: Run a short weekly check on a Google Ads or Meta Ads account that walks spend, traffic, conversions, creative, landing page and tracking in order and ends in exactly one call, which is hold, fix, test or check tracking first. Use when asked what changed in the ad account this week, why CPA or cost per lead went up, why ROAS dropped, why conversions fell, whether to pause a campaign, what to do with the budget, for a weekly PPC review, or for a daily check on a new launch.
metadata:
  version: 1.0.0
---

# Ads weekly check

A weekly review is worth doing only if it ends in a decision. This check asks six questions in a fixed order, because a problem higher up explains the symptoms below it, and then makes one call that somebody can act on.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Pull the same inputs every time.** This period and the one before it, plus the six to eight periods before that, for spend and budget, impressions, clicks, cost per click, click rate, conversions, cost per conversion or ROAS with the attribution setting named, frequency for top ads, landing page conversion rate by device, and the change history. Add lead quality or orders from the business's own records. A missing input is written as missing and never estimated.
2. **Ask the six questions in order** and stop at the first real cause.

   | # | Question | Look at |
   |---|---|---|
   | 1 | Did spend move? | Pacing against budget, limits hit, impression share lost to budget, billing |
   | 2 | Did traffic change? | Clicks, cost per click, click rate, CPM, new search terms or placements |
   | 3 | Did conversions change? | Conversion rate, cost per conversion, value, lead quality |
   | 4 | Did creative wear out? | Frequency, each top ad against its own best weeks, spend resting on a few old ads |
   | 5 | Did the landing page break? | Errors, form or checkout faults, the gap between phone and desktop |
   | 6 | Did tracking break? | Platform counts against analytics and the business's records, consent rate, imports |

3. **Match every movement to the change history.** A number that moved the day after an edit probably moved because of it.
4. **Check it is a real movement.** One week against one week is not a trend. Place this period inside the range of the last six to eight. The most recent days undercount, because their sales have not all arrived. A campaign still learning is not yet readable.
5. **Make exactly one call.**

   | Call | Meaning |
   |---|---|
   | Hold | Movement is inside the normal range or the sample is too small. Say what would change the call and when you look again |
   | Fix | A named fault with a known fix, such as a broken form, a capped budget on a winner or a disapproved ad |
   | Test | A guess worth spending to answer. Name the guess, the measure and the point at which the test stops |
   | Check tracking first | The numbers cannot be trusted. No budget, bid or status changes until they can. List only the checks |

   Check tracking first outranks the other three.
6. **Write any change as a draft** with what it is now, the change, the effect to expect and how to undo it.
7. **Close with three lists.** Facts seen in the data, guesses not yet proven, and data that was missing.

## Output format
The call in one line with its reason. The six question table with what moved and by how much against the longer range. The draft change if there is one. Facts, guesses and missing data. The date of the next check.

## Rules that matter
- A cost spike is a question, not a verdict. There is no fixed rule that kills a campaign.
- Before calling spend wasted, work out the conversion rate it needed, which is cost per click divided by target cost per conversion, and whether it had enough clicks to show it.
- Conversions from different platforms are shown side by side and never added.
- The check takes minutes. When it finds something deep, hand over to `conversion-tracking-audit`, `search-terms-mining`, `ad-creative-testing` or `ad-landing-page-check`.
- Nothing is changed in the account without approval.
