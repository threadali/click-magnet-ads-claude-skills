---
name: campaign-launch-check
description: Run a pre launch check on a new Google Ads or Meta Ads campaign before it goes live, covering tracking proven with a test, budget and bid settings, location and language, networks and placements, the ads and where they send people, policy and naming, then give Go, Go after fixes or No go with a watch plan for day one, day three and day seven. Use when asked to check a campaign before launch, for a campaign launch checklist or PPC launch checklist, to QA a campaign build, whether a new campaign is ready to go live, to review campaign settings before publishing, or what to watch in the first week after launch.
metadata:
  version: 1.0.0
---

# Campaign launch check

The dearest mistakes in paid ads are made in the first hour. A wrong location, a budget typed as a daily figure when a monthly one was meant, a conversion that fires on every page. This check reads a finished build before it is switched on, stops the launch for the faults that burn money, and says what to look at in the first week.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Collect the build.** Screenshots or an export of the campaign settings, the ad sets or ad groups, the ads with their final URLs, the budget and bid strategy, and the conversion being optimised for. Also the plan it was built from, with the budget and the target cost. Anything not supplied is marked not checked.
2. **Compare the build with the plan.** Budget, places, audience or keywords, and the conversion. A build that differs from the approved plan is a finding even when the setting is sensible.
3. **Mark the checks** in `references/launch-checklist.md`. Each one gets Pass, Fail, Not checked or Does not apply, with what was seen. The checks marked critical decide the verdict.
4. **Open every destination.** Each final URL is opened, on a phone where a browser tool allows it, and the form or checkout is tried with test details. A URL that was not opened is not checked.
5. **Give one verdict.**

   | Verdict | When |
   |---|---|
   | No go | A critical check is a proven Fail |
   | Go after fixes | No critical Fail, and one or more other checks fail. List the fixes, which are made before launch |
   | Go | Critical checks pass and nothing else fails |
   | Not decided | A critical check is Not checked. Name what is needed to settle it |

6. **Write the watch plan.** What to look at and when, with the sign that means stop.

   | When | Look at | Stop and check if |
   |---|---|---|
   | Two hours in | Ads approved, impressions started, spend moving | Nothing is serving, or spend is far ahead of the daily budget |
   | Day one | Search terms or placements, the first clicks, the first conversion in the platform and in the business's own records | A conversion shows in the platform with no order or lead behind it |
   | Day three | Cost per click against the forecast, the share of spend by ad group or ad set | One ad group or placement takes most of the spend for the wrong searches or sites |
   | Day seven | The first read through `ads-weekly-check` | Clicks have passed the number that rules out the conversion rate the plan needs, with no conversion |

   No call on performance is made before day seven, and not before the campaign has had the clicks that `ads-unit-economics` says it needs.

## Worked example
A made up desk shop built a non brand search campaign and asked whether it could go live. The rows that decided it.

| Check | Critical | Mark | What was seen |
|---|---|---|---|
| S1 A test conversion was seen in the platform and in the business's records | Yes | Pass | Test order on 2 December 2026, seen in Google Ads the next morning and in the store |
| S3 The budget in the build matches the plan | Yes | Fail | The plan says 90 a day. The build says 900 a day |
| G2 Location is set to presence | Yes | Fail | Set to presence or interest, United Kingdom |
| G4 Display Network is off on a search campaign | | Fail | Still on, as it is by default |
| S6 Every final URL opens and matches its ad | Yes | Pass | Three category pages opened and each repeats its ad group's promise |
| S7 The form or checkout completes on a phone | Yes | Not checked | No browser tool was connected |

**Verdict. No go.** Two critical checks fail. The daily budget is ten times the plan, and the location setting would show ads to people outside the United Kingdom who are only interested in it. Fix both and switch the Display Network off, then send one test order from a phone, and the verdict becomes Go.

## Output format
The verdict in one line with its reason. The check table with mark and what was seen. The fix list in order, critical first. What was not checked and what would settle it. The watch plan with dates filled in.

## Check before you send
- The build was compared with the approved plan, line by line for budget, places and conversion.
- Every final URL was opened, or marked not checked.
- There is exactly one verdict, and it follows the verdict table.
- The watch plan has real dates and a stop sign for each look.
- Nothing was switched on.

## Rules that matter
- A check without evidence is Not checked. It is never Pass.
- Tracking that has not been tested with a real conversion is a critical Fail, whatever the tag tool says.
- Defaults are read as carefully as choices. Most launch faults are settings nobody chose.
- The check judges the build, not the idea. Doubts about the offer or the page go in a separate note.
- Nothing is launched, paused or edited without approval.
