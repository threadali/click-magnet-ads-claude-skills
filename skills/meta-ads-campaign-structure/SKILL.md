---
name: meta-ads-campaign-structure
description: Plan or rebuild a Meta Ads account for Facebook and Instagram with a small number of campaigns and ad sets sized to the budget, the right objective and optimisation event, a place to test new creative, retargeting kept in proportion, and a naming pattern. Use when asked how to structure Facebook ads or Meta ads, how many campaigns or ad sets to run, whether to use Advantage+ or manual targeting, broad or interest targeting, campaign budget or ad set budget, how to get out of learning limited, how to set up a testing campaign, or how to scale Facebook ads without breaking them.
metadata:
  version: 1.0.0
---

# Meta Ads campaign structure

Meta's delivery system finds buyers from the conversions it is fed and the creative it is given. A good structure gives it enough of both in as few places as possible. Most broken Meta accounts are split into more ad sets than their budget can teach.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Restate the brief.** What is sold, to whom and where. The event that counts as a conversion and what one is worth. Monthly budget. Creative on hand and how much new creative can be made each month.
2. **Count how many ad sets the budget can teach.** Meta's published guide is about 50 optimisation events a week for an ad set to leave the learning phase. Weekly budget divided by the target cost per result, divided by 50, is roughly the number of ad sets the money supports. When that number is below one, plan one ad set and consider optimising for an earlier step such as add to cart or a submitted lead.
3. **Pick the objective and event.** Sales or leads for a business that wants sales or leads. The optimisation event is the deepest one that still happens often enough. Buying traffic or engagement and hoping for sales is the most common setup mistake.
4. **Lay out the campaigns.**

   | Campaign | Job | Typical share of budget |
   |---|---|---|
   | Main prospecting | Broad audience, best proven ads, the platform chooses who sees them | Most of it |
   | Testing | New concepts get a fair, small spend before they earn a place in the main campaign | A minor share |
   | Retargeting | Recent visitors and people who engaged, with proof and offers | Small, and only when the warm audience is large enough to spend on |

   The shares are a starting shape from practice, not a rule. Small accounts run only the first campaign and test inside it.
5. **Keep targeting broad and honest.** Limit only by what the business truly cannot serve, such as country, age or language. Exclude or cap existing customers where the campaign type allows it. Let the creative do the targeting by speaking to one kind of buyer per ad.
6. **Plan the creative supply.** Several different concepts live at once, across still image, video and carousel, with vertical video for Reels and Stories. Structure cannot rescue an account with nothing new to show. Briefs come from `ad-creative-briefs` and the test plan from `ad-creative-testing`.
7. **Set the budget rules.** Raise budgets in small steps with days between them. A step of about a fifth, then a full week before the next, is a cautious working rule. Meta publishes no safe step size. Batch edits together, because each significant edit can restart learning.
8. **Name everything with one pattern.**

   ```
   Campaign   META_Sales_Prospecting_Broad_UK_Ongoing
   Ad set     Broad_18plus_AllPlacements
   Ad         Video_ProblemHook_v2
   ```

## Output format
The brief in five lines. The learning sum that shows how many ad sets the budget supports. A structure table with campaign, objective, optimisation event, budget, audience and number of ads. The creative supply plan. The budget and edit rules. The naming pattern. Every figure labelled as given by the person, measured or assumed.

## Worked example
A made up desk shop has 6,000 a month for Meta and a target cost per purchase of 30. The learning sum comes first.

| Step | Sum | Result |
|---|---|---|
| Weekly budget | 6,000 x 12 / 52 | About 1,385 |
| Purchases a week at the target | 1,385 / 30 | About 46 |
| Ad sets the budget can teach | 46 / 50 | 0.9, so one |

| Campaign | Objective | Optimisation event | Daily budget | Audience | Ads |
|---|---|---|---|---|---|
| `META_Sales_Prospecting_Broad_UK_Ongoing` | Sales | Purchase | 197 | One broad ad set, United Kingdom, adults, existing customers excluded | Five, across video, still image and carousel, each for a different buyer |

There is no separate testing campaign and no retargeting campaign in this plan. The budget teaches one ad set, so new concepts are added to it two at a time, and warm visitors are left inside the broad audience. A second ad set is added only when weekly purchases pass 100.

## Check before you send
- The learning sum is shown and the number of ad sets fits inside it.
- The optimisation event is the deepest one that happens often enough, and the reason is given.
- Prospecting and retargeting results are planned to be reported apart.
- The creative supply plan says how many new concepts arrive each month.
- Every campaign, ad set and ad name follows the one pattern.

## Rules that matter
- Tracking comes first. The Pixel and Conversions API are tested with a real event through `conversion-tracking-setup` before launch.
- A rebuild of a live account is staged. Working ad sets keep running until the new ones prove themselves, and nothing is deleted.
- Retargeting numbers flatter themselves, because many of those people would have bought anyway. Report prospecting and retargeting apart.
- Meta renames and merges campaign types often. Describe the job each campaign does and confirm the current name of the feature in Ads Manager.
- The plan is a draft. Nothing is created in the account without approval.
