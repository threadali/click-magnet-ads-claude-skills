---
name: google-ads-audit
description: Audit a Google Ads account setting by setting across conversion tracking, structure, keywords and search terms, bidding and budget, ads and assets, landing pages, Performance Max and Shopping, and account hygiene, then rank every fix by money at stake. Use when asked for a Google Ads audit, a PPC audit, an AdWords account review, why Google Ads is not working, why cost per click or cost per lead is high, what to fix first in a Google Ads account, or a second opinion on how a Google Ads account is set up.
metadata:
  version: 1.0.0
---

# Google Ads audit

A settings and structure walk through of one Google Ads account. It finds what is set wrong, what is missing and what is wasting money, then ranks the fixes. It does not decide whether to spend more. That is the job of `ad-account-audit`.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Restate the brief.** Business, what a conversion is, monthly spend, target cost per conversion or ROAS, the dates to review and what access or exports exist. Thirty to ninety days is the usual window, ending before the days whose conversions are still arriving.
2. **Ask for the evidence you lack.** Useful exports are campaigns, ad groups, keywords, search terms, ads and assets, conversion actions with their settings, change history, auction insights and the Merchant Center issues list for shops. Work with what arrives and mark the rest as not checked.
3. **Start with tracking.** If conversions cannot be trusted, every later number is in doubt. Say so at the top and keep going with the settings that do not depend on conversion data.
4. **Walk the checks** in `references/checks.md`, area by area. Mark each Pass, Fail, Not checked or Does not apply with the evidence.
5. **Size each failure.** Put the spend it touches next to it, taken from the export. A wrong location setting on a campaign that spends half the budget outranks a missing sitelink.
6. **Write each fix as a draft.** What it is now, the change, the effect to expect and how to undo it. Prefer the smallest change that can be reversed, so pause instead of delete and one setting instead of a rebuild.
7. **Rank and report.** Conclusion first, then the top five fixes by money at stake, then the full table.

## Output format
A two line conclusion. Two numbers kept apart, which are checks passed out of checks with evidence, and checks with evidence out of all checks. If fewer than six in ten checks had evidence, give no health figure at all. Then the top five fixes as drafts, the full check table, and the exports that would close the gaps.

## Worked example
A full report for a made up desk shop is in `references/example-report.md`. It shows the two figures kept apart (36 of 44 checks had evidence, 25 of those 36 passed), the top five fixes as drafts with the spend each one touches, and the list of exports that would close the gaps. Its first fix is a double counted purchase, which is placed above larger looking problems because the other fixes are judged on conversion data.

## Check before you send
- Tracking was looked at first and its state is in the conclusion.
- Every Fail has the spend it touches beside it, taken from an export.
- The two coverage figures are separate, and no health figure is given under six in ten.
- Each of the top five fixes has what it is now, the change, the effect to expect and how to undo it.
- No negative keyword appears without a search terms export behind it.

## Rules that matter
- Not checked is never Fail.
- Search terms are a sample. Google hides searches made by too few people, so state the share of clicks that had a visible term.
- No negative keyword is proposed without a search terms export. Use `search-terms-mining` for that work.
- A cost is high or low only against what a conversion is worth. Use `ads-unit-economics` before calling any number bad.
- Compare the account with its own earlier period first. Industry averages are context and never a verdict.
- Ad strength and optimisation score are hints from the platform. Neither is a goal.
- Nothing is changed in the account. Every fix waits for approval.
