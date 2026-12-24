# 08 Measurement plan (Performance Agent)

## Metric tree
Goal: prove Tranche 2 demand in 90 days, then new ARR from Australian practices in 12 months.
- Pipeline = partner-sourced opportunities + installed-base expansion opportunities + network pilots
- Win rate, split by recorded alternative (email, Microsoft 365, practice portal)
- Deal size (seats x plan)
- Activation in the installed base (first document request sent)

## Metrics by play

| ID | Play | Leading metric | Lagging metric | Baseline | Target (from 06) | Source | Owner role | Cadence |
|---|---|---|---|---|---|---|---|---|
| K-1 | G-1 | Partners enabled (quiz passed) | Partner-sourced qualified opportunities | 0 | 20 enabled; 40 opps by day 90 | Partner portal; CRM opportunity source | Partner marketing | Weekly |
| K-2 | G-1 | Co-branded email click to meeting rate | Win rate vs status quo email | [TO VERIFY] | 25% win rate | CRM competitor field | Sales ops | Fortnightly |
| K-3 | G-2 | Accounts sending a first document request | Expansion opportunities | [INTERNAL] current adoption | +20% activation by week 6 | Product analytics | Customer success | Weekly |
| K-4 | G-3 | Meetings with networks | Pilots started | 0 | 2 pilots | CRM | Inside sales | Fortnightly |
| K-5 | G-1 | Landing page conversion | Trials to paid | [GAP: page not live] | Set after 2 weeks of data | Web analytics | Web marketing | Weekly |

**Gap:** the CRM needs a required "alternative faced" field with the values from 03 (A-1 to
A-6), or K-2 cannot be measured. Owner: sales ops.

## Decision rules
- **Week 2:** if fewer than 5 partners are enabled, fix the recruitment message (agent 4) before the webinar.
- **Week 6:** if K-3 activation rises less than 10%, test the in-app message wording (experiment E-1).
- **Day 90 (kill criteria from 01, unchanged):** fewer than 10 partner-sourced qualified opportunities, or win rate below 15% against status quo email, means stop paid spend and return to agents 2 and 4. Between 10 and 40 opportunities, fix and extend 60 days. Above 40 with win rate at or above 25%, scale to G-4 and plan NZ separately.

## Attribution
Opportunity source field for pipeline (partner, customer success, inside sales, web). First
touch only for awareness reporting. Multi-touch is not attempted at this volume.

## Experiments
| ID | Hypothesis (assumption in 06) | Change | Metric | Sample |
|---|---|---|---|---|
| E-1 | Compliance framing activates more than speed framing | Two in-app message variants | K-3 | 200 accounts per arm [TO VERIFY base size] |
| E-2 | A starter bundle lifts partner conversion | Bundle vs plain trial in partner offers | K-1 lagging | 10 partners per arm |
| E-3 | Principals respond to breach risk more than to admin time | Two email subject lines | K-2 leading | 1,000 sends per arm |

## Feedback route
- Low response or clicks: agent 4 Positioning.
- Buyers say the problem is different: agent 2 Customer Intelligence.
- Losses to one alternative: agent 3 Competitive Intelligence.
- A segment that never converts: agent 6 GTM Architect.
- AUSTRAC guidance or a privacy start date changes: agent 1 Market Intelligence.

## Review calendar
Week 2 (15 Feb 2027), week 6 (15 Mar 2027), day 90 (2 May 2027).

## Dashboard spec
Reuse the `dashboard.html` pattern from the market intelligence pack: one card per K- metric
with target, actual and status (on track, fix, stop), and a table of opportunities by
alternative faced.
