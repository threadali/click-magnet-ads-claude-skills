---
name: microsoft-ads
description: Set up, import and audit Microsoft Advertising, the ads on Bing, with a check that it is worth adding, a clean import from Google Ads, the settings that need fixing after an import, UET conversion tracking, the audience network, LinkedIn profile targeting and reporting kept apart from Google. Use when asked about Microsoft Ads or Bing Ads, how to import Google Ads into Microsoft Advertising, whether Bing Ads are worth it, UET tag setup, why Microsoft Ads conversions are missing, Microsoft Audience Network spend, for a Bing Ads audit, or how to advertise on Bing, Yahoo or DuckDuckGo search.
metadata:
  version: 1.0.0
---

# Microsoft Ads

Microsoft Advertising sells the search ads on Bing and on partner search sites. It has a fraction of Google's searches and usually less competition, so for a business whose Google Search already pays, it can add sales at a similar or lower cost. Nearly every Microsoft account starts as an import from Google, and nearly every problem comes from what the import copied without anyone checking.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Decide whether it is worth adding.** It is a second step, taken after Google Search meets its target. For a rough idea of size, look in the site's analytics at the share of organic search visits that come from Bing and its partners. A site that gets almost none of its search visits there should expect little from ads there.
2. **Import with a choice, not with everything.** Use Microsoft's import from Google Ads. Bring over the search campaigns that meet their target. Leave the losers, the experiments and anything paused for a reason. Decide on purpose whether the import runs once or on a schedule. A scheduled import can overwrite changes made in Microsoft, so say which side is the master.
3. **Fix what the import copied.**

   | Area | What to check after the import |
   |---|---|
   | Budgets | They arrive at Google's level. Scale them to the smaller volume, then raise them if they are spent |
   | Bidding | Targets were learned on Google's data. Start without a target, and add one after Microsoft has its own conversions |
   | Conversions | Google's conversion actions do not come across as working tracking. Set up UET and conversion goals, then test |
   | Tracking links | Turn on auto tagging so the Microsoft click identifier is added. Change any tracking values that still say google |
   | Networks | Review search partners and the audience network on purpose. Both can spend without anyone having chosen them |
   | Locations | Confirm each campaign targets people in the place, not people interested in it |
   | Negatives | Confirm the shared negative lists arrived and are attached |
   | Ads and assets | Open them. Check that nothing was cut or disapproved under Microsoft's own policies |
   | Automated campaigns | An imported Performance Max campaign is read line by line before it is switched on |

4. **Prove the tracking.** The UET tag on every page, a conversion goal for each real outcome with value where there are sales, consent handled where the law asks, and one real test conversion seen in Microsoft Advertising and in the business's own records. Use `conversion-tracking-setup` for the plan and the test.
5. **Use what is different here.** Microsoft can adjust bids by LinkedIn profile, which means company, industry and job function, in the markets where that is offered. For a B2B advertiser that is worth a test as a bid adjustment on search campaigns. Check the account's own device and hour reports before assuming who the audience is.
6. **Run it as its own account.** People search differently here. Do a search terms review on Microsoft's own export with `search-terms-mining`, keep its own negative lists, and write responsive search ads to the same limits of 30 and 90 characters.
7. **Report it apart.** Microsoft counts conversions its own way. Its numbers sit in their own row and are never added to Google's. The total comes from the business's own records.

## Worked example
A made up desk shop imported its two Google search campaigns and asked why Microsoft showed spend and no sales after a week. The fix list, as drafts.

| # | What it is now | The change | Effect to expect | How to undo |
|---|---|---|---|---|
| 1 | No UET tag on the site. The imported conversion goal has recorded nothing | Add the UET tag, create a purchase goal with value, place one test order | Sales start to show. Until then no result can be judged | Remove the tag |
| 2 | The non brand campaign has Google's daily budget of 90 and a target cost learned on Google | Lower the budget to 15 a day and remove the target | Spend fits the smaller volume while Microsoft collects its own data | Set both back |
| 3 | The audience network is on and took 41% of the week's spend | Turn it off for search campaigns for now | Spend goes to searches only | Turn it back on as a test later |
| 4 | The import is scheduled daily | Change to a one time import and manage Microsoft by hand | Fixes 2 and 3 are not overwritten tomorrow | Schedule it again |

The answer leads with tracking. With no working conversion goal, the week's result is unknown and not bad, and nothing is paused.

## Output format
The verdict on whether Microsoft is worth adding, with the evidence. The import plan with which campaigns and which schedule. The fix table from the import areas, as drafts. The tracking plan and test result. What will be reported, in its own row. What was not checked.

## Check before you send
- The answer says whether Google Search already meets its target, or marks that as not checked.
- Every area in the import table has a mark or is marked not checked.
- A real test conversion was seen, or tracking is named as unproven.
- The import schedule is stated, with which side is the master.
- Microsoft numbers are never added to Google numbers.

## Rules that matter
- No result is judged before UET has recorded a real conversion.
- An import is never switched on unread.
- Shares of search and typical costs are not quoted without a source, a place and a date.
- Screens and feature names change. Confirm a setting in Microsoft's help pages before telling anyone it is wrong.
- Nothing is imported, changed or switched on without approval.
