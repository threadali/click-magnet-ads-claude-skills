---
name: responsive-search-ads
description: Write Google responsive search ads that fit the limits, with up to 15 headlines of 30 characters, 4 descriptions of 90 characters, display paths, pinning advice and matching sitelinks and callouts, then check every line with a script. Use when asked to write Google Ads copy, search ad headlines and descriptions, an RSA, ad copy for a keyword or ad group, to improve ad strength, to fix headlines that are too long, to rewrite ads with a low click through rate, or to write ads for Microsoft Ads search campaigns.
metadata:
  version: 1.0.0
---

# Responsive search ads

Google mixes the headlines and descriptions you give it and shows up to three headlines and two descriptions at a time. So every line has to make sense next to any other line, and the set has to cover different reasons to click. Fifteen headlines that say the same thing in new words give Google nothing to test.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Collect the brief.** The ad group theme and its main keywords, the landing page, the offer, proof the business can show such as ratings, years, numbers and guarantees, anything legal that must appear, and the brand's tone. Read the landing page. An ad may only promise what the page delivers.
2. **Plan the headline mix before writing.** Spread the 15 slots over different jobs.

   | Job | Slots | What it says |
   |---|---|---|
   | Match the search | 3 or 4 | The keyword theme in the searcher's words |
   | Benefit | 3 or 4 | What the buyer gets or avoids |
   | Proof | 2 or 3 | Ratings, numbers, awards, years, guarantees that are true |
   | Offer and price | 2 or 3 | Price from, delivery, trial, discount with its real terms |
   | Action | 1 or 2 | What to do next |
   | Brand | 1 | The business name |

3. **Write headlines of 30 characters or fewer** and descriptions of 90 or fewer. Each description is a complete thought that works alone and with any other. Put the strongest reason and a clear next step in the first two.
4. **Add the paths.** Two display paths of 15 characters or fewer that echo the theme.
5. **Pin sparingly.** Pin only what must always show, such as a legal line or the brand. Each pin removes combinations Google could have tested.
6. **Write the assets that ride with the ad.** At least four sitelinks with their own descriptions, a handful of callouts and one structured snippet set, each pointing at something real on the site.
7. **Check with the script, never by eye.** Save the draft in the plain format shown in `scripts/check_rsa.py` and run it. Fix every line it marks and run it again until it reports no broken limit.

   ```
   python scripts/check_rsa.py draft.txt --keyword "standing desk"
   ```

   If the script cannot run, count the characters of every line with code and show the counts.
8. **Show the result for approval** with the character count next to every line.

## Output format
A table of headlines with number, text, character count, job and pin. A table of descriptions with counts. Paths. Sitelinks, callouts and snippets. The script result. A short note on which claims need the business to confirm they are true.

## Rules that matter
- No line goes out over its limit. A line that is one character over is rewritten, not trimmed mid word.
- No exclamation mark in a headline, at most one in a description, no words in capitals for emphasis and no phone number in the text. Google disapproves these.
- Every number, rating, price and guarantee comes from the business or the landing page. Nothing is invented to fill a slot.
- Keyword insertion is used only where every keyword in the ad group reads naturally in the line, and its fallback text is counted.
- Ad strength is a hint. A rating of excellent with a weak offer still loses.
- Trademarks of other companies stay out of ad text unless the business has the right to use them.
- The ad is a draft. Nothing is uploaded without approval.
