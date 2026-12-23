# The agent team

A team of Claude Code agents that work like a real paid ads agency. You talk to the paid media lead. The lead plans the work, hands each part to the right specialist, checks what comes back and gives you one result. Nothing is launched, paused or changed in any ad account without your approval.

| Agent | Does | Skills it uses |
|---|---|---|
| `paid-media-lead` | Plans, sets the target cost, hands off, checks and reports back | ads-unit-economics, ads-reporting, and all others through the team |
| `ads-auditor` | Scale or stop verdicts, account audits, the weekly check | ad-account-audit, google-ads-audit, meta-ads-audit, ads-weekly-check |
| `google-ads-specialist` | Structure, keywords, search terms, Performance Max and Shopping, Local Services Ads | google-ads-campaign-structure, ppc-keyword-research, search-terms-mining, performance-max-campaigns, local-services-ads |
| `meta-ads-specialist` | Structure, learning phase, creative tests, fatigue | meta-ads-campaign-structure, ad-creative-testing |
| `ad-copywriter` | Search ads, Meta ad copy, landing page message match | responsive-search-ads, meta-ad-copy, ad-landing-page-check |
| `creative-director` | Concepts, briefs, scripts, competitor ad research | ad-creative-briefs, competitor-ad-research |
| `tracking-specialist` | Conversion setup and proof, numbers that do not match | conversion-tracking-setup, conversion-tracking-audit |

## How a job flows
1. You ask the lead, for example "audit our Google and Meta accounts and tell us whether we can double the budget".
2. The lead restates the brief in five lines, works out the target cost from your own margin and plans the tasks.
3. Each specialist gets a short brief with the goal, inputs, target cost, scope and what done looks like.
4. The lead checks each result against the skill's rules and sends back anything with a gap.
5. You get one answer with the conclusion first, then the plan, then open questions with a recommended answer for each.

## Hand-off rules every agent follows
- Specialists draft. You approve. No agent launches, pauses, uploads or edits anything in an ad account.
- Missing data is marked missing or not checked, never guessed.
- While tracking is in doubt, no agent recommends a budget change.
- Risky tactics get one plain warning, then the decision is yours.
