# Worked example, a search terms review

This is the output of the `search-terms-mining` script on the sample export that ships with the skill. The shop and its numbers are made up for the example. It is not a client. The run used a target cost per conversion of 50 and 1,840 total clicks for the same campaign and dates.

```
python skills/search-terms-mining/scripts/mine_search_terms.py skills/search-terms-mining/assets/sample-search-terms.csv --target-cpa 50 --total-clicks 1840
```

The tables below are printed by the script, unedited. The last section, What Claude does with it, is written by the skill from those tables.

## Search terms summary

| Measure | Value |
|---|---|
| Search terms read | 27 |
| Clicks | 1,017 |
| Cost | 1,641.45 |
| Conversions | 33.0 |
| Cost per conversion | 49.74 |
| Cost floor for a verdict | 50.00 (your target cost per conversion) |
| Clicks with a visible search term | 55% of 1,840 |

## Converting terms to review as keywords

| Search term | Clicks | Cost | Conversions | Cost per conversion | Status in export |
|---|---|---|---|---|---|
| electric standing desk | 212 | 402.80 | 14.0 | 28.77 | Added |
| standing desk with drawers | 64 | 118.40 | 5.0 | 23.68 | None |
| dual motor standing desk | 41 | 82.00 | 3.0 | 27.33 | Added |
| adjustable height desk for home office | 48 | 91.20 | 3.0 | 30.40 | None |
| l shaped standing desk | 39 | 72.15 | 2.0 | 36.08 | None |
| best standing desk under 500 | 57 | 96.90 | 2.0 | 48.45 | None |
| white electric standing desk 140cm | 12 | 22.80 | 1.0 | 22.80 | None |
| standing desk for tall person | 16 | 30.40 | 1.0 | 30.40 | None |
| bamboo standing desk | 19 | 36.10 | 1.0 | 36.10 | None |
| standing desk frame only | 33 | 56.10 | 1.0 | 56.10 | None |

## Single terms over the floor with no conversions

| Search term | Clicks | Cost |
|---|---|---|
| standing desk converter | 88 | 140.80 |
| diy standing desk | 52 | 62.40 |
| used standing desk | 44 | 57.20 |
| cheap standing desk converter | 37 | 55.50 |

## Word groups that never converted (negative keyword candidates)

| Word group | Search terms | Clicks | Cost | Conversions in any term with it |
|---|---|---|---|---|
| converter | 3 | 154 | 239.80 | 0 |
| diy | 3 | 101 | 118.10 | 0 |
| used | 2 | 70 | 93.60 | 0 |

Costs overlap between rows when one search term holds two word groups. Do not add them up.

## Word groups under the floor (too little spend to judge, decide on intent alone)

| Word group | Search terms | Clicks | Cost |
|---|---|---|---|
| jobs | 2 | 15 | 17.10 |

## Word groups to leave alone (they waste money and also convert)

| Word group | Search terms | Cost in terms with no conversion | Conversions in other terms |
|---|---|---|---|
| frame | 4 | 60.80 | 1.0 |

A negative on any of these would block buyers. Look at the single terms instead.

Every row is a draft. Check each negative against the converting terms and get approval before adding it.

## What Claude does with it

The skill then turns the tables into a change list for approval. On this export that list reads as follows.

| Action | Term or word group | Match type | Level | Cost | Conversions | Reason |
|---|---|---|---|---|---|---|
| Negate | converter | Phrase | Campaign | 239.80 | 0 | Three searches for a different product, well over the floor |
| Negate | diy | Broad | Shared list | 118.10 | 0 | Three searches from people who want to build, not buy |
| Negate | used | Broad | Shared list | 93.60 | 0 | Two searches for second hand desks, which the shop does not sell |
| Negate, if the owner agrees | jobs | Broad | Shared list | 17.10 | 0 | Under the floor, so decided on meaning alone |
| Add | standing desk with drawers | Phrase | New ad group | 118.40 | 5 | Converts at 23.68 and has no keyword or page of its own |
| Add | l shaped standing desk | Phrase | New ad group | 72.15 | 2 | Converts under target and needs its own landing page |
| Leave alone | frame | | | 60.80 | 1 | Wastes a little and also sells frames, so a negative would block buyers |

Only 55% of clicks had a visible search term, so this list covers a little over half of the clicks the campaign paid for. The three firm negatives covered 451.50 of spend in the month, measured from the export. None of them shares a search term with another, so on this export the costs can be added.
