---
name: paid-media-plan
description: Choose which ad platforms a business should start with and how to split the budget, with a channel fit table for Google Search, Shopping, Meta, YouTube, LinkedIn, TikTok and Microsoft Ads, a low, middle and high forecast worked out by a script, a phased launch order and what each phase has to prove. Use when asked which ad platform to use, Google Ads or Facebook Ads, where to advertise a business, how to split an ad budget across channels, for a paid media plan, media plan or PPC strategy, for a forecast of leads or sales from an ad budget, or how many leads a budget will bring.
metadata:
  version: 1.0.0
---

# Paid media plan

Most first ad budgets are spread over too many platforms, so no platform gets enough conversions to learn and nothing can be judged. This skill picks the one or two channels that fit the business, shows what the money can and cannot buy as a range, and sets what each phase has to prove before the next one starts.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Restate the brief.** What is sold and to whom, the price or the value of a customer, how long a sale takes, the monthly budget, the places served, what creative can be made, whether tracking is proven, and any past ad results.
2. **Set the limit first.** Take the target cost per sale or lead from `ads-unit-economics`. Budget divided by that target is roughly how many conversions a month the money can buy. Every later choice has to fit inside that number.
3. **Ask whether demand already exists.** If people already search for the product or the problem, start by meeting that demand. If nobody searches for it yet, demand has to be created with ads people did not ask to see, which costs more and takes longer to judge.
4. **Mark each channel against the business.**

   | Channel | Fits when | Weak when |
   |---|---|---|
   | Google Search | People already search for the product or the problem with buying words | Nobody searches yet, or clicks cost more than the target allows |
   | Google Shopping and Performance Max | A shop has a clean product feed and proven purchase tracking | There are few sales a month, so the campaign cannot learn |
   | Meta, which is Facebook and Instagram | The product can be shown, the buyer is a consumer or a small business owner, and new creative can be made every month | There is no creative supply, or the audience is a few thousand named people |
   | YouTube and Demand Gen | Video exists or can be made, and search demand is already being met | It is asked to produce cheap last click sales by itself |
   | LinkedIn | The buyer is defined by job, seniority or company and a customer is worth thousands | The product is low priced. Clicks here often cost several times what they cost elsewhere |
   | TikTok | A consumer product shows well in short vertical video and someone can film new video every week or two | Nobody can make native video often |
   | Microsoft Ads | Google Search already pays and the buyers use work computers | It is the first channel for a small budget |
   | Local Services Ads | A local trade or profession is in an eligible category | The category or country is not eligible |

5. **Choose fewer channels than the budget can teach.** As a working rule from practice, one channel needs about 30 conversions a month before its results can be read. A budget that buys 24 gets one channel. The second is added when the first has held its target for four weeks.
6. **Forecast as a range, with the script.** Ask for a low and a high cost per click and a low and a high conversion rate, each with its source. The account's own history comes first, then a keyword tool or the platform's estimate on a named date. Never give a single number.

   ```
   python scripts/forecast.py --budget 3000 --cpc-low 1.20 --cpc-high 2.40 --rate-low 1.5 --rate-high 4 --target-cost 126.90
   ```

   Paths are relative to this skill's folder. If `python` is not found, use `python3`. Run it even when the sums look easy.
7. **Write the phases.** Each phase has a job, a budget, a pass condition and a date.

   | Phase | Job | Pass condition |
   |---|---|---|
   | 1 Prove | Tracking proven with a test, one channel live on the highest intent | Cost per conversion on the business's own records at or under target for four weeks |
   | 2 Widen | More of the same channel, or the second channel | The blended cost on own records still meets the target |
   | 3 Create demand | Video, social or display to people who were not looking | Brand searches and total sales rise against the period before, not only platform conversions |

8. **Hold some money back for testing.** About a tenth of the budget is a working share for new keywords, creative or a channel trial. Say what it will test and when it reports.
9. **Hand over.** Structure goes to `google-ads-campaign-structure` or `meta-ads-campaign-structure`, tracking to `conversion-tracking-setup` and the first report to `ads-reporting`.

## Worked example
A made up desk shop has 3,000 a month, a target cost per sale of 126.90 and one month of search history, in which clicks cost between 1.20 and 2.40 and the page converted between 1.5% and 4% of them. This is what the command above printed, unedited.

| Case | Cost per click | Conversion rate | Clicks | Sales | Cost per sale | Against a target of 126.90 |
|---|---|---|---|---|---|---|
| Low (dear clicks, weak page) | 2.40 | 1.50% | 1,250 | 18.8 | 160.00 | over target |
| Middle | 1.70 | 2.45% | 1,768 | 43.3 | 69.28 | under target |
| High (cheap clicks, strong page) | 1.20 | 4.00% | 2,500 | 100.0 | 30.00 | under target |

The script added that the page must convert 0.95% of clicks at the cheapest click and 1.89% at the dearest, and that 2 of 3 cases meet the target. So the plan is one channel, Google Search on buying searches, with the whole 3,000. Meta waits for phase 2, because the money buys about 24 sales a month at the target, which is under the 30 that one channel needs. The plan names the weak point too. If the page converts near 1.5% while clicks cost 2.40, the channel loses money, so the landing page is checked before launch.

## Output format
The brief in five lines. The limit sum. The channel table with a mark and a reason for each channel. The forecast table from the script with the source of each range. The phase table with budget, pass condition and date. The test share and what it tests. Open questions with a recommended answer for each.

## Check before you send
- The number of channels fits inside the conversions the budget can buy.
- The forecast is a range from the script, and each range names its source.
- No single predicted number and no promise of a return appears anywhere.
- Every phase has a pass condition measured on the business's own records.
- Channels that were ruled out are listed with the reason.

## Rules that matter
- A forecast is arithmetic on stated ranges. Say so every time it is shown.
- Platform reach and click estimates are rough ranges from a named tool on a named date. Without one, write not checked.
- Tracking is proven before any channel is judged.
- A channel is ruled out for this business at this budget, not for ever. Say what would change the answer.
- The plan is a draft. Nothing is launched without approval.
