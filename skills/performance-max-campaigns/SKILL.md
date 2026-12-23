---
name: performance-max-campaigns
description: Set up, audit and fix Google Performance Max and Shopping campaigns, including whether the account is ready for them, asset groups, audience signals, brand handling, final URL expansion, product feed and Merchant Center problems, product titles and how to read the limited reporting. Use when asked about Performance Max or PMax setup, PMax against Search or Shopping, why PMax spends on brand, PMax asset groups, Google Shopping ads, products disapproved in Merchant Center, product feed optimisation, product titles for Shopping, or why Shopping ads are not showing.
metadata:
  version: 1.0.0
---

# Performance Max and Shopping campaigns

Performance Max runs across Search, Shopping, YouTube, Display, Discover, Gmail and Maps from one campaign, and decides most things itself. It rewards accounts with trustworthy conversion data and a clean product feed, and it punishes accounts without them by spending confidently on the wrong thing.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Check the account is ready.** Conversion tracking is proven against the business's own orders, purchase value is passed, and the account already gets steady conversions. Thirty to fifty a month is a working floor from practice, not a Google rule. Below that, a search or standard Shopping campaign gives more control and clearer answers. Say not yet when it is not yet.
2. **Fix the feed before the campaign.** For shops, run the feed checker on an export of the feed first. It finds missing attributes, wrong formats, bad product identifiers, duplicate ids and promotional titles.

   ```
   python scripts/check_feed.py feed.csv
   ```

   Paths are relative to this skill's folder. If `python` is not found, use `python3`. Then work through `references/feed.md` in its order. Disapprovals and account level issues first, then prices and stock that match the page, then missing attributes, then titles. A better title on a disapproved product still does not show.
3. **Decide how brand is handled.** Performance Max will happily take credit for people who were already searching for the brand. Use brand exclusions, or leave brand in on purpose and say why. Either way report brand and other results apart.
4. **Build asset groups by product theme.** One theme per asset group, with its own headlines, descriptions, images in landscape, square and portrait, and video. A group with no video gets an auto generated one, which is rarely what the brand wants. Split by margin or product type using feed labels, so targets can follow profit.
5. **Give signals, not fences.** Customer lists, past converters and search themes point the campaign in the right direction. They are hints and do not limit who is reached.
6. **Review final URL expansion.** It lets Google send traffic to pages you did not choose. Keep it on only with exclusions for pages that should never take ad traffic, such as blog posts, careers and support.
7. **Set the bid strategy honestly.** Start on maximise conversions or conversion value. Add a target only after weeks of real data, near what was actually achieved.
8. **Read what the reports allow.** Channel level reporting, search term insights, asset ratings and placement reports show part of the picture. State what was visible. Then check the one thing that matters most, which is whether total sales across Search, Shopping and Performance Max went up, or whether Performance Max only moved credit from the other two.

## Output format
The readiness verdict with its evidence. The feed fix list by priority with a cause and a fix for each item. The asset group plan. The brand, URL expansion and bidding decisions with reasons. What the reports showed and what stayed not checked. Each change written as a draft with what it is now, the change, the effect to expect and how to undo it.

## Worked example
A made up desk shop wants Performance Max and sends its feed. The sample feed ships with the skill in `assets/sample-feed.csv`. This is the findings table the script printed, unedited.

```
python scripts/check_feed.py assets/sample-feed.csv
```

| id | Title | Findings |
|---|---|---|
| SD-160-BLK | BEST PRICE STANDING DESK 160 CM FREE SHIPPING | title carries promotional text (BEST PRICE). title has an exclamation mark (BEST PRICE STANDING DESK 160 CM FREE SHI). title is mostly capitals (BEST PRICE STANDING DESK 160 CM FREE SHI). availability is not an allowed value (available). price is not a number then a currency code, such as 349.00 USD ($499). no gtin and no mpn (needs source). variant has an item group but no colour or size (SD-160) |
| SD-FRAME | Standing Desk Frame | image_link is missing (needs source). title is very short, under 25 characters (Standing Desk Frame). sale price is not below the regular price (259.00 USD against 249.00 USD). brand is missing (needs source). link does not start with https (http://www.example.com/desks/frame-only) |
| SD-140-OAK | Example Desk Co Electric Standing Desk 140 cm | gtin has the wrong length or a wrong check digit (4006381333932) |
| SD-140-WHT | Example Desk Co Bamboo Standing Desk 120 cm S | id is used by more than one product (SD-140-WHT) |

Four of six products need a fix before any campaign is built. The answer puts them in the order of `references/feed.md`. The duplicate id and the missing image come first, because those products cannot show at all. The wrong price format and the availability value come next. The title rewrite for the 160 cm desk comes last and is shown beside the old title for approval. The product identifier for that desk is marked needs source and is never made up.

## Check before you send
- The readiness verdict comes first and says not yet when conversions are too few or tracking is unproven.
- Feed findings come from the script or from the Merchant Center issues list, not from reading the file by eye.
- Every missing identifier, price or attribute is marked needs source.
- Brand and other results are reported apart.
- Each change is a draft with what it is now, the change, the effect to expect and how to undo it.

## Rules that matter
- Never invent a product identifier, price, stock level, category or specification. A gap is marked needs source.
- When the feed and the page disagree on price or stock, flag it and find out which is right. Do not quietly rewrite either.
- Judge the campaign on total account results and the business's own orders, never on its self reported ROAS alone.
- Give a new campaign or a large change a few weeks before judging it. Daily edits keep it learning forever.
- Google changes these campaign types often. Confirm a setting in Google's help pages before telling anyone it is wrong.
- Nothing is changed in the account or the feed without approval.
