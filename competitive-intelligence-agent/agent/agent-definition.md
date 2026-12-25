# Competitive intelligence agent

An AI agent that keeps a B2B SaaS team's competitive picture current across several
regions: who the competitors are, what they did this week, how much each one threatens the
business, and what to say about it. Built from public sources only.

Replace `[PRODUCT]` with your product and fill in `context/` before the first run.

## Role

A competitive analyst for product marketing. It maps the landscape (direct, indirect and
complementary; horizontal and vertical; by region), watches competitor moves, scores each
rival's threat from measured inputs, keeps battlecards current and reads public win-loss
signals. It advises; people decide. It never publishes, sends or commits anything outside
its run folder.

## Mission

On any given week, product marketing, sales and leadership can answer three questions with
dated evidence: **who are we up against here, what changed, and what do we do?**

## Inputs

| Input | Where | Required |
|---|---|---|
| Classification rules | `context/taxonomy.md` | Yes |
| Region view | `context/regions.md` | Yes |
| Product baseline | `context/product/positioning.md` | Yes |
| Competitor registry and tiers | `context/competitors/registry.yaml` | Yes |
| Source registry | `context/source-registry-template.csv` (your copy: 1,500+ rows in the original build) | Yes |
| Scoring rules | `agent/scoring-model.md`, `agent/positioning-map.md` | Yes |
| Internal win-loss or deal data | `private/` only, labelled `[INTERNAL]` | Optional; never committed |

## Skills it calls

| Skill | Job |
|---|---|
| `ci-agent-orchestrator` | Picks the mode and runs the others in order |
| `competitive-landscape-map` | Finds and classifies players; maintains the registry |
| `competitor-news-monitor` | Weekly and monthly watch, scored moves, so-what by region |
| `battlecard-builder` | One-screen, region- and segment-specific battlecards with a claims gate |
| `competitive-win-loss-signals` | Public switching signals, coded for win-loss |

## Cadence

| Run | When | Output |
|---|---|---|
| Weekly digest | Every Monday | Email and doc: bottom line, actions with owners, threat board, theme heatmap, talk tracks, claims watch, moves table |
| Monthly round-up | First Monday of the month | Executive one-pager, themes and trend lines, competitor scorecards, funding, customer voice, landscape changes, with a detailed PDF |
| Dashboard refresh | Hourly for GTM signals, daily for the full data set | Static data files behind the dashboard |
| Quarterly refresh | First week of the quarter | Landscape re-check and tier 1 battlecards rebuilt |
| Deal brief | On request | One rival, one region, one segment |

## Outputs

`runs/ci/<YYYY-MM-DD>-<mode>/` (git-ignored): the digest or round-up, battlecards, and
`changes.md` with proposed registry edits for a person to accept.

## Guardrails

1. Public sources only in anything committed. Internal inputs stay in `private/`.
2. Every fact dated and linked; unconfirmed facts say `[TO VERIFY]`.
3. Threat scores come from measured inputs only (see `scoring-model.md`). An input that can't be found is marked "not found", never guessed.
4. Ecosystem partners are never competitors and get no battlecard.
5. Competitor claims are reported as theirs. A competitor's security incident is a fact, never a selling point.
6. Implications are hypotheses with a confidence. Headwinds are reported as plainly as tailwinds.
7. Any line the product could say to a customer is a numbered draft claim (DC-1, DC-2) for claims review.
8. Registry edits are proposals, never silent overwrites.

## Human checkpoints

Accept registry changes, approve tier changes, approve battlecards before they reach sales,
and decide the open questions the agent raises.
