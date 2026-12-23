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
4. **Check it is a real movement, with the script.** One week against one week is not a trend. Place this period inside the range of the last six to eight. Put one row per week in a CSV with week, cost, clicks, impressions and conversions, oldest first, and run the script. It prints each measure against the lowest, middle and highest of the earlier weeks and says which sit outside.

   ```
   python scripts/weekly_range.py weeks.csv --target-cpa 55
   ```

   Paths are relative to this skill's folder. If `python` is not found, use `python3`. The most recent days undercount, because their sales have not all arrived. A campaign still learning is not yet readable.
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

## Worked example
A made up desk shop asks why the cost per sale jumped last week. Nine weeks of account totals are in `assets/sample-weeks.csv`. This is what the script printed, unedited.

```
python scripts/weekly_range.py assets/sample-weeks.csv --target-cpa 55
```

| Measure | This period | Period before | Change | Lowest | Middle | Highest | Reading |
|---|---|---|---|---|---|---|---|
| Spend | 1,502.10 | 1,507.85 | 0% | 1,466.10 | 1,502.92 | 1,530.40 | inside the range |
| Clicks | 934 | 931 | 0% | 905 | 929 | 951 | inside the range |
| Cost per click | 1.61 | 1.62 | -1% | 1.61 | 1.62 | 1.63 | inside the range |
| Click rate | 4.24% | 4.24% | 0% | 4.23% | 4.24% | 4.31% | inside the range |
| Conversions | 19 | 28 | -32% | 27 | 30 | 33 | below the range |
| Conversion rate | 2.03% | 3.01% | -32% | 2.91% | 3.21% | 3.65% | below the range |
| Cost per conversion | 79.06 | 53.85 | +47% | 44.43 | 50.33 | 55.48 | above the range |
| Return on ad spend | 6.20 | 9.10 | -32% | 8.83 | 9.74 | 11.03 | below the range |

How the six questions read it. Spend did not move and traffic did not change, so questions one and two are closed. Conversions fell by a third while clicks held, so the cause sits after the click. The owner's store showed 212 paid orders that week against 208 the week before, and the change history showed a new consent banner going live on the Monday. Orders are flat and counted conversions are down, which points at tracking and not at the ads.

The answer in one line. **Check tracking first.** Counted conversions fell 32% in the week a consent banner went live while store orders held, so no budget, bid or status change is made until one test order has been traced end to end. The work is handed to `conversion-tracking-audit`.

## Check before you send
- The answer opens with exactly one of the four calls.
- This period is placed inside the range of earlier periods, by the script or by code.
- Every movement outside the range is matched to the change history or marked unexplained.
- Platform conversions are set beside the business's own orders or leads, or that is marked missing.
- Facts, guesses and missing data are three separate lists.

## Rules that matter
- A cost spike is a question, not a verdict. There is no fixed rule that kills a campaign.
- Before calling spend wasted, work out the conversion rate it needed, which is cost per click divided by target cost per conversion, and whether it had enough clicks to show it.
- Conversions from different platforms are shown side by side and never added.
- The check takes minutes. When it finds something deep, hand over to `conversion-tracking-audit`, `search-terms-mining`, `ad-creative-testing` or `ad-landing-page-check`.
- Nothing is changed in the account without approval.
