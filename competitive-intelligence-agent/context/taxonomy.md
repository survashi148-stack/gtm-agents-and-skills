# Competitor taxonomy

Every player in `competitors/registry.yaml` is classified on four independent axes. Skills
read this file before they classify, compare or write about any player.

## Axis 1: Relationship to [PRODUCT]

| Type | Test | What the agent produces |
|---|---|---|
| **Direct** | Same buyer, and sold as a reason to choose it instead of [PRODUCT] for the core job. Data rooms count as direct for the data-room use case only. | Profile, battlecard, weekly or monthly watch |
| **Indirect** | Overlaps on one feature, or bundles a "good enough" version of it: e-signature, secure email, a productivity suite, or a portal included in industry software. | Profile, an "already included" objection card |
| **Complementary** | Sits beside [PRODUCT]: an ecosystem platform it extends, an integration, a file-transfer tool doing a different job, an identity check, or a channel. | Partner-fit notes. **No battlecard.** |

Rules:

1. **Ecosystem platforms are not competitors.** List them here: `[e.g. the productivity suite and accounting platforms the product integrates with]`. A buyer who plans to "just build it on the platform we own" is the DIY alternative, framed as coexist.
2. A player with two roles gets the relationship that matters most in deals; the other role goes in `also`.
3. Status quo (email, shared drives) and DIY are alternatives, not registry entries. Battlecards and briefs always cover them.
4. Re-type a player only on new evidence, and record the change and its source as a move.

## Axis 2: Scope

**Horizontal**: sold across industries. **Vertical**: built for one industry; set `vertical` to
one of `accounting`, `legal`, `financial-services`, `healthcare`, `insurance`, `real-estate`,
`hr`, `construction`. Data rooms are horizontal with `category: data-room` and are counted in
their own row.

## Axis 3: Ring

| Ring | Meaning |
|---|---|
| 1 Direct | Same category, same buyer (horizontal rivals and data rooms) |
| 2 Suite or bundle | Productivity suites and e-signature suites that make the capability feel "free enough" |
| 3 Vertical incumbent | Industry software with a built-in version of the capability |
| 4 Local challenger | Regional or sovereignty-positioned vendors |
| ecosystem | Complementary platform or partner. Not a competitor |

## Axis 4: Region presence

Per region (`US`, `UKI`, `ANZ`, or your own): `yes`, `partial`, `no` or `unknown`, with a note.
In the threat score, `no` and `unknown` both count as 0.

## Overlap codes

CP client portal · SFS secure file sharing · FR file or document request · ES e-signature ·
WF workflow · VDR virtual data room · MFT managed file transfer

## Tracking tiers

| Tier | Cadence |
|---|---|
| 1 Active | Weekly digest and threat board; battlecard refreshed each quarter |
| 2 Monitor | Monthly round-up |
| 3 Reference | Quarterly landscape refresh |

## Evidence levels

| Level | Meaning | Allowed use |
|---|---|---|
| E1 | Read on the original page | Any asset |
| E2 | Reputable secondary | Any asset, attributed |
| E3 | Internal, unverified | Internal only, labelled `[INTERNAL]`, never in this repository |
| E4 | Community post or the agent's inference | Hypothesis only |
