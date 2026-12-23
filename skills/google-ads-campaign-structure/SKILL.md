---
name: google-ads-campaign-structure
description: Plan or rebuild a Google Ads account structure with the right campaigns, themed ad groups, match types, bid strategy by conversion volume, budgets, negative keyword lists and a naming pattern, sized to the budget so each campaign can learn. Use when asked how to structure a Google Ads account, set up a new Google Ads or search campaign, how many campaigns or ad groups to have, whether to use broad match, exact match or single keyword ad groups, which bid strategy to pick, whether to split brand and non brand, or how to restructure a messy account.
metadata:
  version: 1.0.0
---

# Google Ads campaign structure

A structure has one job, which is to get enough conversions into each campaign for bidding to learn while keeping control over the few things that truly differ. Too many campaigns starve each one. Too few hide what works.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Restate the brief.** What is sold, to whom and where. What counts as a conversion and what one is worth. Monthly budget. Current conversions a month if the account exists. Fill gaps with a stated default.
2. **Set the limit first.** Take the target cost per conversion from `ads-unit-economics`. Divide the monthly budget by it. That is roughly how many conversions the account can buy in a month, and it caps how many campaigns the budget can feed.
3. **Fund searches in order of intent.** Start with people searching for the exact product or service with words that show they want to buy or hire. Then comparison and best of searches. Then problem searches. Informational searches come last, if at all. Stop where the budget runs out.
4. **Split campaigns only for a real difference.** A separate budget, a different location or language, a different goal, or brand against everything else. Brand searches always get their own campaign, because they convert at a rate nothing else matches and hide what the other campaigns earn.
5. **Build ad groups around one theme each.** A theme is one product or service with one landing page. Several close keywords share an ad group. Single keyword ad groups split the data so thin that bidding cannot learn.
6. **Choose match types by volume.**

   | The campaign gets | Match types that fit |
   |---|---|
   | No conversion data yet or a small budget | Exact and phrase on the highest intent themes |
   | Steady conversions and conversion based bidding | Phrase, with broad match tested in one campaign beside it |
   | Thirty or more conversions a month with a tight negative list | Broad match with a weekly search terms review |

   Thirty a month is a working floor from practice. Google publishes no fixed minimum.
7. **Choose the bid strategy by volume.** New campaigns start on maximise conversions, or maximise clicks with a bid limit when tracking is not proven yet. Add a target cost or ROAS only after a few weeks of real data, and set it near what the campaign has actually achieved. A target far better than the real result shrinks volume instead of cutting cost.
8. **Add the guard rails.** An account level negative list for searches the business never wants, such as jobs, free and do it yourself, built from real search terms where they exist. Location set to presence. Display off on search campaigns.
9. **Name everything with one pattern** and use it for every campaign and ad group in the plan.

   ```
   Campaign   GOOG_Search_NonBrand-StandingDesks_UK_Ongoing
   Ad group   Electric-Desks_Phrase
   Ad         RSA_Warranty_v1
   ```

   Fixed field order, underscore between fields, hyphen inside a field, no spaces.
10. **Hand over the pieces.** Keywords go to `ppc-keyword-research`, ads to `responsive-search-ads`, shop campaigns to `performance-max-campaigns` and tracking to `conversion-tracking-setup`.

## Output format
The brief in five lines. The conversion budget sum. A structure table with campaign, daily budget, bid strategy, ad groups, match types and landing page. The negative list plan. The naming pattern. A launch order with what gets added only after the first campaigns prove themselves. Every figure labelled as given by the person, measured or assumed.

## Worked example
A made up desk shop has 3,000 a month and a target cost per sale of 126.90 from `ads-unit-economics`. The conversion budget sum is 3,000 divided by 126.90, which is about 24 sales a month. That feeds one non brand campaign, not three.

| Campaign | Daily budget | Bid strategy | Ad groups | Match types | Landing page |
|---|---|---|---|---|---|
| `GOOG_Search_Brand_UK_Ongoing` | 10 | Maximise clicks with a bid limit | Brand | Exact and phrase | Home page |
| `GOOG_Search_NonBrand-StandingDesks_UK_Ongoing` | 90 | Maximise conversions, no target yet | Electric-Desks, Dual-Motor-Desks, L-Shaped-Desks | Exact and phrase | One category page for each ad group |

| Launch order | What goes live | Added only when |
|---|---|---|
| 1 | Both campaigns above, after one test order is seen in Google Ads | |
| 2 | A target cost on the non brand campaign, set near what it achieved | It has four weeks of real data |
| 3 | One broad match test beside the phrase keywords | It reaches 30 sales a month |
| 4 | Performance Max for the full catalogue | The account holds 30 to 50 sales a month for two months and the feed is clean |

Every figure in the plan is labelled. The 3,000 and the margin were given by the owner, the 126.90 was worked out, and the 30 a month floor is a working rule.

## Check before you send
- The conversion budget sum is shown, and the number of campaigns fits inside it.
- Brand has its own campaign.
- Every ad group has one theme and one landing page that exists, or the missing page is flagged.
- The bid strategy for each campaign matches the conversions it gets today, not the ones hoped for.
- Every campaign and ad group name follows the one pattern.

## Rules that matter
- Tracking is tested with a real conversion before anything goes live.
- A rebuild of a live account is staged. Old campaigns are paused, never deleted, and the plan says how to switch back.
- Each change to targets or budgets is small and gets about two weeks before it is judged.
- No structure fixes an offer nobody wants or a page that does not convert. Say so when that is the real problem.
- The plan is a draft. Nothing is created in the account without approval.
