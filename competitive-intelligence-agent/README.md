# AI competitive intelligence agent

An AI agent that tracks 65+ competitors from 1,500+ public sources, scores each rival's
threat from measured inputs, and turns their moves into weekly actions for leadership and
GTM teams, through a weekly digest, a monthly round-up and a live dashboard.

I designed it for a B2B file-sharing and client-workflow SaaS selling to professional
services in the US, the UK and Ireland, and Australia and New Zealand.

**Case study:** [open the page](https://survashi148-stack.github.io/gtm-agents-and-skills/competitive-intelligence-agent/)

**Demo dashboard (fictional data):** [click through it](https://survashi148-stack.github.io/gtm-agents-and-skills/competitive-intelligence-agent/dashboard/)

See also the [market intelligence agent](../market-intelligence-agent/), which feeds this one.

This repository folder holds the case study, a demo dashboard and a generic, reusable version of the
agent. Company names, real competitor research and report content are left out; the demo
uses a fictional product, "Lumen Files", and made-up rivals.

## What's here

| Path | What it is |
|---|---|
| [index.html](index.html) | The one-page case study |
| [dashboard/](dashboard/) | Demo dashboard with fictional data (static, no backend) |
| [agent/agent-definition.md](agent/agent-definition.md) | Role, inputs, skills, cadence, outputs and guardrails |
| [agent/scoring-model.md](agent/scoring-model.md) | The threat score: four measured inputs, equal weights, a worked example |
| [agent/positioning-map.md](agent/positioning-map.md) | The two checklists behind the positioning map |
| [agent/prompts/](agent/prompts/) | Weekly digest, monthly round-up, deal brief and quarterly refresh templates |
| [agent/claude-code/](agent/claude-code/) | The agent as a Claude Code subagent file |
| [skills/](skills/) | Five Claude skills: orchestrator, landscape map, news monitor, battlecard builder, win-loss signals |
| [context/](context/) | Context repository template: taxonomy, regions, positioning, registry, watchlist, sources |
| [scripts/build_competitor_pages.py](scripts/build_competitor_pages.py) | Validates the registry and generates a profile per player |
| [samples/weekly-digest-sample.md](samples/weekly-digest-sample.md) | A fictional weekly digest |

## How to use it

1. Fill in `context/product/positioning.md`, `context/regions.md` and `context/taxonomy.md` (list your ecosystem partners).
2. Replace the fictional entries in `context/competitors/registry.yaml`, then run `pip install pyyaml && python scripts/build_competitor_pages.py`.
3. Copy `skills/*` into `.claude/skills/` (or upload each folder as a skill in claude.ai).
4. Schedule `agent/prompts/weekly-digest.md` weekly and `agent/prompts/monthly-roundup.md` monthly with an agent that can search and read the web.

The skills work alongside `competitor-tracker` and `competitive-intelligence` in
[market-intelligence-skills](../market-intelligence-skills/).

## How it works

```
context/ (taxonomy, regions, positioning, registry)
  -> sweep sources on a rhythm (hourly signals, daily data, weekly, monthly)
  -> classify players: direct, indirect, complementary; horizontal, vertical; by region
  -> score threat: overlap, regions, announcements, reach (equal weights, nothing guessed)
  -> write: weekly digest, monthly round-up with PDF, dashboard data
  -> every section ends in an action with an owner and a due date
```

Public sources only. All sample data in this folder is fictional.
