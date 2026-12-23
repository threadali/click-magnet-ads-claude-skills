# Worked example, a budget pacing question answered by the plugin

This is one reply from the installed plugin, unedited. Claude Code was started in an empty folder with this repo loaded as a plugin and was asked one question. It chose the `ads-budget-pacing` skill by itself and ran the skill's script. The account and its numbers are made up for the example.

The question.

```
It is the 12th of a 30 day month. Our monthly ad budget is 6,000 and we have spent 3,150 so far. Cost per lead is 38 against a target of 50. Are we overspending, and what should the daily budget be for the rest of the month?
```

Everything below this line is the reply, unedited.

---

**Yes, you are over pace, but the spend is earning well, so the first question is whether the budget can rise, not how fast to cut.**

| | Figure |
|---|---|
| Spent after 12 days | 3,150 |
| Even pace by now | 2,400 |
| Pace | 131% |
| Spend per day so far | 262.50 |
| Month end at this rate | 7,875 (1,875 over budget) |
| Daily budget to finish on 6,000 | **158.33** for the remaining 18 days |

These figures came from the pacing script, and they assume day 12 is finished. If the 3,150 includes part of today, the pace is slightly worse than shown.

**Reading it next to performance:** cost per lead is 38 against a target of 50, so the spend is buying leads 24% cheaper than you need. At 38 a lead, cutting to 158.33 a day gives up roughly 49 leads over the rest of the month compared with holding the current rate.

**Two draft moves, depending on whether the 6,000 is fixed:**

1. **Budget can rise (my recommendation if the leads are good):** hold about 262 a day and approve roughly 7,875 for the month, an extra 1,875. To undo, drop the daily budget to the figure that fits whatever remains.
2. **Budget is fixed:** lower the daily budget from about 262 to 158. That is a 40% cut, which can make campaigns relearn. With 18 days left there is room to do it in two steps a few days apart (for example to about 205 now, then about 150), which is gentler than one drop.

Nothing has been changed in any account.

**Missing, so not checked:**
- The daily budget currently set in the platform. Spend per day so far is my stand-in for it.
- The split by campaign. An account-level figure can hide one campaign that is over pace and another that is under, and the cut should come from the campaigns with the worst cost per lead.
- Whether the 38 is based on leads the business would count as real. Cheap leads only justify a bigger budget if they turn into customers.

**Next check:** in one week, then again around day 20, because a late correction has few days to work.

**Open questions:**
1. Is the 6,000 a hard cap, or can it rise while cost per lead stays under 50? This decides between move 1 and move 2.
2. Can you send spend and cost per lead by campaign, so the cut or the increase lands on the right ones?
