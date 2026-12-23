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

## Rules that matter
- Not checked is never Fail.
- Meta reports conversions under its own attribution setting. Never add them to Google's or compare the two before the settings are written down side by side.
- A bad week is a question. Check the sample size, the delay before sales arrive and whether the ad set is still learning before calling anything a failure.
- Large or frequent edits restart learning. Count how often the account is edited before suggesting more edits.
- Benchmarks from other advertisers are context. The account's own earlier period comes first.
- Nothing is changed in the account. Every fix waits for approval.
- For the scale or stop decision use `ad-account-audit`. For a rebuild use `meta-ads-campaign-structure`.
