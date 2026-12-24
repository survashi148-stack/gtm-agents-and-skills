# The GTM agent chain

Eight agents that take a market opportunity from first signal to a measured launch. Each
agent does one job, writes one artifact with a fixed shape, and hands it to the next. Every
artifact carries IDs back to the evidence, so a metric in the final plan can be traced to the
buyer problem, the competitor gap and the market signal that justified it.

```
 1 Market Intelligence      evaluates the opportunity          -> Opportunity brief      (S-, O-)
 2 Customer Intelligence    identifies buyer problems          -> Buyer problem map      (P-)
 3 Competitive Intelligence assesses alternatives              -> Alternatives map       (A-)
 4 Positioning              develops differentiated messaging  -> Positioning brief      (M-)
 5 Claims Guardian          validates product statements       -> Claims register        (C-)   gate
 6 GTM Architect            creates the commercial strategy    -> GTM plan               (G-)
 7 Launch Orchestrator      converts strategy into deliverables-> Launch kit             (D-)
      5 Claims Guardian runs again on every customer-facing deliverable                  gate
 8 Performance Agent        defines measurement and optimization -> Measurement plan     (K-)
      8 feeds results back to 1, 2 and 4 on a set review date (the loop)
```

## Why a chain and not one big prompt

- **Each step has a different stance.** Market and customer agents are curious and sceptical.
  Positioning is creative. Claims Guardian is strict. GTM Architect makes trade-offs. Mixing
  them in one prompt lets the creative voice overrule the strict one.
- **Each handoff is checkable.** A fixed artifact shape means a human, or the next agent, can
  reject a weak input before work is built on it.
- **Traceability.** IDs let anyone ask "why are we saying this?" and walk back to the source.
- **Reuse.** Any agent can run alone: a battlecard refresh needs only agent 3, a claims review
  only agent 5.

## The agents

| # | Agent | Skill | Reads | Writes | Gate it must pass |
|---|---|---|---|---|---|
| 1 | Market Intelligence | `market-intel-orchestrator` then `opportunity-brief` | Profile, region, sources | Market report, `signals.json`, opportunity brief | Go, test or no-go is stated with the evidence and the kill criteria |
| 2 | Customer Intelligence | `customer-intelligence` | Opportunity brief, public buyer voice, any `[INTERNAL]` inputs | Buyer problem map | Every problem has a buyer, a trigger, a cost and an evidence level |
| 3 | Competitive Intelligence | `competitive-intelligence` | Opportunity brief, problem map, `competitor-tracker` output | Alternatives map | Do-nothing and DIY are included; each alternative has where it wins |
| 4 | Positioning | `positioning` | Problem map, alternatives map, subject facts | Positioning brief | Each message names a problem ID and an alternative ID it beats |
| 5 | Claims Guardian | `claims-guardian` | Positioning brief, later the launch kit, subject facts | Claims register | No `Rejected` or open `Needs evidence` claim reaches a public asset |
| 6 | GTM Architect | `gtm-architect` | Opportunity brief, problem map, approved claims | GTM plan | Segment, motion, channel, offer, pricing stance, targets and owners are set |
| 7 | Launch Orchestrator | `launch-orchestrator` | GTM plan, positioning brief, claims register | Launch kit | Every deliverable maps to a play and uses only approved claims |
| 8 | Performance Agent | `performance-agent` | GTM plan, launch kit | Measurement plan | Every play has a leading and a lagging metric, a baseline and a decision rule |

## Handoff contracts

The shape of each artifact is in `skills/gtm-chain-orchestrator/references/handoff-contracts.md`.
Short version:

| Artifact | Must contain |
|---|---|
| Opportunity brief | The opportunity in one sentence, why now (signal IDs), who it is for, size anchor, right to win, risks, verdict (go, test, no-go), kill criteria |
| Buyer problem map | Problem ID, buyer role, trigger, what they do today, cost of the problem, buyer words, evidence level |
| Alternatives map | Alternative ID (including do nothing and DIY), why buyers pick it, where it loses, switching cost, where the subject loses |
| Positioning brief | Positioning statement, pillars, message house, message IDs tied to problem and alternative IDs, proof needed per message |
| Claims register | Claim ID, exact wording, claim type, evidence, verdict, safe wording, owner, review date |
| GTM plan | Segments in order, motion, channels and partners, offer and pricing stance, plays with owners, targets, timeline, dependencies |
| Launch kit | Deliverable ID, play ID, audience, channel, owner, due date, claims used, status |
| Measurement plan | Metric tree, metric ID per play, baseline, target, source, cadence, decision rule, feedback route |

## Evidence levels used across the chain

| Level | Meaning | Allowed use |
|---|---|---|
| E1 Verified primary | Read on the original page (regulator, filing, product docs, own data with an owner) | Any asset |
| E2 Reputable secondary | Trade press, law firm, analyst summary | Any asset, attributed |
| E3 Internal unverified | Internal data, a rep's story, a single customer quote | Internal assets only, labelled `[INTERNAL]` |
| E4 Community or inference | Reddit, a forum post, the agent's own reasoning | Hypothesis only, never a claim |

## Human checkpoints

The chain stops for a person at three points, because these are decisions, not analysis:

1. After agent 1: is the opportunity worth pursuing? (go, test, no-go)
2. After agent 5 the first time: is the positioning and the approved claim set right?
3. After agent 6: is the commercial plan, including pricing stance and targets, approved?

The agent never publishes, sends, or changes prices. It prepares the work for a person to approve.

## How it extends the market intelligence pack

Agent 1 is the existing nine-skill market intelligence pack. The chain adds nine skills: one
orchestrator and eight agents (agent 1's `opportunity-brief` turns the market report into the
decision the rest of the chain needs). Agent 3 builds on `competitor-tracker`, and agent 2 on
`voice-of-market`, rather than repeating them.

## Worked example

`examples/sharefile-anz-tranche2/` runs the whole chain for Progress ShareFile in Australia,
on the opportunity the ANZ market report ranked first: AML/CTF Tranche 2, in force from
1 July 2026 for lawyers and accountants. Public sources only.

## Revenue skills around the chain

Nine more skills plug into the chain rather than sitting in it, because they run on their own
cadence: Voice of Customer, Win-Loss Intelligence, Pricing and Deal Desk, Partner Enablement,
Sales Play Agent, Churn Intelligence, Account Intelligence, Adoption and Onboarding, and
Pipeline and Forecast. The README table shows what each one feeds. Like the
chain, every customer-facing output they produce goes through Claims Guardian.
