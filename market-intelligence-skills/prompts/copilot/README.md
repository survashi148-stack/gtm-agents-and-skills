# Building this agent in Microsoft Copilot

The same agent runs in Microsoft Copilot Studio or Microsoft 365 Copilot chat. Nothing here
needs code.

## Option A: Copilot Studio agent (recommended)

1. In Copilot Studio, create a new agent and name it "Market Intelligence".
2. Paste `copilot-agent-instructions.md` into **Instructions** (it is under the 8,000-character limit).
3. Turn on **web search** (Bing grounding) so the agent can search live sources.
4. Under **Knowledge**, upload:
   - every `SKILL.md` and file in `skills/*/references/` from this repo
   - your profile, e.g. `profiles/example-sharefile/company.yaml` and `regions/*.yaml`
   - licensed analyst reports you are allowed to use, if any
5. Add conversation starters, for example:
   - "Run a full market intelligence report for ANZ"
   - "Give me this week's digest for UKI"
   - "What changed in US regulation for accounting firms in the last 7 days?"
   - "Compare US, UKI and ANZ: top three signals each"
6. Test with a full report for one region, then check that every claim has a link.

## Option B: scheduled email digest

Use a Power Automate flow with a recurrence trigger (daily, and weekly on Monday) that sends
the digest prompt to the agent and emails the reply to you through Outlook. Use the prompts in
`../routines/` as the message text.

## Option C: one-off in Microsoft 365 Copilot chat

Paste `copilot-agent-instructions.md`, then the region file, then ask for the report. Web
grounding must be on for current results.

## Limits to know

Copilot's web grounding returns fewer full pages than Claude's web fetch, and RSS and Reddit
pulls depend on what Bing indexes. Expect thinner voice-of-market sections; the Python agent in
`agent/` covers those sources directly.
