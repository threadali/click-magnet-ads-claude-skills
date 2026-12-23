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

   The formulas, for when the script cannot run.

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

## Rules that matter
- Every input is the business's own figure, or it is marked missing. No industry average stands in for one.
- Revenue is not profit. A ROAS target that ignores margin is a guess.
- A blended lifetime value ratio is not permission to spend more. Work it out per product or plan and include the payback time.
- Do not call spend wasted before it has had the clicks in the clicks to judge row.
- Compare any benchmark in this order. The account's own earlier period, the business's own records, then outside figures labelled as rough context.
