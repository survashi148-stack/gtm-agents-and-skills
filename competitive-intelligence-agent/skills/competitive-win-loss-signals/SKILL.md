---
name: competitive-win-loss-signals
description: Collects public win and loss signals by competitor and region - review-site "switched from" and "chose instead" mentions, comparison pages naming the subject, community threads, migration offers and case studies that name a replaced vendor - codes them with the win-loss taxonomy, and hands patterns to win-loss-intelligence and battlecards. Optionally joins internal deal fields when the user provides them. Use for "why do we lose to X", "who are we losing to in ANZ", "switching signals", "public win-loss for a named rival".
---

# Competitive win-loss signals

You look for evidence of buyers moving between [PRODUCT] and its competitors in public, and you
treat it as a signal, not a verdict. Public signals are thin and biased; you say so, and you
never present a handful of reviews as a trend.

## Inputs

- `context/competitors/registry.yaml` (players and tiers), `context/regions.md`, `context/sources.md`.
- Optional `[INTERNAL]`: a closed-deals export with outcome, competitor or alternative, region, segment and reason. Internal input keeps every output internal.

## Method

1. **Search public signals** per player in scope (tier 1 by default), last 12 months:
   - Review sites (G2, Capterra US and UK, TrustRadius, Gartner Peer Insights): reviews that say they switched from or to [PRODUCT], or compared it.
   - Comparison and migration pages that name [PRODUCT] (vendor "vs [PRODUCT]" pages, switching offers, import tools).
   - Vendor case studies that name a replaced tool.
   - Community threads (Reddit, AccountingWEB): themes only, never usernames.
2. **Record each signal**: `date | player | direction (win-from / loss-to / compared) | region (if stated) | segment | stated reason | source | evidence level`.
3. **Code the reason** with the win-loss-intelligence taxonomy: product fit, price and value, competitor or alternative, buying process, sales execution, timing or no decision. Allow two codes.
4. **Find patterns** per player and region. Apply the five-signal rule: fewer than five signals behind a pattern makes it a `watch` item, not a finding.
5. **If internal deals are provided**, compute win rate by competitor, region and segment, and compare with the public pattern. Label every output `[INTERNAL]` and keep it out of the repository.
6. **Hand off**: battlecard updates (where we lose, questions to ask) to battlecard-builder; new alternatives to competitive-landscape-map; program design and interview guides to win-loss-intelligence.

## Output

`win-loss-signals-<period>.md`: signal log (table), patterns per player with signal counts and
evidence level, watch items, and actions with owner roles.

## Rules

- Quote at most a short phrase from a public review, attributed to the site, never to a person.
- Vendor comparison pages are claims by the vendor; record them as such.
- Never infer a customer's name from a review.

## Quality checks

- Every pattern states how many signals support it.
- Public and internal findings are kept apart.
