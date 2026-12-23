---
name: performance-max-campaigns
description: Set up, audit and fix Google Performance Max and Shopping campaigns, including whether the account is ready for them, asset groups, audience signals, brand handling, final URL expansion, product feed and Merchant Center problems, product titles and how to read the limited reporting. Use when asked about Performance Max or PMax setup, PMax against Search or Shopping, why PMax spends on brand, PMax asset groups, Google Shopping ads, Merchant Center disapprovals, product feed optimisation, product titles for Shopping, or why Shopping ads are not showing.
metadata:
  version: 1.0.0
---

# Performance Max and Shopping campaigns

Performance Max runs across Search, Shopping, YouTube, Display, Discover, Gmail and Maps from one campaign, and decides most things itself. It rewards accounts with trustworthy conversion data and a clean product feed, and it punishes accounts without them by spending confidently on the wrong thing.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Check the account is ready.** Conversion tracking is proven against the business's own orders, purchase value is passed, and the account already gets steady conversions. Thirty to fifty a month is a working floor from practice, not a Google rule. Below that, a search or standard Shopping campaign gives more control and clearer answers. Say not yet when it is not yet.
2. **Fix the feed before the campaign.** For shops, work through `references/feed.md` in its order. Disapprovals and account level issues first, then prices and stock that match the page, then missing attributes, then titles. A better title on a disapproved product still does not show.
3. **Decide how brand is handled.** Performance Max will happily take credit for people who were already searching for the brand. Use brand exclusions, or leave brand in on purpose and say why. Either way report brand and other results apart.
4. **Build asset groups by product theme.** One theme per asset group, with its own headlines, descriptions, images in landscape, square and portrait, and video. A group with no video gets an auto generated one, which is rarely what the brand wants. Split by margin or product type using feed labels, so targets can follow profit.
5. **Give signals, not fences.** Customer lists, past converters and search themes point the campaign in the right direction. They are hints and do not limit who is reached.
6. **Review final URL expansion.** It lets Google send traffic to pages you did not choose. Keep it on only with exclusions for pages that should never take ad traffic, such as blog posts, careers and support.
7. **Set the bid strategy honestly.** Start on maximise conversions or conversion value. Add a target only after weeks of real data, near what was actually achieved.
8. **Read what the reports allow.** Channel level reporting, search term insights, asset ratings and placement reports show part of the picture. State what was visible. Then check the one thing that matters most, which is whether total sales across Search, Shopping and Performance Max went up, or whether Performance Max only moved credit from the other two.

## Output format
The readiness verdict with its evidence. The feed fix list by priority with a cause and a fix for each item. The asset group plan. The brand, URL expansion and bidding decisions with reasons. What the reports showed and what stayed not checked. Each change written as a draft with what it is now, the change, the effect to expect and how to undo it.

## Rules that matter
- Never invent a product identifier, price, stock level, category or specification. A gap is marked needs source.
- When the feed and the page disagree on price or stock, flag it and find out which is right. Do not quietly rewrite either.
- Judge the campaign on total account results and the business's own orders, never on its self reported ROAS alone.
- Give a new campaign or a large change a few weeks before judging it. Daily edits keep it learning forever.
- Google changes these campaign types often. Confirm a setting in Google's help pages before telling anyone it is wrong.
- Nothing is changed in the account or the feed without approval.
