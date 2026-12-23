---
name: meta-ad-copy
description: Write Facebook and Instagram ad copy as primary text, headline and description, in several distinct angles with short and long versions, built from real customer language and checked against Meta's ad rules. Use when asked to write Facebook ad copy, Instagram ad captions, Meta ads primary text, ad headlines for Facebook, copy variations to test, a hook for a social ad, to rewrite an ad that gets no clicks, or to write copy that stays inside Meta's ad rules. For an ad that was already rejected use ad-policy-disapprovals.
metadata:
  version: 1.0.0
---

# Meta ad copy

On Facebook and Instagram nobody asked to see the ad. The first line has to earn the next one, and the copy has to sound like the feed it sits in. Good Meta copy comes from what customers already say, shaped into a few clearly different angles so the platform can find which one lands.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Collect the brief.** Product and offer, who it is for, the landing page, the proof the business can show, the creative the copy will sit beside, tone, and anything that must not be said.
2. **Gather real customer language.** Reviews, support messages, sales call notes and comments on past ads. Lift the exact phrases people use for the problem and the result. If none are supplied, ask, and if none exist say the copy is built on assumptions.
3. **Offer angles before writing.** Present five to eight angles in one line each, such as the problem, the result, proof from a customer, a comparison with the old way, the main objection answered, a demonstration, the founder's reason and the offer. Let the person pick. Then write only the chosen ones.
4. **Write each chosen angle in three parts.**

   | Part | What it does | Length that works |
   |---|---|---|
   | Primary text | Hook in the first line, then the reason to care and the next step | The hook fits before the see more cut, roughly the first 125 characters. Write one short and one longer version |
   | Headline | The offer or outcome in plain words | Short enough to read at a glance, roughly 40 characters or fewer |
   | Description | A supporting detail, shown only in some placements | A few words |

   These lengths are working guides. Meta trims text differently in each placement, so check the ad preview.
5. **Make the first line do one job.** Name the moment the buyer recognises, state a specific result, or open with a customer's own words. One idea. No warm up.
6. **Match the copy to the creative.** If the image or video already says it, the text adds the next thing instead of repeating it.
7. **Run the policy check** on every version. No line implies knowing something personal about the reader, such as their health, money, religion or age. No before and after promises for health or weight. No claim the business cannot prove. No invented urgency. Housing, jobs, credit and political or social issue ads follow the special category rules.
8. **Hand over a test set** with the angle of each version named, so results can be read by angle through `ad-creative-testing`.

## Output format
The angles offered and the ones chosen. For each chosen angle, a short and a long primary text, two headlines and one description, with character counts. The policy check result per version. The claims the business must confirm. A naming label for each version.

## Worked example
A made up desk shop supplied two lines from its reviews, "my back stopped aching by week two" and "I thought it would wobble, it does not". Eight angles were offered in one line each and the owner picked two. This is the test set that came back.

| Label | Part | Text | Characters |
|---|---|---|---|
| `Problem_LongDay_v1` | Primary text, short | Eight hours in a chair is a long day for any back. Stand for the afternoon instead. | 83 |
| `Problem_LongDay_v1` | Primary text, long | Eight hours in a chair is a long day for any back. Stand for the afternoon instead. Dual motor desk, sits to stands in 12 seconds. Try it at home for 30 days. | 158 |
| `Problem_LongDay_v1` | Headline | Stand up at the press of a button | 33 |
| `Problem_LongDay_v1` | Description | 30 day home trial | 17 |
| `Objection_Wobble_v1` | Primary text, short | "I thought it would wobble. It does not." That is the line we hear most from buyers. | 84 |
| `Objection_Wobble_v1` | Primary text, long | "I thought it would wobble. It does not." That is the line we hear most from buyers. Dual motor frame, holds 120 kg, 10 year frame warranty. | 140 |
| `Objection_Wobble_v1` | Headline | The standing desk that stays still | 34 |
| `Objection_Wobble_v1` | Description | 10 year frame warranty | 22 |

What the policy check caught. The first draft of the problem angle opened with "Back aching by 3pm?". That line tells the reader the ad knows something about their health, which Meta's rule on personal attributes does not allow. It was rewritten to describe the day and not the reader. The claims the owner has to confirm before anything runs are the 12 seconds, the 120 kg, the 10 year warranty, the 30 day trial and that the wobble line is a real review.

## Check before you send
- Angles were offered first, and only the chosen ones were written.
- Each version differs from the others by angle, and its label names the angle.
- The hook of each primary text fits in about the first 125 characters, and counts are shown.
- Every version passed the policy check, with any rewrite explained.
- Every number, quote and result is listed for the business to confirm.

## Rules that matter
- Versions differ by angle, not by swapping one adjective. Five rewordings of one idea are one ad.
- Every number, quote and result comes from the business. No invented testimonial, review or statistic, ever.
- Write the way the customer talks. Cut any line that sounds like an advert from ten years ago.
- Emoji and capitals are used only if the brand already uses them.
- The copy is a draft. Nothing is published without approval.
