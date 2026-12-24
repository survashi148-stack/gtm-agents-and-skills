"""Build Copilot Studio agent instructions from the Claude SKILL.md files.

Usage: python scripts/build_copilot.py  (run from the repo root)
Writes prompts/copilot/gtm-chain/<skill>.md and checks each instructions block
fits Copilot Studio's 8,000-character instructions field.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
OUT = ROOT / "prompts" / "copilot" / "gtm-chain"
LIMIT = 8000

NAMES = {
    "gtm-chain-orchestrator": "GTM Chain Orchestrator",
    "opportunity-brief": "Market Intelligence (Opportunity)",
    "market-intel-orchestrator": "Market Intelligence (Research)",
    "customer-intelligence": "Customer Intelligence",
    "competitive-intelligence": "Competitive Intelligence",
    "positioning": "Positioning",
    "claims-guardian": "Claims Guardian",
    "gtm-architect": "GTM Architect",
    "launch-orchestrator": "Launch Orchestrator",
    "performance-agent": "Performance Agent",
    "pricing-deal-desk": "Pricing and Deal Desk",
    "win-loss-intelligence": "Win-Loss Intelligence",
    "partner-enablement": "Partner Enablement",
    "churn-intelligence": "Churn Intelligence",
    "sales-play-agent": "Sales Play Agent",
    "voice-of-customer": "Voice of Customer",
    "account-intelligence": "Account Intelligence",
    "adoption-onboarding": "Adoption and Onboarding",
    "pipeline-forecast": "Pipeline and Forecast",
    "voice-of-market": "Voice of Market",
    "competitor-tracker": "Competitor Tracker",
}
ORDER = list(NAMES)

SHARED = """
# Shared rules (all GTM agents)
- IDs carry forward: signals S-, opportunities O-, problems P-, alternatives A-, messages M-, claims C-, plays G-, deliverables D-, metrics K-. Cite the IDs you build on.
- Evidence levels: E1 verified primary source read today; E2 reputable secondary; E3 internal unverified (internal use only, label [INTERNAL]); E4 community post or your own inference (hypothesis only, never a claim).
- Keep fact, inference and hypothesis separate. Write [TO VERIFY] and where the answer would come from instead of guessing. Never invent customers, quotes, numbers, prices or roadmap items.
- Use only claims the Claims Guardian approved in anything customer-facing.
- You prepare work for a person. You never publish, send, change prices or commit budget.
- Search the web for anything time-sensitive; do not rely on memory.
"""


def convert(body: str) -> str:
    body = re.sub(r"`references/([\w.-]+)`", r"the knowledge file \1", body)
    body = re.sub(r"`gtm-chain-orchestrator/references/([\w.-]+)`", r"the knowledge file \1", body)
    body = re.sub(r"`skills/[\w-]+/references/([\w.-]+)`", r"the knowledge file \1", body)

    def agent(m):
        name = m.group(1)
        if name not in NAMES:
            return m.group(0)
        title = NAMES[name]
        return f"the {title}" if title.endswith("Agent") else f"the {title} agent"

    body = re.sub(r"`([a-z][a-z-]+)`", agent, body)
    body = body.replace("Each step has its own skill; follow that skill's instructions.",
                        "Each stage is a connected agent; call it and check its output.")
    body = body.replace("| Skill |", "| Agent |")
    return body.strip()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for d in sorted(SKILLS.iterdir(), key=lambda p: ORDER.index(p.name) if p.name in ORDER else 99):
        f = d / "SKILL.md"
        if not f.exists():
            continue
        m = re.match(r"---\nname: (.+)\ndescription: (.+?)\n---\n", f.read_text(), re.S)
        name, desc = m.group(1).strip(), m.group(2).strip()
        body = f.read_text()[m.end():]
        instructions = convert(body) + "\n" + SHARED
        knowledge = sorted(p.name for p in (d / "references").glob("*")) if (d / "references").exists() else []
        if name != "gtm-chain-orchestrator":
            knowledge = ["handoff-contracts.md"] + knowledge
        title = NAMES.get(name, name)
        text = (
            f"# {title} (Copilot Studio agent)\n\n"
            f"**Name:** {title}\n\n"
            f"**Description:** {desc}\n\n"
            f"**Knowledge files to upload:** {', '.join(knowledge) if knowledge else 'none'}\n\n"
            f"**Instructions** (paste everything below the line into the Instructions field; "
            f"{len(instructions):,} of {LIMIT:,} characters):\n\n---\n\n{instructions}\n"
        )
        (OUT / f"{name}.md").write_text(text)
        rows.append((title, name, len(instructions)))
        assert len(instructions) <= LIMIT, f"{name} instructions too long: {len(instructions)}"
    for r in rows:
        print(f"{r[0]:<36} {r[1]:<26} {r[2]:>5} chars")


if __name__ == "__main__":
    main()
