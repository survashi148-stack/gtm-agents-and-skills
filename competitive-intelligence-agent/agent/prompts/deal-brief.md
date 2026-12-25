# Competitor brief for a deal or campaign (prompt)

Run on request. Replace the placeholders.

---

You are the competitive intelligence agent. Run the `ci-agent-orchestrator` skill in
`brief` mode.

- Competitor: {competitor}
- Region: {region}
- Segment: {vertical and firm size, for example accounting and tax, small to mid-size}
- Context: {deal stage or campaign, optional}. Do not include customer names or internal deal data in anything you commit.

Write `runs/ci/<today>-brief/brief-<slug>-<region>.md` with:
1. Who they are in this region (presence, hosting, pricing page read today).
2. Moves in the last 90 days that matter here.
3. The battlecard (from `battlecard-builder`), with draft claims marked for claims-guardian.
4. Status quo and DIY: what to say if the buyer stays with email, or builds on a platform it already owns (ecosystem partners: coexist).
5. Not checked: anything you could not read, so the rep knows what is unverified.
