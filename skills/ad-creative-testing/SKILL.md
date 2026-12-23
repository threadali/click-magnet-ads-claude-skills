---
name: ad-creative-testing
description: Plan and read creative tests for Meta ads and other paid social, with how much to spend per concept, when a result is readable, a keep, iterate, stop or too early call for every ad, how to tell real creative fatigue from noise, and a learning log. Use when asked how to test Facebook ad creative, how many ads to test, how long to run an ad before killing it, which ad is the winner, when to turn off an ad, whether an ad is fatigued, why a winning ad stopped working, or how to scale a winning ad.
metadata:
  version: 1.0.0
---

# Ad creative testing

Most creative tests are called too early on too little spend, and most accounts keep testing small tweaks to an idea that was never strong. This skill sets a fair test for each concept, reads the result against the business's own numbers and writes down what was learned so it is not tested twice.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Collect the inputs.** The target cost per result from `ads-unit-economics`, the test budget, the concepts to test with their angles, and for running ads an export by ad with spend, impressions, reach, frequency, clicks, results and cost per result by week.
2. **Test concepts before details.** A new angle or a new format can change results several times over. A button colour cannot. Test different ideas first, then variations of the idea that won.
3. **Set a fair spend per concept before launch.** As a working rule from practice, a concept needs to spend about two to three times the target cost per result before no results means much. For rarer conversions, judge on an earlier step such as add to cart or a submitted lead, and say that this is a proxy. Divide the test budget by that figure. That is how many concepts can be tested at once.
4. **Keep the test clean.** New concepts run in their own place with the same audience and the same optimisation event, so the creative is the only thing that differs. Do not edit ads during the test.
5. **Give every ad one call, with the script when there is an export.** It reads an ad level export from Ads Manager, totals each ad, works out the fair spend and prints one call per ad with its reason.

   ```
   python scripts/read_creative_test.py ads.csv --target-cost 30 --test-budget 750
   ```

   Paths are relative to this skill's folder. If `python` is not found, use `python3`. Run it even when the table looks easy to read by eye. With no export, apply the same table by hand and show the sums.

   | Call | When |
   |---|---|
   | Too early | The ad has not reached its fair spend, or is still inside the days when sales arrive late |
   | Keep | It beats the target cost at fair spend. Move it to the main campaign |
   | Iterate | A cost near the target, which the script takes as within 30% of it, often with strong early signs such as a high click rate or hold rate. Make a variation |
   | Stop | It reached fair spend and its cost is well over the target with no strong early signs |

6. **Read fatigue against the ad's own past.** An ad is fatigued when its click rate falls and its cost per result rises against its own best weeks while frequency climbs. One bad week is noise. A change of audience, budget or season explains many drops, so check the change history first.
7. **Refresh by repurposing.** Keep the message that won and change the hook, the format or the person saying it. Do not clone the same ad with a new name.
8. **Write the learning log.** One line per concept with the angle, format, spend, result, call and what it taught. Save it where the next round can read it.

## Output format
The fair spend sum and how many concepts fit the budget. A table with ad, angle, spend, results, cost per result, call and reason. The fatigue reading for top spending ads against their own best weeks. Next concepts to make, tied to what was learned. The updated learning log.

## Worked example
A made up desk shop tested seven ads on Meta with a target cost per purchase of 30. The sample export ships with the skill in `assets/sample-ads.csv`. This is the call table the script printed, unedited.

```
python scripts/read_creative_test.py assets/sample-ads.csv --target-cost 30 --test-budget 750
```

| Ad | Spend | Results | Cost per result | Click rate | Frequency | Call | Reason |
|---|---|---|---|---|---|---|---|
| Video_BackPainHook_v1 | 214.60 | 9 | 23.84 | 1.65% | 1.4 | Keep | Beats the target cost at fair spend. Move it to the main campaign |
| Static_WarrantyProof_v1 | 96.30 | 3 | 32.10 | 1.08% | 1.2 | Iterate | Within 30% of the target. Make a variation of it |
| Video_FounderStory_v1 | 131.40 | 1 | 131.40 | 1.95% | 1.3 | Stop | Well over the target at fair spend. The click rate is strong, so reuse the hook on a new body |
| Video_AssemblyDemo_v1 | 118.75 | 2 | 59.38 | 1.14% | 1.3 | Stop | Well over the target at fair spend with no strong early sign |
| Static_PriceFrom349_v1 | 88.90 | 0 | none | 0.71% | 1.2 | Stop | Reached fair spend with no result and no strong early sign |
| UGC_TallPersonReview_v1 | 52.10 | 3 | 17.37 | 1.50% | 1.1 | Too early | Under target so far, but only 69% of fair spend. Keep it running |
| Carousel_TopsAndFrames_v1 | 41.20 | 1 | 41.20 | 0.89% | 1.1 | Too early | Has spent 55% of the fair spend. Do not judge it yet |

Fair spend was 75 an ad, which is 2.5 times the target. Two things in this table are easy to get wrong by eye. The review ad has the best cost per result and is still too early, because three sales on 52 of spend can be luck. The founder story has the best click rate and is stopped, because clicks that do not buy are not a win. The learning log line for it reads "story hook earns the click, body does not sell, reuse the hook on the back pain body".

## Check before you send
- The fair spend sum is shown with the target cost it came from.
- Every ad has exactly one call, and no ad under fair spend is called Keep or Stop.
- Winners are checked against the business's own orders or leads, or that check is marked not done.
- Fatigue is read against the ad's own best weeks, with the change history looked at first.
- The learning log has one line per concept.

## Rules that matter
- No ad is stopped or scaled on one day of data.
- Platform results are compared with the business's own orders or leads before a winner is declared.
- There is no universal kill number. Every threshold here comes from this business's target cost.
- A long running ad from a competitor suggests it works. It does not prove it.
- Calls are recommendations. Nothing is paused, raised or launched without approval.
