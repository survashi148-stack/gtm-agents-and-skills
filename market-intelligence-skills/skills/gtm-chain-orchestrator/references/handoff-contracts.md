# Handoff contracts

Each artifact must have every field marked **must**. Fields marked *should* can be `[GAP]`.

## Evidence levels

| Level | Meaning | Allowed use |
|---|---|---|
| E1 | Verified primary: read on the original page (regulator, filing, product docs, own data with a named owner) | Any asset |
| E2 | Reputable secondary: trade press, law firm, analyst summary | Any asset, attributed |
| E3 | Internal unverified: internal data, a rep's story, one customer quote | Internal assets only, `[INTERNAL]` |
| E4 | Community post or the agent's inference | Hypothesis only, never a claim |

## 1. Opportunity brief (O-)
- **must** Opportunity in one sentence: who, which problem, why the subject
- **must** Why now: signal IDs with dates and status (in force, commencing, proposed)
- **must** Target: region, segment, vertical, firm size
- **must** Size anchor: method, numbers, confidence (a formula with `[TO VERIFY]` inputs is acceptable)
- **must** Right to win: capabilities that match, with evidence level
- **must** Risks and headwinds
- **must** Verdict: go, test or no-go, with the reason
- **must** Kill criteria: what result would stop the work, and by when
- *should* Open questions for the next agents

## 2. Buyer problem map (P-)
For each problem:
- **must** Problem ID, statement in the buyer's terms
- **must** Buyer role and who else is in the decision
- **must** Trigger: the event that makes it urgent
- **must** What they do today (the workaround)
- **must** Cost of the problem: time, risk, money, with evidence level
- **must** Evidence level and sources
- *should* Buyer words (paraphrased themes, no usernames), jobs to be done, buying-group map

## 3. Alternatives map (A-)
For each alternative, always including **do nothing / status quo** and **DIY with tools they already own**:
- **must** Alternative ID, type (direct, suite, vertical, local, status quo, DIY)
- **must** Why buyers choose it
- **must** Where it falls short, tied to problem IDs
- **must** Switching cost or coexistence option
- **must** Where the subject loses to it (honest)
- *should* Recent moves, pricing signals, claims to avoid

## 4. Positioning brief (M-)
- **must** Positioning statement: for [target] who [problem P-], [subject] is the [category frame] that [key benefit], unlike [alternative A-], it [differentiator]
- **must** Two to four pillars
- **must** Messages, each with a message ID, the problem ID it answers, the alternative ID it beats, and the proof it needs
- **must** Words to use and words to avoid
- *should* Persona variants, objection handling

## 5. Claims register (C-)
For each claim:
- **must** Claim ID, exact wording, where it will be used
- **must** Claim type: capability, comparative, quantified, compliance or legal, security, customer outcome, roadmap
- **must** Evidence: source link or owner, evidence level, date checked
- **must** Verdict: Approved, Approved with safe wording, Needs evidence, Rejected
- **must** Safe wording when not approved as written
- *should* Owner, re-check date

## 6. GTM plan (G-)
- **must** Segments in priority order, with the reason
- **must** Motion per segment (partner-led, product-led, inside sales, field, marketplace)
- **must** Channels and partners
- **must** Offer, packaging and pricing stance (a stance, not a price change)
- **must** Plays: play ID, segment, message IDs, channel, owner role, start date
- **must** Targets with the assumption behind each
- **must** Dependencies and risks
- *should* Budget range, enablement needs, timeline

## 7. Launch kit (D-)
For each deliverable:
- **must** Deliverable ID, play ID, audience, channel
- **must** Owner role, due date, status
- **must** Claim IDs used (all Approved or Approved with safe wording)
- *should* Draft or brief, localisation notes

## 8. Measurement plan (K-)
- **must** Metric tree from the business goal down to play metrics
- **must** For each play: leading metric, lagging metric, baseline, target, data source, cadence
- **must** Decision rule: what result means scale, fix or stop
- **must** Feedback route: which earlier agent each result goes back to
- *should* Experiment backlog, review calendar

## Revenue skills

These run on their own cadence. Each output must hold the fields below; customer-facing text in any of them follows the claims rules.

| Skill | Output | Must contain |
|---|---|---|
| Pricing and Deal Desk | `pricing-<mode>.md` + CSV | Groups or deals, formula, assumptions labelled, low/base/high, cost of each guardrail, "recommendation for a person" |
| Win-Loss Intelligence | `win-loss-<period>.md` + coded CSV | Taxonomy codes beside rep reasons, win rate by alternative, `watch` labels under five deals, amount at stake, actions with owner roles |
| Partner Enablement | `partner-program.md` + tracker CSV | Path, benefits (approved or proposed), flow with owner roles, draft emails, quiz, funnel columns |
| Churn Intelligence | `churn-risk-<date>.md` + CSV | Churn definition and window, score with top reasons, one primary cause, ARR at risk by cause, save play per cause |
| Sales Play Agent | `play-<name>.md` | Trigger, CRM filters and list size, buyer, talk track with claim IDs, objections, sequence drafts, offer within guardrails, owner, metric |
| Voice of Customer | `voc-<period>.md` + CSV | Themes with counts, sentiment, segment and country, praise and pain, routed actions with status, caveats on unreliable fields |
| Account Intelligence | accounts CSV + `account-briefs.md` | ICP criteria, scores with links and dates, tiers, tier-1 brief template, no personal contact details |
| Adoption and Onboarding | `adoption-<segment>.md` | Milestones as countable events, stalls or a data gap note, fix per stall with owner and metric, test plan |
| Pipeline and Forecast | `pipeline-<period>.md` + flags CSV | Coverage, conversion or the history gap, flags, commit/most likely/best case by rule, concentration, actions |
