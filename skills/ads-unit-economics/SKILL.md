---
name: ads-unit-economics
description: Work out what a business can afford to pay for a click, a lead and a sale from its own margin and close rate, including break even ROAS, target CPA, highest affordable cost per click, the clicks needed before zero conversions means something, and the budget a campaign needs to learn. Use when asked what ROAS do I need, what is a good CPA or cost per lead, is this cost per click too high, how much should I spend on ads, what ad budget do I need, can we afford Google Ads or Facebook ads, or whether ads are worth it for this business.
metadata:
  version: 1.0.0
---

# Ads unit economics

A cost per click or cost per lead is never good or bad by itself. It is good or bad against what a customer is worth to this business. This skill turns the business's own numbers into the limits every other ads decision needs.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Collect the business's own numbers.** Average order value or revenue from a new customer. Gross margin after cost of goods and delivery. For lead businesses the share of leads that become customers. The share of gross profit the owner accepts to spend on winning a customer. Ask for each one. Never assume a margin or a close rate.
2. **Run the numbers with code, not in your head.** Use the script. It prints break even ROAS, break even and target cost per sale or lead, the highest cost per click the target allows, and the budget needed to learn.

   ```
   python scripts/ads_math.py --sale-value 470 --margin 45 --profit-share 60 --cpc 1.55 --page-rate 3
   python scripts/ads_math.py --sale-value 2400 --margin 60 --close-rate 20 --cpc 6 --page-rate 8
   ```

   Paths are relative to this skill's folder. If `python` is not found, use `python3`. Run it even when the sums look easy. The formulas, for when the script cannot run, are these.

   ```
   break even ROAS        = 1 / gross margin
   break even cost / sale = sale value x gross margin
   break even cost / lead = break even cost per sale x close rate
   target cost            = break even cost x share of profit to spend
   highest cost per click = target cost x landing page conversion rate
   page rate needed       = cost per click / target cost
   clicks to judge zero   = 3 / page rate needed
   ```

3. **Judge the channel.** Compare the highest affordable cost per click with real click costs for the searches or audience in question. If real clicks cost more than the business can afford at any realistic page conversion rate, say the channel does not fit yet and name what would change that, such as a higher order value, a better page or repeat purchases.
4. **Check learning volume.** Ad platforms need a steady flow of conversions to learn. Meta's published guide is about 50 optimisation events a week for each ad set. Google's conversion based bidding also steadies with volume. If the budget cannot buy that many conversions at the target cost, plan fewer campaigns or optimise for an earlier step.
5. **Add repeat purchases only with evidence.** A customer who buys again is worth more than one order, so a higher first cost can be right. Use it only when the business can show repeat revenue per customer by month. State how many months it takes to earn the ad cost back and compare that with the cash the business has.

## Output format
The inputs with their source, and any that are missing. The results table from the script. A plain verdict on whether the channel can pay at today's click costs. The budget and campaign count that the learning volume supports. What would have to be true for a worse looking number to be fine.

## Worked example
A made up shop sells standing desks. The owner gave an average order of 470, a gross margin of 45%, a wish to spend no more than 60% of gross profit on winning a sale, a current cost per click of 1.55 and a landing page that converts 3% of ad clicks. This is what the first command above printed, unedited.

| Measure | Value |
|---|---|
| Gross profit per sale | 211.50 |
| Break even ROAS | 2.22 |
| Break even cost per sale | 211.50 |
| Target cost per sale at 60% of profit | 126.90 |
| ROAS at that target | 3.70 |
| Highest cost per click the target allows | 3.81 |
| Page conversion rate needed at this cost per click | 1.22% |
| Clicks with no conversion before that rate is ruled out | 246 |
| Spend that many clicks cost | 380.70 |
| Weekly budget for 50 conversions at target | 6,345.00 |
| Daily budget for that | 906.43 |

How the answer reads it. The shop loses money under a ROAS of 2.22 and should aim for 3.70. It can afford 3.81 a click and pays 1.55, so paid search fits. A keyword needs about 246 clicks, which is about 381 of spend, before no sale means anything. Fifty sales a week would cost 6,345 a week, and the shop has 3,000 a month, which buys about 24 sales at the target. So the plan is one campaign judged over a month, not several judged each week.

## Check before you send
- Every input is shown with who gave it, and a missing one is named as missing.
- The numbers come from the script or from code, never from mental sums.
- The verdict says whether the channel can pay at the real cost per click, in one line.
- The budget line says how many conversions a month the money buys at the target.
- Nothing in the answer promises a return.

## Rules that matter
- Every input is the business's own figure, or it is marked missing. No industry average stands in for one.
- Revenue is not profit. A ROAS target that ignores margin is a guess.
- A blended lifetime value ratio is not permission to spend more. Work it out per product or plan and include the payback time.
- Do not call spend wasted before it has had the clicks in the clicks to judge row.
- Compare any benchmark in this order. The account's own earlier period, the business's own records, then outside figures labelled as rough context.
