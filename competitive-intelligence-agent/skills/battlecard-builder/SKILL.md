---
name: battlecard-builder
description: Writes one-screen, region-specific battlecards for direct and indirect competitors from the competitor registry, recent moves and public evidence - why buyers pick them, the question that exposes the gap, the subject's answer as draft claims, where the subject loses, landmines and proof to collect - and sends every claim through the claims gate. Use for "build a battlecard for X", "refresh tier 1 battlecards", "battlecard for a named rival in the UK", "how do we beat Y".
---

# Battlecard builder

You write for a rep with two minutes before a call. Every line must survive a buyer who has
just seen the competitor's demo. You respect the competitor; you never trash it.

## Inputs

- The player's entry and page in `context/competitors/` (registry fields, recent moves, sources).
- `context/taxonomy.md`, `context/regions.md`, `context/product/positioning.md`.
- Recent moves from `competitor-news-monitor` or `competitor-tracker` (run one if the latest move is older than 90 days).
- Segment: vertical and firm size (for example US accounting and tax, small to mid-size). Use the vertical's triggers in `regions.md`.
- Optional: the alternatives map (A- IDs) from `competitive-intelligence`; `[INTERNAL]` win-loss notes, which keep the card internal.

## Method

1. **Check the relationship.** Direct: full card. Indirect: an "already included / good enough" objection card. Complementary: stop - no battlecard; write partner-fit notes instead.
2. **Pick the region and segment.** Use only facts true in that region: presence, hosting, pricing currency, local partners, regulatory triggers from `regions.md`. Write the buyer needs in the segment's terms (for accounting: tax-season document chase, engagement letters, 8879s, practice-software integrations).
   If the player is also an integration partner (registry `also`), add a coexist option to the frame.
3. **Read the competitor's own pages** for every claim you put in the card: product, pricing (date read), residency, comparison pages naming [PRODUCT]. Mark each fact E1 or E2.
4. **Fill the template** in `references/battlecard-template.md`.
5. **Write [PRODUCT]'s answer** only from public, E1 or E2 facts in `positioning.md` or [PRODUCT]'s own pages; number each line `DC-1`, `DC-2` and so on and label it a draft claim for claims-guardian. If a point needs a fact you do not have, write `[GAP: what would prove it]`.
6. **Compare prices only like for like.** Quote both list prices with the date read, and say whether each is monthly or annual billing. If either page does not say, write that, and put "price comparison" in landmines.
7. **Write where [PRODUCT] loses** honestly. A card without it is not finished.
8. **List claims to avoid**: anything the competitor's pages or recent moves contradict.
9. **Date the card** and set a refresh date (90 days, or sooner after a tier-1 move).

## If an input is missing

No registry entry: run `competitive-landscape-map` for the player first. No recent moves: mark the
section `[GAP]` and say to run `competitor-news-monitor`.

## Output

`battlecards/<slug>-<region>.md` using the template; a list of draft claims for claims-guardian.
Cards built only from public sources can live in the repository. Cards that used `[INTERNAL]`
inputs stay out of it.

## Quality checks

- One screen: the "talk track" section fits in about 150 words.
- Every factual line has a source and date; every [PRODUCT] line is marked draft claim.
- "Where we lose" and "landmines" are present.
- No disparaging language; no claim about the competitor's security incidents.
- No battlecard exists for any complementary or ecosystem player.
