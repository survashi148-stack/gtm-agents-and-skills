---
name: region-context
description: Loads or builds a region context block - countries, regulators, key laws, buyer norms, channels, currencies, data-residency expectations, communities to listen to and feeds to pull - so every other market intelligence step is localised. Use when starting work on a new region, adapting a playbook from one region to another, or when someone says "do the same for ANZ/US/DACH".
---

# Region context

A region block is the only thing that changes between regions; the workflow stays the same.

## Block fields (YAML, see `references/region-template.yaml`)

- `region`, `countries`, `currencies`, `languages`
- `regulators` - privacy, cyber, financial, sector bodies
- `key_instruments` - laws and rules to always re-check, with last known status
- `buyer_norms` - how buying works (direct vs partner, procurement style, cycle length)
- `channels` - distributors, MSPs, marketplaces, associations
- `data_residency` - what buyers expect and what the subject offers
- `verticals` - priority industries with region-specific triggers
- `communities` - subreddits, forums, associations to listen to
- `feeds` - RSS feed URLs (news queries, regulators)
- `events` - conferences and seasons that shape timing (tax season, fiscal year)

## Method

1. If a block exists in the profile, load it and re-check every `key_instruments` status with a primary source before use; update the block if it changed.
2. If none exists, build it: search for the region's privacy, cyber and sector regulators, the laws named in recent expert briefings, the main distributors and associations, and the communities where practitioners talk.
3. Keep facts and opinions apart: `buyer_norms` may hold judgement, but mark it as such.
