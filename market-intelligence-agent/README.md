# AI market intelligence agent

A scheduled AI agent that reads about 300 market sources, scores every signal, and delivers an executive report that says what to do, who owns it and by when.

I designed it for a B2B file-sharing and client-workflow SaaS selling to SMB and mid-market professional services (accounting, legal, wealth and healthcare) in the US, the UK and Ireland, and Australia and New Zealand.

**Case study:** [open the page](https://survashi148-stack.github.io/gtm-agents-and-skills/market-intelligence-agent/)

This repository holds the case study and a generic, reusable version of the agent. Company names, source picks and report content from the original setup are left out, and placeholders mark where your own go.

## What's here

| File | What it is |
| --- | --- |
| [index.html](index.html) | The one-page case study |
| [skills/market-intelligence-report/SKILL.md](skills/market-intelligence-report/SKILL.md) | The agent packaged as a Claude skill |
| [agent/prompts/daily-alert.md](agent/prompts/daily-alert.md) | Prompt template for the daily market alert |
| [agent/prompts/weekly-digest.md](agent/prompts/weekly-digest.md) | Prompt template for the weekly digest |
| [agent/scoring-model.md](agent/scoring-model.md) | How each signal is scored and ranked |
| [agent/workflow-tags.md](agent/workflow-tags.md) | Theme and workflow tags, and the topic mix |
| [agent/report-structure.md](agent/report-structure.md) | Sections and format of each report |
| [agent/source-tiers-template.md](agent/source-tiers-template.md) | Template for a tiered source list |
| [agent/company-context-template.md](agent/company-context-template.md) | Template for the product, market and rules the agent works from |

## How to use it

1. Fill in `agent/company-context-template.md` with your product, regions, segments and rules.
2. Build your source list from `agent/source-tiers-template.md`.
3. Run `agent/prompts/daily-alert.md` daily and `agent/prompts/weekly-digest.md` weekly with an AI agent that can search and read the web, such as Claude with scheduled runs.
4. Adjust the weights in `agent/scoring-model.md` and the tags in `agent/workflow-tags.md` to fit your market.

## How it works

```
Sources (about 300, in tiers)
  -> filter to the reporting window, drop duplicates
  -> score: impact, urgency, relevance, evidence, novelty
  -> tag: theme and buyer workflow, balance the topic mix
  -> write: executive HTML report with a PDF
  -> deliver by email on a schedule
```

All sample data in this repository is fictional.

See also the [competitive intelligence agent](../competitive-intelligence-agent/), which tracks competitors in the same market.
