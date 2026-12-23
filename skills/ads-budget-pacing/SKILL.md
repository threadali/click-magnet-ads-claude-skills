---
name: ads-budget-pacing
description: Check whether ad spend is on pace for the month and work out the daily budget that finishes on budget, campaign by campaign, with a script, then decide whether to move money without confusing pace with performance. Use when asked about budget pacing, whether we are overspending or underspending on ads this month, why Google Ads spent more than the daily budget, how much daily budget is left for the month, how to hit a monthly ad budget, whether to move budget between campaigns, or how to plan spend for the rest of the month or quarter.
metadata:
  version: 1.0.0
---

# Ads budget pacing

Pacing answers a narrow question. At this rate, will the month end on budget? It says nothing about whether the money is earning, and most pacing mistakes come from treating the two as one. This skill works out the pace with code, then reads it next to the cost per conversion before any money moves.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Collect the inputs.** The budget agreed for the month, for the account or for each campaign. Spend so far, up to the end of yesterday. How many days are finished and how many the month has. The daily budget set in the platform today. The cost per conversion of each campaign against its target. A missing input is written as missing.
2. **Run the script.**

   ```
   python scripts/pacing.py --budget 6000 --spent 3150 --day 12 --days 30
   python scripts/pacing.py --file pacing.csv --day 12 --days 30
   ```

   Paths are relative to this skill's folder. If `python` is not found, use `python3`. Run it even when the sums look easy. The file has one row per campaign with Campaign, Monthly budget, Spend to date and Daily budget. A sample sits in `assets/sample-pacing.csv`.
3. **Explain what the platform is doing.** Google Ads can spend up to twice the average daily budget on a single day and will not charge more than 30.4 times that daily budget in a month. So one dear day is not overspending. Meta also lets a daily budget run over on some days and evens it out across the week. Confirm the current allowances in each platform's help pages before quoting a figure.
4. **Read pace next to performance.**

   | Pace | Cost against target | What to do |
   |---|---|---|
   | Over | Under target | Ask whether the monthly budget can rise. If it cannot, lower the daily budget to the figure the script gives |
   | Over | Over target | Lower the daily budget to the figure the script gives now, then find the cause through `ads-weekly-check` |
   | Under | Under target | Find what is holding it back. A tight bid target, few searches, a small audience or a disapproved ad. More budget will not fix any of those |
   | Under | Over target | Leave the money unspent, or move it to a campaign that is under target |

5. **Pace against the business's own pattern.** An even spread across the month is a plain yardstick. A business with busy and quiet weeks compares this month with how earlier months ran, and plans ahead for a sale or a holiday.
6. **Write each move as a draft.** What the daily budget is now, the new figure, the effect to expect and how to undo it. A change of more than about a fifth can make a campaign relearn, which is a working rule from practice, so prefer two small steps to one large one unless the month is about to overspend.
7. **Set the next check.** Weekly suits most accounts. The last ten days of the month suit a second look, because a late correction has few days to work.

## Worked example
A made up desk shop has four campaigns and is on day 12 of 30. This is what the script printed for the sample file, unedited.

| Campaign | Monthly budget | Spent | Even pace by now | Pace | Spend per day so far | Month end at this rate | Against budget | Daily spend needed from here | Daily budget set now | Month end at the set budget | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GOOG_Search_Brand_UK | 600.00 | 188.40 | 240.00 | 78% | 15.70 | 471.00 | -129.00 | 22.87 | 20.00 | 548.40 | Under pace |
| GOOG_Search_NonBrand-StandingDesks_UK | 3,000.00 | 1,612.75 | 1,200.00 | 134% | 134.40 | 4,031.88 | +1,031.88 | 77.07 | 100.00 | 3,412.75 | Over pace |
| GOOG_PMax_Shopping_UK | 1,800.00 | 402.10 | 720.00 | 56% | 33.51 | 1,005.25 | -794.75 | 77.66 | 60.00 | 1,482.10 | Under pace |
| META_Sales_Prospecting_Broad_UK | 2,400.00 | 961.30 | 960.00 | 100% | 80.11 | 2,403.25 | +3.25 | 79.93 | 80.00 | 2,401.30 | On pace |
| All campaigns | 7,800.00 | 3,164.55 | 3,120.00 | 101% | 263.71 | 7,911.38 | +111.38 | 257.52 |  |  | On pace |

How the answer reads it. The account as a whole is on pace, which hides two campaigns that are not. Non brand search is 34% over pace and also beats its target cost, so the first question goes to the owner, which is whether its budget can rise. Performance Max has spent 56% of its even pace, and its cost per sale is over target, so its unspent money is the natural source. The draft moves 10 a day from Performance Max to non brand search and says how to move it back. Brand search is under pace because few people searched for the brand, and more budget would not change that.

## Output format
The pacing table from the script. One line per campaign that is off pace with its cost per conversion against target and the reading from the table in step 4. The draft moves with what it is now, the change, the effect to expect and how to undo it. Anything missing. The date of the next check.

## Check before you send
- The pacing figures came from the script or from code.
- No budget is moved on pace alone. Each move names the cost per conversion that supports it.
- A campaign that is under pace has a named reason, or the reason is marked not checked.
- Each move is a draft with a way back.
- Any platform allowance that is quoted is marked as to confirm in the platform's help pages.

## Rules that matter
- Pace is not performance. A campaign on pace can be losing money and one over pace can be the best thing in the account.
- Spend to date ends yesterday. A part day makes the pace look low.
- Money is never moved toward a campaign whose tracking is in doubt.
- Budgets shared by several campaigns are paced as one line.
- Nothing is changed in the account without approval.
