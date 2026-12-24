# Scoring model

Every signal is rated 1 to 5 on four weighted dimensions, plus novelty.

| Dimension | Weight | Question it answers |
| --- | --- | --- |
| Impact | 0.30 | How much could this change revenue, pipeline, retention or positioning? |
| Urgency | 0.25 | How soon must a team act: this week, this quarter, or later? |
| Relevance | 0.25 | How closely does it touch our segments, regions and workflows? |
| Evidence | 0.20 | How strong is the source: primary and dated, or second-hand and vague? |
| Novelty | multiplier | Is this genuinely new information? High novelty multiplies the score by 1.2. |

```
Priority = 0.30 x impact + 0.25 x urgency + 0.25 x relevance + 0.20 x evidence
If novelty is high: Priority = Priority x 1.2
```

## Worked example (fictional)

A practice-management suite adds a free client portal to its core plan.

- Impact 4, urgency 3, relevance 5, evidence 4, novelty high
- (0.30 x 4 + 0.25 x 3 + 0.25 x 5 + 0.20 x 4) x 1.2 = 4.0 x 1.2 = **4.8**

## Rules

- Rank items by priority. In the daily alert, keep only items that should change a deal, a campaign or a battlecard this week.
- Label each item **tailwind** (helps us) or **headwind** (hurts us).
- An item with weak evidence (2 or less) can still appear, but is marked `[TO VERIFY]`.
- Show the dimension scores on each item so a reader can challenge the ranking.
