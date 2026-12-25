# Classification rules (quick reference)

Full rules: `context/taxonomy.md`. Use this when classifying a new player in a hurry.

## Decision path

1. Does it sit beside the subject as an integration, platform, identity check or channel, and is it **not** sold as a reason to drop the subject? -> **complementary** (ring `ecosystem` if it is a platform).
2. Is it sold to the same buyer as a reason to choose it **instead of** the subject for secure client exchange, client portal, or document requests with signing? -> **direct**.
   - Only a data room overlaps? -> direct, data-room use case only, category `data-room`.
3. Otherwise it overlaps on a feature or bundles a "good enough" version -> **indirect**.

Then: built for one industry? -> `scope: vertical` with `vertical`. Otherwise horizontal.
Ring: 1 horizontal direct or data room; 2 suite or e-signature bundle; 3 vertical incumbent; 4 regional or sovereignty challenger.

## Common calls

| Situation | Call |
|---|---|
| Practice software ships a client portal with e-sign and sells on it | direct, vertical, ring 3 |
| Practice software has a basic upload portal included | indirect, vertical, ring 3 |
| E-signature vendor | indirect, horizontal, ring 2 (note the partner side in `also`) |
| Productivity suite that is not an ecosystem partner | indirect, horizontal, ring 2 |
| Productivity suite the product integrates with (ecosystem platform) | complementary, ring ecosystem. Always. |
| Identity verification or AML check | complementary, ring ecosystem |
| Managed file transfer (system-to-system) | complementary, ring ecosystem |
| Data room | direct for the data-room use case only, horizontal, ring 1, category data-room |
| Regional vendor with local hosting and the same use case | direct or indirect by the tests above, ring 4 |

## Template entry

```yaml
  - slug: example
    name: "Example"
    owner: "[TO VERIFY]"
    hq: "[TO VERIFY]"
    relationship: direct
    scope: horizontal
    vertical: null
    ring: 1
    category: client-portal
    one_liner: "One line on what it sells."
    overlap: [CP, SFS]
    regions:
      US: {presence: "unknown", note: ""}
      UKI: {presence: "unknown", note: ""}
      ANZ: {presence: "unknown", note: ""}
    data_residency: "[TO VERIFY]"
    recent_moves:
      - {date: 2026-01-01, move: "What happened", url: "https://source"}
    sources:
      - https://vendor-site
    also: ""
    tier: 3
    checked: 2026-12-24
```

Quote `yes` and `no` values: YAML reads them as true and false otherwise.
