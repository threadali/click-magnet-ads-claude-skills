# Example Google Ads audit report

The account is made up for the example. It belongs to a shop that sells standing desks and spends about 3,160 a month. The review covered 1 to 30 November 2026. The layout is the one the skill asks for.

## Conclusion

Conversions are counted twice, so every cost and return figure in the account is wrong and comes first. After that, about 450 a month goes to three kinds of search that never sold a desk, and the one campaign that beats its target is held back by its budget.

## How much was checked

| Area | Checks | With evidence | Passed |
|---|---|---|---|
| 1. Conversion tracking | 8 | 8 | 6 |
| 2. Structure | 7 | 7 | 6 |
| 3. Keywords and search terms | 6 | 5 | 3 |
| 4. Bidding and budget | 5 | 5 | 3 |
| 5. Ads and assets | 5 | 5 | 4 |
| 6. Landing pages | 4 | 0 | 0 |
| 7. Performance Max and Shopping | 6 | 3 | 2 |
| 8. Account hygiene | 3 | 3 | 1 |
| All | 44 | 36 | 25 |

Checks with evidence, 36 of 44. Checks passed, 25 of 36. The two figures are kept apart on purpose. Landing pages were not checked because no browser was available, and three Performance Max checks need Merchant Center access.

## Top five fixes by money at stake

| # | Check | Spend it touches | What it is now | The change | Effect to expect | How to undo |
|---|---|---|---|---|---|---|
| 1 | 1.3 | All 3,164.55 | Two primary purchase actions, a Google tag and an imported analytics purchase, count the same order | Set the imported action to secondary | Reported purchases fall by the doubled share and bidding relearns for a week or two | Set the action back to primary |
| 2 | 2.5 | 1,612.75 | The non brand search campaign targets people in or interested in the United Kingdom | Change to presence only | Fewer clicks from people the shop cannot deliver to | Switch the setting back |
| 3 | 3.4 | 451.50 | No negative list. Three word groups (converter, diy, used) spent this with no sale | Add the three negatives worked out by `search-terms-mining` | That spend stops. The converting searches were checked and none is blocked | Remove the negatives |
| 4 | 4.3 | 402.10 | Non brand search beats its target and lost 22% of impressions to budget, while Performance Max spends freely over target | Move 10 a day from Performance Max to non brand search | More of the searches that already sell. Judge after two weeks | Move the 10 a day back |
| 5 | 8.1 | Whole account | Auto applied recommendations are on, including one that adds broad match keywords | Turn off every one that was not chosen on purpose | No keyword or bid change arrives unreviewed | Turn them back on |

Fix 1 comes before the rest whatever the spend, because the other four are judged on conversion data.

## Not checked, and what would settle it

| Checks | What is needed |
|---|---|
| 6.1 to 6.4 | A browser tool, or screenshots of the three highest spend landing pages on a phone |
| 7.4, 7.5, 7.6 | The Merchant Center issues list and the Performance Max insights export |
| 3.6 | The keywords export with the Quality Score columns added |

Nothing was changed in the account. Each fix waits for approval.
