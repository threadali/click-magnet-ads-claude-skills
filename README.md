# Click Magnet · Claude Ads Skills and Agents for Google Ads and Meta Ads

Claude ads skills for Claude Code that find the wasted spend in a Google Ads or Meta Ads account and tell you what to fix first. You get 20 skills and 7 agents for PPC audits, campaign structure, keyword research, negative keywords, Performance Max, ad copy, ad creative, conversion tracking and reporting. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 20](https://img.shields.io/badge/skills-20-brightgreen.svg)](#the-20-google-ads-and-meta-ads-skills)
[![Agents 7](https://img.shields.io/badge/agents-7-brightgreen.svg)](#the-paid-ads-agent-team)

**Who it is for.** Business owners who pay for ads, in house marketers, PPC freelancers and agencies who want Claude to work on Google Ads and Facebook Ads the way a careful media buyer does.

**What you get.**

- A straight answer on whether an account is safe to scale, checked against your own orders or leads and not only the platform's ROAS
- A Google Ads audit and a Meta Ads audit that rank every fix by the money it touches
- Break even ROAS, target CPA and the highest cost per click you can afford, worked out from your own margin
- A campaign structure sized to your budget, so each campaign gets enough conversions to learn
- Negative keywords and new keywords from your search terms report, computed by a script that protects searches that convert
- Responsive search ads that fit every character limit, and Facebook and Instagram ad copy in clearly different angles
- Creative concepts and briefs a designer or video editor can make without a meeting, plus fair rules for testing them
- Conversion tracking that counts a sale once and is proven with a real test
- A weekly check that ends in one decision and a monthly report an owner can read in two minutes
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

Three skills ship a small Python script. They need Python 3 and nothing else.

<details>
<summary>Update or remove</summary>

```
/plugin marketplace update click-magnet-ads
/plugin uninstall click-magnet-ads@click-magnet-ads
```

</details>

## The 20 Google Ads and Meta Ads skills

The skills follow the order a good account is built in, so the output of one is the input of the next.

```mermaid
flowchart LR
  A[Audit] --> B[Plan]
  B --> C[Build]
  C --> D[Track]
  D --> E[Run]
  E --> A
```

### Google Ads audit and Meta Ads audit skills

| Skill | Ask it to |
|---|---|
| `ad-account-audit` | Decide whether an account is safe to put more money into, with one verdict |
| `google-ads-audit` | Walk a Google Ads account setting by setting and rank the fixes by money at stake |
| `meta-ads-audit` | Audit a Facebook and Instagram ads account from signal to structure to creative |

### PPC planning and campaign structure skills

| Skill | Ask it to |
|---|---|
| `ads-unit-economics` | Work out break even ROAS, target CPA and the cost per click you can afford |
| `google-ads-campaign-structure` | Plan campaigns, ad groups, match types and bidding that fit the budget |
| `meta-ads-campaign-structure` | Plan a Meta account with as few ad sets as the budget can teach |
| `ppc-keyword-research` | Build a keyword list by buying intent, with ad groups and a first negative list |
| `performance-max-campaigns` | Set up or fix Performance Max and Shopping, starting with the product feed |
| `local-services-ads` | Set up and improve Google Local Services Ads for a local business |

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

### Ads optimisation and reporting skills

| Skill | Ask it to |
|---|---|
| `search-terms-mining` | Turn a search terms report into negative keywords and new keywords |
| `ad-creative-testing` | Set a fair test for each ad and call keep, iterate, stop or too early |
| `ads-weekly-check` | Check the account in six questions and make one call |
| `ads-reporting` | Write the monthly report in plain words with decisions at the end |

## The paid ads agent team

Talk to the lead. It plans the job, hands each part to a specialist, checks what comes back and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

| Agent | Talk to it when |
|---|---|
| `paid-media-lead` | A request covers more than one area and you want one plan and one answer |
| `ads-auditor` | You need a scale or stop verdict, an account audit or the weekly check |
| `google-ads-specialist` | You need structure, keywords, search terms work, Performance Max or Local Services Ads |
| `meta-ads-specialist` | You need a Meta structure, a creative test plan or a read on fatigue |
| `ad-copywriter` | You need search ads, Meta ad copy or a landing page that matches the ad |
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

## How it behaves

Every skill restates your brief, works from your data, and marks anything it could not check as not checked instead of guessing. Platform numbers are treated as evidence and your own orders or leads as the truth. Every change is written as a draft with what it is now, the change, the effect to expect and how to undo it. Nothing is launched, paused, uploaded or edited in your ad account, and no skill promises a return.

## FAQ

### Can Claude manage Google Ads?

Claude can do the thinking work of a media buyer. It audits the account, plans the structure, finds negative keywords, writes the ads and reads the results. With this set it does that from exports and screenshots, and you or your team apply the changes. It does not log in to your account and it does not press the buttons.

### How do I audit a Google Ads account with Claude?

Install the plugin, export your campaigns, keywords, search terms and conversion actions as CSV, put them in a folder and ask "Audit this Google Ads account". Claude starts with conversion tracking, walks 44 checks in eight areas and gives you the top five fixes ranked by the spend they touch. Anything it had no export for is marked not checked.

### Does it work for Facebook and Instagram ads?

Yes. `meta-ads-audit`, `meta-ads-campaign-structure`, `meta-ad-copy`, `ad-creative-briefs` and `ad-creative-testing` are written for Meta Ads, which covers Facebook and Instagram. The tracking skills cover the Meta Pixel and the Conversions API.

### Do I need to connect my ad account or an MCP server?

No. Every skill works from files you export and screenshots you share. If you already use a Google Ads or Meta Ads connector in Claude, the skills will use the data it returns and still treat every change as a draft.

### What is a good ROAS for Google Ads or Facebook Ads?

There is no good ROAS in general. Your break even ROAS is one divided by your gross margin, so a shop with a 40% margin breaks even at 2.5 and a shop with a 70% margin at about 1.43. Ask "What ROAS do I need" and `ads-unit-economics` works it out from your own numbers, along with the cost per click you can afford.

### How do I find negative keywords for Google Ads?

Export the search terms report with cost and conversions, then ask Claude to find the wasted spend. `search-terms-mining` totals cost by word group, lists the groups that never converted and checks each one against the searches that do convert, so a negative never blocks a buyer.

### Why do my Google Ads conversions not match my sales?

Each platform counts in its own way, so a steady gap is normal. A gap that changed on one date is usually a fault, such as two tags counting one sale after a site change. `conversion-tracking-audit` lines up the platform, analytics and your own records for the same dates and traces one test sale end to end.

### Does it cover LinkedIn, TikTok or Microsoft Ads?

Not as full sets yet. The creative brief skill covers vertical video for TikTok and YouTube Shorts, and the search ad and keyword skills carry over to Microsoft Ads, which uses the same headline and description limits. Account audits are written for Google Ads and Meta Ads only.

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

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories. To check the repo before a pull request run `python scripts/validate.py`.

## Credits

Made by Ali Sheikh. [Rank Arrow](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
