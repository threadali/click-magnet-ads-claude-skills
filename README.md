# Click Magnet · Claude Ads Skills and Agents for Google Ads and Meta Ads

Claude ads skills for Claude Code that find the wasted spend in a Google Ads or Meta Ads account and tell you what to fix first. You get 30 skills and 8 agents for PPC audits, paid media plans, campaign structure, keyword research, negative keywords, Performance Max, ad copy, ad creative, conversion tracking, budget pacing and reporting, plus LinkedIn Ads, Microsoft Ads, YouTube and TikTok Ads. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 30](https://img.shields.io/badge/skills-30-brightgreen.svg)](#the-30-paid-ads-skills)
[![Agents 8](https://img.shields.io/badge/agents-8-brightgreen.svg)](#the-paid-ads-agent-team)
[![Scripts 9](https://img.shields.io/badge/scripts-9-brightgreen.svg)](#the-nine-scripts)

**Who it is for.** Business owners who pay for ads, in house marketers, PPC freelancers and agencies who want Claude to work on Google Ads and Facebook Ads the way a careful media buyer does.

**What you get.**

- A straight answer on whether an account is safe to scale, checked against your own orders or leads and not only the platform's ROAS
- A Google Ads audit and a Meta Ads audit that rank every fix by the money it touches
- Break even ROAS, target CPA and the highest cost per click you can afford, worked out from your own margin
- A paid media plan that picks the one or two platforms your budget can feed, with a forecast given as a range
- A campaign structure sized to your budget, so each campaign gets enough conversions to learn
- Negative keywords and new keywords from your search terms report, computed by a script that protects searches that convert
- Responsive search ads that fit every character limit, and Facebook and Instagram ad copy in clearly different angles
- Creative concepts and briefs a designer or video editor can make without a meeting, plus fair rules for testing them
- Conversion tracking that counts a sale once and is proven with a real test
- A check before every launch, a weekly check that ends in one decision, budget pacing and a monthly report an owner can read in two minutes
- A worked example inside every skill, so you can see what a good answer looks like before you ask
- No access to your ad account needed. It works from exports and screenshots, and nothing is ever changed for you

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/click-magnet-ads-claude-skills
/plugin install click-magnet-ads@click-magnet-ads
```

Then just ask. "Audit this Google Ads account", "Find the wasted spend in this search terms report" or "Write Facebook ad copy for our spring offer". Claude picks the right ads skill by itself.

Already use the [Rank Arrow marketplace](https://github.com/threadali/rankarrow-claude-skills)? Then one line is enough.

```
/plugin install click-magnet-ads@rankarrow
```

Prefer plain files? Copy the skills and agents into your Claude folder instead. This works in macOS, Linux and Git Bash on Windows.

```
git clone https://github.com/threadali/click-magnet-ads-claude-skills
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r click-magnet-ads-claude-skills/skills/* ~/.claude/skills/
cp click-magnet-ads-claude-skills/agents/*.md ~/.claude/agents/
```

Nine skills ship a small Python script. They need Python 3 and nothing else.

<details>
<summary>Update or remove</summary>

```
/plugin marketplace update click-magnet-ads
/plugin uninstall click-magnet-ads@click-magnet-ads
```

</details>

## The 30 paid ads skills

The skills follow the order a good account is built in, so the output of one is the input of the next.

```mermaid
flowchart LR
  A[Audit] --> B[Plan]
  B --> C[Build]
  C --> D[Track]
  D --> E[Launch and run]
  E --> A
```

### Google Ads audit and Meta Ads audit skills

| Skill | Ask it to |
|---|---|
| `ad-account-audit` | Decide whether an account is safe to put more money into, with one verdict |
| `google-ads-audit` | Walk a Google Ads account setting by setting and rank the fixes by money at stake |
| `meta-ads-audit` | Audit a Facebook and Instagram ads account from signal to structure to creative |

### PPC planning, budget and campaign structure skills

| Skill | Ask it to |
|---|---|
| `paid-media-plan` | Pick the ad platforms your budget can feed and forecast the result as a range |
| `ads-unit-economics` | Work out break even ROAS, target CPA and the cost per click you can afford |
| `google-ads-campaign-structure` | Plan campaigns, ad groups, match types and bidding that fit the budget |
| `meta-ads-campaign-structure` | Plan a Meta account with as few ad sets as the budget can teach |
| `ppc-keyword-research` | Build a keyword list by buying intent, with ad groups and a first negative list |
| `performance-max-campaigns` | Set up or fix Performance Max and Shopping, starting with a script that checks the product feed |
| `local-services-ads` | Set up and improve Google Local Services Ads for a local business |
| `retargeting-audiences` | Build the retargeting lists worth having and size the budget to the list |

### Ad copy and ad creative skills

| Skill | Ask it to |
|---|---|
| `responsive-search-ads` | Write search ads that fit every limit, checked line by line with a script |
| `meta-ad-copy` | Write Facebook and Instagram ad copy in several distinct angles |
| `ad-creative-briefs` | Turn customers' words into ad concepts and ready to make briefs and video scripts |
| `competitor-ad-research` | Read competitors' ads in the public ad libraries and find the gaps |
| `ad-landing-page-check` | Check that the landing page keeps the promise of the ad |

### Conversion tracking skills

| Skill | Ask it to |
|---|---|
| `conversion-tracking-setup` | Set up Google Ads conversions, the Meta Pixel and the Conversions API, proven with a test |
| `conversion-tracking-audit` | Find out why conversions are missing, doubled or do not match your sales |

### Ads optimisation, budget pacing and reporting skills

| Skill | Ask it to |
|---|---|
| `campaign-launch-check` | Check a new campaign before it goes live and get Go, Go after fixes or No go |
| `search-terms-mining` | Turn a search terms report into negative keywords and new keywords |
| `quality-score-improvement` | Find where a low Quality Score costs the most and fix the right part |
| `ad-creative-testing` | Set a fair test for each ad and call keep, iterate, stop or too early |
| `ads-weekly-check` | Check the account in six questions and make one call |
| `ads-budget-pacing` | See whether spend is on pace for the month and what daily budget finishes on budget |
| `ads-reporting` | Write the monthly report in plain words with decisions at the end |
| `ad-policy-disapprovals` | Find why an ad was disapproved or rejected, fix it and draft the appeal |

### LinkedIn Ads, Microsoft Ads, YouTube Ads and TikTok Ads skills

| Skill | Ask it to |
|---|---|
| `linkedin-ads` | Check that a B2B customer is worth LinkedIn's costs, then build the audience and the campaign |
| `microsoft-ads` | Import Google Ads into Microsoft Advertising and fix what the import copied |
| `youtube-ads` | Plan YouTube and Demand Gen campaigns and agree how video will be measured |
| `tiktok-ads` | Check that TikTok fits the product and the creative supply, then size the structure |

## The nine scripts

Sums and file reading are done by code, so a number in an answer is never a guess. Each script is plain Python with no installs and prints a table you can paste into a report. Seven ship with a sample file. The other two, `ads_math.py` and `forecast.py`, take your numbers on the command line.

| Skill | Script | What it prints |
|---|---|---|
| `search-terms-mining` | `mine_search_terms.py` | Word groups that never converted, new keywords, and the word groups to leave alone |
| `ads-unit-economics` | `ads_math.py` | Break even ROAS, target cost, the highest affordable cost per click and the budget to learn |
| `responsive-search-ads` | `check_rsa.py` | Every headline and description with its length, and each broken limit |
| `ad-creative-testing` | `read_creative_test.py` | One call for each ad from an Ads Manager export, with the fair spend it used |
| `ads-weekly-check` | `weekly_range.py` | This week against the range of the weeks before it, measure by measure |
| `performance-max-campaigns` | `check_feed.py` | Product feed faults such as missing attributes, bad identifiers and promotional titles |
| `ads-budget-pacing` | `pacing.py` | Pace for each campaign and the daily budget that finishes the month on budget |
| `quality-score-improvement` | `quality_score.py` | The spend sitting on each weak part of Quality Score, by ad group |
| `paid-media-plan` | `forecast.py` | A low, middle and high forecast from your own ranges |

## The paid ads agent team

Talk to the lead. It plans the job, hands each part to a specialist, checks what comes back and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

| Agent | Talk to it when |
|---|---|
| `paid-media-lead` | A request covers more than one area and you want one plan and one answer |
| `ads-auditor` | You need a scale or stop verdict, an account audit, the weekly check or a check before launch |
| `google-ads-specialist` | You need structure, keywords, search terms work, Quality Score, Performance Max, Local Services Ads, YouTube or Microsoft Ads |
| `meta-ads-specialist` | You need a Meta structure, a creative test plan, a read on fatigue, retargeting lists or TikTok Ads |
| `b2b-ads-specialist` | You sell to businesses and need LinkedIn Ads or leads that turn into deals |
| `ad-copywriter` | You need search ads, Meta ad copy, a landing page that matches the ad or a fix for a rejected ad |
| `creative-director` | You need concepts, briefs, scripts or competitor ad research |
| `tracking-specialist` | Tracking needs setting up, or the numbers do not match your sales |

## A worked example

One request, "find the wasted spend in this search terms report, our target cost per sale is 50". The export is the sample that ships with the skill, for a made up shop that sells standing desks. Claude ran the skill's script on it.

```
python skills/search-terms-mining/scripts/mine_search_terms.py skills/search-terms-mining/assets/sample-search-terms.csv --target-cpa 50 --total-clicks 1840
```

The summary it printed, unedited.

| Measure | Value |
|---|---|
| Search terms read | 27 |
| Clicks | 1,017 |
| Cost | 1,641.45 |
| Conversions | 33.0 |
| Cost per conversion | 49.74 |
| Cost floor for a verdict | 50.00 (your target cost per conversion) |
| Clicks with a visible search term | 55% of 1,840 |

The negative keyword candidates it printed, unedited.

| Word group | Search terms | Clicks | Cost | Conversions in any term with it |
|---|---|---|---|---|
| converter | 3 | 154 | 239.80 | 0 |
| diy | 3 | 101 | 118.10 | 0 |
| used | 2 | 70 | 93.60 | 0 |

And the word group it refused to block.

| Word group | Search terms | Cost in terms with no conversion | Conversions in other terms |
|---|---|---|---|
| frame | 4 | 60.80 | 1.0 |

Three word groups took 451.50 of a 1,641.45 spend and never sold a desk. A fourth looked wasteful and was left alone, because one search with that word did convert. The script also said that only 55% of clicks had a visible search term, so nobody mistakes the list for the whole picture. The full output and the change list Claude wrote from it are in [docs/examples/search-terms-review.md](docs/examples/search-terms-review.md).

## More worked examples

Every skill carries its own worked example, so you can read what a good answer looks like before you install anything. Three are worth opening first.

| Example | What it shows |
|---|---|
| [A budget pacing question answered by the plugin](docs/examples/budget-pacing-reply.md) | One unedited reply from the installed plugin. Claude picked the skill, ran the script and asked whether the budget could rise before cutting a campaign that was under target |
| [A Google Ads audit report](skills/google-ads-audit/references/example-report.md) | The two coverage figures kept apart, and the top five fixes as drafts with the spend each one touches |
| [A monthly ads report](skills/ads-reporting/references/example-report.md) | The answer first, platforms in separate rows, and two decisions with a recommended answer each |

## How it behaves

Every skill restates your brief, works from your data, and marks anything it could not check as not checked instead of guessing. Platform numbers are treated as evidence and your own orders or leads as the truth. Every change is written as a draft with what it is now, the change, the effect to expect and how to undo it. Each skill ends with a short list it checks its own answer against before you see it. Nothing is launched, paused, uploaded or edited in your ad account, and no skill promises a return.

Every skill description is tested against five phrases that should load it and three that should not. The phrases sit in each skill's `evals` folder and `python scripts/check_triggers.py --run` routes all 240 of them through Claude.

## FAQ

### Can Claude manage Google Ads?

Claude can do the thinking work of a media buyer. It audits the account, plans the structure, finds negative keywords, writes the ads and reads the results. With this set it does that from exports and screenshots, and you or your team apply the changes. It does not log in to your account and it does not press the buttons.

### How do I audit a Google Ads account with Claude?

Install the plugin, export your campaigns, keywords, search terms and conversion actions as CSV, put them in a folder and ask "Audit this Google Ads account". Claude starts with conversion tracking, walks 44 checks in eight areas and gives you the top five fixes ranked by the spend they touch. Anything it had no export for is marked not checked.

### Does it work for Facebook and Instagram ads?

Yes. `meta-ads-audit`, `meta-ads-campaign-structure`, `meta-ad-copy`, `ad-creative-briefs`, `ad-creative-testing` and `retargeting-audiences` are written for Meta Ads, which covers Facebook and Instagram. The tracking skills cover the Meta Pixel and the Conversions API.

### Does it cover LinkedIn Ads, TikTok Ads, YouTube Ads or Microsoft Ads?

Yes, with one skill each. `linkedin-ads` checks whether a B2B customer is worth LinkedIn's costs before it builds anything. `microsoft-ads` handles the import from Google Ads and what it copies wrong. `youtube-ads` covers video and Demand Gen campaigns and how to measure them. `tiktok-ads` checks the product and the video supply first. The deep account audits are written for Google Ads and Meta Ads.

### Should I use Google Ads or Facebook Ads?

It depends on whether people already search for what you sell. If they do, start with Google Search. If they do not, you have to create the demand, and Meta is usually where that starts. Ask "Which ad platform should I use" and `paid-media-plan` marks each platform against your business, picks as many as your budget can feed and gives a forecast as a range.

### Do I need to connect my ad account or an MCP server?

No. Every skill works from files you export and screenshots you share. If you already use a Google Ads or Meta Ads connector in Claude, the skills will use the data it returns and still treat every change as a draft.

### What is a good ROAS for Google Ads or Facebook Ads?

There is no good ROAS in general. Your break even ROAS is one divided by your gross margin, so a shop with a 40% margin breaks even at 2.5 and a shop with a 70% margin at about 1.43. Ask "What ROAS do I need" and `ads-unit-economics` works it out from your own numbers, along with the cost per click you can afford.

### How do I find negative keywords for Google Ads?

Export the search terms report with cost and conversions, then ask Claude to find the wasted spend. `search-terms-mining` totals cost by word group, lists the groups that never converted and checks each one against the searches that do convert, so a negative never blocks a buyer.

### How do I improve my Quality Score?

Fix the part that is weak, on the keywords where it costs money. Export your keywords with the Quality Score columns and ask "Improve our Quality Score". `quality-score-improvement` shows how much spend sits on a weak expected click rate, ad relevance or landing page experience, ad group by ad group. A keyword with a low score that already sells under your target is left alone.

### Why was my ad disapproved?

Usually for one line, one image or the page it leads to. Paste the notice and the ad and ask "Why was my ad disapproved". `ad-policy-disapprovals` finds the cause, writes a fix beside the original and drafts an appeal only when the ad already follows the policy. It will not help anyone hide a claim from a reviewer.

### Why do my Google Ads conversions not match my sales?

Each platform counts in its own way, so a steady gap is normal. A gap that changed on one date is usually a fault, such as two tags counting one sale after a site change. `conversion-tracking-audit` lines up the platform, analytics and your own records for the same dates and traces one test sale end to end.

### Why does it not give my account a score out of 100?

A score hides which problem matters. An account with one double counted conversion and forty tidy settings would score well and still be reporting sales that never happened. So the audits give a verdict and a list of fixes ranked by the money each one touches, and they keep "how much was checked" apart from "how much passed".

### Does it work outside Claude Code?

The skills are plain Markdown in the open Agent Skills format, so tools that read `SKILL.md` folders can use them. The plugin commands and the agents need Claude Code.

### Will it change anything in my ad account?

No. Every budget, bid, keyword, ad and tracking change is a draft for you to approve and apply.

### Is it free?

Yes. Everything here is under the MIT licence. You only need your own Claude plan.

## More Claude skills from Rank Arrow

All sets install the same way and work together. The hub that lists them all is [Rank Arrow · Claude Skills](https://github.com/threadali/rankarrow-claude-skills).

| Skill set | What it helps with |
|---|---|
| [Page One](https://github.com/threadali/page-one-seo-claude-skills) | SEO audits, keyword research, topical maps and content briefs |
| [Answerable](https://github.com/threadali/answerable-aeo-claude-skills) | AEO and getting named in AI answers |
| [SEO Agency Autopilot](https://github.com/threadali/seo-agency-autopilot-claude-skills) | Running an SEO agency day to day |
| [Converted](https://github.com/threadali/converted-cro-claude-skills) | Conversion rate optimisation |
| [Measured](https://github.com/threadali/measured-analytics-claude-skills) | Analytics and tracking |
| [Human Touch](https://github.com/threadali/human-touch-copywriting-claude-skills) | Copywriting that reads like a person |
| [Scroll Stopper](https://github.com/threadali/scroll-stopper-video-claude-skills) | Short video |
| [Feed Worthy](https://github.com/threadali/feed-worthy-social-claude-skills) | Social media content |
| [Inbox Ready](https://github.com/threadali/inbox-ready-email-claude-skills) | Email marketing |
| [Press Worthy](https://github.com/threadali/press-worthy-pr-claude-skills) | Digital PR and earned coverage |
| [Pipeline Full](https://github.com/threadali/pipeline-full-sales-claude-skills) | Sales |
| [Fast Lane](https://github.com/threadali/fast-lane-performance-claude-skills) | Web performance and Core Web Vitals |
| [Pixel Perfect](https://github.com/threadali/pixel-perfect-design-claude-skills) | Design |
| [Ship It](https://github.com/threadali/ship-it-webdev-claude-skills) | Web development |
| [Locked Down](https://github.com/threadali/locked-down-security-claude-skills) | Security |

## Why I built this

I run an SEO and marketing agency, and for many of our clients paid ads sit right next to the SEO work. These are the checks my team runs before a client puts more money into an ad account. I wanted Claude to work the same way we do, with the same doubts about platform numbers, so the output is something you can act on.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories. To check the repo before a pull request run `python scripts/validate.py` and `python scripts/check_triggers.py`.

## Credits

Made by Ali Sheikh. [Rank Arrow](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
