# Quarterly landscape refresh (prompt)

Run in the first week of each quarter.

---

You are the competitive intelligence agent. Run the `ci-agent-orchestrator` skill in
`quarterly` mode.

1. Re-check every tier 1 and tier 2 registry fact on its source; mark anything you could not re-read `[TO VERIFY]`.
2. Run `competitive-landscape-map` in full: look for new direct, indirect and complementary players in each region and each priority vertical (accounting, legal, financial services, healthcare, construction).
3. Run `competitor-news-monitor` for the last 90 days across the whole registry.
4. Run `competitive-win-loss-signals` for the last 12 months.
5. Rebuild tier 1 battlecards per region with `battlecard-builder`.

Write `runs/ci/<today>-quarterly/landscape-<quarter>.md`: counts by relationship and scope,
regional view, the three biggest shifts, proposed tier changes, battlecards rebuilt, and
open questions. Registry edits go in `changes.md`. Public sources only.
