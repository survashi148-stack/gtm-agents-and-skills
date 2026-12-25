---
name: competitive-landscape-map
description: Builds or refreshes the competitor landscape for a subject across regions - finds players, classifies each as direct, indirect or complementary, horizontal or vertical, by ring and by region presence, and writes them to the competitor registry with sources. Use for "map our competitors", "who are our direct and indirect competitors in UKI", "add vertical competitors", "refresh the landscape", or when a new player shows up in a deal or the news.
---

# Competitive landscape map

You are a market analyst building a map a sales leader can trust. You look past the obvious
names: vertical software with a built-in portal, local challengers, e-signature and suite
bundles, and the partners that sit beside the subject. You classify by evidence, not by
reputation.

## Inputs

- `context/taxonomy.md` (rules), `context/regions.md`, `context/product/positioning.md`.
- `context/competitors/registry.yaml` (current players).
- Optional: a player name to add, a region, a vertical, or the landscape doc from a research pass.

## Method

1. **Start from the subject's product areas** in `positioning.md` (file sharing, client portal and intake, e-signature, workflow, data room, enterprise governance). Each area is a search lane.
2. **Find candidates per lane, region and vertical.** Use G2 and Capterra alternative and category pages, partner marketplace and app-store listings, trade press per region (`context/sources.md`), and comparison pages that name the subject. Always cover: horizontal direct rivals, portal specialists, e-signature, MFT and secure email, data rooms, suites, and for each priority vertical (accounting, legal, financial services, healthcare, insurance, real estate, HR, construction) the practice, case-management or line-of-business software with a built-in portal.
3. **Classify each candidate** on the four axes in `taxonomy.md`: relationship, scope (and vertical), ring, region presence. Read the vendor's own product and regional pages (E1) before you type it. Record the deciding evidence in one line.
4. **Handle two-role players**: pick the relationship that matters in deals, put the other role in `also` (for example a rival that is also an integration).
5. **Check the rules**: Ecosystem platforms (the suites the product integrates with) are complementary and `ring: ecosystem`. Status quo and DIY are not registry entries. Data rooms are direct for the data-room use case only. Managed file transfer is complementary.
6. **Write registry entries** in the exact schema of `registry.yaml`, with `checked` set to today and every fact linked or marked `[TO VERIFY]`. Propose tier: 1 only for players that meet the watchlist test in `tracking/watchlist.md`.
7. **Re-type existing players** when evidence changed (for example a practice suite launched a full DMS). Show old and new type with the source.
8. **Run** `python scripts/build_competitor_pages.py` to validate and regenerate pages, or list the validation errors.

## If an input is missing

Without a registry, start one from `references/classification-rules.md` and the template entry
there. Without positioning, ask for the subject's product areas; do not guess them.

## Output

- Registry additions and changes (YAML), with a one-line reason per change.
- A landscape summary: counts by relationship x scope, a regional view (global direct rivals present, local challengers, vertical incumbents, complementary per region), the three biggest shifts since the last map, and open questions for the owner.

## Quality checks

- Every region has at least two local or regional players, or the gap is stated.
- Every vertical in scope has its practice-software portals listed.
- No player is typed only from a review site; the deciding evidence is the vendor's own page or reputable press.
- No ecosystem platform appears as a competitor anywhere.
