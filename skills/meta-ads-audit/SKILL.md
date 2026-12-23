---
name: meta-ads-audit
description: Audit a Meta Ads account for Facebook and Instagram across Pixel and Conversions API tracking, campaign and ad set structure, audiences, creative variety and fatigue, delivery and spend, and the landing page or lead form, then rank every fix by money at stake. Use when asked for a Meta Ads audit, a Facebook Ads audit, an Instagram Ads review, why Facebook ads stopped working, why CPM or cost per purchase went up, why ad sets are stuck in learning limited, or what to fix first in Ads Manager.
metadata:
  version: 1.0.0
---

# Meta Ads audit

A walk through of one Meta Ads account, covering Facebook and Instagram. On Meta the platform chooses who sees an ad, so most of the control an advertiser still holds sits in three places. The signal sent back, the structure that lets delivery learn, and the creative. The audit follows that order.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Restate the brief.** Business, the event that counts as a conversion, monthly spend, target cost per result or ROAS, dates to review and what access or exports exist.
2. **Ask for the evidence you lack.** Campaign, ad set and ad exports with reach, frequency, CPM, link clicks, results and cost per result. A screenshot of the event overview in Events Manager. The attribution setting per ad set. The business's own orders or leads for the same dates.
3. **Start with the signal.** Check that the Pixel and the Conversions API both send the main event, that the two copies are matched so one sale counts once, and that the count is close to the business's own records. A weak signal makes every other result unreliable, so say so first.
4. **Walk the checks** in `references/checks.md`. Mark each Pass, Fail, Not checked or Does not apply with the evidence.
5. **Read fatigue properly.** Rising frequency, worn out creative and a saturated audience are three separate findings. Frequency is how often people saw ads. Fatigue is one ad falling against its own earlier best. Saturation is reach that stops growing while spend holds. Name the one the evidence supports.
6. **Size each failure** with the spend it touches, then write each fix as a draft with what it is now, the change, the effect to expect and how to undo it.
7. **Rank and report.** Conclusion first, top five fixes, then the full table.

## Output format
A two line conclusion. Checks passed out of checks with evidence, and checks with evidence out of all checks, kept as two figures. Then the top five fixes as drafts, the full check table, and the exports or screenshots that would close the gaps.

## Worked example
A made up desk shop spends 2,400 a month on Meta and says the ads stopped working. The top three fixes from the report, as drafts.

| # | Spend it touches | What it is now | The change | Effect to expect | How to undo |
|---|---|---|---|---|---|
| 1 | All 2,400 | Events Manager shows Purchase arriving from the Pixel and from the Conversions API with no shared event ID. Meta reports 71 purchases and the store shows 48 orders that came from Meta links | Send the same event ID on both copies | Reported purchases fall toward the store's count. Cost per purchase will look worse and be truer | Remove the event ID |
| 2 | All 2,400 | Six ad sets share about 554 a week. At a cost of 30 a purchase that is about 18 purchases a week, or 3 for each ad set, against the 50 or so that Meta's guide asks for. All six show learning limited | Merge into one broad ad set | One ad set gets all 18 a week. If it still cannot learn after two weeks, test optimising for add to cart | Split the ad sets again from the saved names |
| 3 | 1,536 | One video takes 64% of spend. Against its own best fortnight its click rate went from 1.9% to 1.1% and its cost per purchase from 24 to 37, while frequency went from 2.1 to 3.4 | Brief two new concepts and one new hook for the same message through `ad-creative-briefs` | A fresh ad takes over as the old one fades | Keep the old ad running until a new one beats it |

The third row is fatigue and is named as fatigue, because one ad fell against its own past while frequency rose. Reach was still growing with spend, so saturation was ruled out and said so.

## Check before you send
- The signal was checked first, and the count was set beside the business's own records.
- Frequency, fatigue and saturation are named as separate findings, each with its own evidence.
- Every Fail has the spend it touches beside it.
- The two coverage figures are kept apart.
- No Meta number was added to a Google number.

## Rules that matter
- Not checked is never Fail.
- Meta reports conversions under its own attribution setting. Never add them to Google's or compare the two before the settings are written down side by side.
- A bad week is a question. Check the sample size, the delay before sales arrive and whether the ad set is still learning before calling anything a failure.
- Large or frequent edits restart learning. Count how often the account is edited before suggesting more edits.
- Benchmarks from other advertisers are context. The account's own earlier period comes first.
- Nothing is changed in the account. Every fix waits for approval.
- For the scale or stop decision use `ad-account-audit`. For a rebuild use `meta-ads-campaign-structure`.
