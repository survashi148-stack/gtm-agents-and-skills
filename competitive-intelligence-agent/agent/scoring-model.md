# Threat scoring model

One formula, measured inputs only, the same for every rival. The aim is a ranking that
doesn't depend on who did the research or how they felt about a competitor.

## The four inputs

Each input becomes a value from 0 to 1 by a fixed rule. All four carry equal weight.

| Input | What is measured | Rule |
|---|---|---|
| Capability overlap | How many of [PRODUCT]'s capabilities the rival's own pages show | Yes 1, partly 0.5, per capability; share of the total. A capability the page doesn't show is left out, with its source recorded |
| Regional overlap | Presence in each region you sell in | Yes 1, partial 0.5, no or unknown 0; average across regions |
| Announcements, last 90 days | Company announcements from the rival's own newsroom or wire releases | Count ÷ the highest count in the set. Results, earnings dates, investor events, awards, surveys, events, leadership and security notices are left out |
| Search reach | Domain rating from an SEO tool | Domain rating ÷ 100 |

**Score = 1 + 4 × (sum of the four inputs ÷ 4)**, so every score sits between 1 and 5.

Region scores swap regional overlap for presence in that one region.

## When an input can't be read

- It is marked **not found**. It is never scored as zero and never guessed.
- A rival with one input not found is scored on the other three and listed **after** every rival with all four (shown with †), because the two scores aren't directly comparable.
- A rival with two or more inputs not found, or whose capabilities couldn't be read, is not ranked (shown as ?).
- Unknown regional presence counts as 0 inside the regional input, because absence of evidence of selling there is treated as not selling there.

## Check

For each rival, recompute the rank with each input left out in turn. A narrow range of ranks
means the result doesn't hang on one input. An independent review pass re-reads a sample of
inputs at their sources before each refresh is published.

## Context only, not scored

Ratings, price and sales hiring are shown beside the score but not in it until they are
available on the same basis for every rival (for example, matched plan for plan).

## Threat levels on the weekly board

| Score | Level | Meaning |
|---|---|---|
| 4.0 to 5.0 | High | Attacking deals or claims now, or removing a differentiator in a core vertical or region |
| 3.3 to 3.9 | Elevated | Narrowing a differentiator or targeting your buyers |
| 2.5 to 3.2 | Guarded | Relevant, with limited reach |
| below 2.5 | Low | Quiet or off-target |

The bands are a starting point; record any change to them with a date. Each issue shows the
trend against the previous one (up, down, steady) and why a level changed.

## Impact per move (for the moves table)

1 noise · 2 worth knowing · 3 changes a talk track · 4 changes a battlecard or campaign · 5 changes deals this quarter

## Worked example (fictional)

"Tallowtax", an accounting practice suite: overlap 0.64 (4.5 of 7 capabilities), regions
1.00 (all three), announcements 0.89 (8 of a maximum 9), reach 0.71 (domain rating 71).
Score = 1 + 4 × (0.64 + 1.00 + 0.89 + 0.71) ÷ 4 = 4.24, level High.
