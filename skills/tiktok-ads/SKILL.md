---
name: tiktok-ads
description: Plan, set up and audit TikTok Ads, with a check that the product and the creative supply fit the platform, the Pixel with the Events API, a structure sized to the learning phase, Spark Ads from real posts, short native video creative and honest measurement. Use when asked about TikTok Ads or TikTok advertising, how to run ads on TikTok, Spark Ads, TikTok Pixel setup, the TikTok learning phase, why TikTok ads get views and no sales, for a TikTok Ads audit, or whether TikTok Ads are worth it for a business.
metadata:
  version: 1.0.0
---

# TikTok Ads

On TikTok the ad is the video and almost nothing else. Targeting is broad, the system finds the buyers, and a video that looks like an advert is swiped away in a second. So the question that decides whether TikTok works is not about settings. It is whether the business can keep making short videos that feel at home in the feed.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Check the fit.** The product can be shown and understood in a few seconds. The buyers are consumers who use the app. And someone, staff or creators, can film several new videos every week or two. If the third is missing, say that TikTok will not work yet and name what would change it.
2. **Set the limit.** Take the target cost per sale from `ads-unit-economics`.
3. **Prove the tracking.** The Pixel in the browser and the Events API from the server, sending the same events with the same event ID so one sale counts once. Purchase with value and currency for a shop. Test with the platform's test events view and one real test order. Write down the attribution setting. The plan and the test come from `conversion-tracking-setup`.
4. **Size the structure to the learning phase.** TikTok's guide is about 50 conversions for an ad group to settle, and it advises a budget that can reach that within a week, as read on its help pages in December 2026. Weekly budget divided by the target cost, divided by 50, is roughly the number of ad groups the money can teach. When that is under one, run one ad group and consider optimising for an earlier step such as add to cart, labelled as a proxy.
5. **Keep targeting broad.** Limit by country, language and age where the product requires it. Let the video choose the audience by who it speaks to. The platform offers automated campaign types that set most things themselves. Describe the job each one does and confirm its current name in Ads Manager.
6. **Make video that belongs in the feed.**

   | Part | What works |
   |---|---|
   | Shape | Vertical `9:16`, filmed on a phone, full screen |
   | First two seconds | A person, a movement or a line that stops the thumb. No logo opening |
   | Voice | Someone talking to the camera or showing the product in their hands, with sound on, since this is a sound on app |
   | Words on screen | Captions and one short line, kept away from the right edge and the bottom, where the app's own buttons and caption sit |
   | Length | Short. Roughly 15 to 35 seconds is a working range from practice |
   | Ending | One spoken ask that matches the button |

   Briefs and scripts come from `ad-creative-briefs`. Write several openings for each body, since the opening decides most of the result.
7. **Use Spark Ads for real posts.** A Spark Ad promotes a post from the brand's own account or from a creator's account, with the creator's permission given through an authorisation code. The post keeps its likes and comments. Get the creator's agreement on usage and duration in writing first.
8. **Plan the supply.** Videos wear out quickly here. Set how many new videos arrive each week and who makes them. Give every video one call through `ad-creative-testing`, with the same fair spend rule.
9. **Edit gently.** Large changes to budget, bid or targeting can send an ad group back into learning. Change in small steps and batch the edits.
10. **Measure against the business's own records.** TikTok counts under its own click and view windows. Set its number beside store orders for the same dates. A second source helps, such as a discount code used only on TikTok or a question at checkout about where the buyer heard of the shop. Report TikTok in its own row, never added to Meta or Google.

## Worked example
A made up desk shop has 2,000 a month to try TikTok and a target cost per sale of 126.90.

| Step | Sum | Result |
|---|---|---|
| Weekly budget | 2,000 x 12 / 52 | About 462 |
| Sales a week at the target | 462 / 126.90 | About 3.6 |
| Ad groups the budget can teach on purchases | 3.6 / 50 | Far under one |

A desk at this price cannot feed the learning phase on purchases with this budget. The draft plan is one ad group optimised for add to cart, named as a proxy, with four videos, each a different opening on the same demonstration of the desk rising. The shop's manager films two new openings every fortnight. The test runs six weeks and passes if store orders that used the TikTok only code come in under the target cost. The answer also says the honest alternative, which is to put the 2,000 into search, where the shop already meets its target, and return to TikTok with a lower priced product such as the desk mat.

## Output format
The fit check with its three answers. The learning sum. The tracking plan and test result. The structure table with campaign, ad group, optimisation event, budget and audience. The creative plan with who films what and how often. The measurement plan with the second source. Every figure labelled as given, measured, read on TikTok's pages with the date, or assumed.

## Check before you send
- The fit check answers all three questions, and a no on creative supply stops the plan.
- The learning sum is shown and the number of ad groups fits inside it.
- A proxy event is labelled as a proxy.
- The plan names who makes new videos and how often.
- TikTok results are set beside the business's own records and reported in their own row.

## Rules that matter
- No typical cost, view rate or return is quoted without a source, a place and a date.
- Only music cleared for commercial use goes into an ad. A trending sound in an organic post is not cleared for ads.
- Creators are real, paid or gifted partnerships are disclosed, and nobody's likeness is used without permission.
- Claims follow the same policy care as any ad. Health, money and before and after claims are the ones that get ads rejected.
- The plan is a draft. Nothing is launched without approval.
