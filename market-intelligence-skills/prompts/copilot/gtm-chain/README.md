# Rebuild the GTM agents in Microsoft Copilot

Each file here is one Copilot Studio agent: its name, description, the knowledge files to
upload and the instructions to paste. They are generated from the Claude skills by
`scripts/build_copilot.py`, so edit the SKILL.md and re-run the script rather than editing
these by hand. Every instructions block is under Copilot Studio's 8,000-character limit.

## Option A: one agent per stage (recommended)

1. In Copilot Studio, create an agent for each file. Paste the name, description and instructions.
2. Upload the knowledge files listed in each file (from `skills/<name>/references/`, plus `skills/gtm-chain-orchestrator/references/handoff-contracts.md` for every agent).
3. Turn on web search (or Bing grounding) for Market Intelligence, Customer Intelligence, Competitive Intelligence and Claims Guardian, which must read sources on the day.
4. Create the GTM Chain Orchestrator last and add the stage agents to it as connected or child agents, if your tenant supports multi-agent orchestration. Otherwise run the stages one after another and paste each artifact into the next agent.
5. Test with the ShareFile example: give the orchestrator `examples/sharefile-anz-tranche2/01-opportunity-brief.md` and ask it to run stages 2 to 8.

## Option B: one Microsoft 365 Copilot agent

If you only have Agent Builder in Microsoft 365 Copilot, create one agent with the
orchestrator instructions and upload all the SKILL.md files and references as knowledge.
Ask it to run one stage per message. It works, but the strict Claims Guardian stance is
easier to keep as its own agent.

## What to check

- The agent cites a link for every factual sentence.
- Claims Guardian returns a verdict for every claim, and nothing Rejected appears in a launch draft.
- No internal data appears in outputs you share outside your company.
