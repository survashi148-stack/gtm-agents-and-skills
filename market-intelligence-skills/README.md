# Market Intelligence Skills

A horizontal, reusable market intelligence agent: **sweep every source, scan regulation,
track competitors, listen to buyers, size the market, score signals, and write a cited
report with GTM implications** - for any company, product, region and industry.

It ships three ways (27 skills in all: nine market intelligence skills and 18 GTM chain and revenue skills):

| Use it in | What to use | Effort |
|---|---|---|
| Claude (claude.ai, Claude Code, Agent Skills) | `skills/` - nine skills in Claude's SKILL.md format | Copy the folder |
| Your own machine or a scheduler | `agent/mi_agent.py` - a runnable prototype on the Claude API | 5 minutes |
| Microsoft Copilot | `prompts/copilot/` - Copilot Studio instructions for every skill, plus setup | 15 minutes |

The worked example is **Progress ShareFile** in the US, UK and Ireland, and Australia and New
Zealand, built from public sources only.

---

## Demo: what one run produces

`examples/sharefile-anz-2026-12/` is a full ANZ run:

- [`anz-market-intelligence-report.md`](examples/sharefile-anz-2026-12/anz-market-intelligence-report.md) - 12-section cited report
- [`signals.csv`](examples/sharefile-anz-2026-12/signals.csv) and `signals.json` - every finding, scored
- `dashboard.html` - open it in a browser to filter signals by category and direction

Top of that run's signal log:

| Priority | Signal | Direction |
|---|---|---|
| 5.8 | AML/CTF Tranche 2 in force for lawyers and accountants | Tailwind |
| 5.1 | ShareFile Enterprise launch with SIEM, DLP and behaviour analytics | Tailwind |
| 5.0 | OAIC H1 2026: mega-breaches up from 4 to 11 | Tailwind |
| 3.8 | Practice-management portals in AU legal | Headwind |

---

## The skills

| Skill | What it does |
|---|---|
| `market-intel-orchestrator` | Runs the whole cycle in order; full, digest or daily mode |
| `region-context` | Loads or builds a region block: regulators, laws, buyer norms, channels, communities, feeds |
| `source-sweep` | Pulls leads from news, RSS, Reddit and forums, analysts, government, reviews (five source tiers) |
| `regulatory-radar` | Dated register of laws in force, commencing and proposed, with the problem each creates |
| `competitor-tracker` | Four-ring competitor map, recent moves, claims to avoid |
| `voice-of-market` | Buyer pain themes, language and workarounds from public communities |
| `market-sizing` | Top-down ranges plus a sourced bottom-up anchor |
| `signal-scoring` | One rubric (impact, urgency, relevance, evidence, novelty) and a diffable signal log |
| `intel-synthesis` | Report and digest writing along Research -> Insight -> Implication -> Buyer problem -> Value -> Positioning -> Messaging -> Proof -> Activation |

## GTM agent chain and revenue skills

The market intelligence output feeds an eight-agent GTM chain, plus ten revenue skills.
Design and handoff contracts: [`docs/gtm-agent-chain.md`](docs/gtm-agent-chain.md). Worked
example, end to end: [`examples/sharefile-anz-tranche2/`](examples/sharefile-anz-tranche2/00-summary.md).

| Skill | What it does |
|---|---|
| `gtm-chain-orchestrator` | Runs the eight agents in order, with handoff contracts and checkpoints |
| `opportunity-brief` | Agent 1: turns a market report into a go, test or no-go brief |
| `customer-intelligence` | Agent 2: buyer problems, with an interview guide |
| `competitive-intelligence` | Agent 3: alternatives, including status quo and DIY, and battlecards |
| `positioning` | Agent 4: positioning canvas and message house |
| `claims-guardian` | Agent 5: claims gate with claim rules |
| `gtm-architect` | Agent 6: commercial strategy and GTM plan |
| `launch-orchestrator` | Agent 7: launch kit and deliverable catalog |
| `performance-agent` | Agent 8: measurement and optimisation with a metric tree |
| `pricing-deal-desk` | Uplift models, discount guardrails, deal review |
| `win-loss-intelligence` | Win-loss program and readouts |
| `partner-enablement` | Partner accreditation and activation |
| `churn-intelligence` | Churn risk with reasons and save plays |
| `sales-play-agent` | Plays reps can run, with drafts |
| `voice-of-customer` | Ongoing customer feedback, routed and closed |
| `account-intelligence` | ICP, account scoring, tiered target lists and briefs |
| `adoption-onboarding` | Activation milestones, onboarding stalls and fixes |
| `pipeline-forecast` | Pipeline health, deal flags and forecast range |

Copilot Studio versions of all 18 are in `prompts/copilot/gtm-chain/`;
`scripts/build_copilot.py` regenerates them from the SKILL.md files.

**Install in Claude Code:** copy `skills/*` into `~/.claude/skills/` (or `.claude/skills/` in a
project). **In claude.ai:** upload each skill folder as a zip under Settings > Capabilities > Skills.

---

## Run the prototype

```bash
pip install -r agent/requirements.txt
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart

# Full report for one region
python agent/mi_agent.py --profile profiles/example-sharefile --region anz

# Weekly digest (new and changed signals since the last run)
python agent/mi_agent.py --profile profiles/example-sharefile --region uki --mode digest

# Daily alert (priority 4.0+ only)
python agent/mi_agent.py --profile profiles/example-sharefile --region us --mode daily

# Check prompts and feeds without spending tokens
python agent/mi_agent.py --profile profiles/example-sharefile --region us --dry-run

# Compare the latest run of each region side by side
python agent/compare_regions.py runs/example-sharefile
```

Each run writes to `runs/<profile>/<REGION>/<date>/`: research notes per pass, `signals.json`,
`signals.csv`, the report, `email.md` (ready to send), `dashboard.html` and `run.json` (token use).

**How it works:** RSS feeds (Google News, Reddit, regulators) are pulled first as leads. Then
three research passes run on Claude with live web search and web fetch: regulation and
government; market, analysts, verticals and the subject's own news; competitors and voice of
market. A scoring pass turns the notes into schema-checked signals. A final pass writes the
report from the scored signals only, so every claim keeps its link.

**Model:** defaults to `claude-fable-5-2`; pass `--model claude-opus-5-6` for a lower-cost run.
Requests use server-side fallbacks, so a declined request is retried on a fallback model.

**Scheduling:** see `.github/workflows/market-intel.yml.example` (daily alert plus Monday
digest), or use the prompts in `prompts/routines/` with any scheduler that can call Claude.

---

## Make it yours

1. Copy `profiles/example-sharefile/` to `profiles/<your-company>/`.
2. Edit `company.yaml`: subject, one-liner, verticals, competitors, sources to follow, topics to ignore.
3. Edit or add `regions/<region>.yaml` from `skills/region-context/references/region-template.yaml`.
4. Run a `--dry-run`, read `system-prompt.md`, then run for real.

Licensed analyst reports you have the right to use can be passed with `--reports private/<file>`;
internal data with `--internal private/<file>`. `private/` and `runs/` are git-ignored, and any
output that used internal data is labelled `[INTERNAL]`.

---

## Principles

Every claim is linked and dated. Laws are labelled in force, commencing or proposed.
Implications are hypotheses. Gaps say `[TO VERIFY]`. Headwinds are reported as plainly as
tailwinds. Nothing is invented. Research, not legal advice.

## Licence

MIT. ShareFile and other product names are trademarks of their owners; the example uses public
information only and is not affiliated with or endorsed by Progress Software.
